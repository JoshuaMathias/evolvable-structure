"""The interface of Measure structure fit: one measuring solution that every metric can apply, so that work is judged by whether it enables progress over time as well as by its result.

Three steps, the cheapest first, and the caller supplies the model (this library calls none):

1. ``worth_rating`` says whether a rating could change anything: only for work that creates specifications or structure, or to separate results that are within a metric's noise, and only once the
   free checks that bear on it (``principles.found_by_principle``) find nothing and the brief states what is needed.
2. ``rate`` asks both questions in one call: ``prompt``, then ``read``. A person can answer the same two questions: ``fit``.
3. ``settle`` uses the answers as a gate and to settle a near tie. They are never added to a metric's score."""
from __future__ import annotations

import json
from dataclasses import dataclass, fields
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.optimization.leaderboard import rating_scale
from esoi.optimization.provide_measuring_solutions.measuring.structure_fit.principles import BELONGS, BUILDS, PRINCIPLES, Principle, found_by_principle, rated_by
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["BELONGS", "BUILDS", "Brief", "Contender", "Fit", "PRINCIPLES", "Principle", "Settled", "StructureFitMeasuring", "defined_levels_prompt", "fit", "found_by_principle", "prompt", "rate", "rated_by", "read", "settle",
           "worth_rating"]

AskModel = Callable[[str], str]     # the caller's model: a prompt in, its reply out


@dataclass(frozen=True)
class Brief:
    """What the two questions are judged from. ``exists`` holds what a search found that does the same or part of it ("nothing found for <words searched>" when it found nothing): an author who
    did not look cannot see that something is written twice, so a brief without it is not rated."""
    change: str
    places: str          # the places a change can go, and what each is for
    solution: str        # the solution it serves: purpose and scope
    next_priority: str
    exists: str

    def lacks(self) -> List[str]:
        return [f.name for f in fields(self) if not getattr(self, f.name).strip()]


@dataclass(frozen=True)
class Fit:
    """The two answers on the ``structure-fit`` scale. ``score`` orders by Belongs first and by Builds only among equals."""
    answers: Tuple[rating_scale.Answer, ...]
    score: float
    passed: bool
    why: str             # why it does not pass, or ""

    def level(self, area: str) -> Any:
        return next(a.level for a in self.answers if a.area == area)


@dataclass(frozen=True)
class Contender:
    """An implementation whose result is within the metric's noise of the best. ``tier``: the highest tier it has passed. ``fit``: ``None`` when it was not rated."""
    name: str
    tier: int
    fit: Optional[Fit] = None


@dataclass(frozen=True)
class Settled:
    """``in_use``: what those who depend on the solution get now. ``direction``: what the next work goes into."""
    in_use: str
    direction: str
    why: str


def scale() -> rating_scale.Scale:
    return rating_scale.named_scale(rating_scale.STRUCTURE_FIT_NAME)


def worth_rating(creates_structure: bool = False, within_noise: bool = False, brief: Optional[Brief] = None, findings: Iterable[str] = ()) -> Tuple[bool, str]:
    """``(whether to spend a rating, why)``. ``findings`` are those of ``esoi check`` on what changed: one that bears on where it sits or what it builds on is mended before anything is rated."""
    if not (creates_structure or within_noise):
        return False, "it creates no structure and separates no near tie, so a rating could change nothing"
    judged = set(rated_by(BELONGS) + rated_by(BUILDS))
    open_findings = [f for number, found in sorted(found_by_principle(findings).items()) if number in judged for f in found]
    if open_findings:
        return False, f"a free check already says what to mend first: {open_findings[0]}"
    if brief is not None and brief.lacks():
        return False, f"the brief does not state: {', '.join(brief.lacks())}"
    return True, "it creates structure" if creates_structure else "it separates results within the metric's noise"


def stated(brief: Brief) -> str:
    return "\n\n".join(f"{f.name.replace('_', ' ').upper()}\n{getattr(brief, f.name)}" for f in fields(brief))


def prompt(brief: Brief) -> str:
    """The one prompt that asks both questions, with what each level means in a few words. On the recorded cases it judged as well as the prompt that defines every level for each question
    (``defined_levels_prompt``), for half the words."""
    held = scale()
    asked = "\n".join(f"{area}: {question}" for area, (question, _) in zip(held.areas, held.questions))
    levels = ", ".join(f"{value:g} {held.meaning(value)}" for value in held.values)
    reply = ", ".join(f'"{area}": {{"reason": "one sentence", "level": number}}' for area in held.areas)
    return f"{stated(brief)}\n\nAnswer two questions about this change, apart from each other.\n{asked}\nLevels: {levels}.\nReply with JSON only: {{{reply}}}"


