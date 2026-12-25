"""The first-stage check of the one line (rule S37): call every id of a project with its example, offline, and report one outcome per id."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.runtime.assemble_by_name import entry_trace
from esoi.runtime.assemble_by_name.assembly_config import AssemblyConfig
from esoi.runtime.assemble_by_name.build_parts import SHARED, reachable
from esoi.runtime.assemble_by_name.entry import describe, targets
from esoi.runtime.assemble_by_name.entry_outcome import classify
from esoi.runtime.assemble_by_name.entry_types import EntryError
from esoi.runtime.assemble_by_name.offline_guard import offline_guard
from esoi.runtime.assemble_by_name.pending_needs import PENDING
from esoi.runtime.assemble_by_name.project_runner import project_runner
from esoi.structure.intent_registry import config as config_module, intents

WORKERS_ENV = "ESOI_ENTRY_WORKERS"   # how many worker processes the check uses; 1 is one process, one id after another
WORKERS_DEFAULT = 4
TIMEOUT_ENV = "ESOI_ENTRY_TIMEOUT"   # seconds all workers together may take before their ids fail
TIMEOUT_DEFAULT = 540.0
FEW, SHORT = 12, 4.0   # fewer ids than this, which took less than these seconds together, run in one process: the workers would each load the project for a handful


def worker_count(workers: Optional[int] = None) -> int:
    """The number of worker processes: the argument, else ``ESOI_ENTRY_WORKERS``, else min(4, cpu count); at least 1."""
    if workers is None:
        given = os.environ.get(WORKERS_ENV, "").strip()
        workers = int(given) if given.isdigit() else min(WORKERS_DEFAULT, os.cpu_count() or 1)
    return max(1, workers)


def check_entries(root: Path, workers: Optional[int] = None, only: Optional[Sequence[str]] = None, among: Optional[Mapping[str, float]] = None,
                  trace: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
    """Call every id of the project's one line with its example under ``environ={}`` and no network: one row per id with
    ``outcome``: ok (a value of the declared kind came back), pending-key, pending-install or pending-network (it named the key, install or network need that
    would let it run), needs-option (it asks the caller for an option or an object: no default fills the seat), load-error (an
    arm cannot be loaded), live-attempt (it reached for the network or a program nothing declared), no-entry (no interface,
    kind, entry or example) or fail (it raised anything else). Only the first three answer. With several workers the ids are split
    over fresh interpreters (ids that share parts go to the same one); the rows come back in the order of one process.
    ``only`` limits the check to those ids in this process, ``among`` to those ids, each with the seconds it took the last time, in as many processes as that is worth. With ``trace`` each row also says what the
    id rests on (``used``, see ``entry_trace``; absent where Python can't tell), and ``trace`` is filled with what loading the project did."""
    os.environ["ESOI_IN_ENTRY_CHECK"] = "1"   # an entry that runs `esoi check` does not start this check again (rule S37)
    count = worker_count(workers)
    if among is not None and len(among) < FEW and sum(among.values()) < SHORT:
        only = list(among)
    if count > 1 and only is None:
        with intents.session():   # finding the specification folders globs the tree, and sorting the ids into workers asks for them hundreds of times
            return check_in_workers(root, count, among, trace)
    offline_guard()
    SHARED.clear()
    PENDING.clear()
    if trace is not None:
        entry_trace.start(root, package_folder(root))
    run_one = project_runner(root)
    out: List[Dict[str, Any]] = []
    try:
        with intents.session():   # the specification folders are found once for every id (finding them globs the tree; an entry check edits no specifications)
            check_each(run_one, out, only)
        if trace is not None and entry_trace.ROOTS:
            merge_loading(trace, entry_trace.loaded())
    finally:
        entry_trace.stop()
        SHARED.clear()
        PENDING.clear()
    return out


def package_folder(root: Path) -> Path:
    cfg = config_module.load(root / "esoi.toml")
    return root / (cfg.package_dir or ".")


def merge_loading(trace: Dict[str, Any], found: Dict[str, Any]) -> None:
    """Add what one process saw while loading to what the others saw."""
    for part in ("ran", "imports"):
        mine = trace.setdefault(part, {})
        for file, names in found[part].items():
            held = mine.setdefault(file, [])
            held += [one for one in names if one not in held]
    trace["files"] = sorted({*trace.get("files", []), *found["files"]})


def check_each(run_one, out: List[Dict[str, Any]], only: Optional[Sequence[str]] = None) -> None:
    """Call each id of the project (or only those named) and append its row to ``out``."""
    listed = targets(run_one.assembler)
    records: Dict[str, Any] = {}
    for target, level, kind, example in listed:
        if only is not None and target not in only:
            continue
        row: Dict[str, Any] = {"id": target, "level": level, "kind": kind, "reasons": []}
        if not kind or example is None:
            row.update(outcome="no-entry", detail="declare kind=, entry= and example= on its @solution" if not kind else "no example input")
        else:
            began = time.monotonic()
            with entry_trace.recording() as records[target]:
                try:
                    value = run_one(target, example, environ={})
                    if kind == "store" and value is None:
                        raise EntryError("a store's query returned None")
                    row.update(outcome="ok", detail=describe(value))
                except Exception as error:
                    outcome, detail, reasons = classify(error)
                    row.update(outcome=outcome, detail=detail, reasons=[vars(r) for r in reasons])
            row["seconds"] = round(time.monotonic() - began, 3)
        out.append(row)
    if entry_trace.ROOTS:    # after the last id, because a later one may show what a function that ran earlier rests on
        entry_trace.note_decorated()
        for row in out:
            if row["id"] in records:
                row["used"] = entry_trace.rested_on(records[row["id"]])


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
    from esoi.runtime.assemble_by_name.target_lookup import locate
    reached = set()
    for target in ids:
        try:
            reached.update(reachable(run_one.assembler, AssemblyConfig(), locate(run_one.assembler, target).solution_id))
        except Exception:    # an id that cannot be walked weighs itself
            reached.add(target)
    return len(reached)


def partition(groups: Dict[str, List[str]], count: int, weights: Optional[Mapping[str, float]] = None) -> List[List[str]]:
    """Whole groups, the heaviest first, each to the worker with the least weight so far (a group weighs its ids when no weight is given)."""
    weights = weights or {}
    bins: List[Tuple[float, List[str]]] = [(0, []) for _ in range(count)]
    for name in sorted(groups, key=lambda one: weights.get(one, len(groups[one])), reverse=True):
        index = min(range(count), key=lambda i: bins[i][0])
        bins[index] = (bins[index][0] + weights.get(name, len(groups[name])), bins[index][1] + groups[name])
    return [ids for load, ids in bins if ids]


def check_in_workers(root: Path, count: int, among: Optional[Mapping[str, float]] = None, trace: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
    """One row per id (of ``among`` when given), in the order of one process, from ``count`` worker processes."""
    run_one = project_runner(root)
    listed = [row for row in targets(run_one.assembler) if among is None or row[0] in among]
    groups: Dict[str, List[str]] = {}
    for target, level, kind, example in listed:
        groups.setdefault(group_of(run_one, target), []).append(target)
    if among is None:
        weights = {name: float(weight_of(run_one, ids)) for name, ids in groups.items()}
    else:    # what they took the last time says it better, and an id that takes long is not held up by its group
        groups = {**{name: short for name, ids in groups.items() if (short := [one for one in ids if among[one] < SHORT])}, **{f"id {one}": [one] for one in among if among[one] >= SHORT}}
        weights = {name: sum(among[one] for one in ids) for name, ids in groups.items()}
    bins = partition(groups, count, weights)
    env = dict(os.environ, ESOI_IN_ENTRY_CHECK="1", PYTHONPATH=os.pathsep.join(one for one in sys.path if one), **{WORKERS_ENV: "1"})   # each worker imports what this process can
    started = [(ids, subprocess.Popen([sys.executable, "-m", "esoi.runtime.assemble_by_name.entry_cli", "--json", *(["--trace"] if trace is not None else []), "--only", ",".join(ids), str(root)],
                                      cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)) for ids in bins]
    deadline = time.monotonic() + float(os.environ.get(TIMEOUT_ENV, TIMEOUT_DEFAULT))
    found: Dict[str, Dict[str, Any]] = {}
    for ids, proc in started:
        found.update(worker_rows(ids, proc, max(1.0, deadline - time.monotonic()), trace))
    rows = []
    for target, level, kind, example in listed:
        rows.append({**found[target], "level": level, "kind": kind or ""})   # a failed worker's rows know only the id
    return rows


def worker_rows(ids: List[str], proc: "subprocess.Popen[str]", seconds: float, trace: Optional[Dict[str, Any]] = None) -> Dict[str, Dict[str, Any]]:
    """The rows one worker printed, or a ``fail`` row per id saying why it did not (crash, timeout, unreadable output)."""
    try:
        stdout, stderr = proc.communicate(timeout=seconds)
        lines = [line for line in stdout.splitlines() if line.strip()]
        rows = json.loads(lines[-1]) if lines else []
        if trace is not None and isinstance(rows, dict):
            if rows["loading"]:
                merge_loading(trace, rows["loading"])
            rows = rows["rows"]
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
