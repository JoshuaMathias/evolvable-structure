"""The interface of Settle what is next in a period: one focus for a stretch of time, what each part of a life or an organization is responsible for in it, and what each shorter stretch inside it is for.

The same for a day's plan and a year's: the level is only a label, and the shorter stretches are given by the caller. Two rules keep a long period light. What is next is always settled at every level, and planning goes ONE level
down and no further, by purpose: what each part of the period is responsible for, before anything in it is specified. The rest is settled when that shorter period begins.

It proposes and never writes. ``steps`` yields each prompt so the caller can use its own model in its own way; ``settle`` is the same with a plain function. Everything a model says is checked here: a branch, a part or a source it names must be one it was given."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, replace
from datetime import date, timedelta
from typing import Any, Collection, Dict, Generator, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.optimization.provide_measuring_solutions.measuring.leverage.interface import AskModel
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["Branch", "BranchPlan", "Focus", "Level", "Part", "PeriodSettling", "Perspective", "Scope", "Settled", "Source", "check_prompt", "checked", "next_at_every_level", "prompt", "read", "settle", "steps"]

LEAD, STEADY, REST = "lead", "steady", "rest"
ROLES = (LEAD, STEADY, REST)
#: Who does a part that is not the person's own: an AI, or the id of one of the branch's people.
AI = "ai"
#: With more branches than this, only what is asked for is listed, and everything else rests: nobody moves fifty things in one stretch.
MANY = 15
#: How many keep going beside the focus then.
STEADY_MOST = 6
#: How well a perspective holds here, from what it rests on. A word and not a number: one reading of a few notes carries no more precision than that.
HOLDS = ("strongly", "fairly well", "loosely")
PERSPECTIVES_MOST = 4


@dataclass(frozen=True)
class Branch:
    """One part of what the person holds (a quest, a project, an area). ``about`` says what is known of it; ``people`` are the others who work on it, as (id, name)."""
    id: str
    name: str
    aim: str = ""
    about: str = ""
    people: Tuple[Tuple[str, str], ...] = ()


@dataclass(frozen=True)
class Source:
    """One thing known: a note, a dated goal, a result. Perspectives cite these, so each can be checked."""
    id: str
    text: str
    kind: str = "note"
    happened: bool = True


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
    cuts_against: Tuple[str, ...] = ()


@dataclass(frozen=True)
class Focus:
    text: str
    why: str
    step: str
    by: date
    branch_id: str = ""
    perspective: int = 0
    measure: str = ""


@dataclass(frozen=True)
class BranchPlan:
    """What one branch is responsible for in the period. ``rest`` is an answer like any other: nothing is asked of it until the period is over. Beside it, ``by`` names someone else who does a part of it (an AI, or one of its people) and ``part`` says what they bring: it is never the person's own goal, whatever their role is."""
    branch_id: str
    role: str
    goal: str = ""
    why: str = ""
    by: str = ""
    part: str = ""


@dataclass(frozen=True)
class Settled:
    focus: Focus
    perspectives: Tuple[Perspective, ...]
    branches: Tuple[BranchPlan, ...]
    parts: Tuple[Tuple[str, str], ...] = ()
    unsettled: Tuple[str, ...] = ()
    changed: Tuple[Tuple[str, str], ...] = ()
    extra: Mapping[str, Any] = field(default_factory=dict)

    def as_dict(self) -> Dict[str, Any]:
        f = self.focus
        return {
            "focus": {"text": f.text, "why": f.why, "step": f.step, "by": f.by.isoformat(), "branch_id": f.branch_id, "perspective": f.perspective, "measure": f.measure},
            "perspectives": [{"view": p.view, "focus": p.focus, "why": p.why, "branch_id": p.branch_id, "rests_on": list(p.rests_on), "holds": p.holds, "against": p.against, "cuts_against": list(p.cuts_against)} for p in self.perspectives],
            "branches": [{"id": b.branch_id, "branch_id": b.branch_id, "role": b.role, "goal": b.goal, "why": b.why, "by": b.by, "part": b.part} for b in self.branches],
            "parts": [{"id": i, "purpose": purpose} for i, purpose in self.parts],
            "unsettled": list(self.unsettled), "changed": [{"kind": kind, "id": key} for kind, key in self.changed],
        }


