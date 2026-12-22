"""Reuse unchanged outputs: a kept output is returned only for the same solution, inputs, parameters and implementation version.

The store is one JSON file (``.esoi_cache/outputs.json`` under the project, or the folder ``ESOI_REUSE_DIR`` names). An entry is keyed by the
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

KEEP = ("never", "always", "until expiration")
STORE_ENV = "ESOI_REUSE_DIR"
STORE_FILE = "outputs.json"
DEPENDENTS: Dict[str, List[Callable[[str, str, str], None]]] = {}   # solution name -> callbacks (solution, old version, new version)


WRITING = threading.Lock()


@contextlib.contextmanager
def alone(path: Path):
    """One writer of the store at a time, among the threads of this process and, where the system has file locks, among processes: two writers would each put back a file without the other's output."""
    try:
        import fcntl
    except ImportError:
        fcntl = None      # type: ignore[assignment]
    path.parent.mkdir(parents=True, exist_ok=True)
    with WRITING, open(path.with_suffix(".lock"), "w", encoding="utf-8") as handle:
        if fcntl is not None:
            fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def digest(*parts: Any) -> str:
    return hashlib.sha256(json.dumps(parts, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")).hexdigest()[:24]


def version_of(*objects: Any) -> str:
    """The implementation version: a digest of the source of each module the given implementations (classes or functions) live in."""
    texts = []
    for each in objects:
        try:
            texts.append(Path(inspect.getsourcefile(each) or "").read_text(encoding="utf-8"))
        except (OSError, TypeError):
            texts.append(repr(each))
    return digest(*texts)[:12]


def store_path(directory: str = "", environ: Optional[Mapping[str, str]] = None) -> Path:
    env = os.environ if environ is None else environ
    return Path(directory or env.get(STORE_ENV, "") or ".esoi_cache") / STORE_FILE


def read_store(path: Path) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def lookup(solution_name: str, call_inputs: Any, call_parameters: Any, implementation_version: str, keep: str = "always",
           directory: str = "", now: Optional[datetime.datetime] = None) -> Dict[str, Any]:
    """``{outputs, reused, produced_by}``: the kept output when it was produced for these inputs, parameters and this implementation
    version and has not expired; otherwise ``reused`` is False and ``outputs`` is None. Read only."""
    if keep not in KEEP:
        raise ValueError(f"keep is one of {', '.join(KEEP)}, got {keep!r}")
    miss = {"outputs": None, "reused": False, "produced_by": ""}
    if keep == "never":
        return miss
    entry = read_store(store_path(directory)).get(digest(solution_name, call_inputs, call_parameters))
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
    with alone(path):
        held = read_store(path)
        old = held.get(key)
        held[key] = {"solution": solution_name, "implementation_version": implementation_version, "outputs": outputs,
                     "recorded": stamp.isoformat(timespec="seconds"),
                     "expiration": (stamp + datetime.timedelta(days=expiration_days)).isoformat(timespec="seconds") if expiration_days else None}
        fresh = path.with_suffix(f".{os.getpid()}.tmp")
        fresh.write_text(json.dumps(held, indent=1, sort_keys=True, ensure_ascii=False), encoding="utf-8")
        os.replace(fresh, path)      # a reader sees the old file or the new one, never half of one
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
