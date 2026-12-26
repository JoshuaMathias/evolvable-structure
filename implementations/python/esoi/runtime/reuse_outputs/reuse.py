"""Reuse unchanged outputs: a kept output is returned only for the same solution, inputs, parameters and implementation version.

The store is a folder with one JSON file per output (``.esoi_cache/outputs`` under the project, or in the folder ``ESOI_REUSE_DIR`` names), so a call costs the same however many are kept. An entry is keyed by the
solution name, the call's inputs and the call's parameters, and holds the implementation version that produced it. A lookup with another
version finds the entry stale and returns nothing; recording the new output replaces it and tells the dependents registered for the solution.
The interpretive framework is a parameter of every judging call, so changing one assumption changes the key and the dependent outputs are
recomputed.
"""
from __future__ import annotations

import contextlib
import datetime
import hashlib
import inspect
import json
import os
import threading
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional

from esoi.structure.intent_registry.tables import kept_here

KEEP = ("never", "always", "until expiration")
STORE_ENV = "ESOI_REUSE_DIR"
STORE = "outputs"
KEPT_DAYS = 30
DEPENDENTS: Dict[str, List[Callable[[str, str, str], None]]] = {}   # solution name -> callbacks (solution, old version, new version)


def digest(*parts: Any) -> str:
    return hashlib.sha256(json.dumps(parts, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")).hexdigest()[:24]


def version_of(*objects: Any) -> str:
    """The implementation version: a digest of the source of each module the given implementations (classes or functions) live in."""
    texts: List[str] = []
    seen = set()
    for each in objects:
        try:
            path = inspect.getsourcefile(each) or ""
            if path in seen:
                continue
            texts.append(Path(path).read_text(encoding="utf-8"))
            seen.add(path)
        except (OSError, TypeError):
            texts.append(repr(each))
    return digest(*texts)[:12]


def store_path(directory: str = "", environ: Optional[Mapping[str, str]] = None) -> Path:
    env = os.environ if environ is None else environ
    return Path(directory or env.get(STORE_ENV, "") or ".esoi_cache") / STORE


def read_entry(path: Path) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def read_store(path: Path) -> Dict[str, Any]:
    """Every kept output, by its key."""
    return {one.stem: entry for one in sorted(path.glob("*.json")) if (entry := read_entry(one))}


def forget_old(path: Path, now: float) -> None:
    """Remove the outputs kept longer than ``KEPT_DAYS``: they would be worked out again if ever asked for, and without this the folder would only grow."""
    for one in path.glob("*.json"):
        with contextlib.suppress(OSError):    # another process removed it first
            if now - one.stat().st_mtime > KEPT_DAYS * 86400:
                one.unlink()


def lookup(solution_name: str, call_inputs: Any, call_parameters: Any, implementation_version: str, keep: str = "always",
           directory: str = "", now: Optional[datetime.datetime] = None) -> Dict[str, Any]:
    """``{outputs, reused, produced_by}``: the kept output when it was produced for these inputs, parameters and this implementation
    version and has not expired; otherwise ``reused`` is False and ``outputs`` is None. Read only."""
    if keep not in KEEP:
        raise ValueError(f"keep is one of {', '.join(KEEP)}, got {keep!r}")
    miss = {"outputs": None, "reused": False, "produced_by": ""}
    if keep == "never":
        return miss
    entry = read_entry(store_path(directory) / f"{digest(solution_name, call_inputs, call_parameters)}.json")
    if not entry or entry["implementation_version"] != implementation_version:
        return miss
    expires = entry.get("expiration")
    if expires and (now or datetime.datetime.now(datetime.timezone.utc)) > datetime.datetime.fromisoformat(expires):
        return miss
    return {"outputs": entry["outputs"], "reused": True, "produced_by": entry["implementation_version"]}


def record(solution_name: str, call_inputs: Any, call_parameters: Any, implementation_version: str, outputs: Any, expiration_days: float = 0,
           directory: str = "") -> None:
    """Keep an output. Replacing an entry made by another implementation version tells the solution's registered dependents."""
    path = store_path(directory)
    key = digest(solution_name, call_inputs, call_parameters)
    stamp = datetime.datetime.now(datetime.timezone.utc)
    kept_here(path / f"{key}.json")
    old = read_entry(path / f"{key}.json")
    entry = {"solution": solution_name, "implementation_version": implementation_version, "outputs": outputs, "recorded": stamp.isoformat(timespec="seconds"),
             "expiration": (stamp + datetime.timedelta(days=expiration_days)).isoformat(timespec="seconds") if expiration_days else None}
    fresh = path / f"{key}.{os.getpid()}.{threading.get_ident()}.tmp"
    fresh.write_text(json.dumps(entry, sort_keys=True, ensure_ascii=False), encoding="utf-8")
    os.replace(fresh, path / f"{key}.json")      # a reader sees the old file or the new one, never half of one
    if key.startswith("00"):      # now and then, about once in 256 new outputs
        forget_old(path, stamp.timestamp())
    if old and old["implementation_version"] != implementation_version:
        for tell in DEPENDENTS.get(solution_name, []):
            tell(solution_name, old["implementation_version"], implementation_version)


def call(solution_name: str, call_inputs: Any, call_parameters: Any, implementation_version: str, compute: Callable[[], Any],
         keep: str = "always", expiration_days: float = 0, fresh: bool = False, directory: str = "") -> Dict[str, Any]:
    """The kept output, or ``compute()`` recorded and returned. ``fresh=True`` asks for a new output and keeps it."""
    found = lookup(solution_name, call_inputs, call_parameters, implementation_version, "never" if fresh else keep, directory)
    if found["reused"]:
        return found
    outputs = compute()
    if keep != "never":
        record(solution_name, call_inputs, call_parameters, implementation_version, outputs, expiration_days if keep == "until expiration" else 0, directory)
    return {"outputs": outputs, "reused": False, "produced_by": implementation_version}


def stale(current_versions: Mapping[str, str], directory: str = "") -> List[str]:
    """The solutions with a kept output made by an implementation version other than the current one."""
    return sorted({e["solution"] for e in read_store(store_path(directory)).values()
                   if e["solution"] in current_versions and e["implementation_version"] != current_versions[e["solution"]]})
