"""The one answer of a component's cascade about the selected arm, so the check (S10), ``esoi leaderboard`` and ``esoi select`` say and do the same.

A metric's stage may say what lead a challenger needs and how arms without it are told apart (``lead_requirement``), and a near tie may be settled by structure fit (``structure_tie``). Where either holds, a plain "a higher pass rate replaces the selected arm" could contradict what is
promoted, so the places that compare an arm with its rivals ask ``declared_decision`` first; ``None`` means that the plain comparison applies, and gives the same answer."""
from __future__ import annotations

import dataclasses
import datetime
from typing import Callable, Dict, List, Optional

from esoi.optimization.leaderboard import cascade_stages, held_out_parts, ranking, results_log, rival_decisions, stage_standings, structure_tie, switching_policy
from esoi.optimization.leaderboard.results_log import Row


def found_decision(config, registry, component: str, history: Dict[str, List[Row]], incumbent: str, stale=None, today=None) -> tuple:
    """``(decision, metric)`` of the cascade of the first metric whose command runs ``component`` first, ``(None, {})`` when it has none. ``stale`` says why a row no longer counts
    (default: the staleness test of the measured code and cases)."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry.registry import harness_arms
    from esoi.structure.intent_registry.tables import ids
    check = stale or (lambda row: stale_reason(config, component, row, False))
    history = held_out_parts.selection_view(history, results_log.per_case_rows(config) if (held := switching_policy.holdout_fraction(config)) else None, held)
    for metric in registry.metrics if registry is not None and history else []:
        arms = harness_arms(config, metric.get("command", ""))
        if not arms or arms[0][0] != component or ids(metric.get("measures_metric_ids", "")):
            continue
        stages, errors = cascade_stages.load_stages(config, metric)
        if errors:      # what they ask for can't be followed: nothing is chosen (``switching_policy.unread_stages``)
            return None, {}
        if not stages:
            continue
        return stage_standings.decision_for(config, component, stages, history, check, today, incumbent, lambda c: (lambda row: stale_reason(config, c, row, False)),
                                            sufficient=switching_policy.sufficient_tier_for(config, ids(metric.get("solution_ids", "")), metric))[1], metric
    return None, {}


def declared_decision(config, registry, component: str, history: Dict[str, List[Row]], incumbent: str,
                      stale: Optional[Callable[[Row], str]] = None, today: Optional[datetime.date] = None) -> Optional[stage_standings.Decision]:
    """The cascade's decision with ``incumbent`` the selected arm, when it rests on a declared lead or on structure; else ``None``. A best guess is chosen like any other, unless
    ``[switching]`` asks for more."""
    from esoi.structure.intent_registry.tables import ids
    decision, metric = found_decision(config, registry, component, history, incumbent, stale, today)
    if decision is None or not decision.barred and not (decision.winner and decision.required):
        return None
    if decision.required and decision.winner not in ("", incumbent) and incumbent not in decision.barred and (held := switching_policy.holdout_fraction(config)):   # the held-out cases have to say the same
        pair = {impl: row for impl, row in decision.compared.items() if impl in (incumbent, decision.winner)}
        said = rival_decisions.decisions(pair, incumbent, None, None, decision.evidence.per_case, switching_policy.Policy(holdout=held))
        if said and not said[0].switch:
            decision = dataclasses.replace(decision, winner=incumbent, contenders=[decision.winner], why=said[0].text)
    return with_those_barred(config, decision, metric, component, incumbent) if decision.barred else decision


def unsure(decision: stage_standings.Decision, incumbent: str, policy: Optional[switching_policy.Policy] = None) -> bool:
    """Whether the cascade's winner leads the selected arm by no more than chance may explain (``rival_decisions.Decision.unsure``). Not so where the stage itself says what lead is enough, or where the
    selected arm may not be used."""
    if decision.required or incumbent in decision.barred or not {incumbent, decision.winner} <= set(decision.compared):
        return False
    found = rival_decisions.decisions(decision.compared, incumbent, None, decision.evidence.history, decision.evidence.per_case, policy)
    return not any(d.rival == decision.winner and d.significant for d in found)


def replacement_words(decision: stage_standings.Decision, incumbent: str, policy: Optional[switching_policy.Policy] = None) -> str:
    """The cascade's winner beside the selected arm it is to replace, in words no surer than the lead is. Where the two are level and something else decides, there is no lead to speak of."""
    ahead = unsure(decision, incumbent, policy) and ranking.higher(decision.compared[decision.winner], decision.compared[incumbent])
    found = next((d for d in rival_decisions.decisions(decision.compared, incumbent, None, decision.evidence.history, decision.evidence.per_case, policy) if d.rival == decision.winner), None) if ahead else None
    return f"{decision.winner} is ahead of the selected {incumbent}, {found.how_sure if found else rival_decisions.NOT_ENOUGH}" if ahead else f"{decision.winner} is to replace the selected {incumbent}"


