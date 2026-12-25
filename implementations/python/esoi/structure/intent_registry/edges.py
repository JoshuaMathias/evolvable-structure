"""Edge fields: optional fields that belong to one link between two specifications, not to either specification.

The template names them under a type's connections: a solution's link to a metric carries an optional *Limitations* (what about the solution's
measures of success the metric does not measure), and its link to an ideal carries an optional *Limitations* (what about the ideal is not within
the solution's scope of measurement). ``edge_fields`` reads them from the template, so a later edge field on any link is found without new code.

Where an edge field is stored. A link is a column of ids joined by ``;`` (``metric_ids``). An edge field of that link is a column of the same
file named ``<link column>_<field>`` (``metric_ids_limitations``) whose cell is a JSON object from a linked id to the text, in the order of the link
column, written exactly as ``json.dumps(values, ensure_ascii=False)``::

    metric_ids,metric_ids_limitations
    metric-a;metric-b,"{""metric-a"": ""It cannot see tone.""}"

An id with no text has no key, and a link with no edge text has an empty cell. A key that is not in the link column is a finding (R3). The column
may be left out of a file until the first edge text is written.

A solution's link to an intent it is applied to is a row of its own, in ``applied_solutions.csv``, and its edge fields are columns there. The template names them as fields of the ``applied_solution`` and, for the
group inside it, of the ``application``; ``ROW_COLUMNS`` says in which column each stands, since the columns are older than those names.

A metric's ``cascading_conditionals`` is the one link column that is not an ``_ids`` column: its items are stage names, not specification ids, so its edge
columns (``cascading_conditionals_instruction``, ``_rating``, ``_pass``, ``_when``: ``esoi.optimization.leaderboard.cascade_stages.TEXT_FIELDS``) are
named and read the same way, keyed by stage name instead. Standard library only.
"""
from __future__ import annotations

import json
import re
from typing import Dict, List, Optional, Tuple

TARGET_COLUMN = {"Implementations": "implementations", "Metrics": "metric_ids", "Problems": "problem_ids", "Ideals": "ideal_ids", "Solutions": "solution_ids"}
#: The column of ``applied_solutions.csv`` that holds each edge field of a solution's link to the intent it is applied to, by the names the template gives them. ``Arguments`` stand in ``parameters``, as they always did.
ROW_COLUMNS = {("applied_solution", "reason"): "reason", ("applied_solution", "operator"): "operator", ("applied_solution", "implementation"): "implementation_id",
               ("application", "answer"): "application_answer", ("application", "arguments"): "parameters", ("application", "certainty"): "certainty", ("application", "reason"): "answer_reason"}
TOKEN = re.compile(r"(?P<type>Implementations|Metrics|Problems|Ideals|Solutions|Intents) (?:that|the|would|work)|\*(?P<name>\w+)\* edge field \(optional\):\s*(?P<question>[^?]*\?)")
COLUMN = re.compile(r"^(\w+_ids)_([a-z]+(?:_[a-z]+)*)$")
# A cascading conditional's per-stage text (cascade_stages.TEXT_FIELDS) is an edge field of the stage list too, keyed by stage
# name instead of a specification id; its link column (``cascading_conditionals``) does not end `_ids`, so it needs its own pattern.
STAGE_TEXT_COLUMN = re.compile(r"^(cascading_conditionals|milestones)_([a-z]+(?:_[a-z]+)*)$")   # milestones: the owner's words per key (milestones.py)
Template = Dict[str, List[Dict[str, str]]]


def edge_fields(template: Template, entity: str) -> Dict[str, List[Tuple[str, str]]]:
    """``{link column: [(edge field, its question)]}`` that the template gives the connections of ``entity``."""
    text = " ".join(r.get("question", "") for r in template.get(entity, []) if r.get("field_key") == "connects_to")
    out: Dict[str, List[Tuple[str, str]]] = {}
    link = ""
    for found in TOKEN.finditer(text):
        if found.group("type"):
            link = TARGET_COLUMN.get(found.group("type"), "")      # none for a link that is a row of its own
        elif link:
            out.setdefault(link, []).append((found.group("name").lower(), found.group("question").strip()))
    return out


def row_column(entity: str, key: str) -> str:
    """The column of ``applied_solutions.csv`` that holds a field of the link itself; one the template names and nothing here knows yet is a column of its own name."""
    return ROW_COLUMNS.get((entity, key)) or (key if entity == "applied_solution" else f"{entity}_{key}")


def column(link: str, name: str) -> str:
    """The column that holds edge field ``name`` of link column ``link``."""
    return f"{link}_{name}"


def split_column(name: str) -> Optional[Tuple[str, str]]:
    """``(link column, edge field)`` when ``name`` has the form of an edge column, else None."""
    found = COLUMN.match(name) or STAGE_TEXT_COLUMN.match(name)
    return (found.group(1), found.group(2)) if found else None


def columns_of(template: Template, entity: str) -> List[str]:
    """Every edge column the template gives ``entity``."""
    return [column(link, name) for link, fields in edge_fields(template, entity).items() for name, _ in fields]


def read(cell: str) -> Dict[str, str]:
    """The ``{id: text}`` of an edge cell (empty for an empty cell). Raises ``ValueError`` for anything but a JSON object of texts."""
    text = (cell or "").strip()
    if not text:
        return {}
    try:
        values = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"an edge cell is a JSON object from id to text: {exc}") from exc
    if not isinstance(values, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in values.items()):
        raise ValueError("an edge cell is a JSON object from id to text")
    return values


def write(values: Dict[str, str], ids: List[str]) -> str:
    """The cell for ``values``: the ids of the link in its order first, then any other key; an empty text is left out."""
    ordered = {i: values[i].strip() for i in [*ids, *values] if i in values and values[i].strip()}
    return json.dumps(ordered, ensure_ascii=False) if ordered else ""


def problems(row: Dict[str, str], label: str, links: Dict[str, List[str]]) -> List[str]:
    """R3 lines for each edge cell of ``row`` that is not a JSON object of texts or names an id its link column does not hold."""
    out: List[str] = []
    for name, cell in row.items():
        split = split_column(name)
        if not split or not (cell or "").strip():
            continue
        try:
            values = read(cell)
        except ValueError as exc:
            out.append(f"R3 {label}: {name}: {exc}")
            continue
        out += [f"R3 {label}: {name} has text for {i!r}, which {split[0]} does not list" for i in values if i not in links.get(split[0], [])]
    return out
