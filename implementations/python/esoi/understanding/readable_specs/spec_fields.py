"""How one field of one specification is written on a specifications page, and read back: the format both directions share.

A field is a paragraph that starts with its name in bold, as a person writes a document::

    **Who has it**: Newcomers who open an intent's folder.

    **Solution ids**:
    - [readable-specs](#readable-specs) (Readable Specifications)
    - [other-solution](../x/SPECS.md#other-solution)

The name is the column name with underscores as spaces (``who_has_it`` is ``Who has it``); reading is case and underscore blind. How a cell maps to
text, so that reading a page back gives the cell exactly (rule: ``parse(render(cell)) == cell``):

* A cell of one line is one paragraph after the name. A person may reflow it over several lines or leave the name's line empty and write below:
  the lines are joined with one space, so a line break inside a field never reaches the one-paragraph cell.
* A cell of several lines (a ``knowledge`` cell grows one dated line at a time) is a list, one line per item; a bullet (``-``, ``*``, ``+``) is
  removed on reading, a line that starts with a number and a dot is kept as written.
* A list column (ids joined by ``;`` in the cell) is a bullet list of links, each id a link to its specification when the specification exists; reading takes the link
  text, or the plain text of an item, and several ids in one item separated by ``;`` are several ids.
* A column of numbered milestones (``1. a 2. b``) or of cascading stages (``a > b``) is a list, one item each, joined back with the separator.
  A cascading stage's own text (``esoi.optimization.leaderboard.cascade_stages.TEXT_FIELDS``: instruction, rating, pass, when) is an edge
  field of that list keyed by stage name instead of a specification id, so it nests under the stage's bullet the same way::

      - self-rating [kind=idea | scale=specification-quality | tier=1 | by=either]
        - **Instruction**: The writer rates the specification...
        - **Pass**: Sound or Full in all three areas.

Standard library only.
"""
from __future__ import annotations

import re
from typing import Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.tables import SEP

LIST_COLUMNS = {"implementations", "delegates_to"}   # ``;`` lists whose name does not end ``_ids``
SINGLE_LINK_COLUMNS = {"selected", "sub_intent", "implements", "authoritative_metric_id", "solution_id"}
NUMBERED_COLUMNS = {"milestones"}
STAGED_COLUMNS = {"cascading_conditionals"}
MILESTONE_COLUMN = "milestones"   # staged too, but only when its cell is the structured form (a prose cell stays a numbered list)
MILESTONE_TEXT_FIELDS = ("sentence", "end_condition")
STAGE_SEPARATOR = " > "
STAGE_NAME = re.compile(r"^\s*([a-z][a-z0-9-]*)")
#: A cascading stage's own text fields (instruction, rating, pass, when: ``esoi.optimization.leaderboard.cascade_stages.TEXT_FIELDS``),
#: edge fields of ``cascading_conditionals`` by kind (the entity a metric's cascade belongs to), since the template's own
#: ``connects_to`` wording (``edges.edge_fields``) does not name them: they are a conditional's own text, not a connection.
STAGE_TEXT_FIELDS = ("instruction", "rating", "pass", "when")
BULLET = re.compile(r"^\s*(?:[-*+]|\d+[.)])(?:\s+(.*))?$")
ORDERED = re.compile(r"^\s*(\d+[.)]\s.*)$")
LABEL = re.compile(r"^\s*(?:[-*+]\s+)?\*\*([^*]+?)\s*:?\s*\*\*\s*:?\s*(.*)$")
LINK = re.compile(r"^\[([^\]]+)\]\([^)]*\)")
NESTED = re.compile(r"^\s+[-*+]\s+\*\*([^*]+?)\s*:?\*\*\s*:?\s*(.*)$")   # an edge field written under a link item
Resolver = Callable[[str, str], Optional[str]]   # (id, solution id for a short implementation key) -> link target or None


HUMAN_MARK = "[human]"   # written inside the bold label of a field a person wrote: ``**Name [human]**: text`` (the row's ``human_written_fields``)


def strip_mark(label: str) -> str:
    """A field label without the ``[human]`` marker; the marker is generated, never an edit, and never part of a field name."""
    text = label.strip()
    return text[: -len(HUMAN_MARK)].rstrip() if text.endswith(HUMAN_MARK) else text


def label_of(column: str) -> str:
    """The name a field has on a page: its column with spaces."""
    text = column.replace("_", " ")
    return text[:1].upper() + text[1:]


def column_of(label: str, columns: List[str]) -> Optional[str]:
    """The column a name on a page means (case blind, spaces or underscores), or None."""
    key = "_".join(label.lower().replace("_", " ").split())
    return next((c for c in columns if c.lower() == key), None)


