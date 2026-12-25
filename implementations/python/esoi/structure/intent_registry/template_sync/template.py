"""Read the intent template from a SKILL.md-style markdown file and keep a parsed copy in step with it.

The evolvable-structure skill's ``SKILL.md`` holds the "Intent specification" block: for the Intent itself, and
for each of Problem, Ideal, Solution, Implementation and Metric, a definition, a ``Specify:`` list of fields, for a
solution an ``Interface (optional)`` group, "What it's not" and "Connects to". The five specification templates follow
the Intent item after an introducing line; both are one block here. An older SKILL.md held the same items under
"Intent template definitions" without the Intent item; that heading is still read. The author refines that text, so
it is read here instead of being copied. The parsed form is ``esoi_template.csv`` with the columns
``entity, field_key, question, group, required``; groups are ``specify`` (a required column of that entity's
specifications), ``interface`` (optional: the children of the ``Interface (optional):`` line, or of an older ``If technology, specify interface details:`` header; the group sits where the template places it and has no row of its own) ``use`` (optional, recorded per use of the thing, not a column of its specification), ``edge`` (a field of a link that is a row of its own, such as the ``reason`` of an applied solution; a column there), ``measuring`` (the prompts a SOLUTION uses when it carries out a metric; not columns of the metric) and ``meta`` (the definition, "What it's
not" and "Connects to" text, not a column).

Field keys are snake_case of the label (``Measures of Success`` -> ``measures_of_success``). A bare question has no label,
so ``BARE_KEYS`` maps each to a short stable key by the words that identify it; refining the wording of a
question keeps its key as long as those words stay. An unmapped bare question gets a key from its first words
and is reported.

A ``Specify`` line of the Intent item that begins ``Implementation fields:`` (or ``Implementation fields (linked):``) is only a note: a sub-intent (an intent whose
``implements`` names a parent's solution) is an implementation by type and carries every field of the Implementation template, so
nothing is listed for the intent.

A field line that ends in a colon and asks nothing (``The solution's metric:``) is the header of a group, and the lines indented under it are fields
(``Record: ...``). A header that names ``prompts for solutions`` (``GROUPS``) makes its fields group ``measuring``; any other group's fields are
ordinary ``specify`` fields.

A bare label indented under a field line, with no question, is a field of its
own, unless the guidance of the field above says they are not part of its specification (``PER_USE``: "not part of the solution's spec"; the author's words for what an end user specifies per use): then they are group ``use``,
optional, with no column in the specifications, kept in the template csv so the docs can show them. A deeper line with a colon is guidance for the
field above it (the milestone's end condition, met and target time stay inside the ``milestones`` text).

A field line written ``Name (optional): ...`` is optional: its row has ``required`` = ``no`` (an interface field is always
``no``), the generated spec-headers still list its column, and the checks (S26) neither demand it nor its text.
A field line written ``Name (one-liner): ...`` the type's one-liner: its row has ``one_liner`` = ``yes``; lists show it beside the name and writers are given
the guidance of ``one_liner.py`` (never a length check). Markers combine (``Name (optional, one-liner): ...``) and may carry a note after a semicolon.

A field of a link belongs to neither end of it. Whatever stands beneath a link under ``Connects to`` is one, by its place: ``Reason (optional): Why ...?`` as well as ``*Reason* edge field (optional): Why ...?``. A line there
that asks nothing (``Application (optional):``) is a group, one level deep, and the lines beneath it are its fields. A link that is a row of its own (``EDGE_ROWS``: an applied solution) gives rows of group ``edge``, of the entity
``applied_solution``, or of the group's name (``application``): ``edges.ROW_COLUMNS`` says in which column of ``applied_solutions.csv`` each is kept. Any other link is a list of ids in a cell, and its edge field is the column
``<link column>_<field>`` beside it: it needs no row here, stays in the text of ``connects_to``, and ``edges.py`` reads it there.

A field another entity defines is recorded, not copied: when an item's note says that its ``name and purpose fields are the same
as solution's fields``, those rows carry ``same_as`` = ``solution.name`` and ``solution.purpose`` (a metric that is a solution
uses the solution's fields; ``shared_definition`` gives the definition to use).

The parser is tolerant: an empty ``- `` bullet (an unfinished section) is skipped and counted, bullets and
indentation may vary, and a missing section is reported, not fatal. A repository without the skill uses the copy
shipped in ``esoi/data/esoi_template.csv``.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry import one_liner
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.edges import row_column
from esoi.structure.intent_registry.tables import render_csv

ENTITIES = ["intent", "problem", "ideal", "solution", "implementation", "metric"]
COLUMNS = ["entity", "field_key", "question", "group", "required", "one_liner", "same_as"]
START = "<!-- esoi-template:start (generated by `esoi template sync`; do not edit) -->"
END = "<!-- esoi-template:end -->"
MARKER = re.compile(r"<!-- esoi-template:start[^>]*-->")

# (entity, regex on the lowercased question, key). First match wins. Keep these as keywords of the idea,
# not of the wording, so refining a question does not rename its column. (The skill now labels every problem field, so
# the problem entries only serve an older SKILL.md whose problem questions are bare.)
BARE_KEYS = [
    ("problem", r"what is the problem", "description"),
    ("problem", r"\bwho\b", "who_has_it"),
    ("problem", r"\bmatter", "significance"),
    ("problem", r"\bhard\b|difficult|not already resolved", "impediment"),
    ("problem", r"workaround|already attempt|existing", "workarounds"),
    ("solution", r"when and how|other information", "usage_notes"),
    ("solution", r"effects", "effects"),
]
#: Labels that the author writes indented under another field but which are columns of their own (``Formula`` sits under ``Cascading Conditionals``); any other deeper labelled line is guidance for the field above it.
NESTED_FIELDS = {"formula"}
USED_AS_ONE_LINER = re.compile(r"\bused as the one-liner\b", re.I)   # a per-use field whose guidance says it is the one-liner of a use (``one_liner.applied``)
PER_USE = re.compile(r"not part of the \w+'s spec", re.I)   # a field's guidance saying its sub-fields are specified per use, not in the specification
INTERFACE = re.compile(r"^interface\s*(?:\([^)]*\))?\s*:?\s*$", re.I)   # "Interface (optional; every field has a list of items with name and value; ...):" is the same header
HEADER = re.compile(r"^(specify|if technology[^:]*|what it'?s not|connects to)\s*:\s*(.*)$", re.I)
ITEM = re.compile(r"^-\s+(?:[A-Z][a-z]+\s+)?\*\*(\w[\w ]*)\*\*\s*:\s*(.*)$")   # "- Motivating **Problem**:": an adjective may precede the bold template name
LABELLED = re.compile(r"^([A-Z][A-Za-z]*(?: [A-Za-z]+){0,3}):\s*(.*)$")
EDGE = re.compile(r"^\*?([A-Z]\w*(?: \w+){0,3}?)\*?\s*(?:edge field\s*)?(\([^)]*\))?\s*:\s*(.*)$")   # "*Reason* edge field (optional): Why ...?", or as well "Reason (optional): Why ...?"
LINK = re.compile(r"\*\*(\w[\w ]*)\*\*")   # the kind of specification a line under "Connects to" links to
#: The links that are a row of their own, by ``(entity, kind it links to)``, with the name of that row: their edge fields are fields of it. An applied solution is the link of a solution to the intent it is applied to.
EDGE_ROWS = {("solution", "intents"): "applied_solution"}
GROUP_LINE = re.compile(r"^[^:?]{3,120}:$")   # a field line that ends in a colon and asks nothing: the header of a group of fields
#: Group headers the template writes under a ``Specify`` list: (regex on the lowercased header, row group). A group that is not listed holds ordinary specify fields.
GROUPS = [(re.compile(r"prompts for solutions"), "measuring")]


def snake(text: str) -> str:
    text = re.sub(r"\([^)]*\)", " ", text)
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("**", "")).strip()


BLOCK_START = ("intent specification", "intent template definitions")
INTRO = re.compile(r"^the .{0,80}templates?\b.*:\s*$", re.I)


def template_lines(skill_text: str) -> List[str]:
    """The lines of the template block: from its heading line ("Intent specification:", or the older "Intent
    template definitions") to the first unindented line that is neither an item, blank, nor an introducing line
    such as "The five specification templates within an intent (...):", or to the next ``#`` heading."""
    lines = skill_text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.lower().startswith(BLOCK_START)), None)
    if start is None:
        return []
    block = []
    for line in lines[start + 1:]:
        if line.startswith("#"):
            break
        if line.strip() and not line.startswith((" ", "\t")) and not ITEM.match(line) and not INTRO.match(line.strip()):
            break
        block.append(line)
    return block


