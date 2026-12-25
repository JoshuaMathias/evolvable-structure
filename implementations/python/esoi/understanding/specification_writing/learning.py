"""What an AI learns from the owner's corrections when it writes a specification field: the example, the correction and the lesson, within a budget.

The material is data: the author's confirmed examples (specifications named under ``[examples]`` in ``esoi.toml``), the before and after pairs of
``corrections.csv`` (``esoi.structure.intent_registry.corrections``) and the lessons (the numbered lessons of the skill's
``principles/specification_lessons.md`` in the project's copy of the skill, and a project's own knowledge items of kind ``lesson`` linked to the
specification-writing solution). ``guide`` selects, for one field of one specification type, the nearest of each and keeps the text under a character budget;
``overview`` does the same for a whole specification. Adding an example is naming its specification in the configuration; adding a correction is making it.

``calibrate`` is the offline check of the same pairs as labelled cases of the specification-quality metric: a rater that does not rate the author's
text above the AI's earlier text for a field is miscalibrated. It reads stored ratings and the brief, and calls no model. Standard library only.
"""
from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry import corrections as store
from esoi.structure.intent_registry.config import Config

SOLUTION_ID = "specification-writing"
BUDGET = 2400          # characters a writing guide may add to a brief
EXCERPT = 260          # characters of one side of a pair
EXAMPLE = 420          # characters of the author's example
LESSON_KIND = "lesson"


LESSONS_FILE = "principles/specification_lessons.md"   # in the project's copy of the skill: the one source of the lessons' words
LESSON_ID = "k-specification-writing-lesson-{}"       # the id of lesson N of that file, as the corrections name it


def skill_lessons(config: Config) -> Dict[str, str]:
    """``{lesson id: lesson}`` of the numbered lessons in the project's copy of the skill; empty when the project keeps no copy."""
    import re
    from esoi.structure.intent_registry.tables import read_lines
    from esoi.structure.skill_distribution.interface import skill_file
    path = skill_file(str(config.root), LESSONS_FILE)
    found = (re.match(r"(\d+)\. (.+)", line) for line in (read_lines(path) if path.is_file() else []))
    return {LESSON_ID.format(hit.group(1)): hit.group(2).strip() for hit in found if hit}


def lessons(config: Config) -> Dict[str, str]:
    """``{lesson id: lesson}``: the lessons of the skill, then the project's own active knowledge items of kind lesson linked to the specification-writing solution."""
    from esoi.understanding.readable_specs import spec_knowledge
    from esoi.structure.intent_registry.tables import ids
    own = {i: row["claim"].strip() for i, row in spec_knowledge.load(config).items()
           if row.get("kind", "").strip() == LESSON_KIND and SOLUTION_ID in ids(row.get("solution_ids", "")) and row.get("status", "active") in ("", "active")}
    return {**skill_lessons(config), **own}


def cut(text: str, size: int) -> str:
    """Text on one line, shortened at a word with an ellipsis mark when longer than ``size``."""
    flat = " ".join(text.split())
    return flat if len(flat) <= size else flat[:size].rsplit(" ", 1)[0] + " ..."


def examples(config: Config, kind: str, field: str) -> List[Tuple[str, str]]:
    """``(specification id, text)`` of the author's confirmed example of this field: the specifications ``[examples]`` names, of this type, with the field filled."""
    from esoi.structure.intent_registry.rowedit import locate
    from esoi.understanding.readable_specs import field_examples
    out = []
    for ident in field_examples.settings(config)[1]:
        found = locate(config, ident)
        if found is not None and store.kind_of(found, field, store_template(config)) == kind and (found.row.get(field) or "").strip():
            out.append((ident, found.row[field].strip()))
    return out


def store_template(config: Config):
    from esoi.structure.intent_registry.template_sync.template import load_for
    return load_for(config)


def nearest(config: Config, kind: str, field: str, limit: int = 2) -> List[Dict[str, str]]:
    """The recorded corrections that bear most on a field, newest first within each rank: the same type and field, then the same field of another
    type, then another field of the same type."""
    rows = [r for r in reversed(store.read(config)) if r.get("by") != "ai"]   # an AI's own rename is no correction by the owner
    ranked = [r for r in rows if r["kind"] == kind and r["field"] == field] + [r for r in rows if r["field"] == field and r["kind"] != kind] \
        + [r for r in rows if r["kind"] == kind and r["field"] != field]
    return ranked[:limit]


def lesson_for(config: Config, kind: str, field: str) -> List[str]:
    """The lesson ids that the corrections of this field (same type first) carry."""
    found = []
    for r in nearest(config, kind, field, limit=50):
        if r["field"] == field and r.get("lesson_id") and r["lesson_id"] not in found:
            found.append(r["lesson_id"])
    return found


