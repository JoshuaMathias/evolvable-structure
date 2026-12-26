"""What could be done for an intent, how the options compare, which was chosen, and whether that still holds. The seven steps, who does each, and what is saved of it stand here; ``choose_screen`` shows it.

An option is a line that applies a solution, a solution of the intent that no line applies yet (``next_focus`` finds those) or an idea somebody brought. There is one list of them. What is saved of each step is kept
in the project's interaction store, for all of its owners, together with the texts it rests on: it is used again until one of those texts changes, and then only what rests on it is done again.

* the comparison rests on the problems and ideals of the intent;
* the choice rests on the problems and ideals its line serves (all of them when it names none), and on whatever else it was said to rest on;
* a text that was reworded doesn't void a choice: its owner is asked once whether it is still right, and it goes on until they say no;
* a new option voids neither. It is compared, and shown only when it comes before what was chosen.

Why an option comes first, and what would make another one, are drafts of one field until something is chosen: the ``reason`` of the line that applies it (``applied_solutions.csv``). From then on the
reason is written there and travels with the project, and the store keeps only what isn't in it.

An intent whose options never came through here has none of this: it goes on as it did."""
from __future__ import annotations

import datetime
from dataclasses import dataclass, field, replace
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from esoi.structure.library_adoption import exact_fields as fields
from esoi.structure.library_adoption.applied import ANSWER_REASON, CHOSEN, OPERATOR, OPTION, PACKAGE, REASON, RULED_OUT, STATE, certainty_number, only_an_option, package_solutions, parse_origin
from esoi.structure.library_adoption.take_answers import STATED, SUGGESTED, in_words, plain

KEPT = "choosing"      # the key of the record that holds what is saved
WRONG, REACHED, AGAIN = "wrong", "reached", "again"
VERDICTS = (WRONG, REACHED, AGAIN)
STRONGEST = 2      # how many of the others a reason names
SURE = 0.9      # said without a doubt, or called decided: they plainly said what they will do


@dataclass(frozen=True)
class Step:
    """One of the seven steps, with the solution whose ``operator`` says who does it. What is run is the chosen line itself."""
    number: int
    name: str
    solution: str = ""


STEPS = {s.number: s for s in (Step(1, "Gather", "brainstorm-specifications"), Step(2, "Show", "readable-specs"), Step(3, "Compare", "understand-next-focus"), Step(4, "Choose", "approach-choice"),
                               Step(5, "Apply", "apply-solution"), Step(6, "Run"), Step(7, "Look back", "keep-metric-record"))}
ASKS_WHO = {1: "Who looks for what else could be done?", 2: "Who shows the options?", 3: "Who compares the options?", 4: "Who chooses what to do?", 5: "Who checks the answers?", 7: "Who looks back?"}
STEP_OF = {"gather-options": 1, "compare-options": 3, "choose-option": 4, "choose-later": 4, "apply-option": 5, "keep-applied": 5, "answer-application-question": 5, "carry-out": 6, "all-done": 7, "look-back": 7}


def today() -> str:
    return datetime.date.today().isoformat()


def day(when: str) -> str:
    """``Monday`` for a day of the last week, else the date."""
    then, now = datetime.date.fromisoformat(when), datetime.date.fromisoformat(today())
    return "today" if then == now else then.strftime("%A") if 0 < (now - then).days < 7 else f"{then.day} {then.strftime('%B %Y')}"


@dataclass
class Option:
    """Something that could be done. ``kind``: ``line`` (applies a solution already), ``planned`` (a solution of the intent that no line applies) or ``idea``."""
    ident: str
    answer: str
    kind: str
    place: Dict[str, str]
    origin: str = ""
    words: str = ""
    certainty: str = ""
    by: str = ""
    line: Dict[str, Any] = field(default_factory=dict)      # what an idea brings along to apply it with
    note: Dict[str, str] = field(default_factory=dict)      # the reason: ``why`` it comes first, ``said`` in the own words of whoever chooses, or what would make it come first (``first_if``)
    answer_reason: str = ""      # why the answer of a line is this one; in the data, and shown on request
    before: Dict[str, str] = field(default_factory=dict)      # that it was chosen before, and what became of it


