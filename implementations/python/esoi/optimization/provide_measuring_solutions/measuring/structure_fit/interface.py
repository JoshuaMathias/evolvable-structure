"""The interface of Measure structure fit: one measuring solution that every metric can apply, so that work is judged by whether it enables progress over time as well as by its result.

Three steps, the cheapest first, and the caller supplies the model (this library calls none):

1. ``worth_rating`` says whether a rating could change anything: only for work that creates specifications or structure, or to separate results that are within a metric's noise, and only once the
   free checks that bear on it (``principles.found_by_principle``) find nothing and the brief states what is needed.
2. ``rate`` asks both questions in one call: ``prompt``, then ``read``. A person can answer the same two questions: ``fit``.
3. ``settle`` uses the answers as a gate and to settle a near tie: the higher result wins unless a lower one with better structure is within the metric's noise. They are never added to a metric's score."""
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
NO_DIFFERENCE = 1e-9               # two results that differ by rounding only are equal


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
    """An implementation in a near tie. ``tier``: the highest tier it has passed. ``fit``: ``None`` when it was not rated. ``score``: its result on the metric. ``significantly_below``: the best result
    is significantly better than its own (the metric's exact test)."""
    name: str
    tier: int
    fit: Optional[Fit] = None
    score: float = 0.0
    significantly_below: bool = False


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


ALTERNATIVES = ("A solution may have several implementations: alternatives that its metric chooses between. Another implementation of the same solution is never a second copy, however much they share. "
                "Writing again what a different solution already does is one.")


def stated(brief: Brief) -> str:
    return "\n\n".join(f"{f.name.replace('_', ' ').upper()}\n{getattr(brief, f.name)}" for f in fields(brief))


def prompt(brief: Brief) -> str:
    """The one prompt that asks both questions, with what each level means in a few words. On the recorded cases it judged as well as the prompt that defines every level for each question
    (``defined_levels_prompt``), for half the words."""
    held = scale()
    asked = "\n".join(f"{area}: {question}" for area, (question, _) in zip(held.areas, held.questions))
    levels = ", ".join(f"{value:g} {held.meaning(value)}" for value in held.values)
    reply = ", ".join(f'"{area}": {{"reason": "one sentence", "level": number}}' for area in held.areas)
    return f"{stated(brief)}\n\nAnswer two questions about this change, apart from each other. {ALTERNATIVES}\n{asked}\nLevels: {levels}.\nReply with JSON only: {{{reply}}}"


def defined_levels_prompt(brief: Brief) -> str:
    """The same two questions with every level defined for each and each part of the change named first. It is stricter and names the question at fault more surely, and it refuses more sound changes."""
    held = scale()
    levels = "\n\n".join(f"{area}: {question}\n" + "\n".join(f"- {held.label(v, area)}: {held.meaning(v, area)}" for v in held.values)
                         for area, (question, _) in zip(held.areas, held.questions))
    return (f"You rate one change to a structure.\n\nRate: {held.object}.\nJudge from: {held.domain}.\n\n{stated(brief)}\n\n"
            f"{ALTERNATIVES}\n\n"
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


def settle(contenders: Sequence[Contender], in_use: str, variation: Optional[float] = None) -> Settled:
    """Which implementation is used now, and which the next work goes into. ``variation``: the metric's measured run-to-run variation (the same implementation run more than once), ``None`` when never measured.

    The higher score wins, however small its lead. One exception: a lower-scoring implementation with better structure wins when the best result is not significantly better than it and leads by no more than
    ``variation``. Better structure means it passes the gate and the higher one does not, or both pass and it fits better. Structure separates equal scores too, and is never added to a score. A winner that
    has passed a lower tier than the one in use becomes the direction, and the one in use stays until the winner has passed that tier. ``contenders`` are given in the order that separates what this does not."""
    known = {c.name: c for c in contenders}
    if in_use not in known:
        raise ValueError(f"{in_use!r}, the one in use, is not among the contenders")
    current = known[in_use]

    def structure(c: Contender) -> Tuple[bool, float]:
        return (True, c.fit.score) if c.fit is not None and c.fit.passed else (False, 0.0)

    best_score = max(c.score for c in contenders)
    top = [c for c in contenders if best_score - c.score <= NO_DIFFERENCE]
    unrated = sorted(c.name for c in contenders if c.fit is None)
    chosen = max(top, key=lambda c: (structure(c), c.name == in_use))
    why = f"{chosen.name} has the highest result"
    if len(top) > 1:
        equal = [c for c in top if structure(c) == structure(chosen)]
        why = f"equal results, and {chosen.name} " + ("has the better structure" if len(equal) == 1 else "stays, since structure is equal too" if chosen.name == in_use else "comes first, since structure is equal too")
    if unrated:
        chosen = next((c for c in top if c.name == in_use), top[0])
        why = f"{chosen.name} has the highest result; structure could not be applied: not rated for structure fit: {', '.join(unrated)}"
    else:
        better = [c for c in contenders if c not in top and structure(c) > structure(chosen)]
        near = [c for c in better if variation is not None and not c.significantly_below and best_score - c.score <= variation + NO_DIFFERENCE]
        if near:
            found = max(near, key=lambda c: (structure(c), c.score, c.name == in_use))
            why = f"{found.name} has better structure than {chosen.name}, whose lead is not significant and within the metric's run-to-run variation ({variation:.3g})"
            chosen = found
        elif better and variation is None:
            why += "; structure could not be applied: the metric's run-to-run variation was never measured (run one implementation twice)"
    if chosen.name != in_use and chosen.tier < current.tier:
        return Settled(in_use, chosen.name, f"{why}; it has passed tier {chosen.tier}, so {in_use} stays in use until {chosen.name} passes tier {current.tier}")
    return Settled(chosen.name, chosen.name, why)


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
