"""The interface of Measure screen quality: one measuring solution for any product with screens, so a design is judged by the people it is for before anyone is shown it.

The caller supplies the pictures and the model (this library calls none):

1. ``rate`` asks a model that can see to look first and rate second, in one call: ``prompt``, then ``read``. A person can answer the same three questions: ``rating``.
2. ``records`` keeps each screen's rating beside what it was a rating of, so a rating of an earlier version does not count, and answers whether a change may be committed.

It judges a screen as it is drawn. Whether the work sits in the right place is ``structure_fit``, and the two are asked apart: neither can hide the other."""
from __future__ import annotations

import json
from dataclasses import dataclass, fields
from typing import Any, Callable, Dict, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.optimization.leaderboard import rating_scale
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["Brief", "Frame", "Look", "Rating", "ScreenQualityMeasuring", "prompt", "rate", "rating", "rating_only_prompt", "read"]

UNDERSTOOD, ARRANGED, WORDED = "Understood", "Arranged", "Worded"
OPTIONAL = ("rules",)


@dataclass(frozen=True)
class Frame:
    """One picture of the screen. ``label`` says what it shows ("phone, 390 wide, first opened")."""
    label: str
    path: str


@dataclass(frozen=True)
class Brief:
    """What the pictures are judged against: facts about the person and the screen, never a defence of the design. A brief that explains what a label means hides that the screen does not."""
    person: str          # who meets it, and what they already know
    purpose: str         # what the person gets done here
    opened_by: str       # what they did, or what happened, just before it appeared
    rules: str = ""      # the product's own design rules that apply to this screen, one per line

    def lacks(self) -> List[str]:
        return [f.name for f in fields(self) if f.name not in OPTIONAL and not getattr(self, f.name).strip()]


AskSeeingModel = Callable[[str, Sequence[Frame]], str]     # the caller's model: a prompt and pictures in, its reply out


@dataclass(frozen=True)
class Look:
    """What a first-time person would say before anything is rated. It is kept with the rating because it shows the maker what the screen says, not what they meant."""
    says: Mapping[str, str]              # what it is, why it is here, what it asks, what the main action does
    cannot_explain: Tuple[str, ...]      # words on the screen such a person could not explain, copied exactly
    repeated: Tuple[str, ...]            # what the screen says more than once
    mend: Tuple[str, ...]                # what to change, most important first


@dataclass(frozen=True)
class Rating:
    """The three answers on the ``screen-quality`` scale. ``passed`` needs every one of them at Sound or better."""
    answers: Tuple[rating_scale.Answer, ...]
    score: float
    passed: bool
    why: str
    look: Look

    def level(self, area: str) -> Any:
        return next(a.level for a in self.answers if a.area == area)

    def as_dict(self) -> Dict[str, Any]:
        return {"passed": self.passed, "score": round(self.score, 4), "why": self.why, "answers": [{"area": a.area, "level": a.level, "phrase": a.phrase, "reason": a.reason} for a in self.answers], "says": dict(self.look.says),
                "cannot_explain": list(self.look.cannot_explain), "repeated": list(self.look.repeated), "mend": list(self.look.mend)}


def scale() -> rating_scale.Scale:
    return rating_scale.named_scale(rating_scale.SCREEN_QUALITY_NAME)


def questions() -> str:
    held = scale()
    return "\n\n".join(f"{area}: {question}\n" + "\n".join(f"- {held.label(v, area)}: {held.meaning(v, area)}" for v in held.values)
                       for area, (question, _) in zip(held.areas, held.questions))


def told(brief: Brief, frames: Sequence[Frame]) -> str:
    """The brief and the list of pictures, as every prompt states them."""
    said = [f"THE PERSON\n{brief.person}", f"WHAT THE SCREEN IS FOR\n{brief.purpose}", f"JUST BEFORE IT APPEARED\n{brief.opened_by}"]
    if brief.rules.strip():
        said.append(f"THE PRODUCT'S OWN DESIGN RULES\n{brief.rules}")
    said.append("THE PICTURES, IN ORDER\n" + "\n".join(f"{n}. {f.label}" for n, f in enumerate(frames, 1)))
    return "\n\n".join(said)


def levels_reply() -> str:
    return ", ".join(f'"{area}": {{"reason": "one sentence naming the part that decides it", "level": <number>}}' for area in scale().areas)