def guide(config: Config, kind: str, field: str, budget: int = BUDGET) -> List[str]:
    """The lines that teach how to write one field: the author's example, the nearest correction (before -> after) and the lesson, within ``budget`` characters."""
    known = lessons(config)
    lines: List[str] = []
    shown = examples(config, kind, field)[:1]
    for ident, text in shown:
        lines.append(f"The author's confirmed example of {kind} {field} ({ident}): {cut(text, EXAMPLE)}")
    for r in nearest(config, kind, field):
        now = "the example above" if shown and r["after"].strip() == shown[0][1] else f"\"{cut(r['after'], EXCERPT)}\""
        lines.append(f"The owner corrected AI text, {r['kind']} {r['field']} of {r['spec_id']}: was \"{cut(r['before'], EXCERPT)}\" now {now}")
    for i in lesson_for(config, kind, field)[:2]:
        if i in known:
            lines.append(f"Lesson: {known[i]}")
    kept, used = [], 0
    for line in lines:
        if used + len(line) > budget:
            break
        kept.append(line)
        used += len(line) + 1
    return kept


def overview(config: Config, kind: str, budget: int = BUDGET // 2) -> List[str]:
    """The lessons the owner's corrections of this specification type taught, one line each, within ``budget`` characters."""
    known = lessons(config)
    seen: List[str] = []
    for r in reversed(store.read(config)):
        if r["kind"] == kind and r.get("lesson_id") in known and r["lesson_id"] not in seen:
            seen.append(r["lesson_id"])
    lines, used = [], 0
    for i in seen:
        line = f"- {known[i]}"
        if used + len(line) > budget:
            break
        lines.append(line)
        used += len(line) + 1
    return lines


def writing_lines(config: Config, kind: str, field: str = "") -> List[str]:
    """What a brief adds for a specification type, or for one field of it: the guide of the field, else the overview of the type; no lines when nothing is recorded."""
    body = guide(config, kind, field) if field else overview(config, kind)
    if not body:
        return []
    head = f"What the owner's corrections teach about writing {kind} {field}:" if field else f"What the owner's corrections taught about writing a {kind}:"
    return ["", head] + body


def cases(config: Config) -> List[Dict[str, str]]:
    """The labelled cases of the specification-quality metric that the corrections make: for each, the AI's earlier text and the author's text of one field."""
    return [{"case_id": f"{r['spec_id']}/{r['field']}", **r} for r in store.read(config) if r.get("by") != "ai"]


def score_of(row: Dict[str, str]) -> Optional[float]:
    try:
        return float(row.get("score", ""))
    except ValueError:
        return None


def rated_both(config: Config, spec_id: str) -> Tuple[Optional[float], Optional[float]]:
    """``(newest stored rating of an earlier text of the specification, newest stored rating of its present text)`` on the specification-quality metric."""
    from esoi.optimization.leaderboard import tier_one
    from esoi.structure.intent_registry.rowedit import locate
    from esoi.understanding.specification_writing.interface import METRIC_ID
    found = locate(config, spec_id)
    now = tier_one.spec_sha(found.row) if found else ""
    rows = [r for r in tier_one.read_ratings(config) if r.get("metric_id") == METRIC_ID and r.get("impl") == spec_id and score_of(r) is not None]
    older = [score_of(r) for r in rows if r.get("spec_sha") != now]
    current = [score_of(r) for r in rows if r.get("spec_sha") == now]
    return (older[-1] if older else None), (current[-1] if current else None)


def calibrate(config: Config) -> Tuple[List[str], bool]:
    """The offline check: every correction is a labelled case; the brief shows the examples and lessons for its field within the budget; where a specification
    has stored ratings of both its earlier and present text, the present text is rated higher. No model is called. Returns ``(lines, ok)``."""
    known = lessons(config)
    every = cases(config)
    lines = [f"{amount(len(every), 'labelled case')} from {amount(len(set(c['spec_id'] for c in every)), 'specification')}"]
    ok = True
    for c in every:
        said = guide(config, c["kind"], c["field"])
        shown_example = bool(examples(config, c["kind"], c["field"])) <= any(line.startswith("The author's confirmed example") for line in said)
        shown_pair = any(line.startswith("The owner corrected") for line in said)
        lesson_ok = (not c.get("lesson_id")) or c["lesson_id"] in known
        within = sum(len(s) for s in said) <= BUDGET
        good = bool(said) and shown_example and shown_pair and lesson_ok and within
        ok = ok and good
        if not good:
            lines.append(f"  FAIL {c['case_id']}: brief shows {amount(len(said), 'line')}; example {shown_example}, pair {shown_pair}, lesson {lesson_ok}, within budget {within}")
    lines.append("brief check: " + ("every case's field has its example, a correction and its lesson within the budget" if ok else "see the failures above"))
    compared = unrated = 0
    for spec_id in sorted({c["spec_id"] for c in every}):
        older, current = rated_both(config, spec_id)
        if older is None or current is None:
            unrated += 1
            continue
        compared += 1
        if not current > older:
            ok = False
            lines.append(f"  MISCALIBRATED {spec_id}: the present text is rated {current}, the earlier text {older}")
    lines.append(f"stored ratings: {amount(compared, 'specification')} rated before and after, {unrated} without a stored rating of both versions (nothing to compare; no model arm was run)")
    return lines, ok