def numbered(before: Mapping[str, Any]) -> Dict[str, Any]:
    """The draft as its writer is shown it: every perspective with the number it is changed by, and the focus naming that number."""
    focus = dict(before.get("focus") or {})
    branches = before.get("branches") or []
    shown = [row for row in branches if row.get("role") != REST or row.get("why") or row.get("by") or len(branches) <= MANY]
    return {**before, "branches": shown, "focus": {**focus, "perspective": int(focus.get("perspective") or 0) + 1}, "perspectives": [{"number": n, **row} for n, row in enumerate(before.get("perspectives") or [], 1)]}


def prompt(scope: Scope, before: Optional[Mapping[str, Any]] = None, feedback: str = "", language: str = "") -> str:
    """One prompt for the whole period, so the focus, the branches and the parts are settled against each other."""
    branches = "\n".join(f"[{b.id}] {b.name}" + (f"\n    aim: {b.aim}" if b.aim and b.aim != b.name else "") + (f"\n    known: {b.about}" if b.about else "") + (f"\n    others on it: {', '.join(f'{name} [{i}]' for i, name in b.people)}" if b.people else "") for b in scope.branches)
    parts = "\n".join(f"[{p.id}] {p.label}" for p in scope.parts)
    sources = "\n".join(f"[{s.id}] ({s.kind}) {s.text}" for s in scope.sources) or "Nothing is recorded yet."
    again = ""
    if before:
        again = (f"\n\nYOUR LAST DRAFT\n{json.dumps(numbered(before), ensure_ascii=False)}\n\nWHAT THE PERSON SAYS TO IT\n{feedback.strip() or 'Draft it again, differently.'}\n"
                 "Change what they ask for and what cannot stay true because of it, and nothing else. Reply ONLY with what changes, in the shape below: leave out every key, branch and part that stays as it is, and it is kept word for word. In focus give only the keys that change. "
                 "The perspectives change only when they speak of them or something else comes first: one you change carries its number in this draft, a new one carries none. When something else comes first, no perspective goes on saying that the old one is what they want first: change the why and against of each that does. When they say that something else comes first, that is the focus now: give a perspective that is what they asked for in their own words and as wide as they said it (health stays health, never one symptom, one check or one quest of it), the new focus with its step and branch, and the reason of every resting branch again, the purposes refitted by what gives way to it (never the old ones with its name put in front), and every goal and purpose that no longer fits. What the draft already held for the new focus (a number, a habit, a day) goes into its text, its measure or a goal as it was, and nothing of it is lost. When they ask for less, rest what has no date in this period and what they did not just write about. Something comes first only when something else gives way: say in the goals, rests and purposes what does (at least one thing that was there gets smaller, moves later or rests: a note that it must not get in the way is not that), and what serves the new focus never rests. When they say that a time is full (its first two weeks at most, or its first two days in a week, when they do not say how long), the purpose of that stretch says first what it is kept free for, and then at most one thing in all: the one whose day others have set (named with that day), or else the first step once the full time is over. Everything else that stood there moves to a later stretch, each thing named there, also what they had planned for it themselves. What has a day of its own later in that stretch, after the full time, is still named in its purpose with that day. A first step that is due after the full time stays as it is. An earlier one stays something to do, on the first day after the full time (within_days may then be up to 21), says so at its start (After the family days, I ...), and never becomes the keeping free itself. A new focus carries a branch only when that branch's own goal is the same thing; otherwise its branch_id is empty and every branch keeps its goal. What you move, you move everywhere it is named: goals, purposes and step say the same. A goal or a purpose you change keeps everything else it held, in its own words.")
    many = len(scope.branches) > MANY
    which = (f"They hold {len(scope.branches)} of these, more than anyone moves in one stretch, so list only the ones that lead, go steady or have a part that someone else does, and give the others no line at all: those rest, and what has a day stays on its day. At most {STEADY_MOST} go steady in all: first what cannot be made up for later, then what they just wrote about or are still deciding, then what the focus needs. A date alone is no reason here. " if many else "every branch once. ")
    spoken = f" Write everything in {language}." if language else ""
    part_rules = (
        "3. parts: what each shorter stretch is responsible for, so that together they reach the focus and carry the goals. Every stretch has one: a quiet stretch says what it is kept free for. What rests is in none of them, and no purpose promises what the goals above do not. One purpose each, a phrase of at most 14 words that says what will be true at its end. "
        "It gives no person and no thing a role their records do not give them. No tasks and no lists: what is inside a part is settled when it begins. Leave room where the sources show that life needs it.\n" if scope.parts else "")
    part_shape = ', "parts": [{"id": "", "purpose": ""}]' if scope.parts else ""
    return (
        f"You help one person settle what is next in {scope.label}. Today is {scope.today.isoformat()}; it ends {scope.ends.isoformat()}.\n\n"
        f"WHAT THEY INTEND\n{scope.intends.strip() or 'Not stated beyond the aims below.'}\n\nTHE PARTS OF THEIR LIFE (branches)\n{branches}\n\n"
        + (f"THE SHORTER STRETCHES INSIDE IT (parts)\n{parts}\n\n" if parts else "")
        + f"WHAT IS KNOWN (sources)\n{sources}\n\nWHAT THEY WROTE ABOUT IT\n{scope.said.strip() or 'Nothing yet.'}{again}\n\n"
        "Settle three things.\n"
        f"1. perspectives: two to {PERSPECTIVES_MOST} truly different ways to see what deserves to be first, each leading to its own focus (a step inside another one, or the same wish in other words, is not another way; two are enough when little is known). Take them from unlike places, for example: what would change the most for good; what has a date that will not wait; "
        "what their own notes keep returning to; what has been left alone the longest; what the people close to them need; what someone who would decide the other way would say. Each says in why, in at most two sentences, what this person would gain, and what their own records show when they are put side by side that they may not have seen, "
        "in against, in at most two sentences, the best reason to choose otherwise, and in rests_on the id of every source that speaks for it (never one that is only about the same matter), and in cuts_against the id of every source that speaks against putting this first (a fact about one option inside an open question is not against settling the question). Every fact in why has its source in rests_on and every fact in against in cuts_against. A perspective that rests on no source is allowed only when it is honest about that. When they wrote what they want first, one perspective is theirs, taken at its word and with everything they named in it. "
        "Put into against what it would ask of them too, with their own facts (money, nights, people, sleep), when the sources show it. When something they wrote is uncomfortable for the focus you recommend, its against says so plainly and kindly: they came to see it. "
        "When they are still undecided about something, never decide it for them, in any line: the focus is then that it is decided well, with the people and facts they want in it and by when, no option is called the chosen one, a 'not yet' they are unsure of is not counted as an answer, a time or an order they doubt stays open too (in the parts as well), and the first step gets them what they still need to know. "
        "Then focus: the one you recommend, and its first step, small enough to do within two weeks, with a day count (the step itself names no date). The step does something, in the world or in the body, and is not writing down, listing or thinking over when something can be done: when they named something to try or someone to ask, it is that, and it goes straight at what they said they do not know yet.  The focus is an outcome they would be glad of at the end, specific to them and never a general phrase.\n"
        "measure: how they will know, in at most two short sentences of their own (I): what they would see, hear or count that answers it. While a decision is open: what would have to be true for each way it can go, and for a not yet, taken from what their own records already weigh. When they are trying something: what stays the same, what to note each time (the misses too), and what result would mean what; when what they have so far is too little to tell it from chance or from something else that changed along with it, say so plainly. Name what their records leave open as open, and never make up a threshold as if it were theirs.\n"
        f"2. branches: {which}Think of the whole person: everything asked of them in all of these together has to fit one life in this stretch, beside their work, their people and their rest. With two or three of these, each may well keep going; the more there are, the more of them rest. "
        "role is lead for the one that carries the focus, steady for one that keeps going with one goal, rest for one that is left in peace this time (why is one short sentence on what the focus needs more, with nothing about the resting one that they did not write themselves, and no verdict on why they left it). "
        f"by and part: what someone else does in it, beside the role and never one of their own goals. Leave both empty but in two cases. One of the others on it holds more of its goals now than they do: by is that person's id, part is what the records show that person is working towards, and the branch rests for them unless they say otherwise. Or they say that AI or one of the others should have something: by is {AI} or that id. For {AI}, part says what it brings them, one sentence that will be true at the end and that an AI can reach by itself (found out, compared, drafted, prepared). Only that leaves their own goal, purposes and steps: what they do themselves there (a visit, a talk, a promise, a date) stays theirs word for word, and with nothing else left it rests. "
        "goal is one sentence that can be seen to be true or not at the end, in their own terms. Few things lead to much: let what does not need this period rest. What they are still deciding, what has a date in this period and what they just wrote about never rests, unless they ask: it keeps going, and its goal leaves open what they left open. Something small that matters to them may keep going at its own small size instead of resting.\n"
        f"{part_rules}"
        "\nRules. Take every goal of theirs as possible and say nothing that doubts it: never that it is much, hard or too much for the time, only what it asks for and what would wait. Never name a source by its id. Never invent a fact, a number, a date, a person or a feeling: what is not in the sources or their words is not known. A goal is what they planned, never something that happened, unless its source says it was reached. What they wrote as a doubt, a maybe or a condition stays one. Never say what comes before, after or because of what unless a source does or both dates show it. Never join notes into a count, a streak, a cause or a pattern they did not state. Never say that something is the only, the last or the one open thing: you see only what they wrote down. "
        "Every focus, step, goal and purpose is theirs to keep, so word it as they would write it themselves (I, my). Everything else speaks to them as you. Never use the words branch, source, scope or part for what is theirs: call each thing by its own name. "
        "Write in plain short sentences, with no dashes used as punctuation, no praise and no advice about planning itself. Write dates as people say them (May 3)."
        f"{spoken}\n\n"
        'Reply with JSON only: {"perspectives": [{"number": null, "view": "a name of two to five words for the choice itself, never called theirs or as written", "focus": "", "why": "", "against": "", "branch_id": "", "rests_on": ["S1"], "cuts_against": ["S2"]}], '
        '"focus": {"perspective": 1, "text": "", "why": "", "step": "", "within_days": 7, "branch_id": "", "measure": ""}, "branches": [{"id": "", "role": "lead|steady|rest", "goal": "", "why": "", "by": "", "part": ""}]'
        f'{part_shape}}}')