@dataclass(frozen=True)
class Doer:
    """Who does a step. ``how``: ``anyone``, ``owner``, ``named``, ``wait`` (nobody else can) or ``run`` (it does it by itself and nobody is asked)."""
    how: str
    names: Tuple[str, ...] = ()
    type: str = ""
    said: str = ""
    limits: str = ""

    def may(self, person: str, owners: Sequence[str], by_person: bool) -> bool:
        if self.how == "anyone" or (self.how == "owner" and (not person or not owners or person in owners)):
            return True
        return self.how != "owner" and (person in self.names or (not person and (not by_person or self.type == "human")))


THE_OWNER = "the intent's owner"


def doer(project: Any, intent_id: str, number: int, kept: Mapping[str, Any] = {}) -> Doer:
    """Who does a step here: as the intent's owner set it on a line that applies the step's solution, else as this project specifies that solution, else as ESOI does. The limits they set stand in what is ``kept``."""
    from esoi.structure.intent_registry import operators
    solution, types = STEPS[number].solution, project.config.operator_types
    row = next((r for r in project.rows_of(intent_id) if is_step(r) == number and r.get("by") == "person"), None)
    text = (row or {}).get(OPERATOR) or next((s.get(OPERATOR) for s in project.loaded.every_solution() if s.get("solution_id") == solution and s.get(OPERATOR)), "") or (package_solutions().get(solution) or {}).get(OPERATOR) or ""
    try:
        named = [o for group in operators.groups(operators.parse(text, types)) for o in group]
    except operators.OperatorError:
        named = []
    if not named:
        return Doer("anyone")
    said, limits = operators.in_words(text, types), (kept.get("limits") or {}).get(str(number), "") if row else ""
    if all(o.name.strip().lower() == THE_OWNER for o in named):
        return Doer("owner", (), "human", said, limits)
    how = "run" if all(o.type == "automation" for o in named) else "wait" if any(o.required for o in named) else "named"
    return Doer(how, tuple(o.name for o in named), named[0].type, said, limits)


def is_step(row: Mapping[str, Any]) -> int:
    """The step whose solution a line applies to say who does it, else 0: such a line is nothing to choose or to carry out."""
    origin = parse_origin(str(row.get("origin") or "")) if row.get(OPERATOR) else None
    return next((n for n, s in STEPS.items() if origin is not None and s.solution == origin.solution_id), 0)


def does_a_step(config: Any, person: str) -> bool:
    """Whether a step of any intent here was handed to them."""
    from esoi.structure.library_adoption.apply_in_project import Project
    project = Project(config)
    return any(person in doer(project, str(r.get("intent_id")), n).names for r in project.loaded.applied if (n := is_step(r)))


