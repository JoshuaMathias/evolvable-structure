"""What is next: every solution that could be applied now for someone's intents, found and put in one order. Rules only; no model, no file and no product is needed.

The caller states what it holds as plain data (``Situation``): the intents in their owner's own order, their solutions with what was answered and which milestones are met, and the work planned.
From that this module finds the next priority, every candidate, and the order. ``of_project`` states the same from a project's own specifications, so nothing outside this library is needed.

What comes next is always one solution to apply (a ``Candidate``):

* ``do``          the unmet work of the current shortest period toward the next priority: carry on.
* ``answer``, ``confirm``, ``revisit``   a solution in use that waits on its owner: a value never given, a draft nobody confirmed, an answer that has aged or lost what it stood on. Everything one
  solution waits on is one candidate.
* ``look_back``   whether a milestone that should show by now was reached.
* ``take_on``     a solution of a containing intent that nothing carries out yet.
* ``specify``     something the specification lacks (``lack``), with the solution of this library that supplies it (``applies``).

Priority is hierarchical (``branches``): from the highest containing solution down, at each level the branch whose next milestone date is soonest comes first. An intent's next date is that of its
earliest unmet milestone or planned work of milestone size. The owner's order only settles ties, and an undated branch comes after a dated one. Where the actor's schedule gives the present
moment to a scope (``schedule``), what lies in that scope comes first. The next priority (``next_priority``) is the earliest of the first branch that has one.

The order (``in_order``), one rule after the other:

1. ``needed``: how much the next priority needs it. Doing the work comes before specifying it, and one line for everything at the priority's level (``outline``) comes before detail for any of it.
2. ``step``: the order in which this framework is applied (the numbered steps), among things needed alike: what is built on comes before what is built on it.
3. ``certainty``: the least settled first, among things of the same step; nothing held is the least settled.

What the three leave equal is settled by effort, then by the order given. ``tied`` says when the rules alone do not decide, which is where a judge may. ``may_interrupt`` says what may ask for attention
unasked. Whether it is worth the interruption to this person is a judgement, and is not made here."""
from __future__ import annotations

import dataclasses
import datetime
import json
import types
import typing
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from esoi.terminal_text import failure
from esoi.optimization.keep_metric_record.next_milestone import SPECIFICATION_TYPES, order as by_target
from esoi.optimization.keep_metric_record.schedule import Block, block_now
from esoi.structure.library_adoption.applied import use_record_of
from esoi.structure.library_adoption.apply_to_intent import KEEP, apply_to_intent

REVISIT_AFTER_DAYS = 30      # an owner's own answer is not questioned sooner
OLD_AFTER_DAYS = 90          # past this it is asked about whatever it says
LOOK_BACK_AFTER_DAYS = 14    # nor is a milestone asked about before it had two weeks
DRAFT, UNSURE = 0.25, 0.25   # certainty of a draft its owner never confirmed, and the most an owner's unsure answer has

DO, ANSWER, CONFIRM, REVISIT, LOOK_BACK, TAKE_ON, SPECIFY = "do", "answer", "confirm", "revisit", "look_back", "take_on", "specify"
OWNER_ASKED = (ANSWER, CONFIRM, REVISIT)
DOING, HOLDS_UP, SERVES_NEXT, SAME_INTENT, ELSEWHERE = "doing", "holds_up", "serves_next", "same_intent", "elsewhere"
NEEDED = (DOING, HOLDS_UP, SERVES_NEXT, SAME_INTENT, ELSEWHERE)

#: The numbered steps of applying the framework (``steps.md`` of the skill, packaged in ``esoi/data/skill``; a test compares the names).
STEPS: Dict[int, str] = {1: "State the purpose", 5: "Write the problems, from what happened.", 6: "Gather what is already known, and what already exists.", 8: "Write the ideals",
                         11: "Write the solutions.", 13: "Write the metrics.", 16: "Write the implementations, with alternatives.", 17: "Build what is needed.", 21: "Check the ideals in the real world."}
PRIORITY_STANDS, APPLYING, LOOKING_BACK = 1, 11, 21      # looking back at the next priority itself is the first step: if it was reached, the rest is ordered for something else