def clean(value: Any) -> str:
    return " ".join(str(value or "").replace(" \u2014 ", ", ").replace("\u2014", ", ").replace(" \u2013 ", ", ").split())


def how_it_holds(cited: Sequence[Source], contrary: Sequence[Source] = ()) -> str:
    """From what speaks for it and against it: several sources of unlike kinds that clearly outnumber the contrary ones hold strongly, more for than against fairly well, anything else loosely."""
    cited, contrary = [s for s in cited if s.happened], [s for s in contrary if s.happened]          # a plan or a due date proves nothing
    kinds = {s.kind for s in cited}
    if len(cited) >= 3 and len(kinds) >= 2 and len(cited) >= 2 * len(contrary):
        return HOLDS[0]
    return HOLDS[1] if len(cited) > len(contrary) else HOLDS[2]


def without_ids(text: Any, ids: Collection[str]) -> str:
    """The text without any sentence that names a source by its id: an id says nothing to the person."""
    said = clean(text)
    kept = [part for part in re.split(r"(?<=[.!?])\s+", said) if not ids.intersection(re.findall(r"\w+", part))]
    return " ".join(kept)


def changed(said: Mapping[str, Any], before: Mapping[str, Any]) -> Dict[str, Any]:
    """The draft before with only what the reply changes laid over it, so a redraft cannot reword what nobody asked about."""
    last, new = dict(before.get("focus") or {}), {k: v for k, v in (said.get("focus") or {}).items() if v not in (None, "")}
    moved = bool(clean(new.get("text"))) and clean(new.get("text")) != clean(last.get("text"))
    if new.get("within_days"):
        last.pop("by", None)
    if moved:
        last.pop("why", None)
        last.pop("measure", None)
        last["branch_id"] = ""          # a new focus may belong to no branch
    views = [dict(row) for row in before.get("perspectives") or []]
    at = int(last.get("perspective") or 0) + 1
    added = []
    for row in said.get("perspectives") or []:
        number = row.get("number") if isinstance(row, Mapping) else None
        if isinstance(number, int) and 1 <= number <= len(views):
            views[number - 1] = {**views[number - 1], **{k: v for k, v in row.items() if v is not None}}
        elif isinstance(row, Mapping) and clean(row.get("focus")) and clean(row["focus"]) not in {clean(v.get("focus")) for v in views}:
            added.append(dict(row))
    views = [*added[:1], *views] if moved else [*views, *(added if len(views) < 2 else [])]
    named = new.get("perspective")
    named = 1 if moved and added else named if moved and isinstance(named, int) and 1 <= named <= len(views) else at          # a view given for the new focus is the one chosen
    chosen = next((n for n, row in enumerate(views, 1) if clean(row.get("focus")) == clean(new.get("text") or last.get("text"))), named)
    given = {str(row.get("id") or "").strip("[] "): row for row in said.get("branches") or [] if isinstance(row, Mapping)}
    branches = []
    for row in before.get("branches") or []:
        branches.append({**row, **{k: v for k, v in given.pop(str(row.get("id") or ""), {}).items() if v is not None}})
    return {"focus": {**last, **new, "perspective": chosen}, "perspectives": views, "branches": [*branches, *given.values()], "parts": [*(before.get("parts") or []), *(said.get("parts") or [])]}


