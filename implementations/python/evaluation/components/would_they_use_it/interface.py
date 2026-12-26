"""With how many people of very different kinds, who try ESOI for a real task of their own, does it not fail? Every implementation is ONE function with this signature:

    looked(kind: str, args: dict) -> dict

The kinds of cases:

* ``seat``: one person of the last round with that many people (``gate``: 3, 10, 30 or 100). The answer says whether ESOI failed with them, what decided it and how many findings are to change (``rule.py``).
  This decides the metric.
* ``fewer``: whether the first thirty of the hundred brought fewer new findings per person than the thirty before them.
* ``known``: whether every finding to change so far was checked again after its fix, and the tests it names pass.
* ``perspective``: the older question, whether that person would use it. It stays as a second number and decides nothing (``how_to_rate.md``).
* ``whole``: whether the thirty of the second number come from one run.

Reviewing takes people, or agents playing them, and a copy of the repository, so it is done apart (``how_to_run_a_round.md``). ``rounds.py`` keeps each round in ``rounds/`` and ``keep_reviews.py`` the
second number in ``reviews.json``. An implementation module in ``impls/`` reads what was said, so a run costs nothing and gives the same number to anyone. A person nobody has asked yet is an error, never a zero.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable, Dict, List

from would_they_use_it import rule

HERE = Path(__file__).resolve().parent
PYTHON = HERE.parents[2]
WEIGHTS = {"purpose": 0.5, "understood": 0.1, "works": 0.1, "changeable": 0.1, "honest": 0.1, "worth_it": 0.1}    # half for the purpose, half shared by what else it takes
FIRST = 30


class NotAsked(LookupError):
    """Nobody has looked from this perspective yet."""


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode("utf-8")).hexdigest()[:12]


def reviews() -> Dict[str, Dict[str, Any]]:
    path = HERE / "reviews.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def rounds(folder: Path = HERE / "rounds") -> List[rule.Round]:
    """Every round kept, in the order they were run."""
    return sorted((json.loads(path.read_text(encoding="utf-8")) for path in folder.glob("*.json")), key=lambda one: one["round"])


def value(ratings: Dict[str, float]) -> float:
    """The likelihood that this person would use it and be better off, 0 to 1."""
    return round(sum(weight * ratings[name] for name, weight in WEIGHTS.items()), 4)


def one_run() -> Dict[str, Any]:
    """The thirty count together only when all looked at the same version in the same run; one asked again alone shows whether a fix helped and never replaces its result."""
    first = {i: one for i, one in reviews().items() if int(i[2:]) <= FIRST}
    mixed = len({(one["run"], one["version"]) for one in first.values()}) != 1
    return {"broken": ["the thirty come from more than one run or version, or some are missing"] if mixed or len(first) < FIRST else []}


def tests_that_fail(names: List[str]) -> List[str]:
    """Run the tests that fixes are checked by, all at once; when something fails, the last lines say what."""
    if not names:
        return []
    ran = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *names], cwd=PYTHON, capture_output=True, text=True, env={**os.environ, "PYTHONPATH": str(PYTHON), "PYTHONDONTWRITEBYTECODE": "1"})
    return ran.stdout.strip().splitlines()[-5:] if ran.returncode else []


def known(held: List[rule.Round], run_tests: Callable[[List[str]], List[str]] = tests_that_fail) -> Dict[str, Any]:
    """What earlier rounds found: how much of it was checked again after its fix, by a test of the package or by somebody who read it."""
    found = [one for each in held for person in each["people"] for one in person["findings"] if rule.to_change(one)]
    tests = sorted({one["recheck"][5:].strip() for one in found if one.get("recheck", "").startswith("test:")})
    return {"of": len(found), "open": [one["id"] for one in found if not one.get("recheck")], "tests": len(tests), "failing": run_tests(tests)}


def last_round(held: List[rule.Round], gate: int) -> Dict[str, Any]:
    """The last round with ``gate`` people and its result. Rounds that broke their order, and a void round, are errors: they say nothing."""
    if problems := rule.replay(held).problems:
        raise ValueError("; ".join(problems))
    asked = [one for one in held if one["gate"] == gate]
    if not asked:
        raise NotAsked(f"No round with {gate} people yet; see how_to_run_a_round.md")
    last = asked[-1]
    if rule.is_void(last):
        raise NotAsked(f"Round {last['round']} is void: most of its hidden faults were missed, so it says nothing. Ask {gate} other people")
    thirty = next((one for one in reversed(held[:held.index(last)]) if one["gate"] == 30 and not rule.is_void(one)), None)
    return {"people": last["people"], "result": {**rule.round_result(last, thirty), "number": last["round"], "version": last["version"]}}


def seat(held: List[rule.Round], gate: int, number: int) -> Dict[str, Any]:
    """One person of the last round with ``gate`` people."""
    last = last_round(held, gate)
    person = last["people"][number - 1]
    return {**rule.person_result(person), "id": person["id"], "round": last["result"]}


def reader(way: str) -> Callable[[str, Dict[str, Any]], Dict[str, Any]]:
    """What was said of one way of working: ``esoi`` or ``usual_way``. Only ESOI is tried in rounds."""
    held = {digest(one["perspective"]): one for one in reviews().values()}

    def looked(kind: str, args: Dict[str, Any]) -> Dict[str, Any]:
        mine = way == "esoi"
        if kind == "whole":
            return one_run()
        if kind in ("seat", "known", "fewer") and not mine:
            raise NotAsked("Only ESOI is tried in rounds. The usual way has the second number alone: --only \"P-*\"")
        if kind == "known":
            return known(rounds())
        if kind == "fewer":
            return last_round(rounds(), 100)["result"]
        if kind == "seat":
            return seat(rounds(), args["gate"], args["seat"])
        found = held.get(digest(args))
        if found is None:
            raise NotAsked(f"{args['who']}: not asked yet, or the perspective was changed since; see review_with_subagents.js")
        return {"ratings": found[way], "decision": found["decision"] if mine else "", "feedback": found["feedback"] if mine else "", "stops": sum(one["severity"] == "stops me" for one in found["issues"]) if mine else 0}
    return looked
