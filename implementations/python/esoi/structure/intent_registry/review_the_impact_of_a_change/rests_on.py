"""What rests on what: the one list of the fields that a noted result, a choice or another solution rests on, and what follows when one of them is said otherwise.

``FIELDS`` gives every field of the template one of three answers, so a new field can't be forgotten (a test goes through all of them):

* ``COUNTS``: it says what a result counts. A result noted by hand before is set aside until a person confirms it, also when the field was still empty then.
* ``SERVES``: it says what the result was for. A result is set aside when it is reworded; writing it for the first time takes nothing back.
* ``GIVES``: it says what others get from the solution. Whoever uses the solution, and decided that as a person, is asked to look again (``changed``).
* blank: nothing that is recorded rests on it.

``basis`` is what a result noted today rests on, and ``changed`` is called by the one writer of a specification's row (``rowedit.write_changes``) and by a retirement, so no command has to remember it.
Standard library only."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping

from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import calls, ids

COUNTS, SERVES, GIVES = "what a result counts", "what a result is for", "what others get from it"
FIELDS: Dict[str, Dict[str, str]] = {
    "intent": {"vision_statement": SERVES, **dict.fromkeys(("name", "opportunities", "owner", "background", "solution_coherence", "solution_diagram", "definitions"), "")},
    "problem": dict.fromkeys(("name", "description", "who_has_it", "significance", "context", "impediment", "constraints", "workarounds"), ""),
    "ideal": dict.fromkeys(("name", "principle", "state_description", "hints_of_measurement", "doctrine"), ""),
    "solution": {"purpose": f"{SERVES}; {GIVES}", **dict.fromkeys(("description", "approach", "out_of_scope", "parameters", "inputs", "outputs", "effects", "usage_notes"), GIVES),
                 **dict.fromkeys(("name", "measures_of_success", "milestones", "limitations", "knowledge", "tags", "application_question", "operator", "specializes"), "")},
    "implementation": dict.fromkeys(("name", "description", "advantages", "disadvantages", "artifacts", "dependencies"), ""),
    "metric": {**dict.fromkeys(("name", "purpose", "formula"), COUNTS), **dict.fromkeys(("limitations", "cascading_conditionals", "switching_tier", "expiration"), "")},
}


def gives(kind: str, column: str) -> bool:
    return GIVES in FIELDS.get(kind, {}).get(column, "")


def plain(text: str) -> str:
    """A text without what changes nothing: case, spacing and the final full stop."""
    return " ".join((text or "").lower().split()).rstrip(".")


def users_of(loaded: Any, solution_id: str) -> List[str]:
    """The solutions one of whose ways uses this one, or that specialize it."""
    using = [r.get("solution_id", "") for r in loaded.implementations if solution_id in ids(r.get("uses_solution_ids", ""))]
    return [sid for sid in dict.fromkeys(using + [r.get("solution_id", "") for r in loaded.every_solution() if solution_id in ids(r.get("specializes", ""))]) if sid and sid != solution_id]


def uses(loaded: Any, solution_id: str) -> List[str]:
    """The solutions that the ways of a solution use."""
    return [sid for sid in dict.fromkeys(s for r in loaded.implementations if r.get("solution_id") == solution_id for s in calls(r)) if sid != solution_id]


def decided_by_people(config: Config, loaded: Any, solution_id: str) -> bool:
    """Whether people decide and carry out this solution, so that nothing but a question can tell them that what it rests on changed; code has its tests and its measurements."""
    from esoi.optimization.leaderboard import noted_by_hand
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), {})
    return not config.has_code or (row.get("selected_by") or "").startswith("chosen ") or bool(noted_by_hand.joined(config, solution_id))


def changed(config: Config, kind: str, ident: str, before: Mapping[str, str], after: Mapping[str, str], by: str = "") -> List[str]:
    """After a write: ask each solution that uses the one that changed to look again, unless that question is open already. Returns the solutions asked. (Noted results need nothing here:
    each keeps what it rested on, and is compared with today's words whenever it is read.)"""
    said = [(column, before.get(column) or "", text) for column, text in after.items() if gives(kind, column) and plain(before.get(column) or "") and plain(before.get(column) or "") != plain(text)]
    return ask_users(config, ident, "; ".join(f"its {column.replace('_', ' ')} was “{short(old)}” and is “{short(new)}”" for column, old, new in said), by) if kind == "solution" and said else []


def short(text: str) -> str:
    text = " ".join(text.split())
    return text if len(text) <= 100 else text[:97].rstrip() + "..."


def ask_users(config: Config, ident: str, why: str, by: str = "") -> List[str]:
    """Open a review on every solution that uses ``ident`` and that people decide."""
    import datetime
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.review_the_impact_of_a_change.trace import open_reviews
    from esoi.understanding.solution_consideration import knowledge
    loaded = registry.load(config)
    asked = [sid for sid in users_of(loaded, ident) if decided_by_people(config, loaded, sid)]
    now = datetime.datetime.now()
    for sid in asked:
        if any(r["changed"] == ident and r["why"] == why for r in open_reviews(config, sid)):
            continue
        knowledge.add(config, {"claim": f"{ident}: {why} @ {now.isoformat(timespec='seconds')}", "kind": "review", "source": f"{by or 'esoi'}:{now.date().isoformat()}", "solution_ids": [sid], "perspective": by or "esoi"})
    return asked
