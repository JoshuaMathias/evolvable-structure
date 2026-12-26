"""Per-case gates: a case marked ``gate`` (``"gate": true`` in ``cases.json``, a ``gate`` cell of ``yes`` in ``cases.csv``) fails the whole run when it fails,
whatever the pass rate. A cascade stage's ``gate=all-pass`` is a different mechanism: it applies to a stage's whole result, never to one case. This unit reads
and writes the two columns a result row carries (``gates``: ``ran/total`` gate cases of the case set, ``gate_failed``: the ids of the failed ones, joined by
``;``) and says why a row fails; the harness records them, the leaderboard, the cascade and promotion read them. Standard library only."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

RAN = "gates"            # ``ran/total``: the gate cases the run scored out of those of the whole case set (blank when the set has none)
FAILED = "gate_failed"   # the ids of the gate cases that failed, joined by ``;`` (blank when none did)
SEPARATOR = ";"
COLUMNS = (RAN, FAILED)


def is_gate(case: Mapping[str, Any]) -> bool:
    """Whether a case is a gate case: ``gate`` is true (JSON) or ``yes``, ``true``, ``y`` or ``1`` (a sheet cell, any case)."""
    value = case.get("gate")
    return value is True or str(value or "").strip().lower() in ("yes", "true", "y", "1")


def fields(whole: Sequence[Mapping[str, Any]], cases: Sequence[Mapping[str, Any]], rows: Sequence[Mapping[str, Any]]) -> Dict[str, str]:
    """The ``gates`` and ``gate_failed`` cells of a run that scored ``cases`` (their outcomes in ``rows``, the same order) out of the case set ``whole``,
    or an empty dict when the set has no gate case (such a result row carries neither column). A failed gate case is one whose ``ok`` is false."""
    total = sum(is_gate(c) for c in whole)
    if not total:
        return {}
    ran = [(str(c["id"]), r) for c, r in zip(cases, rows) if is_gate(c)]
    failed = [cid for cid, r in ran if not r["ok"]]
    for cid in failed:
        if SEPARATOR in cid:
            raise ValueError(f"gate case id {cid!r} contains {SEPARATOR!r}, which separates the ids of the failed gate cases in the result row")
    return {RAN: f"{len(ran)}/{total}", FAILED: SEPARATOR.join(failed)}


def failed_ids(row: Mapping[str, Any]) -> List[str]:
    """The ids of the gate cases a result row records as failed (none for a row written before gates, or for a set with none)."""
    return [i for i in str(row.get(FAILED) or "").split(SEPARATOR) if i]


def in_plain_words(failed: Sequence[str]) -> str:
    """What a failed gate means, as every run says it."""
    return f"GATE FAILED: {', '.join(failed)}. The run fails (exit code 1), and this implementation may not be adopted, whatever its result"


def not_run(row: Mapping[str, Any]) -> Optional[Tuple[int, int]]:
    """``(ran, total)`` when a result row scored fewer gate cases than its case set holds (a sample or ``--only`` run), else ``None``."""
    text = str(row.get(RAN) or "")
    if "/" not in text:
        return None
    ran, total = (int(float(part)) for part in text.split("/", 1))
    return (ran, total) if ran < total else None


def why_failed(row: Mapping[str, Any]) -> str:
    """Why a result fails a gate (``failed gate cases a, b``), or an empty string when it records no failed gate case."""
    ids = failed_ids(row)
    return f"failed gate case{'s' if len(ids) > 1 else ''} {', '.join(ids)}" if ids else ""


def why_unconfirmed(row: Mapping[str, Any]) -> str:
    """Why a result cannot show its gates hold: one failed (``why_failed``) or some were not run (``ran of total gate cases run``), else an empty string."""
    missing = not_run(row)
    return why_failed(row) or (f"only {missing[0]} of {missing[1]} gate cases were run" if missing else "")


def union(rows: Sequence[Mapping[str, Any]]) -> Dict[str, str]:
    """The gate cells of a pool of repeated runs: every id any run failed (in first-seen order) and the fewest gate cases any run scored, so a gate failed
    in one run fails the pool. Empty when no run carries the columns."""
    if not any(r.get(RAN) or r.get(FAILED) for r in rows):
        return {}
    ids = list(dict.fromkeys(i for r in rows for i in failed_ids(r)))
    ran = [(int(float(p)) for p in str(r[RAN]).split("/", 1)) for r in rows if "/" in str(r.get(RAN) or "")]
    ran = [tuple(p) for p in ran]
    cells = {FAILED: SEPARATOR.join(ids)}
    if ran:
        low = min(ran, key=lambda t: t[0])
        cells[RAN] = f"{low[0]}/{low[1]}"
    return cells
