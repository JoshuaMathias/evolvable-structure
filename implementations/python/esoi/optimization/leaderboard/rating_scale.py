"""Rating scales whose every value is defined, and ratings given as answers on them (the skill's principle 10: "the meaning of every rating value
must be specified"; the owner, 2026-12-12: no number whose meaning the metric does not define, ever given directly).

A scale states what psychometrics asks of a rating scale, then its levels, as ``;``-separated parts, each part one of:

* ``construct: <the quality judged>``, ``object: <what one rating is of>``, ``domain: <what evidence counts and what is out of bounds>``;
* ``levels because: <why this many levels: the distinctions between implementations that each boundary changes in selection>``;
* ``direction: higher is better`` (the default) or ``direction: lower is better``;
* ``<value> means <the whole construct at that level, for the object>``, one per value (an anchor), and ``n/a means <...>`` for the
  unscored answer "the domain says too little to judge", which no score counts;
* ``questions: <question> = <weight>, <question> = <weight>`` with ``weights because: <why those weights>``, when the metric rates its own
  questions, ``questions: case kinds`` for one question per kind of case of the metric's component weighted by its share of the cases (the
  efficient choice when the levels describe a share of the cases), or ``questions: cases`` for one per case (otherwise ESOI's default
  questions apply, ``DEFAULT_QUESTIONS_BECAUSE``);
* ``pass: <value>``: the level the weighted answers must reach on balance (their weighted rank position at least that level's position), and
  ``floor: <value>``: the level no single answer may fall below, so a weak answer cannot hide in the average. Both are defined levels, never
  free numbers. A rating with any ``n/a`` answer cannot pass: it means "cannot judge yet".

The same parts can be rows of a CSV (``value,meaning``: ``construct``, ``object``, ... or a number). ``default`` is ESOI's scale for a
"How likely would ..." question about an implementation's specification (``DEFAULT_SPEC``); ``metric-fit`` is the scale for a metric's metric
(``METRIC_FIT_SPEC``); ``specification-quality`` is the root scale for any specification record (``SPECIFICATION_QUALITY_SPEC``). A named scale may add parts after it (``default; pass: 0.75``). Every part not recognised is refused, as are duplicate values: a scale is read exactly or not at all.

How many levels: the fewest that separate the implementations selection must choose between (the owner, 2026-12-12). Too few and
implementations that differ share a level; too many and the levels claim a precision no rater applies reliably. ``ties`` finds the first in the
ratings. A score is computed, never given: each answer's level is placed by its rank among the scale's levels (0 for the worst, 1 for the best,
in the stated direction, the levels taken as equally spaced in rank, whatever numbers name them), and the questions' declared weights combine
them."""
from __future__ import annotations

import csv
import math
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

DEFAULT_NAME = "default"
METRIC_FIT_NAME = "metric-fit"
SPECIFICATION_QUALITY_NAME = "specification-quality"
NOT_APPLICABLE = "n/a"
NUMBER = re.compile(r"^-?\d+(?:\.\d+)?$")
LEVEL = re.compile(r"^(?:a\s+)?(-?\d+(?:\.\d+)?|n/a)\s+means\s+(.+)$", re.I | re.S)
KEYED = re.compile(r"^(construct|object|domain|levels because|direction|questions|weights because|pass|floor|scope)\s*:\s*(.+)$", re.I | re.S)
QUESTION = re.compile(r"\s*(.+?)\s*=\s*(\d+(?:\.\d+)?)\s*(?:,|$)", re.S)
PARTS = ("construct", "object", "domain")

