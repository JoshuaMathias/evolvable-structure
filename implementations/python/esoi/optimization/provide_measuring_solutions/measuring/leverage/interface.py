"""The interface of Measure leverage: one measuring solution for any product that helps someone decide what to do, so the step with the most lasting effect is not lost behind the urgent ones.

The caller supplies the candidates and the model (this library calls none): ``rank`` asks the model to rate every candidate on the ``leverage`` scale in one call (``prompt``, then ``read``).
The model gives levels and reasons; the score and the order are computed here, so a candidate is never ranked by how it was talked about. Urgency is deliberately no part of it."""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.optimization.leaderboard import rating_scale
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["Candidate", "Leverage", "LeverageMeasuring", "prompt", "rank", "read"]

AskModel = Callable[[str], str]          # the caller's model: a prompt in, its reply out


@dataclass(frozen=True)
class Candidate:
    """One thing that could be done in the scope. ``about`` says what is known of it (what it serves, its date, how long it has waited)."""
    id: str
    text: str
    about: str = ""


@dataclass(frozen=True)
class Leverage:
    """One candidate's rating. ``why`` is one sentence in words the person can be shown; ``step`` is the next small thing to do toward it and ``within_days`` how soon it could be done."""
    candidate: Candidate
    answers: Tuple[rating_scale.Answer, ...]
    score: float
    why: str
    step: str = ""
    within_days: int = 0

    def as_dict(self) -> Dict[str, Any]:
        return {"id": self.candidate.id, "text": self.candidate.text, "score": self.score, "why": self.why, "step": self.step, "within_days": self.within_days,
                "answers": [{"area": a.area, "level": a.level, "phrase": a.phrase, "reason": a.reason} for a in self.answers]}


def scale() -> rating_scale.Scale:
    return rating_scale.named_scale(rating_scale.LEVERAGE_NAME)


def questions() -> str:
    held = scale()
    return "\n\n".join(f"{area}: {question}\n" + "\n".join(f"- {held.label(v, area)}: {held.meaning(v, area)}" for v in held.values)
                       for area, (question, _) in zip(held.areas, held.questions))


def prompt(candidates: Sequence[Candidate], context: str, language: str = "") -> str:
    """One prompt for all candidates, so they are judged against each other on the same reading of what matters."""
    held = scale()
    listed = "\n".join(f"[{n}] {c.text}" + (f" ({c.about})" if c.about else "") for n, c in enumerate(candidates, 1))
    levels = ", ".join(f'"{area}": {{"reason": "one sentence", "level": <number>}}' for area in held.areas)
    spoken = f" Write why and step in {language}." if language else ""
    return (f"You judge which of several candidate steps would change the most in the long run.\n\nJudge: {held.object}.\nJudge from: {held.domain}.\n\n"
            f"WHAT THE PERSON IS TRYING TO BRING ABOUT\n{context.strip() or 'Not stated.'}\n\nTHE CANDIDATES\n{listed}\n\n"
            "Rate every candidate on the three questions, comparing them with each other. A thing someone keeps putting off is often hard and worth much, but waiting long is not by itself a reason to rate it higher.\n\n"
            f"{questions()}\n- {rating_scale.NOT_APPLICABLE}: {held.not_applicable}\n\n"
            "For each candidate also write: why, one plain sentence to the person saying what this would change for them; step, the next small thing they could actually do toward it; "
            f"within_days, in how many days from 1 to 14 that step could reasonably be done. No dashes used as punctuation.{spoken}\n"
            f'Reply with JSON only: {{"candidates": [{{"number": 1, {levels}, "why": "", "step": "", "within_days": 7}}]}}')


def read(reply: str, candidates: Sequence[Candidate]) -> List[Leverage]:
    """The candidates rated in a model's reply, most leverage first (a tie keeps the order given). A candidate with no scored answer is left out; a reply that holds no rating at all is a ``ValueError``."""
    held = scale()
    start, end = reply.find("{"), reply.rfind("}")
    try:
        rows = json.loads(reply[start:end + 1])["candidates"]
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError(f"the reply holds no rating: {reply[:120]!r}") from error
    rated: Dict[int, Leverage] = {}
    for row in rows if isinstance(rows, list) else []:
        try:
            number = int(row["number"])
            if not 1 <= number <= len(candidates):
                continue
            answered = tuple(rating_scale.answers(held, held.questions, [(row[area]["level"], str(row[area]["reason"])) for area in held.areas]))
            days = min(14, max(1, int(row.get("within_days") or 7)))
            rated[number] = Leverage(candidates[number - 1], answered, rating_scale.score(held, answered), str(row.get("why") or "").strip(), str(row.get("step") or "").strip(), days)
        except (ValueError, KeyError, TypeError, AttributeError):
            continue          # one unreadable row does not lose the others
    if not rated:
        raise ValueError(f"the reply holds no rating: {reply[:120]!r}")
    return sorted((rated[n] for n in sorted(rated)), key=lambda one: -one.score)


def rank(candidates: Sequence[Candidate], context: str, ask_model: AskModel, language: str = "") -> List[Leverage]:
    """One call of the caller's model."""
    if not candidates:
        raise ValueError("there are no candidates to rate")
    return read(ask_model(prompt(candidates, context, language)), candidates)


@solution("measure-leverage", kind="evaluate", entry="measure", example={
    "candidates": [{"id": "a", "text": "Answer the week's mail"}, {"id": "b", "text": "Write the guide every new member asks for"}], "context": "A club that grows without its founder answering everything."})
@runtime_checkable
class LeverageMeasuring(Protocol):
    """How much each candidate step would change what matters in the long run."""

    def measure(self, candidates: Sequence[Mapping[str, str]], context: str, ask_model: Optional[AskModel] = None) -> Dict[str, Any]: ...


@implementation("measure-leverage", "rate-all-together")
class RateAllTogether:
    """Every candidate rated in one call. With no model given it returns the prompt, for a person or the caller to answer."""

    def measure(self, candidates: Sequence[Mapping[str, str]], context: str, ask_model: Optional[AskModel] = None) -> Dict[str, Any]:
        held = [Candidate(str(c.get("id", "")), str(c.get("text", "")), str(c.get("about", ""))) for c in candidates]
        if not held or ask_model is None:
            return {"rated": False, "why": "there are no candidates" if not held else "no model was given", "prompt": prompt(held, context) if held else ""}
        return {"rated": True, "ranked": [one.as_dict() for one in rank(held, context, ask_model)]}