def is_list(column: str) -> bool:
    return column.endswith("_ids") or column in LIST_COLUMNS


def is_single_link(column: str, key: str) -> bool:
    return column != key and (column in SINGLE_LINK_COLUMNS or (column.endswith("_id") and not is_list(column)))


def norm(cell: str) -> str:
    """A cell as the sync compares it: without leading and trailing space."""
    return (cell or "").strip()


def numbered_parts(cell: str) -> List[str]:
    """The items of a cell of sequentially numbered items on one line (``1. a 2. b``), or the cell whole when it is not one."""
    out, rest, number = [], cell, 1
    while True:
        nxt = re.search(rf"(?<=\S) (?={number + 1}\. )", rest)
        if not nxt:
            break
        out.append(rest[:nxt.start()])
        rest, number = rest[nxt.end():], number + 1
    return out + [rest] if out and cell.startswith("1. ") else [cell]


def staged_parts(cell: str) -> List[str]:
    """The stages of a cascading-conditionals cell: split at each `` > `` outside square brackets; the cell whole when brackets do not balance."""
    out, depth, start, i = [], 0, 0, 0
    while i < len(cell):
        ch = cell[i]
        depth += (ch == "[") - (ch == "]")
        if depth < 0:
            return [cell]
        if depth == 0 and cell.startswith(STAGE_SEPARATOR, i):
            out.append(cell[start:i])
            start = i = i + len(STAGE_SEPARATOR)
            continue
        i += 1
    return out + [cell[start:]] if depth == 0 and out else [cell]


def item_lines(items: List[str]) -> List[str]:
    return [item if ORDERED.match(item) else f"- {item}" for item in items]


def stage_name(item: str) -> str:
    """The stage name that starts a ``cascading_conditionals`` item (``name [key=value | ...]`` or bare ``name``)."""
    found = STAGE_NAME.match(item)
    return found.group(1) if found else item.strip()


def cascade_edge_links(kind: str) -> Dict[str, List[str]]:
    """The cascading-stage text fields as an edge-field map (see ``STAGE_TEXT_FIELDS``), for the entity kind whose specifications
    carry a cascade (``metric``); empty for any other kind."""
    if kind == "solution":
        return {MILESTONE_COLUMN: list(MILESTONE_TEXT_FIELDS)}
    return {"cascading_conditionals": list(STAGE_TEXT_FIELDS)} if kind == "metric" else {}


def is_structured_milestones(cell: str, edges: Optional[Dict[str, Dict[str, str]]] = None) -> bool:
    """Whether a ``milestones`` cell is the structured form (``esoi.structure.intent_registry.milestones``): bracketed keys or the owner's sentences written."""
    from esoi.structure.intent_registry import milestones
    return milestones.looks_structured(cell, edges or {})


def link_text(token: str, solution: str, resolve: Resolver, names: Dict[str, str]) -> str:
    """One id as a link to its specification (plus its name when it has one), or as plain text when no specification has it."""
    target = resolve(token, solution)
    if target is None:
        return token
    name = names.get(token) or names.get(f"{solution}:{token}", "")
    return f"[{token}]({target})" + (f" ({name})" if name else "")


def edge_lines(ident: str, edges: Dict[str, Dict[str, str]]) -> List[str]:
    """The nested lines of a link item: each edge field that has text for ``ident`` (``edges`` is ``{field: {id: text}}``)."""
    return [f"  - **{label_of(name)}:** {' '.join(values[ident].split())}" for name, values in edges.items() if values.get(ident, "").strip()]


def artifact_line(entry: artifacts.Artifact, solution: str, resolve: Resolver) -> str:
    """One artifact as a list item: a link when it is a URL or resolves to a file or folder, the reference as written otherwise, then `` | note``."""
    target = entry.reference if entry.kind == "url" else (resolve(entry.reference, solution) if entry.kind in ("code", "folder") else None)
    return (f"[{entry.reference}]({target})" if target else entry.reference) + (f" | {entry.note}" if entry.note else "")


def artifact_cell(items: List[str]) -> str:
    """The ``artifacts`` cell for the lines of the field: a link line gives its text and the note after ``|``, a plain line may hold several entries joined by ``;``."""
    entries: List[str] = []
    for text in items:
        found = LINK.match(text.strip())
        if found:
            rest = text.strip()[found.end():].strip()
            note = rest[1:].strip() if rest.startswith("|") else ""
            entries.append(artifacts.entry(found.group(1).strip(), note) if (note or not rest or rest.startswith("|")) else f"{found.group(1).strip()} {rest}")
        else:
            entries += [e.strip() for e in text.split(SEP) if e.strip()]
    return SEP.join(entries)