@dataclass(frozen=True)
class Lack:
    """One kind of gap in a specification: the step it belongs to, the solution of this library that fills it, and the minutes it takes its owner."""
    step: int
    applies: str
    effort: float = 2.0


LACKS: Dict[str, Lack] = {
    "problems": Lack(5, "brainstorm-specifications"), "ideals": Lack(8, "brainstorm-specifications"), "solutions": Lack(11, "brainstorm-specifications"),
    "outline": Lack(5, "specification-writing", 1.0),                  # one with only a name, or a problem nothing serves: the whole level is said in one line each before anything is detailed
    "library": Lack(6, "library-adoption", 1.0),                       # a specification that already exists fits the intent
    "ending": Lack(11, "specification-writing", 1.0),                  # a result already written could be the solution's last milestone
    "last_milestone": Lack(11, "specification-writing"),
    "purpose": Lack(11, "ownership-map", 1.0),                         # work that serves no solution
    "metric": Lack(13, "provide-measuring-solutions"),
    "implementation": Lack(16, "alternative-exploration"),             # an ideal that nothing carried out serves
    "placing": Lack(16, "ownership-map"),                              # what is carried out already belongs under no solution
    "grouping": Lack(17, "plan-toward-a-milestone-in-periods", 1.0),   # work that belongs under a longer period's
    "plan": Lack(17, "plan-toward-a-milestone-in-periods", 3.0),       # nothing planned beneath a milestone
}


# ---- what the caller states ------------------------------------------------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Held:
    """What is held for one input of a solution in use. ``at`` is the moment it was given (ISO)."""
    text: str = ""
    by_owner: bool = False
    certainty: Optional[float] = None
    at: str = ""
    label: str = ""                    # where a draft came from, for the owner to read


@dataclass(frozen=True)
class Input:
    """One parameter, input or the application question of a solution in use. ``leads``: it is the application question, whose answer stands for the parameters, so it is not asked over settings that
    were given one by one, and confirming it is enough for the drafts of the rest. ``is_input``: it is an input, which the application question never asks about, so it is asked and confirmed by
    itself. ``left_open``: its owner put it off, so it is asked whatever is held."""
    name: str
    question: str = ""
    held: Optional[Held] = None
    left_open: bool = False
    leads: bool = False
    required: bool = True
    is_input: bool = False


@dataclass(frozen=True)
class Reach:
    """One milestone. ``measured``: recorded values decide whether it was reached, so nobody is asked. ``looked_at``: when its owner was last asked, else when it was written."""
    key: str
    sentence: str = ""
    target: str = ""
    met: str = ""
    measured: bool = False
    looked_at: str = ""


@dataclass(frozen=True)
class SolutionInUse:
    solution_id: str
    name: str = ""
    question: str = ""
    inputs: Tuple[Input, ...] = ()     # what it waits on or holds, the leading one first
    milestones: Tuple[Reach, ...] = ()
    builds_on: Tuple[str, ...] = ()    # solutions whose answers this one uses
    specified_here: bool = True        # False for one adopted from elsewhere: its metric and last milestone are not this intent's to write
    has_metric: bool = False
    has_last_milestone: bool = False
    carried_out: bool = False          # something other than planned work carries it out
    operator: str = ""                 # who normally carries it out, as its specification writes it: "name (type)"


@dataclass(frozen=True)
class Work:
    """A piece of planned work, from ``start`` to ``end`` (days). ``milestone_size``: long enough to be a priority of its own."""
    work_id: str
    name: str = ""
    start: str = ""
    end: str = ""
    solution_id: str = ""
    under: str = ""
    milestone_size: bool = False
    done: bool = False


@dataclass(frozen=True)
class Match:
    """Something a judge or a rule of the caller already found: a gap of kind ``lack`` (``library``, ``ending``, ``purpose`` or ``grouping``) with a proposal for it."""
    lack: str
    about: Tuple[str, ...] = ()
    solution_id: str = ""
    name: str = ""


