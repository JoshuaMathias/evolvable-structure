"""Each specification type's one-liner: the field shown next to its Name wherever specifications are listed.

The author's SKILL.md marks one field of each type ``(one-liner)``: the intent's Vision Statement, the problem's Description, the
ideal's Principle, the solution's Approach and the metric's Purpose. ``esoi template sync`` keeps that mark as the ``one_liner``
column of ``esoi_template.csv``, so this module reads the mapping from the template and never keeps its own list. Every list,
table or overview of specifications shows a specification as ``Name: <one-liner>`` through ``line``; a renderer never names the field itself.
A type the template marks no field of (an implementation) is shown by its name alone.

A solution that is applied to an intent has another one: the answer to its application question there, which the template marks too (``Application Answer``: "used as the one-liner when a solution
is applied to a new structure"). The answer may be detailed, so ``applied`` gives its first line or sentence, whole, and ``applied_line`` puts the solution's name behind it. With values and no words, the line is a sentence made of the values that differ from the default, when it is shown. With neither, the
approach of the solution stands there, and an application whose question is still open says so.

The mark is also guidance for whoever writes the field, a person or an AI, and it is no stricter than the author's own words (2026-12-13): a
one-liner is neither always one sentence nor always more than one; like a mission or vision statement it is sometimes more than one
sentence, and how long it should be is decided by the specification quality metric. The one exception is the solution's approach, where it
helps to limit it to one sentence with careful sentence structure and word choice, to summarize the strategy in one coherent flow. It is
guidance for judgement, never a length limit or a failing check: ``guidance`` adds it to the field's question wherever the library shows a
writer what to write.
"""
from __future__ import annotations

import re
from functools import lru_cache
from typing import Dict, List, Optional

Template = Dict[str, List[Dict[str, str]]]


@lru_cache(maxsize=1)
def shipped() -> Template:
    from esoi.structure.intent_registry.specs import load_template
    return load_template()


def fields(template: Optional[Template] = None) -> Dict[str, str]:
    """``{entity: field_key}`` of the one-liner of each type, from the template (the shipped one when none is given)."""
    if template is None or not any("one_liner" in r for rows in template.values() for r in rows):
        template = shipped()   # a parsed copy written before the one_liner column existed reads the shipped mapping
    out: Dict[str, str] = {}
    for entity, rows in template.items():
        key = next((r["field_key"] for r in rows if r.get("one_liner") == "yes" and r.get("group") in ("specify", "interface", "measuring")), "")   # a metric's purpose is a measuring-solution prompt, read from the resolved row
        if key:
            out[entity] = key
    return out


def field_of(entity: str, template: Optional[Template] = None) -> str:
    """The one-liner field of ``entity`` ('' for a type with none)."""
    return fields(template).get(entity, "")


def text(row: Dict[str, str], entity: str, template: Optional[Template] = None) -> str:
    """The one-liner of a specification on one line ('' when the type has none or the specification leaves it empty)."""
    key = field_of(entity, template)
    return " ".join((row.get(key, "") or "").split()) if key else ""


def line(name: str, row: Dict[str, str], entity: str, template: Optional[Template] = None) -> str:
    """``Name: <one-liner>`` for a list; the name alone when there is no one-liner, the one-liner alone when there is no name."""
    said = text(row, entity, template)
    if name and said:
        return f"{name}: {said}"
    return name or said


def applied_field(template: Optional[Template] = None) -> str:
    """The column that holds the one-liner of a use of a solution: what the template marks among the fields of an application. (A template from before version 17 marks it among the solution's fields per use.)"""
    from esoi.structure.intent_registry.edges import row_column
    for held in (template or {}, shipped()):
        for entity, rows in held.items():
            for r in rows:
                if r.get("one_liner") == "yes" and r.get("group") in ("edge", "use"):
                    return row_column(entity, r["field_key"]) if r["group"] == "edge" else r["field_key"]
    return ""


def first_of(said: str) -> str:
    """The first line of a longer text, and of that line its first sentence: never a part of a sentence."""
    head = next((line.strip() for line in (said or "").splitlines() if line.strip()), "")
    return re.split(r"(?<=[.!?\u3002\uff01\uff1f])\s+(?=[^a-z\s])", " ".join(head.split()), maxsplit=1)[0]


OPEN = "its question is not answered yet"


SHOWN_VALUES = 3


def of_values(values: Dict[str, str]) -> str:
    """``Use 8 hours as the length and my phone as the reminder.``: the values that were chosen, as a sentence to show and never to keep, because nobody said it."""
    said = [f"{first_of(str(value)).rstrip('.')} as the {name.replace('_', ' ')}" for name, value in values.items() if str(value).strip()]
    if not said:
        return ""
    if len(said) > SHOWN_VALUES:
        said = [*said[:SHOWN_VALUES], f"{len(said) - SHOWN_VALUES} more"]
    return "Use " + (" and ".join(said) if len(said) < 3 else f"{', '.join(said[:-1])}, and {said[-1]}") + "."


def applied(row: Dict[str, str], solution: Dict[str, str], asked: bool = False, template: Optional[Template] = None, values: Optional[Dict[str, str]] = None) -> str:
    """The one-liner of a solution applied to an intent: the first sentence of its answer (``row``), else the ``values`` that differ from the default (``of_values``), else the one-liner of the ``solution`` itself. ``asked``: a
    parameter waits for a value, which is said."""
    answer = first_of(str(row.get(applied_field(template)) or "")) or of_values(values or {})
    return answer or "; ".join(part for part in (text(solution, "solution", template).rstrip(".") if asked else text(solution, "solution", template), OPEN if asked else "") if part)


def applied_line(row: Dict[str, str], solution: Dict[str, str], asked: bool = False, template: Optional[Template] = None, values: Optional[Dict[str, str]] = None) -> str:
    """How a list shows it: the answer first and the solution's name behind it, or, with nothing chosen, ``Name: approach``."""
    name, said = " ".join(str(solution.get("name") or "").split()) or str(row.get("origin") or ""), applied(row, solution, asked, template, values)
    if of_values(values or {}) or first_of(str(row.get(applied_field(template)) or "")):
        return f"{said.rstrip('.')} ({name})" if name else said
    return f"{name}: {said}" if said else name


GUIDANCE = ("One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a "
            "mission or vision statement is sometimes more than one sentence; the specification quality metric decides.")
APPROACH_GUIDANCE = ("For an approach, it helps to limit it to one sentence, with careful sentence structure and word choice that summarize the "
                     "strategy in one coherent flow.")


def guidance(row: Dict[str, str]) -> str:
    """A template row's question as a writer reads it: with the one-liner guidance after it when the template marks the field."""
    question = row.get("question", "")
    if row.get("one_liner") != "yes" or row.get("group") in ("use", "edge"):      # what the answer of a use is for, the author says there himself
        return question
    extra = f" {APPROACH_GUIDANCE}" if row.get("field_key") == "approach" else ""
    return f"{question} ({GUIDANCE}{extra})"
