"""Tier 1 of cascading conditionals (the skill's principles 4 and 10): rating an implementation before it is built, from its specification.

Tier 1 needs no implementation. ESOI's default questions (``questions``) put half the weight on the purpose of the metric and share the other
half among the problems and ideals the solution links to; each answer is a probability from 0 to 1 and the score is their weighted sum. It is
the intent owner's perspective with the full specification in view (``brief`` assembles it). In most work an AI acts as the intent owner;
the owner, AI or person, can carry tier 1 out by explicit choice (a rating of 1 in the ``owner`` role), and a person can override any of it.

Ratings live in ``tier_one_ratings.csv`` beside the results log, one row per rating with whose judgement it is (``provenance``: ``judge``
``ai`` or ``human``, ``role`` ``owner`` or ``rater``, ``by``, ``evidence``) and the digest of the record rated (``record_sha``). A person's
rating is an override: kept beside the AI's, never over it, and the newest person's rating counts over any AI rating. A rating counts only while the record it rated is unchanged, so editing an implementation's fields calls
for a new rating. ``corrections`` pairs each person's rating with the AI rating it corrected; ``brief`` shows them for the same metric, so
the next AI judgement learns from them.

The rated record is the implementation (``<solution>:<arm>`` in ``implementations.csv``), or, for a metric's metric (``measures_metric_ids``),
the metric being evaluated: its arms are metric ids, and the owner's ratings choose among a solution's alternative metrics.

A person's rating counts when it names who and where their words are; a program whose gate must not take a written claim on trust names a
verifier that checks the evidence at its source (``[tier_one] verifier``), and then a person's rating it refuses does not count at all."""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

DEFAULT_SCALE = "default"      # scale=default on an idea stage: ESOI's default questions, each answered as a probability from 0 to 1
SCALE_MEANING = ("each answer is a probability from 0 to 1: 0 means it certainly would not, 0.5 means as likely as not, "
                 "1 means it certainly would; the score is the weighted sum of the answers")
PURPOSE_QUESTION = "How likely would the implementation achieve the purpose of this metric through implementing the solution?"
PROBLEM_QUESTION = "How likely would the implementation solve this problem: {}?"
IDEAL_QUESTION = "How likely would the implementation bring about this ideal: {}?"
from esoi.optimization.leaderboard import provenance   # the standard record of whose judgement it is
from esoi.optimization.leaderboard.provenance import PEOPLE, ROLES, verified, verifier
RATINGS_FILE = "tier_one_ratings.csv"
RATING_FIELDS = ("date", "metric_id", "impl", "score", "judge", "by", "note", "record_sha", "evidence", "role")
UNREVIEWED = ("reviewed_by",)   # a review mark is not the content rated


def questions(problems: Sequence[str] = (), ideals: Sequence[str] = ()) -> List[Tuple[str, float]]:
    """ESOI's default tier 1 questions with their weights: half on the purpose question, half shared by one question per problem and ideal.
    With none, the purpose question carries all the weight."""
    specs = [PROBLEM_QUESTION.format(p) for p in problems] + [IDEAL_QUESTION.format(i) for i in ideals]
    if not specs:
        return [(PURPOSE_QUESTION, 1.0)]
    return [(PURPOSE_QUESTION, 0.5)] + [(q, 0.5 / len(specs)) for q in specs]


def score(asked: Sequence[Tuple[str, float]], answers: Sequence[float]) -> float:
    """The weighted sum of the answers (each a probability from 0 to 1), one per question in order."""
    if len(answers) != len(asked):
        raise ValueError(f"{len(answers)} answers for {len(asked)} questions")
    if any(not 0 <= a <= 1 for a in answers):
        raise ValueError("every answer is a probability from 0 to 1")
    return round(sum(w * a for (_, w), a in zip(asked, answers)), 4)


def text_of(row: Dict[str, str]) -> str:
    """A record's short label: its name, else its description or statement."""
    return next((row[k] for k in ("name", "description", "state_description", "principle") if (row.get(k) or "").strip()), "").strip()


def linked(loaded, solution_id: str) -> Tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    """``(problems, ideals)`` the solution links to, as records."""
    from esoi.structure.intent_registry.tables import ids
    solution = next((s for s in loaded.every_solution() if s.get("solution_id") == solution_id), {}) if hasattr(loaded, "every_solution") else \
        next((s for s in loaded.solutions if s.get("solution_id") == solution_id), {})
    problems = {p.get("problem_id"): p for p in loaded.problems}
    ideals = {i.get("ideal_id"): i for i in loaded.ideals}
    return ([problems[p] for p in ids(solution.get("problem_ids", "")) if p in problems],
            [ideals[i] for i in ids(solution.get("ideal_ids", "")) if i in ideals])


