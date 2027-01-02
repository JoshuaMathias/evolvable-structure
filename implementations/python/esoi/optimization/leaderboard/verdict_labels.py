"""The verdict of a selected implementation (WIN, TIE, LOSS, FAILED or UNMEASURED) for a component, a solution and each circumstance slice."""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import intents, tables
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry
from esoi.optimization.leaderboard import declared_choice, gate_cases
from esoi.optimization.leaderboard.arm_selection import selected_arm
from esoi.optimization.leaderboard.results_log import Row, Rows, latest_by_impl, per_case_rows, slice_results
from esoi.optimization.leaderboard.scorer_history import with_scorers
from esoi.optimization.leaderboard.rival_decisions import NOT_ENOUGH, NOT_TESTED, NO_VERDICT, best_guess, decisions, replacing
from esoi.optimization.leaderboard.rival_pairing import rival_pairs
from esoi.optimization.leaderboard.stage_standings import counted_results, slice_history
from esoi.optimization.leaderboard.switching_policy import Policy, policy_for


def slice_verdicts(config: Config, component: str, incumbent: str) -> List[Tuple[str, str, str]]:
    """``(circumstance id, verdict label, detail)`` of ``incumbent`` in each circumstance the component has slice rows for
    (``slice_results``). A slice verdict is a PROPOSAL read by a person: nothing is selected by it. Name the incumbent the
    marginal-value rule names (the no-add-on baseline arm, to which a tie goes), not the arm that is selected. An add-on must show
    its marginal value, so a slice is judged with ``require_significance``, case by case like any other pair, on the same runs as the whole set (``slice_history``)."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    out = []
    per_case = per_case_rows(config)
    for cid in sorted(slice_results(config.results_path).get(component, {})):
        history = with_scorers(config, {component: slice_history(config, component, cid, stale_reason)})[component]
        out.append((cid, *verdict({impl: found[-1] for impl, found in history.items()}, incumbent, config.evaluation, history,
                                  [r for r in per_case if cid in tables.ids(r.get("circumstances", ""))], Policy(require_significance=True))))
    return out


def no_rival_detail(unmatched: List[Tuple[str, str]]) -> str:
    """Why no rival could be compared with the selected implementation."""
    if unmatched:
        return ("no rival was measured on the same cases and sample as the selected "
                f"implementation: {'; '.join(f'{i} {why}' for i, why in unmatched)}")
    return "no rival implementation was measured on the same cases"


def among_the_measured(rows: Rows, eval_dir: Optional[Path] = None, *asked) -> str:
    """Who leads where the selected implementation has no result, or nothing is selected, with the test of each lead: the numbers are there, whatever is selected."""
    leader, why = best_guess(rows, eval_dir)
    others = decisions(rows, leader, eval_dir, *asked) if leader else []
    return f"{why}. {'; '.join(one.text for one in others)}" if others else why


def verdict(rows: Rows, selected: str, eval_dir: Optional[Path] = None,
            history: Optional[Dict[str, List[Row]]] = None, per_case: Optional[List[Row]] = None,
            policy: Optional[Policy] = None) -> Tuple[str, str]:
    """How the selected implementation stands against the other measured ones, as ``(label, detail)``. LOSS: a rival should replace
    it. FAILED: it failed a gate case and no rival may take its place. WIN: it is shown, or guessed, better than every rival. TIE: no
    rival is shown better, so it stays. The detail says which basis decided each rival: a significance test or a best guess."""
    if rows.get(selected) is None:
        why = among_the_measured(rows, eval_dir, history, per_case, policy)
        return "UNMEASURED", "the selected implementation has no recorded row" + (f"; {why}" if len(rows) else "")
    pairs, unmatched = rival_pairs(rows, selected, eval_dir, history)
    label, detail = outcome_label(decisions(rows, selected, eval_dir, history, per_case, policy)) if pairs else ("UNMEASURED", no_rival_detail(unmatched))
    return failed_or(label, detail, rows[selected])


def verdict_beside(declared, rows: Rows, selected: str, *asked) -> Tuple[str, str]:
    """``verdict`` where the cascade has an answer too (``declared``, or None): that answer is the one that is promoted, so it is said where the two differ, or where the selected
    implementation may not be used, whatever the lead."""
    label, detail = verdict(rows, selected, *asked)
    if declared is None:
        return label, detail
    if (label == "LOSS") != (declared.winner != selected):
        return cascade_label(declared, selected), f"{declared.why}. Compared by the results alone: {detail}"
    return (label, declared.why) if label == "LOSS" and selected in declared.barred else (label, detail)


def failed_or(label: str, detail: str, own: Optional[Row], declared=None) -> Tuple[str, str]:
    """The verdict, or FAILED for a selected implementation that failed a gate case or is below its stage's minimum (what ``declared``, the cascade's answer, bars), and that no other one may replace."""
    why = (declared.barred.get(own["impl"], "") if declared is not None and own else "") or gate_cases.why_failed(own or {})
    if label in ("LOSS", "FAILED") or not why:
        return label, detail
    return "FAILED", f"{own['impl']}{':' if why.startswith('its') else ''} {why}, and no other measured on the same cases may take its place"


def outcome_label(found: list) -> Tuple[str, str]:
    """``(label, detail)`` from the decisions against each rival: LOSS if one should replace the selected arm, WIN if it beat all, else TIE."""
    first = {id(d): 0 if d.significant else 1 for d in replacing(found)}      # who is to replace it leads the line, and before all others who is shown to be better
    found = sorted(found, key=lambda d: (first.get(id(d), 2), d.rival))
    text = "; ".join(d.text for d in found)
    if first:
        return "LOSS", text
    if all(d.basis == NO_VERDICT for d in found):
        return "UNMEASURED", text
    return ("WIN" if all(d.outcome == "incumbent" for d in found) else "TIE"), text


def in_words(label: str, detail: str) -> str:
    """The label as it is printed, no surer than the comparison is."""
    if label == "FAILED":
        return "GATE FAILED" if "gate case" in detail else "BELOW MINIMUM"
    about = detail.partition("; ")[0] if label == "LOSS" else detail      # one that is shown better is enough for a loss, and a win needs every one
    said = next((words for words in (NOT_ENOUGH, NOT_TESTED) if words in about), "")
    return {"WIN": f"AHEAD, {said}", "LOSS": f"BEHIND, {said}"}.get(label, label) if said else label


def solution_verdicts(config: Config, solutions: List[Row], results: Optional[Dict[str, Rows]] = None,
                      history: Optional[Dict[str, Dict[str, List[Row]]]] = None, registry: Optional[Registry] = None,
                      per_case: Optional[List[Row]] = None) -> Dict[str, Dict[str, str]]:
    """{solution_id: {"verdict", "detail", "component", "selected_by"}} for every solution, judged on the
    first harness arm of its ``metric_command`` (the primary metric; later arms are listed on the board)."""
    if results is None:
        history = with_scorers(config, counted_results(config))
        results = latest_by_impl(history)
    per_case = per_case_rows(config) if per_case is None else per_case
    with intents.session(), tables.snapshot():      # each verdict asks much the same of the specifications, which are only read here
        return {row["solution_id"]: solution_verdict(config, row, results, history, registry, per_case) for row in solutions}


def held_back(config: Config, component: str, label: str, detail: str, selected: str, rivals: List[Row], own: Optional[Row]) -> Tuple[str, str]:
    """The label and detail, or, where a rival leads on a result whose code can't be compared with the code here, that nothing is recommended and why."""
    if label != "LOSS" or not (why := declared_choice.cannot_tell(config, component, own, *rivals)):
        return label, detail
    return "UNMEASURED", f"{', '.join(r['impl'] for r in rivals)} scored higher than {selected}, but that decides nothing: {why}"