MARKED = re.compile(r"^([A-Z][A-Za-z]*(?: [A-Za-z]+){0,3})\s*\(([^)]*)\)\s*(?=:|$)")
SUBFIELD = re.compile(r"^[A-Z][A-Za-z]*(?: [A-Za-z]+){0,3}(?:\s*\((?:optional|one-liner)(?:, (?:optional|one-liner))*\))?$")
MARKERS = {"optional", "one-liner"}


def split_markers(text: str) -> Tuple[str, set]:
    """The field line without its marker and the set of markers it had (``optional``, ``one-liner``). The marker sits right
    after the field name, as in ``Knowledge (optional): What ...`` or ``Approach (one-liner): ...``; the name itself never
    carries it. Markers combine with commas and may carry a note after a semicolon, as in ``Cascading Conditionals
    (optional; for any case ...): If ...``, which is dropped with them. Parentheses holding anything else are left alone."""
    found = MARKED.match(text)
    if not found:
        return text, set()
    flags = {f.strip().lower() for f in found.group(2).split(";", 1)[0].split(",")}
    if not flags or not flags <= MARKERS:
        return text, set()
    return found.group(1) + text[found.end():], flags


def split_optional(text: str) -> Tuple[str, bool]:
    """The field line without its markers, and whether one of them was ``optional``."""
    stripped, flags = split_markers(text)
    return stripped, "optional" in flags


