"""A rating scale whose every value is defined, and ratings given as answers on it (the skill's principle 10: "the meaning of every rating value
must be specified"; the owner, 2026-12-12: an AI never gives a number whose meaning the metric does not define).

Wherever a judgement becomes a number (a tier 1 rating, a judged case, a graded piece of evidence), the number is never written directly. The
metric names a scale, and each answer is one of the scale's levels with a reason:

* ``default``: ESOI's five levels for a "How likely would ..." question (``DEFAULT``, scope ``DEFAULT_SCOPE``), a starting point only.
* a path to a CSV file, relative to the project root, with ``value,meaning`` rows;
* or text that defines each value in the form ``<value> means <meaning>``, separated by ``;`` (as a metric's ``scale=`` usually is).

A scale that defines fewer than two values defines nothing a number can be read against, and is refused. Every rating has a scope (the owner,
2026-12-12), written as what psychometrics asks of a rating scale:

* ``construct``: the quality judged (what the number is a measure of);
* ``object``: what one rating is of (one implementation, one dimension of one project);
* ``domain``: what evidence the rater may use and what is out of bounds;
* and the levels, each an anchor that describes the whole construct at that level for the object (holistic), not one facet of it.

Write them as ``construct: ...; object: ...; domain: ...;`` before the levels (or ``construct``, ``object`` and ``domain`` rows in a CSV). A
scale with none is refused; one written before these parts existed (a ``scope:`` or the text before its first value) reads as its construct,
and ``problem`` (rule S32) asks for the object and the domain. Reliability is read from the ratings people override (``agreement`` in
``tier_one``); validity is what the tiers above test, since a passed higher tier overrides tier 1.

How many levels a scale has is a decision of the metric, made by what selection needs (the owner, 2026-12-12): the fewest levels that
separate the implementations it must choose between. Too few, and implementations that differ land on one level, so the rating cannot
choose; too many, and the levels claim a precision no rater applies reliably, so the score carries noise. ``ties`` finds the first case in the
ratings themselves: implementations of one solution answered at the same level on every question, which is where a level needs splitting. ``answer`` checks one answer, and
``score`` turns the answers into the number, each level placed on 0 to 1 by its position between the lowest and highest defined value and
weighted as the question says, so the number is always computed from defined levels and their reasons are kept beside it."""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

DEFAULT_NAME = "default"
DEFAULT_CONSTRUCT = ("how likely the implementation brings about the whole of what the question names (the metric's purpose, a problem solved or "
                     "an ideal reached) for the solution it implements")
DEFAULT_OBJECT = "one implementation of the solution, as its specification describes it, before it is built or run"
DEFAULT_DOMAIN = ("the records the brief shows (the intent, the solution with its problems and ideals, the record rated, the metric); not results, "
                  "code or anything outside the brief")
DEFAULT_SCOPE = f"{DEFAULT_CONSTRUCT}; object: {DEFAULT_OBJECT}; domain: {DEFAULT_DOMAIN}"
DEFAULT: Dict[float, str] = {
    0.0: "It certainly would not: taken as a whole, its specification rules out what the question names.",
    0.25: "Unlikely: taken as a whole, its specification gives more reasons it would fall short of what the question names than reach it.",
    0.5: "As likely as not: taken as a whole, its specification gives no reason either way, or equal reasons each way.",
    0.75: "Likely: taken as a whole, its specification gives more reasons it would reach what the question names than fall short, and "
          "nothing rules it out.",
    1.0: "It certainly would: its specification commits to the whole of what the question names, and nothing stands in the way.",
}
SCOPE = re.compile(r"^\s*scope\s*:\s*([^;]+)", re.I)
PART = re.compile(r"(?:^|;)\s*(construct|object|domain)\s*:\s*([^;]+)", re.I)
PARTS = ("construct", "object", "domain")
DEFINED = re.compile(r"(?:^|;)\s*(?:a\s+)?(-?\d+(?:\.\d+)?)\s+means\s+([^;]+)", re.I)


class ScaleError(ValueError):
    """A scale that does not define its values, or an answer that is not one of them."""


@dataclass(frozen=True)
class Scale:
    levels: Tuple[Tuple[float, str], ...]   # (value, meaning), lowest first
    source: str = DEFAULT_NAME
    construct: str = DEFAULT_CONSTRUCT      # the quality judged
    object: str = DEFAULT_OBJECT            # what one rating is of
    domain: str = DEFAULT_DOMAIN            # what evidence counts and what is out of bounds

    @property
    def scope(self) -> str:
        """The construct, object and domain together: what every level describes the whole of."""
        return "; ".join(f"{name}: {text}" for name, text in (("construct", self.construct), ("object", self.object), ("domain", self.domain)) if text)

    def missing(self) -> List[str]:
        return [name for name in PARTS if not getattr(self, name)]

    @property
    def values(self) -> List[float]:
        return [v for v, _ in self.levels]

    def meaning(self, value: float) -> str:
        found = next((m for v, m in self.levels if abs(v - value) < 1e-9), None)
        if found is None:
            raise ScaleError(f"{value:g} is not a value this scale defines ({', '.join(f'{v:g}' for v in self.values)})")
        return found

    def position(self, value: float) -> float:
        """A defined value placed on 0 to 1 between the lowest and the highest defined value."""
        self.meaning(value)
        low, high = self.values[0], self.values[-1]
        return (value - low) / (high - low)

    def text(self) -> str:
        """The scale as a reader or a rater sees it: its scope, then every value and what it means for the whole of that scope."""
        head = [f"Construct (what is judged): {self.construct}", f"Object (what one rating is of): {self.object or 'not stated'}",
                f"Domain (what counts, what is out of bounds): {self.domain or 'not stated'}", "Levels (each describes the whole construct):"]
        return "\n".join(head + [f"- {v:g}: {m}" for v, m in self.levels])


