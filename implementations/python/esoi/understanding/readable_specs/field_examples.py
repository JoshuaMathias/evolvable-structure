"""A page of worked examples: for each field of an intent, a problem, an ideal, a solution, an implementation and a metric, the template's
prompt and the author's confirmed example.

The examples are specifications of this repository that their author went through field by field; they are named in ``esoi.toml``::

    [examples]
    page = "docs/reference/field-examples.md"
    records = ["a-problem-id", "an-ideal-id", "a-solution-id"]

The page is generated from those specifications (``esoi check --write-docs``) and rule S8 reports it out of date, so it never drifts from them and the
examples are quoted, never retyped. Each field shows its prompt as the template words it (one-liner guidance included) and the specification's text, a list
for knowledge and tags, a nested list of settings and text fields for a metric's cascading conditionals, and a plain note for a field the example
leaves empty.

``render`` is also the text of the skill's examples file, ``principles/field_examples.md`` in the author's skill source: ``skill_text`` is its
sections (the page's own title and intro left out, since the skill file keeps its own) and ``refresh_skill_source`` writes them there, kept current
by ``esoi skill refresh-examples --source <skill folder>``. Standard library only.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple

from esoi.structure.intent_registry import one_liner
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.fields import parse_tags
from esoi.structure.intent_registry.rowedit import locate
from esoi.structure.intent_registry.template_sync.template import load_for
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.readable_specs import spec_knowledge

KINDS = ("intent", "problem", "ideal", "solution", "implementation", "metric")
TITLES = {"intent": "Intent", "problem": "Problem", "ideal": "Ideal", "solution": "Solution", "implementation": "Implementation", "metric": "Metric"}


def settings(config: Config) -> Tuple[str, List[str]]:
    """``(page path, specification ids)`` from ``[examples]`` of the configuration ('' and [] when it names none)."""
    table = getattr(config, "examples", {}) or {}
    return str(table.get("page", "")), [str(r) for r in table.get("records", [])]


def cascade_lines(row: Dict[str, str]) -> List[str]:
    """The lines that quote a metric's ``cascading_conditionals``: each stage's settings, then its text fields
    (instruction, rating, pass, when: ``esoi.optimization.leaderboard.cascade_stages``)."""
    from esoi.optimization.leaderboard import cascade_stages
    stages, errors = cascade_stages.parse(row.get("cascading_conditionals", ""))
    if errors:
        return [f"> {row.get('cascading_conditionals', '')}"]
    stages = cascade_stages.with_texts(stages, cascade_stages.stage_texts(row))
    out: List[str] = []
    for stage in stages:
        bracket = ", ".join(f"{k}={v}" for k, v in (
            ("kind", stage.kind), ("scale", stage.scale), ("sample", stage.sample),
            ("real", "" if stage.real is None else ("yes" if stage.real else "no")), ("gate", stage.gate), ("tier", stage.tier), ("by", stage.by)) if v)
        out.append(f"- **{stage.name}** ({bracket})" if bracket else f"- **{stage.name}**")
        for field, text in (("Instruction", stage.instruction), ("Rating", stage.rating), ("Pass", stage.pass_text), ("When", stage.when)):
            if text:
                out.append(f"  - **{field}**: {text}")
    return out


def shown(column: str, row: Dict[str, str], knowledge: Dict[str, Dict[str, str]]) -> List[str]:
    """The lines that quote one field of an example specification."""
    cell = rf.norm(row.get(column, ""))
    if column == "cascading_conditionals" and cell:
        return cascade_lines(row)
    if not cell:
        return ["_(this example leaves it empty)_"]
    if column == "knowledge":
        items = spec_knowledge.items_of(cell, knowledge)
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
    rows = [r for r in corrections.read(config) if r["spec_id"] == ident and r["field"] == column]
    if not rows:
        return []
    row = rows[-1]
    out = ["<details><summary>What it replaced</summary>", ""] + [f"> {line}" for line in row["before"].split("\n")] + [""]
    if row.get("lesson_id") in lessons:
        out += [f"Lesson: {lessons[row['lesson_id']]}", ""]
    return out + ["</details>", ""]


def entries_of(found, template) -> List[Dict[str, str]]:
    """The template entries of a specification's type; a sub-intent (an intent that implements a parent's solution) also carries the implementation's fields."""
    entries = list(template.get(found.kind, []))
    if found.kind == "intent" and (found.row.get("implements") or "").strip():
        have = {e["field_key"] for e in entries}
        entries += [e for e in template.get("implementation", []) if e["field_key"] not in have]
    return entries


