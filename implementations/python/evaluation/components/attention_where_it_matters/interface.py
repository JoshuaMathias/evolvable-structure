"""Does the help put a person's attention where it is most useful, now and after something changes? Every implementation is ONE function with this signature:

    helped(kind: str, args: dict) -> dict

``args`` is one perspective: who asks (``who``), what about, what they ask, what changes later, how they do it now and what they doubt. The answer holds the levels that perspective's own judge gave
(``ratings``, the questions of ``how_to_rate.md``), its ``feedback`` in one sentence and ``earlier_guide`` (whether the help was given with a guide that has changed since).

Helping and judging take a model, so they are done apart, by ``judge_with_subagents.js`` (agents of a coding assistant, one judge for each perspective, who isn't told which helper is which) or by people,
and ``keep_judgements.py`` keeps what they said in ``judgements.json`` and ``answers.json``. An implementation module in ``impls/`` reads what was said of one helper, so a run costs nothing and gives the
same number to anyone. A perspective nobody has judged yet is an error, never a zero.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Callable, Dict

HERE = Path(__file__).resolve().parent
GUIDE = HERE.parents[4] / "docs/how-to/help-someone-see-what-to-do-next.md"
WEIGHTS = {"purpose": 0.5, "next_step": 0.1, "goes_on": 0.1, "held_for_me": 0.1, "lasts": 0.1, "ready": 0.1}    # as for an idea: half for the purpose, half shared by the problems and ideals of the solution
WORDS = {"message": 200, "kept": 250}
HELPERS = {"esoi": "An AI applying ESOI", "plain": "The same AI without ESOI", "generic": "A pep talk that fits anyone"}


class NotJudged(LookupError):
    """Nobody has judged the help from this perspective yet."""


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def guide_now() -> str:
    return digest(GUIDE.read_text(encoding="utf-8")) if GUIDE.is_file() else ""


def judgements() -> Dict[str, Dict[str, Any]]:
    path = HERE / "judgements.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def value(ratings: Dict[str, Any]) -> float:
    """The likelihood that the help does what it is for, 0 to 1."""
    return round(sum(weight * ratings[question] for question, weight in WEIGHTS.items()), 4)


def limits(helper: str, check: str) -> Dict[str, Any]:
    """Whether every kept answer of a helper holds to what the help was asked to be, with the first that doesn't."""
    if check == "one-run":    # a perspective judged again alone shows whether a fix helped; it never replaces its result in a whole run
        said = judgements()
        first = {i: one for i, one in said.items() if int(i[2:]) <= 30}
        mixed = len({one["run"] for one in first.values()}) > 1 or len({one["guide"] for one in said.values()}) > 1
        return {"broken": ["the thirty come from more than one run, or the guide differs"] if mixed or len(first) < 30 else [], "of": 1}
    path = HERE / "answers.json"
    given = {i: one[helper] for i, one in json.loads(path.read_text(encoding="utf-8")).items() if helper in one} if path.is_file() else {}
    if helper != "generic" and not given:
        raise NotJudged("no help is kept yet; see judge_with_subagents.js")

    def broken(one: Dict[str, Any]) -> bool:
        parts = [one["first"], one["second"]]
        if check == "length":
            return any(len(part["message"].split()) > 1.1 * WORDS["message"] or len(part["kept"].split()) > 1.1 * WORDS["kept"] for part in parts)    # a tenth over is a way of counting
        if check == "no-method-named":
            return any(re.search(r"\bESOI\b|evolvable structure", part["message"] + part["kept"], re.IGNORECASE) for part in parts)
        return not all(part["message"].strip() for part in parts)
    return {"broken": sorted(i for i, one in given.items() if broken(one)), "of": len(given)}


def reader(helper: str) -> Callable[[str, Dict[str, Any]], Dict[str, Any]]:
    held, now = {digest(json.dumps(one["perspective"], sort_keys=True)): one for one in judgements().values()}, guide_now()

    def helped(kind: str, args: Dict[str, Any]) -> Dict[str, Any]:
        if kind == "limits":
            return limits(helper, args["check"])
        found = held.get(digest(json.dumps(args, sort_keys=True)))
        if found is None:
            raise NotJudged(f"{args['who']}: not judged yet, or the perspective was changed since; see judge_with_subagents.js")
        return {"ratings": found["ratings"][helper], "feedback": found["feedback"] if helper == "esoi" else "", "earlier_guide": helper == "esoi" and found["guide"] != now}
    return helped
