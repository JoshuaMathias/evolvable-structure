"""Read the committed results log and the per-case log: rows by component and implementation, with whole-run rows kept apart from partial and slice rows."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List

from esoi.optimization.leaderboard import noted_by_hand
from esoi.structure.intent_registry.config import Config, ConfigError
from esoi.structure.intent_registry.tables import read_log


Row = Dict[str, str]
Rows = Dict[str, Row]

SLICE_MARK = "slice:"
DERIVED = "derived from the run of the same date"      # the ``details`` of a slice row
NUMBERS = ("cases", "passed", "balanced", "cost_usd", "model_calls", "tokens_in", "tokens_out", "seconds")      # what a ranking reads: a line where one can't be read is refused, never read as 0


def slice_id(row: Row) -> str:
    """The circumstance a derived row describes (``slice:small-file`` or ``sample:12/slice:small-file``), else ``""``."""
    last = (row.get("sample") or "").strip().rsplit("/", 1)[-1]
    return last[len(SLICE_MARK):] if last.startswith(SLICE_MARK) else ""


STOPPED = "stopped"   # the column a recorded run stopped at its first failing case fills (its stage's stop rule): never a result


def is_stopped(row: Row) -> bool:
    """A recorded run its stage's stop rule ended at the first failing case: kept apart, never a stage's result or a ranking's evidence."""
    return bool((row.get(STOPPED) or "").strip())


KEPT = "kept from earlier versions the pass of"   # what a run notes of cases that passed twice and weren't paid for again (``run_component.run_notes``)


def keeps_earlier_passes(row: Row) -> bool:
    """Whether a result counts passes that only earlier versions gave. It passes its tier by them; but a failure would have been tried again and a pass never is, so it says nothing of which way is better."""
    return KEPT in of_run(row, "details")


def is_partial(row: Row) -> bool:
    """A row that scored named cases (``only:``) or one circumstance's cases (``slice:``): never the default verdict's evidence."""
    return bool(slice_id(row)) or (row.get("sample") or "").strip().startswith("only:")


OUTDATED = "outdated"      # on a row in memory only: why the result doesn't count today (``stage_standings.pooled_history``)


def counting(rows: List[Row]) -> List[Row]:
    """Of one implementation's results those that count today, or all of them where none does: one of an earlier version never stands in for one of the version that is here."""
    return [r for r in rows if not r.get(OUTDATED)] or rows


RUN = "run_"      # on a slice row in memory only, before the name of a column: what the run that the slice was derived from says there


def of_run(row: Row, key: str) -> str:
    """What the whole run of a row says in a column: a slice row doesn't repeat what was noted of its run."""
    return row.get(RUN + key, row.get(key)) or ""


def blank_counts(row: Row) -> str:
    """What a measured result leaves blank that its pass rate needs: nothing for one that says both, and for a score recorded as one number without any count."""
    missing = [words for name, words in (("passed", "how many cases passed"), ("cases", "how many cases there were")) if not str(row.get(name) or "").strip()]
    return "" if len(missing) == 2 and str(row.get("balanced") or "").strip() else " or ".join(missing)


def if_counted(row: Row, why: str) -> str:
    """``why`` a result misses a share of cases that must pass, or that it doesn't say how many did."""
    return why if str(row.get("passed") or "").strip() else "its result doesn't say how many cases passed"


READ: Dict[tuple, Dict[str, Dict[str, List[Row]]]] = {}   # (path, modification time, size, slices) -> what that read of the log found


def latest_by_impl(history: Dict[str, Dict[str, List[Row]]]) -> Dict[str, Rows]:
    """Per component, each implementation's newest row of a history from ``all_results``."""
    return {comp: {impl: rows[-1] for impl, rows in impls.items()} for comp, impls in history.items()}


def all_results(path: Path, slices: bool = False, stopped: bool = False) -> Dict[str, Dict[str, List[Row]]]:
    """{component: {impl: [rows, oldest first]}}: every row of the results log, in date order (file order within a date).
    Derived slice rows are left out unless ``slices`` is true (``slice_results`` reads those), and stopped runs unless ``stopped`` is true
    (then only they are returned: ``is_stopped``). The log is read again only after it
    changes (a run asks for it hundreds of times); every call returns rows of its own, so a caller may edit what it gets."""
    return {comp: {impl: [dict(r) for r in history] for impl, history in impls.items()} for comp, impls in held_results(path, slices, stopped).items()}


def held_results(path: Path, slices: bool = False, stopped: bool = False) -> Dict[str, Dict[str, List[Row]]]:
    """``all_results`` without a copy, for a caller that only reads."""
    try:
        info = Path(path).stat()
    except OSError:
        return {}
    key = (str(path), info.st_mtime_ns, info.st_size, slices, stopped)
    if key not in READ:
        READ[key] = read_results(path, slices, stopped)
    return READ[key]