def read(reply: str, scope: Scope, before: Optional[Mapping[str, Any]] = None) -> Settled:
    """The reply, with everything it was not given taken out. A redraft is laid over the draft before it; what neither says is listed in ``unsettled``, never filled in. ``ValueError`` when it holds no focus."""
    start, end = reply.find("{"), reply.rfind("}")
    try:
        said = json.loads(reply[start:end + 1])
        said = changed(said, before) if before else said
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

    def cited(value: Any) -> Tuple[str, ...]:
        return tuple(dict.fromkeys(i for i in (str(x).strip("[] ") for x in value or []) if i in held))

    views: List[Perspective] = []
    places: Dict[int, int] = {}
    for n, row in enumerate(said.get("perspectives") or [], 1):
        if not isinstance(row, Mapping) or not clean(row.get("focus")) or len(views) > PERSPECTIVES_MOST:
            continue
        same = next((at for at, v in enumerate(views) if v.focus == clean(row.get("focus"))), None)
        if same is not None:          # the same choice under another name
            places[n] = same
            continue
        contrary = cited(row.get("cuts_against"))
        ids = cited(row.get("rests_on"))          # one record can hold a reason for and one against
        places[n] = len(views)
        views.append(Perspective(clean(row.get("view")), clean(row.get("focus")), without_ids(row.get("why"), set(held)), branch(row.get("branch_id")), ids, how_it_holds([held[i] for i in ids], [held[i] for i in contrary]), without_ids(row.get("against"), set(held)), contrary))
    try:
        days = min(45 if before else 14, max(1, int(chosen.get("within_days") or 7)))
        place = places.get(int(chosen.get("perspective") or 1), 0)
    except (TypeError, ValueError):
        days, place = 7, 0
    if chosen.get("by"):          # a redraft that left the first step as it was
        days = (date.fromisoformat(str(chosen["by"])[:10]) - scope.today).days
    by = max(scope.today + timedelta(days=1), min(scope.today + timedelta(days=days), scope.ends))
    lead = branch(chosen.get("branch_id")) or (views[place].branch_id if views else "")
    focus = Focus(text, without_ids(chosen.get("why"), set(held)), clean(chosen.get("step")) or text, by, lead, place, clean(chosen.get("measure")))

    plans: Dict[str, BranchPlan] = {}
    for row in said.get("branches") or []:
        key = branch(row.get("id")) if isinstance(row, Mapping) else ""
        if not key or key in plans:
            continue
        role, goal = str(row.get("role") or "").strip().lower(), clean(row.get("goal"))
        role = role if role in ROLES else STEADY
        role = LEAD if key == lead else STEADY if role == LEAD else role          # one branch leads: the one that carries the focus
        by, part = str(row.get("by") or "").strip("[] "), clean(row.get("part"))
        by = by if by in {AI, *(i for b in scope.branches if b.id == key for i, _ in b.people)} and (part or by != AI) else ""          # a stranger does nothing, and an AI must be told what
        if role != REST and not goal:
            if key != lead:
                continue
            goal = text
        plans[key] = BranchPlan(key, role, "" if role == REST else goal, without_ids(row.get("why"), set(held)), by, part if by else "")
    if lead and lead not in plans:
        plans[lead] = BranchPlan(lead, LEAD, text, "")
    if len(scope.branches) > MANY:          # what was given no line rests
        given = {str(row.get("id") or "").strip("[] ") for row in said.get("branches") or [] if isinstance(row, Mapping)}
        plans.update({b.id: BranchPlan(b.id, REST) for b in scope.branches if b.id not in plans and b.id not in given})
    purposes = {str(row.get("id") or "").strip("[] "): clean(row.get("purpose")) for row in said.get("parts") or [] if isinstance(row, Mapping) and clean(row.get("purpose"))}
    parts = tuple((p.id, purposes[p.id]) for p in scope.parts if purposes.get(p.id))
    missing = tuple(b.id for b in scope.branches if b.id not in plans) + tuple(p.id for p in scope.parts if not purposes.get(p.id))
    order = {LEAD: 0, STEADY: 1, REST: 2}
    return Settled(focus, tuple(views), tuple(sorted(plans.values(), key=lambda b: (order[b.role], not b.by))), parts, missing)


