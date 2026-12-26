"""``esoi answer``: everything that is open for an intent in one place, and one call that takes back many answers at once from whatever somebody said (``take_answers`` checks them on plain data).

* ``esoi answer [INTENT]`` shows what is understood so far, each with where it comes from, and what is open; ``--json`` gives the same as data, for any caller.
* ``esoi answer [INTENT] --from FILE --apply`` takes the reply apart: ``said`` (the person's words as they are), ``keep``, ``cut`` and ``answers``. Everything it touches is written in one go, or nothing is.
* ``esoi answer INTENT --keep all --apply`` is a plain yes to what was shown.

Nothing here reads the words: whoever calls it does, and says of each answer whether it is stated, implied or suggested. What is stated is used. What is implied or suggested is a draft, shown with the words it
came from, or as a suggestion, until the intent's owner says something about it. The words stay beside the answers in the person's interaction record."""
from __future__ import annotations

import json
import re
import sys
from dataclasses import replace
from functools import cached_property
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from esoi.terminal_text import amount, failure, sentence
from esoi.structure.intent_registry import authorship, rowedit
from esoi.structure.intent_registry.record_the_latest_interaction import interactions
from esoi.structure.intent_registry.specs import is_archived
from esoi.structure.intent_registry.tables import id_of
from esoi.optimization.leaderboard import left_open, ways_side_by_side
from esoi.structure.library_adoption import apply_to_intent as applying
from esoi.structure.library_adoption import exact_fields as fields
from esoi.structure.library_adoption import take_answers as taking
from esoi.structure.library_adoption import take_choice
from esoi.structure.library_adoption.applied import ANSWER_REASON, OPERATOR, REASON
from esoi.structure.library_adoption import screen
from esoi.structure.library_adoption.screen import Piece, as_data as screen_data, lines as screen_lines, plain as plain_lines
from esoi.structure.library_adoption.apply_in_project import NotThere, Project, set_of_new, solution_of as solution_id_of
from esoi.structure.library_adoption.apply_to_intent import DRAFT, INFERRED, PERSON, STATED, Application
from esoi.structure.library_adoption.take_answers import Answer, Held, in_words

INTENT_FIELDS = {"name": "a short name for it", "vision_statement": "what it is all for, as something already true"}
TEXTS = {"problem": ("problems.csv", "problem_id", "description", "what gets in the way"), "ideal": ("ideals.csv", "ideal_id", "state_description", "what they would notice once it goes well"),
         "metric": ("metrics.csv", "metric_id", "purpose", "how to tell that it works")}
OWN_WORDS = {**{f: said for f, said in INTENT_FIELDS.items()}, **{field: said for _, _, field, said in TEXTS.values()}}
#: The same, said to the owner.
TO_OWNER = {"": "to do", "name": "the name", "vision_statement": "For", "description": "In the way", "state_description": "You would notice", "works when": "How to tell", OPERATOR: "Who does it"}
OUTCOMES = "outcomes"
ASK = "ask"      # in place of what is better: the number is kept, and ``esoi next`` asks it (``--went``)
OWNER_NAME = "the intent's owner"
SHAPE = {"said": "THEIR WORDS, AS THEY ARE", "keep": "all, or the ids they want", "cut": ["ids they don't want"], "choose": "what they will do: the number, id or words of an option, or a way to do one, as LINE:WAY or in its words; several in a list. Or \"not now\", or \"not before YYYY-MM-DD\", which is asked again then", "reason": "why they chose it, only where they said why", "reason fills": fields.fills(("applied_solution", "reason")),
         "options": [{"answer": "something else that could be done", "fills": fields.fills(("application", "answer"))}],
         "compare": [{"option": "THE BEST OF THEM", "why": "why it comes first", "fills": fields.fills(("applied_solution", "reason"))}, {"option": "THE STRONGEST OTHER", "first_if": "what would make it come first", "fills": fields.fills(("applied_solution", "reason"))}],
         "rests_on": ["the id of what else the choice depends on"], "choice": {"was": "wrong, reached or again, of what was chosen before", "why": "what shows it"}, "answers": [
    {"about": "intent", "field": "name", "fills": fields.fills(("intent", "name")), "answer": "...", "origin": "stated, implied or suggested", "words": "the words of theirs it came from"},
    {"about": "intent", "field": "vision_statement", "fills": fields.fills(("intent", "vision_statement")), "answer": "..."},
    {"about": "problem", "fills": fields.fills(("problem", "description"), ("problem", "name")), "answer": "..."}, {"about": "ideal", "fills": fields.fills(("ideal", "state_description"), ("ideal", "name")), "answer": "..."},
    {"about": "solution", "fills": fields.fills(("application", "answer")), "answer": "THE LINE", "solution": "one that is here already, or",
     "new": {"name": "", "purpose": "", "application_question": "", "parameters": ["wind_down (How will you wind down?)"], "inputs": ["name (what to know each time, in words anyone understands)"]}, "new fills": "the fields of the Solution with the same names",
     "values": {"PARAMETER": "a value from the same words", "ANOTHER": {"answer": "...", "origin": "suggested"}}, "values fills": fields.fills(("application", "arguments")),
     "operator": "name (type)", "operator fills": fields.fills(("applied_solution", "operator")), "certainty": "only where their words show it", "certainty_words": "the words that show it", "certainty fills": fields.fills(("application", "certainty")),
     "reason": "why this solution and not another, only where their words say it", "reason fills": fields.fills(("applied_solution", "reason")), "answer_reason": "why this answer and not another, only where their words say it", "answer_reason fills": fields.fills(("application", "reason")),
     "problems": ["the problem it addresses, by its words or id"], "ideals": ["the ideal it works toward"], "problems and ideals fill": fields.fills(("solution", "connects_to"))},
    {"about": "measure", "for": "THE LINE", "fills": fields.fills(("solution", "measures_of_success"), ("metric", "purpose")), "answer": "what to notice or count, as in \"Evenings that dinner is on time\""},
    {"about": "way", "for": "THE LINE", "fills": fields.fills(("implementation", "name"), ("implementation", "description")), "answer": "one way to do it"},
    {"about": "AN ID", "field": "A PARAMETER, or the field as it is named here", "fills": "that field", "answer": "a changed value", "change": True},
    {"about": "outcome", "for": "THE LINE", "field": "THE WAY, when it was another than the one handed over", "fills": f"none: a result of {fields.fills(('metric', 'formula'))}", "answer": "pass, fail, 4 out of 5, or a number",
     "better": "higher or lower, for a number whose measure doesn't say it"},
    {"about": "knowledge", "for": "THE LINE", "fills": fields.fills(("solution", "knowledge")), "answer": "what was learned; with \"field\": \"here\", what is true only for this line; \"never\", what must not happen"},
    {"about": "dropped", "for": "THE LINE", "field": "A WAY that was tried and isn't used any more", "fills": fields.fills(("implementation", "disadvantages")), "answer": "why", "tried": "what was tried, and over which range", "first_if": "what would make it worth another try"}]}


# ---- what was said, kept beside the answers -----------------------------------------------------------------------------------------------------------------------------------------------

class Record:
    """What a person said and what was made of it, in their interaction record."""

    def __init__(self, config: Any, person: str = "") -> None:
        from esoi.optimization.keep_metric_record.next_milestone import NOBODY_NAMED
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions
        self.store, self.key = interactions.store_for(config), person if interactions.resolved(person) else NOBODY_NAMED
        self.data = self.store.load(self.key)
        self.answers: List[Dict[str, Any]] = self.data.setdefault("answers", [])
        self.differs: List[Dict[str, Any]] = self.data.setdefault("differs", [])
        self.outcomes: List[Dict[str, Any]] = self.data.setdefault(OUTCOMES, [])
        self.shared, self.config = self.key == NOBODY_NAMED, config      # what no person has to themselves is kept there

    @cached_property
    def choosing(self) -> Any:
        """The options, their comparison and the choice, which all owners share (``options``)."""
        from esoi.structure.library_adoption import options
        return options.Choosing(self.config, self)

    @property
    def said(self) -> List[str]:
        first = (self.data.get("said") or {}).get("text", "")
        return [s for s in [first, *self.data.get("heard", [])] if s]

    def hear(self, said: str) -> None:
        if said and said not in self.said:
            self.data.setdefault("heard", []).append(said)

    def of(self, ident: str, field: str = "") -> Dict[str, Any]:
        return next((a for a in self.answers if a["id"] == ident and a["field"] == field), {})

    def note(self, ident: str, one: Answer, seen: bool = False) -> None:
        self.answers[:] = [a for a in self.answers if (a["id"], a["field"]) != (ident, one.field)]
        self.differs[:] = [d for d in self.differs if (d["id"], d["field"]) != (ident, one.field)]
        self.answers.append({"id": ident, "field": one.field, "answer": one.text, "origin": one.origin, "words": one.words, "certainty": one.certainty, **({"certainty_words": one.certainty_words} if one.certainty_words else {}), "seen": seen or one.stated or one.unknown})

    def differ(self, one: Answer, held: Held) -> None:
        self.differs[:] = [d for d in self.differs if (d["id"], d["field"]) != (one.about, one.field)]
        self.differs.append({"id": one.about, "field": one.field, "before": in_words(held.answer), "before_words": held.words, "now": one.answer, "origin": one.origin, "words": one.words})

    def pass_over(self, ident: str) -> None:
        """They answered and said nothing about it: it stays a draft."""
        times = self.data.setdefault("passed", {}).get(ident, {}).get("times", 0) + 1
        self.data["passed"][ident] = {"times": times, "after": len(self.outcomes)}

    def passed_over(self, ident: str, ever: bool = False) -> bool:
        """Whether it is left alone now: until something was carried out, and for good the second time (``ever``: whether that happened at all)."""
        found = self.data.get("passed", {}).get(ident)
        return bool(found) and (ever or found["times"] > 1 or len(self.outcomes) <= found["after"])

    def drop(self, ident: str) -> None:
        self.data.get("passed", {}).pop(ident, None)
        self.answers[:] = [a for a in self.answers if a["id"] != ident]
        self.differs[:] = [d for d in self.differs if d["id"] != ident]
        self.outcomes[:] = [o for o in self.outcomes if o["id"] != ident]

    def save(self) -> None:
        for one in [self] if self.shared or "choosing" not in self.__dict__ else [self, self.choosing.record]:
            one.data["revision"] = int(one.data.get("revision") or 0) + 1
            one.store.save(one.key, one.data)


# ---- what is understood, and what is open -------------------------------------------------------------------------------------------------------------------------------------------------

def texts_of(project: Project, intent_id: str) -> List[Tuple[str, str, str, Dict[str, str]]]:
    """``(kind, id, field, row)`` of every sentence the intent holds itself."""
    from esoi.structure.intent_registry.tables import read_csv
    intent = project.intent(intent_id)
    out = [("intent", intent_id, f, intent.row) for f in INTENT_FIELDS]
    return out + [(kind, r.get(key, ""), field, r) for kind, (file, key, field, _) in TEXTS.items() for r in (read_csv(Path(intent.folder) / file) if (Path(intent.folder) / file).is_file() else [])]