def defined_levels_prompt(brief: Brief) -> str:
    """The same two questions with every level defined for each and each part of the change named first. It is stricter and names the question at fault more surely, and it refuses more sound changes."""
    held = scale()
    levels = "\n\n".join(f"{area}: {question}\n" + "\n".join(f"- {held.label(v, area)}: {held.meaning(v, area)}" for v in held.values)
                         for area, (question, _) in zip(held.areas, held.questions))
    return (f"You rate one change to a structure.\n\nRate: {held.object}.\nJudge from: {held.domain}.\n\n{stated(brief)}\n\n"
            "Answer the two questions apart from each other: a change can be in the right place and hard to build on, or the reverse. First name each part of the change, the place whose stated purpose it "
            "matches, and what exists that already does it. Then give the level whose meaning is true. When a part is in doubt between two levels, give the lower.\n\n"
            f"{levels}\n- {rating_scale.NOT_APPLICABLE}: {held.not_applicable}\n\n"
            'Reply with JSON only: {"parts": "one line per part: its job, the place for that job, where the change puts it", '
            + ", ".join(f'"{area}": {{"reason": "one sentence naming the part that decides it", "level": <number or "n/a">}}' for area in held.areas) + "}")


def fit(given: Sequence[Tuple[object, str]]) -> Fit:
    """The rating of ``(level, reason)`` for Belongs and Builds, in that order, whoever gave them."""
    held = scale()
    answered = tuple(rating_scale.answers(held, held.questions, given))
    passed, why = rating_scale.passes(held, answered)
    return Fit(answered, rating_scale.score(held, answered) if any(a.scored for a in answered) else 0.0, passed, why)


def read(reply: str) -> Fit:
    """The rating in a model's reply, or ``ValueError`` when it holds none: a reply that cannot be read is a failed call and never a low rating."""
    start, end = reply.find("{"), reply.rfind("}")
    try:
        found = json.loads(reply[start:end + 1])
        given = [(found[area]["level"], str(found[area]["reason"])) for area in scale().areas]
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError(f"the reply holds no rating: {reply[:120]!r}") from error
    return fit(given)


def rate(brief: Brief, ask_model: AskModel, words: Callable[[Brief], str] = prompt) -> Fit:
    """One call of the caller's model. ``words``: which prompt asks (``prompt``, or ``defined_levels_prompt`` for the stricter one)."""
    if brief.lacks():
        raise ValueError(f"the brief does not state: {', '.join(brief.lacks())}")
    return read(ask_model(words(brief)))


def settle(contenders: Sequence[Contender], in_use: str) -> Settled:
    """Which of the implementations that a metric cannot tell apart is used now, and which the next work goes into. The caller has already kept only those within noise of the best.

    The one that passes with the best fit wins. When it has passed a lower tier than the one in use, it becomes the direction and the one in use stays until the new one has passed that tier. With no
    passing fit, or an equal one, what is in use stays."""
    known = {c.name: c for c in contenders}
    if in_use not in known:
        raise ValueError(f"{in_use!r}, the one in use, is not among the contenders")
    current = known[in_use]
    unrated = sorted(c.name for c in contenders if c.fit is None)
    if unrated:
        return Settled(in_use, in_use, f"not rated for structure fit: {', '.join(unrated)}")
    passing = [c for c in contenders if c.fit.passed]
    if not passing:
        return Settled(in_use, in_use, "none passes structure fit, so what is in use stays and its structure is mended first")
    best = max(passing, key=lambda c: (c.fit.score, c.name == in_use, c.tier))
    if best.name == in_use or (current.fit.passed and best.fit.score <= current.fit.score):
        return Settled(in_use, in_use, f"{in_use} has the best structure fit of the near ties")
    if best.tier < current.tier:
        return Settled(in_use, best.name, f"{best.name} has the better structure fit and has passed tier {best.tier}; {in_use} stays in use until {best.name} passes tier {current.tier}")
    return Settled(best.name, best.name, f"{best.name} has the better structure fit, and the metric does not tell them apart")


@solution("measure-structure-fit", kind="evaluate", entry="measure", example={
    "change": "A new rule is added to the shared library.", "places": "library: rules any product can use", "solution": "Check the structure: finds faults with no model",
    "next_priority": "Every fault met last month is found", "exists": "nothing found for: rule, fault"})
@runtime_checkable
class StructureFitMeasuring(Protocol):
    """How likely a change to a structure is to enable progress over time: whether it belongs where it is, and whether it makes later progress easier."""

    def measure(self, brief: Mapping[str, str], ask_model: Optional[AskModel] = None) -> Dict[str, Any]: ...


@implementation("measure-structure-fit", "two-questions-one-call")
class TwoQuestionsOneCall:
    """Both questions in one prompt to the caller's model. With no model given it returns the prompt, for a person or the caller to answer."""

    def measure(self, brief: Mapping[str, str], ask_model: Optional[AskModel] = None) -> Dict[str, Any]:
        held = Brief(**{f.name: str(brief.get(f.name, "")) for f in fields(Brief)})
        worth, why = worth_rating(creates_structure=True, brief=held)
        if not worth or ask_model is None:
            return {"rated": False, "why": why if not worth else "no model was given", "prompt": prompt(held) if worth else ""}
        found = rate(held, ask_model)
        return {"rated": True, "score": found.score, "passed": found.passed, "why": found.why, "answers": [a.as_dict() for a in found.answers]}
