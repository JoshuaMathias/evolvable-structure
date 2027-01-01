"""The interface of Choose the highest leverage step: at the start of a period, name the one thing that would change the most and give its next small step a near date.

It proposes and never writes: ``choose`` returns the thing, why, the step and a date, and whoever uses it lets the person confirm, change or refuse them."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Any, Dict, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.optimization.provide_measuring_solutions.measuring.leverage.interface import AskModel, Candidate, Leverage, prompt, read
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["Choice", "HighestLeverageChoosing", "choice", "choose"]


@dataclass(frozen=True)
class Choice:
    """The one named thing, and the ones next after it so a person who disagrees has somewhere to go."""
    chosen: Leverage
    by: date
    others: Tuple[Leverage, ...] = ()


def choice(ranked: Sequence[Leverage], today: date, ends: Optional[date] = None) -> Choice:
    """The top of a ranking, its step dated: as many days ahead as the rating said, never later than the period's end and never before tomorrow."""
    top = ranked[0]
    by = today + timedelta(days=top.within_days or 7)
    if ends is not None:
        by = min(by, ends)
    return Choice(top, max(by, today + timedelta(days=1)), tuple(ranked[1:3]))


def choose(candidates: Sequence[Candidate], context: str, ask_model: AskModel, today: date, ends: Optional[date] = None, language: str = "") -> Choice:
    """One call of the caller's model."""
    if not candidates:
        raise ValueError("there are no candidates to choose from")
    return choice(read(ask_model(prompt(candidates, context, language)), candidates), today, ends)


@solution("choose-highest-leverage", kind="evaluate", entry="choose", example={
    "candidates": [{"id": "a", "text": "Answer the week's mail"}, {"id": "b", "text": "Write the guide every new member asks for"}], "context": "A club that grows without its founder answering everything.",
    "today": "2027-01-01", "ends": "2027-01-31"})
@runtime_checkable
class HighestLeverageChoosing(Protocol):
    """The one thing with the most leverage in a period, and its next small step with a date for the person to confirm."""

    def choose(self, candidates: Sequence[Mapping[str, str]], context: str, today: str, ends: str = "", ask_model: Optional[AskModel] = None) -> Dict[str, Any]: ...


@implementation("choose-highest-leverage", "top-of-leverage-rating")
class TopOfLeverageRating:
    """The top of Measure leverage's ranking, its step dated within the period."""

    def choose(self, candidates: Sequence[Mapping[str, str]], context: str, today: str, ends: str = "", ask_model: Optional[AskModel] = None) -> Dict[str, Any]:
        held = [Candidate(str(c.get("id", "")), str(c.get("text", "")), str(c.get("about", ""))) for c in candidates]
        if not held or ask_model is None:
            return {"chosen": None, "why": "there are no candidates" if not held else "no model was given", "prompt": prompt(held, context) if held else ""}
        found = choose(held, context, ask_model, date.fromisoformat(today), date.fromisoformat(ends) if ends else None)
        return {"chosen": found.chosen.as_dict(), "by": found.by.isoformat(), "others": [one.as_dict() for one in found.others]}
