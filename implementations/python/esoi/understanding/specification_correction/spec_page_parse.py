"""Read a specifications page back: the specifications it holds, the fields it gives each, the hash of each field as the page last made it equal to the specifications.

The reader takes what GitHub's editor and people do to a page in stride: trailing spaces, a paragraph reflowed over lines, ``*`` or ``-`` bullets,
``**Name:**`` or ``**Name**:``, a field left blank or removed, a link left as plain text. It never guesses: a field name that is not a column of the
specification's file, a specification heading that is neither an id of the page nor a new specification, and text outside any field are reported by name and line.
A specification heading ``### new`` (or ``### New: a name``) starts a specification the specifications do not have yet. Standard library only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import edges
from esoi.structure.intent_registry.tables import ids
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.readable_specs import spec_knowledge
from esoi.understanding.specification_correction import spec_page_metric as metric_view
from esoi.understanding.specification_correction.spec_page import BASE_MARK, TITLES

H2 = re.compile(r"^##\s+(.+?)\s*#*\s*$")
H3 = re.compile(r"^###\s+(.+?)\s*#*\s*$")
BASE = re.compile(r"<!--\s*" + BASE_MARK + r":(.*?)-->", re.S)
NEW = re.compile(r"^new(?:$|(?=[\s:.])[\s:.-]*|-(?=\s)[\s-]*)(.*)$", re.I)   # not an id that begins with it, such as `new-customers-stay`
KIND_OF_TITLE = {title.lower(): kind for kind, title in TITLES.items()}
KIND_OF_TITLE["baselines"] = "implementation"   # a baseline is an implementation specification shown under a separate heading (spec_page.in_group)


@dataclass
class ParsedSpec:
    """One specification section of a page: its heading, the cells its fields give, the base hashes its comment holds (None when it has none)."""
    kind: str
    heading: str
    line: int
    fields: Dict[str, str] = field(default_factory=dict)
    base: Optional[Dict[str, str]] = None
    knowledge: Optional[List[Dict[str, str]]] = None   # the knowledge items a solution's list holds, when it is one
    title: str = ""   # a metric's heading when it is not its id (``Metric for <solution>``); ``heading`` is then the id its ``**Metric id**`` line gives
    problems: List[str] = field(default_factory=list)

    @property
    def is_new(self) -> bool:
        """Whether a person started it on the page. A specification whose id is `new` has the hashes that ESOI wrote beneath its heading."""
        return self.base is None and bool(NEW.match(self.heading))


def base_of(text: str) -> Optional[Dict[str, str]]:
    found = BASE.search(text)
    if not found:
        return None
    return {k: v for k, _, v in (pair.partition("=") for pair in found.group(1).split()) if k and v}


def finish(spec: ParsedSpec, pending: List[Tuple[str, str, List[str], int]], columns: List[str], key: str,
           edge_links: Optional[Dict[str, List[str]]] = None) -> None:
    """Turn the field blocks gathered under a specification's heading into cells; ``edge_links`` says which link columns carry edge fields (``{link: [field]}``)."""
    for label, first, rest, line in pending:
        column = rf.column_of(label, columns)
        gone = column is None and (rf.column_of(label, list(spec.base or {})) is not None or not (first.strip() or any(x.strip() for x in rest)))
        if gone:
            continue   # a column the file no longer has, which the page wrote: the page is out of date, nothing was edited
        if column is None or column == key:
            spec.problems.append(f"line {line}: `{label}` is not a field of a {spec.kind} (the fields are: "
                                   + ", ".join(rf.label_of(c) for c in columns if c != key) + ")")
            continue
        if column in spec.fields:
            spec.problems.append(f"line {line}: the field `{label}` is written twice")
        if spec.kind == "metric" and column == metric_view.PARAMETERS:
            spec.fields[column], found = metric_view.parse_parameters(first, rest)
            spec.problems += [f"line {line}: {text}" for text in found]
            continue
        found_items = spec_knowledge.parse(first, rest) if spec.kind == "solution" and column == "knowledge" else None
        if found_items is not None:
            spec.knowledge = found_items
            spec.fields[column] = spec_knowledge.view(found_items)
            continue
        spec.fields[column] = rf.parse_lines(column, key, first, rest)
        wanted = (edge_links or {}).get(column, [])
        if wanted:
            staged = column in rf.STAGED_COLUMNS or (column == rf.MILESTONE_COLUMN and not any(rf.ORDERED.match(i) for i in rf.items_of(rest)[0]))   # a prose milestones cell is a numbered list
            found = rf.parse_edges(rest, rf.stage_name if staged else rf.id_of)
            spec.problems += [f"line {line}: `{name}` under {rf.label_of(column)} is not an edge field of it (the edge fields are: {', '.join(wanted)})"
                                for name in found if name not in wanted]
            order = [rf.stage_name(p) for p in rf.staged_parts(spec.fields[column])] if staged else ids(spec.fields[column])
            for name in wanted:
                spec.fields[edges.column(column, name)] = edges.write(found.get(name, {}), order)


def parse(text: str, columns: Dict[str, List[str]], keys: Dict[str, str], edge_links: Optional[Dict[str, Dict[str, List[str]]]] = None) -> List[ParsedSpec]:
    """The specifications of a page. ``columns`` maps a kind to its file's columns, ``keys`` a kind to its id column and ``edge_links`` a kind to its link columns that carry edge fields."""
    out: List[ParsedSpec] = []
    kind = ""
    spec: Optional[ParsedSpec] = None
    pending: List[Tuple[str, str, List[str], int]] = []

    def close() -> None:
        if spec is not None:
            finish(spec, pending, columns.get(spec.kind, []), keys.get(spec.kind, ""), (edge_links or {}).get(spec.kind))
        pending.clear()

    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        h2, h3 = H2.match(line), H3.match(line)
        if h2 and not line.startswith("###"):
            close()
            spec, kind = None, KIND_OF_TITLE.get(h2.group(1).strip().lower(), "")
        elif h3:
            close()
            text = h3.group(1).strip()
            titled = kind == "metric" and text.startswith(metric_view.HEADING_PREFIX)
            spec = ParsedSpec(kind, "" if titled else text, number, title=text if titled else "") if kind else None
            if spec is not None:
                out.append(spec)
        elif spec is not None:
            if BASE.search(line):
                spec.base = base_of(line)
            elif line.lstrip().startswith(">") or line.strip().startswith("<!--"):
                continue
            elif spec.kind == "metric" and spec.title and not spec.heading and metric_view.id_in(line):
                spec.heading = metric_view.id_in(line)   # the id of a metric headed by the solution it measures
            elif (spec.kind == "metric" and pending and pending[-1][0].lower() == metric_view.PARAMETERS
                  and re.match(r"^\s{0,1}[-*+]\s+\*\*", line)):
                pending[-1][2].append(line)   # a method of Parameters, in bold after its bullet, is not a new field
            elif rf.LABEL.match(line) and len(line) - len(line.lstrip()) < 2:
                found = rf.LABEL.match(line)
                pending.append((rf.strip_mark(found.group(1)), found.group(2), [], number))
            elif pending:
                pending[-1][2].append(line)
            elif line.strip():
                spec.problems.append(f"line {number}: text outside any field: {line.strip()[:50]}")
    close()
    return out