def understood(project: Project, intent_id: str, record: Record, every: bool = False) -> List[Dict[str, Any]]:
    """Everything held for the intent, each with where it comes from, the words behind it and whether the person has seen it. An option that wasn't chosen is left out, unless ``every``: nothing is asked about it."""
    from esoi.structure.library_adoption import options
    out: List[Dict[str, Any]] = []
    back = set() if every else options.held_back(project, intent_id, record)

    def add(kind: str, ident: str, field: str, answer: str, label: str, seen: bool, line: str = "", fallback: str = taking.SUGGESTED) -> None:
        noted = record.of(ident, field)
        out.append({"kind": kind, "id": ident, "field": field, "label": label, "places": places_of(project, intent_id, ident, field, kind), "answer": answer, "reads": answer, "origin": noted.get("origin") or (STATED if seen else fallback), "words": noted.get("words", ""),
                    "certainty": noted.get("certainty", ""), "certainty_words": noted.get("certainty_words", ""), "seen": seen, **({"line": line} if line else {})})
    for kind, ident, field, row in (t for t in texts_of(project, intent_id) if t[0] != "metric"):
        text, noted = (row.get(field) or "").strip(), record.of(ident, field)
        if text:
            add(kind, ident, field, text, OWN_WORDS[field], bool(noted.get("seen", True)) or noted.get("answer") != in_words(text))
    for one in (a for a in readable(project, intent_id) if a.row["applied_id"] not in back):
        ident, line = str(one.row["applied_id"]), short_line(one)
        if step := options.is_step(one.row):      # who does a step, with the limits they were given
            limits = (record.choosing.of(intent_id).get("limits") or {}).get(str(step), "")
            add("step", ident, OPERATOR, str(one.row[OPERATOR]), "who does a step", not one.drafted)
            out[-1].update({"question": options.ASKS_WHO[step], "reads": f"{one.row[OPERATOR]}: {limits}" if limits else str(one.row[OPERATOR])})
            continue
        add("solution", ident, "", line, "what to do", not one.drafted)
        for c in one.choices:
            if c.held and not c.where:
                add("value", ident, c.name, c.shown(), c.name.replace("_", " "), not c.draft, line, taking.IMPLIED if record.of(ident, "").get("words") else taking.SUGGESTED)
        if own := str(one.row.get(OPERATOR) or ""):
            add("value", ident, OPERATOR, own, "who does it", record.of(ident, OPERATOR).get("seen", not one.drafted), line)
        went = ways_before(project, one)
        better = next((k for k, (_, well) in went.items() if well), "")
        solution = own_solution(project, one)
        several = found if solution and len(found := ways_side_by_side.in_use(project.loaded, solution["solution_id"])) > 1 else []
        for key, words in ways_of(project, solution["solution_id"]) if solution else []:
            if better not in ("", key) and key not in several and record.of(ident, f"way {key}").get("seen", True):      # one that worked is what is used; the others stay with the solution
                continue
            add("way", ident, f"way {key}", words, "how" + (" (in use)" if key in several else "") + (f" (before: {went[key][0]})" if key in went and not went[key][1] else ""), record.of(ident, f"way {key}").get("seen", True), line)
        if tells := sign_of(project, one):
            add("sign", ident, "works when", tells, "how to tell", record.of(ident, "works when").get("seen", True), line)
        for i in (i for i in out if i["id"] == ident):
            i["reads"] = filled(one, i["answer"])
    return out


IN_BRACES = re.compile(r"\{(\w+)\}")


def filled(one: Application, text: str) -> str:
    """A text of the solution as it reads for this use: each parameter in braces with its value here, or its name where it has none yet."""
    values = {c.name: c.shown() for c in one.choices if c.held}
    return IN_BRACES.sub(lambda m: values.get(m.group(1), m.group(1).replace("_", " ")), text)


def sign_of(project: Project, one: Application) -> str:
    """How somebody can tell that it works: the solution's measures of success, or the purpose of its metric where only that is written."""
    own = own_solution(project, one)
    return " ".join(one.said("measures_of_success").split()) or next((m["purpose"].strip() for m in project.loaded.metrics if own and m.get("metric_id") in (own.get("metric_ids") or "").split(";") and (m.get("purpose") or "").strip()), "")


def places_of(project: Project, intent_id: str, ident: str, field: str, kind: str = "") -> List[fields.Field]:
    """The exact fields an answer fills, the one it was given for first."""
    one = next((a for a in readable(project, intent_id) if a.row["applied_id"] == ident), None)
    if one is None:
        if ident == intent_id or kind == "intent":
            return [fields.exact("intent", field, ident)]
        kind = kind or next((k for k, i, _, _ in texts_of(project, intent_id) if i == ident), "")
        return [fields.exact(kind, field or TEXTS[kind][2], ident), fields.exact(kind, "name", ident)]
    solution = solution_id_of(one)
    if field == "":
        return [fields.exact("application", "answer", ident)]
    if field == OPERATOR:
        return [fields.exact("applied_solution", "operator", ident)]
    if field == "works when":
        if one.said("measures_of_success").strip():
            return [fields.exact("solution", "measures_of_success", solution)]
        return [fields.exact("metric", "purpose", metric_of(project, one))]
    if field.startswith("way"):
        way = f"{solution}:{field[4:]}" if field[4:] else solution
        return [fields.exact("implementation", "description", way), fields.exact("implementation", "name", way)]
    return [fields.exact("application", "arguments", ident, field)]


def who_field(one: Application) -> fields.Field:
    """Who does it: the operator of this use where it names its own, else the solution's."""
    return fields.exact("applied_solution", "operator", str(one.row["applied_id"])) if str(one.row.get(OPERATOR) or "").strip() else fields.exact("solution", "operator", solution_id_of(one))


def metric_of(project: Project, one: Application) -> str:
    """The metric that decides about the line's solution, or the id it will get."""
    return (one.said("authoritative_metric_id") or one.said("metric_ids").split(";")[0]).strip() or f"metric-{solution_id_of(one).rpartition('/')[2]}"


def exactly(found: Mapping[str, Any], number: int = 0, letter: str = "") -> Dict[str, Any]:
    """What is understood, as an item that says which field it fills (``exact_fields``)."""
    first, *also = found["places"]
    line = found["id"] if found.get("line") or found["kind"] == "solution" else ""
    return fields.item(TO_OWNER.get(found["field"]) or found["label"], found["answer"], first, line, found["origin"], found["words"], found["certainty"], seen=found["seen"], **({"certainty_words": found["certainty_words"]} if found["certainty_words"] else {}), **({"reads": found["reads"]} if found["reads"] != found["answer"] else {}), **({"number": number} if number and waits(found) else {}), **({"letter": letter} if letter else {}), **({"also_fills": also} if also else {}))


def served(project: Project, intent_id: str, one: Application) -> List[Dict[str, Any]]:
    """The problems and ideals of the intent a line serves, and what its solution is called: what the line is there for."""
    from esoi.structure.intent_registry.tables import ids
    mine, ident = {**{i: (k, f, (r.get(f) or "").strip()) for k, i, f, r in texts_of(project, intent_id) if k in ("problem", "ideal")}}, str(one.row["applied_id"])
    out = [fields.item("Applies", one.name, fields.exact("solution", "name", solution_id_of(one)), ident)]
    for column in ("serves_problem_ids", "serves_ideal_ids"):
        for i in (i for i in ids(str(one.row.get(column) or "")) if i in mine):
            kind, field, text = mine[i]
            out.append(fields.item({"problem": "Against", "ideal": "Toward"}[kind], text, fields.exact(kind, field, i), ident, through=fields.exact("solution", "connects_to", solution_id_of(one))))
    return out


def readable(project: Project, intent_id: str) -> List[Application]:
    return [a for a in project.applications(intent_id) if a.applied.read_through]


def lines_of(project: Project, intent_id: str) -> List[Application]:
    """The lines of what to do: without those that only say who does a step (``options.is_step``)."""
    from esoi.structure.library_adoption import options
    return [a for a in readable(project, intent_id) if not options.is_step(a.row)]


def short_line(one: Application) -> str:
    return one.answer or one.line


def still_open(project: Project, intent_id: str, record: Record) -> List[Dict[str, Any]]:
    """What nobody answered yet: what the intent lacks, and the open parameters of each line. ``needed``: nothing can be carried out without it. ``unknown``: they said that they don't know, so suggest options and don't ask it again."""
    texts = texts_of(project, intent_id)
    out = [{"about": "intent", "field": f, "asks": INTENT_FIELDS[f], "needed": True} for _, _, f, row in texts[:len(INTENT_FIELDS)] if not (row.get(f) or "").strip()]
    out += [{"about": kind, "asks": asks, "needed": False} for kind, (_, _, _, asks) in TEXTS.items() if kind != "metric" and not any(k == kind for k, *_ in texts)]
    from esoi.structure.library_adoption import options
    lines = lines_of(project, intent_id)
    back = options.held_back(project, intent_id, record)
    if not lines and not any(r.get("intent_id") == intent_id for r in project.loaded.every_solution()):
        out.append({"about": "solution", "asks": "what to do, one line for each thing it takes", "needed": True})
    for one in (a for a in lines if a.row["applied_id"] not in back):
        ident = str(one.row["applied_id"])
        out += [{"about": ident, "line": short_line(one), "field": c.name, "asks": c.description or c.name.replace("_", " "), "question": one.question, "options": c.options, "needed": True,
                 **({"unknown": True} if record.of(ident, c.name).get("certainty") else {})} for c in one.open]
        own = own_solution(project, one)
        if any(k in ("problem", "ideal") for k, *_ in texts) and not (one.row.get("serves_problem_ids") or one.row.get("serves_ideal_ids")):
            out.append({"about": ident, "line": short_line(one), "field": "serves", "solution": solution_id_of(one), "asks": "which problem it addresses, or which ideal it works toward", "needed": False})
        if not one.said("operator"):
            out.append({"about": ident, "line": short_line(one), "field": OPERATOR, "asks": "who does it, where that isn't plain", "needed": False})
        if own is not None and not (own.get("metric_ids") or "").strip():
            out.append({"about": "measure", "for": ident, "line": short_line(one), "solution": own["solution_id"], "asks": TEXTS["metric"][3], "needed": False})
        if own is not None and not ways_of(project, own["solution_id"]):
            out.append({"about": "way", "for": ident, "line": short_line(one), "asks": "one way to do it", "needed": False})
    return out


def own_solution(project: Project, one: Application) -> Optional[Dict[str, str]]:
    """The solution a line applies, when this project specifies it itself: only then its measure, its ways and what is learned are kept with it here."""
    origin = one.applied.origin
    return next((r for r in project.loaded.every_solution() if r.get("solution_id") == origin.solution_id), None) if origin is not None and origin.kind == "intent" else None