DEFAULT_SPEC = (
    "construct: how likely the implementation brings about the whole of what the question names (the metric's purpose, a problem solved or "
    "an ideal reached) for the solution it implements, judged by how fully its specification provides for it; "
    "object: one implementation of the solution, as its specification describes it, before it is built or run; "
    "domain: the records the brief shows (the intent, the solution with its problems and ideals, the record rated, the metric), and not results, "
    "code, run status or anything outside the brief; "
    "levels because: five levels separate what changes which implementation is worth building first: nothing provided, a part provided, a "
    "plausible whole with a major part open, a concrete whole with details open, and a concrete whole with its working shown, and a finer split "
    "is a precision a reading of a specification does not support; "
    "direction: higher is better; "
    "0 means its specification leaves out or contradicts what the question names: nothing in it would bring that about; "
    "0.25 means its specification touches what the question names only in part or in passing, with no mechanism for the rest; "
    "0.5 means its specification gives a plausible mechanism for what the question names, but a major part of it is left open; "
    "0.75 means its specification gives a concrete mechanism for every part of what the question names, and only details are left open; "
    "1 means its specification gives a concrete mechanism for every part of what the question names and shows, within the domain, why it works; "
    "n/a means the records in the domain say too little about what the question names to judge it")

METRIC_FIT_SPEC = (
    "construct: how validly the metric measures what its solution needs: the whole of the solution's purpose covered, resistant to being won "
    "without doing the job, and on cases like the ones the solution meets; "
    "object: one metric record, with its cascade, cases, case sources and the status of its stages; "
    "domain: the metric record, its solution's records, its cascade and the recorded status and counts of its runs, and not the implementations' "
    "code or anything outside the brief; "
    "levels because: four levels separate what changes whether a metric can be trusted to choose, each boundary one test: whether its design "
    "measures what the solution needs at all, whether it measures all of it and closes the ways to win without the job, and whether runs on "
    "representative cases show it, and a finer split is a precision a reading of a metric does not support; "
    "direction: higher is better; "
    "0 means its design measures something other than what its solution needs, or can be won without doing the job; "
    "0.33 means its design measures part of what its solution needs: a major part of the purpose is not measured, or a way to score well "
    "without doing that part of the job is open; "
    "0.67 means its design measures the whole of what its solution needs and closes the ways to score well without doing the job, and no "
    "recorded run is on cases representative of the ones the solution meets (fixtures, a synthetic repository or proxies mined from history "
    "are not representative); "
    "1 means its design measures the whole of what its solution needs and closes the ways to score well without doing the job, and recorded "
    "runs on cases representative of the ones the solution meets show it working; "
    "n/a means the records in the domain say too little about the metric to judge it; "
    "questions: How validly does the metric measure what its solution needs (its purpose covered, resistant to being won without doing the "
    "job, on cases like the ones the solution meets)? = 1; "
    "weights because: one question, because each level already describes the whole of validity, and a metric weak on any one facet chooses "
    "wrongly whatever the others hold, so the facets are judged together rather than averaged; "
    "pass: 0.67")

SPECIFICATION_QUALITY_SPEC = (
    "construct: how fully the specification has what the question asks for; "
    "object: one specification record of any type (intent, problem, ideal, solution, implementation or metric), before anything is built, "
    "chosen or measured from it; "
    "domain: the record, the records it links to, the template's questions for its type, the skill's principles (which decide what is "
    "worth specifying and where to stop) and the owner's own words where the brief shows them, and not code, results or anything "
    "outside the brief; "
    "levels because: five levels separate what the writer does next: start again from the owner's words, supply most of it, mend the "
    "part that falls short, build on it and tighten the wording when next touched, or leave it alone, and a finer split is a precision "
    "a reading does not support; "
    "direction: higher is better; "
    "0 means it contradicts what the question asks for, or lacks it; "
    "0.25 means it has what the question asks for only in small part; "
    "0.5 means it has most of what the question asks for, and a part of it falls short; "
    "0.75 means it has all of what the question asks for, and only the wording could be tighter; "
    "1 means it has all of what the question asks for, and no wording could be tighter or more exact; "
    "n/a means neither the owner's words nor the records it links to say what is meant for this record; "
    "questions: How likely would the specification achieve the purpose of this metric with a scientist's precision: does each field "
    "answer its template question with all its owner means, and nothing its owner did not mean? = 0.5, "
    "How likely would the specification solve this problem (intent lost in its specification) with a poet's efficiency: is every sentence "
    "specific to this intent, with none a reader could drop? = 0.25, "
    "How likely would the specification bring about this ideal (exact specification) with a teacher's clarity: would a reader who was not "
    "there act on this record and its links alone, as its owner would want? = 0.25; "
    "weights because: ESOI's default split, half on the metric's purpose and half shared by the one problem and the one ideal of the "
    "metric's solution, with each question asking for one quality of the skill's principle 13 (precision, efficiency, clarity) so that "
    "none is rated twice, and the floor at the pass level because only all three together achieve pragmatic understanding; "
    "pass: 0.75; floor: 0.75")

