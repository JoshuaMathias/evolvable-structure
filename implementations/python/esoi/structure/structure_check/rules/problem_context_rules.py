"""S74, advisory: what a problem's recorded signals leave open. It informs and never fails, and it never asks for an item: an empty context is an honest answer.

A written ``context`` is read for what would make it mislead: an item no one could trace (no date or no source), a date after today, one event written twice, a quote
the intent's background does not hold, and a problem whose newest signal is old. For the whole project it says once how many problems rest on recorded signals.
"""
from __future__ import annotations

from datetime import date
from typing import List

from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S74": "Advisory: a problem's context holds real signals a reader can trace. Each item of a problem's `context` is asked for its date and source when one is missing, and a date "
           "after today, one event written twice, a quote that the intent's background does not hold and a newest signal older than `stale_after_days` (180, set in "
           "`[rules.S74]`) are informed (waive as the problem id). An empty context is never informed problem by problem: a foreseen problem has no signal yet. One line "
           "says how many of the project's problems rest on recorded signals (waive as `set`).",
}


def run(ctx: Context) -> List[str]:
    if ctx.config.is_disabled("S74"):
        return []
    from esoi.understanding.problem_context.interface import grounded
    found = [p for report in grounded(ctx.config, today=date.today()).values() for p in report["problems"]]
    for p in found:
        if p["questions"] and not ctx.waived("S74", p["problem_id"]):
            ctx.advisory.append(f"S74 {p['problem_id']}: {'; '.join(p['questions'])}")
    without = sum(p["state"] == "assumed" for p in found)
    if found and without and not ctx.waived("S74", "set"):
        ctx.advisory.append(f"S74 set: {len(found) - without} of {len(found)} problems record a real signal that suggests them; next: when the problems are next reviewed, gather what "
                            "happened first and let it suggest the set (`esoi problem-context`); leave a foreseen problem's context empty")
    return []


READS = None   # the age of a signal depends on today's date, which no kind of input covers, so the group always runs
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
