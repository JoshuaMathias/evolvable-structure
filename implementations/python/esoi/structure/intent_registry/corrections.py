"""The owner's corrections of AI-written fields, kept as data: for each field a person changed over earlier text, the text before and after.

One row per corrected field in ``corrections.csv`` (``spec_id, kind, field, before, after, date, by, before_by, source, lesson_id``), by default
beside the specifications (the configuration's structure folder), or where ``[examples] corrections = "path"`` says. The rows are the learning material of
the writing brief and the labelled cases of the specification-quality metric (``esoi.understanding.specification_writing.learning``).

Two ways a pair gets here, both through ``record``: ``capture`` runs inside the one row writer a person's change goes through
(``esoi specs set``, ``edit`` and ``apply``), so a correction is recorded the moment it is made, with nobody asked to remember; and
``from_git`` reads the pair from two revisions of the file that holds a specification, for corrections made before capture existed or outside the tools.
A pair is recorded once: the same specification, field, before and after are never added twice. Standard library only.
"""
from __future__ import annotations

import csv
import datetime
import io
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv

FILE = "corrections.csv"
COLUMNS = ["spec_id", "kind", "field", "before", "after", "date", "by", "before_by", "source", "lesson_id"]
# Fields that are links, lists of other specifications or places, not text a person words.
NOT_TEXT = frozenset({"knowledge", "tags", "artifacts", "dependencies", "implements", "selected", "interface_name", "reviewed_by"})
IMPLEMENTATION_OWN = ("description", "advantages", "disadvantages")


def path_of(config: Config) -> Path:
    """The corrections file: ``[examples] corrections`` when set, else ``corrections.csv`` in the structure folder."""
    named = str((getattr(config, "examples", {}) or {}).get("corrections", ""))
    return config.root / named if named else Path(config.structure) / FILE


def read(config: Config) -> List[Dict[str, str]]:
    """Every recorded correction, oldest first. A log written before the rename keeps its ``record_id`` column: it is read as ``spec_id``."""
    rows = read_csv(path_of(config))
    for row in rows:
        if "record_id" in row and "spec_id" not in row:
            row["spec_id"] = row.pop("record_id")
    return rows


def kind_of(found, field: str, template) -> str:
    """The specification type a field of a located specification belongs to: a sub-intent's implementation fields are an implementation's."""
    if found.kind == "intent" and (found.row.get("implements") or "").strip():
        own = {e["field_key"] for e in template.get("intent", []) if e["group"] == "specify"}
        if field not in own or field in IMPLEMENTATION_OWN:
            return "implementation"
    return found.kind


def text_fields(template, found) -> List[str]:
    """The columns of a located specification that are text a person words (a ``specify`` field of its type, or of an implementation for a sub-intent)."""
    kinds = [found.kind] + (["implementation"] if found.kind == "intent" and (found.row.get("implements") or "").strip() else [])
    keys = [e["field_key"] for k in kinds for e in template.get(k, []) if e["group"] in ("specify", "interface") and e["field_key"] not in NOT_TEXT]
    return [c for c in dict.fromkeys(keys) if c in found.header]


def record(config: Config, rows: List[Dict[str, str]]) -> int:
    """Add correction rows not already recorded; returns how many were added."""
    path = path_of(config)
    have = read_csv(path)
    for row in have:
        if "record_id" in row and "spec_id" not in row:
            row["spec_id"] = row.pop("record_id")   # a log written before the rename
    seen = {(r["spec_id"], r["field"], r["before"], r["after"]) for r in have}
    fresh = []
    for row in rows:
        key = (row["spec_id"], row["field"], row["before"], row["after"])
        if key not in seen:
            seen.add(key)
            fresh.append({c: row.get(c, "") for c in COLUMNS})
    if fresh:
        write_csv(path, COLUMNS, have + fresh)
    return len(fresh)


