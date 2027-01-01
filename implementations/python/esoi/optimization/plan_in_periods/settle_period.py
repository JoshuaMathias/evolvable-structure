"""The interface of Settle what is next in a period: one focus for a stretch of time, what each part of a life or an organization is responsible for in it, and what each shorter stretch inside it is for.

The same for a day's plan and a year's: the level is only a label, and the shorter stretches are given by the caller. Two rules keep a long period light. What is next is always settled at every level, and planning goes ONE level
down and no further, by purpose: what each part of the period is responsible for, before anything in it is specified. The rest is settled when that shorter period begins.

It proposes and never writes. ``prompt`` and ``read`` let the caller use its own model; ``settle`` makes the one call. Everything a model says is checked here: a branch, a part or a source it names must be one it was given."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Any, Dict, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.optimization.provide_measuring_solutions.measuring.leverage.interface import AskModel
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["Branch", "BranchPlan", "Focus", "Level", "Part", "PeriodSettling", "Perspective", "Scope", "Settled", "Source", "next_at_every_level", "prompt", "read", "settle"]

LEAD, STEADY, REST = "lead", "steady", "rest"
ROLES = (LEAD, STEADY, REST)
#: How well a perspective holds here, from what it rests on. A word and not a number: one reading of a few notes carries no more precision than that.
HOLDS = ("strongly", "fairly well", "loosely")
PERSPECTIVES_MOST = 4


@dataclass(frozen=True)
class Branch:
    """One part of what the person holds (a quest, a project, an area). ``about`` says what is known of it."""
    id: str
    name: str
    aim: str = ""
    about: str = ""


@dataclass(frozen=True)
class Source:
    """One thing known: a note, a dated goal, a result. Perspectives cite these, so each can be checked."""
    id: str
    text: str
    kind: str = "note"


@dataclass(frozen=True)
class Part:
    """One shorter stretch inside the period, one level down."""
    id: str
    label: str


@dataclass(frozen=True)
class Scope:
    """Everything one period is settled from. ``said`` is what the person wrote about it themselves."""
    label: str
    today: date
    ends: date
    branches: Tuple[Branch, ...]
    parts: Tuple[Part, ...] = ()
    sources: Tuple[Source, ...] = ()
    said: str = ""
    intends: str = ""


@dataclass(frozen=True)
class Perspective:
    """One way to see what matters most in the period, with what it rests on."""
    view: str
    focus: str
    why: str
    branch_id: str = ""
    rests_on: Tuple[str, ...] = ()
    holds: str = HOLDS[-1]
    against: str = ""


@dataclass(frozen=True)
class Focus:
    text: str
    why: str
    step: str
    by: date
    branch_id: str = ""
    perspective: int = 0


@dataclass(frozen=True)
class BranchPlan:
    """What one branch is responsible for in the period. ``rest`` is an answer like any other: nothing is asked of it until the period is over."""
    branch_id: str
    role: str
    goal: str = ""
    why: str = ""


@dataclass(frozen=True)
class Settled:
    focus: Focus
    perspectives: Tuple[Perspective, ...]
    branches: Tuple[BranchPlan, ...]
    parts: Tuple[Tuple[str, str], ...] = ()
    unsettled: Tuple[str, ...] = ()
    replied: str = ""
    extra: Mapping[str, Any] = field(default_factory=dict)

    def as_dict(self) -> Dict[str, Any]:
        f = self.focus
        return {
            "focus": {"text": f.text, "why": f.why, "step": f.step, "by": f.by.isoformat(), "branch_id": f.branch_id, "perspective": f.perspective},
            "perspectives": [{"view": p.view, "focus": p.focus, "why": p.why, "branch_id": p.branch_id, "rests_on": list(p.rests_on), "holds": p.holds, "against": p.against} for p in self.perspectives],
            "branches": [{"branch_id": b.branch_id, "role": b.role, "goal": b.goal, "why": b.why} for b in self.branches],
            "parts": [{"id": i, "purpose": purpose} for i, purpose in self.parts],
            "unsettled": list(self.unsettled), "replied": self.replied,
        }


def prompt(scope: Scope, before: Optional[Mapping[str, Any]] = None, feedback: str = "", language: str = "") -> str:
    """One prompt for the whole period, so the focus, the branches and the parts are settled against each other."""
    branches = "\n".join(f"[{b.id}] {b.name}" + (f"\n    aim: {b.aim}" if b.aim and b.aim != b.name else "") + (f"\n    known: {b.about}" if b.about else "") for b in scope.branches)
    parts = "\n".join(f"[{p.id}] {p.label}" for p in scope.parts)
    sources = "\n".join(f"[{s.id}] ({s.kind}) {s.text}" for s in scope.sources) or "Nothing is recorded yet."
    again = ""
    if before:
        again = (f"\n\nYOUR LAST DRAFT\n{json.dumps(before, ensure_ascii=False)}\n\nWHAT THE PERSON SAYS TO IT\n{feedback.strip() or 'Draft it again, differently.'}\n"
                 "Change what they ask for and what follows from it. Keep the rest word for word. In replied, say in one sentence what you changed.")
    spoken = f" Write everything in {language}." if language else ""
    part_rules = (
        "3. parts: what each shorter stretch is responsible for, so that together they reach the focus and carry the goals. One purpose each, a phrase of at most 14 words that says what will be true at its end. "
        "No tasks and no lists: what is inside a part is settled when it begins. Leave room where the sources show that life needs it.\n" if scope.parts else "")
    part_shape = ', "parts": [{"id": "", "purpose": ""}]' if scope.parts else ""
    return (
        f"You help one person settle what is next in {scope.label}. Today is {scope.today.isoformat()}; it ends {scope.ends.isoformat()}.\n\n"
        f"WHAT THEY INTEND\n{scope.intends.strip() or 'Not stated beyond the aims below.'}\n\nTHE PARTS OF THEIR LIFE (branches)\n{branches}\n\n"
        + (f"THE SHORTER STRETCHES INSIDE IT (parts)\n{parts}\n\n" if parts else "")
        + f"WHAT IS KNOWN (sources)\n{sources}\n\nWHAT THEY WROTE ABOUT IT\n{scope.said.strip() or 'Nothing yet.'}{again}\n\n"
        "Settle three things.\n"
        f"1. perspectives: two to {PERSPECTIVES_MOST} truly different ways to see what deserves to be first, each leading to its own focus. Take them from unlike places, for example: what would change the most for good; what has a date that will not wait; "
        "what their own notes keep returning to; what has been left alone the longest; what the people close to them need; what someone who would decide the other way would say. Each says in why what this person would gain, "
        "in against the best reason to choose otherwise, and in rests_on the ids of the sources it comes from. A perspective that rests on no source is allowed only when it is honest about that. When they wrote what they want first, one perspective is theirs, taken at its word. "
        "Then focus: the one you recommend, and its first step, small enough to do within two weeks, with a day count. The focus is an outcome they would be glad of at the end, specific to them and never a general phrase.\n"
        "2. branches: every branch once. role is lead for the one that carries the focus, steady for one that keeps going with one goal, rest for one that is left in peace this time (say why that is all right). "
        "goal is one sentence that can be seen to be true or not at the end, in their own terms. Few things lead to much: let what does not need this period rest.\n"
        f"{part_rules}"
        "\nRules. Take every goal of theirs as possible and say nothing that doubts it. Never invent a fact, a number, a date, a person or a feeling: what is not in the sources or their words is not known. "
        "Write to them as you, in plain short sentences, with no dashes used as punctuation, no praise and no advice about planning itself. Write dates as people say them (May 3)."
        f"{spoken}\n\n"
        'Reply with JSON only: {"perspectives": [{"view": "a name of two to five words", "focus": "", "why": "", "against": "", "branch_id": "", "rests_on": ["S1"]}], '
        '"focus": {"perspective": 1, "text": "", "why": "", "step": "", "within_days": 7, "branch_id": ""}, "branches": [{"id": "", "role": "lead|steady|rest", "goal": "", "why": ""}]'
        f'{part_shape}, "replied": ""}}')


def clean(value: Any) -> str:
    return " ".join(str(value or "").replace(" \u2014 ", ", ").replace("\u2014", ", ").replace(" \u2013 ", ", ").split())


def how_it_holds(cited: Sequence[Source]) -> str:
    """From what it rests on: several sources of unlike kinds hold strongly, one kind fairly well, none loosely."""
    kinds = {s.kind for s in cited}
    return HOLDS[0] if len(cited) >= 3 and len(kinds) >= 2 else HOLDS[1] if cited else HOLDS[2]


def read(reply: str, scope: Scope) -> Settled:
    """The reply, with everything it was not given taken out. A branch it forgot is listed in ``unsettled`` and never filled in. ``ValueError`` when it holds no focus."""
    start, end = reply.find("{"), reply.rfind("}")
    try:
        said = json.loads(reply[start:end + 1])
        chosen = said["focus"]
        text = clean(chosen["text"])
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError(f"the reply settles nothing: {reply[:120]!r}") from error
    if not text:
        raise ValueError("the reply names no focus")
    known = {b.id for b in scope.branches}
    held = {s.id: s for s in scope.sources}

    def branch(value: Any) -> str:
        value = str(value or "").strip("[] ")
        return value if value in known else ""

    views: List[Perspective] = []
    places: Dict[int, int] = {}
    for n, row in enumerate(said.get("perspectives") or [], 1):
        if not isinstance(row, Mapping) or not clean(row.get("focus")) or len(views) == PERSPECTIVES_MOST:
            continue
        ids = tuple(dict.fromkeys(i for i in (str(x).strip("[] ") for x in row.get("rests_on") or []) if i in held))
        places[n] = len(views)
        views.append(Perspective(clean(row.get("view")), clean(row.get("focus")), clean(row.get("why")), branch(row.get("branch_id")), ids, how_it_holds([held[i] for i in ids]), clean(row.get("against"))))
    try:
        days = min(14, max(1, int(chosen.get("within_days") or 7)))
        place = places.get(int(chosen.get("perspective") or 1), 0)
    except (TypeError, ValueError):
        days, place = 7, 0
    by = max(scope.today + timedelta(days=1), min(scope.today + timedelta(days=days), scope.ends))
    lead = branch(chosen.get("branch_id")) or (views[place].branch_id if views else "")
    focus = Focus(text, clean(chosen.get("why")), clean(chosen.get("step")) or text, by, lead, place)

    plans: Dict[str, BranchPlan] = {}
    for row in said.get("branches") or []:
        key = branch(row.get("id")) if isinstance(row, Mapping) else ""
        if not key or key in plans:
            continue
        role, goal = str(row.get("role") or "").strip().lower(), clean(row.get("goal"))
        role = role if role in ROLES else STEADY
        role = LEAD if key == lead else STEADY if role == LEAD else role          # one branch leads: the one that carries the focus
        if role != REST and not goal:
            if key != lead:
                continue
            goal = text
        plans[key] = BranchPlan(key, role, "" if role == REST else goal, clean(row.get("why")))
    if lead and lead not in plans:
        plans[lead] = BranchPlan(lead, LEAD, text, "")
    purposes = {str(row.get("id") or "").strip("[] "): clean(row.get("purpose")) for row in said.get("parts") or [] if isinstance(row, Mapping)}
    parts = tuple((p.id, purposes[p.id]) for p in scope.parts if purposes.get(p.id))
    missing = tuple(b.id for b in scope.branches if b.id not in plans) + tuple(p.id for p in scope.parts if not purposes.get(p.id))
    order = {LEAD: 0, STEADY: 1, REST: 2}
    return Settled(focus, tuple(views), tuple(sorted(plans.values(), key=lambda b: order[b.role])), parts, missing, clean(said.get("replied")))


def settle(scope: Scope, ask_model: AskModel, before: Optional[Mapping[str, Any]] = None, feedback: str = "", language: str = "") -> Settled:
    """One call of the caller's model."""
    if not scope.branches:
        raise ValueError("there is nothing in scope to settle")
    return read(ask_model(prompt(scope, before, feedback, language)), scope)


