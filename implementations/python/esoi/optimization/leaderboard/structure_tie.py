"""Settle a near tie by structure fit: the step between a cascade's choice and any cost tie-break, for every metric (``stage_standings.decision_for``, so the check, ``esoi select`` and the reports agree).

The rule itself is ``measure-structure-fit``'s ``settle``. This gathers what it judges from: the arms the best result is not significantly better than, their ratings, the tier each has passed and the
metric's measured run-to-run variation. While a rating is missing the higher
result is used like any best guess, only an equal one leaves what is in use, and every command that shows the decision offers the rating."""
from __future__ import annotations

import dataclasses
from typing import Dict, List, Optional, Tuple

from esoi.optimization.leaderboard import case_identity, lead_requirement, ranking, results_log, tier_one, tiers
from esoi.optimization.leaderboard.results_log import Row
from esoi.structure.intent_registry.tables import once_per_snapshot

EQUAL = 1e-9       # results nearer than this are the same


def solutions_of(config, registry, component: str) -> List[str]:
    """The ids of the solutions whose implementations the component compares (asked once in a snapshot for each metric's cascade, on the one registry it holds)."""
    return once_per_snapshot(("solutions of a component", str(config.root), component, id(registry)), lambda: (registry, found_solutions(config, registry, component)))[1]


def found_solutions(config, registry, component: str) -> List[str]:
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
    from esoi.optimization.leaderboard.stage_standings import matches, same_code, without_replays
    spreads: List[float] = []
    for rows in results_log.all_results(config.results_path).get(component, {}).values():
        comparable = [r for r in rows if matches(stages[at], r) and case_identity.comparable(r, reference)]
        for row in comparable:
            repeats = [ranking.pass_rate(r) for r in without_replays([r for r in comparable if r is row or same_code(r, row)])]
            if len(repeats) > 1:
                spreads.append(max(repeats) - min(repeats))
    return max(spreads, default=None)


def passed_tier(config, stages: list, standing, impl: str, incumbent: str) -> int:
    """The highest tier the arm has a passing result at."""
    from esoi.optimization.leaderboard.stage_standings import gate_met
    numbers = tiers.stage_tiers(stages)
    selected = standing[incumbent].rows if incumbent in standing else {}
    return max((numbers[i] or 0 for i, row in standing[impl].rows.items() if gate_met(stages[i], row, selected.get(i), config.evaluation)[0]), default=0)


def near_tie(stages: list, decision) -> Tuple[str, Dict[str, bool], List[str]]:
    """``(leader, {other arm: the leader is significantly better}, contenders)`` of the arms a decision compared: the contenders are the leader and every arm it is not significantly better than."""
    rows: Dict[str, Row] = decision.compared
    ranked = [r["impl"] for r in ranking.rank(rows)]
    leader = ranked[0]
    exact = lead_requirement.Lead(lead_requirement.SIGNIFICANT, stages[decision.stage].requirement.alpha)
    others = [impl for impl in ranked if impl != leader]
    tests = lead_requirement.lead_tests(exact.value, rows[leader], [rows[impl] for impl in others], decision.evidence)
    below = {impl: lead_requirement.lead_over(exact, rows[leader], rows[impl], tests)[0] for impl in others}
    return leader, below, [leader] + [impl for impl, significant in below.items() if not significant]


def leads_enough(config, current: str, own: Row, rival: Row, component: str, solution_id: str) -> bool:
    """Whether a rival that leads replaces ``current``: any lead does, unless the project or the solution asks for more (``[switching]``)."""
    from esoi.optimization.leaderboard import rival_decisions, switching_policy
    per_case = results_log.per_case_rows(config)
    policy = dataclasses.replace(switching_policy.policy_for(config, solution_id, component, per_case), holdout=0.0)
    shown = rival_decisions.decisions({current: own, rival["impl"]: rival}, current, config.evaluation, None, per_case, policy)
    return any(d.outcome == "rival" and d.switch for d in shown)


def what_to_rate(decision) -> str:
    """The offer to settle a near tie by structure, with the commands to paste; ``""`` when every one is rated. Nothing waits for it: the higher result is used already, and equal ones leave what is in use."""
    if not decision.unrated and not decision.unnamed:
        return ""
    rates = {impl: ranking.pass_rate(row) for impl, row in decision.compared.items()}
    behind = [best - rates.get(decision.winner, best) for best in rates.values()]
    ahead = sum(gap >= -EQUAL for gap in behind) == 1
    reason = (decision.why or "by the metric's tie-break") if any(gap > EQUAL for gap in behind) else "as the best guess: its lead is no larger than chance" if ahead else "since the results are equal"
    steps = [f"`esoi structure-fit {one}`" for one in decision.unrated]
    steps += [f"add `esoi run {one}` to the artifacts of the implementation it measures, since no specification has its name, and rate that" for one in decision.unnamed]
    return (f"near tie: {decision.winner} is chosen, {reason}. "
            f"How well each keeps the structure easy to change can settle it, two questions for each: {'; '.join(steps)}")