SENTENCE = re.compile(r"(?<=[.!?])\s+")


def claims(settled: Settled, scope: Scope, before: Optional[Mapping[str, Any]] = None) -> List[Tuple[Tuple[Any, ...], str]]:
    """Everything a draft states as true, one line each with the place it stands: each sentence of a reason, and each source put for or against a view. What the draft before already said was read then, and is not read again."""
    held = {s.id: s for s in scope.sources}
    rows: List[Tuple[Tuple[Any, ...], str]] = []

    def said(place: Tuple[Any, ...], text: str, about: str) -> None:
        rows.extend(((*place, n), f"{about}: {part}") for n, part in enumerate(SENTENCE.split(text)) if part)

    for n, view in enumerate(settled.perspectives):
        rows.append((("head", n), f"a way offered to put first, to come: {view.focus}"))
        rows.append((("name", n), f"the name of that way, to come: {view.view}"))
        said(("why", n), view.why, f'why "{view.focus}"')
        said(("against", n), view.against, f'the reason not to put first "{view.focus}"')
        rows.extend((("rests_on", n, i), f'"{held[i].text}" is listed as speaking FOR putting first "{view.focus}", beside the reason: {view.why}') for i in view.rests_on)
        rows.extend((("cuts_against", n, i), f'"{held[i].text}" is listed as speaking AGAINST putting first "{view.focus}", beside the reason: {view.against}') for i in view.cuts_against)
    if settled.focus.text not in {view.focus for view in settled.perspectives}:
        rows.append((("text",), f"what comes first, to come: {settled.focus.text}"))
    said(("focus",), settled.focus.why, "why the focus")
    for branch in settled.branches:
        name = next((b.name for b in scope.branches if b.id == branch.branch_id), "")
        said(("branch", branch.branch_id), branch.why, f"why {name}")
        if branch.goal:
            rows.append((("goal", branch.branch_id), f"a goal of theirs, to come, for {name}: {branch.goal}"))
        if branch.part:
            rows.append((("part", branch.branch_id), f"what {'AI' if branch.by == AI else 'someone else'} does, to come, for {name}: {branch.part}"))
    if settled.focus.measure:
        rows.append((("measure",), f"how they will know, to come: {settled.focus.measure}"))
    rows.append((("step",), f"the first step, to come: {settled.focus.step}"))
    rows.extend((("purpose", key), f"what a stretch is for, to come: {purpose}") for key, purpose in settled.parts)
    if before:
        last = read("{}", scope, before)
        old = {text for _, text in claims(last, scope)}
        moved = settled.focus.text != last.focus.text          # a reason kept from before may now speak for what no longer comes first, so the reasons are read again
        rows = [row for row in rows if (moved and row[0][0] in ("why", "against")) or row[1] not in old and row[1].split(", beside the reason")[0] not in {text.split(", beside the reason")[0] for text in old}]
    return rows