DEFAULT_QUESTIONS_BECAUSE = ("the purpose question carries half the weight because the metric's purpose is what selection serves; the other "
                             "half is shared equally by the solution's problems and ideals, which no record ranks against each other")
NAMED = {DEFAULT_NAME: DEFAULT_SPEC, METRIC_FIT_NAME: METRIC_FIT_SPEC, SPECIFICATION_QUALITY_NAME: SPECIFICATION_QUALITY_SPEC}


class ScaleError(ValueError):
    """A scale that does not define what it must, or an answer that is not one of its levels."""


@dataclass(frozen=True)
class Scale:
    levels: Tuple[Tuple[float, str], ...]   # (value, meaning), worst first in the stated direction
    source: str = DEFAULT_NAME
    construct: str = ""
    object: str = ""
    domain: str = ""
    levels_because: str = ""
    lower_is_better: bool = False
    not_applicable: str = ""                # the meaning of n/a, or "" when the scale has none
    questions: Tuple[Tuple[str, float], ...] = ()
    weights_because: str = ""
    pass_level: Optional[float] = None
    floor_level: Optional[float] = None

    @property
    def values(self) -> List[float]:
        return [v for v, _ in self.levels]

    @property
    def scope(self) -> str:
        return "; ".join(f"{name}: {text}" for name, text in (("construct", self.construct), ("object", self.object), ("domain", self.domain)) if text)

    def missing(self) -> List[str]:
        return [name for name in PARTS + ("levels because",) if not getattr(self, name.replace(" ", "_"))]

    def meaning(self, value) -> str:
        if isinstance(value, str) and value.strip().lower() == NOT_APPLICABLE:
            if not self.not_applicable:
                raise ScaleError("this scale defines no n/a level")
            return self.not_applicable
        found = next((m for v, m in self.levels if abs(v - float(value)) < 1e-9), None)
        if found is None:
            raise ScaleError(f"{value} is not a value this scale defines ({', '.join(f'{v:g}' for v in self.values)})")
        return found

    def position(self, value: float) -> float:
        """A defined value placed by its rank among the levels: 0 for the worst, 1 for the best."""
        self.meaning(value)
        rank = next(i for i, (v, _) in enumerate(self.levels) if abs(v - float(value)) < 1e-9)
        return rank / (len(self.levels) - 1)

    def text(self) -> str:
        """The scale as a rater or reader sees it: what is judged, of what, from what, and every level."""
        lines = [f"Construct (what is judged): {self.construct}", f"Object (what one rating is of): {self.object or 'not stated'}",
                 f"Domain (what counts, what is out of bounds): {self.domain or 'not stated'}",
                 f"Why these levels: {self.levels_because or 'not stated'}",
                 "Levels (each describes the whole construct, worst first):"]
        lines += [f"- {v:g}: {m}" for v, m in self.levels]
        if self.not_applicable:
            lines.append(f"- n/a (not scored): {self.not_applicable}")
        if self.pass_level is not None:
            lines.append(f"Passes when the weighted answers reach, on balance, level {self.pass_level:g} ({self.meaning(self.pass_level)})"
                         + (f", with no answer below level {self.floor_level:g} ({self.meaning(self.floor_level)})" if self.floor_level is not None else "")
                         + ", and no answer n/a")
        return "\n".join(lines)


def split_parts(spec: str) -> List[str]:
    return [p.strip() for p in spec.split(";") if p.strip()]