def solution_questions(loaded, solution_id: str) -> List[Tuple[str, float]]:
    """The default questions for a solution, from the problems and ideals its record links to."""
    problems, ideals = linked(loaded, solution_id)
    return questions([text_of(p) for p in problems], [text_of(i) for i in ideals])


def rated_record(loaded, metric: Dict[str, str], arm: str) -> Optional[Dict[str, str]]:
    """The record a tier 1 rating of ``arm`` under ``metric`` rates: a metric for a metric's metric, else the implementation."""
    from esoi.structure.intent_registry.tables import ids
    if ids(metric.get("measures_metric_ids", "")):
        return next((m for m in loaded.metrics if m.get("metric_id") == arm and arm in ids(metric["measures_metric_ids"])), None)
    owners = set(ids(metric.get("solution_ids", "")))
    return next((r for r in loaded.implementations if r.get("solution_id") in owners
                 and (r.get("implementation_id") or "").rsplit(":", 1)[-1].strip() == arm), None)


def record_sha(row: Optional[Dict[str, str]]) -> str:
    """The digest of a record's content (its review mark left out): a rating counts only while it is unchanged."""
    if not row:
        return ""
    content = {k: (v or "").strip() for k, v in sorted(row.items()) if k not in UNREVIEWED and k}
    return hashlib.sha256(json.dumps(content, sort_keys=True).encode()).hexdigest()[:12]


def ratings_path(config) -> Path:
    return Path(config.results_path).with_name(RATINGS_FILE)


def read_ratings(config) -> List[Dict[str, str]]:
    path = ratings_path(config)
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = [r for r in csv.DictReader(fh) if r.get("metric_id")]
    return sorted(rows, key=lambda r: r.get("date") or "")


def metric_row(loaded, metric_id: str) -> Dict[str, str]:
    found = next((m for m in loaded.metrics if m.get("metric_id") == metric_id), None)
    if found is None:
        raise ValueError(f"no metric {metric_id!r} in the records")
    return found