class Choosing:
    """What is saved of the steps for the project's intents."""

    def __init__(self, config: Any, record: Any) -> None:
        from esoi.structure.library_adoption.answers_in_project import Record
        self.config, self.record = config, record if record.shared else Record(config)
        self.all: Dict[str, Any] = self.record.data.setdefault(KEPT, {})

    def known(self, intent_id: str, project: Any) -> bool:
        """Whether the options of the intent are kept: in the store, or, in a copy of the project without it, by a line that is marked as an option."""
        return intent_id in self.all or any(only_an_option(r) for r in (project.rows_of(intent_id) if intent_id in project.intents else []))

    def of(self, intent_id: str) -> Dict[str, Any]:
        """What is kept for one intent; nothing is added to the store by reading it."""
        return self.all.get(intent_id) or {}

    def begin(self, project: Any, intent_id: str) -> Dict[str, Any]:
        """The same to write in. Lines the owner wanted before their options were kept here stay chosen."""
        if intent_id not in self.all:
            there = [str(r["applied_id"]) for r in project.rows_of(intent_id) if not is_step(r) and r.get("by") == "person" and not only_an_option(r)] if intent_id in project.intents else []
            self.all[intent_id] = {"lines": [], "ideas": [], "notes": {}, "past": {}, "cut": [], "ways": {}}
            if there:
                self.choose(intent_id, there, "said", [], {})
        return self.all[intent_id]

    # -- the options

    def options(self, project: Any, intent_id: str, record: Any) -> List[Option]:
        """Everything that could be done, the best first where it was compared, then in the order it came; what was chosen and turned out wrong or done is last."""
        from esoi.structure.library_adoption import answers_in_project as held
        kept, out, applied, reasons, chosen = self.of(intent_id), [], set(), {}, self.chosen(project, intent_id)
        for one in held.readable(project, intent_id):
            applied.add(held.solution_id_of(one).rpartition("/")[2])
            if is_step(one.row):
                continue
            ident = str(one.row["applied_id"])
            noted = record.of(ident, "")
            reasons[ident] = {"said" if theirs(one.row, REASON) else "why": str(one.row.get(REASON) or "")}
            out.append(Option(ident, held.short_line(one), "line", fields.exact("application", "answer", ident), noted.get("origin") or (STATED if one.wanted else SUGGESTED), noted.get("words", ""), str(one.row.get("certainty") or ""), answer_reason=str(one.row.get(ANSWER_REASON) or "")))
        there, done = {plain(o.answer) for o in out} | {plain(words) for _, _, words in ways_here(project, intent_id)}, self.done_by_hand(project, intent_id)      # what is a way to do a line is no idea beside it
        out += [Option(i["id"], i["answer"], "idea", fields.exact("application", "answer", i["id"]), i["origin"], i["words"], "", i.get("by", ""), i.get("line") or {}) for i in kept.get("ideas", []) if plain(i["answer"]) not in there and i["id"] not in done]
        out += [o for o in planned(self.config, project, intent_id) if o.ident not in applied and o.ident not in kept.get("cut", [])]
        order = (kept.get("comparison") or {}).get("order", [])
        for o in out:
            draft, written = dict(kept.get("notes", {}).get(o.ident, {})), {k: v for k, v in reasons.get(o.ident, {}).items() if v}
            o.note = {**draft, **written} if o.ident in chosen or not (draft.get("why") or draft.get("said")) else draft      # what was chosen has its reason; a draft for the next choice is newer than an earlier one
            o.before = dict(kept.get("past", {}).get(o.ident, {}))
        return sorted(out, key=lambda o: (bool(o.before), order.index(o.ident) if o.ident in order else len(order)))

    def named(self, options: Sequence[Option], said: Any) -> Optional[Option]:
        """The option somebody means by its number, its id or its words."""
        text = in_words(said).strip()
        if text.isdigit():
            return options[int(text) - 1] if 0 < int(text) <= len(options) else None
        return next((o for o in options if o.ident == text or plain(o.answer) == plain(text)), None)

    def bring(self, project: Any, intent_id: str, answer: str, origin: str, words: str, by: str, line: Mapping[str, Any], taken: Set[str]) -> Dict[str, Any]:
        from esoi.structure.intent_registry.tables import id_of
        from esoi.structure.library_adoption.apply_to_intent import free_id
        ideas = self.begin(project, intent_id)["ideas"]
        if found := next((i for i in ideas if plain(i["answer"]) == plain(answer)), None):
            found.update({"line": {**(found.get("line") or {}), **line}})
            return found
        ideas.append({"id": free_id(id_of(answer, 8), taken | {i["id"] for i in ideas}), "answer": answer, "origin": origin, "words": words, "by": by, "when": today(), **({"line": dict(line)} if line else {})})
        return ideas[-1]

    # -- what a step's output rests on

    def rests(self, project: Any, intent_id: str, record: Any, on: Iterable[str]) -> Dict[str, Dict[str, Any]]:
        return {key: {"text": text, "digest": digest(text), "seen": seen} for key, (text, seen) in texts(project, intent_id, record).items() if key in set(on)}

    def changed(self, project: Any, intent_id: str, record: Any, rests: Mapping[str, Mapping[str, Any]]) -> str:
        """The first text that isn't what it was when something was built on it, in words; empty while all of them hold."""
        now = texts(project, intent_id, record) if rests else {}
        for key, was in rests.items():
            if key not in now:
                return f'"{fields.capital(was["text"])}" is no longer there'
            if digest(now[key][0]) != was["digest"] and was.get("seen", True):      # a draft its owner put right was no change
                return f'"{fields.capital(was["text"])}" is now "{fields.capital(now[key][0])}"'
        return ""

    def gone(self, project: Any, intent_id: str, record: Any, rests: Mapping[str, Mapping[str, Any]]) -> str:
        """The first text something was built on that isn't there any more, in words."""
        now = texts(project, intent_id, record) if rests else {}
        return next((f'"{fields.capital(was["text"])}" is no longer there' for key, was in rests.items() if key not in now), "")

    def reworded(self, project: Any, intent_id: str, record: Any) -> Dict[str, str]:
        """``{key: the text now}`` of what the choice rests on and says something else since. The choice goes on: its owner is asked once whether it is still right."""
        rests = (self.of(intent_id).get("choice") or {}).get("rests") or {}
        if not rests or not self.holds(project, intent_id, record):
            return {}
        now = texts(project, intent_id, record)
        return {key: now[key][0] for key, was in rests.items() if key in now and was.get("seen", True) and digest(now[key][0]) != was["digest"]}

    def was_asked(self, intent_id: str, reworded: Mapping[str, str]) -> None:
        """They were asked about these wordings and said nothing against the choice: it rests on them now."""
        rests = (self.of(intent_id).get("choice") or {}).get("rests") or {}
        for key, text in reworded.items():
            if key in rests:
                rests[key].update({"text": text, "digest": digest(text)})

    def refresh(self, project: Any, intent_id: str, record: Any) -> None:
        """What nobody had confirmed when something was built on it is taken as it is now."""
        kept, now = self.of(intent_id), texts(project, intent_id, record)
        for output in (kept.get("gathered"), kept.get("comparison"), kept.get("choice")):
            for key, was in ((output or {}).get("rests") or {}).items():
                if not was.get("seen", True) and key in now:
                    was.update({"text": now[key][0], "digest": digest(now[key][0]), "seen": now[key][1]})

    # -- the choice

    def chosen(self, project: Any, intent_id: str) -> List[str]:
        """The lines and ideas that were chosen, whether or not that still holds. A line applied by itself (``esoi apply``) by its owner was chosen by that."""
        kept = self.of(intent_id)
        rows = {str(r["applied_id"]): r for r in project.rows_of(intent_id) if not is_step(r)}
        ideas = {i["id"] for i in kept.get("ideas", [])} - self.done_by_hand(project, intent_id)
        by_words = {plain(words): line for line, _, words in ways_here(project, intent_id)} if kept.get("ideas") else {}
        way_of = {i["id"]: by_words[plain(i["answer"])] for i in kept.get("ideas", []) if plain(i["answer"]) in by_words}      # an earlier version kept a way they chose as an idea of its own
        mine = list(dict.fromkeys(i for c in (kept.get("choice") or {}).get("chosen", []) if (i := way_of.get(c, c)) in rows or i in ideas))
        return mine + [i for i in self.by_hand(project, intent_id) if i not in mine and i not in kept.get("past", {})]

    def by_hand(self, project: Any, intent_id: str) -> List[str]:
        """The lines their owner applied outside of a reply (``esoi apply``)."""
        return [str(r["applied_id"]) for r in project.rows_of(intent_id) if r["applied_id"] not in self.of(intent_id).get("lines", []) and r.get("by") == "person" and not only_an_option(r) and not is_step(r)]

    def done_by_hand(self, project: Any, intent_id: str) -> Set[str]:
        """The ideas that were chosen and that a line applied since does now."""
        kept = self.of(intent_id)
        choice = kept.get("choice") or {}
        since = [i for i in self.by_hand(project, intent_id) if i not in choice.get("by_hand", [])]
        return {i["id"] for i in kept.get("ideas", []) if since and choice.get("rests") is not None and i["id"] in choice.get("chosen", [])}

    def reopened(self, project: Any, intent_id: str, record: Any) -> str:
        """Why the options are open again after a choice, in one line; empty while the choice holds or none was made."""
        kept = self.of(intent_id)
        choice = kept.get("choice") or {}
        if kept.get("again"):
            return str(kept["again"])
        if not self.chosen(project, intent_id) or not choice:
            return ""
        if why := self.gone(project, intent_id, record, choice.get("rests") or {}):
            return f"Your choice from {day(choice['when'])} no longer holds: {why}."
        done = reached(project, choice.get("chosen", []))
        return f'"{fields.capital(done)}" is reached, so what comes next is open.' if done and done not in choice.get("reached", []) else ""

    def holds(self, project: Any, intent_id: str, record: Any) -> bool:
        return bool(self.chosen(project, intent_id)) and not self.reopened(project, intent_id, record)

    def choose(self, intent_id: str, idents: Sequence[str], how: str, on: Sequence[str], more: Mapping[str, Any]) -> None:
        """``how``: ``chosen`` among the options, or ``said``: they plainly said what they will do, so another option is only mentioned. ``reasons`` in ``more`` wait here until they are written with their lines."""
        kept = self.all[intent_id]
        kept.pop("again", None)
        for ident in idents:
            kept.setdefault("past", {}).pop(ident, None)
        if kept.get("gathered"):
            kept["gathered"]["used"] = True      # when the choice opens again, what else there is is looked for anew
        waiting = {i: r for i, r in ((kept.get("choice") or {}).get("reasons") or {}).items() if i in idents}
        kept["choice"] = {"chosen": list(idents), "how": how, "when": today(), "on": list(on), "rests": None, **more, "reasons": {**waiting, **more.get("reasons", {})}}

    def reason_of(self, intent_id: str, ident: str, chosen: Sequence[str], options: Sequence[Option]) -> str:
        """Why ``ident`` was chosen, from the comparison it was chosen by: why it comes first, and what would have made the strongest others come first. When it didn't come first, that is said. Empty when
        it was compared with nothing: a reason is never made up."""
        kept = self.of(intent_id)
        order, notes, answers = (kept.get("comparison") or {}).get("order", []), kept.get("notes", {}), {o.ident: o.answer for o in options if not o.before}
        others = [i for i in order if i in answers and i not in chosen]
        if ident not in order or not others:
            return sentence(notes.get(ident, {}).get("why", "")) if ident in order else ""
        if order.index(others[0]) < order.index(ident):
            why = notes.get(others[0], {}).get("why", "")
            return f'It was chosen instead of "{fields.capital(answers[others[0]])}", which came before it when they were compared' + (f": {sentence(why)}" if why else ".")
        why = notes.get(ident, {}).get("why", "")
        strongest = [f'"{fields.capital(answers[i])}"' + (f" (comes first if: {first.rstrip('.')})" if (first := notes.get(i, {}).get("first_if", "")) else "") for i in others[:STRONGEST]]
        return f"{sentence(why)} It was chosen instead of {' and '.join(strongest)}." if why else ""

    def settle(self, project: Any, intent_id: str, record: Any) -> None:
        """What the choice, the comparison and the gathering rest on, once everything of the same reply is written."""
        kept = self.of(intent_id)
        choice, everything = kept.get("choice"), texts(project, intent_id, record)
        general = [k for k, _ in everything.items() if k.split("|")[1] in ("description", "state_description")]
        rows = {str(r["applied_id"]): r for r in project.rows_of(intent_id)}
        if choice and choice.get("rests") is None:
            serves = [i for c in choice["chosen"] if c in rows for column in ("serves_problem_ids", "serves_ideal_ids") for i in str(rows[c].get(column) or "").split(";") if i.strip()]
            named = [k for k in general if k.split("|")[0] in serves] or general
            choice["rests"] = self.rests(project, intent_id, record, [*named, *(k for o in choice.get("on", []) for k in everything if o in (k, k.split("|")[0]) or plain(o) == plain(everything[k][0]))])
            choice["by_hand"] = self.by_hand(project, intent_id)
            choice["known"] = [o.ident for o in self.options(project, intent_id, record)]
            done = reached(project, choice["chosen"])
            choice["reached"] = [done] if done else []
        for output in ("gathered", "comparison"):
            if kept.get(output) and kept[output].get("rests") is None:
                kept[output]["rests"] = self.rests(project, intent_id, record, general)
        self.refresh(project, intent_id, record)
        self.mark(project, intent_id, record)

    def mark(self, project: Any, intent_id: str, record: Any) -> None:
        """Each line says itself whether it is only an option, so that it is in every copy of the project."""
        from esoi.structure.intent_registry import rowedit
        back, choice = held_back(project, intent_id, record), self.of(intent_id).get("choice") or {}
        among = choice.get("chosen", []) if choice.get("how") == "chosen" and len(choice.get("known") or []) > 1 else []
        for r in project.rows_of(intent_id):
            before = self.of(intent_id).get("past", {}).get(str(r["applied_id"]), {})
            state = (CHOSEN if among and r["applied_id"] in among else "") if r["applied_id"] not in back else f"{RULED_OUT}{before['why']}" if before.get("verdict") == WRONG else OPTION
            if state != (r.get(STATE) or ""):
                rowedit.edit_row(project.folder(intent_id), "applied_solutions.csv", "applied_id", r["applied_id"], {STATE: state})

    def reopen(self, intent_id: str, idents: Sequence[str], verdict: str, why: str, words: Mapping[str, str]) -> None:
        """The choice was wrong, is reached, or its owner wants to choose again: the options are open and gathered again. What was chosen is kept with what became of it."""
        kept = self.all[intent_id]
        said = " and ".join(f'"{fields.capital(words.get(i, i))}"' for i in idents)
        kept["again"] = {WRONG: f"You said that {said} was the wrong choice: {why}" if said else f"You want to choose again: {why}", REACHED: f"{said or 'What you chose'} is reached: {why}", AGAIN: "You want to choose again" + (f": {why}" if why else "")}[verdict].rstrip(".") + "."
        if verdict != AGAIN:
            kept.setdefault("past", {}).update({i: {"verdict": verdict, "why": why, "when": today()} for i in idents})
        kept.pop("gathered", None)
        if earlier := kept.get("comparison"):      # how the others compare is still worth showing; whether it still says enough is looked at again
            earlier.update({"looked_at": [], "order": [i for i in earlier["order"] if i not in idents or verdict == AGAIN], "before": True})
        (kept.get("choice") or {}).update({"chosen": []})

    # -- the comparison

    def compare(self, intent_id: str, found: Sequence[Mapping[str, Any]], looked_at: Sequence[str], by: str) -> None:
        """``found``: the options compared, the best first, each with ``ident`` and its reason. They take their places among those compared before."""
        kept = self.all[intent_id]
        order = [f["ident"] for f in found]
        earlier = (kept.get("comparison") or {}).get("order", [])
        kept["comparison"] = {"order": order + [i for i in earlier if i not in order], "looked_at": list(looked_at), "by": by, "when": today(), "rests": None}
        notes = kept.setdefault("notes", {})
        notes.update({f["ident"]: {**{k: v for k, v in notes.get(f["ident"], {}).items() if k == "said"}, **{k: in_words(f.get(k)) for k in ("why", "first_if") if in_words(f.get(k))}} for f in found})
        if (kept.get("gathered") or {"used": True}).get("used"):      # whoever compares has looked at what there is
            kept["gathered"] = {"when": today(), "by": by, "rests": None}

    def not_looked_at(self, intent_id: str, options: Sequence[Option]) -> List[Option]:
        looked = (self.of(intent_id).get("comparison") or {}).get("looked_at", [])
        return [o for o in options if o.ident not in looked and not o.before]

    def better(self, project: Any, intent_id: str, record: Any) -> List[Option]:
        """The options that were compared since the choice and come before everything that was chosen."""
        kept, chosen = self.of(intent_id), self.chosen(project, intent_id)
        order, known = (kept.get("comparison") or {}).get("order", []), (kept.get("choice") or {}).get("known", [])
        if not chosen or chosen[0] not in order:
            return []
        first = min(order.index(c) for c in chosen if c in order)
        said = (kept.get("choice") or {}).get("how") != "chosen"
        return [o for o in self.options(project, intent_id, record) if o.ident in order[:first] and not o.before and (said or o.ident not in known) and o.ident not in kept.get("mentioned", [])]