def render_lines(column: str, cell: str, key: str, solution: str, resolve: Resolver, names: Dict[str, str],
                 edges: Optional[Dict[str, Dict[str, str]]] = None) -> List[str]:
    """The lines that follow a field's name on a page (the first is joined to the name), for a non-empty cell. ``edges`` are the edge fields of a link column."""
    cell = norm(cell)
    if not cell:
        return [""]
    if column == "artifacts":
        return [""] + [f"- {artifact_line(a, solution, resolve)}" for a in artifacts.parse(cell)]
    if is_list(column):
        out = [""]
        for token in (t.strip() for t in cell.split(SEP) if t.strip()):
            out += [f"- {link_text(token, solution, resolve, names)}"] + edge_lines(token, edges or {})
        return out
    if is_single_link(column, key) and " " not in cell:
        return [link_text(cell, solution, resolve, names)]
    if column == MILESTONE_COLUMN and is_structured_milestones(cell, edges):
        out = [""]
        for item in staged_parts(cell):
            out += [f"- {item}"] + edge_lines(stage_name(item), edges or {})
        return out
    if column in NUMBERED_COLUMNS and len(numbered_parts(cell)) > 1:
        return [""] + numbered_parts(cell)
    if column in STAGED_COLUMNS and (len(staged_parts(cell)) > 1 or edge_lines(stage_name(cell), edges or {})):   # a single conditional with text fields is a list too, so they show
        out = [""]
        for item in staged_parts(cell):
            out += [f"- {item}"] + edge_lines(stage_name(item), edges or {})
        return out
    if "\n" in cell:
        return [""] + item_lines(cell.split("\n"))
    return [cell]


def id_of(text: str) -> str:
    """The id a link item holds: the link text, or the plain text without a trailing ``(name)``."""
    text = text.strip()
    found = LINK.match(text)
    if found:
        return found.group(1).strip()
    plain = re.match(r"^([^\s()]+)\s+\(.*\)$", text)
    return plain.group(1) if plain else text


def items_of(lines: List[str]) -> Tuple[List[str], List[str]]:
    """``(items, paragraph lines)`` of a field's lines: each bullet or numbered line starts an item and a line after it without a marker continues it."""
    items: List[str] = []
    paragraph: List[str] = []
    for raw in lines:
        line = raw.strip()
        if not line or NESTED.match(raw):
            continue
        found = BULLET.match(line)
        if found:
            items.append(line if ORDERED.match(line) else (found.group(1) or "").strip())
        elif items:
            items[-1] = f"{items[-1]} {line}".strip()
        else:
            paragraph.append(line)
    return items, paragraph


def parse_lines(column: str, key: str, first: str, rest: List[str]) -> str:
    """The cell a field's text on a page means: ``first`` is the text on the name's line, ``rest`` the lines below it."""
    items, paragraph = items_of(rest)
    if first.strip():
        paragraph.insert(0, first.strip())
    if column == "artifacts":
        return artifact_cell(items + paragraph)
    if is_list(column):
        parts = [id_of(t) for t in (items + paragraph)]
        return SEP.join(p for chunk in parts for p in (x.strip() for x in chunk.split(SEP)) if p)
    if is_single_link(column, key):
        return id_of(" ".join(items + paragraph))
    if items and column == MILESTONE_COLUMN and not any(ORDERED.match(i) for i in items):
        return STAGE_SEPARATOR.join(paragraph + items)
    if items and column in NUMBERED_COLUMNS:
        return " ".join(paragraph + items)
    if items and column in STAGED_COLUMNS:
        return STAGE_SEPARATOR.join(paragraph + items)
    if items:
        return "\n".join(paragraph + items)
    return " ".join(paragraph)


def parse_edges(rest: List[str], ident_of: Callable[[str], str] = id_of) -> Dict[str, Dict[str, str]]:
    """``{edge field: {id: text}}`` from the lines of a link field: a nested ``- **Field**: text`` under an item belongs to that item's id
    (``ident_of``: ``id_of`` for a link column, ``stage_name`` for ``cascading_conditionals``, whose items are not links). A line that
    follows an edge line and is neither a bullet nor another edge continues its text."""
    out: Dict[str, Dict[str, str]] = {}
    ident, last = "", None
    for raw in rest:
        nested = NESTED.match(raw)
        if nested and ident:
            last = (nested.group(1).strip().lower().replace(" ", "_"), ident)
            out.setdefault(last[0], {})[ident] = nested.group(2).strip()
        elif BULLET.match(raw.strip()) and raw.strip():
            item = BULLET.match(raw.strip())
            ident, last = ident_of((item.group(1) or "") if not ORDERED.match(raw.strip()) else raw.strip()), None
        elif last and raw.strip():
            out[last[0]][last[1]] = f"{out[last[0]][last[1]]} {raw.strip()}".strip()
    return out