def check_prompt(settled: Settled, scope: Scope, before: Optional[Mapping[str, Any]] = None, feedback: str = "") -> str:
    """A second reading of the draft against what is known, by a reader who did not write it. It takes a line out, or says it as far as the records bear it."""
    known = "\n".join(f"[{s.id}] ({s.kind}) {s.text}" for s in scope.sources) or "nothing"
    branches = "\n".join(f"- {b.name}: {b.aim} {b.about}" for b in scope.branches)
    lines = "\n".join(f"{n}. {text}" for n, (_, text) in enumerate(claims(settled, scope, before), 1))
    return (
        f"A draft about {scope.label} was written for one person from their own records. Today is {scope.today.isoformat()}. Find every line they could call untrue or misleading.\n\nTHEIR RECORDS\n{known}\n\nWHAT THEY HOLD\n{branches}\n\n"
        f"WHAT THEY WROTE\n{scope.said.strip() or 'Nothing.'}\n{scope.intends.strip()}" + (f"\nTo the draft before this one they said: {feedback.strip()}\nA line that still tells them they want first what they have since put after it fails." if feedback.strip() else "") + f"\n\nTHE DRAFT, LINE BY LINE\n{lines}\n\n"
        "A line fails when it states a fact, number, date, feeling, cause or pattern the records do not state; when it says a result will follow that nobody can know; when it turns a doubt, a maybe or a condition of theirs into a settled thing, also by giving it a time, an order or one of two words they are unsure between; when it puts two things in an order no record shows; when it contradicts a record, or tells half of one so that it reads differently; when a reason against putting something first is really a reason for it; "
        "when it says only, last, longest or never and the records do not say so; when a plan is told as something that happened; when it says whose something is, or who said it, otherwise than the record does; or when a listed record, read alone, is no reason for that person to put this first (or not to) and the reason beside it does not use it. "
        "A line that is to come fails only for what it takes as already so, said or agreed (a person, a number, a promise) that no record bears, or for settling what they say they have not decided; never for being ahead of them. What plainly follows from a record, or only says what putting one thing first asks of the others, passes.\n\n"
        'Reply with JSON only: {"failed": [{"line": 1, "because": "a few words", "instead": ""}], "uses": [{"line": 2, "records": ["S4"]}]}. In uses, for every sentence of a why or a reason not to (the one in instead, where you gave one) that tells something from a record: all the records it tells from, so that the person can see where it comes from. In instead, when the line is a sentence, say the same point as far as the records bear it, in one plain sentence in the language of the draft, speaking to them as you (a line that is to come always gets one: the same aim in their own voice, no longer than it was, with only the unborne words taken out and no explanation); leave it empty when nothing of it is left, and for a listed record.')