def theirs(row: Mapping[str, Any], column: str) -> bool:
    """Whether a text of a row is in the own words of whoever it is for."""
    from esoi.structure.intent_registry.specs import HUMAN_COLUMN
    from esoi.structure.intent_registry.tables import ids
    return column in ids(str(row.get(HUMAN_COLUMN) or ""))


def sentence(text: str) -> str:
    """A text as a sentence of its own."""
    text = fields.capital(" ".join(text.split()))
    return text if not text or text[-1] in ".!?" else f"{text}."


def digest(text: str) -> str:
    from esoi.runtime.reuse_outputs import reuse
    return reuse.digest(plain(text))


def texts(project: Any, intent_id: str, record: Any) -> Dict[str, Tuple[str, bool]]:
    """``{id|field: (the text, whether the owner has seen it)}`` of everything held for the intent that something can rest on."""
    from esoi.structure.library_adoption import answers_in_project as held
    return {f"{i['id']}|{i['field']}": (i["answer"], i["seen"]) for i in held.understood(project, intent_id, record, every=True)}


def reached(project: Any, idents: Sequence[str]) -> str:
    """The first chosen line whose solution has milestones here and all of them are met."""
    from esoi.structure.intent_registry import milestones
    from esoi.structure.intent_registry.tables import inherited
    rows = {str(r["applied_id"]): r for r in project.loaded.applied}
    for ident in idents:
        origin = parse_origin(str((rows.get(ident) or {}).get("origin") or ""))
        own = project.by_id(replace(origin, owner="")) if origin is not None and origin.kind == "intent" else None
        found = milestones.of_row(own)[0] if own is not None and "milestones" not in inherited(own) else []
        if found and all(m.met or m.archived for m in found):
            return in_words(rows[ident].get("application_answer")) or str(own.get("name") or ident)
    return ""


