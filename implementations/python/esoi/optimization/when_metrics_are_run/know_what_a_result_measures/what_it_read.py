"""The files an arm's cases read when they ran, compared with what those files hold now: a changed data file changes the result, whether or not anybody listed it.

``esoi run`` notes them in the log of runs (``measurement_harness.seen_inputs``), with a digest of each. Without that log (another machine) nothing is added to the staleness rule."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List, Tuple

from esoi.optimization.when_metrics_are_run import run_log
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import git_changes
from esoi.structure.intent_registry.config import Config

READ: Dict[Tuple[str, int, int], Dict[Tuple[str, str], Dict[str, Tuple[str, str]]]] = {}
WHY = "read by its cases when it ran"


def noted(config: Config) -> Dict[Tuple[str, str], Dict[str, Tuple[str, str]]]:
    """``{(component, arm): {file: (its digest then, the commit it ran at)}}`` from the newest outcome of each case, read again only when the log changed.
    Where cases held different content of one file, the case that ran last speaks: a tier run again on the changed file is not out of date because of cases that have not run since."""
    path = config.root / config.runs_log
    try:
        info = path.stat()
    except OSError:
        return {}
    key = (str(path), info.st_mtime_ns, info.st_size)
    if key not in READ:
        newest: Dict[Tuple[str, str], Dict[str, run_log.Entry]] = {}
        for entry in run_log.read(path):
            if entry["kind"] == "case" and entry.get("status") != "reused" and '"inputs"' in (entry.get("row") or ""):
                held_by_case = newest.setdefault((entry["component"], entry["impl"]), {})
                held_by_case.pop(entry["case_id"], None)      # put last again: the cases stand in the order they last ran
                held_by_case[entry["case_id"]] = entry
        READ[key] = {arm: {file: (str(held), entry["git_sha"]) for entry in entries.values() for file, held in (run_log.stored_row(entry).get("inputs") or {}).items()}
                     for arm, entries in newest.items()}
    return READ[key]


def changed(config: Config, component: str, impl: str, sha: str, until: str = "") -> List[str]:
    """The files the arm's cases read that are not what they were. For a range of commits git alone says so; for today the digest does, except that a change before ``sha`` (one that a person attested) counts no more."""
    from esoi.optimization.measurement_harness.seen_inputs import digest_of, of_the_system
    files, base = noted(config).get((component, impl), {}), sha.removesuffix("-dirty")
    if not files:
        return []
    if until:
        files = [p for p in files if not of_the_system(Path(os.path.normpath(config.root / p)))]
        return sorted(p for p in git_changes.compared(config.root, [base, until, "--", *files]) or {})
    differing = [p for p, (held, _) in files.items() if not of_the_system(path := Path(os.path.normpath(config.root / p))) and digest_of(path) != held]
    if not differing:
        return []
    since = git_changes.changed_since(config.root, base, differing) or []
    return sorted(p for p in differing if files[p][1].removesuffix("-dirty") == base or p in since or git_changes.object_of(config.root, f"{base}:{p}") is None)
