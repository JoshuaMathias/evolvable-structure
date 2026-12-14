"""S67: a logged ``milestone_work.csv`` row still names a real, open milestone, and its ``latest_artifacts`` parses and resolves.

``milestone_work.csv`` is excluded from every other check and from the generated pages (``esoi.structure.intent_registry.milestone_work``); this is the
one rule that reads it, so a row that has fallen out of step with the milestones it logs work against is still found.
"""
from __future__ import annotations

from pathlib import Path
from typing import List

from esoi.structure.intent_registry import artifacts, milestone_work, milestones
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S67": "A `milestone_work.csv` row's `milestone_id` names a milestone that still exists and is open (one whose milestone was removed or "
           "archived, or never existed, is reported for removal), and its `latest_artifacts` parses by the artifacts format, each path entry "
           "resolving (a URL or a command is always allowed, since neither is a repository path).",
}


def run(ctx: Context) -> List[str]:
    from esoi.structure.intent_registry import intents
    open_ids = set()
    for row in ctx.registry.authored():
        found, _, structured = milestones.of_row(row)
        if structured:
            open_ids |= {milestones.milestone_id(row.get("solution_id", ""), m.key) for m in found if m.open}
    bad: List[str] = []
    for _, folder in intents.folders(ctx.config):
        path = Path(folder) / milestone_work.FILE
        if not path.is_file():
            continue
        rel = str(path.relative_to(ctx.config.root))
        for mid, work in milestone_work.read(folder).items():
            if mid not in open_ids:
                bad.append(f"S67 {rel} {mid}: names no open milestone (removed, archived or never existed); the row may be removed")
                continue
            missing = artifacts.unresolved(work.latest_artifacts, lambda p: (Path(ctx.config.root) / p).exists())
            if missing:
                bad.append(f"S67 {rel} {mid}: latest_artifacts path {missing!r} does not exist")
    return bad


READS = frozenset({"records", "config", "tree"})
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