def planned(config: Any, project: Any, intent_id: str) -> List[Option]:
    """The intent's own solutions, in the order ``next_focus`` gives them. Whether a line applies one is the caller's to leave out."""
    from esoi.optimization.keep_metric_record import next_focus
    from esoi.understanding.solution_consideration.knowledge import archived_ids
    gone = archived_ids(config)
    own = {r["solution_id"]: r for r in project.loaded.every_solution() if r.get("intent_id") == intent_id and not (r.get("adopts") or "").strip() and r["solution_id"] not in gone}
    if not own:
        return []
    order = [c.solution_id for c in next_focus.next_focus(next_focus.of_project(config, intent_id)).candidates if c.solution_id in own and not c.set_aside]
    return [Option(i, in_words(own[i].get("name")) or i, "planned", fields.exact("solution", "name", i), STATED, line={"solution": f"@intent:{intent_id}/{i}"}) for i in dict.fromkeys(order)]


def plainly(certainty: str) -> bool:
    """Whether somebody who said this plainly said what they will do."""
    try:
        level = certainty_number(certainty)
    except ValueError:
        return False
    return level is None or level >= SURE


def ways_here(project: Any, intent_id: str) -> List[Tuple[str, str, str]]:
    """``(line, way, its words)`` of every way to do one of the lines of an intent."""
    from esoi.structure.library_adoption import answers_in_project as held
    return [(str(one.row["applied_id"]), key, words) for one in held.readable(project, intent_id) if (own := held.own_solution(project, one)) for key, words in held.ways_of(project, own["solution_id"])] if intent_id in project.intents else []