def ways_of(project: Project, solution_id: str, every: bool = False) -> List[Tuple[str, str]]:
    """``(key, words)`` of each way to do a solution; with ``every`` those that were stopped too, of which somebody can still say how they went."""
    return [(i["implementation_id"].split(":", 1)[-1], (i.get("name") or i["implementation_id"]).strip()) for i in project.loaded.implementations if i.get("solution_id") == solution_id and (every or not is_archived(i))]


def ways_before(project: Project, one: Application) -> Dict[str, Tuple[str, bool]]:
    """How each way of a line's solution went the last time, and whether that was well, wherever this project used it."""
    from esoi.optimization.leaderboard import noted_by_hand, way_in_use
    own = own_solution(project, one)
    now = way_in_use.way_in_use(project.config, project.loaded, own["solution_id"]) if own else way_in_use.WayInUse("")
    return {way: ("it went in between" if t.said == "in-between" else "it didn't work" if noted_by_hand.says_how_it_went(t.said) else t.said, bool(noted_by_hand.went_well(t, now.better))) for way, t in ((way, tries[-1]) for way, tries in now.tries.items())}


def lessons_here(project: Project) -> Dict[str, List[str]]:
    """What was learned about each solution of this project while it was used, for whoever applies it again."""
    from esoi.structure.intent_registry.tables import ids
    from esoi.understanding.solution_consideration import knowledge
    out: Dict[str, List[str]] = {}
    for r in knowledge.rows(project.config):
        if r.get("kind") == "lesson" and (r.get("status") or "active") == "active" and not (r.get("context") or "").strip():
            for ident in ids(r.get("solution_ids", "")):
                out.setdefault(ident, []).append(r["claim"])
    return out


def all_items(project: Project, intent_id: str, record: Record) -> List[Dict[str, Any]]:
    """Everything held for the intent as items: what is understood, what each line applies and serves, and the fields of each solution that was written for it."""
    from esoi.structure.library_adoption import confirm_screen
    from esoi.structure.library_adoption import options
    lines, out = {str(a.row["applied_id"]): a for a in readable(project, intent_id)}, []
    numbers, letters = confirm_screen.numbers(project, intent_id, record), confirm_screen.letters(project, intent_id, record)
    for found in understood(project, intent_id, record, every=True):
        out.append(exactly(found, numbers.get((found["id"], found["field"]), 0), letters.get(found["id"], "")))
        if found["kind"] == "solution":
            one = lines[found["id"]]
            own = own_solution(project, one)
            out += served(project, intent_id, one)
            out += [fields.item(label, in_words(one.row.get(c)), fields.exact(entity, "reason", found["id"]), found["id"], in_own_words=options.theirs(one.row, c)) for label, c, entity in (("Why this solution", REASON, "applied_solution"), ("Why this answer", ANSWER_REASON, "application")) if one.row.get(c)]
            out += [fields.item(fields.named(f).lower(), own[f], fields.exact("solution", f, own["solution_id"]), found["id"], seen=True) for f in applying.NEW_FIELDS if own and f not in ("solution_id", "name") and (own.get(f) or "").strip()]
    return out


def exact_change(project: Project, intent_id: str, d: Mapping[str, Any]) -> Dict[str, Any]:
    """An answer that differs from an earlier one, with both."""
    first, *also = places_of(project, intent_id, d["id"], d["field"])
    line = d["id"] if any(a.row["applied_id"] == d["id"] for a in readable(project, intent_id)) else ""
    return fields.item(TO_OWNER.get(d["field"]) or d["field"].replace("_", " "), d["now"], first, line, d["origin"], d["words"], before=d["before"], before_words=d["before_words"], **({"also_fills": also} if also else {}))


def changes_of(project: Project, intent_id: str, record: Record) -> List[Dict[str, Any]]:
    from esoi.structure.library_adoption import confirm_screen
    numbers = confirm_screen.numbers(project, intent_id, record)
    return [{**exact_change(project, intent_id, d), **({"number": n} if (n := numbers.get((d["id"], d["field"]))) else {})} for d in of_intent(project, intent_id, record.differs)]


def exact_gap(project: Project, intent_id: str, gap: Mapping[str, Any], numbers: Mapping[Tuple[str, str], int]) -> Dict[str, Any]:
    """Something nobody answered yet, as an item without a value."""
    about, line = gap["about"], gap.get("for") or (gap["about"] if gap.get("line") else "")
    if about == "intent":
        places = [fields.exact("intent", gap["field"], intent_id)]
    elif about in ("problem", "ideal"):
        places = [fields.exact(about, TEXTS[about][2]), fields.exact(about, "name")]
    elif about == "solution":
        places = [fields.exact("application", "answer")]
    elif about == "measure":
        places = [fields.exact("solution", "measures_of_success", gap["solution"]), fields.exact("metric", "purpose", f"metric-{gap['solution']}")]
    elif gap.get("field") == "serves":
        places = [fields.exact("solution", "connects_to", gap["solution"])]
    else:
        places = places_of(project, intent_id, line, "way" if about == "way" else gap["field"])
    more = {k: gap[k] for k in ("question", "options", "unknown", "line") if k in gap}
    if number := numbers.get((about, gap.get("field", ""))):
        more["number"] = number
    return fields.item(gap["asks"], "", places[0], line, about=about, needed=gap["needed"], **more, **({"also_fills": places[1:]} if places[1:] else {}))


def answers_before(project: Project) -> Dict[str, List[Dict[str, str]]]:
    """The answers each solution was applied with here that have a reason, for whoever drafts the next one."""
    out: Dict[str, List[Dict[str, str]]] = {}
    for r in project.loaded.applied:
        if reason := in_words(r.get(ANSWER_REASON)):
            out.setdefault(str(r.get("origin") or "").rpartition("/")[2], []).append({"answer": in_words(r.get("application_answer")), ANSWER_REASON: reason})
    return out


def as_data(project: Project, intent_id: str, record: Record) -> Dict[str, Any]:
    """All of it as data: what they said, what is understood, what differs from an earlier answer, what is open, the solutions there are to choose from, how to read their words against it, and the form an answer has."""
    pool = {o: applying.presented(r) for o, r in project.pool().items() if not o.startswith("@esoi/")}
    near = applying.candidates_for(record.said[-3:], project.pool()) if record.said else []
    from esoi.structure.library_adoption import confirm_screen
    there = bool(intent_id)
    numbers = confirm_screen.numbers(project, intent_id, record) if there else {}
    known = {"learned": lessons_here(project), "answers_before": answers_before(project)}
    more = {o: {k: held[o.split("/")[-1]] for k, held in known.items() if o.split("/")[-1] in held} for o in {*pool, *(c["solution"] for f in near for c in f["candidates"])}}
    pool = {o: {**s, **more[o]} for o, s in pool.items()}
    return {"intent": intent_id, "said": record.said, "understood": all_items(project, intent_id, record) if there else [], "differs": changes_of(project, intent_id, record) if there else [],
            "open": [exact_gap(project, intent_id, o, numbers) for o in (still_open(project, intent_id, record) if there else [{"about": "intent", "field": f, "asks": a, "needed": True} for f, a in INTENT_FIELDS.items()] +
            [{"about": k, "asks": TEXTS[k][3], "needed": False} for k in ("problem", "ideal")] + [{"about": "solution", "asks": "what to do, one line for each thing it takes", "needed": True}])],
            "solutions_here": {**pool, **{c["solution"]: {**{k: v for k, v in c.items() if k not in ("solution", "likelihood")}, **more[c["solution"]]} for f in near for c in f["candidates"]}}, "how": list(HOW), "answer_with": SHAPE}