def checked(settled: Settled, reply: str, scope: Scope, before: Optional[Mapping[str, Any]] = None) -> Settled:
    """The draft without the lines that failed, each said again as far as it is borne out. A reply that cannot be read changes nothing."""
    try:
        said = json.loads(reply[reply.find("{"):reply.rfind("}") + 1])
        rows = said["failed"]
        numbers = {int(row["line"]): without_ids(row.get("instead"), {s.id for s in scope.sources}) for row in rows}
        uses = {int(row["line"]): [str(i).strip("[] ") for i in row["records"]] for row in said.get("uses") or []}
    except (ValueError, KeyError, TypeError):
        return settled
    lines = dict(enumerate((place for place, _ in claims(settled, scope, before)), 1))
    out = {lines[n]: instead for n, instead in numbers.items() if n in lines}
    told = {lines[n]: ids for n, ids in uses.items() if n in lines and (n not in numbers or numbers[n])}
    if not out and not told:
        return settled
    held = {s.id: s for s in scope.sources}

    def left(place: Tuple[Any, ...], text: str) -> str:
        return " ".join(part for part in (out.get((*place, n), part) for n, part in enumerate(SENTENCE.split(text))) if part)

    def whole(place: Tuple[Any, ...], text: str) -> str:
        return out.get(place) or text

    views = []
    for n, view in enumerate(settled.perspectives):
        ids, contrary = (tuple(dict.fromkeys([*(i for i in getattr(view, side) if (side, n, i) not in out), *(i for place, used in told.items() if place[:2] == (text, n) for i in used if i in held)])) for side, text in (("rests_on", "why"), ("cuts_against", "against")))
        views.append(replace(view, focus=whole(("head", n), view.focus), view=whole(("name", n), view.view), why=left(("why", n), view.why), against=left(("against", n), view.against), rests_on=ids, cuts_against=contrary, holds=how_it_holds([held[i] for i in ids], [held[i] for i in contrary])))
    heads = {old.focus: new.focus for old, new in zip(settled.perspectives, views)}
    return replace(settled, focus=replace(settled.focus, text=heads.get(settled.focus.text) or whole(("text",), settled.focus.text), why=left(("focus",), settled.focus.why), step=whole(("step",), settled.focus.step), measure=whole(("measure",), settled.focus.measure)), perspectives=tuple(views),
                   branches=tuple(replace(b, why=left(("branch", b.branch_id), b.why), goal=whole(("goal", b.branch_id), b.goal), part=whole(("part", b.branch_id), b.part)) for b in settled.branches),
                   parts=tuple((key, whole(("purpose", key), purpose)) for key, purpose in settled.parts))


def what_changed(before: Mapping[str, Any], settled: Settled) -> Tuple[Tuple[str, str], ...]:
    """Every line that differs from the draft before, as (kind, id), found by comparing them: a model's own account of what it changed is not always so."""
    last = before.get("focus") or {}
    views = [(clean(row.get("focus")), clean(row.get("why")), clean(row.get("against"))) for row in before.get("perspectives") or []]
    branches = {str(row.get("id") or ""): (row.get("role"), clean(row.get("goal")), row.get("by") or "", clean(row.get("part"))) for row in before.get("branches") or []}
    parts = {str(row.get("id") or ""): clean(row.get("purpose")) for row in before.get("parts") or []}
    out = [("focus", "")] if clean(last.get("text")) != settled.focus.text else []
    out += [("step", "")] if (clean(last.get("step")), str(last.get("by") or "")[:10]) != (settled.focus.step, settled.focus.by.isoformat()) else []
    out += [("measure", "")] if clean(last.get("measure")) != settled.focus.measure else []
    out += [("perspective", view.view) for view in settled.perspectives if (view.focus, view.why, view.against) not in views]
    out += [("branch", b.branch_id) for b in settled.branches if branches.get(b.branch_id) != (b.role, b.goal, b.by, b.part) and (b.role != LEAD or b.part != (branches.get(b.branch_id) or ("",) * 4)[3])]
    return tuple(out + [("part", key) for key, purpose in settled.parts if parts.get(key) != purpose])