def ruled_out_here(project: Any, intent_id: str) -> List[Tuple[str, str, str, str]]:
    """``(line, solution, way, its words)`` of every way of an intent's lines that was ruled out."""
    from esoi.optimization.leaderboard import ways_side_by_side
    from esoi.structure.intent_registry.specs import retired_ways
    from esoi.structure.library_adoption import answers_in_project as held
    found = [(str(one.row["applied_id"]), own["solution_id"]) for one in held.readable(project, intent_id) if (own := held.own_solution(project, one))] if intent_id in project.intents else []
    return [(line, solution, way, words) for line, solution in found for way, words in ways_side_by_side.titles(project.loaded, solution).items() if way in retired_ways(project.loaded.implementations, solution)]


def every_way_here(project: Any, line: str) -> List[str]:
    """The ways to do a line in the order that ``esoi answer --options LINE`` numbers them, those that were ruled out too."""
    from esoi.optimization.leaderboard import ways_side_by_side
    from esoi.structure.library_adoption import answers_in_project as held
    row = next((r for r in project.loaded.applied if str(r.get("applied_id")) == line), None)
    one = next((a for a in held.readable(project, str(row["intent_id"])) if str(a.row["applied_id"]) == line), None) if row else None
    own = held.own_solution(project, one) if one else None
    return list(ways_side_by_side.titles(project.loaded, own["solution_id"])) if own else []