def bare_key(entity: str, text: str) -> Tuple[str, str, bool]:
    """(key, question, mapped) for a field line that carries no label: a known bare question, a short bare label, or a guessed key."""
    lowered = text.lower()
    for ent, pattern, key in BARE_KEYS:
        if ent == entity and re.search(pattern, lowered):
            return key, clean(text), True
    if "?" not in text and len(snake(text).split("_")) <= 3:
        return snake(text), clean(text), True            # a bare label such as Parameters or Advantages
    skip = {"what", "is", "the", "a", "an", "of", "does", "do", "how", "would"}
    words = [w for w in snake(text).split("_") if w not in skip]
    return "_".join(words[:3]) or "field", clean(text), False


def field_key(entity: str, text: str) -> Tuple[str, str, bool]:
    """(key, question, mapped) for one field line with its bullet removed."""
    labelled = LABELLED.match(text)
    if labelled and "?" not in labelled.group(1):
        return snake(labelled.group(1)), clean(labelled.group(2)) or clean(labelled.group(1)), True
    return bare_key(entity, text)


def section_of(name: str) -> str:
    """The section a heading line opens: specify, interface, not or connects."""
    return "specify" if name == "specify" else "interface" if name.startswith("if technology") else \
        "not" if name.startswith("what") else "connects"


def open_interface(current: dict, state: dict, indent: int) -> None:
    """Start the interface group at the current place of the field list: the fields indented deeper than its line are its children."""
    current["interface_at"] = len(current["specify"])
    state["section"] = "interface"
    state["group_indent"] = indent
    state["field_indent"] = state["indent"]


