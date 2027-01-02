"""The files an arm's cases read when they ran, compared with what those files hold now: a changed data file changes the result, whether or not anybody listed it.

``esoi run`` notes them in the log of runs (``measurement_harness.seen_inputs``), with a digest of each. Without that log (another machine) nothing is added to the staleness rule."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List, Tuple

from esoi.optimization.when_metrics_are_run import run_log
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import git_changes
from esoi.structure.intent_registry.config import Config

READ: Dict[Tuple[str, int, int], Tuple[Dict, Dict]] = {}
WHY = "read by its cases when it ran"


def noted(config: Config) -> Tuple[Dict, Dict]:
    """``({(component, arm): {case: (commit it ran at, {file: digest then})}}, {(component, arm, sample): {case}})`` from the newest outcome of each case, in the order the cases
    last ran, and the cases of each sample's last finished run (all it ever ran while none has finished), read again only when the log changed."""
    path = config.root / config.runs_log
    try:
        info = path.stat()
    except OSError:
        return {}, {}
    key = (str(path), info.st_mtime_ns, info.st_size)
    if key not in READ:
        newest: Dict[Tuple[str, str], Dict[str, run_log.Entry]] = {}
        chosen: Dict[Tuple[str, str, str], set] = {}
        running: Dict[str, set] = {}
        for entry in run_log.read(path):
            if entry["kind"] == "end" and entry.get("status") == "done" and running.get(entry["run_id"]):
                # a sample may draw other cases each time: what it stands on is its last finished run
                chosen[(entry["component"], entry["impl"], entry.get("sample") or "")] = running.pop(entry["run_id"])
            if entry["kind"] != "case":
                continue
            arm = (entry["component"], entry["impl"])
            chosen.setdefault((*arm, entry.get("sample") or ""), set()).add(entry["case_id"])
            running.setdefault(entry["run_id"], set()).add(entry["case_id"])
            if entry.get("status") != "reused" and '"inputs"' in (entry.get("row") or ""):
                held_by_case = newest.setdefault(arm, {})
                held_by_case.pop(entry["case_id"], None)      # put last again
                held_by_case[entry["case_id"]] = entry
        READ[key] = ({arm: {case: (entry["git_sha"], run_log.stored_row(entry).get("inputs") or {}) for case, entry in entries.items()} for arm, entries in newest.items()}, chosen)
    return READ[key]


def read_by(config: Config, component: str, impl: str, sample: str = "") -> Dict[str, Tuple[str, str]]:
    """``{file: (its digest then, the commit it ran at)}`` for the cases a row of ``sample`` stands on (all of the arm's when it names none that ran). Where cases held different content
    of one file, the one that ran last speaks."""
    cases, chosen = noted(config)
    held = cases.get((component, impl), {})
    own = chosen.get((component, impl, sample)) if sample else None
    return {file: (str(digest), sha) for case, (sha, files) in held.items() if not own or case in own for file, digest in files.items()}


def changed(config: Config, component: str, impl: str, sha: str, until: str = "", sample: str = "") -> List[str]:
    """The files the arm's cases read that are not what they were. For a range of commits git alone says so; for today the digest does, except that a change before ``sha`` (one that a person attested) counts no more."""
    from esoi.optimization.measurement_harness.seen_inputs import digest_of, of_the_system
    files, base = read_by(config, component, impl, sample), sha.removesuffix("-dirty")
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
