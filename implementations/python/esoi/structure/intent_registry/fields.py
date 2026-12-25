"""The 2026-10-26 field change: how a solution's tags carry their risk ids, and how specifications written before it migrate.

Solutions: ``scoped_purpose`` is replaced by ``description``, ``purpose``, ``approach`` and ``out_of_scope``; the flat
``risk_addressed`` column is replaced by ``risk_ids`` inside each tag. Metrics: ``scoped_purpose`` is renamed ``purpose``
and ``limitations`` is new (first named ``disadvantages``; a metric row that still has that column reads as ``limitations``). The words of the author's SKILL.md define each field; nothing here writes new wording.

Tags in a CSV cell
------------------
A solution's ``tags`` cell holds a JSON array, exactly the shape the JSON APIs and the database use::

    [{"tag": "dedup", "risk_ids": ["R1", "prob-x"]}, {"tag": "python", "risk_ids": []}]

Consumers never parse that cell by hand: ``parse_tags`` reads it, ``format_tags`` writes it. ``parse_tags`` also reads a
cell written before the change (plain labels separated by ``;``) as tags with no risk ids.

Migration (mechanical, no invented wording)
-------------------------------------------
``upgrade_row`` is applied when specifications are read, so a file that still has ``scoped_purpose`` keeps loading (``esoi check``
reports its old header until it is migrated). ``migrate_folder`` rewrites a specification folder in place; ``esoi fields migrate``
runs it. Standard library only.

Renaming and adding columns (every later template change)
---------------------------------------------------------
The columns the template renamed or added are kept as data in ``data/column_renames.csv`` (``file,old,new``; an empty ``old``
is a column added empty). A future rename is one more row there, and ``esoi fields rename [--apply]`` applies the whole map
to every specification folder (ordered by the template shipped with the library, which the map goes with): a renamed column keeps its cells and its place, an added column starts empty and sits after the
template field that precedes it, and an old column is renamed only where the new one is not already present. Rows of the
map that already hold are skipped, so running it again changes nothing. The same map makes ``esoi check`` (R1) name the new
column for a file that still has the old header.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry.tables import SEP, read_csv, read_header, write_csv

Row = Dict[str, str]
Tag = Dict[str, object]

OLD = "scoped_purpose"
FLAT_RISK = "risk_addressed"
NEW_SOLUTION_COLUMNS = ["description", "purpose", "approach", "out_of_scope"]
NEW_METRIC_COLUMNS = ["purpose", "limitations"]
OLD_LIMITATIONS = "disadvantages"   # the metric's limitations before the skill renamed the field (2026-12-12); read as an alias


# ---- tags ---------------------------------------------------------------------------------------------------------

def tag_of(item: object) -> Tag:
    """One tag from an item of the ``tags`` list: a label, or an object with a label and its risk ids. Raises ``ValueError`` for anything else."""
    if isinstance(item, str):
        return {"tag": item.strip(), "risk_ids": []}
    if isinstance(item, dict) and isinstance(item.get("tag"), str):
        risks = item.get("risk_ids") or []
        if not isinstance(risks, list) or not all(isinstance(r, str) for r in risks):
            raise ValueError(f"risk_ids of tag {item['tag']!r} must be a list of strings")
        return {"tag": item["tag"].strip(), "risk_ids": [r.strip() for r in risks if r.strip()]}
    raise ValueError(f"not a tag: {item!r}")


def parse_tags(cell: Optional[str]) -> List[Tag]:
    """The tags of a ``tags`` cell as ``[{"tag": label, "risk_ids": [problem ids]}]``. An empty cell is no tags. A cell that
    is not JSON is the older form, labels separated by ``;``, and gives tags with no risk ids. Raises ``ValueError`` for
    JSON that is not a list of tags."""
    text = (cell or "").strip()
    if not text:
        return []
    if not text.startswith(("[", "{")):
        return [{"tag": label.strip(), "risk_ids": []} for label in text.split(SEP) if label.strip()]
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"tags cell is not valid JSON: {exc}") from exc
    if not isinstance(data, list):
        raise ValueError("tags cell must be a JSON list of {\"tag\", \"risk_ids\"} objects")
    return [tag_of(item) for item in data]


def format_tags(tags: Iterable[Tag]) -> str:
    """The ``tags`` cell for these tags (``parse_tags`` reads it back). No tags is an empty cell."""
    clean = [{"tag": str(t["tag"]).strip(), "risk_ids": [str(r).strip() for r in (t.get("risk_ids") or []) if str(r).strip()]}
             for t in tags if str(t.get("tag", "")).strip()]
    return json.dumps(clean, ensure_ascii=False, separators=(", ", ": ")) if clean else ""


# ---- milestones ---------------------------------------------------------------------------------------------------

#: A milestone in a ``milestones`` cell is numbered in priority order: ``1. <text> 2. <text>``. Whether it has been met is a
#: marker at the end of its own text: ``[met: 2026-10-26]`` (the date, or a date and minute, it was reached) or ``[met]`` when
#: the date is not known. A milestone with no marker is not met. The marker is part of the cell, so the text stays readable.
MET = re.compile(r"\s*\[met(?::\s*([^\]]*?))?\s*\]\s*$", re.I)
NUMBERED = re.compile(r"(?:(?<=^)|(?<=\s))(\d+)\.\s+(?=\S)")


def milestone_marks(text: str, in_order: bool) -> list:
    """The matches of the milestone numbers in a cell; with ``in_order``, only a list that starts at ``1.`` and runs 1, 2, 3."""
    marks = list(NUMBERED.finditer(text))
    if not in_order:
        return marks
    expect, kept = 1, []
    for mark in marks:
        if int(mark.group(1)) == expect:
            kept.append(mark)
            expect += 1
    return kept if kept and kept[0].start() == 0 else []


def parse_milestones(cell: Optional[str], in_order: bool = False) -> List[Dict[str, object]]:
    """The milestones of a ``milestones`` cell, in order, as ``[{"text": str, "met": bool, "met_on": str}]`` (``met_on`` is
    empty when unmet or when no date was written). A cell with no numbers is one milestone; an empty cell is none. The
    text never includes the number or the marker, so cells written before the marker existed parse as all unmet.

    ``in_order`` reads a numbered list only when the cell starts with ``1.`` and the numbers run 1, 2, 3 in order, so a number
    inside a sentence ("on 2026-10-19. 2 of them") never splits a milestone; any other cell is one milestone."""
    text = (cell or "").strip()
    if not text:
        return []
    marks = milestone_marks(text, in_order)
    parts = [text[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(text))] for i, m in enumerate(marks)] if marks else [text]
    out: List[Dict[str, object]] = []
    for part in parts:
        part = part.strip()
        found = MET.search(part)
        out.append({"text": MET.sub("", part).strip(), "met": bool(found), "met_on": (found.group(1) or "").strip() if found else ""})
    return [m for m in out if m["text"]]


def format_milestones(milestones: Iterable[Dict[str, object]]) -> str:
    """The ``milestones`` cell for these milestones (``parse_milestones`` reads it back): numbered from 1, a met one ending
    ``[met: DATE]`` (or ``[met]`` with no date)."""
    parts = []
    for i, m in enumerate([m for m in milestones if str(m.get("text", "")).strip()], 1):
        text = str(m["text"]).strip()
        if m.get("met") or str(m.get("met_on", "")).strip():
            on = str(m.get("met_on", "")).strip()
            text += f" [met: {on}]" if on else " [met]"
        parts.append(f"{i}. {text}")
    return " ".join(parts)


# ---- splitting the old text ---------------------------------------------------------------------------------------

SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")
EXCLUSION = re.compile(r"^(?:it\s+|this\s+|they\s+)?(?:intentionally\s+|deliberately\s+)?"
                       r"(?:avoids?|is\s+not|are\s+not|does\s+not|do\s+not|cannot|never|excludes?|not)\b", re.I)
BLIND = re.compile(r"\b(?:cannot|can't|can not|does not|doesn't|do not|never)\s+(?:see|detect|tell|capture|measure)\b|\bblind\s+spots?\b|"
                   r"\bis\s+blind\b|\bmisses\b", re.I)


def sentences(text: str) -> List[str]:
    return [s.strip() for s in SENTENCE.split((text or "").strip()) if s.strip()]


def split_solution_text(text: str) -> Tuple[str, str]:
    """``(purpose, out_of_scope)`` from an old solution ``scoped_purpose``: sentences that state exclusions go to
    ``out_of_scope``, the rest to ``purpose``. Sentences are moved whole and in order."""
    purpose: List[str] = []
    excluded: List[str] = []
    for sentence in sentences(text):
        (excluded if EXCLUSION.match(sentence) else purpose).append(sentence)
    return " ".join(purpose), " ".join(excluded)


def split_metric_text(text: str) -> Tuple[str, str]:
    """``(purpose, limitations)`` from an old metric ``scoped_purpose``: a sentence that says what the metric cannot see
    goes to ``limitations``, the rest to ``purpose``. With no such sentence, limitations is empty."""
    purpose: List[str] = []
    blind: List[str] = []
    for sentence in sentences(text):
        (blind if BLIND.search(sentence) else purpose).append(sentence)
    return " ".join(purpose), " ".join(blind)


# ---- rows ---------------------------------------------------------------------------------------------------------

def split_old_text(entity: str, out: Row) -> None:
    """Replace the old ``scoped_purpose`` of a row by its split text, never overwriting a new field that already has text."""
    old = out.pop(OLD)
    first, second = (split_solution_text(old) if entity == "solution" else split_metric_text(old))
    second_key = "out_of_scope" if entity == "solution" else "limitations"
    if not out.get("purpose", "").strip():
        out["purpose"] = first
    if not out.get(second_key, "").strip():
        out[second_key] = second


def attach_flat_risk(out: Row) -> None:
    """Drop a flat ``risk_addressed`` from a solution row, attaching it to the tags when there is exactly one tag."""
    flat = out.pop(FLAT_RISK, "")
    if out.get("tags", "").lstrip().startswith("["):
        return
    tags = parse_tags(out.get("tags", ""))
    risks = [r for r in flat.split(SEP) if r.strip()]
    if len(tags) == 1 and risks:
        tags[0]["risk_ids"] = [r.strip() for r in risks]
    out["tags"] = format_tags(tags)


def upgrade_row(entity: str, row: Row) -> Row:
    """A solution or metric row in the current fields. A row that already has them is returned as it is; a row with the old
    ``scoped_purpose`` gets the split text in the new fields (a new field that already has text is never overwritten) and
    loses ``scoped_purpose``; a flat ``risk_addressed`` is dropped after being attached to the tags when there is exactly one
    tag. Other entities are returned unchanged."""
    if entity == "implementation":   # the read-only view ``filepath`` of the code reference in ``artifacts`` (see ``artifacts.derive``)
        from esoi.structure.intent_registry import artifacts
        return artifacts.derive(row)
    if entity == "metric" and (row.get("solution_id") or "").strip() and not (row.get("solution_ids") or "").strip():
        row = dict(row)
        row["solution_ids"] = row["solution_id"].strip()   # the template's "the one solution it measures"; every reader takes the link from ``solution_ids``
    if entity == "metric" and OLD_LIMITATIONS in row:
        row = dict(row)
        old = row.pop(OLD_LIMITATIONS)
        if not (row.get("limitations") or "").strip():
            row["limitations"] = old
    if entity not in ("solution", "metric") or (OLD not in row and FLAT_RISK not in row):
        return row
    out = dict(row)
    if OLD in out:
        split_old_text(entity, out)
    if entity == "solution":
        attach_flat_risk(out)
    return out


def upgrade_rows(entity: str, rows: List[Row]) -> List[Row]:
    return [upgrade_row(entity, row) for row in rows]


def add_solution_columns(out: List[str]) -> None:
    """Add the columns a solution gains: ``description`` after ``name``, the new ones, and ``tags`` after ``measures_of_success``."""
    if "description" not in out:
        out.insert(out.index("name") + 1 if "name" in out else 0, "description")
    out += [c for c in NEW_SOLUTION_COLUMNS if c not in out]
    if "tags" not in out:
        out.insert(out.index("measures_of_success") + 1 if "measures_of_success" in out else len(out), "tags")


def add_new_columns(entity: str, out: List[str]) -> None:
    """Add the columns an entity gains in the migration, each beside the column it belongs after."""
    if entity == "solution":
        add_solution_columns(out)
        return
    for column in NEW_METRIC_COLUMNS:
        if column not in out:
            out.insert(out.index("record") + 1 if column == "limitations" and "record" in out else len(out), column)


def migrated_header(entity: str, header: List[str]) -> List[str]:
    """The header of a specification file after migration: new columns take the place of the old one, in template order."""
    new = NEW_SOLUTION_COLUMNS if entity == "solution" else ["purpose"]
    out: List[str] = []
    for column in header:
        if column == OLD:
            out += [c for c in new if c not in header and c not in out]
        elif column == OLD_LIMITATIONS and entity == "metric":
            if "limitations" not in header and "limitations" not in out:
                out.append("limitations")   # the renamed column keeps the old one's place; its cells moved with the rows
        elif column != FLAT_RISK:
            out.append(column)
    add_new_columns(entity, out)
    return out


FILES = {"solution": "solutions.csv", "metric": "metrics.csv"}


def is_current(entity: str, header: List[str]) -> bool:
    """Whether a specification file's header already has the current fields and none of the old ones."""
    if OLD in header or FLAT_RISK in header or (entity == "metric" and OLD_LIMITATIONS in header):
        return False
    needed = NEW_SOLUTION_COLUMNS + ["tags"] if entity == "solution" else ["limitations", "purpose"]
    return all(c in header for c in needed)