def cascade_label(declared, selected: str) -> str:
    """The label of the selected implementation by the cascade's answer (``declared_choice.declared_decision``)."""
    return "LOSS" if declared.winner != selected else ("TIE" if declared.contenders else "WIN")


def declared_rows(declared, selected: str) -> Tuple[List[Row], Optional[Row]]:
    """``(the leading rival's result, the selected implementation's)`` that the cascade's answer rests on."""
    return [declared.compared.get(declared.winner) or {"impl": declared.winner}], declared.compared.get(selected)


def plain_rows(*asked) -> Tuple[List[Row], Optional[Row]]:
    """The same for the plain comparison, from the arguments of ``verdict``."""
    ahead = replacing(decisions(*asked))
    return [d.other for d in ahead], ahead[0].own if ahead else None


def solution_verdict(config: Config, row: Row, results: Dict[str, Rows], history: Optional[Dict[str, Dict[str, List[Row]]]],
                     registry: Optional[Registry], per_case: List[Row]) -> Dict[str, str]:
    """The verdict of one solution on the first harness arm of its metric command."""
    comp, impl = selected_arm(config, row, "", registry)
    if not comp:
        return dict(verdict="UNMEASURED", detail="no harness metric", component="", selected_by=row.get("selected_by", ""))
    declared = declared_choice.declared_decision(config, registry, comp, (history or {}).get(comp, {}), impl) if registry and impl in results.get(comp, {}) else None
    if declared is not None:   # the metric's stage declares what lead a challenger needs: its decision is the verdict, as in S10 and `esoi select`
        label, detail = verdict_beside(declared, results[comp], impl, config.evaluation, (history or {}).get(comp), per_case, policy_for(config, row["solution_id"], comp, per_case))
        label, detail = held_back(config, comp, label, detail, impl, *declared_rows(declared, impl))
        label, detail = failed_or(label, detail, results[comp][impl], declared)
        return dict(verdict=label, detail=detail, component=comp, selected_by=row.get("selected_by", ""))
    asked = (results.get(comp, {}), impl, config.evaluation, (history or {}).get(comp), per_case, policy_for(config, row["solution_id"], comp, per_case))
    label, detail = verdict(*asked)
    if label == "LOSS":
        label, detail = held_back(config, comp, label, detail, impl, *plain_rows(*asked))
    return dict(verdict=label, detail=detail, component=comp, selected_by=row.get("selected_by", ""))
