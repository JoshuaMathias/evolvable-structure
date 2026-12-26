"""People improving a metric through its dataset (the skill's principle 4: "Humans or intent owners may also improve metrics through dataset
labeling or dataset choice"), recorded apart from the labels an AI wrote.

A component may keep ``case_corrections.csv`` beside its cases, one row per correction:

    case_id,field,value,judge,by,evidence,date
    c12,expect.eq.answer,Paris,owner,the intent owner,decision d-41,2026-12-11
    c19,include,no,owner,the intent owner,decision d-42,2026-12-11

* **Labelling.** ``field`` names a field of the case, dotted for a nested one (``expect.eq.answer``); ``value`` is JSON when it reads as JSON,
  else the text. The correction replaces that field when the cases load, and the case says who corrected it (``corrected_by``).
* **Choice.** ``field=include`` with ``value=no`` takes a case out of the metric; ``yes`` puts back one a person took out before.
* **Confirmation.** ``field=confirmed`` says that a person looked at the label and found it right. It changes no case, so it is no part of the case set and every result keeps counting.
* Every row says whose judgement it is, the standard way (``provenance``: ``judge`` ``ai`` or ``human``, ``role`` ``owner`` or ``rater``,
  ``by``, ``evidence``, ``date``), so the labels people gave and the ones an AI gave stay told apart. Only the owner's rows apply (an AI acting
  as owner, or a person, who overrides); a rater's rows are kept as data to learn from. A person's row counts when it names who and where their
  words are, and passes the project's verifier when one is named; under ``[tier_one] owner = "human"`` only a verified person's rows apply. A row that fails, names a case that does not exist, or
  names a field the case does not have stops the run with the reason, since a silent half-applied dataset would mismeasure every arm. A
  correction that adds a field the case lacks says so with ``field`` prefixed ``+`` (``+expect.contains``).
* The file is part of the case set (``case_identity.cases_files``), so a correction (not a confirmation, ``without_confirmations``) stales every result recorded before it, as a changed case
  would. The original labels stay in the case file, so the AI's labels and the people's corrections are both kept, and ``pairs`` lists them
  side by side for whatever learns to label better."""
from __future__ import annotations

import copy
import csv
import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

FILE = "case_corrections.csv"
FIELDS = ("case_id", "field", "value", "judge", "by", "evidence", "date", "role")   # judge, by, evidence, date: the standard provenance (leaderboard.provenance)
INCLUDE = "include"
CONFIRMED = "confirmed"


class CorrectionError(ValueError):
    """A correction that cannot be applied: the run stops rather than measure on a half-corrected dataset."""


def read(folder: Path) -> List[Dict[str, str]]:
    """The correction rows of a component folder, in file order (none when it has no ``case_corrections.csv``)."""
    path = Path(folder) / FILE
    if not path.is_file():
        return []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return [r for r in csv.DictReader(fh) if any((v or "").strip() for v in r.values())]


def without_confirmations(raw: bytes) -> bytes:
    """What the file says that changes a case: its text without the rows that only confirm one, and nothing where no other row is left."""
    lines = raw.decode("utf-8").splitlines(keepends=True)
    reader, kept, start = csv.reader(lines), [], 0
    head = next(reader, [])
    at = head.index("field") if "field" in head else -1
    for row in reader:
        begin, start = start or 1, reader.line_num
        if len(row) <= at or row[at].strip() != CONFIRMED:
            kept += lines[begin:start]
    return raw if len(kept) == len(lines) - 1 else "".join(lines[:1] + kept).encode() if kept else b""


def parsed(value: str) -> Any:
    try:
        return json.loads(value)
    except (ValueError, TypeError):
        return value


def get(case: Dict[str, Any], dotted: str) -> Any:
    found: Any = case
    for key in dotted.split("."):
        if not isinstance(found, dict) or key not in found:
            return None
        found = found[key]
    return found


def has(case: Dict[str, Any], dotted: str) -> bool:
    """Whether the case already has the (dotted) field."""
    found: Any = case
    for key in dotted.split("."):
        if not isinstance(found, dict) or key not in found:
            return False
        found = found[key]
    return True


