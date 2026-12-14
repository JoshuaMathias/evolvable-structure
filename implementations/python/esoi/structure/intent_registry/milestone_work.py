"""Work logged toward a milestone: the latest actor's own account of the latest work, and the artifacts it last edited or monitored toward it.

Kept beside the specifications they concern, but not part of them (the author's decision, 2026-12-14): a milestone's specification (its sentence, metric
and tier) is the stable part several things depend on, while what was last done toward it changes with every piece of work. Writing it into the solution's
row would change the row's hash on every piece of work, so it would mark the row's ratings and results stale, churn the generated pages, and collide with
``human_written_fields`` protection, for something that is state about work, like a recorded result or a correction, not specification.

One table per folder that holds the ``solutions.csv`` of the solutions it concerns: ``milestone_work.csv``, one row per milestone id
(``<solution id>#<key>``: ``esoi.structure.intent_registry.milestones``), columns ``milestone_id``, ``latest_work``, ``latest_artifacts``, ``by``, ``at``.
A write rewrites the row whole (never appended: git keeps the history). ``latest_artifacts`` is in exactly the format the ``artifacts`` field already
reads and writes: entries joined by ``;``, each a reference or ``reference | note`` (``esoi.structure.intent_registry.artifacts``). ``by`` is ``ai`` or
``person``, ``at`` a date or date and minute; both are set automatically by ``write``.

Excluded from every specification hash, from ``human_written_fields`` (either kind of actor rewrites it without ``--replace-human``) and from the SPECS.md
pages (so logging work never makes a page or a result out of date; rule S67 is the only check that reads it). Standard library only.
"""
from __future__ import annotations

import datetime
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional

from esoi.structure.intent_registry.tables import read_csv, write_csv

FILE = "milestone_work.csv"
HEADER = ("milestone_id", "latest_work", "latest_artifacts", "by", "at")


@dataclass(frozen=True)
class Work:
    milestone_id: str
    latest_work: str = ""
    latest_artifacts: str = ""
    by: str = ""
    at: str = ""


def read(folder: Path) -> Dict[str, Work]:
    """``{milestone id: Work}`` of one folder's table; empty when it has none."""
    path = Path(folder) / FILE
    if not path.is_file():
        return {}
    return {r.get("milestone_id", "").strip(): Work(r.get("milestone_id", "").strip(), r.get("latest_work", ""), r.get("latest_artifacts", ""),
                                                     r.get("by", ""), r.get("at", "")) for r in read_csv(path) if r.get("milestone_id", "").strip()}


def of(folder: Optional[Path], milestone_id: str) -> Optional[Work]:
    return read(folder).get(milestone_id) if folder is not None else None


def moment(now: Optional[datetime.datetime] = None) -> str:
    """The current moment as ``at`` is written (a date and minute)."""
    return (now or datetime.datetime.now()).strftime("%Y-%m-%dT%H:%M")


def to_remote(folder: Path, milestone_ids) -> Dict[str, Dict[str, str]]:
    """The table as its own remote item, keyed by milestone id (``docs/reference/milestones-and-tasks.md`` "Through a remote adapter"): one dict of
    ``latest_work``, ``latest_artifacts``, ``by`` and ``at`` for each id of ``milestone_ids`` that has a logged row. What the other system's own notes
    or updates on the goal it maps that milestone to map to and from."""
    found = read(folder)
    return {mid: {"latest_work": found[mid].latest_work, "latest_artifacts": found[mid].latest_artifacts, "by": found[mid].by, "at": found[mid].at}
            for mid in milestone_ids if mid in found}


def write(folder: Path, milestone_id: str, by: str, latest_work: Optional[str] = None, latest_artifacts: Optional[str] = None,
         at: Optional[str] = None) -> Work:
    """Rewrite one milestone's row whole: ``None`` keeps what is already there for that field, an empty string clears it. Stamps ``by`` and ``at``
    (the current moment, unless given) whichever of the two fields is written."""
    found = read(folder)
    before = found.get(milestone_id, Work(milestone_id))
    after = Work(milestone_id, before.latest_work if latest_work is None else latest_work,
                 before.latest_artifacts if latest_artifacts is None else latest_artifacts, by, at or moment())
    found[milestone_id] = after
    write_csv(Path(folder) / FILE, list(HEADER), [{"milestone_id": w.milestone_id, "latest_work": w.latest_work,
                                                   "latest_artifacts": w.latest_artifacts, "by": w.by, "at": w.at} for w in found.values()])
    return after