@dataclass(frozen=True)
class IntentHeld:
    intent_id: str
    name: str = ""
    lacking: Tuple[str, ...] = ()      # the specification types it has none of (``problems``, ``ideals``, ``solutions``)
    outline: Tuple[str, ...] = ()      # ids of its specifications without their one-liner, and of problems no ideal or solution serves
    solutions: Tuple[SolutionInUse, ...] = ()
    work: Tuple[Work, ...] = ()
    unserved_ideals: Tuple[str, ...] = ()
    unplaced: Tuple[str, ...] = ()     # what is carried out but belongs under no solution
    matches: Tuple[Match, ...] = ()
    settled: bool = True               # False while it is so new that nobody should be asked about its gaps
    under: Tuple[Reach, ...] = ()      # the solutions that contain it, highest first: ``key`` names the solution, ``target`` is its next milestone's date


@dataclass(frozen=True)
class Situation:
    """Everything the order is made from. ``offers``: the solutions of the containing intent that nothing carries out, in their listed order. ``work_due``: whether work is left to do now, when the
    caller knows more than ``work`` says. ``kinds``: only candidates of these kinds are wanted, for a caller that can show no other (all when empty); the order is the one they have among all.
    ``set_aside``: ids of the candidates their owner put aside for good, which stay in the list, marked, and are never asked about."""
    intents: Tuple[IntentHeld, ...] = ()
    offers: Tuple[SolutionInUse, ...] = ()
    now: str = ""
    work_due: Optional[bool] = None
    kinds: Tuple[str, ...] = ()
    set_aside: Tuple[str, ...] = ()
    schedule: Tuple[Block, ...] = ()   # the actor's own blocks of time, each given to an intent or a containing solution
    actor: str = ""                    # who is asking what is next; schedules differ between them


def built(kind: Any, value: Any) -> Any:
    """``value`` (plain JSON data) as the type ``kind`` names: a dataclass above, a tuple of one, an optional one or a plain value. A key no field has is an error, never ignored."""
    origin = typing.get_origin(kind)
    if origin in (typing.Union, types.UnionType):
        return None if value is None else built(next(a for a in typing.get_args(kind) if a is not type(None)), value)
    if origin is tuple:
        return tuple(built(typing.get_args(kind)[0], v) for v in value or ())
    if dataclasses.is_dataclass(kind) and isinstance(value, Mapping):
        hints = typing.get_type_hints(kind)
        unknown = set(value) - set(hints)
        if unknown:
            raise ValueError(f"{kind.__name__} has no {', '.join(sorted(unknown))}")
        return kind(**{k: built(hints[k], v) for k, v in value.items()})
    return value


def situation(value: Any) -> Situation:
    """A ``Situation`` from itself or from the same thing as nested dictionaries and lists."""
    return value if isinstance(value, Situation) else built(Situation, value)


# ---- time ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def moment(text: Any) -> Optional[datetime.datetime]:
    try:
        found = datetime.datetime.fromisoformat(str(text or "").replace("Z", "+00:00"))
    except ValueError:
        return None
    return found if found.tzinfo else found.replace(tzinfo=datetime.timezone.utc)


def now_of(held: Situation) -> datetime.datetime:
    return moment(held.now) or datetime.datetime.now(datetime.timezone.utc)


def days_since(text: str, now: datetime.datetime) -> float:
    """Days from ``text`` to ``now``; none for a moment that is missing or ahead."""
    then = moment(text)
    return max((now - then).total_seconds() / 86400.0, 0.0) if then else 0.0


def is_over(day: str, now: datetime.datetime) -> bool:
    return bool(day) and day[:10] < now.date().isoformat()


# ---- the next priority ---------------------------------------------------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Priority:
    """What the owner is working toward first. ``solution_id`` is empty when nothing says which solution serves it."""
    intent_id: str
    text: str
    by: str = ""
    solution_id: str = ""
    milestone: str = ""
    work_id: str = ""


def next_unmet(solution: SolutionInUse) -> Optional[Reach]:
    """A solution's milestones are its priorities in order, so the next is the first not met."""
    return next((m for m in solution.milestones if not m.met), None)


def aims(intent: IntentHeld, now: datetime.datetime) -> List[Dict[str, Any]]:
    """What the intent is working toward, the earliest target first."""
    found = [{"target": m.target, "priority": Priority(intent.intent_id, m.sentence, m.target, s.solution_id, milestone=m.key)} for s in intent.solutions if (m := next_unmet(s))]
    found += [{"target": w.end, "priority": Priority(intent.intent_id, w.name, w.end, w.solution_id, work_id=w.work_id)}
              for w in intent.work if w.milestone_size and not w.done and not is_over(w.end, now)]
    return by_target(found)


