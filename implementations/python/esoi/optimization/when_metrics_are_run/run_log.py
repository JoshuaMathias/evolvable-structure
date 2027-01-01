"""The log of every run, finished or not: what an iteration on an implementation reads to know what to run next.

The skill says "all runs are recorded and saved even if stopped midrun" and that, while improving an implementation, the
failing cases are rerun by themselves before the whole set is. The results log (``results.csv``) holds only the runs someone
chose to record, one summary row each, and it is what the leaderboard and the cascade read. This log (``runs.csv``, beside it)
holds every run, one row per case written the moment the case finishes, so a run stopped by Ctrl-C, a model-call budget or a
crash keeps what it scored. The leaderboard and the cascade never read it; a run counts for them only when ``--record`` also
put its summary in the results log (the ``recorded`` column says which runs did).

Rows (``kind``): ``start`` when a run begins, ``case`` as each case finishes (with the scorer's row in ``row`` as JSON), and
``end`` when the run stops, with ``status`` ``done`` or ``stopped: <why>``. A run killed without a chance to write ``end`` shows as
a ``start`` and cases with no ``end``, which also means stopped.

A case row also keeps, in ``row``, the digest of the case as written (``case_sha``) and the version it ran on (``version``), so the history of a case
outlives a change to the other cases of its file and to the implementation. Rows written before that are matched by ``cases_sha`` and ``git_sha``.

Three readers use it, all with no model call:

  * ``case_history``: every outcome of each case in order, which decides what a tier runs next (``tier_plan``);

  * ``failed_cases``: the cases whose latest outcome for the arm (on these cases) is a failure, for ``esoi run --failed``;
  * ``reusable``: the outcome each case already has for the same arm, cases and code version, so a later cascade stage does not rerun a case the earlier stage already ran (a changed
    implementation has another version, so nothing is reused then). For a recorded run it is the first one: a later try of a failure is a way to see progress and never counts.
"""
from __future__ import annotations

import csv
import datetime
import io
import itertools
import json
import os
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from esoi.optimization.when_metrics_are_run.tier_plan import History, Outcome
from esoi.structure.intent_registry.tables import append_log, read_log

COLUMNS = ["run_id", "kind", "date", "component", "impl", "cases_sha", "git_sha", "sample", "recorded", "case_id", "ok",
           "calls", "tokens_in", "tokens_out", "cost_usd", "seconds", "status", "row"]
Entry = Dict[str, str]


RUNS = itertools.count(1)   # one process can start two runs within a second


def new_run_id() -> str:
    return f"{time.strftime('%Y%m%dT%H%M%S', time.gmtime())}-{os.getpid()}-{next(RUNS)}"


def read(path: Path) -> List[Entry]:
    """Every entry in file order; a repeated header line or a half-written line (which is told of) is not an entry."""
    return [r for r in read_log(path) if r.get("run_id") and r.get("run_id") != "run_id"]


def append(path: Path, entry: Dict[str, Any]) -> None:
    """Add one entry with a single ``O_APPEND`` write, so two runs logging together do not interleave inside a line."""
    path = Path(path)
    fresh = not path.is_file() or path.stat().st_size == 0
    out = io.StringIO()
    writer = csv.DictWriter(out, COLUMNS, lineterminator="\n")
    if fresh:
        writer.writeheader()
    writer.writerow({name: "" if entry.get(name) is None else entry.get(name) for name in COLUMNS})
    append_log(path, out.getvalue())


class RunLog:
    """One run's rows. ``key`` holds what is the same on every row: component, impl, cases_sha, git_sha, sample, recorded."""

    def __init__(self, path: Path, key: Dict[str, Any], run_id: Optional[str] = None, version: str = "", digests: Optional[Dict[str, str]] = None, scorer: str = ""):
        self.path, self.key, self.run_id = Path(path), dict(key), run_id or new_run_id()
        self.version, self.digests, self.scorer = version, digests or {}, scorer
        self.ended = False

    def put(self, kind: str, **values: Any) -> None:
        append(self.path, dict(self.key, run_id=self.run_id, kind=kind, date=datetime.date.today().isoformat(), **values))

    def begin(self, status: str = "") -> None:
        self.put("start", status=status)

    def case(self, row: Dict[str, Any], cost: float = 0.0, reused: bool = False, inputs: Optional[Dict[str, Any]] = None) -> None:
        row = {**row, **(inputs or {})}   # what the case read besides its input (``seen_inputs``), kept only in this log
        stamped = dict(row, version=self.version, case_sha=self.digests.get(str(row["id"]), "")) if self.version else row
        if self.scorer:
            stamped = dict(stamped, scorer=self.scorer)   # which version of the scorer gave this outcome
        self.put("case", case_id=row["id"], ok="1" if row.get("ok") else "0", calls=row.get("calls", 0),
                 tokens_in=row.get("tokens_in", 0), tokens_out=row.get("tokens_out", 0), cost_usd=round(cost, 12),
                 seconds=row.get("seconds", 0), row=json.dumps(stamped, default=str), status="reused" if reused else "")

    def end(self, status: str) -> None:
        if not self.ended:
            self.ended = True
            self.put("end", status=status)


def latest_by_case(entries: List[Entry], component: str, impl: str, cases_sha: str) -> Dict[str, Entry]:
    """{case id: its newest ``case`` entry} for the arm on these cases. A reused entry only repeats an earlier outcome and is skipped."""
    out: Dict[str, Entry] = {}
    for e in entries:
        if (e["kind"] == "case" and e["component"] == component and e["impl"] == impl and e["cases_sha"] == cases_sha
                and e.get("status") != "reused"):
            out[e["case_id"]] = e
    return out