def read_results(path: Path, slices: bool, stopped: bool = False) -> Dict[str, Dict[str, List[Row]]]:
    """``all_results`` read from the file."""
    out: Dict[str, Dict[str, List[Row]]] = {}
    runs: Dict[tuple, Row] = {}      # the newest whole run so far of each implementation, version and sample: the slice rows of a run follow it
    for number, row in enumerate(read_log(path), 1):
        if not (row.get("component") and row.get("impl")):
            continue   # a line that names no implementation is no result
        for name in NUMBERS:
            if not re.fullmatch(r"\s*([-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?)?\s*", str(row.get(name) or "")):
                raise ConfigError(f"In {Path(path).name}, result {number} ({row['component']}, {row['impl']}, {row.get('date', '')}) has {name} = {row[name]!r}, which is no number: mend that line, then ask again")
        count = {name: float(row.get(name) or 0) for name in ("cases", "passed")}
        blank = "" if noted_by_hand.is_noted(row) else blank_counts(row)
        if not blank and not noted_by_hand.is_noted(row) and (min(count.values()) < 0 or count["passed"] > count["cases"] or count["cases"] % 1):
            raise ConfigError(f"In {Path(path).name}, result {number} ({row['component']}, {row['impl']}, {row.get('date', '')}) says that {row.get('passed')} of {row.get('cases')} cases passed, which can't be: mend that line, then ask again")
        if slices:
            of = tuple(as_whole(row).get(k) or "" for k in ("component", "impl", "date", "git_sha", "cases_sha", "sample"))
            if not slice_id(row):
                runs[of] = row
            elif of in runs:
                row.update({RUN + k: runs[of].get(k) or "" for k in ("details", "cases", "passed", "balanced")})
        if bool(slice_id(row)) != slices or is_stopped(row) != stopped:
            continue
        if noted_by_hand.is_noted(row):
            row["line"] = str(number)   # where it stands in the log: what a person said last about a metric holds
        elif blank:
            row["not_known"] = f"result {number} in {Path(path).name} doesn't say {blank}"      # never read as 0: told, and left out of every verdict
        out.setdefault(row["component"], {}).setdefault(row["impl"], []).append(row)
    for impls in out.values():
        for history in impls.values():
            history.sort(key=lambda r: r.get("date") or "")   # stable: a later line of the same date stays later
    return {comp: noted_by_hand.fold(impls) for comp, impls in out.items()}   # what a person noted, try by try, is read as one result per alternative


def slice_results(path: Path) -> Dict[str, Dict[str, Dict[str, List[Row]]]]:
    """{component: {circumstance id: {impl: [rows, oldest first]}}}: the derived slice rows of the results log."""
    out: Dict[str, Dict[str, Dict[str, List[Row]]]] = {}
    for comp, impls in all_results(path, slices=True).items():
        for impl, history in impls.items():
            for found in history:
                out.setdefault(comp, {}).setdefault(slice_id(found), {}).setdefault(impl, []).append(found)
    return out


def as_whole(row: Row) -> Row:
    """A slice row read as the run of its slice's cases: the ``slice:`` part of its ``sample`` label dropped, so ``verdict``
    judges the arms of one circumstance exactly as it judges the arms of one case set."""
    head, _, last = (row.get("sample") or "").strip().rpartition("/")
    return {**row, "sample": head if last.startswith(SLICE_MARK) else (row.get("sample") or "")}


def latest_results(path: Path, whole: bool = False) -> Dict[str, Rows]:
    """{component: {impl: row}} keeping the newest row per implementation. With ``whole``, the newest row that scored a whole
    run (not ``only:`` or ``slice:``), the row staleness is judged on; an arm with none is left out."""
    return {comp: {impl: found[-1] for impl, history in impls.items() if (found := [r for r in history if not (whole and is_partial(r))])}
            for comp, impls in all_results(path).items()}


PER_CASE_KEY = ("component", "impl", "cases_sha", "sample", "case_id")


def per_case_rows(config: Config, every: bool = False) -> List[Row]:
    """The per-case log (``esoi run --record`` writes it; empty when the project has none yet): the newest row of each (arm,
    cases, sample, case) or, with ``every``, every row in file order. A repeated header line (two recorders creating the
    file together) is not a row."""
    rows = [r for r in read_log(config.root / config.per_case) if r.get("component") != "component"]
    return rows if every else list({tuple(r.get(k) or "" for k in PER_CASE_KEY): r for r in rows}.values())