def missing(settled: Settled, scope: Scope) -> str:
    """What a draft still owes, in words for its writer, or nothing."""
    names = {**{b.id: f"branch [{b.id}]" for b in scope.branches}, **{p.id: f"the purpose of part [{p.id}]" for p in scope.parts}}
    owed = [names[i] for i in settled.unsettled]
    owed += [] if settled.focus.measure else ["the measure of the focus"]
    owed += [f"the reason against perspective {n}" for n, view in enumerate(settled.perspectives, 1) if not view.against]
    steady = [b for b in settled.branches if b.role == STEADY]
    if len(scope.branches) > MANY and len(steady) > STEADY_MOST:
        owed.append(f"rest (with its role) for {len(steady) - STEADY_MOST} of the {len(steady)} branches that go steady, the ones that can wait")
    if len(settled.perspectives) < 2:
        owed.append("one more perspective that is a truly different choice (give it without a number)")
    return f"This is missing: {', '.join(owed)}. Give these and change nothing else." if owed else ""


def steps(scope: Scope, before: Optional[Mapping[str, Any]] = None, feedback: str = "", language: str = "") -> Generator[str, str, Settled]:
    """The whole of it for a caller with a model of its own, called in its own way: yields a prompt, is sent the reply, and returns what is settled. A draft, a second reading, and once more for what is still missing."""
    if not scope.branches:
        raise ValueError("there is nothing in scope to settle")
    asked = prompt(scope, before, feedback, language)
    try:
        made = read((yield asked), scope, before)
    except ValueError:          # one reply that cannot be read is asked for again, once
        made = read((yield f"{asked}\n\nYour last reply was not one readable JSON object. Reply with that object and nothing else."), scope, before)
    if claims(made, scope, before):
        made = checked(made, (yield check_prompt(made, scope, before, feedback)), scope, before)
    owed = missing(made, scope)
    if owed:
        try:
            made = read((yield prompt(scope, made.as_dict(), owed, language)), scope, made.as_dict())
        except ValueError:          # what is missing stays an open line, for the person to fill in
            pass
    return replace(made, changed=what_changed(before, made)) if before else made


def settle(scope: Scope, ask_model: AskModel, before: Optional[Mapping[str, Any]] = None, feedback: str = "", language: str = "") -> Settled:
    """``steps`` with the caller's model."""
    work = steps(scope, before, feedback, language)
    asked = next(work)
    while True:
        try:
            asked = work.send(ask_model(asked))
        except StopIteration as done:
            return done.value


@dataclass(frozen=True)
class Level:
    """One stretch of time that holds now, and what is known to be next in it. ``focus`` is what the person confirmed for it; ``dated`` are its open goals as (day due, text); ``ahead`` is the first step due after it, which is what to move towards when the stretch itself holds nothing."""
    id: str
    label: str
    focus: str = ""
    dated: Tuple[Tuple[str, str], ...] = ()
    ahead: Optional[Tuple[str, str]] = None


def next_at_every_level(levels: Sequence[Level]) -> List[Dict[str, Any]]:
    """What is next in each stretch, longest first as given: the confirmed focus, or else the open goal due soonest, or else the first step due after it, both marked as not confirmed. A level with neither is ``open``: it is the next thing to settle. No model."""
    out: List[Dict[str, Any]] = []
    for level in levels:
        soonest = min((row for row in level.dated if row[1]), key=lambda row: row[0] or "9999", default=None) or level.ahead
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
    """One call settles the whole period together; code drops every branch, part and source that was not given, and a second reading takes out every line the sources do not bear."""

    def settle(self, scope: Mapping[str, Any], ask_model: Optional[AskModel] = None, before: Optional[Mapping[str, Any]] = None, feedback: str = "") -> Dict[str, Any]:
        held = Scope(str(scope["label"]), date.fromisoformat(str(scope["today"])), date.fromisoformat(str(scope["ends"])), tuple(Branch(**{**b, "people": tuple(tuple(p) for p in b.get("people") or ())}) for b in scope.get("branches") or ()),
                     tuple(Part(**p) for p in scope.get("parts") or ()), tuple(Source(**s) for s in scope.get("sources") or ()), str(scope.get("said") or ""), str(scope.get("intends") or ""))
        if not held.branches or ask_model is None:
            return {"settled": None, "why": "there is nothing in scope" if not held.branches else "no model was given", "prompt": prompt(held, before, feedback) if held.branches else ""}
        return {"settled": settle(held, ask_model, before, feedback).as_dict()}