def parse(spec: str, root: Optional[Path] = None) -> Scale:
    """The scale a metric's ``scale=`` names (see the module docstring), or ``ScaleError`` when it does not define its values."""
    spec = (spec or "").strip()
    if not spec or spec == DEFAULT_NAME:
        return Scale(tuple(sorted(DEFAULT.items())), DEFAULT_NAME)
    path = (Path(root) / spec) if root and not Path(spec).is_absolute() else Path(spec)
    if spec.endswith(".csv") and path.is_file():
        with open(path, newline="", encoding="utf-8-sig") as fh:
            rows = [r for r in csv.DictReader(fh) if (r.get("value") or "").strip()]
        named = {r["value"].strip().lower(): (r.get("meaning") or "").strip() for r in rows if not re.fullmatch(r"-?\d+(\.\d+)?", r["value"].strip())}
        parts = {k: named[k] for k in PARTS if named.get(k)}
        scope = named.get("scope", "")
        found = {float(r["value"]): (r.get("meaning") or "").strip() for r in rows if re.fullmatch(r"-?\d+(\.\d+)?", r["value"].strip())}
        source = spec
    else:
        found = {float(v): m.strip().rstrip(".") for v, m in DEFINED.findall(spec)}
        parts = {k.lower(): v.strip() for k, v in PART.findall(spec)}
        written = SCOPE.match(spec)
        before = re.split(r"(?:^|;)\s*(?:a\s+)?-?\d+(?:\.\d+)?\s+means\s", spec, maxsplit=1, flags=re.I)[0]
        scope = "" if parts else (written.group(1) if written else before).strip().strip(";").strip()
        source = "the metric's scale text"
    if any(not m for m in found.values()):
        raise ScaleError(f"{source}: a value has no meaning written")
    if len(found) < 2:
        raise ScaleError("the scale defines fewer than two values: write `default`, a CSV of value,meaning rows, or `<value> means <meaning>` "
                         "for every value")
    construct = parts.get("construct") or scope
    if not construct:
        raise ScaleError("the scale states no scope: write `construct: <the quality judged>; object: <what one rating is of>; domain: <what "
                         "evidence counts and what is out of bounds>;` before its values (or those rows in a CSV), so every value can describe "
                         "the whole of it")
    return Scale(tuple(sorted(found.items())), source, construct, parts.get("object", ""), parts.get("domain", ""))


def problem(spec: str, root: Optional[Path] = None) -> str:
    """What is wrong with a scale, or an empty string: values or a construct missing, or the object or the domain not stated."""
    try:
        scale = parse(spec, root)
    except (ScaleError, ValueError) as exc:
        return str(exc)
    if scale.missing():
        return (f"the scale states no {' and no '.join(scale.missing())}: write `object: <what one rating is of>; domain: <what evidence counts "
                "and what is out of bounds>;` beside its construct, so a rater knows what is rated and from what")
    return ""


@dataclass(frozen=True)
class Answer:
    question: str
    weight: float
    level: float
    meaning: str
    reason: str

    scope: str = ""

    def as_dict(self) -> Dict[str, object]:
        return dict(question=self.question, weight=self.weight, level=self.level, meaning=self.meaning, reason=self.reason, scope=self.scope)


def answer(scale: Scale, question: str, weight: float, level: float, reason: str) -> Answer:
    """One answer: a level the scale defines and the reason for it (a number with no reason is not an answer)."""
    if not (reason or "").strip():
        raise ScaleError(f"the answer to {question!r} gives no reason for its level")
    return Answer(question, weight, float(level), scale.meaning(float(level)), reason.strip(), scale.scope)


def answers(scale: Scale, asked: Sequence[Tuple[str, float]], given: Sequence[Tuple[float, str]]) -> List[Answer]:
    """One answer per question asked, in order: ``given`` is ``(level, reason)`` for each."""
    if len(given) != len(asked):
        raise ScaleError(f"{len(given)} answers for {len(asked)} questions; answer every question")
    return [answer(scale, q, w, level, reason) for (q, w), (level, reason) in zip(asked, given)]


def score(scale: Scale, given: Sequence[Answer]) -> float:
    """The number the answers come to: each level's position on the scale, weighted by its question."""
    total = sum(a.weight for a in given)
    if not given or total <= 0:
        raise ScaleError("no weighted answers to score")
    return round(sum(a.weight * scale.position(a.level) for a in given) / total, 4)


def ties(rated: Dict[str, Sequence[Answer]]) -> List[Tuple[str, ...]]:
    """Groups of two or more implementations (``{arm: its answers}``) answered at the same level on every question: the scale did not
    distinguish them, so it cannot choose between them."""
    groups: Dict[Tuple, List[str]] = {}
    for arm, given in rated.items():
        groups.setdefault(tuple((a.question, a.level) for a in given), []).append(arm)
    return [tuple(sorted(arms)) for arms in groups.values() if len(arms) > 1]