def capture(config: Config, found, changes: Dict[str, str], by: str, source: str = "records set", today: Optional[datetime.date] = None) -> int:
    """Record the pairs of a person's change over existing text: every text field of ``changes`` whose old text was not empty and differs.
    ``found`` is the specification as it was before the change. Returns how many pairs were recorded (nothing for an AI's change)."""
    if by != "person":
        return 0
    from esoi.structure.intent_registry.template_sync.template import load_for
    template = load_for(config)
    allowed = set(text_fields(template, found))
    before_by = (found.row.get("reviewed_by") or "").split(" ")[0]
    rows = [dict(spec_id=found.ident, kind=kind_of(found, field, template), field=field, before=(found.row.get(field) or "").strip(), after=str(new).strip(),
                 date=(today or datetime.date.today()).isoformat(), by="person", before_by=before_by, source=source)
            for field, new in changes.items()
            if field in allowed and (found.row.get(field) or "").strip() and (found.row.get(field) or "").strip() != str(new).strip()]
    return record(config, rows)


def git_text(config: Config, rev: str, rel: str) -> Optional[str]:
    """The text of a file at a revision, or None when the revision has no such file."""
    done = subprocess.run(["git", "-C", str(config.root), "show", f"{rev}:{rel}"], capture_output=True, text=True, encoding="utf-8")
    return done.stdout if done.returncode == 0 else None


def last_date(config: Config, rel: str, since: str, until: str) -> str:
    """The date of the newest commit that touched the file after ``since`` (up to ``until`` or the present)."""
    done = subprocess.run(["git", "-C", str(config.root), "log", "-1", "--format=%cs", f"{since}..{until or 'HEAD'}", "--", rel],
                          capture_output=True, text=True, encoding="utf-8")
    return done.stdout.strip() or datetime.date.today().isoformat()


def old_names(file: str) -> Dict[str, str]:
    """``{new column: old column}`` for the renames recorded in ``data/column_renames.csv`` of a file."""
    from esoi.structure.intent_registry.fields import RENAMES_DATA
    if not RENAMES_DATA.is_file():
        return {}
    return {r["new"]: r["old"] for r in read_csv(RENAMES_DATA) if r["file"] == file and r["old"]}


def row_at(text: Optional[str], key: str, ident: str) -> Optional[Dict[str, str]]:
    """The row of a CSV text whose ``key`` cell is ``ident``."""
    if text is None:
        return None
    return next(({k: (v or "") for k, v in r.items() if k} for r in csv.DictReader(io.StringIO(text, newline="")) if (r.get(key) or "").strip() == ident), None)


def from_git(config: Config, ident: str, since: str, until: str = "", by: str = "person", source: str = "") -> Tuple[List[Dict[str, str]], str]:
    """``(pairs, note)``: for each text field of a specification whose text at ``until`` (the working copy when empty) differs from its text at ``since``
    and was not empty then, the before and after text. Not recorded: pass the pairs to ``record``."""
    from esoi.structure.intent_registry.rowedit import locate
    from esoi.structure.intent_registry.template_sync.template import load_for
    found = locate(config, ident)
    if found is None:
        return [], f"no specification has the id {ident!r}"
    rel = found.path.relative_to(config.root).as_posix()
    old = row_at(git_text(config, since, rel), found.key, ident)
    if old is None:
        return [], f"{rel} at {since} has no row {ident!r}"
    new = found.row if not until else row_at(git_text(config, until, rel), found.key, ident)
    if new is None:
        return [], f"{rel} at {until} has no row {ident!r}"
    template = load_for(config)
    renamed = old_names(found.name)
    date = last_date(config, rel, since, until)
    pairs = []
    for field in text_fields(template, found):
        before = (old.get(field) or old.get(renamed.get(field, ""), "")).strip()
        after = (new.get(field) or "").strip()
        if before and after and before != after:
            pairs.append(dict(spec_id=ident, kind=kind_of(found, field, template), field=field, before=before, after=after, date=date, by=by,
                              before_by="ai", source=source or f"git {since}..{until or 'HEAD'}"))
    return pairs, ""


def event(config: Config, ident: str, kind: str, what: str, before: str, after: str, by: str = "person", source: str = "") -> int:
    """Record that an esoi command wrote something to a specification that is not a person's change over earlier text (an add, a move, a retirement, a grouping): ``field`` is `(added)`, `(moved)`,
    `(retired)` or `(grouped)`, so `esoi rollback ID` can undo it."""
    return record(config, [dict(spec_id=ident, kind=kind, field=what, before=before, after=after, date=datetime.date.today().isoformat(), by=by, before_by="", source=source or what.strip("()"))])