def migrate_folder(folder: Path, apply: bool = True) -> List[str]:
    """Migrate the ``solutions.csv`` and ``metrics.csv`` of one specification folder in place (mechanical split only; see the
    module text). Returns one line per file that changed or would change; a folder already current returns nothing."""
    done: List[str] = []
    for entity, name in FILES.items():
        path = Path(folder) / name
        if not path.is_file():
            continue
        header = read_header(path)
        if is_current(entity, header):
            continue
        rows = upgrade_rows(entity, read_csv(path))
        new_header = migrated_header(entity, header)
        if apply:
            write_csv(path, new_header, rows)
        done.append(f"{path}: {amount(len(rows), 'specification')}, columns {', '.join(c for c in new_header if c not in header) or 'unchanged'}"
                    + ("" if apply else " (dry run)"))
    return done + applied_reasons(Path(folder), apply)


def applied_reasons(folder: Path, apply: bool = True) -> List[str]:
    """Add the two optional reasons (template 17) to the folder's ``applied_solutions.csv``, each in its place among ``applied.COLUMNS`` and empty."""
    from esoi.structure.library_adoption import applied
    path = folder / applied.FILE
    if not path.is_file():
        return []
    header, order = read_header(path), list(applied.COLUMNS)
    new = [c for c in (applied.REASON, applied.ANSWER_REASON) if c not in header]
    if not new:
        return []
    wanted = list(header)
    for column in new:
        before = [wanted.index(c) for c in order[:order.index(column)] if c in wanted]
        wanted.insert(max(before, default=-1) + 1, column)
    rows = [{**dict.fromkeys(new, ""), **r} for r in read_csv(path)]
    if apply:
        write_csv(path, wanted, rows)
    return [f"{path}: {amount(len(rows), 'applied solution')}, columns {', '.join(new)}" + ("" if apply else " (dry run)")]