def after_run(config, component: str) -> List[str]:
    """The near ties of the metric of ``component`` that a rating could settle, once a run is recorded. What it would promote is said by ``promote_the_winner``, which makes the promotion."""
    from esoi.optimization.leaderboard import arm_selection, cascade_stages, stage_standings, switching_policy
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.structure.intent_registry.registry import harness_arms
    from esoi.structure.intent_registry.tables import ids
    registry, history = registry_module.load(config), results_log.all_results(config.results_path).get(component, {})
    lines: List[str] = []
    for metric in registry.metrics:
        stages, errors = cascade_stages.load_stages(config, metric)
        if errors or not stages or not history or not any(c == component for c, _ in harness_arms(config, metric.get("command", ""))):
            continue
        owners = ids(metric.get("solution_ids", ""))
        owner = next((s for s in registry.solutions if s.get("solution_id") in owners), None)
        incumbent = arm_selection.selected_arm(config, owner, component, registry)[1] if owner else ""
        decision = stage_standings.decision_for(config, component, stages, history, lambda row: stale_reason(config, component, row, False), None, incumbent,    # as `esoi check` reads it: a run before the commit counts here
                                                sufficient=switching_policy.sufficient_tier_for(config, owners))[1]
        if waits := what_to_rate(decision):
            lines.append(f"{metric['metric_id']}: {waits}")
    return lines


def settled(config, component: str, stages: list, standing: dict, decision, incumbent: str):
    """``decision`` with its near tie settled by structure fit, or unchanged: no near tie, or a selected arm still kept until it is measured. While an arm in it is not rated the higher
    result is used, ``unrated`` names what a rating could settle, and equal results leave the implementation in use unless the metric states a tie-break."""
    if not decision.winner or decision.kept or len(decision.compared) < 2:
        return decision
    from esoi.optimization.leaderboard import arm_selection
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as structure_fit
    from esoi.structure.intent_registry import registry as registry_module
    rows: Dict[str, Row] = decision.compared
    leader, below, contenders = near_tie(stages, decision)
    if len(contenders) < 2:
        return decision
    registry = registry_module.load_shared(config)
    owners = solutions_of(config, registry, component)
    specified = {impl: next((f"{sid}:{key}" for sid in owners if (key := arm_selection.implementation_of_arm(registry.implementations, sid, component, impl))), "") for impl in contenders}
    fits = {impl: tier_one.structure_rating(config, found, registry) if found else None for impl, found in specified.items()}
    stated = stages[decision.stage].requirement.tie_break
    equal = [impl for impl in contenders if abs(ranking.pass_rate(rows[leader]) - ranking.pass_rate(rows[impl])) <= structure_fit.NO_DIFFERENCE]
    spread = variation(config, component, stages, decision.stage, rows[leader])
    best = max(ranking.pass_rate(rows[impl]) for impl in contenders)
    reach = structure_fit.NO_DIFFERENCE + (spread or 0)    # structure overrules a lead only within the measured variation, so a rating further off changes nothing and isn't asked for
    fits.update({impl: structure_fit.Fit((), 0.0, False, "too far behind to be decided by structure") for impl, found in fits.items() if found is None and best - ranking.pass_rate(rows[impl]) > reach})
    if sum(best - ranking.pass_rate(rows[impl]) <= reach for impl in contenders) < 2 and not all(tier_one.structure_rating(config, one, registry) for one in specified.values() if one):
        return decision
    missing = [impl for impl, found in fits.items() if found is None]
    if missing:
        stays = incumbent if incumbent in equal and not stated else decision.winner
        asked = ""
        if stays == decision.winner != incumbent and incumbent in contenders and not stated and not leads_enough(config, incumbent, rows[incumbent], rows[stays], component, next(iter(owners), "")):
            asked = f"since `[switching]` in esoi.toml asks for a clearer lead than that of {stays}"
            stays = incumbent
        waits = dataclasses.replace(decision, winner=stays, why=asked or decision.why, contenders=[decision.winner] if asked else decision.contenders, unrated=[specified[i] for i in missing if specified[i]], unnamed=[f"{component} --impl {i}" for i in missing if not specified[i]], required=decision.required or stays != decision.winner)
        return dataclasses.replace(waits, notes=waits.notes + [note]) if (note := what_to_rate(waits)) else waits
    first = [decision.winner] if decision.winner in contenders else []   # the tie-break's own pick separates what score and structure do not
    order = list(dict.fromkeys(first + contenders))
    held = [structure_fit.Contender(impl, passed_tier(config, stages, standing, impl, incumbent), fits[impl], ranking.pass_rate(rows[impl])) for impl in order]
    in_use = incumbent if incumbent in contenders else leader
    found = structure_fit.settle(held, in_use, spread)
    same = [c for c in held if c.name in (decision.winner, found.in_use)]
    if (stated or incumbent not in equal) and found.in_use == found.direction and len(same) == 2 and same[0].score == same[1].score and same[0].fit.passed == same[1].fit.passed and same[0].fit.score == same[1].fit.score:
        return decision
    return dataclasses.replace(decision, winner=found.in_use, direction=found.direction, why=found.why, required=True, notes=decision.notes + [f"near tie: {found.why}"])