def branches(held: Situation) -> List[IntentHeld]:
    """The intents in the order of priority: level by level from the top, the soonest next date first, the owner's order where dates are equal or missing. A scope the actor's schedule
    gives the present moment to comes before everything outside it."""
    now = now_of(held)
    block = block_now(held.schedule, now, held.actor)

    def level(target: str, key: str = "") -> Tuple[str, str]:
        return (target[:10] if target else "9999", key)

    def place_of(one: Tuple[int, IntentHeld]) -> Tuple[Any, ...]:
        number, intent = one
        own = aims(intent, now)
        outside = bool(block) and block.scope not in (intent.intent_id, *(r.key for r in intent.under))
        return outside, (*(level(r.target, r.key) for r in intent.under), level(own[0]["target"] if own else "")), number

    return [intent for _, intent in sorted(enumerate(held.intents), key=place_of)]


def next_priority(held: Situation) -> Optional[Priority]:
    now = now_of(held)
    return next((found[0]["priority"] for intent in branches(held) if (found := aims(intent, now))), None)


def offered(held: Situation) -> List[Tuple[SolutionInUse, Optional[Reach]]]:
    """The solutions to take on, each with its next milestone: those with one first, the earliest target before the rest, then those with none, each group as listed."""
    rows = [{"target": m.target if m else "", "row": (s, m)} for s in held.offers for m in [next_unmet(s)]]
    return [r["row"] for r in by_target([r for r in rows if r["row"][1]]) + [r for r in rows if not r["row"][1]]]


# ---- candidates ----------------------------------------------------------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Candidate:
    candidate_id: str
    kind: str
    intent_id: str
    solution_id: str = ""              # the solution it is about
    applies: str = ""                  # the solution applied: the same one, or one of this library
    lack: str = ""
    waits_on: Tuple[str, ...] = ()     # names of the inputs that wait, the leading one first
    milestone: str = ""
    about: Tuple[str, ...] = ()        # what else it concerns: work, ideals, a match's own ids
    needed: str = SAME_INTENT
    step: int = APPLYING
    certainty: Optional[float] = None  # how settled what is held now is; None when nothing is
    age_days: float = 0.0
    changed: bool = False              # what it stood on has changed since
    unblocks: Tuple[str, ...] = ()     # the milestones that rest on it
    rank: int = 0                      # the place of its intent in the owner's order
    effort: float = 1.0
    matched: Optional[Match] = None
    asks_unprompted: bool = True       # False while its intent is too new to be asked about
    set_aside: bool = False            # its owner put it aside for good
    operator: str = ""                 # who normally carries out the solution applied, where that is said


def gap_of(item: Input, solution: SolutionInUse, now: datetime.datetime) -> Optional[Dict[str, Any]]:
    """The kind of gap an input is, with how settled what is held is, or None when it is no question now."""
    held = item.held
    others = [i for i in solution.inputs if i is not item and not i.is_input]
    if held is None or not held.text.strip():
        if not item.left_open and (not item.required or (item.leads and any(i.left_open or (i.held and i.held.text.strip()) for i in others))):
            return None
        return {"kind": ANSWER, "certainty": None, "age_days": 0.0, "changed": False}
    if not item.leads and not item.left_open and not (item.is_input and not held.by_owner):
        return None
    age = days_since(held.at, now)
    changed = any(m.met and held.at and moment(m.met) and moment(held.at) and moment(m.met) > moment(held.at) for m in solution.milestones)      # reached since: the answer describes an earlier stage
    if item.left_open or not held.by_owner:
        return {"kind": CONFIRM, "certainty": DRAFT, "age_days": age, "changed": changed}
    sure = held.certainty if held.certainty is not None else 0.0
    if age < REVISIT_AFTER_DAYS or not (changed or sure <= UNSURE or age >= OLD_AFTER_DAYS):
        return None
    return {"kind": REVISIT, "certainty": sure, "age_days": age, "changed": changed}