def note_connection(current: dict, state: dict, stripped: str, indent: int) -> None:
    """Keep a line under "Connects to". A line that names a kind in bold is a link. What stands beneath it is a field of that link, by its place alone; one without a question of its own is a group, and the lines beneath it are
    its fields. A line deeper than a field is guidance for it."""
    link, field = LINK.search(stripped), EDGE.match(stripped)
    if state["edge_of"] is None or indent <= state["edge_of"][1]:
        state.update(edge_of=(link.group(1).lower(), indent) if link else None, edge_group=None, edge_at=-1)
        current["connects"].append(stripped)
        return
    if state["edge_group"] and indent <= state["edge_group"][1]:
        state.update(edge_group=None, edge_at=-1)
    row = EDGE_ROWS.get((current["entity"], state["edge_of"][0]), "")
    if field is None or field.group(1) == "Note" or 0 <= state["edge_at"] < indent:
        held = current["edges"] if row and current["edges"] and state["edge_at"] >= 0 else None
        if held:
            held[-1] = (held[-1][0], f"{held[-1][1]} {stripped}")
        elif not row:
            current["connects"].append(stripped)
        return
    name, marks, question = field.group(1), field.group(2) or "(optional)", field.group(3).strip()
    if not question and state["edge_group"] is None:
        state.update(edge_group=(snake(name), indent), edge_at=-1)
        return
    state["edge_at"], group = indent, state["edge_group"][0] if state["edge_group"] else ""
    if row:
        current["edges"].append((group or row, f"{name} {marks}: {question or name}"))
    else:      # a column beside the link's ids, which ``edges.py`` reads from this text
        current["connects"].append(f"*{f'{group}_{snake(name)}' if group else name}* edge field {marks}: {question or name}")


def add_to_section(current: dict, state: dict, raw: str, line: str, stripped: str) -> None:
    """Add a field line, or a continuation of the definition, to the item being read."""
    section = state["section"]
    indent = len(raw) - len(raw.lstrip())
    if section == "interface" and state["group_indent"] >= 0 and indent <= state["group_indent"]:
        section = state["section"] = "specify"        # a field at the indent of the ``Interface`` line ends the group
        state["indent"] = state["field_indent"]
    if section == "specify" and INTERFACE.match(stripped) and current["specify"] and indent <= state["indent"]:
        open_interface(current, state, indent)
        return
    if section == "specify" and state.get("group") is not None and indent <= state["group"][1]:
        state["group"] = None                          # a line at the indent of the group header ends the group
    if section == "specify" and state.get("group") is not None:
        group_indent, child_indent = state["group"][1], state["group"][2]
        if child_indent is None or indent <= child_indent:
            if LABELLED.match(split_markers(stripped)[0]):
                state["group"] = (state["group"][0], group_indent, indent)
                current["specify"].append(stripped)    # a field of the group
                current["groups"][len(current["specify"]) - 1] = state["group"][0]
                return
        elif current["specify"]:
            nested = LABELLED.match(split_markers(stripped)[0])
            if nested and snake(nested.group(1)) in NESTED_FIELDS:
                current["specify"].append(stripped)    # a nested field of its own (``Formula``), of the same group
                current["groups"][len(current["specify"]) - 1] = state["group"][0]
            else:
                current["specify"][-1] += " " + stripped   # deeper than a field of the group: guidance for it
            return
    if section == "specify" and GROUP_LINE.match(stripped) and (indent <= state["indent"] or not current["specify"]) and not stripped.startswith(("Note", "Application")):
        group = next((name for pattern, name in GROUPS if pattern.search(stripped.lower())), "specify")
        state["group"] = (group, indent, None)         # a group of fields: the lines indented under it are fields, the line itself is not
        state["indent"] = indent
        return
    if section == "specify" and current[section] and indent > state["indent"] >= 0 and (SUBFIELD.match(stripped) or split_markers(stripped)[1]) \
            and PER_USE.search(current[section][-1]):
        current["use"].append(stripped)               # a sub-field of a field whose guidance says these are specified per use: recorded per use, no column
    elif section == "specify" and current[section] and indent > state["indent"] >= 0 and LABELLED.match(split_markers(stripped)[0]) \
            and snake(LABELLED.match(split_markers(stripped)[0]).group(1)) in NESTED_FIELDS:
        current[section].append(stripped)             # deeper, but a field of its own (``Formula`` under ``Cascading Conditionals``); its own deeper lines are its guidance
    elif section == "specify" and current[section] and indent > state["indent"] >= 0 and SUBFIELD.match(stripped):
        current[section].append(stripped)             # deeper, a bare label such as ``Application Answer (optional)``: a field of its own
    elif section in ("specify", "interface") and current[section] and indent > state["indent"] >= 0:
        current[section][-1] += " " + stripped        # deeper than its field line: guidance for that field
    elif section == "connects":
        note_connection(current, state, stripped, indent)
    elif section in ("specify", "interface", "not"):
        current[section].append(stripped)
        state["indent"] = indent
    elif section == "definition":
        current["definition"] += " " + stripped


