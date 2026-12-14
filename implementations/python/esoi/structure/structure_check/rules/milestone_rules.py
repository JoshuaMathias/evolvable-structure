"""The rule about structured milestones: S66 (they can be read and name real metrics and tiers).

A solution's ``milestones`` cell is a list of keyed milestones (``esoi.structure.intent_registry.milestones``). A cell still in the older prose form
(``1. text [met: DATE] 2. text``) keeps validating until ``esoi milestones migrate`` converts it, so a repository moves one solution or the whole tree at its own pace (`esoi next` and `esoi milestones migrate` say which cells are still prose).
"""
from __future__ import annotations

from typing import List, Optional

from esoi.structure.intent_registry import milestones
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S66": "A structured `milestones` cell (`key [metric=<id>@tier-<N> | met=DATE | target=DATE | archived=DATE] > key`, the owner's words in `milestones_sentence` and "
           "`milestones_end_condition` keyed by key) can be read: keys unique in the solution, every key has its sentence, `met`, `target` and `archived` are dates, and each "
           "metric a milestone names exists, is linked to the solution or reachable from its authoritative metric, and has the tier named.",
}


def tier_numbers_of(ctx: Context):
    """A function from a metric row to the tier numbers (as text, ``final`` for the final tier) its cascade has, or None when the cascade is unreadable."""
    from esoi.optimization.leaderboard import cascade_stages, tiers

    def numbers(metric) -> Optional[List[str]]:
        stages, errors = cascade_stages.load_stages(ctx.config, metric)
        if errors or not stages:
            return None
        return sorted({tiers.label(t).lower() for t in tiers.stage_tiers(stages) if t is not None}, key=lambda t: 99 if t == "final" else int(t))
    return numbers


def run(ctx: Context) -> List[str]:
    bad: List[str] = []
    numbers = tier_numbers_of(ctx)
    for row in ctx.registry.authored():
        sid = row.get("solution_id", "")
        found, problems, structured = milestones.of_row(row)
        if not structured:
            continue
        bad += [f"S66 solutions.csv {sid}: {why}" for why in problems]
        if not problems:
            bad += [f"S66 solutions.csv {why}" for why in milestones.semantic_problems(row, found, ctx.registry.metrics, numbers)]
    return bad


READS = frozenset({"records", "config", "code"})
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
