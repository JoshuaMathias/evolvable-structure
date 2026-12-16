"""The first-stage check of the one line (rule S37): call every id of a project with its example, offline, and report one outcome per id."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from esoi.runtime.assemble_by_name.build_parts import SHARED, reachable
from esoi.runtime.assemble_by_name.entry import describe, targets
from esoi.runtime.assemble_by_name.entry_outcome import classify
from esoi.runtime.assemble_by_name.entry_types import EntryError
from esoi.runtime.assemble_by_name.offline_guard import offline_guard
from esoi.runtime.assemble_by_name.project_runner import project_runner
from esoi.structure.intent_registry import intents

WORKERS_ENV = "ESOI_ENTRY_WORKERS"   # how many worker processes the check uses; 1 is one process, one id after another
WORKERS_DEFAULT = 4
TIMEOUT_ENV = "ESOI_ENTRY_TIMEOUT"   # seconds all workers together may take before their ids fail
TIMEOUT_DEFAULT = 540.0


def worker_count(workers: Optional[int] = None) -> int:
    """The number of worker processes: the argument, else ``ESOI_ENTRY_WORKERS``, else min(4, cpu count); at least 1."""
    if workers is None:
        given = os.environ.get(WORKERS_ENV, "").strip()
        workers = int(given) if given.isdigit() else min(WORKERS_DEFAULT, os.cpu_count() or 1)
    return max(1, workers)


def check_entries(root: Path, workers: Optional[int] = None, only: Optional[Sequence[str]] = None) -> List[Dict[str, Any]]:
    """Call every id of the project's one line with its example under ``environ={}`` and no network: one row per id with
    ``outcome``: ok (a value of the declared kind came back), pending-key, pending-install or pending-network (it named the key, install or network need that
    would let it run), needs-option (it asks the caller for an option or an object: no default fills the seat), load-error (an
    arm cannot be loaded), live-attempt (it reached for the network or a program nothing declared), no-entry (no interface,
    kind, entry or example) or fail (it raised anything else). Only the first three answer. With several workers the ids are split
    over fresh interpreters (ids that share parts go to the same one); the rows come back in the order of one process.
    ``only`` limits the check to those ids."""
    os.environ["ESOI_IN_ENTRY_CHECK"] = "1"   # an entry that runs `esoi check` does not start this check again (rule S37)
    count = worker_count(workers)
    if count > 1 and only is None:
        with intents.session():   # finding the specification folders globs the tree, and sorting the ids into workers asks for them hundreds of times
            return check_in_workers(root, count)
    offline_guard()
    SHARED.clear()
    run_one = project_runner(root)
    out: List[Dict[str, Any]] = []
    try:
        with intents.session():   # the specification folders are found once for every id (finding them globs the tree; an entry check edits no specifications)
            check_each(run_one, out, only)
    finally:
        SHARED.clear()
    return out


def check_each(run_one, out: List[Dict[str, Any]], only: Optional[Sequence[str]] = None) -> None:
    """Call each id of the project (or only those named) and append its row to ``out``."""
    for target, level, kind, example in targets(run_one.assembler):
        if only is not None and target not in only:
            continue
        row: Dict[str, Any] = {"id": target, "level": level, "kind": kind, "reasons": []}
        if not kind or example is None:
            row.update(outcome="no-entry", detail="declare kind=, entry= and example= on its @solution" if not kind else "no example input")
        else:
            try:
                value = run_one(target, example, environ={})
                if kind == "store" and value is None:
                    raise EntryError("a store's query returned None")
                row.update(outcome="ok", detail=describe(value))
            except Exception as error:
                outcome, detail, reasons = classify(error)
                row.update(outcome=outcome, detail=detail, reasons=[vars(r) for r in reasons])
        out.append(row)


def group_of(run_one, target: str) -> str:
    """What ids that share heavy parts have in common: the first segment after the package of the module that declares the id's solution (an
    intent is read through its root solution), so a composite and its parts tend to land in one worker."""
    from esoi.runtime.assemble_by_name.target_lookup import declared, locate
    try:
        entry = declared(run_one.assembler, locate(run_one.assembler, target).solution_id)
        module = getattr(entry.interface, "__module__", "") if entry is not None else ""
    except Exception:    # an id that cannot be located is grouped alone; its own call reports why
        module = ""
    return ".".join(module.split(".")[:2]) or target


def weight_of(run_one, ids: List[str]) -> int:
    """How much one group builds: the number of distinct solutions its ids reach through their needs (a composite weighs what its parts do)."""
    from esoi.runtime.assemble_by_name.assembly_config import AssemblyConfig
    from esoi.runtime.assemble_by_name.target_lookup import locate
    reached = set()
    for target in ids:
        try:
            reached.update(reachable(run_one.assembler, AssemblyConfig(), locate(run_one.assembler, target).solution_id))
        except Exception:    # an id that cannot be walked weighs itself
            reached.add(target)
    return len(reached)


def partition(groups: Dict[str, List[str]], count: int, weights: Optional[Dict[str, int]] = None) -> List[List[str]]:
    """Whole groups, the heaviest first, each to the worker with the least weight so far (a group weighs its ids when no weight is given)."""
    weights = weights or {}
    bins: List[Tuple[int, List[str]]] = [(0, []) for _ in range(count)]
    for name in sorted(groups, key=lambda one: weights.get(one, len(groups[one])), reverse=True):
        index = min(range(count), key=lambda i: bins[i][0])
        bins[index] = (bins[index][0] + weights.get(name, len(groups[name])), bins[index][1] + groups[name])
    return [ids for load, ids in bins if ids]


def check_in_workers(root: Path, count: int) -> List[Dict[str, Any]]:
    """One row per id, in the order of one process, from ``count`` worker processes."""
    run_one = project_runner(root)
    listed = targets(run_one.assembler)
    groups: Dict[str, List[str]] = {}
    for target, level, kind, example in listed:
        groups.setdefault(group_of(run_one, target), []).append(target)
    bins = partition(groups, count, {name: weight_of(run_one, ids) for name, ids in groups.items()})
    env = dict(os.environ, ESOI_IN_ENTRY_CHECK="1", PYTHONPATH=os.pathsep.join(one for one in sys.path if one), **{WORKERS_ENV: "1"})   # each worker imports what this process can
    started = [(ids, subprocess.Popen([sys.executable, "-m", "esoi.runtime.assemble_by_name.entry_cli", "--json", "--only", ",".join(ids), str(root)],
                                      cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)) for ids in bins]
    deadline = time.monotonic() + float(os.environ.get(TIMEOUT_ENV, TIMEOUT_DEFAULT))
    found: Dict[str, Dict[str, Any]] = {}
    for ids, proc in started:
        found.update(worker_rows(ids, proc, max(1.0, deadline - time.monotonic())))
    rows = []
    for target, level, kind, example in listed:
        rows.append({**found[target], "level": level, "kind": kind or ""})   # a failed worker's rows know only the id
    return rows


def worker_rows(ids: List[str], proc: "subprocess.Popen[str]", seconds: float) -> Dict[str, Dict[str, Any]]:
    """The rows one worker printed, or a ``fail`` row per id saying why it did not (crash, timeout, unreadable output)."""
    try:
        stdout, stderr = proc.communicate(timeout=seconds)
        lines = [line for line in stdout.splitlines() if line.strip()]
        rows = json.loads(lines[-1]) if lines else []
        if isinstance(rows, list) and {r["id"] for r in rows} == set(ids):
            return {r["id"]: r for r in rows}
        reason = f"worker exited {proc.returncode} without a row for every id: {(stderr or stdout).strip()[-200:]}"
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.communicate()
        reason = f"worker timed out after {int(seconds)} s"
    except (ValueError, KeyError, TypeError) as error:
        reason = f"worker output unreadable ({type(error).__name__}): {error}"
    return {target: {"id": target, "level": "", "kind": "", "reasons": [], "outcome": "fail", "detail": reason[:300]} for target in ids}