def read_line(items: List[dict], state: dict, raw: str) -> None:
    """Fold one line of the template block into the items; ``state`` holds the item being read, its section and the indent of its field lines."""
    line = raw.strip()
    top_level = not raw.startswith((" ", "\t"))
    if INTRO.match(line) and top_level:
        state["current"] = None
        return
    item = ITEM.match(line) if top_level else None
    if item:
        state["current"] = {"entity": item.group(1).strip().lower(), "definition": item.group(2).strip(),
                            "specify": [], "interface": [], "not": [], "connects": [], "use": [], "empty": 0, "interface_at": None, "groups": {}, "edges": []}
        items.append(state["current"])
        state["section"] = "definition"
        return
    current = state["current"]
    if current is None:
        return
    stripped = re.sub(r"^-\s*", "", line)
    header = HEADER.match(stripped)
    if header:
        state["section"] = section_of(header.group(1).lower())
        state["group"] = None
        state["group_indent"] = -1
        state.update(edge_of=None, edge_group=None, edge_at=-1)
        if state["section"] == "interface":
            current["interface_at"] = len(current["specify"])
        if header.group(2).strip() and state["section"] in ("not", "connects"):
            current[state["section"]].append(header.group(2).strip())
    elif line in ("-", ""):
        current["empty"] += 1
    else:
        add_to_section(current, state, raw, line, stripped)


NOTES = re.compile(r"^implementation fields\s*(?:\([^)]*\))?\s*:", re.I)   # "Implementation fields (linked):" is the same note


def said_per_use(row: Dict[str, str]) -> str:
    """A per-use field by its name, with what the author says of it."""
    name = row["field_key"].replace("_", " ").title()
    return name if row["question"].lower() == name.lower() else f"{name} ({row['question'].rstrip('.')})"


def edge_name(row: Dict[str, str]) -> str:
    """A field of a link by its whole name: ``Application: Arguments``."""
    return f"{row['entity'].replace('_', ' ').capitalize()}: {row['field_key'].replace('_', ' ').capitalize()}"


def question_row(entity: str, group: str, text: str, keys: set, notes: List[str]) -> Optional[Dict[str, str]]:
    """The template row of one question, or None for a duplicate key (noted); a guessed key is noted too."""
    text, flags = split_markers(text)
    key, question, mapped = field_key(entity, text)
    if key in keys:
        notes.append(f"{entity}: duplicate key {key!r} skipped")
        return None
    keys.add(key)
    if not mapped:
        notes.append(f"{entity}: bare question {question!r} has no entry in BARE_KEYS; key {key!r} guessed")
    return {"entity": entity, "field_key": key, "question": question, "group": group,
            "required": "yes" if group == "specify" and "optional" not in flags else "no",   # a measuring-solution prompt is a solution's field, never required of the metric
            "one_liner": "yes" if "one-liner" in flags or (group in ("use", "edge") and USED_AS_ONE_LINER.search(question)) else "no", "same_as": ""}


def meta_row(entity: str, key: str, text: str) -> Dict[str, str]:
    return {"entity": entity, "field_key": key, "question": text, "group": "meta", "required": "no", "one_liner": "no", "same_as": ""}


SHARED = re.compile(r"\bthe ((?:\w+, )*\w+(?: and \w+)?) fields? (?:is|are) the same as (?:an? |the )?(\w+?)(?:'s)? fields?\b", re.I)


