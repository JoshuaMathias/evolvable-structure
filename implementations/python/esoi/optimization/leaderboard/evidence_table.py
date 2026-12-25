"""One Markdown table of every evaluated solution's arms, with the evidence and the rule behind each verdict.

``esoi evidence-table`` (or ``evidence_table`` here) lists, for every evaluated solution, every arm that has a recorded run: the
cases it was scored on, its pass rate with the 95% Wilson interval, its cost per passing case, its seconds per case, and its
standing against the selected arm with the rule that decided it and the p-value (``esoi.optimization.leaderboard.rival_decisions.decisions``). The last
column shows what others measured for the arm (``esoi.optimization.when_metrics_are_run.public_evidence.evidence_grading``), graded and labelled public: it is shown beside our numbers and
never mixed into them. A project with no per-case rows still gets a row for each arm, with the test or the best guess named as the rule. The text under the table is
generated from the switching policy in force (``rule_text``).

With ``--file`` the table is written between two marker lines in that file, so a README can embed it and refresh it by running the
command again. The default markers are ``BEGIN`` and ``END`` below; a project may choose its own. Nothing here calls a model or the
network.
"""
from __future__ import annotations

import datetime
import re
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional

from esoi.terminal_text import failure
from esoi.optimization.when_metrics_are_run.public_evidence import evidence_grading, evidence_records, grading_table
from esoi.optimization.leaderboard import stats, arm_kinds, arm_selection, held_out_parts, ranking, results_log, rival_decisions, rival_pairing, switching_policy
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry
from esoi.runtime.implementation_selection.variants import base_of

BEGIN = "<!-- esoi:evidence-table:begin -->"
END = "<!-- esoi:evidence-table:end -->"
HEADER = ["Solution", "Arm", "Cases", "Pass rate (95% Wilson)", "Cost per passing case", "Seconds per case",
          "Versus the selected arm (rule, p-value)", "Public evidence (not in our numbers)"]
Row = Dict[str, str]


def cell(text: str) -> str:
    return re.sub(r"\s+", " ", str(text)).replace("|", "/").strip()


def cost_label(row: Row) -> str:
    if ranking.passes(row) <= 0:
        return "no passing case"
    per = ranking.cost_per_passing(row)
    if per is None:
        return "unknown (no price recorded)"
    return f"${per[1]:.4g}" if per[0] == "usd" else f"{per[1]:.3g} model calls (no price)"


def seconds_mean(row: Row) -> str:
    try:
        seconds, cases = float(row.get("seconds") or ""), int(float(row.get("cases") or 0))
    except ValueError:
        return "not recorded"
    return f"{seconds / cases:.3g} (mean)" if cases else "not recorded"


def seconds_label(row: Row, per_case: Optional[List[Row]]) -> str:
    """Median seconds per case when the per-case log holds exactly this run, else the total over the cases, labelled mean."""
    if held_out_parts.case_outcomes(per_case, row) is None:
        return seconds_mean(row)
    times = []
    for r in held_out_parts.run_rows(per_case or [], row):
        try:
            times.append(float(r.get("seconds") or ""))
        except ValueError:
            return seconds_mean(row)
    return f"{statistics.median(times):.3g} (median)" if times else seconds_mean(row)


def rate_label(row: Row) -> str:
    passed, cases = ranking.passes(row), int(float(row.get("cases") or 0))
    if not cases:
        return "no cases"
    low, high = stats.wilson_interval(passed, cases)
    return f"{passed / cases:.1%} ({low:.1%} to {high:.1%}), {passed}/{cases}"


def verdict_label(d: "rival_decisions.Decision") -> str:
    tested = d.basis == "significance"
    standing = {"rival": "better than the selected arm", "incumbent": "behind the selected arm", "tie": "not shown better than the selected arm"}[d.outcome] \
        if tested else {"rival": "ahead of the selected arm", "incumbent": "behind the selected arm", "tie": "equal to the selected arm"}[d.outcome]
    if d.outcome == "rival" and d.switch and d.significant:
        standing = "beats the selected arm"
    elif d.outcome == "rival" and d.switch:
        standing = "leads the selected arm (best guess, not yet significant)"
    if not tested:
        number = "point estimates only, no per-case rows for both arms"
    else:
        number = f"Holm-adjusted p = {d.p:.3g}" + ("" if "unpaired" in d.text else f", {d.disagree} of {d.shared} cases disagree")
    return f"{standing}: {d.rule}, {number}"


def public_label(config: Config, registry: Registry, graded: Dict, solution_id: str, impl: str) -> str:
    keys = evidence_records.implementation_candidates(config, registry, solution_id).get(base_of(impl), "")
    found = evidence_grading.lines_for_implementation(graded, keys) if keys else []
    return "; ".join(f"public, grade {e.grade}: {e.line()}" for e in found) or "none recorded"