def waiting(intent: IntentHeld, solution: SolutionInUse, now: datetime.datetime) -> List[Candidate]:
    """Everything a solution in use waits on from its owner, as one candidate. Its kind is that of the leading input that waits; the least settled of them says how settled it is."""
    gaps = [(item, gap) for item in solution.inputs if (gap := gap_of(item, solution, now))]
    if not gaps:
        return []
    own = [m.key for m in solution.milestones if not m.met]
    rests = own or max(([m.key for m in s.milestones if not m.met] for s in intent.solutions), key=len, default=[])      # one adopted from elsewhere serves the intent's milestones
    lead = gaps[0][1]
    unsettled = [g["certainty"] for _, g in gaps]
    return [Candidate(f"use:{intent.intent_id}:{solution.solution_id}", lead["kind"], intent.intent_id, solution.solution_id, solution.solution_id, waits_on=tuple(i.name for i, _ in gaps),
                      certainty=None if None in unsettled else min(unsettled), age_days=lead["age_days"], changed=lead["changed"], unblocks=tuple(rests),
                      effort=sum(1.0 if g["kind"] == ANSWER else 0.5 for _, g in gaps))]


def look_back(intent: IntentHeld, solution: SolutionInUse, now: datetime.datetime) -> List[Candidate]:
    """The solution's next milestone, when nobody records values that decide it and it had its two weeks, or its target passed since anyone was asked."""
    found = next_unmet(solution)
    if found is None or found.measured:
        return []
    age = days_since(found.looked_at, now)
    target_passed = is_over(found.target, now) and (found.looked_at or "")[:10] <= found.target[:10]
    if age < LOOK_BACK_AFTER_DAYS and not target_passed:
        return []
    return [Candidate(f"look_back:{intent.intent_id}:{solution.solution_id}:{found.key}", LOOK_BACK, intent.intent_id, solution.solution_id, "keep-metric-record", milestone=found.key,
                      step=LOOKING_BACK, certainty=0.5, age_days=age, unblocks=tuple(m.key for m in solution.milestones if not m.met and m.key != found.key), effort=0.5)]


def lacking(intent: IntentHeld, now: datetime.datetime) -> List[Candidate]:
    """What the intent's specification lacks. Only the first missing type is named: the next is found once it is there. A gap that has a proposal is offered with it, once."""
    out: List[Candidate] = []

    def add(lack: str, about: Sequence[str] = (), solution_id: str = "", matched: Optional[Match] = None, milestone: str = "") -> None:
        kind = LACKS[lack]
        out.append(Candidate(":".join(["specify", lack, intent.intent_id, solution_id or "-", *([min(about)] if about else [milestone] if milestone else [])]), SPECIFY, intent.intent_id, solution_id,
                             kind.applies, lack, milestone=milestone, about=tuple(about), step=kind.step, effort=kind.effort, matched=matched, certainty=DRAFT if matched else None,
                             asks_unprompted=intent.settled))
    missing = next((t for t, _ in SPECIFICATION_TYPES if t in intent.lacking), "")
    if missing:
        add(missing)
    elif intent.outline:
        add("outline", intent.outline)
    for match in intent.matches:
        if match.lack not in LACKS:
            raise ValueError(f"a match is for one of {', '.join(LACKS)}, not {match.lack!r}")
        add(match.lack, match.about, match.solution_id, match)
    ending, placed = {m.solution_id for m in intent.matches if m.lack == "ending"}, {i for m in intent.matches if m.lack == "purpose" for i in m.about}
    children = {w.under for w in intent.work if w.under}
    for s in intent.solutions:
        if s.specified_here and not s.has_metric:
            add("metric", solution_id=s.solution_id)
        elif s.specified_here and not s.has_last_milestone and s.solution_id not in ending:
            add("last_milestone", solution_id=s.solution_id)
        ahead = by_target([{"target": w.end, "work": w} for w in intent.work if w.milestone_size and w.solution_id == s.solution_id and not w.done and not is_over(w.end, now)])
        if ahead and ahead[0]["work"].work_id not in children:
            add("plan", [ahead[0]["work"].work_id], s.solution_id)
        elif not ahead and next_unmet(s) and not s.carried_out and not any(w.solution_id == s.solution_id and not w.done and not is_over(w.end, now) for w in intent.work):
            add("plan", solution_id=s.solution_id, milestone=next_unmet(s).key)
    for w in intent.work:
        if w.milestone_size and not w.solution_id and not w.done and not is_over(w.end, now) and w.work_id not in placed:
            add("purpose", [w.work_id])
    if intent.unserved_ideals:
        add("implementation", intent.unserved_ideals)
    if intent.unplaced:
        add("placing", intent.unplaced)
    return out