def mark_shared(rows: List[Dict[str, str]], definition: str) -> None:
    """Set ``same_as`` on the fields the item's definition says another entity defines, as in the metric's note "the name and
    purpose fields are the same as solution's fields"."""
    for found in SHARED.finditer(definition):
        owner = found.group(2).lower()
        for name in re.split(r",\s*|\s+and\s+", found.group(1)):
            for row in rows:
                if row["group"] != "meta" and row["field_key"] == snake(name) and owner in ENTITIES:
                    row["same_as"] = f"{owner}.{snake(name)}"


def shared_definition(template: Dict[str, List[Dict[str, str]]], entity: str, key: str) -> Dict[str, str]:
    """The template row that defines field ``key`` of ``entity``: the other entity's row when ``same_as`` names one, else its own."""
    own = next((r for r in template.get(entity, []) if r["field_key"] == key), {})
    owner, _, field = (own.get("same_as") or "").partition(".")
    return next((r for r in template.get(owner, []) if r["field_key"] == field), own) if owner else own


def item_rows(item: dict, notes: List[str]) -> List[Dict[str, str]]:
    """The template rows of one entity item; notes about duplicates, guessed keys and empty bullets are appended to ``notes``."""
    entity = item["entity"]
    rows = [meta_row(entity, "definition", clean(item["definition"]))]
    keys: set = set()
    at = len(item["specify"]) if item["interface_at"] is None else item["interface_at"]
    groups = item.get("groups", {})
    own = lambda i: groups.get(i, "specify")              # a field of a named group (``measuring``) is a row of that group, never a column of the specification
    ordered = [(own(i), t) for i, t in enumerate(item["specify"][:at])] + [("interface", t) for t in item["interface"]] \
        + [(own(i), t) for i, t in enumerate(item["specify"][at:], start=at)] + [("use", t) for t in item["use"]]   # the interface group sits where the template places it
    for group, text in ordered:
        if group in ("specify", "measuring") and NOTES.match(text.strip()):
            notes.append(f"{entity}: line {text.strip()[:40]!r} is a note, not a field: a sub-intent is an implementation by type and carries every implementation field")
            continue
        row = question_row(entity, group, text, keys, notes)
        if row is not None:
            rows.append(row)
    for name, key in (("not", "what_it_is_not"), ("connects", "connects_to")):
        if item[name]:
            rows.append(meta_row(entity, key, clean(" ".join(item[name]))))
    mark_shared(rows, rows[0]["question"])
    if item["empty"]:
        notes.append(f"{entity}: {amount(item['empty'], 'empty bullet')} skipped (section unfinished)")
    keys_of: Dict[str, set] = {}
    edges = [r for of, text in item.get("edges", []) if (r := question_row(of, "edge", text, keys_of.setdefault(of, set()), notes)) is not None]
    required = [r for r in rows if r["group"] == "specify" and r["required"] == "yes"]
    optional_specify = [r for r in rows if r["group"] == "specify" and r["required"] != "yes"]
    optional = [r for r in rows if r["group"] == "interface"]
    per_use = [r for r in rows if r["group"] == "use"]
    measuring = [r for r in rows if r["group"] == "measuring"]
    notes.append(f"{entity}: {amount(len(required), 'required field')}, {amount(len(optional_specify), 'optional specify field')}, {amount(len(optional), 'interface field')}"
                 + (f", {amount(len(per_use), 'per-use field')}" if per_use else "")
                 + (f", {amount(len(edges), 'field')} of a link that is a row of its own" if edges else "")
                 + (f", {amount(len(measuring), 'measuring-solution prompt')}" if measuring else ""))
    return rows + edges