def with_those_barred(config, decision: stage_standings.Decision, metric, component: str, incumbent: str) -> stage_standings.Decision:
    """The decision where a gate case or a stage's minimum rules somebody out: the arm in use stays unless one that may be adopted leads it, or it is itself ruled out and another isn't."""
    from esoi.structure.intent_registry.tables import ids
    out = "; ".join(f"{impl} may not be adopted, whatever its result: {why}" for impl, why in decision.barred.items() if impl != incumbent)
    mine, rows, winner = decision.barred.get(incumbent, ""), decision.compared, decision.winner
    if not winner:
        return dataclasses.replace(decision, winner=incumbent, contenders=[], why=f"{incumbent}: {mine}, and no other may take its place" if mine else out)
    if mine:
        return dataclasses.replace(decision, why="; ".join(filter(None, (f"{incumbent}: {mine}, and {winner} is the best of those that may be adopted", out))))
    owner = next(iter(ids(metric.get("solution_ids", ""))), "")
    if winner != incumbent and incumbent in rows and winner in rows and not decision.required and not structure_tie.leads_enough(config, incumbent, rows[incumbent], rows[winner], component, owner):
        winner = incumbent
    return dataclasses.replace(decision, winner=winner, why="; ".join(filter(None, (decision.why, out))))


def cannot_tell(config, component: str, *rows: Optional[Row]) -> str:
    """Why nothing may be recommended on these results: ``impl: reason`` of the first one whose code can't be compared with the code here, else ''. A project
    that isn't under git has no commits to compare with, so there the results alone decide."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import NOT_COMPARABLE, stale_reason
    if not any((folder / ".git").exists() for folder in (config.root.resolve(), *config.root.resolve().parents)):
        return ""
    return next((f"{row['impl']}: {why}" for row in rows if row and NOT_COMPARABLE in (why := stale_reason(config, component, row, True))), "")


def not_counting_yet(config, component: str, *rows: Optional[Row]) -> str:
    """What to do before these results can change what is in use, where one of them is of code that isn't committed or was changed since: `esoi select --promote` adopts nothing on it. Else ''; whose code
    can't be compared at all is for ``cannot_tell``."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import NOT_COMPARABLE, stale_reason
    why = next((f"{row['impl']}: {text}" for row in rows if row and (text := stale_reason(config, component, row, True)) and NOT_COMPARABLE not in text), "")
    return f"A result does not count yet ({why}). Commit the code, then `esoi run --stale`, then `esoi select --promote`" if why else ""


def rating_offer(config, registry, component: str, history: Dict[str, List[Row]], incumbent: str, stale: Optional[Callable[[Row], str]] = None) -> str:
    """The line that offers to settle a near tie by structure (``structure_tie.what_to_rate``), blank when there is none."""
    decision = found_decision(config, registry, component, history, incumbent, stale)[0]
    return structure_tie.what_to_rate(decision) if decision is not None and incumbent in decision.compared else ""
