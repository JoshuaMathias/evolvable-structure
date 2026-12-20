"""S68, advisory: a metric's name, purpose and limitations live on the solution that carries it out.

The skill's Metric template says metrics are carried out by solutions and a metric is a specification tied to one particular solution: it names the one solution
it measures and the measuring solutions it sets parameters on (``measuring_solution_ids``), and the prompts for a name, purpose and limitations are those of the
measuring solution. A metric row that still holds the text itself keeps working (readers fall back to it) and is informed; so is a metric that lists more than one
measured solution (the template says "the one Solution that it measures"). A solution that still holds a fixed sentence an earlier migration wrote in place of
words about its metric (``measuring.PLACEHOLDERS``: an approach that points back to the metric's record, a description that only says it carries the metric out, a
measures of success that only says the metric is recorded, the milestone ``carries-out-metric``) is informed as well. None of these fails the check;
``esoi migrate metrics`` moves the text, and a measuring solution is written for what it measures or replaced by a way of measuring that already is.
"""
from __future__ import annotations

from typing import List

from esoi.structure.intent_registry import measuring
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S68": "Advisory: a metric is tied to its solutions as the template says. Its name, purpose and limitations belong to the measuring solution that carries it out "
           "(`measuring_solution_ids`; run `esoi migrate metrics` to move them), and it measures the one solution it lists in `solution_ids` (waive as the metric id). "
           "A solution still holding the fixed sentences an earlier migration wrote (an approach that points back to the metric's record, a description that only "
           "says it carries the metric out, the milestone `carries-out-metric`) needs its own description, approach, measures of success and milestones, or its "
           "metric should name a way of measuring that has them in `measuring_solution_ids` with its own `parameters` (waive as the solution id).",
    "S72": "Advisory: a metric traces back. Every metric names where its numbers and its way of measuring come from: a measuring solution (`measuring_solution_ids`) or a parent metric "
           "(`parent_metric_ids`), and one with a literal pass bar in its cascade (`min-pass-rate=`, `floor=`) names the measuring solution that bar comes from (waive as the metric id, or "
           "override it with `esoi override-finding S72 METRIC_ID --why TEXT`, a person only).",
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
    for metric in ctx.registry.metrics:   # S72: a metric traces back (decided, Joshua 2026-12-19): it names a measuring solution or a parent metric
        mid = metric.get("metric_id", "")
        names = (metric.get("measuring_solution_ids") or "").strip() or (metric.get("parent_metric_ids") or "").strip()
        literal = any(token in (metric.get("cascading_conditionals") or "") for token in ("min-pass-rate=", "floor="))
        if mid and not names and not ctx.waived("S72", mid):
            ctx.advisory.append(f"S72 {mid}: the metric traces back to no measuring solution and no parent metric" + (", and its cascade has a literal pass bar" if literal else "") +
                                "; next: name the measuring solution its way of measuring comes from (`esoi specs set METRIC measuring_solution_ids ID --by person`), or override this finding as the owner")
    for row in ctx.registry.solutions + ctx.registry.specifications:
        sid = row.get("solution_id", "")
        fields = measuring.placeholder_fields(row)
        if fields and not ctx.waived("S68", sid):
            ctx.advisory.append(f"S68 {sid}: {', '.join(fields)} still hold the fixed sentences a migration wrote; write them for what {sid} measures, "
                                "or name a way of measuring that has them in the metric's measuring_solution_ids")
    return []


READS = frozenset({"records", "config"})
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
