"""Read a records page back: the records it holds, the fields it gives each, the hash of each field as the page last made it equal to the records.

The reader takes what GitHub's editor and people do to a page in stride: trailing spaces, a paragraph reflowed over lines, ``*`` or ``-`` bullets,
``**Name:**`` or ``**Name**:``, a field left blank or removed, a link left as plain text. It never guesses: a field name that is not a column of the
record's file, a record heading that is neither an id of the page nor a new record, and text outside any field are reported by name and line.
A record heading ``### new`` (or ``### New: a name``) starts a record the records do not have yet. Standard library only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import edges
from esoi.structure.intent_registry.tables import ids
from esoi.understanding.readable_records import record_fields as rf
from esoi.understanding.readable_records import record_knowledge
from esoi.understanding.specification_correction.record_page import BASE_MARK, TITLES

H2 = re.compile(r"^##\s+(.+?)\s*#*\s*$")
H3 = re.compile(r"^###\s+(.+?)\s*#*\s*$")
BASE = re.compile(r"<!--\s*" + BASE_MARK + r":(.*?)-->", re.S)
NEW = re.compile(r"^new\b[\s:.-]*(.*)$", re.I)
KIND_OF_TITLE = {title.lower(): kind for kind, title in TITLES.items()}
KIND_OF_TITLE["baselines"] = "implementation"   # a baseline is an implementation record shown under a separate heading (record_page.in_group)


@dataclass
class ParsedRecord:
    """One record section of a page: its heading, the cells its fields give, the base hashes its comment holds (None when it has none)."""
    kind: str
    heading: str
    line: int
    fields: Dict[str, str] = field(default_factory=dict)
    base: Optional[Dict[str, str]] = None
    knowledge: Optional[List[Dict[str, str]]] = None   # the knowledge items a solution's list holds, when it is one
    problems: List[str] = field(default_factory=list)

    @property
    def is_new(self) -> bool:
        return bool(NEW.match(self.heading))


def base_of(text: str) -> Optional[Dict[str, str]]:
    found = BASE.search(text)
    if not found:
        return None
    return {k: v for k, _, v in (pair.partition("=") for pair in found.group(1).split()) if k and v}


def finish(record: ParsedRecord, pending: List[Tuple[str, str, List[str], int]], columns: List[str], key: str,
           edge_links: Optional[Dict[str, List[str]]] = None) -> None:
    """Turn the field blocks gathered under a record's heading into cells; ``edge_links`` says which link columns carry edge fields (``{link: [field]}``)."""
    for label, first, rest, line in pending:
        column = rf.column_of(label, columns)
        gone = column is None and (rf.column_of(label, list(record.base or {})) is not None or not (first.strip() or any(x.strip() for x in rest)))
        if gone:
            continue   # a column the file no longer has, which the page wrote: the page is out of date, nothing was edited
        if column is None or column == key:
            record.problems.append(f"line {line}: `{label}` is not a field of a {record.kind} (the fields are: "
                                   + ", ".join(rf.label_of(c) for c in columns if c != key) + ")")
            continue
        if column in record.fields:
            record.problems.append(f"line {line}: the field `{label}` is written twice")
        found_items = record_knowledge.parse(first, rest) if record.kind == "solution" and column == "knowledge" else None
        if found_items is not None:
            record.knowledge = found_items
            record.fields[column] = record_knowledge.view(found_items)
            continue
        record.fields[column] = rf.parse_lines(column, key, first, rest)
        wanted = (edge_links or {}).get(column, [])
        if wanted:
            staged = column in rf.STAGED_COLUMNS or (column == rf.MILESTONE_COLUMN and not any(rf.ORDERED.match(i) for i in rf.items_of(rest)[0]))   # a prose milestones cell is a numbered list
            found = rf.parse_edges(rest, rf.stage_name if staged else rf.id_of)
            record.problems += [f"line {line}: `{name}` under {rf.label_of(column)} is not an edge field of it (the edge fields are: {', '.join(wanted)})"
                                for name in found if name not in wanted]
            order = [rf.stage_name(p) for p in rf.staged_parts(record.fields[column])] if staged else ids(record.fields[column])
            for name in wanted:
                record.fields[edges.column(column, name)] = edges.write(found.get(name, {}), order)


def parse(text: str, columns: Dict[str, List[str]], keys: Dict[str, str], edge_links: Optional[Dict[str, Dict[str, List[str]]]] = None) -> List[ParsedRecord]:
    """The records of a page. ``columns`` maps a kind to its file's columns, ``keys`` a kind to its id column and ``edge_links`` a kind to its link columns that carry edge fields."""
    out: List[ParsedRecord] = []
    kind = ""
    record: Optional[ParsedRecord] = None
    pending: List[Tuple[str, str, List[str], int]] = []

    def close() -> None:
        if record is not None:
            finish(record, pending, columns.get(record.kind, []), keys.get(record.kind, ""), (edge_links or {}).get(record.kind))
        pending.clear()

    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        h2, h3 = H2.match(line), H3.match(line)
        if h2 and not line.startswith("###"):
            close()
            record, kind = None, KIND_OF_TITLE.get(h2.group(1).strip().lower(), "")
        elif h3:
            close()
            record = ParsedRecord(kind, h3.group(1).strip(), number) if kind else None
            if record is not None:
                out.append(record)
        elif record is not None:
            if BASE.search(line):
                record.base = base_of(line)
            elif line.lstrip().startswith(">") or line.strip().startswith("<!--"):
                continue
            elif rf.LABEL.match(line) and len(line) - len(line.lstrip()) < 2:
                found = rf.LABEL.match(line)
                pending.append((rf.strip_mark(found.group(1)), found.group(2), [], number))
            elif pending:
                pending[-1][2].append(line)
            elif line.strip():
                record.problems.append(f"line {number}: text outside any field: {line.strip()[:50]}")
    close()
    return out