def put(case: Dict[str, Any], dotted: str, value: Any) -> None:
    keys = dotted.split(".")
    target = case
    for key in keys[:-1]:
        target = target.setdefault(key, {})
        if not isinstance(target, dict):
            raise CorrectionError(f"case {case.get('id')}: {dotted} passes through a value that is not a table")
    target[keys[-1]] = value


def apply(cases: List[Dict[str, Any]], rows: List[Dict[str, str]], config, person: bool = False) -> List[Dict[str, Any]]:
    """The cases with the recorded corrections applied in file order and the cases taken out left out. The input is not changed. Every row
    says whose judgement it is (``provenance``); a person's must count (``provenance.verified``, which reads the project's verifier from ``config``)."""
    from esoi.optimization.leaderboard import provenance
    if not rows:
        return cases
    out = [copy.deepcopy(c) for c in cases]
    by_id = {str(c.get("id")): c for c in out}
    left_out = set()
    for number, row in enumerate(rows, 2):
        case_id, field = (row.get("case_id") or "").strip(), (row.get("field") or "").strip()
        if (missing := provenance.problem(row)):
            raise CorrectionError(f"{FILE} line {number}: {missing}")
        if not provenance.is_owner(row):
            continue   # a rater's correction is kept as data to learn from; only the owner's applies
        ok, why = provenance.decides(config, row, person)
        if not ok:
            raise CorrectionError(f"{FILE} line {number}: this correction does not count: {why}")
        adds = field.startswith("+")
        field = field.lstrip("+")
        if case_id in by_id and field == CONFIRMED:
            continue
        if case_id not in by_id or not field:
            raise CorrectionError(f"{FILE} line {number}: case {case_id!r} is not a case of this component, or the field is blank")
        if field != INCLUDE and not adds and not has(by_id[case_id], field):
            raise CorrectionError(f"{FILE} line {number}: case {case_id} has no field {field}; to add one, write +{field}")
        case = by_id[case_id]
        if field == INCLUDE:
            value = (row.get("value") or "").strip().lower()
            if value not in ("yes", "no"):
                raise CorrectionError(f"{FILE} line {number}: include is yes or no")
            (left_out.add if value == "no" else left_out.discard)(case_id)
        else:
            put(case, field, parsed(row.get("value") or ""))
        case.setdefault("corrected_by", [])
        mark = f"{row['judge'].strip()}: {(row.get('by') or '').strip() or 'unnamed'}"
        if mark not in case["corrected_by"]:
            case["corrected_by"].append(mark)
    return [c for c in out if str(c.get("id")) not in left_out]


def pairs(cases: List[Dict[str, Any]], rows: List[Dict[str, str]]) -> List[Tuple[str, str, Any, Any, str]]:
    """``(case id, field, the label as written, the person's value, who)`` for every labelling correction: what a labeller learns from."""
    by_id = {str(c.get("id")): c for c in cases}
    return [(r["case_id"], r["field"].lstrip("+"), get(by_id.get(r["case_id"], {}), r["field"].lstrip("+")), parsed(r.get("value") or ""), r.get("by", ""))
            for r in rows if r.get("field") not in (INCLUDE, CONFIRMED) and r.get("case_id") in by_id]


def left_out(rows: List[Dict[str, str]], config, person: bool = False) -> List[str]:
    """Each case taken out of the metric, with whose judgement took it out (``c3 (human owner: the owner)``), after every include row that
    applies (``apply``'s rule) in file order."""
    from esoi.optimization.leaderboard import provenance
    out: Dict[str, str] = {}
    for r in rows:
        if (r.get("field") or "").strip() != INCLUDE or provenance.problem(r) or not provenance.decides(config, r, person)[0]:
            continue
        case_id = (r.get("case_id") or "").strip()
        if (r.get("value") or "").strip().lower() == "no":
            out[case_id] = f"{case_id} ({provenance.judge_of(r)} {provenance.role_of(r)}: {(r.get('by') or '').strip() or 'unnamed'})"
        else:
            out.pop(case_id, None)
    return [out[k] for k in sorted(out)]