def current_work(intent: IntentHeld, now: datetime.datetime) -> List[Work]:
    """The unmet work whose period holds today and is the shortest there is."""
    today = now.date().isoformat()
    open_now = [w for w in intent.work if w.start and w.end and not w.done and w.start[:10] <= today <= w.end[:10]]
    length = {w.work_id: (datetime.date.fromisoformat(w.end[:10]) - datetime.date.fromisoformat(w.start[:10])).days for w in open_now}
    return [w for w in open_now if length[w.work_id] == min(length.values())]


def is_work_due(held: Situation) -> bool:
    now = now_of(held)
    return held.work_due if held.work_due is not None else any(current_work(i, now) for i in held.intents)


def stand(one: Candidate, priority: Optional[Priority], held: Situation) -> Candidate:
    """The candidate with how much the next priority needs it. With no priority anywhere, the first intent's gaps serve what comes next: having one."""
    rank = next((n for n, i in enumerate(branches(held)) if i.intent_id == one.intent_id), len(held.intents))
    if one.kind == DO:
        return dataclasses.replace(one, rank=rank, needed=DOING)
    if priority is None:
        return dataclasses.replace(one, rank=rank, needed=SERVES_NEXT if rank == 0 and one.kind != TAKE_ON else SAME_INTENT if rank == 0 else ELSEWHERE)
    if one.intent_id != priority.intent_id:
        return dataclasses.replace(one, rank=rank, needed=ELSEWHERE)
    mine = bool(priority.solution_id) and one.solution_id == priority.solution_id
    if one.kind == LOOK_BACK and mine and one.milestone == priority.milestone:
        return dataclasses.replace(one, rank=rank, needed=HOLDS_UP, step=PRIORITY_STANDS)
    if one.lack == "outline":       # knowing the whole level can change how the priority itself is specified
        return dataclasses.replace(one, rank=rank, needed=HOLDS_UP)
    on_priority = bool(priority.work_id) and priority.work_id in one.about
    if (one.lack in ("plan", "purpose") and on_priority) or (one.lack == "plan" and mine and one.milestone and one.milestone == priority.milestone):
        return dataclasses.replace(one, rank=rank, needed=HOLDS_UP)
    serving = next((s for i in held.intents if i.intent_id == priority.intent_id for s in i.solutions if s.solution_id == priority.solution_id), None)
    serves = one.kind != TAKE_ON and (mine or (serving is not None and one.solution_id in serving.builds_on))
    return dataclasses.replace(one, rank=rank, needed=SERVES_NEXT if serves else SAME_INTENT)


def standing(found: Iterable[Candidate], priority: Optional[Priority], held: Situation) -> List[Candidate]:
    """Every candidate with its need. Where the next priority waits for a plan, it waits first for what the plan is made from: the answer its solution never had."""
    out = [stand(c, priority, held) for c in found]
    unplanned = {c.solution_id for c in out if c.lack == "plan" and c.needed == HOLDS_UP}
    return [dataclasses.replace(c, needed=HOLDS_UP) if c.kind == ANSWER and c.needed == SERVES_NEXT and c.solution_id in unplanned else c for c in out]


def place(one: Candidate) -> Tuple[int, int, int, float]:
    """Where the rules put it. The owner's order of intents counts once a candidate is of no use to the next priority's own intent."""
    return NEEDED.index(one.needed), one.rank if one.needed in (DOING, ELSEWHERE) else 0, one.step, -1.0 if one.certainty is None else one.certainty


def in_order(found: Iterable[Candidate]) -> List[Candidate]:
    return sorted(found, key=lambda c: (*place(c), c.effort))


def tied(ordered: Sequence[Candidate]) -> List[Candidate]:
    """The candidates the rules put in the same place as the first: more than one means they do not decide between these."""
    return [c for c in ordered if place(c) == place(ordered[0])] if ordered else []


