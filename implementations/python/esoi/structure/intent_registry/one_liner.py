"""Each record type's one-liner: the field shown next to its Name wherever records are listed.

The author's SKILL.md marks one field of each type ``(one-liner)``: the intent's Vision Statement, the problem's Description, the
ideal's Principle, the solution's Approach and the metric's Purpose. ``esoi template sync`` keeps that mark as the ``one_liner``
column of ``esoi_template.csv``, so this module reads the mapping from the template and never keeps its own list. Every list,
table or overview of records shows a record as ``Name: <one-liner>`` through ``line``; a renderer never names the field itself.
A type the template marks no field of (an implementation) is shown by its name alone.

The mark is also guidance for whoever writes the field, a person or an AI: keep it to a single short sentence (a problem's
Description names the problem in one sentence, while a solution's Description may run longer). It is guidance for judgement,
never a length limit or a failing check: ``guidance`` adds it to the field's question wherever the library shows a writer what to
write.
"""
from __future__ import annotations

from functools import lru_cache
from typing import Dict, List, Optional

Template = Dict[str, List[Dict[str, str]]]


@lru_cache(maxsize=1)
def shipped() -> Template:
    from esoi.structure.intent_registry.records import load_template
    return load_template()


def fields(template: Optional[Template] = None) -> Dict[str, str]:
    """``{entity: field_key}`` of the one-liner of each type, from the template (the shipped one when none is given)."""
    if template is None or not any("one_liner" in r for rows in template.values() for r in rows):
        template = shipped()   # a parsed copy written before the one_liner column existed reads the shipped mapping
    out: Dict[str, str] = {}
    for entity, rows in template.items():
        key = next((r["field_key"] for r in rows if r.get("one_liner") == "yes" and r.get("group") != "meta"), "")
        if key:
            out[entity] = key
    return out


def field_of(entity: str, template: Optional[Template] = None) -> str:
    """The one-liner field of ``entity`` ('' for a type with none)."""
    return fields(template).get(entity, "")


def text(row: Dict[str, str], entity: str, template: Optional[Template] = None) -> str:
    """The one-liner of a record on one line ('' when the type has none or the record leaves it empty)."""
    key = field_of(entity, template)
    return " ".join((row.get(key, "") or "").split()) if key else ""


def line(name: str, row: Dict[str, str], entity: str, template: Optional[Template] = None) -> str:
    """``Name: <one-liner>`` for a list; the name alone when there is no one-liner, the one-liner alone when there is no name."""
    said = text(row, entity, template)
    if name and said:
        return f"{name}: {said}"
    return name or said


GUIDANCE = "One-liner: keep it to a single short sentence; it is shown next to the name wherever records are listed."


def guidance(row: Dict[str, str]) -> str:
    """A template row's question as a writer reads it: with the one-liner guidance after it when the template marks the field."""
    question = row.get("question", "")
    return f"{question} ({GUIDANCE})" if row.get("one_liner") == "yes" else question