def prompt(brief: Brief, frames: Sequence[Frame]) -> str:
    """Look first, then rate. The first part is answered as the person, from the pictures alone, so what the brief explains cannot fill in for what the screen leaves out."""
    held = scale()
    return (f"You judge one screen of an app from pictures of it. The pictures are the evidence; nobody is here to explain them.\n\nJudge: {held.object}.\nJudge from: {held.domain}.\n\n"
            "FIRST, be the person described below, seeing this screen for the first time, reading only the pictures. Say what you think it is, why it is in front of you, what it asks of you, and what will happen "
            "when you press its main action. Then go through every heading, label, line and control in the pictures, and list each one you could not explain to a friend, and each thing the screen says more than once.\n"
            "THEN, be an expert interface designer who has to sign it off. Compare what the person said with what the screen is for: where they differ or guessed, the screen failed and not the person.\n\n"
            f"{told(brief, frames)}\n\nAnswer three questions apart from each other. Give the level whose meaning is true. Every screen has small faults, the most used and best tested ones too, and a plain screen that does its "
            "job is a good one. So a level below 0.75 needs a fault you expect to stop, mislead or tire most people who come for this purpose, and its reason says who goes wrong and how; a fault most people pass over "
            f"without harm goes under \"mend\" and leaves the level at 0.75.\n\n{questions()}\n- {rating_scale.NOT_APPLICABLE}: {held.not_applicable}\n\n"
            'Reply with JSON only: {"says": {"what_it_is": "", "why_here": "", "what_it_asks": "", "main_action_does": ""}, "cannot_explain": ["words copied from the screen"], "repeated": ["what is said more than once"], '
            f"{levels_reply()}, \"mend\": [\"what to change, most important first, at most four\"]}}")


def rating_only_prompt(brief: Brief, frames: Sequence[Frame]) -> str:
    """The same three questions with no look first: the shorter alternative, kept to measure what looking first is worth."""
    held = scale()
    return (f"Rate one screen of an app from pictures of it.\n\nJudge from: {held.domain}.\n\n{told(brief, frames)}\n\n{questions()}\n- {rating_scale.NOT_APPLICABLE}: {held.not_applicable}\n\n"
            f"Reply with JSON only: {{{levels_reply()}}}")


def rating(given: Sequence[Tuple[object, str]], look: Optional[Look] = None) -> Rating:
    """The rating of ``(level, reason)`` for Understood, Arranged and Worded, in that order, whoever gave them."""
    held = scale()
    answered = tuple(rating_scale.answers(held, held.questions, given))
    passed, why = rating_scale.passes(held, answered)
    return Rating(answered, rating_scale.score(held, answered) if any(a.scored for a in answered) else 0.0, passed, why, look or Look({}, (), (), ()))


def lines(found: Mapping[str, Any], name: str) -> Tuple[str, ...]:
    value = found.get(name) or []
    return tuple(str(v) for v in (value if isinstance(value, list) else [value]))


def read(reply: str) -> Rating:
    """The rating in a model's reply, or ``ValueError`` when it holds none: a reply that cannot be read is a failed call and never a low rating."""
    start, end = reply.find("{"), reply.rfind("}")
    try:
        found = json.loads(reply[start:end + 1])
        given = [(found[area]["level"], str(found[area]["reason"])) for area in scale().areas]
        says = found.get("says") or {}
        look = Look({str(k): str(v) for k, v in says.items()}, lines(found, "cannot_explain"), lines(found, "repeated"), lines(found, "mend"))
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"the reply holds no rating: {reply[:120]!r}") from error
    return rating(given, look)


def rate(brief: Brief, frames: Sequence[Frame], ask_model: AskSeeingModel, words: Callable[[Brief, Sequence[Frame]], str] = prompt) -> Rating:
    """One call of the caller's model, which must be one that can see."""
    if brief.lacks():
        raise ValueError(f"the brief does not state: {', '.join(brief.lacks())}")
    if not frames:
        raise ValueError("there are no pictures of the screen")
    return read(ask_model(words(brief, frames), frames))


@solution("measure-screen-quality", kind="evaluate", entry="measure", example={
    "brief": {"person": "Someone renewing a library card for the first time.", "purpose": "They confirm their address.", "opened_by": "They pressed Renew."},
    "frames": [{"label": "phone, 390 wide", "path": "address-390.png"}]})
@runtime_checkable
class ScreenQualityMeasuring(Protocol):
    """How well one screen serves the person who meets it: whether it is understood, how it is arranged and how it is worded."""

    def measure(self, brief: Mapping[str, str], frames: Sequence[Mapping[str, str]], ask_model: Optional[AskSeeingModel] = None) -> Dict[str, Any]: ...


@implementation("measure-screen-quality", "look-first-then-rate")
class LookFirstThenRate:
    """The person's own account of the screen, then the three questions, in one call. With no model given it returns the prompt, for a person or the caller to answer."""

    def measure(self, brief: Mapping[str, str], frames: Sequence[Mapping[str, str]], ask_model: Optional[AskSeeingModel] = None) -> Dict[str, Any]:
        held = Brief(**{f.name: str(brief.get(f.name, "")) for f in fields(Brief)})
        shown = [Frame(str(f.get("label", "")), str(f.get("path", ""))) for f in frames]
        if held.lacks() or not shown or ask_model is None:
            why = f"the brief does not state: {', '.join(held.lacks())}" if held.lacks() else "there are no pictures of the screen" if not shown else "no model was given"
            return {"rated": False, "why": why, "prompt": "" if held.lacks() or not shown else prompt(held, shown)}
        return {"rated": True, **rate(held, shown, ask_model).as_dict()}
