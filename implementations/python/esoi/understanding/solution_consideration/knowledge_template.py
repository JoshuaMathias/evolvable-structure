"""The library's own template for a knowledge item: its field prompts, written like the intent template's prompts and used the same way.

A knowledge row (``knowledge.csv``) is not one of the five specification types of Joshua's ``SKILL.md`` template. Its fields are defined here, by the
library (Joshua, 2026-12-15: "Keep it AI-defined"; "Make sure the questions are there for AI to use like for other fields, I just don't want to specify it
myself right now"), so the prompts below are AI-written and library-defined, not the author's words. They are shaped as template rows (``entity``, ``field_key``,
``question``, ``group``, ``required``, ``one_liner``, ``same_as``) so every place that shows a field's prompt can show them: the generated
``docs/reference/templates/knowledge.md``, the brief for writing or rating a solution's knowledge, and the help of ``esoi knowledge add``. The knowledge id, the
recorded date and the investigation link are bookkeeping and have no prompt. Standard library only.
"""
from __future__ import annotations

from typing import Dict, List

DEFINITION = ("A piece of knowledge that informs a solution's definition or implementations: a chosen assumption, a best guess, evidence, a theory, a perspective, feedback or "
              "a lesson, with where it comes from and where it holds. Each item holds one perspective, a person's or a domain's: similar claims from distinct perspectives are "
              "separate items, each worded from its own perspective, never merged into one. Defined by the ESOI library, not by the template in the author's SKILL.md.")
CONNECTS = "The Solutions it informs."
PROMPTS = (
    ("claim", "What is known, in one sentence?", True),
    ("kind", "Is it a chosen assumption, a best guess, evidence, a theory (what causes something), a perspective, feedback on this solution, or a lesson?", True),
    ("source", "Where does it come from: a measured result, public evidence with its grade, a person's own words (for feedback, who gave it), or a mistake?", True),
    ("perspective", "From whose perspective does it hold: a person's, or a domain's (a field of study or tradition)?", False),
    ("context", "In what context (population, conditions, time) does it hold?", False),
    ("status", "Does it still hold, or has it been superseded, contradicted or expired, and by what?", True),
    ("expiration", "When must it be confirmed again?", False),
)


def row(key: str, question: str, required: bool) -> Dict[str, str]:
    return {"entity": "knowledge", "field_key": key, "question": question, "group": "specify", "required": "yes" if required else "no", "one_liner": "no", "same_as": ""}


def rows() -> List[Dict[str, str]]:
    """The library's knowledge template as template rows: a definition, one row per prompted field, and the connection."""
    meta = lambda key, text: {"entity": "knowledge", "field_key": key, "question": text, "group": "meta", "required": "no", "one_liner": "no", "same_as": ""}
    return [meta("definition", DEFINITION)] + [row(*p) for p in PROMPTS] + [meta("connects_to", CONNECTS)]


def prompt_lines() -> List[str]:
    """One ``- field: prompt`` line per prompted field, marking the optional ones, for a brief an AI writes or rates knowledge from."""
    return [f"- {key}{'' if required else ' (optional)'}: {question}" for key, question, required in PROMPTS]