def read_csv_parts(path: Path) -> List[str]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = [r for r in csv.DictReader(fh) if (r.get("value") or "").strip()]
    out = []
    for r in rows:
        value, meaning = r["value"].strip(), (r.get("meaning") or "").strip()
        out.append(f"{value} means {meaning}" if NUMBER.match(value) or value.lower() == NOT_APPLICABLE else f"{value}: {meaning}")
    return out


def parse_questions(text: str) -> Tuple[Tuple[str, float], ...]:
    """``<question> = <weight>, <question> = <weight>``: each question ends at the ``= <number>`` that weighs it, so commas and numbers inside a
    question's text stay part of it."""
    found, at = [], 0
    for match in QUESTION.finditer(text):
        if match.start() != at:
            break
        found.append((match.group(1).strip().lstrip(",").strip(), float(match.group(2))))
        at = match.end()
    if not found or text[at:].strip():
        raise ScaleError(f"questions: {text[at:at + 60]!r} is not `<question> = <weight>, ...`")
    return tuple(found)


def parse(spec: str, root: Optional[Path] = None) -> Scale:
    """The scale a metric names (see the module docstring), or ``ScaleError`` when anything in it is not read exactly."""
    spec = (spec or "").strip() or DEFAULT_NAME
    head, _, rest = spec.partition(";")
    name = head.strip() if head.strip() in NAMED else ""
    text = NAMED[name] + (f"; {rest}" if rest.strip() else "") if name else spec   # a named scale may add parts: `default; pass: 0.75`
    path = (Path(root) / spec) if root and not Path(spec).is_absolute() else Path(spec)
    parts = read_csv_parts(path) if spec.endswith(".csv") and path.is_file() else split_parts(text)
    source = name or (spec if spec.endswith(".csv") else "the metric's scale text")
    keyed: Dict[str, str] = {}
    levels: Dict[float, str] = {}
    not_applicable = ""
    for position, part in enumerate(parts):
        level, key = LEVEL.match(part), KEYED.match(part)
        if level:
            if level.group(1).lower() == NOT_APPLICABLE:
                not_applicable = level.group(2).strip().rstrip(".")
                continue
            value = float(level.group(1))
            if value in levels:
                raise ScaleError(f"value {value:g} is defined twice")
            levels[value] = level.group(2).strip().rstrip(".")
        elif key:
            if key.group(1).lower() in keyed:
                raise ScaleError(f"{key.group(1).lower()}: is written twice")
            keyed[key.group(1).lower()] = key.group(2).strip()
        elif position == 0:
            keyed["construct"] = part   # a scale written before its parts were named: its opening text is its construct
        else:
            raise ScaleError(f"{part[:60]!r} is not a part a scale can have (construct, object, domain, levels because, direction, questions, "
                             "weights because, pass, or `<value> means <meaning>`)")
    construct = keyed.get("construct") or keyed.get("scope", "")
    if not construct:
        raise ScaleError("the scale states no construct: write `construct: <the quality judged>; object: <what one rating is of>; domain: <what "
                         "evidence counts and what is out of bounds>;` before its levels")
    if len(levels) < 2:
        raise ScaleError("the scale defines fewer than two values: write `<value> means <meaning>` for every value")
    if any(not m for m in levels.values()):
        raise ScaleError("a value has no meaning written")
    direction = keyed.get("direction", "higher is better").lower()
    if direction not in ("higher is better", "lower is better"):
        raise ScaleError("direction: is `higher is better` or `lower is better`")
    lower = direction == "lower is better"
    ordered = tuple(sorted(levels.items(), reverse=lower))
    if "questions" in keyed and keyed["questions"].strip().lower() in ("cases", "case kinds"):
        # one equally weighted question per case of the metric's component, or one per kind of case weighted by its share of the cases
        questions: Tuple[Tuple[str, float], ...] = ((keyed["questions"].strip().lower(), 1.0),)
    else:
        questions = parse_questions(keyed["questions"]) if "questions" in keyed else ()
    if any(w <= 0 or math.isnan(w) for _, w in questions):
        raise ScaleError("every question's weight is a positive number")
    bars = {}
    for name in ("pass", "floor"):
        bars[name] = float(keyed[name]) if name in keyed else None
        if bars[name] is not None and bars[name] not in levels:
            raise ScaleError(f"{name}: {bars[name]:g} is not a level the scale defines")
    rank = {v: i for i, (v, _) in enumerate(ordered)}
    if bars["pass"] is not None and bars["floor"] is not None and rank[bars["floor"]] > rank[bars["pass"]]:
        raise ScaleError(f"floor: {bars['floor']:g} is above pass: {bars['pass']:g}")
    return Scale(ordered, source, construct, keyed.get("object", ""), keyed.get("domain", ""), keyed.get("levels because", ""), lower,
                 not_applicable, questions, keyed.get("weights because", ""), bars["pass"], bars["floor"])