def parse(skill_text: str) -> Tuple[List[Dict[str, str]], List[str]]:
    """The template rows and a list of notes about what was parsed, skipped or guessed."""
    notes: List[str] = []
    rows: List[Dict[str, str]] = []
    block = template_lines(skill_text)
    if not block:
        return rows, ["No 'Intent specification' block found"]
    items: List[dict] = []
    state = {"current": None, "section": "", "indent": -1, "group_indent": -1, "field_indent": -1, "group": None, "edge_of": None, "edge_group": None, "edge_at": -1}
    for raw in block:
        if raw.strip():
            read_line(items, state, raw)
    seen = {i["entity"] for i in items}
    for missing in [e for e in ENTITIES if e not in seen]:
        notes.append(f"{missing}: section missing from the source")
    for item in items:
        rows += item_rows(item, notes)
    return rows, notes


def render_template_csv(rows: List[Dict[str, str]]) -> str:
    return render_csv(COLUMNS, rows)


def render_section(rows: List[Dict[str, str]]) -> str:
    """The generated standard-document section: one table per entity of the fields its specifications carry."""
    out = [START, "", "Generated from the intent template by `esoi template sync`; the specifications in the structure",
           "folder carry exactly these columns (a `Specify:` field is required, an interface field is optional and",
           "meant for a solution that is technology).", ""]
    for entity in ENTITIES:
        mine = [r for r in rows if r["entity"] == entity]
        if not mine:
            continue
        meta = {r["field_key"]: r["question"] for r in mine if r["group"] == "meta"}
        out.append(f"**{entity.capitalize()}**: {meta.get('definition', '')}")
        out.append("")
        out.append("| Column | Required | Question |")
        out.append("|---|---|---|")
        for r in mine:
            if r["group"] in ("specify", "interface"):
                out.append(f"| `{r['field_key']}` | {r['required']} | {one_liner.guidance(r).replace('|', '/')} |")
        measuring = [r for r in mine if r["group"] == "measuring"]
        if measuring:
            out.append("")
            out.append("Not columns of the " + entity + ": when a solution carries out the " + entity + ", its fields use these prompts. "
                       + " ".join(f"**{r['field_key'].replace('_', ' ').capitalize()}**: {one_liner.guidance(r).replace('|', '/')}" for r in measuring))
        per_use = [r for r in mine if r["group"] == "use"]
        if per_use:
            out.append("")
            out.append("Recorded per use, not in the specification: " + "; ".join(said_per_use(r) for r in per_use) + ".")
        edges = [r for r in rows if r["group"] == "edge"] if entity in {of for of, _ in EDGE_ROWS} else []
        if edges:
            out += ["", f"Recorded where the {entity} is applied to an intent, not in the specification. Every field is optional and a column of `applied_solutions.csv`:", "", "| Field | Column | Question |", "|---|---|---|"]
            out += [f"| {edge_name(r)} | `{row_column(r['entity'], r['field_key'])}` | {r['question'].replace('|', '/')} |" for r in edges]
        for key, label in (("what_it_is_not", "What it is not"), ("connects_to", "Connects to")):
            if key in meta:
                out.append("")
                out.append(f"{label}: {meta[key]}")
        out.append("")
    out.append(END)
    return "\n".join(out)


def apply_section(document: str, section: str) -> str:
    """Replace the generated section of a document; a document without the markers is returned unchanged."""
    if MARKER.search(document) and END in document:
        head = MARKER.split(document, 1)[0]
        return head + section + document.split(END, 1)[1]
    return document


def template_csv_path(config: Config) -> Path:
    return config.structure / (config.template_csv or "esoi_template.csv")


def standard_doc_path(config: Config) -> Path:
    return config.structure / "STANDARD.md"


def load_for(config: Config) -> Dict[str, List[Dict[str, str]]]:
    """The template this repository's specifications are checked against: its own parsed copy, else the shipped one."""
    from esoi.structure.intent_registry.specs import load_template
    own = template_csv_path(config)
    return load_template(own if own.exists() else None)


def stale_against_source(config: Config) -> Optional[bool]:
    """Whether the committed parsed copy differs from the source; ``None`` when the source cannot be read here."""
    path = config.template_source_path()
    own = template_csv_path(config)
    if path is None or not path.exists() or not own.exists():
        return None
    rows, _ = parse(path.read_text(encoding="utf-8"))
    return render_template_csv(rows) != own.read_text(encoding="utf-8")
