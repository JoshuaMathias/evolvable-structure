"""Settle a near tie by structure fit: the step between a cascade's choice and any cost tie-break, for every metric (``stage_standings.decision_for``, so the check, ``esoi select`` and the reports agree).

The rule itself is ``measure-structure-fit``'s ``settle``. This gathers what it judges from: the arms the best result is not significantly better than, their ratings, the tier each has passed and the
metric's measured run-to-run variation. A project with no structure fit ratings is not touched."""
from __future__ import annotations

import dataclasses
from typing import Dict, List, Optional

from esoi.optimization.leaderboard import case_identity, lead_requirement, ranking, results_log, tier_one, tiers
from esoi.optimization.leaderboard.results_log import Row


def solutions_of(config, registry, component: str) -> List[str]:
    """The ids of the solutions whose implementations the component compares."""
    from esoi.optimization.leaderboard import arm_selection
    from esoi.structure.intent_registry.registry import harness_arms
    from esoi.structure.intent_registry.tables import ids
    found = [s["solution_id"] for s in registry.solutions if arm_selection.selected_arm(config, s, "", registry)[0] == component]
    for metric in registry.metrics:
        if any(c == component for c, _ in harness_arms(config, metric.get("command", ""))):
            found += ids(metric.get("solution_ids", ""))
    return list(dict.fromkeys(found))


def variation(config, component: str, stages: list, at: int, reference: Row) -> Optional[float]:
    """The widest spread of one implementation's repeated runs (same code, same cases as ``reference``) at the stage, ``None`` when none was run twice. Read from the log itself, since a caller may hold pooled rows."""
    from esoi.optimization.leaderboard.stage_standings import matches, same_code
    spreads: List[float] = []
    for rows in results_log.all_results(config.results_path).get(component, {}).values():
        comparable = [r for r in rows if matches(stages[at], r) and case_identity.comparable(r, reference)]
        for row in comparable:
            repeats = [ranking.pass_rate(r) for r in comparable if r is row or same_code(r, row)]
            if len(repeats) > 1:
                spreads.append(max(repeats) - min(repeats))
    return max(spreads, default=None)


def passed_tier(config, stages: list, standing, impl: str, incumbent: str) -> int:
    """The highest tier the arm has a passing result at."""
    from esoi.optimization.leaderboard.stage_standings import gate_met
    numbers = tiers.stage_tiers(stages)
    selected = standing[incumbent].rows if incumbent in standing else {}
    return max((numbers[i] or 0 for i, row in standing[impl].rows.items() if gate_met(stages[i], row, selected.get(i), config.evaluation)[0]), default=0)


def settled(config, component: str, stages: list, standing: dict, decision, incumbent: str):
    """``decision`` with its near tie settled by structure fit, or unchanged: no near tie, an arm in it not rated, or a selected arm still kept until it is measured."""
    if not decision.winner or decision.kept or len(decision.compared) < 2:
        return decision
    if not any(r.get("metric_id") == tier_one.STRUCTURE_METRIC for r in tier_one.read_ratings(config)):
        return decision
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as structure_fit
    from esoi.structure.intent_registry import registry as registry_module
    rows: Dict[str, Row] = decision.compared
    ranked = [r["impl"] for r in ranking.rank(rows)]
    leader = ranked[0]
    requirement = stages[decision.stage].requirement
    exact = lead_requirement.Lead(lead_requirement.SIGNIFICANT, requirement.alpha)
    below = {impl: lead_requirement.lead_over(exact, rows[leader], rows[impl])[0] for impl in ranked if impl != leader}
    contenders = [leader] + [impl for impl, significant in below.items() if not significant]
    if len(contenders) < 2:
        return decision
    registry = registry_module.load(config)
    owners = solutions_of(config, registry, component)
    fits = {impl: next((found for sid in owners if (found := tier_one.structure_rating(config, f"{sid}:{impl}", registry)) is not None), None) for impl in contenders}
    unrated = sorted(impl for impl, found in fits.items() if found is None)
    if unrated:
        if len(unrated) == len(contenders):
            return decision
        return dataclasses.replace(decision, notes=decision.notes + [f"structure could not be applied: not rated for structure fit: {', '.join(unrated)}"])
    first = [decision.winner] if decision.winner in contenders else []   # the tie-break's own pick separates what score and structure do not
    order = list(dict.fromkeys(first + contenders))
    held = [structure_fit.Contender(impl, passed_tier(config, stages, standing, impl, incumbent), fits[impl], ranking.pass_rate(rows[impl])) for impl in order]
    in_use = incumbent if incumbent in contenders else leader
    spread = variation(config, component, stages, decision.stage, rows[leader])
    found = structure_fit.settle(held, in_use, spread)
    same = [c for c in held if c.name in (decision.winner, found.in_use)]
    if found.in_use == found.direction and len(same) == 2 and same[0].score == same[1].score and same[0].fit.passed == same[1].fit.passed and same[0].fit.score == same[1].fit.score:
        return decision
    return dataclasses.replace(decision, winner=found.in_use, direction=found.direction, why=found.why, required=True, notes=decision.notes + [f"near tie: {found.why}"])
