"""Archived implementations: the ones no longer under consideration (``archived`` on ``implementations.csv``, ``records.is_archived``).

The tiers refuse them, decided per solution (``tiers.resolve``). The cascade's choice, rule S10 and the stale rerun plan leave out an arm of a
component when every implementation specification naming that arm, among the solutions whose metrics run the component, is archived
(``component_archived``); rule S33 reports a solution whose ``selected`` is archived. Specifications are read again whenever a specification file changes."""
from __future__ import annotations

from pathlib import Path
from typing import Dict, FrozenSet, Optional, Tuple

from esoi.structure.intent_registry.specs import is_archived, is_baseline

KNOWN: Dict[Tuple, FrozenSet[str]] = {}   # (project root, component, specifications signature) -> archived arm names


def arm_of(implementation_id: str) -> str:
    return (implementation_id or "").rsplit(":", 1)[-1].strip()


def from_rows_by(rows, predicate) -> FrozenSet[str]:
    """The arm names every one of whose implementation specifications satisfies ``predicate``."""
    matched = {arm_of(r.get("implementation_id", "")) for r in rows if predicate(r)}
    other = {arm_of(r.get("implementation_id", "")) for r in rows if not predicate(r)}
    return frozenset(matched - other - {""})


def from_rows(rows) -> FrozenSet[str]:
    """The arm names every one of whose implementation specifications is archived."""
    return from_rows_by(rows, is_archived)


def signature(config, name: str = "implementations.csv") -> Tuple:
    """Each specification file of that name in the project and when it changed (found afresh on every call, a few milliseconds; once in a snapshot)."""
    from esoi.structure.intent_registry.tables import once_per_snapshot
    return once_per_snapshot(("archived signature", str(config.root), name), lambda: signature_now(config, name))


def signature_now(config, name: str) -> Tuple:
    roots = [p for p in (getattr(config, "structure", None), config.root / config.package_dir) if p and p.exists()]
    found = sorted({p for root in roots for p in root.rglob(name)})
    return tuple((str(p), p.stat().st_mtime_ns) for p in found)


def owners_of(config, loaded, component: str) -> set:
    """The solutions whose metrics run ``component``."""
    from esoi.structure.intent_registry.registry import harness_arms
    from esoi.structure.intent_registry.tables import ids
    return {sid for m in loaded.metrics if component in [c for c, _ in harness_arms(config, m.get("command", ""))]
            for sid in ids(m.get("solution_ids", ""))}


def component_archived(config, component: str, loaded=None) -> FrozenSet[str]:
    """The archived arm names of a component, from the specifications of the solutions whose metrics run it."""
    key = (str(config.root), component, signature(config))
    if loaded is not None or key not in KNOWN:
        from esoi.structure.intent_registry import registry as registry_module
        records = loaded or registry_module.load_shared(config)
        owners = owners_of(config, records, component)
        found = from_rows([r for r in records.implementations if r.get("solution_id") in owners])
        if loaded is not None:
            return found
        KNOWN[key] = found
    return KNOWN[key]


def component_baseline(config, component: str, loaded=None) -> FrozenSet[str]:
    """The baseline arm names of a component (``records.is_baseline``), from the specifications of the solutions whose metrics run it: never
    computed a decision's winner or leader, though still comparable in the standings a decision is read from."""
    from esoi.structure.intent_registry import registry as registry_module
    records = loaded or registry_module.load_shared(config)
    owners = owners_of(config, records, component)
    return from_rows_by([r for r in records.implementations if r.get("solution_id") in owners], is_baseline)


def archived_arms(config, loaded=None) -> FrozenSet[str]:
    """Every archived arm name of the project (an arm is archived when every specification naming it is): for the stale rerun plan and rule S33."""
    if loaded is None:
        from esoi.structure.intent_registry import registry as registry_module
        loaded = registry_module.load(config)
    return from_rows(loaded.implementations)


def considered(config, solution_id: str, loaded=None) -> int:
    """How many implementations of the solution are under consideration (recorded and not archived)."""
    if loaded is None:
        from esoi.structure.intent_registry import registry as registry_module
        loaded = registry_module.load(config)
    return sum(1 for r in loaded.implementations if r.get("solution_id") == solution_id and not is_archived(r))


def without_archived(config, history: Dict, keep: Optional[str] = "", component: str = "") -> Dict:
    """``history`` ({arm: rows}) without the component's archived arms (``keep`` stays whatever it is, so a report can still name it)."""
    gone = component_archived(config, component) if component else frozenset()
    return {arm: rows for arm, rows in history.items() if arm not in gone or arm == keep} if gone else history