def may_interrupt(one: Candidate, work_due: bool) -> bool:
    """What may ask for its owner's attention unasked. Doing comes before specifying: a gap in a specification may only when the next priority cannot go on without it, or when it serves that priority and
    no work is left to do now. Work to carry on is never an interruption: its owner planned it."""
    if one.kind == DO or one.set_aside or not one.asks_unprompted:
        return False
    return one.kind != SPECIFY or one.needed == HOLDS_UP or (one.needed == SERVES_NEXT and not work_due)


@dataclass(frozen=True)
class NextFocus:
    """The answer: the next priority, every candidate in order, and whether work is left to do now."""
    priority: Optional[Priority] = None
    candidates: Tuple[Candidate, ...] = ()
    work_due: bool = False

    @property
    def interrupting(self) -> List[Candidate]:
        """The candidates that may ask for attention, in order."""
        return [c for c in self.candidates if may_interrupt(c, self.work_due)]


def next_focus(value: Any) -> NextFocus:
    """Everything that could be next for the situation (a ``Situation`` or the same as plain data), in order."""
    held = situation(value)
    now, priority = now_of(held), next_priority(held)
    found: List[Candidate] = []
    for intent in held.intents:
        if priority and intent.intent_id == priority.intent_id:
            found += [Candidate(f"do:{intent.intent_id}:{w.work_id}", DO, intent.intent_id, w.solution_id, w.solution_id, about=(w.work_id,), step=17) for w in current_work(intent, now)]
        for solution in intent.solutions:
            found += waiting(intent, solution, now) + look_back(intent, solution, now)
        found += lacking(intent, now)
    first = next(((s, m) for s, m in offered(held) if m), None)
    if first and held.intents:       # one at a time: the next is offered once this one is taken on or passed over
        found.append(Candidate(f"take_on:{held.intents[0].intent_id}:{first[0].solution_id}", TAKE_ON, held.intents[0].intent_id, first[0].solution_id, first[0].solution_id, milestone=first[1].key, effort=3.0))
    does = {s.solution_id: s.operator for s in (*held.offers, *(s for i in held.intents for s in i.solutions)) if s.operator}
    found = [dataclasses.replace(c, set_aside=c.candidate_id in held.set_aside, operator=does.get(c.applies, "")) for c in found]
    return NextFocus(priority, tuple(c for c in in_order(standing(found, priority, held)) if not held.kinds or c.kind in held.kinds), is_work_due(held))


def in_use(config: Any, loaded: Any, intent_id: str) -> List[SolutionInUse]:
    """The solutions an intent applies, with what is held for the application question (it leads) and for each parameter. An adopted one that nobody applied yet has no answer. Inputs are not here: they
    come from the operator at each use."""
    from esoi.structure.library_adoption.apply_in_project import Project
    if not loaded.applied and not any((r.get("adopts") or "").strip() for r in loaded.every_solution()):
        return []
    project = Project(config, loaded)
    found = project.applications(intent_id)
    applied = {str(a.row["origin"]) for a in found}
    unasked = [r for r in loaded.every_solution() if r.get("intent_id") == intent_id and (r.get("adopts") or "").strip() and r["adopts"].strip() not in applied]
    found += [apply_to_intent(r["adopts"].strip(), intent_id, project.lookup, applied_id=r["solution_id"], **project.context(intent_id)) for r in unasked]
    out = []
    for one in (a for a in found if a.applied.read_through):
        certain = use_record_of(one.row)["certainty"]
        drafted = one.waits_for == KEEP or any(c.draft for c in one.choices if c.held)
        words = one.answer or "; ".join(f"{c.name}: {c.shown()}" for c in one.choices if c.held)
        asked = Input("application_question" if one.question else "parameters", one.question, Held(words, one.wanted and not drafted, certain) if words else None, leads=True, required=bool(one.open))
        rest = [Input(c.name, c.description, Held(c.shown(), not c.draft, certain) if c.held else None, required=c.required) for c in one.choices]
        out.append(SolutionInUse(str(one.row["applied_id"]), one.line, one.question, (asked, *rest), specified_here=False, carried_out=True, operator=one.said("operator")))
    return out


