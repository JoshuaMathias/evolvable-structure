"""Would people who doubt it use ESOI for a case of their own, after they and their AI have looked for reasons not to? Every implementation is ONE function with this signature:

    looked(kind: str, args: dict) -> dict

``args`` is one perspective: who looks at the repository (``who``), the ``case`` they have, their ``usual_way``, their ``doubt`` and how they would test it (``tests``). The answer holds the levels that
reviewer gave (``ratings``, the statements of ``how_to_review.md``), the ``decision``, the ``feedback`` in one sentence and how many issues would stop them.

Reviewing takes a model and a copy of the repository, so it is done apart, by ``review_with_subagents.js`` (one agent for each perspective, each with a copy of its own) or by people, and
``keep_reviews.py`` keeps what they said in ``reviews.json``. An implementation module in ``impls/`` reads what was said, so a run costs nothing and gives the same number to anyone. A perspective
nobody has asked yet is an error, never a zero.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Callable, Dict

HERE = Path(__file__).resolve().parent
WEIGHTS = {"purpose": 0.5, "understood": 0.1, "works": 0.1, "changeable": 0.1, "honest": 0.1, "worth_it": 0.1}    # half for the purpose, half shared by what else it takes
FIRST = 30


class NotAsked(LookupError):
    """Nobody has looked from this perspective yet."""


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode("utf-8")).hexdigest()[:12]


def reviews() -> Dict[str, Dict[str, Any]]:
    path = HERE / "reviews.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def value(ratings: Dict[str, float]) -> float:
    """The likelihood that this person would use it and be better off, 0 to 1."""
    return round(sum(weight * ratings[name] for name, weight in WEIGHTS.items()), 4)


def one_run() -> Dict[str, Any]:
    """The thirty count together only when all looked at the same version in the same run; one asked again alone shows whether a fix helped and never replaces its result."""
    first = {i: one for i, one in reviews().items() if int(i[2:]) <= FIRST}
    mixed = len({(one["run"], one["version"]) for one in first.values()}) != 1
    return {"broken": ["the thirty come from more than one run or version, or some are missing"] if mixed or len(first) < FIRST else []}


def reader(way: str) -> Callable[[str, Dict[str, Any]], Dict[str, Any]]:
    """What the reviewers said of one way of working: ``esoi`` or ``usual_way``."""
    held = {digest(one["perspective"]): one for one in reviews().values()}

    def looked(kind: str, args: Dict[str, Any]) -> Dict[str, Any]:
        if kind == "whole":
            return one_run()
        found = held.get(digest(args))
        if found is None:
            raise NotAsked(f"{args['who']}: not asked yet, or the perspective was changed since; see review_with_subagents.js")
        mine = way == "esoi"
        return {"ratings": found[way], "decision": found["decision"] if mine else "", "feedback": found["feedback"] if mine else "", "stops": sum(one["severity"] == "stops me" for one in found["issues"]) if mine else 0}
    return looked