def arm_standing(impl: str, selected: str, apart: bool, found: dict, rows: dict, config: Config) -> str:
    """How one arm stands against the selected one, in words."""
    if apart:
        return "complementary arm, not ranked"
    if impl == selected:
        return "selected"
    if impl in found:
        return verdict_label(found[impl])
    if arm_kinds.is_ablation(rows[impl], config.evaluation):
        return "reference arm (ablation or validity), not a rival"
    return "not compared: no run on the same cases and sample as the selected arm"


def arm_row(impl: str, selected: str, pairs: dict, rows: dict) -> dict:
    """The run to show for an arm: the one scored on the selected arm's cases when there is a pair."""
    if impl in pairs:
        return pairs[impl][1]
    if impl == selected and pairs:
        return next(iter(pairs.values()))[0]
    return rows[impl]


def solution_label(sol: dict) -> str:
    """The solution's name with its id, or just the id when the name is the id."""
    sid = sol["solution_id"]
    return f"{sol.get('name') or sid} (`{sid}`)" if (sol.get("name") or "").strip().lower() != sid else f"`{sid}`"


def arm_label(name: str, impl: str, is_selected: bool) -> str:
    """The arm's name with its id, marked when selected."""
    return (f"{name} (`{impl}`)" if name and name.lower() != impl.lower() else f"`{impl}`") + (" (selected)" if is_selected else "")


@dataclass(frozen=True)
class TableContext:
    """What every solution's rows read: the specifications, the results and per-case logs, the switching policies and the graded public evidence."""
    config: Config
    registry: Registry
    history: dict
    per_case: list
    chosen: dict
    graded: dict
    note: str
    impl_names: dict


def solution_rows(ctx: TableContext, sol: dict, component: str, selected: str) -> List[List[str]]:
    """The table rows of one solution: one per arm, the selected arm first."""
    config, history, per_case = ctx.config, ctx.history, ctx.per_case
    sid = sol["solution_id"]
    arms = {impl: whole for impl, found in history[component].items() if (whole := [r for r in found if not results_log.is_partial(r)])}
    rows = {impl: found[-1] for impl, found in arms.items()}
    apart = bool(arm_kinds.invariant_reason(component, config.evaluation))
    ranked = selected in rows and not apart
    found = {d.rival: d for d in rival_decisions.decisions(rows, selected, config.evaluation, history[component], per_case,
                                                        ctx.chosen.get(component))} if ranked else {}
    pairs = {r["impl"]: (own, r) for own, r in rival_pairing.rival_pairs(rows, selected, config.evaluation, history[component])[0]} if ranked else {}
    out: List[List[str]] = []
    for impl in sorted(arms, key=lambda i: (i != selected, i)):
        row = arm_row(impl, selected, pairs, rows)
        out.append([solution_label(sol), arm_label(ctx.impl_names.get(f"{sid}:{impl}", ""), impl, impl == selected), str(row.get("cases", "")), rate_label(row),
                    cost_label(row), seconds_label(row, per_case), arm_standing(impl, selected, apart, found, rows, config),
                    public_label(config, ctx.registry, ctx.graded, sid, impl) + ctx.note])
    return out


def table_rows(config: Config, registry: Registry, today: Optional[datetime.date] = None, solution: str = "") -> List[List[str]]:
    history = results_log.all_results(config.results_path)
    per_case = results_log.per_case_rows(config)
    chosen = switching_policy.policies(config, registry, per_case)
    note = ""
    try:
        graded = evidence_grading.estimates(evidence_records.load_for(config), today, grading_table.params_for(config))
    except (evidence_records.EvidenceError, ValueError) as exc:   # EvidenceError is a ValueError; a bad [evidence.agreement] record is one too
        graded, note = {}, f" (public evidence cannot be graded: {exc})"
    out: List[List[str]] = []
    impl_names = {r.get("implementation_id", ""): " ".join((r.get("name") or "").split()) for r in registry.implementations}
    ctx = TableContext(config, registry, history, per_case, chosen, graded, note, impl_names)
    for sol in registry.solutions:
        component, selected = arm_selection.selected_arm(config, sol, "", registry)
        if not component or (solution and sol["solution_id"] != solution) or component not in history:
            continue
        out.extend(solution_rows(ctx, sol, component, selected))
    return out


