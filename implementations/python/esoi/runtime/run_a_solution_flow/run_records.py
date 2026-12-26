"""Records of runs, kept as data beside the kept outputs (``.esoi_cache`` in the project, or the folder ``ESOI_REUSE_DIR`` names): the failure of a solution run (solution, implementation,
a hash of the inputs, the error, when, and whether a later run of it succeeded), and the latest run of an intent's flow (``flow_runs/<intent>.json``). ``esoi next`` reads them to return the act that
recovers from a failure or resumes a run that stopped for its budget. Standard library only."""
from __future__ import annotations

import datetime
import hashlib
import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

from esoi.structure.intent_registry.tables import kept_here


def folder(root: Optional[Path] = None) -> Path:
    named = os.environ.get("ESOI_REUSE_DIR", "")
    return Path(named) if named else (Path(root) if root else Path.cwd()) / ".esoi_cache"


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")).hexdigest()[:16]


def now() -> str:
    return datetime.datetime.now().isoformat(timespec="seconds")


def read_json(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def write_json(path: Path, data: Any) -> None:
    kept_here(path).write_text(json.dumps(data, indent=1, sort_keys=True, ensure_ascii=False, default=str), encoding="utf-8")


def failures(root: Optional[Path] = None) -> List[Dict[str, Any]]:
    return read_json(folder(root) / "failures.json", [])


def record_failure(solution: str, implementation: str, inputs: Any, error: BaseException, root: Optional[Path] = None, where: str = "") -> Dict[str, Any]:
    """Write one failure record: the solution, the implementation that failed, a hash of the inputs, the error and when."""
    row = {"solution": solution, "implementation": implementation or "", "inputs_hash": digest(inputs), "error": f"{type(error).__name__}: {error}"[:300], "when": now(),
           "where": where, "resolved": ""}
    path = folder(root) / "failures.json"
    write_json(path, failures(root) + [row])
    return row


def resolve_failures(solution: str, root: Optional[Path] = None, implementation: str = "") -> None:
    """A later run of the solution succeeded: its earlier failures are resolved (only those of the implementation named, when one is)."""
    held = failures(root)
    changed = False
    for row in held:
        if row["solution"] == solution and not row["resolved"] and (not implementation or row.get("implementation", "") == implementation):
            row["resolved"], changed = now(), True
    if changed:
        write_json(folder(root) / "failures.json", held)


def unresolved(root: Optional[Path] = None, solutions: Optional[List[str]] = None) -> List[Dict[str, Any]]:
    return [r for r in failures(root) if not r["resolved"] and (solutions is None or r["solution"] in solutions)]


def flow_record(intent: str, root: Optional[Path] = None) -> Dict[str, Any]:
    return read_json(folder(root) / "flow_runs" / f"{intent}.json", {})


def write_flow_record(intent: str, record: Dict[str, Any], root: Optional[Path] = None) -> None:
    write_json(folder(root) / "flow_runs" / f"{intent}.json", record)


def mark_where(solution: str, where: str, error: BaseException, inputs: Any, root: Optional[Path] = None) -> None:
    """A flow's call failed: say where on the latest unresolved failure of the solution (``esoi.run`` already recorded it), or record it when none was."""
    held = failures(root)
    for row in reversed(held):
        if row["solution"] == solution and not row["resolved"]:
            row["where"] = where
            write_json(folder(root) / "failures.json", held)
            return
    record_failure(solution, "", inputs, error, root, where)


def record_fallback(solution: str, selected: str, ran: str, root: Optional[Path] = None, where: str = "esoi run --fallback") -> None:
    """Every time the declared implementation ran in place of the selected one (only ever asked for with --fallback), written to ``.esoi_cache/fallbacks.json``."""
    path = folder(root) / "fallbacks.json"
    write_json(path, read_json(path, []) + [{"when": now(), "solution": solution, "selected": selected, "ran": ran, "where": where}])


def fallback_count(root: Optional[Path] = None) -> int:
    return len(read_json(folder(root) / "fallbacks.json", []))
