"""A page of worked examples: for each field of a problem, an ideal and a solution, the template's prompt and the author's confirmed example.

The examples are records of this repository that their author went through field by field; they are named in ``esoi.toml``::

    [examples]
    page = "docs/reference/field-examples.md"
    records = ["a-problem-id", "an-ideal-id", "a-solution-id"]

The page is generated from those records (``esoi check --write-docs``) and rule S8 reports it out of date, so it never drifts from them and the
examples are quoted, never retyped. Each field shows its prompt as the template words it (one-liner guidance included) and the record's text, a list
for knowledge and tags, and a plain note for a field the example leaves empty. ``render`` is also the text of the skill's examples file. Standard library only.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple

from esoi.structure.intent_registry import one_liner
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.fields import parse_tags
from esoi.structure.intent_registry.rowedit import locate
from esoi.structure.intent_registry.template_sync.template import load_for
from esoi.understanding.readable_records import record_fields as rf
from esoi.understanding.readable_records import record_knowledge

KINDS = ("intent", "problem", "ideal", "solution", "implementation")
TITLES = {"intent": "Intent", "problem": "Problem", "ideal": "Ideal", "solution": "Solution", "implementation": "Implementation"}


def settings(config: Config) -> Tuple[str, List[str]]:
    """``(page path, record ids)`` from ``[examples]`` of the configuration ('' and [] when it names none)."""
    table = getattr(config, "examples", {}) or {}
    return str(table.get("page", "")), [str(r) for r in table.get("records", [])]


def shown(column: str, row: Dict[str, str], knowledge: Dict[str, Dict[str, str]]) -> List[str]:
    """The lines that quote one field of an example record."""
    cell = rf.norm(row.get(column, ""))
    if not cell:
        return ["_(this example leaves it empty)_"]
    if column == "knowledge":
        items = record_knowledge.items_of(cell, knowledge)
        if items is not None:
            return [f"- {' '.join(i['claim'].split())} _({i['kind']}; {' '.join(i['source'].split())})_" for i in items]
    if column == "tags":
        try:
            tags = parse_tags(cell)
        except ValueError:
            return [f"> {cell}"]
        return [f"- {t['tag']}: mitigates {', '.join(t['risk_ids']) or 'no recorded risk'}" for t in tags]
    if "\n" in cell:
        return [f"> {line}" for line in cell.split("\n")]
    return [f"> {cell}"]


def replaced(config: Config, ident: str, column: str, lessons) -> List[str]:
    """The collapsed note under an example field: what the owner's text replaced (from ``corrections.csv``) and the lesson it taught, when recorded."""
    from esoi.structure.intent_registry import corrections
    rows = [r for r in corrections.read(config) if r["record_id"] == ident and r["field"] == column]
    if not rows:
        return []
    row = rows[-1]
    out = ["<details><summary>What it replaced</summary>", ""] + [f"> {line}" for line in row["before"].split("\n")] + [""]
    if row.get("lesson_id") in lessons:
        out += [f"Lesson: {lessons[row['lesson_id']]}", ""]
    return out + ["</details>", ""]


def entries_of(found, template) -> List[Dict[str, str]]:
    """The template entries of a record's type; a sub-intent (an intent that implements a parent's solution) also carries the implementation's fields."""
    entries = list(template.get(found.kind, []))
    if found.kind == "intent" and (found.row.get("implements") or "").strip():
        have = {e["field_key"] for e in entries}
        entries += [e for e in template.get("implementation", []) if e["field_key"] not in have]
    return entries


def section(config: Config, ident: str, template, knowledge) -> List[str]:
    """The page section of one example record, or no lines when the record is not there."""
    from esoi.understanding.specification_writing import learning
    found = locate(config, ident)
    if found is None or found.kind not in KINDS:
        return []
    lessons = learning.lessons(config)
    kind = "implementation" if found.kind == "intent" and (found.row.get("implements") or "").strip() else found.kind
    out = [f"## {TITLES[kind]}: {rf.norm(found.row.get('name', '')) or ident} (`{ident}`)", ""]
    for entry in entries_of(found, template):
        column = entry["field_key"]
        if entry["group"] == "meta" or column not in found.header:
            continue
        optional = "" if entry["required"] == "yes" else " (optional)"
        prompt = " ".join(one_liner.guidance(entry).split())
        out += [f"### {rf.label_of(column)}{optional}", "", f"_Prompt: {prompt}_", ""] + shown(column, found.row, knowledge) + [""] + replaced(config, ident, column, lessons)
    return out


def render(config: Config) -> str:
    """The text of the examples page, generated from the records ``[examples]`` names."""
    _, records = settings(config)
    template = load_for(config)
    knowledge = record_knowledge.load(config)
    lines = ["# Field examples", "",
             "For each field of an intent, a problem, an ideal, a solution and an implementation: the template's prompt, then the example its author went through field by field and confirmed, and under it (collapsed) the AI text it replaced with the lesson that taught. "
             "The examples are records of this repository, quoted from them by id, so this page is regenerated with the records and never drifts (`esoi check --write-docs`). "
             "Edit the record, not this page.", ""]
    for ident in records:
        lines += section(config, ident, template, knowledge)
    return "\n".join(lines).rstrip() + "\n"


def stale(config: Config) -> List[Path]:
    """The examples page when it is out of date or missing (empty when no page is configured)."""
    page, _ = settings(config)
    if not page:
        return []
    path = config.root / page
    return [path] if not path.is_file() or path.read_text(encoding="utf-8") != render(config) else []


def write(config: Config, say=print) -> int:
    """Write the examples page when it differs from what the records generate; returns how many files were written."""
    late = stale(config)
    for path in late:
        path.write_text(render(config), encoding="utf-8")
        say(f"wrote {path.relative_to(config.root)}")
    return len(late)