@dataclass(frozen=True)
class Level:
    """One stretch of time that holds now, and what is known to be next in it. ``focus`` is what the person confirmed for it; ``dated`` are its open goals as (day due, text)."""
    id: str
    label: str
    focus: str = ""
    dated: Tuple[Tuple[str, str], ...] = ()


def next_at_every_level(levels: Sequence[Level]) -> List[Dict[str, Any]]:
    """What is next in each stretch, longest first as given: the confirmed focus, or else the open goal due soonest, marked as not confirmed. A level with neither is ``open``: it is the next thing to settle. No model."""
    out: List[Dict[str, Any]] = []
    for level in levels:
        soonest = min((row for row in level.dated if row[1]), key=lambda row: row[0] or "9999", default=None)
        state = "confirmed" if level.focus else "by date" if soonest else "open"
        out.append({"id": level.id, "label": level.label, "next": level.focus or (soonest[1] if soonest else ""), "by": "" if level.focus or not soonest else soonest[0], "state": state})
    return out


@solution("settle-what-is-next-in-a-period", kind="evaluate", entry="settle", example={
    "scope": {"label": "2027", "today": "2027-01-01", "ends": "2027-12-31", "branches": [{"id": "a", "name": "Finish the thesis"}, {"id": "b", "name": "Run with friends"}], "parts": [{"id": "q1", "label": "January to March"}]}})
