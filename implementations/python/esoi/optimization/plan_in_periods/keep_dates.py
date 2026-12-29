"""The interface of Keep next dates true: the date of each next milestone says what comes next, so a date that no longer does is moved.

It only chooses: ``keep`` returns the moves, each with why, and whoever uses it applies them or offers them. Who set a date decides how freely it may move.
A date the AI set moves whenever there is a better one. A date a person set, or one of unknown origin, moves only if it has passed or keeping it puts the wrong
thing first, and the second is checked here: the move must change the order between that item and the one it names."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import date
from typing import Any, Callable, Dict, List, Mapping, Optional, Protocol, Sequence, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["AI", "DateKeeping", "Dated", "Land", "Move", "keep", "prompt", "read_moves"]

AI = "ai"
PERSON = "person"
PASSED = "passed"
WRONG_FIRST = "wrong-first"
BETTER = "better"

AskModel = Callable[[str], str]


@dataclass(frozen=True)
class Dated:
    """One dated item. ``set_by`` is ``ai`` only where the AI is known to have set the date; anything else counts as a person."""
    id: str
    text: str
    by: date
    set_by: str = PERSON
    about: str = ""


@dataclass(frozen=True)
class Move:
    id: str
    from_date: str
    to: str
    why: str
    reason: str
    person_set: bool

    def as_dict(self) -> Dict[str, Any]:
        return asdict(self)


def prompt(items: Sequence[Dated], context: str, today: date, language: str = "") -> str:
    lines = [f"{n}. {one.text}" + (f" ({one.about})" if one.about else "") + f"; dated {one.by.isoformat()}" + ("; PASSED" if one.by < today else "") +
             ("; date set by the AI" if one.set_by == AI else "; date set by the person") for n, one in enumerate(items, 1)]
    return "\n".join([
        f"Today is {today.isoformat()}. These are a person's next milestones. What comes next for them is read from these dates, soonest first.",
        f"What matters to them: {context.strip() or '(not said)'}", "", *lines, "",
        "Say which dates to move, and to when. Leave every date that still works. Do not spread or tidy dates for its own sake.",
        "A date set by the person is theirs. Move it only if it has PASSED, or if keeping it puts the wrong thing first: it now comes before something that would change far more "
        "over the long run (not merely something more urgent), or after something that matters far less. For the second, name the other item's number in \"over\": your new date "
        "must change which of the two comes first.",
        "A date set by the AI may move whenever a better date exists.",
        "A new date is today or later, and one the person can really meet given the other dates.",
        "\"why\" is one short plain sentence to the person saying why the new date is better, worded so it reads right both before and after the move: what happened (it passed, something is not done yet) or what it now makes room for, naming that "
        "in their own words and how the two are connected. Never only say that something matters more. Do not use dashes as punctuation." + (f" Write it in {language}." if language else ""),
        "", 'Reply with only JSON: {"moves": [{"number": 1, "to": "YYYY-MM-DD", "why": "...", "over": null}]}. An empty list is a good answer.',
    ])


#: The day a proposed date would really be due, where the caller's dates are coarser than a day (the end of its week or month, say).
Land = Callable[[Dated, date], date]


def read_moves(reply: str, items: Sequence[Dated], today: date, land: Optional[Land] = None) -> List[Move]:
    """The moves the reply asks for that are allowed, judged on the day each would land on. A reply that is not the asked shape raises ValueError."""
    start, end = reply.find("{"), reply.rfind("}")
    if start < 0 or end < start:
        raise ValueError("the reply has no JSON object")
    rows = json.loads(reply[start:end + 1]).get("moves")
    if not isinstance(rows, list):
        raise ValueError("the reply has no list of moves")

    def item(number: Any) -> Optional[Dated]:
        return items[number - 1] if isinstance(number, int) and 0 < number <= len(items) else None

    moves: Dict[str, Move] = {}
    for row in rows:
        one = item(row.get("number")) if isinstance(row, dict) else None
        if one is None or one.id in moves:
            continue
        why = str(row.get("why") or "").strip()
        try:
            to = date.fromisoformat(str(row.get("to")))
        except ValueError:
            continue
        if land is not None:
            to = land(one, to)
        if not why or to < today or to == one.by:
            continue
        over = item(row.get("over"))
        reorders = over is not None and over.id != one.id and to != over.by and (one.by == over.by or (one.by > over.by) != (to > over.by))      # landing on the same day puts neither first
        reason = PASSED if one.by < today else WRONG_FIRST if reorders else BETTER
        if reason == BETTER and one.set_by != AI:
            continue
        moves[one.id] = Move(one.id, one.by.isoformat(), to.isoformat(), why, reason, one.set_by != AI)
    return list(moves.values())


def keep(items: Sequence[Dated], context: str, ask_model: AskModel, today: date, language: str = "", land: Optional[Land] = None) -> List[Move]:
    """One call of the caller's model, or none when there is nothing dated."""
    return read_moves(ask_model(prompt(items, context, today, language)), items, today, land) if items else []


@solution("keep-next-dates-true", kind="evaluate", entry="keep", example={
    "items": [{"id": "a", "text": "Send the application", "by": "2026-12-20", "set_by": "person"}, {"id": "b", "text": "Sort the old photos", "by": "2027-01-05", "set_by": "ai"}],
    "context": "Applications close at the end of January.", "today": "2027-01-01"})
@runtime_checkable
class DateKeeping(Protocol):
    """Which next dates to move, to when and why, without overriding a date a person set unless it passed or puts the wrong thing first."""

    def keep(self, items: Sequence[Mapping[str, str]], context: str, today: str, ask_model: Optional[AskModel] = None) -> Dict[str, Any]: ...


@implementation("keep-next-dates-true", "one-call-guarded-by-who-set-it")
class OneCallGuardedByWhoSetIt:
    """One model call proposes moves; code drops those the origin of a date does not allow."""

    def keep(self, items: Sequence[Mapping[str, str]], context: str, today: str, ask_model: Optional[AskModel] = None) -> Dict[str, Any]:
        held = [Dated(str(c.get("id", "")), str(c.get("text", "")), date.fromisoformat(str(c["by"])), AI if c.get("set_by") == AI else PERSON, str(c.get("about", ""))) for c in items]
        now = date.fromisoformat(today)
        if ask_model is None:
            return {"moves": [], "why": "no model was given", "prompt": prompt(held, context, now) if held else ""}
        return {"moves": [move.as_dict() for move in keep(held, context, ask_model, now)]}