def migrate_tree(folders: Iterable[Path], apply: bool = True) -> List[str]:
    out: List[str] = []
    for folder in folders:
        out += migrate_folder(folder, apply)
    return out


# ---- renaming and adding columns, from the map kept as data -------------------------------------------------------

RENAMES_DATA = Path(__file__).resolve().parents[2] / "data" / "column_renames.csv"
FILE_ENTITY = {"problems.csv": "problem", "ideals.csv": "ideal", "solutions.csv": "solution",
               "implementations.csv": "implementation", "metrics.csv": "metric", "intent.csv": "intent"}


def load_renames(path: Optional[Path] = None) -> Dict[str, List[Tuple[str, str]]]:
    """The rename map by specification file: ``{"problems.csv": [(old, new), ...]}``, in file order. An empty ``old`` is a column added empty."""
    out: Dict[str, List[Tuple[str, str]]] = {}
    for row in read_csv(Path(path) if path else RENAMES_DATA):
        out.setdefault(row.get("file", ""), []).append((row.get("old", "").strip(), row.get("new", "").strip()))
    return out


def renamed_header(name: str, header: List[str], renames: Dict[str, List[Tuple[str, str]]],
                   order: Iterable[str] = ()) -> Tuple[List[str], Dict[str, str]]:
    """``(new header, {old: new})`` for one specification file. A renamed column keeps its place; an added column goes after the nearest
    earlier field of ``order`` (the template's field keys) that the file has, else after the first column. A rename whose new
    column is already there, or whose old column is not, does nothing; an added column already there is not added twice."""
    out, moved = list(header), {}
    template_order = list(order)
    for old, new in renames.get(name, []):
        if new in out:
            if old and old in out:   # the new column is already there (empty or not): the old one merges into it and goes
                out.remove(old)
                moved[old] = new
            continue
        if old:
            if old in out:
                out[out.index(old)] = new
                moved[old] = new
            continue
        before = template_order[:template_order.index(new)] if new in template_order else []
        links = [i for i, c in enumerate(out) if c.endswith("_ids")]
        anchor = next((out.index(k) for k in reversed(before) if k in out), links[0] if new.endswith("_ids") and links else 0)
        out.insert(min(anchor + 1, len(out)), new)
    return reordered(out, template_order), moved