def record(config, metric_id: str, arm: str, value: float, judge: str = "ai", by: str = "", note: str = "",
           today: Optional[datetime.date] = None, loaded=None, evidence: str = "", role: str = "") -> Dict[str, str]:
    """Append one tier 1 rating of ``arm`` under ``metric_id``. ``judge`` is ``ai`` or ``human`` (``owner`` is read as a person acting as owner);
    ``role`` is ``owner`` (deciding for the intent, as an AI usually does) or ``rater`` (default). The rated record must exist; its digest is kept
    with the rating. A person's rating needs ``by`` and ``evidence``, and a named verifier must accept it."""
    from esoi.structure.intent_registry import registry as registry_module
    if not 0 <= value <= 1:
        raise ValueError("a tier 1 score is from 0 to 1")
    if role and role not in ROLES:
        raise ValueError(f"role {role!r} is not one of {', '.join(ROLES)}")
    if (missing := provenance.problem(dict(judge=judge, role=role, by=by, evidence=evidence))):
        raise ValueError(missing)
    loaded = loaded or registry_module.load(config)
    arm = (arm or "").rsplit(":", 1)[-1].strip()
    rated = rated_record(loaded, metric_row(loaded, metric_id), arm)
    if rated is None:
        raise ValueError(f"{arm!r} is not an implementation (or measured metric) that {metric_id} rates")
    row = dict(date=(today or datetime.date.today()).isoformat(), metric_id=metric_id, impl=arm, score=f"{value:g}",
               judge=provenance.judge_of(dict(judge=judge)), by=by, note=note, record_sha=record_sha(rated), evidence=evidence,
               role=role or provenance.role_of(dict(judge=judge)))
    if provenance.is_person(row):
        ok, why = verified(config, row)
        if not ok:
            raise ValueError(f"the project's verifier refuses this person's rating: {why}")
    path = ratings_path(config)
    new = not path.exists() or path.stat().st_size == 0
    with open(path, "a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=RATING_FIELDS)
        if new:
            writer.writeheader()
        writer.writerow(row)
    return row


def counted(config, metric_id: str, arm: str, loaded=None, person: bool = False) -> Tuple[Optional[Dict[str, str]], str]:
    """``(rating, why none)``: the rating that counts, the newest by a person, else the newest by an AI, among those made on the record as it
    is now. A rating of an earlier version of the record no longer counts. With ``person`` (or ``[tier_one] owner = "human"``), only a person's."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    rows = [r for r in read_ratings(config) if r.get("metric_id") == metric_id and r.get("impl") == arm]
    if not rows:
        return None, "no tier 1 rating is recorded"
    now = record_sha(rated_record(loaded, metric_row(loaded, metric_id), arm))
    current = [r for r in rows if r.get("record_sha") == now]
    if not current:
        return None, "its tier 1 rating was of an earlier version of its record; rate it again"
    people = [r for r in current if provenance.is_person(r) and verified(config, r)[0]]
    machines = [] if person or provenance.person_required(config) else [r for r in current if provenance.judge_of(r) == "ai"]
    if not (people or machines):
        return None, ("a person's rating is required and none counts" if person or provenance.person_required(config) else
                      "its person's rating has no evidence the project's verifier accepts")
    return (people or machines)[-1], ""


def accept_evidence(config, row: Dict[str, str]) -> Tuple[bool, str]:
    """Kept only so a configuration from 0.11.0 that names it still loads: it does what the default does with no verifier named."""
    return bool((row.get("evidence") or "").strip()), "it has no evidence"


def corrections(config, metric_id: str = "") -> List[Dict[str, str]]:
    """Each person's rating with the AI rating it corrected (the newest AI rating of the same record before it): what an AI rater learns from."""
    out: List[Dict[str, str]] = []
    rows = read_ratings(config)
    for i, person in enumerate(rows):
        if not provenance.is_person(person) or (metric_id and person.get("metric_id") != metric_id) or not verified(config, person)[0]:
            continue
        before = [r for r in rows[:i] if provenance.judge_of(r) == "ai" and r.get("metric_id") == person.get("metric_id")
                  and r.get("impl") == person.get("impl") and r.get("record_sha") == person.get("record_sha")]
        if before:
            out.append(dict(metric_id=person["metric_id"], impl=person["impl"], ai=before[-1]["score"], person=person["score"],
                            by=person.get("by", ""), note=person.get("note", "") or before[-1].get("note", "")))
    return out


def brief(config, metric_id: str, arm: str, loaded=None) -> str:
    """Everything a tier 1 rater needs, as text: the intent, the solution with its problems and ideals, the record rated, the metric, the
    questions with their weights and the scale, and the corrections people made to earlier AI ratings of this metric."""
    from esoi.structure.intent_registry import intents, registry as registry_module
    from esoi.structure.intent_registry.tables import ids
    loaded = loaded or registry_module.load(config)
    metric = metric_row(loaded, metric_id)
    arm = (arm or "").rsplit(":", 1)[-1].strip()
    rated = rated_record(loaded, metric, arm)
    if rated is None:
        raise ValueError(f"{arm!r} is not an implementation (or measured metric) that {metric_id} rates")
    solution_id = next(iter(ids((rated if ids(metric.get("measures_metric_ids", "")) else metric).get("solution_ids", "")) or
                            [rated.get("solution_id", "")]), "")
    solution = next((s for s in loaded.solutions + loaded.specifications if s.get("solution_id") == solution_id), {})
    problems, ideals = linked(loaded, solution_id)
    top = [r for r in intents.read_tree(config.structure, "intent.csv") if not (r.get("implements") or "").strip()]
    lines = ["# Tier 1 rating", f"Metric: {metric_id}: {metric.get('purpose', '')}", ""]
    lines += [f"Intent {r.get('intent_id', '')}: {r.get('vision_statement', '')}" for r in top[:1]]
    lines += ["", f"Solution {solution_id}: " + json.dumps({k: v for k, v in solution.items() if v}, ensure_ascii=False)]
    lines += [f"Problem {p.get('problem_id')}: " + json.dumps({k: v for k, v in p.items() if v}, ensure_ascii=False) for p in problems]
    lines += [f"Ideal {i.get('ideal_id')}: " + json.dumps({k: v for k, v in i.items() if v}, ensure_ascii=False) for i in ideals]
    lines += ["", "Rated record: " + json.dumps({k: v for k, v in rated.items() if v}, ensure_ascii=False), "", "Questions (weight):"]
    lines += [f"- ({w:.3f}) {q}" for q, w in solution_questions(loaded, solution_id)]
    lines += ["", f"Scale: {SCALE_MEANING}."]
    past = corrections(config, metric_id)
    if past:
        lines += ["", "Corrections people made to earlier AI ratings of this metric (learn from them):"]
        lines += [f"- {c['impl']}: AI {c['ai']}, {c['by'] or 'a person'} {c['person']}" + (f" ({c['note']})" if c["note"] else "") for c in past]
    return "\n".join(lines)