def heading_lines(config: Config, found, kind: str, ident: str) -> List[str]:
    """The heading of an example: ``## <Kind>: <name> (`id`)``; a metric is ``## Metric for <name of the solution it measures> (`id`)`` (never its bare id),
    with the measuring solutions it applies in a small line beneath."""
    if kind == "metric":
        from esoi.structure.intent_registry import intents, measuring
        from esoi.structure.intent_registry.tables import read_csv
        from esoi.understanding.specification_correction import spec_page_metric
        names = {r.get("solution_id", ""): r.get("name", "") for _, folder in intents.folders(config) for r in read_csv(folder / "solutions.csv")}
        sid = spec_page_metric.measured_by(found.row)
        if sid and names.get(sid):
            out = [f"## {spec_page_metric.HEADING_PREFIX}{rf.norm(names[sid])} (`{ident}`)", ""]
            applied = [rf.norm(names.get(m, "")) or m for m in measuring.measuring_ids(found.row)]
            return out + ([f"<sub>Applies: {', '.join(applied)}</sub>", ""] if applied else [])
    return [f"## {TITLES[kind]}: {rf.norm(found.row.get('name', '')) or ident} (`{ident}`)", ""]


def section(config: Config, ident: str, template, knowledge) -> List[str]:
    """The page section of one example specification, or no lines when the specification is not there."""
    from esoi.understanding.specification_writing import learning
    found = locate(config, ident)
    if found is None or found.kind not in KINDS:
        return []
    lessons = learning.lessons(config)
    kind = "implementation" if found.kind == "intent" and (found.row.get("implements") or "").strip() else found.kind
    out = heading_lines(config, found, kind, ident)
    for entry in entries_of(found, template):
        column = entry["field_key"]
        if entry["group"] not in ("specify", "interface") or column not in found.header:
            continue
        optional = "" if entry["required"] == "yes" else " (optional)"
        prompt = " ".join(one_liner.guidance(entry).split())
        out += [f"### {rf.label_of(column)}{optional}", "", f"_Prompt: {prompt}_", ""] + shown(column, found.row, knowledge) + [""] + replaced(config, ident, column, lessons)
    return out


def render(config: Config) -> str:
    """The text of the examples page, generated from the specifications ``[examples]`` names."""
    _, specs = settings(config)
    template = load_for(config)
    knowledge = spec_knowledge.load(config)
    lines = ["# Field examples", "",
             "For each field of an intent, a problem, an ideal, a solution and an implementation: the template's prompt, then the example its author went through field by field and confirmed, and under it (collapsed) the AI text it replaced with the lesson that taught. "
             "The examples are specifications of this repository, quoted from them by id, so this page is regenerated with the specifications and never drifts (`esoi check --write-docs`). "
             "Edit the specification, not this page.", ""]
    for ident in specs:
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
    """Write the examples page when it differs from what the specifications generate; returns how many files were written."""
    late = stale(config)
    for path in late:
        path.write_text(render(config), encoding="utf-8")
        say(f"wrote {path.relative_to(config.root)}")
    return len(late)


SKILL_INTRO = (
    "# Field examples\n\n"
    "Read this when you write or review the fields of an intent, a problem, an ideal, a solution, an implementation or a metric (its "
    "cascading conditionals included). For each field: the template's prompt, then the example its author went through field by field and "
    "confirmed. The examples are ESOI's own specifications (so they stay neutral), copied from the ESOI repository's `docs/reference/field-examples.md`, "
    "which is generated from them; refresh this file from that page with `esoi skill refresh-examples --source <this skill's folder>`. The "
    "examples show a level of care to match, not a length or a number of sentences to copy: how long a one-liner should be is decided by the "
    "specification quality metric, and only an approach is best kept to one sentence of careful structure.\n"
)


def skill_text(config: Config) -> str:
    """The sections of the examples page, without its own title and intro (the skill file keeps its own, ``SKILL_INTRO``)."""
    page = render(config).split("\n", 1)[1].lstrip("\n")   # drop the "# Field examples" title line
    sections = page.split("\n\n", 1)[1] if page.startswith("For each field") else page   # drop the page's own intro paragraph
    return SKILL_INTRO + "\n" + sections.lstrip("\n")


def refresh_skill_source(config: Config, skill_dir: Path, say=print) -> int:
    """Write ``principles/field_examples.md`` of the skill source at ``skill_dir`` from the specifications; returns 1 when it changed, 0 when it was
    already current. The skill's other principles files are untouched: this refreshes only the generated examples."""
    path = Path(skill_dir) / "principles" / "field_examples.md"
    text = skill_text(config)
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        say(f"{path} already current")
        return 0
    path.write_text(text, encoding="utf-8")
    say(f"wrote {path}")
    return 1