def problem(spec: str, root: Optional[Path] = None) -> str:
    """What is wrong with a scale, or an empty string: anything unread, or a part psychometrics expects left unstated."""
    try:
        scale = parse(spec, root)
    except (ScaleError, ValueError) as exc:
        return str(exc)
    if scale.missing():
        return f"the scale states no {', '.join(scale.missing())}: a rater must know what is rated, from what, and why the levels are these"
    if scale.questions and not scale.weights_because:
        return "the scale weights its questions without `weights because:`, so the weights are numbers whose meaning nothing states"
    single = len(scale.questions) == 1 and scale.questions[0][0] not in ("cases", "case kinds")
    if scale.pass_level is not None and scale.floor_level is None and not single:
        return ("the scale passes on balance (`pass:`) over several questions with no `floor:`, so one answer at its worst level can hide in "
                "the average; write the level no answer may fall below")
    return ""


@dataclass(frozen=True)
class Answer:
    question: str
    weight: float
    level: object        # a defined value, or "n/a"
    meaning: str
    reason: str
    scope: str = ""
    question_id: str = ""

    @property
    def scored(self) -> bool:
        return not (isinstance(self.level, str) and self.level.lower() == NOT_APPLICABLE)

    def as_dict(self) -> Dict[str, object]:
        return dict(question=self.question, question_id=self.question_id, weight=self.weight, level=self.level, meaning=self.meaning,
                    reason=self.reason, scope=self.scope)


def level_of(value):
    if isinstance(value, str) and value.strip().lower() == NOT_APPLICABLE:
        return NOT_APPLICABLE
    return float(value)


def answer(scale: Scale, question: str, weight: float, level, reason: str, question_id: str = "") -> Answer:
    """One answer: a level the scale defines (or n/a when it defines one) and the reason for it."""
    if not (reason or "").strip():
        raise ScaleError(f"the answer to {question!r} gives no reason for its level")
    if not (weight > 0 and not math.isnan(weight)):
        raise ScaleError(f"the weight of {question!r} is not a positive number")
    value = level_of(level)
    return Answer(question, float(weight), value, scale.meaning(value), reason.strip(), scale.scope, question_id or question)


def answers(scale: Scale, asked: Sequence[Tuple[str, float]], given: Sequence[Tuple[object, str]], ids: Sequence[str] = ()) -> List[Answer]:
    """One answer per question asked, in order: ``given`` is ``(level, reason)`` for each."""
    if len(given) != len(asked):
        raise ScaleError(f"{len(given)} answers for {len(asked)} questions; answer every question")
    ids = list(ids) or [q for q, _ in asked]
    return [answer(scale, q, w, level, reason, qid) for (q, w), (level, reason), qid in zip(asked, given, ids)]


def score(scale: Scale, given: Sequence[Answer]) -> float:
    """The number the answers come to: each scored answer's rank position, weighted by its question (weights normalized). With no scored answer
    there is no number, and that is an error, never a zero."""
    scored = [a for a in given if a.scored]
    total = sum(a.weight for a in scored)
    if not scored or total <= 0:
        raise ScaleError("no question was answered with a scored level, so there is no number")
    return round(sum(a.weight * scale.position(a.level) for a in scored) / total, 4)