def policy_text(policy: switching_policy.Policy) -> str:
    """What replaces the selected arm under one switching policy, in words."""
    first = stats.spending_alpha(policy.alpha, 1)
    text = (f"a lead is called significant when p is below the share of alpha {policy.alpha:g} its look may spend ({first:.3g} at the first look, less at each later one)"
            + (f" on at least {policy.min_cases} shared cases" if policy.min_cases else ""))
    if policy.require_significance:
        text += "; the selected arm stays until a rival's lead is significant"
    else:
        text += "; the arm with the highest result wins whether or not its lead is significant, and a lead that is not is labelled a best guess"
    if policy.holdout:
        text += f"; the tests use only the held-out share ({policy.holdout:g}) of the cases"
    if policy.require_stage:
        text += f"; promoting also needs a result at stage {policy.require_stage}"
    return text


def lead_declared(config: Config, registry: Registry) -> List[str]:
    """The solutions whose metric has a cascade stage that states its own lead requirement, which decides in place of the comparison in the table."""
    from esoi.optimization.leaderboard import cascade_stages
    from esoi.structure.intent_registry.tables import ids
    found = set()
    for metric in registry.metrics:
        if any(s.requirement.declared for s in cascade_stages.load_stages(config, metric)[0]):
            found.update(ids(metric.get("solution_ids", "")))
    return sorted(found)


def rule_text(config: Config, registry: Registry, rows: List[List[str]]) -> str:
    """How to read the table, generated from the policy in force for each solution it shows."""
    shown = [s["solution_id"] for s in registry.solutions if any(row[0] == solution_label(s) for row in rows)]
    by_text: Dict[str, List[str]] = {}
    for sid in shown:
        by_text.setdefault(policy_text(switching_policy.policy_for(config, sid)), []).append(sid)
    common = max(by_text, key=lambda text: len(by_text[text])) if by_text else policy_text(switching_policy.policy_for(config, ""))
    rules = [common[0].upper() + common[1:] + "."]
    rules += [f"For {', '.join(f'`{s}`' for s in sids)}: {text}." for text, sids in by_text.items() if text != common]
    if declared := [s for s in lead_declared(config, registry) if s in shown]:
        rules.append(f"For {', '.join(f'`{s}`' for s in declared)} a cascade stage states what lead is needed, and that decides instead of this comparison (`esoi cascade`).")
    return ("Pass rates carry the 95% Wilson interval, whose width shows how little a small sample says. A verdict compares an arm with the selected arm on "
            "identical cases by a two-sided exact test, Holm-adjusted across the rivals: paired by case (McNemar for pass or fail, a sign test on per-case scores) "
            "where the outcomes of each case are kept for both arms, else Fisher's exact test on the pass counts, which is unpaired. "
            + " ".join(rules) + " A figure with no case counts is compared on point estimates and labelled a best guess. "
            "The p-values treat the cases as independent; where AI judges of one model family scored them, they are not. "
            "Public evidence is what others measured, graded, and is never added to these numbers.")


def evidence_table(config: Config, registry: Registry, today: Optional[datetime.date] = None, solution: str = "") -> str:
    """The Markdown table, or a one-line note when nothing has been recorded."""
    rows = table_rows(config, registry, today, solution)
    if not rows:
        return "No evaluated solution has a recorded run yet."
    lines = ["| " + " | ".join(HEADER) + " |", "|" + "---|" * len(HEADER)]
    lines += ["| " + " | ".join(cell(c) for c in row) + " |" for row in rows]
    lines.append("")
    lines.append(rule_text(config, registry, rows))
    return "\n".join(lines)


def write_between(path: Path, begin: str, end: str, block: str) -> None:
    """Replace what lies between the marker lines ``begin`` and ``end`` in ``path`` with ``block``; raise ``ValueError`` when a
    marker is missing, so a file is never changed anywhere else."""
    text = Path(path).read_text(encoding="utf-8")
    start = text.find(begin)
    stop = text.find(end, start + len(begin)) if start >= 0 else -1
    if start < 0 or stop < 0:
        raise ValueError(f"{path} needs the two marker lines {begin!r} and then {end!r}")
    Path(path).write_text(text[:start + len(begin)] + "\n" + block.strip("\n") + "\n" + text[stop:], encoding="utf-8")


def run_cli(config: Config, file: str = "", begin: str = BEGIN, end: str = END, solution: str = "",
            say: Callable[[str], None] = print) -> int:
    """``esoi evidence-table [--file PATH]``: print the table, or write it between the markers of ``PATH``."""
    from esoi.structure.intent_registry import registry as registry_module
    block = evidence_table(config, registry_module.load(config), solution=solution)
    if not file:
        say(block)
        return 0
    target = Path(file) if Path(file).is_absolute() else config.root / file
    try:
        write_between(target, begin, end, block)
    except (OSError, ValueError) as exc:
        say(failure(f"{exc}"))
        return 1
    say(f"Wrote the evidence table into {file}")
    return 0