def held_back(project: Any, intent_id: str, record: Any) -> Set[str]:
    """The lines nothing is asked about and nobody carries out: options that weren't chosen. None for an intent whose options are not kept here."""
    choosing = record.choosing
    if not choosing.known(intent_id, project):
        return set()
    lines = [str(r["applied_id"]) for r in project.rows_of(intent_id) if not is_step(r)]
    chosen = choosing.chosen(project, intent_id)
    if not chosen and len(lines) == 1 and not choosing.of(intent_id).get("ideas") and not choosing.of(intent_id).get("again"):      # one option only
        return set()
    return set(lines) - set(chosen)


def as_items(options: Sequence[Option], chosen: Sequence[str], order: Sequence[str]) -> List[Dict[str, Any]]:
    """The options as data: each with its number, its id, the field it fills and what is known of how it compares."""
    return [fields.item("Option", o.answer, o.place, o.ident if o.kind == "line" else "", o.origin, o.words, o.certainty, id=o.ident, number=n, kind=o.kind, chosen=o.ident in chosen, compared=o.ident in order, why=o.note.get("said") or o.note.get("why", ""), first_if=o.note.get("first_if", ""), reason_field=fields.exact("applied_solution", "reason", o.ident),
                        **({"why_in_own_words": True} if o.note.get("said") else {}), **({"answer_reason": o.answer_reason} if o.answer_reason else {}),
                        **({"before": o.before} if o.before else {})) for n, o in enumerate(options, 1)]


__all__ = ["AGAIN", "Choosing", "Doer", "Option", "PACKAGE", "REACHED", "STEPS", "STEP_OF", "VERDICTS", "WRONG", "as_items", "day", "doer", "held_back", "is_step", "plainly", "reached", "today"]
