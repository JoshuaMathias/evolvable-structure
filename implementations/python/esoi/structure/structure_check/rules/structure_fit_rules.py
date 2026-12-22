"""S75, advisory: a solution that creates specifications or structure has a structure fit rating of its selected implementation."""
from __future__ import annotations

import json
from typing import List

from esoi.structure.structure_check.rules.base import Context, RuleGroup

CREATES_STRUCTURE = frozenset({"creates-structure", "root-structure", "restructuring"})   # the tags of a solution that creates specifications or structure

SUMMARIES = {
    "S75": "Advisory: the selected implementation of a solution that creates specifications or structure (tagged `creates-structure`, `root-structure` or `restructuring`) has a structure fit "
           "rating of its specification as it is now (`esoi structure-fit <solution>:<name>`). Listed once a project keeps any structure fit rating. A metric that does not apply "
           "structure fit says why in a waiver (waive as the solution id).",
}


def tags_of(solution: dict) -> set:
    try:
        return {str(t.get("tag", "")) for t in json.loads(solution.get("tags") or "[]") if isinstance(t, dict)}
    except (ValueError, TypeError):
        return set()


def run(ctx: Context) -> List[str]:
    if ctx.config.is_disabled("S75"):
        return []
    from esoi.optimization.leaderboard import arm_selection, tier_one
    if not any(r.get("metric_id") == tier_one.STRUCTURE_METRIC for r in tier_one.read_ratings(ctx.config)):
        return []
    for solution in ctx.registry.solutions:
        sid = solution.get("solution_id", "")
        if not tags_of(solution) & CREATES_STRUCTURE or not (solution.get("selected") or "").strip():
            continue
        arm = arm_selection.selected_arm(ctx.config, solution, "", ctx.registry)[1]
        if arm and tier_one.structure_rating(ctx.config, f"{sid}:{arm}", ctx.registry) is None and not ctx.waived("S75", sid):
            ctx.advisory.append(f"S75 {sid}: its selected implementation {arm} has no structure fit rating; next: `esoi structure-fit {sid}:{arm}`, or waive with why this metric does not apply it")
    return []


READS = frozenset({"records", "config", "results"})
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