def passes(scale: Scale, given: Sequence[Answer]) -> Tuple[bool, str]:
    """Whether a rating passes: no answer n/a (that is "cannot judge yet"), no answer below the ``floor`` level, and the weighted answers at least
    the ``pass`` level's position on balance; and why not."""
    if scale.pass_level is None:
        return False, "the scale states no `pass:` level, so only the owner's explicit choice passes"
    unjudged = [a.question for a in given if not a.scored]
    if unjudged:
        return False, f"it cannot judge {len(unjudged)} question(s) yet (n/a), and a rating that does not judge every question does not pass"
    if scale.floor_level is not None:
        low = [a.question for a in given if scale.position(a.level) < scale.position(scale.floor_level) - 1e-9]
        if low:
            return False, f"{len(low)} answer(s) fall below the floor, level {scale.floor_level:g} ({scale.meaning(scale.floor_level)})"
    if score(scale, given) + 1e-9 >= scale.position(scale.pass_level):
        return True, ""
    return False, f"on balance it is below level {scale.pass_level:g} ({scale.meaning(scale.pass_level)})"


def bootstrap_interval(pairs: Sequence[Tuple[float, float]], scale: Scale, draws: int = 1000, seed: int = 7) -> Optional[Tuple[float, float]]:
    """A 90 percent bootstrap interval of the weighted kappa over the compared questions (fixed seed, so it is the same every time), or ``None``."""
    import random
    if len(pairs) < 2:
        return None
    pick = random.Random(seed)
    found = sorted(k for k in (weighted_kappa([pairs[pick.randrange(len(pairs))] for _ in pairs], scale) for _ in range(draws)) if k is not None)
    if not found:
        return None
    return found[int(0.05 * (len(found) - 1))], found[int(0.95 * (len(found) - 1))]


def ties(rated: Dict[str, Sequence[Answer]]) -> List[Tuple[str, ...]]:
    """Groups of two or more implementations answered at the same level on every question: the scale did not distinguish them."""
    groups: Dict[Tuple, List[str]] = {}
    for arm, given in rated.items():
        groups.setdefault(tuple((a.question_id, str(a.level)) for a in given), []).append(arm)
    return [tuple(sorted(arms)) for arms in groups.values() if len(arms) > 1]


def weighted_kappa(pairs: Sequence[Tuple[float, float]], scale: Scale) -> Optional[float]:
    """Cohen's kappa with quadratic weights between two raters' levels on the same questions: chance-corrected agreement for ordered levels
    (1 is perfect agreement, 0 is what chance gives). ``None`` when there is nothing to compare or no variation to correct for."""
    if not pairs:
        return None
    k = len(scale.levels)
    index = {v: i for i, (v, _) in enumerate(scale.levels)}
    n = len(pairs)

    def weight(i: int, j: int) -> float:
        return ((i - j) ** 2) / ((k - 1) ** 2)

    observed = sum(weight(index[a], index[b]) for a, b in pairs) / n
    rows = [sum(1 for a, _ in pairs if index[a] == i) / n for i in range(k)]
    cols = [sum(1 for _, b in pairs if index[b] == j) / n for j in range(k)]
    expected = sum(rows[i] * cols[j] * weight(i, j) for i in range(k) for j in range(k))
    if expected == 0:
        return None
    return round(1 - observed / expected, 4)


def ranks(values: Sequence[float]) -> List[float]:
    """Ranks from 1, ties given their average rank."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for m in range(i, j + 1):
            out[order[m]] = (i + j) / 2 + 1
        i = j + 1
    return out


def spearman(xs: Sequence[float], ys: Sequence[float]) -> Optional[float]:
    """Spearman's rank correlation, or ``None`` for fewer than three pairs or no variation."""
    if len(xs) < 3 or len(xs) != len(ys):
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    sx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    sy = math.sqrt(sum((b - my) ** 2 for b in ry))
    if sx == 0 or sy == 0:
        return None
    return round(sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / (sx * sy), 4)