def failed_cases(path: Path, component: str, impl: str, cases_sha: str) -> List[str]:
    return [cid for cid, e in latest_by_case(read(path), component, impl, cases_sha).items() if e["ok"] != "1"]


def raised(row: Dict[str, Any]) -> str:
    """The error a case stopped on (``TimeoutError: db down``), or an empty string when the implementation answered, rightly or wrongly."""
    note = str(row.get("note") or "")
    return note[len("raised "):] if not row.get("ok") and note.startswith("raised ") else ""


EVERY_CASE_RAISED = "every case raised an error"   # how the ``stopped`` cell begins of a run that measured nothing because of errors


def is_outage(row: Dict[str, Any]) -> bool:
    return str(row.get("stopped") or "").startswith(EVERY_CASE_RAISED)


def stored_row(entry: Entry) -> Dict[str, Any]:
    """The scorer's row as it was logged, or an empty one when it cannot be read."""
    try:
        found = json.loads(entry.get("row") or "{}")
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def same_case(entry: Entry, stored: Dict[str, Any], cases_sha: str, digests: Dict[str, str]) -> bool:
    """Whether the entry is of the case as it is written now."""
    return stored["case_sha"] == digests.get(entry["case_id"]) if stored.get("case_sha") else entry["cases_sha"] == cases_sha


def case_history(entries: List[Entry], component: str, impl: str, cases_sha: str, digests: Dict[str, str],
                 holds: Callable[[Dict[str, Any]], bool] = lambda row: True) -> History:
    """{case id: its outcomes, oldest first} for the arm, over every version of it. An outcome whose inputs changed since (``holds`` says no) is of another version, whatever the commit. A reused entry only repeats an earlier outcome and is skipped."""
    out: History = {}
    for at, e in enumerate(entries, 1):
        if e["kind"] != "case" or e["component"] != component or e["impl"] != impl or e.get("status") == "reused" or e["case_id"] not in digests:
            continue
        stored = {"version": e["git_sha"], **stored_row(e)}
        if same_case(e, stored, cases_sha, digests):
            out.setdefault(e["case_id"], []).append(Outcome(e["ok"] == "1", str(stored.get("version") or e["git_sha"]) + ("" if holds(stored) else OTHER_INPUTS), at))
    return out


OTHER_INPUTS = "#other-inputs"   # the end of a version whose case read something that changed since, or that can change without a sign: no version of today equals it


def errors_before(path: Path, component: str, impl: str, cases_sha: str, is_current: Callable[[str], bool], digests: Dict[str, str]) -> List[str]:
    """The cases that stopped on an error on a version that ``is_current``, in any run that is kept."""
    entries = read(path)
    return [cid for cid, outcomes in case_history(entries, component, impl, cases_sha, digests).items() if any(is_current(o.version) and raised(stored_row(entries[o.at - 1])) for o in outcomes)]


FRESH = "fresh"   # how the ``status`` of a run's ``start`` begins when ``--fresh`` asked for it


def measured_runs(entries: List[Entry]) -> set:
    """The recorded runs that ended and in which something answered. An error in one of these is that case's outcome; in any other run it may have been an outage."""
    done = {e["run_id"] for e in entries if e["kind"] == "end" and e["status"] == "done" and e["recorded"] == "yes"}
    return {e["run_id"] for e in entries if e["kind"] == "case" and e["run_id"] in done and not raised(stored_row(e))}


def reusable(path: Path, component: str, impl: str, cases_sha: str, git_sha: str, is_current: Callable[[str], bool], digests: Dict[str, str],
             holds: Callable[[Dict[str, Any]], bool] = lambda row: True, first: bool = False) -> Dict[str, Dict[str, Any]]:
    """{case id: scorer row, with ``cost``, ``run_id`` and what it read (``noted``) added} of cases already run for this arm, the case as written (``digests``) and a version that ``is_current``: the latest
    outcome, or with ``first`` the first one since the last recorded ``--fresh`` run began. Nothing is reused for code of no known version (``git_sha`` blank) or with uncommitted changes (``-dirty``): it may
    differ from the run. A case that raised gave no answer, so it is run again, unless a counted run ended with it."""
    if not git_sha or git_sha.endswith("-dirty"):
        return {}
    entries = read(path)
    measured = measured_runs(entries) if first else set()
    found: Dict[str, List[Dict[str, Any]]] = {}
    for cid, outcomes in case_history(entries, component, impl, cases_sha, digests).items():
        for outcome in outcomes if first else outcomes[-1:]:
            e = entries[outcome.at - 1]
            row = stored_row(e)
            version = str(row.get("version") or e["git_sha"])
            if not row or (raised(row) and e["run_id"] not in measured) or not is_current(version) or not holds({**row, "version": version}):
                continue
            noted = {name: row[name] for name in ("inputs", "varies") if name in row}
            kept = {name: value for name, value in row.items() if name not in ("version", "case_sha", "inputs", "varies", "scorer")}
            found.setdefault(cid, []).append({**kept, "cost": float(e.get("cost_usd") or 0), "run_id": e["run_id"], "noted": noted})
    began = {e["run_id"]: at for at, e in enumerate(entries) if e["kind"] == "start"}
    used = {row["run_id"] for rows in found.values() for row in rows}
    rounds = [began[e["run_id"]] for e in entries if e["kind"] == "start" and e["run_id"] in used and e["recorded"] == "yes" and e["status"].split("; ")[0] == FRESH and not e["sample"].startswith("only:")]
    since = max(rounds, default=-1) if first else -1
    return {cid: rows[0] for cid, all_rows in found.items() if (rows := [row for row in all_rows if began.get(row["run_id"], -1) >= since])}