def outline_gaps(loaded: Any, intent_id: str) -> Tuple[str, ...]:
    """The specifications of an intent that its level still lacks a line for: each problem, ideal and solution without its one-liner (the template says which field that is), and each problem that no
    ideal and no solution serves. In the order they are written, each once."""
    from esoi.structure.intent_registry import one_liner
    from esoi.structure.intent_registry.tables import ids
    rows = {t: [r for r in found if r.get("intent_id", "") == intent_id] for t, found in (("problem", loaded.problems), ("ideal", loaded.ideals), ("solution", loaded.every_solution()))}
    unsaid = [r[f"{t}_id"] for t, found in rows.items() for r in found if not one_liner.text(r, t) and not (r.get("adopts") or "").strip()]
    served = {p for r in (*loaded.ideals, *loaded.every_solution()) for p in ids(r.get("problem_ids", ""))} | {r["problem_id"] for r in rows["problem"] if ids(r.get("ideal_ids", ""))}
    return tuple(dict.fromkeys([*unsaid, *(r["problem_id"] for r in rows["problem"] if r["problem_id"] not in served)]))


def of_project(config: Any, intent_id: str = "", now: str = "") -> Situation:
    """The situation a project's own specifications describe: its intents (or one) with their types, solutions, metrics and milestones, and the solutions they
    apply with what their owner answered. Specifications hold no planned work."""
    from esoi.structure.intent_registry import milestones, registry
    from esoi.structure.intent_registry.tables import inherited
    from esoi.structure.library_adoption.inheritance import BEST
    loaded = registry.load(config)
    ids = list(dict.fromkeys(s.get("intent_id", "") for s in (*loaded.every_solution(), *loaded.applied)))
    of = lambda rows, i: [r for r in rows if r.get("intent_id", "") == i]      # noqa: E731
    intents = []
    for i in [x for x in ids if not intent_id or x == intent_id]:
        solutions = []
        for row in of(loaded.every_solution(), i):
            own = "milestones" not in inherited(row)      # those of the solution it specializes are that one's to reach, and offered there
            reaches = tuple(Reach(m.key, m.sentence, m.target, m.met or m.archived, bool(m.metrics)) for m in milestones.of_row(row)[0] if own)
            solutions.append(SolutionInUse(row.get("solution_id", ""), row.get("name", ""), row.get("application_question", ""), milestones=reaches, has_metric=bool(row.get("metric_ids")),
                                           has_last_milestone=bool(reaches) or not own, carried_out=bool(row.get("implementations") or row.get(BEST)), operator=row.get("operator", "")))
        solutions += in_use(config, loaded, i)
        held = {"problems": loaded.problems, "ideals": loaded.ideals, "solutions": solutions}
        intents.append(IntentHeld(i, i, tuple(t for t, _ in SPECIFICATION_TYPES if not (held[t] if t == "solutions" else of(held[t], i))), outline_gaps(loaded, i), tuple(solutions)))
    return Situation(tuple(intents), now=now)


def run_cli(config: Any, intent_id: str = "", as_json: bool = False, say: Any = print) -> int:
    """``esoi next --everything``: the candidates of the project's own specifications, one line each."""
    held = of_project(config, intent_id)
    if intent_id and not held.intents:
        say(failure(f"{intent_id} is not an intent with solutions of its own"))
        return 2
    from esoi.structure.intent_registry import operators
    found = next_focus(held)
    if as_json:
        say(json.dumps(dataclasses.asdict(found), indent=1, ensure_ascii=False))
        return 0
    asked = {(i.intent_id, s.solution_id): s for i in held.intents for s in i.solutions if s.inputs}
    say(f"Next priority: {found.priority.text or found.priority.milestone} ({found.priority.solution_id})" if found.priority else "Next priority: none, no milestone is unmet")
    for c in found.candidates:
        what = f"{c.lack.replace('_', ' ')} missing" if c.kind == SPECIFY else c.kind.replace("_", " ")
        one = asked.get((c.intent_id, c.solution_id)) if c.kind in OWNER_ASKED else None
        if one:      # its owner is asked the application question: their words first, the solution's name behind them
            say(f"- {what}: {one.name}" + (f". {one.question}" if one.question else "") + f" (`esoi apply {c.solution_id} --to {c.intent_id}`; {c.needed.replace('_', ' ')})")
            continue
        say(f"- {what}: {c.solution_id or c.intent_id} (apply {c.applies}; {c.needed.replace('_', ' ')}, step {c.step})" + (f"; normally done by {operators.in_words(c.operator, config.operator_types)}" if c.operator else ""))
    return 0
