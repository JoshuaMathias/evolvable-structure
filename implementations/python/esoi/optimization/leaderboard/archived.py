"""Archived implementations: the arms no longer under consideration (``archived`` on ``implementations.csv``, ``records.is_archived``).

The cascade's decision, the tiers and the stale rerun plan leave them out, and rule S33 reports a solution whose ``selected`` is archived. An
arm is matched by name: it is archived when every implementation record naming it is archived, so an archived arm of one solution does not hide
an active arm of the same name elsewhere. The tiers decide per solution instead (``tiers.resolve``), so a gate never takes another solution's
record for this one's. A new implementations.csv file appears here in a later process (the file list is found once per process)."""
from __future__ import annotations

from pathlib import Path
from typing import Dict, FrozenSet, Optional, Tuple

from esoi.structure.intent_registry.records import is_archived

KNOWN: Dict[Tuple[str, Tuple], FrozenSet[str]] = {}   # (project root, records signature) -> archived arm names
FILES: Dict[str, Tuple[str, ...]] = {}                 # project root -> its implementations.csv files, found once per process


def arm_of(implementation_id: str) -> str:
    return (implementation_id or "").rsplit(":", 1)[-1].strip()


def from_rows(rows) -> FrozenSet[str]:
    """The arm names every one of whose implementation records is archived."""
    archived = {arm_of(r.get("implementation_id", "")) for r in rows if is_archived(r)}
    active = {arm_of(r.get("implementation_id", "")) for r in rows if not is_archived(r)}
    return frozenset(archived - active - {""})


def signature(config) -> Tuple:
    """What the records of the project look like on disk: each implementations file and when it changed."""
    key = str(config.root)
    if key not in FILES:
        roots = [p for p in (getattr(config, "structure", None), config.root / config.package_dir) if p and p.exists()]
        FILES[key] = tuple(sorted({str(p) for root in roots for p in root.rglob("implementations.csv")}))
    return tuple((path, Path(path).stat().st_mtime_ns if Path(path).exists() else 0) for path in FILES[key])


def archived_arms(config, loaded=None) -> FrozenSet[str]:
    """The archived arm names of the project, read from the records (``loaded`` when given) and remembered until the records change."""
    if loaded is not None:
        return from_rows(loaded.implementations)
    key = (str(config.root), signature(config))
    if key not in KNOWN:
        from esoi.structure.intent_registry import registry as registry_module
        KNOWN[key] = from_rows(registry_module.load(config).implementations)
    return KNOWN[key]


def considered(config, solution_id: str, loaded=None) -> int:
    """How many implementations of the solution are under consideration (recorded and not archived)."""
    if loaded is None:
        from esoi.structure.intent_registry import registry as registry_module
        loaded = registry_module.load(config)
    return sum(1 for r in loaded.implementations if r.get("solution_id") == solution_id and not is_archived(r))


def without_archived(config, history: Dict, keep: Optional[str] = "") -> Dict:
    """``history`` ({arm: rows}) without the archived arms (``keep`` stays whatever it is, so a report can still name it)."""
    gone = archived_arms(config)
    return {arm: rows for arm, rows in history.items() if arm not in gone or arm == keep} if gone else history
