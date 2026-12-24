"""S75, advisory: the selected implementation of every solution has a structure fit rating."""
from __future__ import annotations

from typing import List

from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S75": "Advisory: a near tie between implementations is settled by how well each applies ESOI's structure, so every implementation in one is rated (always listed). And the selected implementation of every solution, whatever its metric, has a structure fit rating of its specification as it is now "
           "(`esoi structure-fit <solution>:<name>`). Listed once a project keeps any structure fit rating; it never fails the check. A solution that does not apply "
           "structure fit says why in a waiver (waive as the solution id).",
}


def run(ctx: Context) -> List[str]:
    if ctx.config.is_disabled("S75"):
        return []
    from esoi.optimization.leaderboard import arm_selection, tier_one
    if not any(r.get("metric_id") == tier_one.STRUCTURE_METRIC for r in tier_one.read_ratings(ctx.config)):
        return []
    for solution in ctx.registry.solutions:
        sid = solution.get("solution_id", "")
        rated = arm_selection.selected_implementation(ctx.config, solution, ctx.registry)
        if rated and tier_one.structure_rating(ctx.config, rated, ctx.registry) is None and not ctx.waived("S75", sid):
            ctx.advisory.append(f"S75 {sid}: its selected implementation {rated} has no structure fit rating; next: `esoi structure-fit {rated}`, or waive with why this solution does not apply it")
    return []


READS = frozenset({"records", "config", "results"})
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
