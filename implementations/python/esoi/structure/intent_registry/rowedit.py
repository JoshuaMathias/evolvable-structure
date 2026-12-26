"""Find one specification by its id and change it: the one place that locates a row across the intent tree and writes a row.

A specification lives once, in one folder of the tree (the structure folder, an intent folder, or a folder beside the code). ``locate`` says which
file and which row hold an id, an intent id included. ``edit_row`` and ``add_row`` are the only writers of one row: they read the file,
change only the cells asked for, and write it back, so every other cell of the file stays as it was. ``set_fields`` is the checked
form a person's command uses (an unknown field is refused with the valid ones). ``promote`` and ``admit`` write through these functions
too; no other module keeps its own copy of the row-writing logic. Standard library only.
"""
from __future__ import annotations

import datetime
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import authorship, days, intents, measuring
from esoi.structure.intent_registry.config import Config
from esoi.terminal_text import quoted
from esoi.structure.intent_registry.specs import FILES, HUMAN_COLUMN, REVIEW_COLUMN
from esoi.structure.intent_registry.tables import SEP, ids, read_csv, read_header, write_csv

Row = Dict[str, str]
INTENT_KEY = ("intent.csv", "intent_id")
KINDS: Dict[str, Tuple[str, str]] = {"intent": INTENT_KEY, **FILES}   # kind of specification -> (file name, key column)


@dataclass(frozen=True)
class Located:
    """Where a specification is: its kind, its id, the folder and file that hold it, and the row as it is now."""
    ident: str
    kind: str
    folder: Path
    name: str
    key: str
    row: Row
    header: Tuple[str, ...]

    @property
    def path(self) -> Path:
        return self.folder / self.name


class UnknownField(ValueError):
    """A field name the specification's file does not have; the message lists the valid ones."""


def locate(config: Config, ident: str) -> Optional[Located]:
    """The file and row that hold the specification ``ident`` (a problem, ideal, solution, implementation, metric or intent id), or None."""
    ident = ident.strip()
    for _, folder in intents.folders(config):
        for kind, (name, key) in KINDS.items():
            path = folder / name
            for row in read_csv(path):
                if row.get(key, "").strip() == ident:
                    return Located(ident, kind, folder, name, key, row, tuple(read_header(path)))
    return None


def edit_row(folder: Path, name: str, key: str, ident: str, changes: Dict[str, str]) -> bool:
    """Set ``changes`` on the row of ``folder/name`` whose ``key`` cell is ``ident``; only those cells change. A column the file lacks is
    added at the end. Returns whether the file was written (nothing is written when every cell already holds the value). A day that doesn't exist is a ``ValueError``."""
    days.check_days(changes)
    path = Path(folder) / name
    header, rows = read_header(path), read_csv(path)
    hit = [row for row in rows if row.get(key) == ident]
    if not hit or all(row.get(c, "") == v for row in hit for c, v in changes.items()):
        return False
    for row in hit:
        row.update(changes)
    write_csv(path, header + [c for c in changes if c not in header], rows)
    return True


def add_row(folder: Path, name: str, header_if_new: List[str], row: Row, after: Optional[str] = None, key: str = "") -> None:
    """Append ``row`` to ``folder/name`` (created with ``header_if_new`` when absent). With ``after`` (an id under ``key``) the row goes right after that one."""
    days.check_days(row)
    path = Path(folder) / name
    header, rows = (read_header(path) or list(header_if_new), read_csv(path)) if path.is_file() else (list(header_if_new), [])
    at = next((i + 1 for i, r in enumerate(rows) if after and r.get(key) == after), len(rows))
    rows.insert(at, {c: row.get(c, "") for c in header})
    write_csv(path, header, rows)


OPTIONAL_WHEN_FIRST_SET = ("operator", "specializes")   # fields newer than many files: the column is added by the first value