@runtime_checkable
class PeriodSettling(Protocol):
    """One focus for a period, chosen among perspectives; what every branch is responsible for in it; and the purpose of each shorter stretch one level down."""

    def settle(self, scope: Mapping[str, Any], ask_model: Optional[AskModel] = None, before: Optional[Mapping[str, Any]] = None, feedback: str = "") -> Dict[str, Any]: ...


@implementation("settle-what-is-next-in-a-period", "one-call-checked-against-what-was-given")
class OneCallCheckedAgainstWhatWasGiven:
    """One call settles the whole period together; code then drops every branch, part and source that was not given."""

    def settle(self, scope: Mapping[str, Any], ask_model: Optional[AskModel] = None, before: Optional[Mapping[str, Any]] = None, feedback: str = "") -> Dict[str, Any]:
        held = Scope(str(scope["label"]), date.fromisoformat(str(scope["today"])), date.fromisoformat(str(scope["ends"])), tuple(Branch(**b) for b in scope.get("branches") or ()),
                     tuple(Part(**p) for p in scope.get("parts") or ()), tuple(Source(**s) for s in scope.get("sources") or ()), str(scope.get("said") or ""), str(scope.get("intends") or ""))
        if not held.branches or ask_model is None:
            return {"settled": None, "why": "there is nothing in scope" if not held.branches else "no model was given", "prompt": prompt(held, before, feedback) if held.branches else ""}
        return {"settled": settle(held, ask_model, before, feedback).as_dict()}