def reordered(header: List[str], order: List[str]) -> List[str]:
    """``header`` with the template's fields in the template's order. The columns that are not template fields (ids, links, file paths)
    stay where they are: the template's fields only trade places among the slots they already hold."""
    wanted = [k for k in order if k in header]
    slots = iter(wanted)
    return [next(slots) if column in set(wanted) else column for column in header]


def renamed_row(row: Row, moved: Dict[str, str]) -> Row:
    """``row`` with each old column's cell under its new name; when the new column already holds text and the old cell is empty, the text stays."""
    out: Row = {}
    for key, value in row.items():
        name = moved.get(key, key)
        if out.get(name) and not value:
            continue
        out[name] = value
    return out


def rename_folder(folder: Path, renames: Dict[str, List[Tuple[str, str]]], template: Dict[str, List[Dict[str, str]]],
                  apply: bool = True) -> List[str]:
    """Apply the rename map to the specifications files of one folder. Returns one line per file that changed or would change."""
    done: List[str] = []
    for name in sorted(set(renames) | set(FILE_ENTITY)):
        path = Path(folder) / name
        if not path.is_file():
            continue
        header = read_header(path)
        order = [r["field_key"] for r in template.get(FILE_ENTITY.get(name, ""), []) if r["group"] in ("specify", "interface")]
        new_header, moved = renamed_header(name, header, renames, order)
        if new_header == header:
            continue
        if apply:
            rows = [renamed_row(row, moved) for row in read_csv(path)]
            write_csv(path, new_header, rows)
        added = [c for c in new_header if c not in header and c not in moved.values()]
        done.append(f"{path}: " + "; ".join([f"{o} -> {n}" for o, n in moved.items()] + [f"+{c} (empty)" for c in added])
                    + ("" if apply else " (dry run)"))
    return done