def valid_fields(found: Located, template=None) -> List[str]:
    """The fields of a specification that may be set: every column of its file but the id, and (with the template) the edge columns of its link columns and the
    columns esoi itself knows for that file, such as ``specializes``, which are added when first set."""
    from esoi.structure.intent_registry import edges
    from esoi.structure.intent_registry.specs import TECHNICAL_COLUMNS
    columns = [c for c in found.header if c not in (found.key, HUMAN_COLUMN)]
    if template is None:
        return columns
    columns += [r["field_key"] for r in template.get(found.kind, []) if r["group"] in ("specify", "interface") and r["field_key"] in OPTIONAL_WHEN_FIRST_SET and r["field_key"] not in columns]
    columns += [c for c in edges.columns_of(template, found.kind) if edges.split_column(c)[0] in found.header and c not in columns]
    return columns + sorted(TECHNICAL_COLUMNS.get(found.name, set()) - {*columns, found.key, HUMAN_COLUMN})


def cell_of(value) -> str:
    """A cell from a value: a list becomes a ``;`` list, text stays as it is."""
    return SEP.join(str(v).strip() for v in value if str(v).strip()) if isinstance(value, (list, tuple)) else str(value)


def review_mark(found: Located, by: str, today: Optional[datetime.date] = None) -> Dict[str, str]:
    """The ``reviewed_by`` cell to write with a change made by ``by`` (``person`` or ``ai``), when the file has that column: ``<by> <date>``."""
    if REVIEW_COLUMN not in found.header or by not in ("person", "ai"):
        return {}
    return {REVIEW_COLUMN: f"{by} {(today or datetime.date.today()).isoformat()}"}


def write_changes(config: Config, found: Located, changes: Dict[str, str], by: str = "", source: str = "records set", replace_human: bool = False) -> bool:
    """Write ``changes`` to the row ``found`` (as it was before the change) with the review mark of ``by`` and the ``human_written_fields`` list
    kept true (``authorship.stamp``: a person's text fields are added; an AI write to one is refused unless ``replace_human``). A person's change over existing text is also
    recorded as a before and after pair (``corrections.csv``), so what the owner corrected is kept without anyone remembering to. Returns whether the file was written."""
    marks = authorship.stamp(found.row, changes, by, replace_human, found.ident)
    wrote = edit_row(found.folder, found.name, found.key, found.ident, {**changes, **review_mark(found, by), **marks})
    if wrote:
        from esoi.structure.intent_registry import corrections
        from esoi.structure.intent_registry.review_the_impact_of_a_change import rests_on
        corrections.capture(config, found, changes, by, source)
        rests_on.changed(config, found.kind, found.ident, found.row, changes, by)
    return wrote


def set_fields(config: Config, ident: str, changes: Dict[str, object], by: str = "", replace_human: bool = False) -> Tuple[Located, Dict[str, Tuple[str, str]]]:
    """Change fields of one specification wherever its row lives. ``changes`` maps field to a text or a list (a ``;`` list in the cell). Returns the
    specification and ``{field: (old, new)}`` of the cells that changed. Raises ``KeyError`` when no specification has the id and ``UnknownField`` when a field is not one of its file's columns.
    ``by`` (``person`` or ``ai``) also writes the file's ``reviewed_by`` mark when the file has one."""
    found = locate(config, ident)
    if found is None:
        raise KeyError(f"no specification has the id {ident!r} (try `esoi spec find TEXT`)")
    from esoi.structure.intent_registry.template_sync.template import load_for
    allowed = valid_fields(found, load_for(config))
    wrong = [f for f in changes if f not in allowed]
    if wrong:
        raise UnknownField(f"{found.name} has no field {', '.join(repr(f) for f in wrong)}; the fields are: {', '.join(allowed)}")
    new = {field: cell_of(value) for field, value in changes.items()}
    for sid in measuring.measuring_ids(found.row) if found.kind == "metric" else ():      # its words are read from the solution that carries it out, so they would be written here and never read
        if held := [f for f in changes if f in measuring.TEXT and ((owner := locate(config, sid)) and owner.row.get(f) or "").strip()]:
            raise UnknownField(f"{found.ident} takes its {held[0]} from {sid}: `esoi specs set {sid} {held[0]} {quoted(new[held[0]])}`")
    done = {field: (found.row.get(field, ""), text) for field, text in new.items() if found.row.get(field, "") != text}
    if done:
        if done.get("selected", ("", ""))[1] and "selected_by" not in new:   # a selection is never without who made it and when
            new["selected_by"] = f"set {datetime.date.today().isoformat()} by {by or 'esoi specs set'} (esoi specs set)"
        write_changes(config, found, new, by, "records set", replace_human)
        if found.kind == "solution":
            link_back(config, found.ident, done)
    return found, done


