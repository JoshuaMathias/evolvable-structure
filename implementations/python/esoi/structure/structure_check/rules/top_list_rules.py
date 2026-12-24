"""S73, advisory: a solution in an intent's top list is connected to something, or a person marked it as a top solution.

Every solution lives underneath an intent, beside the code that carries it out; a sub-intent is the implementing intent of a solution of its parent. The
solutions an intent names as its own are few and a person chose them. A solution that sits in the intent's own list (the folder of its ``intent.csv``, or for
the top intent the package folder) while no implementation uses it, it uses no solution, no intent implements it and no metric names it as its measuring
solution, was most likely appended there when it was made and never placed: nothing shows where it fits. It is informed (never a failure) until it is placed
beside its code (``esoi specs place``), connected (``uses_solution_ids`` on the implementation that calls it), or marked by a person
(``human_written_fields`` filled on its row). There is no cap on the number of top solutions.
"""
from __future__ import annotations

from pathlib import Path
from typing import List, Set

from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.tables import calls, ids, read_csv
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S73": "Advisory: a solution in an intent's top list is connected or marked. A solution listed in an intent's own `solutions.csv` (the folder of its `intent.csv`; for the top "
           "intent, the package folder) that no implementation uses, that uses no solution, that no intent implements and that no metric names as its measuring solution, "
           "and that no person marked (`human_written_fields` empty), was likely appended there and never placed; place it beside its code (`esoi specs place`), record the "
           "call in `uses_solution_ids` of the implementation that makes it, or mark it as a top solution (waive as the solution id). The risk it mitigates: a specification "
           "that nothing connects is invisible in the diagram and the README, so it is built, kept and measured without anyone seeing where it fits.",
}


def connected(ctx: Context) -> Set[str]:
    """The solutions something uses or that use something: used by an implementation, implemented by an intent, a metric's measuring solution, or an implementation that uses one."""
    out: Set[str] = set()
    for row in ctx.registry.implementations:
        used = calls(row)   # applying an approach says how a thing is made, not where it belongs
        out.update(used)
        if used:
            out.add(row.get("solution_id", ""))
    for found in intents.discover(ctx.config):
        out.update(ids(found.row.get("implements", "")) + ids(found.row.get("uses_solution_ids", "")))
    for metric in ctx.registry.metrics:
        out.update(ids(metric.get("measuring_solution_ids", "")))
    return out


def top_lists(ctx: Context) -> List[Path]:
    """The intents' own solution lists: the folder of each ``intent.csv`` and, for the top intent, the package folder."""
    found = intents.discover(ctx.config)
    folders = [i.folder for i in found if i.intent_id]
    if ctx.config.package_dir and any(i.is_top for i in found):
        folders.append((ctx.config.root / ctx.config.package_dir))
    return folders


def run(ctx: Context) -> List[str]:
    if ctx.config.is_disabled("S73"):
        return []
    linked = connected(ctx)
    for folder in top_lists(ctx):
        for row in read_csv(folder / "solutions.csv"):
            sid = (row.get("solution_id") or "").strip()
            if not sid or sid in linked or (row.get("human_written_fields") or "").strip() or ctx.waived("S73", sid):
                continue
            ctx.advisory.append(f"S73 {sid}: in the top list of {folder.name} but nothing uses it, it uses nothing and no person marked it; next: place it beside its code "
                                "(`esoi specs place --apply`), record who calls it in `uses_solution_ids`, or mark it a top solution with `human_written_fields`")
    return []


READS = frozenset({"records", "config"})
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
