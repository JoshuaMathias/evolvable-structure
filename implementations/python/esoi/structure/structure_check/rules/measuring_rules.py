"""S68, advisory: a metric's name, purpose and limitations live on the solution that carries it out.

The skill's Metric template says metrics are carried out by solutions and a metric is a specification tied to one particular solution: it names the one solution
it measures and the measuring solutions it sets parameters on (``measuring_solution_ids``), and the prompts for a name, purpose and limitations are those of the
measuring solution. A metric row that still holds the text itself keeps working (readers fall back to it) and is informed; so is a metric that lists more than one
measured solution (the template says "the one Solution that it measures"). Neither fails the check; ``esoi migrate metrics`` moves the text.
"""
from __future__ import annotations

from typing import List

from esoi.structure.intent_registry import measuring
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S68": "Advisory: a metric is tied to its solutions as the template says. Its name, purpose and limitations belong to the measuring solution that carries it out "
           "(`measuring_solution_ids`; run `esoi migrate metrics` to move them), and it measures the one solution it lists in `solution_ids` (waive as the metric id).",
}


def run(ctx: Context) -> List[str]:
    if ctx.config.is_disabled("S68"):
        return []
    for mid in ctx.registry.legacy_metric_text:
        if not ctx.waived("S68", mid):
            ctx.advisory.append(f"S68 {mid}: metric {mid} still holds name/purpose/limitations; move them to a measuring solution (esoi migrate metrics)")
    for mid, owners in measuring.more_than_one_measured(ctx.registry.metrics):
        if not ctx.waived("S68", mid):
            ctx.advisory.append(f"S68 {mid}: lists {len(owners)} solutions in solution_ids ({', '.join(owners)}); the template gives a metric the one solution it measures, "
                                "so keep one and let the others set parameters through their own metric")
    return []


READS = frozenset({"records", "config"})
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