def of_intent(project: Project, intent_id: str, found: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    mine = {i for _, i, _, _ in texts_of(project, intent_id)} | {str(r["applied_id"]) for r in project.rows_of(intent_id)}
    return [d for d in found if d["id"] in mine]


HOW = ("Read everything they said against everything that is open, and give back all it states or implies in one go:",
       "- Stated: they would say \"yes, that is what I said\". How sure they are goes with a line of what to do or one of its values (\"certainty\"), where their words show it (\"that's settled\" is Decided, \"I'd love to\" Leaning, \"maybe\" Guessing, one of several \"Between a few\" with all of them in \"answer\", \"no idea\" Open), with the words that show it in \"certainty_words\", and leave it out otherwise. When they say later how sure they are (\"B is definite\"), that alone is an answer: \"about\": \"B\", \"certainty\": \"Decided\", and their words.",
       "- Implied: worked out from their words, given in \"words\". suggested: nothing they said is behind it. Both are drafts until they have seen them.",
       "- \"fills\" says which field of ESOI each answer goes to; it can be left out. Something that is there already is named by its id: \"applied_as\" for a line, \"field.id\" for a problem or an ideal, and its field or part.",
       "- Several things they could do are options until they say which one they will do: \"I'd love to\" and \"maybe\" are options, and \"I will\" is a choice. Give each as a line, and what nobody mentioned in \"options\", with one sentence. Nothing more is asked about an option they didn't choose.",
       "- \"Compare\" puts the best few in order: is it better than the best other thing they could do now? The first says why, and each other what would make it come first. Don't call one the best without it.",
       "- \"Choose\" is what they picked, and goes together with everything else in the same reply: \"2, but at noon\" is a choice and an answer.",
       "- Why they choose it goes with that, when they say why, in their words: \"reason\" is why this solution and not another (\"the walk, because sleep comes by itself then\"), and \"answer_reason\", with a line of what to do, why this answer and not another (\"noon, since lunch is free\"). Leave out what they didn't say. \"Answers_before\" of a solution holds earlier answers with their reasons: read them before you suggest one.",
       "- For what to do, take a solution that is here (\"solution\"), with \"values\" for its parameters; where none fits, describe one others could use too (\"new\"): what is true only here is a value or an input, never part of its name. In brackets behind each parameter stands the question the person is asked for it, in their terms and with its question mark: \"length (How long will it take?)\".",
       "- What waits for them has a \"number\" and each line a \"letter\", which stay the same: \"7: as long as it takes, drop B\" is an answer with \"about\": 7, and \"cut\": [\"B\"]. A number is that one answer; a letter is the line with all its answers.",
       "- Keep and cut are what they chose. \"Sleep and the walk\", when three were shown, keeps two and cuts the third; a plain yes keeps \"all\". One they only don't mention is neither kept nor cut: leave it out, and it is shown to them once more later.",
       "- Write everything in sentence case: a line, a name, a way and a value start with a capital wherever they start a line (\"Phone out of the bedroom at 10:30 pm\"), and no text is rewritten for it later.",
       "- When a value changes, say the line anew too (its id as \"about\", no \"field\"), so that it still says what they want.",
       "- Give the lines in the order they are done. What must never happen (an allergy, a danger) is knowledge with the field \"never\", for each line it touches: whoever does it reads it each time.",
       "- How to tell that it works, and the ways to do it, belong to the solution, which others use too: say them without this owner's own values, and name the parameter in braces where one belongs: \"Nights a week asleep by {asleep_by}\". The person reads it with their value in its place.",
       "- What they say about another intent goes in a call of its own, with the same \"said\" (`--new` begins one). A solution that worked there can be applied again, with what was learned.",
       "- Keep what they qualified (\"eleven-ish\" is about 11 pm). Who does it is an answer like any other, as `name (type)`; the owner without a name is \"the owner (human)\". What a machine does by itself names the machine, as in \"phone (automation)\", once it runs; until then, who sets it up.",
       "- What is shown to them can be said in your own way, as long as all of it is there: their words lead, and the exact field stays there to look up.",
       "- When they say something else than before and don't say that they changed their mind, give it as it is: both are shown to them. With \"change\": true it replaces the earlier answer. A yes to a suggested change is a keep; for a no, give the earlier answer again as stated.")


def show(project: Project, intent_id: str, record: Record) -> List[str]:
    from esoi.structure.intent_registry.who_writes import who_writes
    from esoi.structure.library_adoption import confirm_screen
    data = as_data(project, intent_id, record)
    alone = sys.stdout.isatty() and who_writes() == PERSON      # a person answers one question at a time: the form is for whoever reads their words
    out = screen_lines(([Piece("header", screen.name_here(project.config, intent_id))] if alone else []) + [Piece("words", f'{"You" if alone else "They"} said: "{s}"') for s in data["said"]] + (confirm_screen.blocks(project, intent_id, record, False) if intent_id and data["understood"] else []) +
                       ([Piece("heading", "STILL OPEN"), *(Piece("row", f"{fields.capital(o['line']) + ': ' if o.get('line') else ''}{fields.capital(o['label'])}", fields.shown(o["field"], *o.get("also_fills", [])), indent=2) for o in data["open"])]
                        if data["open"] else [] if alone else [Piece("note", "Nothing is open.")]) +
                       ([Piece("row", "To answer one question at a time:", group=True), Piece("command", f"esoi next{f' {intent_id}' if len(project.intents) > 1 else ''}", indent=2)] if alone else []))
    if alone:
        return out
    others = [f"  {fields.capital(s['name'])} ({origin})" + (f". Learned: {'; '.join(s['learned'])}" if s.get("learned") else "") + (f". Chooses: {', '.join(s['parameters'])}" if isinstance(s["parameters"], dict) and s["parameters"] else "") for origin, s in list(data["solutions_here"].items())[:SHOWN]]
    out += (["Solutions here that may do it already:", *others] if others else []) + ["", *HOW, "The form, for --from FILE (- reads standard input):", json.dumps(SHAPE, indent=1, ensure_ascii=False)]
    return out + [f"Then: esoi answer{f' {intent_id}' if intent_id else ''} --from FILE --apply"]


SHOWN = 30


# ---- what the owner is shown and asked ----------------------------------------------------------------------------------------------------------------------------------------------------

def waits(item: Mapping[str, Any]) -> bool:
    return not item["seen"]


def adds(value: str, line: str) -> bool:
    """Whether a value says more than the line it goes with, so that it is worth showing beside it."""
    from esoi.understanding.find_applicable_solution.lexical_finder import stems
    return not stems(value) <= stems(line) if stems(value) else taking.plain(value) not in taking.plain(line)


def ready(project: Project, intent_id: str, record: Record) -> List[Application]:
    """The lines somebody can carry out: wanted by the owner, with nothing open. A draft value the owner passed over is used as it is until they say otherwise."""
    from esoi.structure.library_adoption import options
    back = options.held_back(project, intent_id, record)
    return [a for a in lines_of(project, intent_id) if a.row["applied_id"] not in back and (not a.waits_for or (a.wanted and not a.open and record.passed_over(str(a.row["applied_id"]), ever=True)))]


def next_act(config: Any, loaded: Any, intent_id: str, person: str = "") -> Optional[Dict[str, Any]]:
    """What the owner is shown and asked: everything that was understood and they have not seen yet, together, with what is still open. None when nothing of it waits for them."""
    project, record = Project(config, loaded), Record(config, person)
    if intent_id not in project.intents:
        return None
    from esoi.structure.intent_registry.who_writes import who_writes
    from esoi.structure.library_adoption import confirm_screen
    here = "" if len(project.intents) == 1 else f" {intent_id}"
    pieces, waits, command = confirm_screen.confirm(project, intent_id, record, who_writes() == "ai", here)
    if not waits:
        return None
    question = "\n".join(plain_lines(pieces))
    keep, reply = f"esoi answer{here} --keep all --apply", f"esoi answer {intent_id} --from FILE --apply"
    cut = next((i["id"] for i in understood(project, intent_id, record) if not i["seen"] and i["kind"] == "solution"), "ID")
    return {"kind": "keep-applied", "intent": intent_id, "question": question, "screen": screen_data(pieces), "command": command, "holder": {"type": "human", "name": OWNER_NAME}, "after": confirm_screen.what_follows(project, intent_id, record),
            "understood": all_items(project, intent_id, record), "differs": changes_of(project, intent_id, record),
            "open": [exact_gap(project, intent_id, o, confirm_screen.numbers(project, intent_id, record)) for o in still_open(project, intent_id, record)],
            "choices": [{"id": "keep", "label": "Yes to all of it", "command": keep}, {"id": "cut", "label": "All but some", "command": f"esoi answer{here} --keep all --cut {cut} --apply"},
                        {"id": "reply", "label": "Anything else they say, taken apart", "command": reply}], "text": f"{question}\n`{command}`"}


# ---- taking answers -----------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Taking:
    """One call: everything is checked first, then all of it is written."""

    def __init__(self, config: Any, intent_id: str, given: Mapping[str, Any], person: str = "", by: str = PERSON, vouched: bool = False, may_decide: bool = False) -> None:
        """``vouched``: the person themself is known to be saying this (they said so, or are typing it). Without it, what is kept or cut needs their words in ``said``.
        ``may_decide``: the caller states that this person may decide what is kept, whoever the owner is."""
        self.config, self.record, self.given, self.by, self.vouched = config, Record(config, person), given, by, vouched
        self.record.hear(in_words(given.get("said")))
        self.intent_id, self.person, self.may_decide = intent_id, person, may_decide
        self.done: List[str] = []
        self.cut_parts: List[Tuple[str, str]] = []
        self.kept_parts: List[Tuple[str, str]] = []
        self.whys: List[Answer] = []      # why, of something that is there, said by itself or with a change
        self.sure: List[Answer] = []      # how sure they are of something that is there, said by itself
        self.project = Project(config)
        self.choice = take_choice.Choice(self, dict(given))
        self.stopping: Dict[str, List[str]] = {}      # ``{line: [WAY: WHY]}`` of the ways that they don't do any more
        self.choice.remember_numbers()
        self.answers, problems = taking.read(self.choice.expand(given.get("answers") or []), self.record.said)
        there = ("said", "keep", "cut", "answers", *take_choice.KEYS)
        if unknown := sorted(set(given) - set(there)):
            problems.append(f"{', '.join(unknown)} is not known; there are {', '.join(there)}")
        self.new = self.new_intent(problems) if not intent_id else None
        if self.new:
            self.intent_id = self.new[0]
        else:
            self.project.intent(intent_id)
            self.by_number(problems)
        self.check_who(problems)
        if not problems:
            self.prepare(problems)
        if problems:
            raise NotThere("\n".join(dict.fromkeys(problems)))

    # -- checking

    def new_intent(self, problems: List[str]) -> Tuple[str, Dict[str, Answer]]:
        from esoi.structure.intent_registry import add_intent
        about = {a.field: a for a in self.answers if a.about == "intent"}
        problems += [f"nothing says {asks} yet: add {{\"about\": \"intent\", \"field\": \"{f}\", ...}}; when they didn't say it, suggest it" for f, asks in INTENT_FIELDS.items() if f not in about or not about[f].text]
        if problems:
            return "", about
        try:
            return add_intent.plan(self.config, about["name"].text, about["vision_statement"].text, by="ai", peer=True)[2], about
        except ValueError as error:
            problems.append(str(error))
            return "", about

    def by_number(self, problems: List[str]) -> None:
        """What the reply names by its number or its letter is named by its id and field instead. A number stands for that one answer, a letter for the line with all of its answers."""
        from esoi.structure.library_adoption import confirm_screen
        where = {str(n): key for key, n in confirm_screen.numbers(self.project, self.intent_id, self.record).items()}
        letters = {letter: ident for ident, letter in confirm_screen.letters(self.project, self.intent_id, self.record).items()}
        now = {(i["id"], i["field"]): i for i in understood(self.project, self.intent_id, self.record)}
        change = {(d["id"], d["field"]): d for d in of_intent(self.project, self.intent_id, self.record.differs)}
        lines = {i["id"] for i in now.values() if i["kind"] == "solution"}

        def key_of(said: str) -> Optional[Tuple[str, str]]:
            if said.isdigit() and said not in where:
                problems.append(f"Nothing here has the number {said}; there are {', '.join(sorted(where, key=int)) or 'none'}")
            return where.get(said)

        def meant(a: Answer) -> Answer:
            if key := key_of(a.about):
                return replace(a, about=key[0], field=key[1])
            owner = key_of(a.belongs)
            return replace(a, about=letters.get(a.about, a.about), belongs=owner[0] if owner else letters.get(a.belongs, a.belongs))
        self.answers = [meant(a) for a in self.answers]
        given = dict(self.given)
        for name in ("keep", "cut"):
            rest: List[str] = []
            for said in listed(given.get(name)):
                key = key_of(said)
                if key is None:
                    rest += [] if said.isdigit() else [letters.get(said, said)]
                elif name == "keep":
                    self.kept_parts.append(key)
                elif key in change:      # no to a suggested change: what was there stays
                    self.answers.append(Answer(key[0], key[1], change[key]["before"], STATED, change[key]["before_words"]))
                elif key not in now:
                    problems.append(f"{said} isn't answered yet, so there is nothing to drop")
                elif key[0] == self.intent_id:
                    problems.append(f"{said} is needed: say what it is instead ({fields.shown(*now[key]['places'])})")
                elif key[0] in lines and key[1].startswith("way ") and key[1][4:] in ways_before(self.project, next(a for a in readable(self.project, self.intent_id) if a.row["applied_id"] == key[0])):
                    problems.append(f'{said} was tried, so it is set aside and not dropped: an answer with "about": "dropped", "for": "{key[0]}", "field": "{key[1][4:]}", why in "answer", what was tried and over which range in "tried", and what would make it worth another try in "first_if"')
                elif key[0] in lines and key[1]:
                    self.cut_parts.append(key)
                else:
                    rest.append(key[0])
            if given.get(name):
                given[name] = "all" if rest == ["all"] else rest
        self.given = given

    def check_who(self, problems: List[str]) -> None:
        """Only an owner says what is kept, unless the caller states that this person may decide: else their answers are suggestions to the owner."""
        from esoi.structure.intent_registry.place_intent import owners_of
        owners = owners_of(self.project.intents[self.intent_id]) if not self.new and self.intent_id in self.project.intents else []
        self.choice.who(problems, owners)
        from esoi.structure.library_adoption import options
        if self.person and owners and not self.may_decide and not options.doer(self.project, self.intent_id, 5).may(self.person, owners, True):      # theirs too, where the owner handed it to them
            if self.given.get("keep") or self.given.get("cut") or any(a.stated and a.about != "outcome" and taking.plain(a.text) not in self.choice.expanded for a in self.answers):
                problems.append(f"what {self.intent_id} keeps is for {' or '.join(owners)} to say. Give what {self.person} says as implied, with their words: it is shown to the owner as a draft")
        if (self.given.get("keep") or self.given.get("cut")) and not self.vouched and not in_words(self.given.get("said")):
            problems.append("what an intent keeps is for its owner to say: give their reply in \"said\", or, when they said it, --by person")

    def places_of_line(self, named: str) -> str:
        """The id of the line an answer goes with, named by its id or its words; the only one there is when it names none."""
        return self.places.get(named) or self.places.get(taking.plain(named)) or (next(iter(self.places.values())) if not named and len(set(self.places.values())) == 1 else "")

    def held(self) -> Dict[Tuple[str, str], Held]:
        return {} if self.new else {(i["id"], i["field"]): Held(i["answer"], i["seen"], i["words"]) for i in understood(self.project, self.intent_id, self.record, every=True)}

    def prepare(self, problems: List[str]) -> None:
        mine = {} if self.new else {str(a.row["applied_id"]): a for a in readable(self.project, self.intent_id)}
        ids = {} if self.new else {i: field for _, i, field, _ in texts_of(self.project, self.intent_id) if i != self.intent_id}
        self.cut = [c.strip() for c in listed(self.given.get("cut"))]
        self.wants_all = listed(self.given.get("keep")) == ["all"]
        self.kept = [] if self.wants_all else listed(self.given.get("keep"))
        there = {**{i: i for i in mine}, **{i: i for i in ids}, "intent": self.intent_id, self.intent_id: self.intent_id}
        by_words = {taking.plain(short_line(a)): i for i, a in mine.items()}
        coming = {taking.plain(a.text) for a in self.answers if a.about == "solution"}
        for name in [*self.cut, *self.kept]:
            if name not in there and taking.plain(name) not in by_words:
                problems.append(f"{name!r} is not among what {self.intent_id} holds: {', '.join([*mine, *ids]) or 'nothing yet'}")
        self.cut = [by_words.get(taking.plain(c), c) for c in self.cut]
        self.kept = [by_words.get(taking.plain(k), k) for k in self.kept]
        new_lines = [a for a in self.answers if a.about == "solution"]
        self.lines = self.draft_lines(new_lines, problems)
        for a, one in zip(new_lines, self.lines.applications if not problems else []):
            by_words[taking.plain(a.text)] = str(one.row["applied_id"])
        problems += [f'"{a.text or a.about}": ESOI has no field for how sure they are of this; {fields.shown(fields.exact("application", "certainty"))} goes with a line of what to do or its values. Leave certainty out'
                     for a in self.answers if a.certainty and not a.unknown and a.about != "solution" and there.get(a.about, by_words.get(taking.plain(a.about))) not in mine]
        self.changes: List[Answer] = []
        self.adds: List[Answer] = []
        self.places = {**{w: i for w, i in by_words.items()}, **{i: i for i in (*mine, *by_words.values())}}      # two lines can have the same words, and each its id
        named = {} if self.new else {str(r["applied_id"]): (next((i for i, o in mine.items() if o.row["origin"] == r["origin"]), ""), ways_side_by_side.way_of(r)) for r in self.project.loaded.applied if r.get("intent_id") == self.intent_id and r["applied_id"] not in mine}
        self.answers = [replace(a, belongs=named[a.belongs][0], field=a.field or named[a.belongs][1]) if named.get(a.belongs, ("", ""))[0] else a for a in self.answers]      # a line that only names a way stands for that way
        for a in self.answers:
            if a.about == "solution" or (self.new and a.about == "intent"):
                continue
            if a.reasons:
                ident = there.get(a.about) or by_words.get(taking.plain(a.about), "")
                if ident in mine:
                    self.whys.append(replace(a, about=ident))
                else:
                    problems.append(f"{a.about!r}: a reason goes with a line of what to do: {', '.join(mine) or 'there is none yet'}")
            if a.only_why:
                continue
            if a.only_sure or self.unsure_of(a, mine.get(there.get(a.about) or by_words.get(taking.plain(a.about), ""))):
                ident = there.get(a.about) or by_words.get(taking.plain(a.about), "")
                if ident in mine and a.field in ("", *(c.name for c in mine[ident].choices)):
                    self.sure.append(replace(a, about=ident))
                    self.kept_parts.append((ident, a.field))      # whoever says how sure they are of a draft has seen it and wants it
                elif not any(a.certainty in p or "no field for how sure" in p for p in problems):
                    problems.append(f"{a.about!r}: say which line of what to do, or which of its values, they are {a.certainty} about")
                continue
            if a.about in ("problem", "ideal"):
                self.adds.append(a)
            elif a.about in ("measure", "way", "outcome", "knowledge", "dropped"):
                line = self.places_of_line(a.belongs)
                if not line and taking.plain(a.belongs) in coming:      # what is wrong with that line is said already
                    continue
                if not line:
                    problems.append(f'"{a.text}": say in "for" which line it goes with: {", ".join(dict.fromkeys((*mine, *by_words.values()))) or "there is none yet"}')
                if a.about == "outcome" and line in mine:
                    a = replace(a, field=self.way_used(a, mine[line], problems))
                if a.about == "dropped" and line:
                    a = self.dropped(a, mine.get(line), problems)
                self.adds.append(replace(a, belongs=line))
                if a.about in ("measure", "way") and line:
                    one = mine.get(line) or next((o for o in self.lines.applications if o.row["applied_id"] == line), None)
                    here = [c.shown() for c in one.choices if c.held and len(c.shown()) > 2 and f" {taking.plain(c.shown())} " in f" {taking.plain(a.text)} "] if one else []
                    problems += [f'"{a.text}" says {v!r}, which is a value of this use. The solution serves others too: name the parameter in braces in its place, such as {{{next(c.name for c in one.choices if c.held and c.shown() == v)}}}' for v in here]
                    problems += [f'"{a.text}": there is no parameter {n!r}; there are {", ".join(c.name for c in one.choices) or "none"}' for n in IN_BRACES.findall(a.text) if one and n not in [c.name for c in one.choices]]
            else:
                ident = there.get(a.about) or by_words.get(taking.plain(a.about), "")
                if not ident:
                    problems.append(f"{a.about!r} is not among what {self.intent_id} holds: {', '.join([*mine, *ids]) or 'nothing yet'}")
                    continue
                field = a.field.strip().lower().replace(" ", "_") if a.field.strip().lower().replace(" ", "_") in (*INTENT_FIELDS, *ids.values(), OPERATOR) else "" if a.field.lower() in ("application: answer", "application answer", "application_answer") else a.field
                field = field or ids.get(ident, "")
                known = [c.name for c in mine[ident].choices] + ["", OPERATOR] if ident in mine else [*INTENT_FIELDS, *(f for f in ids.values())]
                known += [f for i, f in self.held() if i == ident and of_its_solution(f)]      # a way and how to tell are shown with a number too
                if field not in known:
                    problems.append(f"{ident} has no {field!r}; there {'are' if len(known) > 1 else 'is'} {', '.join(k for k in known if k)}")
                if field == OPERATOR:
                    problems += [f'"{a.text}": {p}' for p in applying.operator_problems(a.text, self.config.operator_types)]
                self.changes.append(replace(a, about=ident, field=field))
        open_before = not self.new and self.record.choosing.known(self.intent_id, self.project) and not self.record.choosing.chosen(self.project, self.intent_id)      # the options were shown, and not yet what they told
        self.told_before = {} if self.new or open_before else {(i["id"], i["field"]): i["answer"] for i in understood(self.project, self.intent_id, self.record) if i["origin"] == STATED}
        self.choice.check(problems)
        if problems:
            return
        held = self.held()
        for key in self.saw():
            if key in held:
                held[key] = replace(held[key], settled=True)
        answered = {(a.about, a.field) for a in self.changes}
        self.accepted = [Answer(d["id"], d["field"], d["now"], d["origin"], d["words"]) for d in ([] if self.new else of_intent(self.project, self.intent_id, self.record.differs))
                         if d["origin"] != STATED and (d["id"], d["field"]) not in answered and d["id"] not in self.cut and (self.wants_all or d["id"] in self.kept or (d["id"], d["field"]) in self.kept_parts)]      # a yes to a suggested change makes it
        replied = bool(in_words(self.given.get("said"))) and any(k in self.given for k in ("keep", "cut")) or any(a.stated for a in [*self.changes, *self.sure])
        touched = {*self.cut, *(i for i, _ in self.cut_parts), *(i for i, _ in self.saw()), *(a.about for a in [*self.changes, *self.sure])}
        self.unmentioned = [] if self.new or open_before or not replied else list(dict.fromkeys(i["id"] for i in understood(self.project, self.intent_id, self.record) if not i["seen"] and i["id"] not in touched and not self.record.passed_over(i["id"])))
        self.sorted = taking.sort(self.changes, held, [(d["id"], d["field"]) for d in self.record.differs])
        for one, before in self.sorted.differs:
            if (one.about, one.field) == (self.intent_id, "name"):
                problems.append(f'Is "{one.text}" a new intent, or a new name for "{in_words(before.answer)}"? For a new one add --new; for a new name add "change": true to that answer. Nothing is written yet')

    def unsure_of(self, one: Answer, line: Optional[Application]) -> bool:
        """Whether ``Open`` is said of something they decided before: it is how sure they are of it now, and no answer that is still missing."""
        return one.unknown and line is not None and not line.drafted and (bool(line.answer) if not one.field else any(c.name == one.field and c.held and not c.draft for c in line.choices))

    def way_used(self, one: Answer, applied: Application, problems: List[str]) -> str:
        """The way a result belongs to: the one that was said, by its id or its words, or the one that was handed over. What can't be noted is said here, before anything is written."""
        from esoi.structure.library_adoption import carry_out
        own = own_solution(self.project, applied)
        ways, every = ((ways_of(self.project, own["solution_id"]), ways_of(self.project, own["solution_id"], every=True)) if own else ([], []))
        way = next((k for k, words in every if one.field and taking.plain(one.field) in (taking.plain(k), taking.plain(words))), "")
        if one.field and not way and any(a.about == "way" and taking.plain(a.text) == taking.plain(one.field) for a in self.answers):      # a way this same reply adds
            way = one.field
        kept = [str(applied.row["applied_id"])] if self.wants_all or applied.row["applied_id"] in self.kept else []      # a way they say yes to in this reply is the one they used
        handed = "" if way or not ways else next(iter([w["id"] for w in carry_out.use(self.project, applied, 0, self.record, kept)["ways"]]), "")
        if one.field and every and not way:
            problems.append(f"{one.field!r} is no way to do it; there are {'; '.join(f'{k} ({w})' for k, w in ways)}")
        better = str(one.more.get("better") or "")
        if better not in ("", "higher", "lower", ASK):
            problems.append(f'"better" is higher or lower, not {better!r}')
        return way or handed      # what is no result yet, or a number of which nobody said whether more is better, is kept and asked about (``add_outcome``)

    def dropped(self, one: Answer, applied: Optional[Application], problems: List[str]) -> Answer:
        """A way that is set aside keeps what was tried, over which range, and what would make it worth another try: a good way isn't lost to one weak test."""
        own = own_solution(self.project, applied) if applied else None
        ways = ways_of(self.project, own["solution_id"]) if own else []
        way = next((k for k, words in ways if taking.plain(one.field) in (taking.plain(k), taking.plain(words))), "")
        if not way:
            problems.append(f"{one.field!r} is no way to do it; there are {'; '.join(k for k, _ in ways) or 'none yet'}")
        if not in_words(one.more.get("tried")) or not in_words(one.more.get("first_if")):
            problems.append(f'"{one.field}" is set aside only with what was tried and over which range ("tried"), and what would make it worth another try ("first_if")')
        return replace(one, field=way)

    def saw(self) -> List[Tuple[str, str]]:
        """What a yes covers: everything that was waiting, or only the lines and sentences that were named."""
        if self.new or not (self.wants_all or self.kept or self.kept_parts):
            return []
        answered = {(a.about, a.field) for a in self.changes if a.stated}      # a draft they said something else about is changed by that, and no yes to it
        return [(i["id"], i["field"]) for i in understood(self.project, self.intent_id, self.record) if not i["seen"] and (i["id"], i["field"]) not in answered and i["id"] not in self.cut and (i["id"], i["field"]) not in self.cut_parts and (self.wants_all or i["id"] in self.kept or (i["id"], i["field"]) in self.kept_parts)]

    def draft_lines(self, lines: Sequence[Answer], problems: List[str]) -> applying.DraftedSet:
        items = []
        there = {taking.plain(r.get(f) or ""): i for k, i, f, r in ([] if self.new else texts_of(self.project, self.intent_id)) if k in ("problem", "ideal")}
        self.planned: Dict[int, str] = {}
        taken = set(there.values())
        for n, a in enumerate(self.answers):      # those of this same reply get their id now, so that a line can serve them
            if a.about in ("problem", "ideal"):
                self.planned[n] = there[taking.plain(a.text)] = applying.free_id(f"{SPEC_PREFIX[a.about]}-{id_of(a.text, 8)}", taken)
        for a in lines:
            serves: Dict[str, List[str]] = {}
            for kind in ("problems", "ideals"):
                for said in listed_whole(a.more.get(kind)):
                    ident = said if said in there.values() else there.get(taking.plain(said), "")
                    if ident:
                        serves.setdefault(kind, []).append(ident)
                    else:
                        problems.append(f'"{a.text}" serves {said!r}, which is not among the {kind} here: {"; ".join(there) or "none yet"}')
            a = replace(a, more={**{k: v for k, v in a.more.items() if k not in ("problems", "ideals")}, **serves})
            if isinstance(a.more.get("new"), Mapping):
                a = replace(a, more={**a.more, "new": {k: "\n".join(str(i) for i in v) if isinstance(v, list) else v.replace("); ", ")\n") if k in ("parameters", "inputs") and isinstance(v, str) else v for k, v in a.more["new"].items()}})
            parts = a.more["parts"]
            item: Dict[str, Any] = {"answer": a.text, "by": PERSON if a.stated else DRAFT, "certainty": a.certainty, "values": {n: p.answer for n, p in parts.items() if n != OPERATOR and not p.unknown},
                                    "sources": {n: STATED if p.stated else INFERRED for n, p in parts.items() if n != OPERATOR and not p.unknown}, **{k: a.more[k] for k in ("solution", "new", "problems", "ideals") if k in a.more}}
            if OPERATOR in parts:
                item[OPERATOR] = parts[OPERATOR].text
            if not a.more.get("solution") and not a.more.get("new"):
                near = applying.candidates_for([a.text], self.project.pool())[0]["candidates"]
                problems.append(f'"{a.text}": say which solution does it, in "solution"' + (f" (perhaps {', '.join(c['solution'] + ': ' + c['name'] for c in near)})" if near else "") + ', or describe one others could use too in "new"')
                continue
            items.append(item)
        if problems or not items:
            return applying.DraftedSet()
        context = with_planned(self.project.context(self.intent_id), self.planned.values()) if not self.new else {"applier_owns_origin": True, "check_version": False}
        found = applying.apply_set(set_of_new(self.project, items), self.intent_id, self.project.lookup, held=self.project.rows_of(self.intent_id), taken=self.project.taken(), by=DRAFT, types=self.config.operator_types, **context)
        problems += found.problems
        if len(found.applications) != len(items) and not found.problems:
            problems += [n for n in found.notes if n.endswith("already there")]
        return found

    # -- writing

    def write(self) -> List[str]:
        if self.new:
            self.write_intent()
        self.project = Project(self.config)
        self.choice.accept()
        self.project = Project(self.config)
        saw = self.saw()
        self.saw_lines = set(saw)
        for ident, field in saw:
            self.confirm(ident, field)
        self.choice.cut(self.cut)
        for ident in self.cut:
            self.remove(ident)
        for ident, field in self.cut_parts:
            self.remove_part(ident, field)
        for one in self.accepted:
            self.change(one, True)
        for one in self.sorted.keep:
            self.change(one)
        for one in self.sure:
            self.set_certainty(one)
        for n, one in enumerate(self.answers):
            if one.about in ("problem", "ideal"):
                self.add_text(one, self.planned[n])
        new_lines = [a for a in self.answers if a.about == "solution"]
        if self.lines.applications:
            self.project.write_set(self.intent_id, self.lines)
            for a, one in zip(new_lines, self.lines.applications):
                ident = str(one.row["applied_id"])
                self.record.note(ident, Answer(ident, "", a.text, a.origin, a.words, a.certainty, a.certainty_words))
                for name, part in a.more["parts"].items():
                    self.record.note(ident, part, a.stated and part.stated)
                self.done.append(f"To do: {a.text}")
        self.project = Project(self.config)
        for one in (a for a in self.adds if a.about not in ("problem", "ideal")):
            {"measure": self.add_measure, "way": self.add_way, "outcome": self.add_outcome, "knowledge": self.add_knowledge, "dropped": self.set_aside}[one.about](one)
        for ident in self.unmentioned:
            self.record.pass_over(ident)
        for one, held in self.sorted.differs:
            self.record.differ(one, held)
            self.done.append(f"to ask: {one.text} differs from {in_words(held.answer)}")
        for one in self.sorted.unknown:
            self.record.note(one.about, one)
        for ident, one in [*((str(o.row["applied_id"]), a) for a, o in zip(new_lines, self.lines.applications)), *((a.about, a) for a in self.whys)]:
            if text := one.reasons.get(ANSWER_REASON):
                self.project.say_why(self.intent_id, ident, ANSWER_REASON, text, taking.said_so(text, self.record.said))
        self.project = Project(self.config)
        self.choice.decide_ways()
        self.project = Project(self.config)
        self.choice.write()
        self.done += self.choice.done
        self.project = Project(self.config)
        self.choice.say_what_is_open()
        self.project = Project(self.config)
        from esoi.structure.library_adoption import confirm_screen
        new = [f"{i['id']}|{i['field']}" for i in understood(self.project, self.intent_id, self.record) if i["origin"] == STATED and self.told_before.get((i["id"], i["field"])) != i["answer"]]
        for name, found in (("numbers", {"|".join(key): n for key, n in confirm_screen.numbers(self.project, self.intent_id, self.record).items()}), ("letters", confirm_screen.letters(self.project, self.intent_id, self.record)), ("told", new)):
            self.record.data.setdefault(name, {})[self.intent_id] = found
        self.close_acts()
        self.record.save()
        return self.done

    def close_acts(self) -> None:
        """What was shown about this intent is answered now, so it is not listed as open any longer."""
        for entry in self.record.data.get("acts", []):
            if entry.get("scope") == self.intent_id and entry.get("status") == "open" and entry.get("act", {}).get("screen"):
                entry.update(status="answered", answered_by=self.person or self.record.key, answer="answered", answered=interactions.now())

    def set_certainty(self, one: Answer) -> None:
        """How sure they are now: of a line on its row, of one value with that value."""
        if not one.field:
            rowedit.edit_row(self.project.folder(self.intent_id), "applied_solutions.csv", "applied_id", one.about, {"certainty": one.certainty})
        noted = self.record.of(one.about, one.field)
        if not noted:
            now = next(i for i in understood(self.project, self.intent_id, self.record) if (i["id"], i["field"]) == (one.about, one.field))
            self.record.note(one.about, Answer(one.about, one.field, now["answer"], STATED, one.words), True)
            noted = self.record.of(one.about, one.field)
        noted.update({"certainty": one.certainty, "certainty_words": one.certainty_words or one.words, "seen": True})
        self.done.append(f"{one.about}{', ' + one.field.replace('_', ' ') if one.field else ''}: {one.certainty}")

    def verbatim(self, one: Answer) -> str:
        """``person`` only for a text that is in the person's own words: one that was reworded is theirs in what it says, not in how."""
        return "person" if one.stated and taking.said_so(one.text, self.record.said) else "ai"

    def write_intent(self) -> None:
        from esoi.structure.intent_registry import add_intent
        about = self.new[1]
        folder, _, iid, _ = add_intent.plan(self.config, about["name"].text, about["vision_statement"].text, apply=True, by="ai", peer=True)      # nobody said that it is a part of another one
        if theirs := ";".join(f for f in INTENT_FIELDS if self.verbatim(about[f]) == "person"):
            rowedit.edit_row(folder, "intent.csv", "intent_id", iid, {"human_written_fields": theirs})
        for f in INTENT_FIELDS:
            self.record.note(iid, about[f])
        self.done.append(f"{about['name'].text} ({iid})")

    def confirm(self, ident: str, field: str) -> None:
        noted = self.record.of(ident, field)
        if noted:
            noted["seen"] = True
        row = next((r for r in self.project.rows_of(self.intent_id) if r["applied_id"] == ident), None)
        if row is not None and (field in ("", OPERATOR) or not noted or field in (row.get("parameters") or "")):
            one = applying.apply_to_intent(row["origin"], self.intent_id, self.project.lookup, held=row, by=PERSON, keep=True, **self.project.context(self.intent_id), **self.project.known(row))
            if not noted:      # drafted another way: where it came from is kept here
                now = next((c.shown() for c in one.choices if c.name == field), one.answer)
                self.record.note(ident, Answer(ident, field, now, taking.SUGGESTED), True)
            self.project.keep(one)
            row.update({k: str(v) for k, v in one.row.items() if v is not None})
        if row is None or not field or (ident, "") not in self.saw_lines:      # a line is kept with its values: said once
            self.done.append(f"kept: {self.record.of(ident, field).get('answer') or ident}")

    def remove(self, ident: str) -> None:
        row = next((r for r in self.project.rows_of(self.intent_id) if r["applied_id"] == ident), None)
        if row is not None:
            rowedit.remove_row(self.project.folder(self.intent_id), "applied_solutions.csv", "applied_id", ident)
        else:
            kind = next((k for k, i, _, _ in texts_of(self.project, self.intent_id) if i == ident), "")
            if kind in TEXTS:
                rowedit.remove_row(self.project.folder(self.intent_id), TEXTS[kind][0], TEXTS[kind][1], ident)
        self.record.drop(ident)
        self.done.append(f"cut: {ident}")

    def remove_part(self, ident: str, field: str) -> None:
        """A value, a way or a measure that isn't wanted, while the line stays. A required value is open again."""
        from esoi.structure.intent_registry.tables import ids
        applied, own = self.line(ident)
        self.record.answers[:] = [a for a in self.record.answers if (a["id"], a["field"]) != (ident, field)]
        folder = self.project.folder(self.intent_id)
        if field == OPERATOR:
            rowedit.edit_row(folder, "applied_solutions.csv", "applied_id", ident, {OPERATOR: ""})
        elif field == "works when" and own:
            metric = metric_of(self.project, applied)
            rowedit.remove_row(self.project.folder(own["intent_id"]), "metrics.csv", "metric_id", metric)
            rowedit.set_fields(self.config, own["solution_id"], {"measures_of_success": "", "metric_ids": ";".join(i for i in ids(own.get("metric_ids", "")) if i != metric), "authoritative_metric_id": ""}, "ai", True)
        elif field.startswith("way ") and own:
            way = f"{own['solution_id']}:{field[4:]}"
            rowedit.remove_row(self.project.folder(own["intent_id"]), "implementations.csv", "implementation_id", way)
            rowedit.set_fields(self.config, own["solution_id"], {"implementations": ";".join(i for i in ids(own.get("implementations", "")) if i.split(":")[-1] != field[4:])}, "ai", True)
        elif not field.startswith("way") and field != "works when":
            row = next(r for r in self.project.rows_of(self.intent_id) if r["applied_id"] == ident)
            kept = {c: json.loads(row.get(c) or "{}") for c in ("parameters", "sources")}
            rowedit.edit_row(folder, "applied_solutions.csv", "applied_id", ident, {c: json.dumps({k: v for k, v in kept[c].items() if k != field}, ensure_ascii=False) if set(kept[c]) - {field} else "" for c in kept})
        self.project = Project(self.config)
        self.done.append(f"cut: {fields.capital(TO_OWNER.get(field) or field.replace('_', ' '))} of {ident}")

    def change(self, one: Answer, accepted: bool = False) -> None:
        theirs = one.stated or accepted
        if of_its_solution(one.field):
            self.change_solution(one, accepted)
            return
        row = next((r for r in self.project.rows_of(self.intent_id) if r["applied_id"] == one.about), None)
        if row is None:
            changes = {one.field: one.text, **({"name": one.text} if one.field in ("description", "state_description") else {})}
            rowedit.set_fields(self.config, one.about, changes, self.verbatim(one), theirs)
        else:
            known = {**self.project.context(self.intent_id), **self.project.known(row)}
            said: Dict[str, Any] = {"operator": one.text} if one.field == OPERATOR else {"values": {one.field: one.answer}, "sources": {one.field: STATED if theirs else INFERRED}} if one.field else {"answer": one.text}
            row = {**row, "certainty": (one.certainty if not one.field else "") or row.get("certainty") or ""}      # how sure they are of one value is kept with that value if row.get("by") == PERSON else row
            found = applying.apply_to_intent(row["origin"], self.intent_id, self.project.lookup, held=row, by=PERSON if theirs and (row.get("by") == PERSON or not one.field) else DRAFT, **said, **known)
            if found.problems:
                raise NotThere("; ".join(found.problems))
            before = in_words(self.project.by_row(self.intent_id, one.about).get("application_answer"))
            self.project.keep(found)
            if not one.field and taking.plain(before) != taking.plain(one.text) and row.get(ANSWER_REASON):      # it was the reason of another answer
                self.project.say_why(self.intent_id, one.about, ANSWER_REASON, "")
                found.row[ANSWER_REASON] = ""
            self.project.loaded.applied[:] = [{**r, **{k: str(v or "") for k, v in found.row.items()}} if r.get("applied_id") == one.about else r for r in self.project.loaded.applied]
            for o in self.record.outcomes:
                o["looked"] = o["looked"] or o["id"] == one.about
        self.record.note(one.about, one, accepted)
        self.done.append(f"{one.about}{', ' + one.field.replace('_', ' ') if one.field else ''}: {one.text}")

    def change_solution(self, one: Answer, accepted: bool) -> None:
        """Another wording of a way to do a line, or of how to tell that it works: both are its solution's."""
        _, own = self.line(one.about)
        if own is None:
            self.done.append(f"not kept: {one.text}. How {one.about} is done and judged is its library's")
            return
        ident, field = (own["solution_id"], "measures_of_success") if one.field == "works when" else (f"{own['solution_id']}:{one.field[4:]}", "name")
        rowedit.set_fields(self.config, ident, {field: one.text}, self.verbatim(one), one.stated or accepted)
        self.project = Project(self.config)
        self.record.note(one.about, one, accepted)
        self.done.append(f"{one.about}, {'how to tell' if one.field == 'works when' else 'a way to do it'}: {one.text}")

    def add_text(self, one: Answer, ident: str) -> None:
        from esoi.structure.intent_registry import specs_edit
        _, error = specs_edit.add(self.config, self.intent_id, one.about, one.text, self.verbatim(one), True, ident=ident)
        if error:
            raise NotThere(error)
        self.record.note(ident, Answer(ident, TEXTS[one.about][2], one.answer, one.origin, one.words, one.certainty))
        self.done.append(f"{TEXTS[one.about][3]}: {one.text}")

    def line(self, ident: str) -> Tuple[Application, Optional[Dict[str, str]]]:
        one = next(a for a in readable(self.project, self.intent_id) if a.row["applied_id"] == ident)
        return one, own_solution(self.project, one)

    def add_measure(self, one: Answer) -> None:
        """How they will tell that it works is the solution's measures of success, in their words; the metric made from it stands beside it."""
        from esoi.structure.intent_registry import specs_edit
        applied, own = self.line(one.belongs)
        if own is None or sign_of(self.project, applied):      # what tells whether a solution works is the solution's
            self.done.append(f"not kept: {one.text}. The solution of {one.belongs} says already how to tell that it works")
            return
        _, error = specs_edit.add(self.config, own["intent_id"], "metric", one.text, self.verbatim(one), True, ident=f"metric-{own['solution_id']}", solution=own["solution_id"])
        if error:
            raise NotThere(error)
        self.record.note(one.belongs, Answer(one.belongs, "works when", one.answer, one.origin, one.words))
        self.project = Project(self.config)
        self.done.append(f"how to tell that it works: {filled(self.line(one.belongs)[0], one.text)}")

    def add_way(self, one: Answer) -> None:
        from esoi.structure.intent_registry.specify_from_code import newsolution
        _, own = self.line(one.belongs)
        if own is None:
            self.done.append(f"not kept: {one.text}. The ways to do {one.belongs} are its library's")
            return
        try:
            newsolution.create_implementation(self.config, own["solution_id"], one.text, True)
        except ValueError as error:
            self.done.append(f"not written: {error}")
            return
        self.look(one.belongs)
        self.project = Project(self.config)
        key = next((k for k, words in ways_of(self.project, own["solution_id"]) if words == one.text), ways_of(self.project, own["solution_id"])[-1][0])
        self.record.note(one.belongs, Answer(one.belongs, f"way {key}", one.answer, one.origin, one.words, one.certainty))
        self.done.append(f"a way to do it: {filled(self.line(one.belongs)[0], one.text)}")

    def set_aside(self, one: Answer) -> None:
        from esoi.structure.library_adoption import options
        self.stopping.setdefault(one.belongs, []).append(f"{one.field}: {one.text}")      # written with what they do instead (``Choice.write``)
        self.say_of_way(one.belongs, one.field, "disadvantages", f"{options.sentence(one.text)} Tried: {options.sentence(in_words(one.more['tried']))} Worth another try if: {options.sentence(in_words(one.more['first_if']))}")
        self.look(one.belongs)
        self.done.append(f"set aside: {one.field}")

    def say_of_way(self, line: str, way: str, column: str, text: str) -> None:
        """Add to the advantages or disadvantages of a way to do a line, where its specification stands."""
        from esoi.structure.library_adoption.options import sentence
        _, own = self.line(line)
        found = rowedit.locate(self.config, f"{own['solution_id']}:{way}") if own and text else None
        there = " ".join((found.row.get(column) or "").split()) if found else ""
        if found and taking.plain(text) not in taking.plain(there):
            rowedit.write_changes(self.config, found, {column: f"{sentence(there)} {sentence(text)}".strip()}, "ai", replace_human=True)      # put together, so not one person's wording any more

    def look(self, ident: str) -> None:
        for o in self.record.outcomes:
            o["looked"] = o["looked"] or o["id"] == ident

    def add_knowledge(self, one: Answer) -> None:
        from esoi.understanding.solution_consideration import knowledge
        _, own = self.line(one.belongs)
        never = one.field.lower() == "never"
        knowledge.add(self.config, {"claim": f"{NEVER}{one.text}" if never else one.text, "kind": "lesson", "source": f"person: {one.words}" if one.words else "worked out, not confirmed", "context": one.belongs if one.field or not own else "", "solution_ids": [own["solution_id"] if own else self.intent_id]})
        if not any(a.about == "outcome" and a.belongs == one.belongs for a in self.adds):      # learned from what went wrong just now: what to change is still open
            self.look(one.belongs)
        self.done.append(f"{'never' if never else 'learned'}: {one.text}")

    def add_outcome(self, one: Answer) -> None:
        """How it went: a result of the way that was used, where the project has the solution's ways, and what it means for the line in any case."""
        import datetime
        from esoi.optimization.keep_metric_record import understood as understood_answers
        from esoi.optimization.leaderboard import closed_answers, noted_by_hand, noted_standing
        from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.attest import NotAResult, NoteWords, note_result
        applied, own = self.line(one.belongs)
        one = one if one.words else replace(one, words=in_words(self.given.get("said")))
        better = str(one.more.get("better") or "").replace(ASK, "")
        ways = ways_of(self.project, own["solution_id"], every=True) if own else []
        chosen = next((k for k, words in ways if taking.plain(one.field) in (taking.plain(k), taking.plain(words))), "") or next((k for k, _ in [*(ways_of(self.project, own["solution_id"]) if own else []), *ways]), "")

        def keep_said() -> None:
            words = one.words if one.text in one.words and not left_open.is_a_number(one.text) else "; ".join(dict.fromkeys(filter(None, (one.text, one.words))))      # a number stands first, so that it is read as one
            left_open.keep_words(self.config, own["solution_id"] if ways else self.intent_id, chosen or one.belongs, datetime.date.today().isoformat(), words)
            self.done += [f"{left_open.GO_ON}{understood_answers.NOT_KNOWN}"] if closed_answers.unknown(one.text) else [f"kept as what happened, and no result yet: “{words}”"]
        try:
            noted_by_hand.read_result(one.text)
        except ValueError:
            return keep_said()
        day = left_open.day_of(self.config, own["solution_id"] if ways else self.intent_id, chosen or one.belongs, one.words.partition("; ")[0]) or left_open.day_of(self.config, own["solution_id"] if ways else self.intent_id, chosen or one.belongs, one.words)
        if ways:
            read, takes = noted_by_hand.read_result(one.text), noted_standing.takes_now(self.config, self.project.loaded, own["solution_id"])
            if (read.kind == noted_by_hand.NUMBER if takes == noted_by_hand.SHARE else takes and read.kind != takes and not noted_by_hand.bare(one.text)):      # "it worked" where a number is needed: kept, and the number is asked
                return keep_said()
            where = short_line(applied) if own["intent_id"] != self.intent_id else ""      # another intent's solution, used here
            try:
                note_result(self.config, own["solution_id"], chosen, one.text, one.words, self.person, NoteWords(on=day, direction=better, where=where), say=lambda text: None)
            except NotAResult:      # which way is better isn't known yet
                return keep_said()
            except ValueError as error:
                raise NotThere(str(error)) from error
        else:      # no way of it is written here, as for a library's solution: how it went is noted at this use of it
            note_use(self.config, one.belongs, one.text, one.words, self.person, day)
        read, better = noted_by_hand.read_result(one.text), better or (noted_standing.direction_of(noted_by_hand.words_of((noted_standing.metrics_of(self.project.loaded, own["solution_id"]) or [{}])[0]), noted_by_hand.tries(self.config, own["solution_id"]))[0] if ways else "higher")
        nothing_of_it = read.value == 0 and read.kind == noted_by_hand.SHARE and not noted_by_hand.bare(one.text) and (better == "higher" or noted_by_hand.says_how_it_went(one.text))      # then it is looked at what to change
        self.record.outcomes.append({"id": one.belongs, "way": chosen, "result": one.text, "words": one.words, "when": day or datetime.date.today().isoformat(), "looked": not nothing_of_it})
        self.done.append(f"how {one.belongs} went: {one.text}")


def of_its_solution(field: str) -> bool:
    """Whether what is shown under this name for a line is a field of its solution and not a value of this use."""
    return field == "works when" or field.startswith("way ")


def note_use(config: Any, applied_id: str, result: str, words: str, by: str, day: str = "") -> None:
    """Keep how one use of an applied solution went with the project's other results, under the id of the applied row."""
    import datetime
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.optimization.measurement_harness.record_result import RESULT_COLUMNS, append_row
    try:
        read = noted_by_hand.read_result(result)
    except ValueError as error:
        raise NotThere(str(error)) from error
    row = {**dict.fromkeys(RESULT_COLUMNS, ""), "date": day or datetime.date.today().isoformat(), "component": noted_by_hand.component_of(applied_id), "impl": AS_APPLIED, "cases": "1", "passed": f"{read.value:.12g}", "git_sha": noted_by_hand.MARK,
           "cases_sha": noted_by_hand.MARK, "model": "none", "details": words, "sample": noted_by_hand.MARK, "said": result.strip(), "by": by}
    append_row(config.results_path, row, False, noted_by_hand.COLUMNS)


AS_APPLIED = left_open.AS_APPLIED
NEVER = "Must not happen: "


SPEC_PREFIX = {"problem": "prob", "ideal": "ideal"}


def with_planned(context: Dict[str, Any], planned: Iterable[str]) -> Dict[str, Any]:
    """What checking needs, with the problems and ideals this same reply adds."""
    scope = context["scope"]
    more = set(planned)
    return {**context, "scope": replace(scope, problem_ids=scope.problem_ids | more, ideal_ids=scope.ideal_ids | more) if scope is not None and scope.problem_ids is not None and scope.ideal_ids is not None else scope}


def listed_whole(value: Any) -> List[str]:
    """One text, or several: a sentence may hold commas."""
    return [v.strip() for v in ([value] if isinstance(value, str) else [str(v) for v in value or []]) if v.strip()]


def listed(value: Any) -> List[str]:
    return [v.strip() for v in (value.split(",") if isinstance(value, str) else [str(v) for v in value or []]) if v.strip()]


# ---- the command ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def given_in(path: str) -> Dict[str, Any]:
    if not path:
        return {}
    try:
        found = json.loads(sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise NotThere(f"{path} can't be read ({error})") from error
    found = {"answers": found} if isinstance(found, list) else found
    if not isinstance(found, dict) or not all(isinstance(a, dict) for a in found.get("answers") or []):
        raise NotThere(f"{path} holds no answers; `esoi answer` shows the form")
    return found


def intent_meant(config: Any, named: str, record: Record) -> str:
    """The intent that is named, or the only one there is; none when something was said that led to no intent yet."""
    from esoi.optimization.keep_metric_record.next_milestone import said_and_open
    project = Project(config)
    if named:
        project.intent(named)
        return named
    if said_and_open(config, record.key) or not project.intents:
        return ""
    if len(project.intents) == 1:
        return next(iter(project.intents))
    raise NotThere(f"say which intent: {', '.join(sorted(project.intents))}")


def handed_over(config: Any, intent_id: str, person: str) -> str:
    """The line ``esoi next`` shows now, for whoever says how it went without naming it."""
    from esoi.structure.intent_registry import registry
    from esoi.structure.library_adoption import carry_out
    project = Project(config, registry.load(config))
    act = carry_out.of_intent(config, project.loaded, intent_meant(config, intent_id, Record(config, person)), person) or {}
    if act.get("kind") not in ("carry-out", "look-back"):
        raise NotThere("nothing was handed over yet, so say what it is about, as ID=TEXT")
    return act["applied_id"]


def run_cli(config: Any, args: Any, say: Any = print) -> int:
    from esoi.structure.library_adoption import options
    from esoi.optimization.keep_metric_record import next_milestone
    from esoi.structure.intent_registry.who_writes import who_writes
    by = args.by or who_writes()
    # A person is assumed only where one can be: they say so, or they are typing at a terminal that no agent runs. A program without an agent's variable is neither.
    vouched = args.by == PERSON or (by == PERSON and bool(sys.stdin) and sys.stdin.isatty())
    try:
        given = given_in(args.given)
        for key, value in (("said", args.said), ("keep", args.keep), ("cut", args.cut)):
            if value:
                given[key] = value
        for pair in args.answer:      # a person alone: the number that is shown, and their answer to it
            named, sep, text = pair.partition("=")
            if not sep:
                raise NotThere(f"write it as NUMBER=ANSWER, not {pair!r}")
            given["said"] = "; ".join(s for s in (in_words(given.get("said")), text.strip()) if s)
            given.setdefault("answers", []).append({"about": named.strip(), "answer": text.strip(), "origin": STATED, "words": text.strip(), "change": True})
        for pair in args.certainty:
            named, sep, text = pair.partition("=")
            if not sep:
                raise NotThere(f"write it as LETTER=LEVEL, not {pair!r}")
            given["said"] = in_words(given.get("said")) or in_words(text)
            given.setdefault("answers", []).append({"about": named.strip(), "certainty": text.strip(), "origin": STATED, "words": given["said"]})
        for about, pair in (("outcome", args.went), ("knowledge", args.learned)):
            if pair:
                named, sep, text = pair.partition("=")
                if not sep:      # of the line that was handed over, or that went wrong
                    named, text = handed_over(config, args.intent, args.person), pair
                words = in_words(given.get("said")) or in_words(text)
                given["said"] = words
                named, _, way = named.partition(":")
                given.setdefault("answers", []).append({"about": about, "for": named.strip(), **({"field": way.strip()} if way.strip() else {}), **({"better": "lower" if args.lower_is_better else "higher" if args.higher_is_better else ASK} if about == "outcome" else {}), "answer": text.strip(), "origin": STATED, "words": words})
        for text in args.option:
            given.setdefault("options", []).append({"answer": text, "origin": STATED, "words": text})
        for text in args.choose:
            given.setdefault("choose", []).append(text)
        for was, text in ((options.WRONG, args.wrong), (options.REACHED, args.reached), (options.AGAIN, args.again)):
            if text:
                given["choice"] = {"was": was, "why": text}
        if args.because:
            given["reason"] = args.because
        if args.option or args.choose or args.wrong or args.reached or args.again:
            given["said"] = in_words(given.get("said")) or "; ".join(t for t in (*args.option, *args.choose, args.wrong, args.reached, args.again, args.because) if t)
        record = Record(config, args.person)
        intent_id = "" if args.new else intent_meant(config, args.intent, record)
        if args.options is not None:
            from esoi.structure.library_adoption import choose_screen
            pieces, items = choose_screen.every_option(Project(config), intent_id, record, " ".join(args.options))
            say(json.dumps({"intent": intent_id, "options": items}, indent=1, ensure_ascii=False) if args.json else "\n".join(screen_lines(pieces)))
            return 0
        if args.does_it:
            take_choice.does_it(Project(config), intent_id, record, given, args.does_it)
        if not given:
            project = Project(config)
            say(json.dumps(as_data(project, intent_id, record), indent=1, ensure_ascii=False) if args.json else "\n".join(show(project, intent_id, record)))
            return 0
        taken = Taking(config, intent_id, given, args.person, PERSON if by == PERSON else DRAFT, vouched, args.may_decide)
        if not args.apply:
            say(f"All of it can be written: {amount(len(taken.answers), 'answer')} for {taken.intent_id}" + (f"; {len(taken.sorted.differs)} {'differs' if len(taken.sorted.differs) == 1 else 'differ'} from an earlier answer and will be asked" if taken.sorted.differs else "") + ". Nothing is written yet: add --apply")
            return 0
        with authorship.words_of(args.person or "whoever said it"):      # what they said is held against each answer, so it is known whose words these are
            done = taken.write()
    except NotThere as error:
        print(failure(f"{error}"), file=sys.stderr)
        return 2
    if args.json:
        project = Project(config)
        say(json.dumps({"written": done, "intent": taken.intent_id, "next": next_milestone.next_priority(config, taken.intent_id)}, indent=1, ensure_ascii=False))
        return 0
    say(f"Written for {taken.intent_id}: " + ("; ".join(done) or "what they said"))
    say("")
    return next_milestone.run_cli(config, taken.intent_id, brief=True, person=args.person, say=say)