REVERSE = {"problem_ids": "problem", "ideal_ids": "ideal", "metric_ids": "metric"}   # a solution's links, each listed back in the target's solution_ids (rule R3)


def link_back(config: Config, solution: str, done: Dict[str, Tuple[str, str]]) -> List[str]:
    """After a solution's ``problem_ids``, ``ideal_ids`` or ``metric_ids`` change, list the solution in each added target's ``solution_ids`` and take it out of a removed one's, so both sides agree (R3)."""
    said: List[str] = []
    for field, (old, new) in done.items():
        if field not in REVERSE:
            continue
        before, after = set(list_cell(old)), set(list_cell(new))
        for target, add in [(t, True) for t in sorted(after - before)] + [(t, False) for t in sorted(before - after)]:
            there = locate(config, target)
            if there is None or "solution_ids" not in there.header:
                continue
            have = list_cell(there.row.get("solution_ids", ""))
            want = have + [solution] if add and solution not in have else [h for h in have if h != solution] if not add else have
            if want != have:
                write_changes(config, there, {"solution_ids": cell_of(want)}, "", "records set")   # a link that follows is nobody's wording
                said.append(f"{target}.solution_ids {'lists' if add else 'no longer lists'} {solution}")
    return said


#: The links that each side lists: a kind of specification, its column, the kind it names and the column there that names it back.
BOTH_WAYS = (("problem", "solution_ids", "solution", "problem_ids"), ("problem", "ideal_ids", "ideal", "problem_ids"), ("ideal", "solution_ids", "solution", "ideal_ids"),
             ("metric", "solution_ids", "solution", "metric_ids"))


def link_new(config: Config, kind: str, ident: str, row: Row) -> List[str]:
    """After a specification is added, list it in each one it names, so both sides agree (R3); returns a line for each link written."""
    said: List[str] = []
    ways = [(here, there, back) for a, here, there, back in BOTH_WAYS if a == kind] + [(back, a, here) for a, here, there, back in BOTH_WAYS if there == kind]
    for column, other, back in ways:
        for target in list_cell(row.get(column, "")):
            found = locate(config, target)
            if found is None or found.kind != other or back not in found.header or ident in list_cell(found.row.get(back, "")):
                continue
            write_changes(config, found, {back: cell_of(list_cell(found.row.get(back, "")) + [ident])}, "", "records set")
            said.append(f"{target}: {back} lists {ident}")
    return said


def list_cell(text: str) -> List[str]:
    """The entries of a ``;`` list cell."""
    return ids(text)


def remove_row(folder: Path, name: str, key: str, ident: str) -> bool:
    """Delete the row of ``folder/name`` whose ``key`` cell is ``ident``; every other row stays as it was. Returns whether a row was removed."""
    path = Path(folder) / name
    header, rows = read_header(path), read_csv(path)
    kept = [row for row in rows if row.get(key) != ident]
    if len(kept) == len(rows):
        return False
    write_csv(path, header, kept)
    return True


ID_PREFIX = {"problem": "prob-", "ideal": "ideal-", "metric": "metric-", "solution": "", "implementation": ""}


def new_id(kind: str, row: Row, taken) -> str:
    """The id a new specification gets, in the naming form of its kind: ``prob-<name>``, ``ideal-<name>``, ``metric-<name>``, a solution's name, an
    implementation's ``<solution id>:<name>``; ``-2``, ``-3`` when that id is taken."""
    name = re.sub(r"[^0-9a-z]+", "-", (row.get("name") or row.get("description") or "").lower()).strip("-")[:60].strip("-")
    base = f"{row.get('solution_id', '').strip()}:{name}" if kind == "implementation" else ID_PREFIX[kind] + name
    ident, n = base, 1
    while ident in taken:
        n += 1
        ident = f"{base}-{n}"
    return ident