def rename_tree(folders: Iterable[Path], template: Dict[str, List[Dict[str, str]]], apply: bool = True,
                renames: Optional[Dict[str, List[Tuple[str, str]]]] = None) -> List[str]:
    """``rename_folder`` over every specification folder, with the shipped rename map unless one is given."""
    renames = load_renames() if renames is None else renames
    folders = list(folders)
    return [line for folder in folders for line in rename_folder(folder, renames, template, apply)] + fill_ideal_solutions(folders, apply)


def fill_ideal_solutions(folders: List[Path], apply: bool = True) -> List[str]:
    """Fill the empty ``solution_ids`` of each ideal from the solutions that list it in their ``ideal_ids`` (an ideal connects to the solutions that work towards it, and
    the two sides agree). A cell that already has entries is never changed. Returns one line per file written or that would be."""
    towards: Dict[str, List[str]] = {}
    for folder in folders:
        for row in read_csv(Path(folder) / "solutions.csv"):
            for ideal in [i.strip() for i in row.get("ideal_ids", "").split(SEP) if i.strip()]:
                towards.setdefault(ideal, []).append(row.get("solution_id", ""))
    done: List[str] = []
    for folder in folders:
        path = Path(folder) / "ideals.csv"
        if not path.is_file() or "solution_ids" not in read_header(path):
            continue
        rows = read_csv(path)
        changed = [r for r in rows if not r.get("solution_ids", "").strip() and towards.get(r.get("ideal_id", ""))]
        for row in changed:
            row["solution_ids"] = SEP.join(towards[row["ideal_id"]])
        if changed:
            if apply:
                write_csv(path, read_header(path), rows)
            done.append(f"{path}: solution_ids filled for {amount(len(changed), 'ideal')}" + ("" if apply else " (dry run)"))
    return done
