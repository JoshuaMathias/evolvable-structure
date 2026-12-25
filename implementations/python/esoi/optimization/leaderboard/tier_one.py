"""Tier 1 of cascading conditionals (the skill's principles 4 and 10): rating an implementation before it is built, from its specification.

Tier 1 needs no implementation. The metric owns its questions and their weights: the questions its idea stage's scale declares (with a reason
for the weights), the component's cases when the scale says ``questions: cases``, else ESOI's default questions (half the weight on the
metric's purpose, half shared by the problems and ideals the solution links to, ``rating_scale.DEFAULT_QUESTIONS_BECAUSE``). No one, AI or
person, writes the number: each question is answered with a level the scale defines (``rating_scale``) and a reason, and the score is computed
from them. A rating that answers other questions or weights than the metric's own does not count.

Tier 1 passes in one of two ways, never by a free number: the judgement that counts is a rating that passes (no answer n/a, none below the
scale's ``floor``, and on balance at least its ``pass`` level), or it is the intent owner's explicit choice (``choose``: a decision with its
reason, not a rating). Which judgement counts (``judgement``): a person's over an AI's, and within each, the newest, whether rating or choice,
so a person's later rating undoes an AI's choice. A judge may take back an earlier judgement of theirs on the specification as it is now (``withdraw``, with its reason): a withdrawal by a kind of judge (person or AI)
cancels every earlier row of that kind on the specification, so the other kind's newest counts as if this kind had never judged, and a later row of the kind
counts again. Every judgement is made from some intent's perspective: the intent the rated specification belongs to unless the judge says another
(``perspective=``, the intent of that specification or an ancestor of it in the intent hierarchy; stored only when it is not the specification's own). The
perspective of a parent intent's owner overrides a child's (the skill's principle 10): within a kind of judge, a higher ancestor's row wins over a
lower one's, the specification's own intent being the lowest, and among equals the newest wins; a person's still wins over an AI's. A withdrawal cancels earlier rows of its
kind at its perspective or a lower one. A choice made over a counted rating that does not pass says so in its note, and rule S63
lists it. In most work an AI acts as the intent owner; a person can override any of it. A higher tier that passed overrides tier 1 too.

Ratings and choices live in ``tier_one_ratings.csv`` beside the results log, one row each with whose judgement it is (``provenance``: ``judge``
``ai`` or ``human``, ``role`` ``owner`` or ``rater``, ``by``, ``evidence``), the digest of the specification rated (a rating counts only while that
specification is unchanged), and every answer with its level's meaning, its reason and the scale's scope. A person's rating counts over an AI's.
``corrections`` pairs a person's answers with the AI's they corrected, question by question, and ``brief`` shows them so the next AI rating
learns from them. Reliability is ``agreement``: chance-corrected agreement (quadratic weighted kappa) between the AI's levels and a person's
``blind`` rating of the same specification, made without seeing the AI's answers; an override made after seeing them is a correction, not a test of
the scale.

The rated specification is the implementation (``<solution>:<arm>`` in ``implementations.csv``), or, for a metric's metric (``measures_metric_ids``),
the metric being evaluated: its arms are metric ids, rated on the ``metric-fit`` scale. On the ``specification-quality`` scale the rated specification is any
specification of the registry (an intent, problem, ideal, solution, implementation by its full ``solution:arm`` id, or metric), named by its id."""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from esoi.terminal_text import amount
from esoi.optimization.leaderboard import provenance, rating_scale   # whose judgement it is; scales whose every value is defined
from esoi.optimization.leaderboard.second_reading.interface import bootstrap_interval, weighted_kappa
from esoi.optimization.leaderboard.provenance import PEOPLE, ROLES, verified, verifier

DEFAULT_SCALE = rating_scale.DEFAULT_NAME
PURPOSE_QUESTION = "How likely would the implementation achieve the purpose of this metric through implementing the solution?"
PROBLEM_QUESTION = "How likely would the implementation solve this problem: {}?"
IDEAL_QUESTION = "How likely would the implementation bring about this ideal: {}?"
RATINGS_FILE = "tier_one_ratings.csv"
RATING_FIELDS = ("date", "metric_id", "impl", "score", "judge", "by", "note", "spec_sha", "evidence", "role", "answers", "decision", "blind", "perspective", "brief")
CHOOSE = "choose"
WITHDRAW = "withdraw"
ANSWERS = "answers the blind rating of"
OVERRIDES = "chosen over a counted rating that does not pass"
STRUCTURE_METRIC = "structure-fit"   # a structure fit rating belongs to the implementation and to every metric, so it names no metric of the project
UNREVIEWED = ("reviewed_by",)   # a review mark is not the content rated
KAPPA_FLOOR = 0.4               # below it agreement is "fair" at best (Landis and Koch's bands); the anchors do not hold raters together
KAPPA_EVIDENCE = 10             # questions compared before a kappa says anything about a scale


Asked = Tuple[str, str, float]   # (question id, question, weight)


def questions(problems: Sequence[str] = (), ideals: Sequence[str] = ()) -> List[Tuple[str, float]]:
    """ESOI's default tier 1 questions with their weights: half on the purpose question, half shared by one question per problem and ideal.
    With none, the purpose question carries all the weight."""
    specs = [PROBLEM_QUESTION.format(p) for p in problems] + [IDEAL_QUESTION.format(i) for i in ideals]
    if not specs:
        return [(PURPOSE_QUESTION, 1.0)]
    return [(PURPOSE_QUESTION, 0.5)] + [(q, 0.5 / len(specs)) for q in specs]


def scale_of(config, metric: Dict[str, str]) -> rating_scale.Scale:
    """The scale the metric's idea stage names (``default`` when it names none), or ``ScaleError``."""
    from esoi.optimization.leaderboard.cascade_stages import load_stages
    from esoi.structure.intent_registry.tables import once_per_snapshot

    def work() -> rating_scale.Scale:
        stages, _ = load_stages(config, metric)
        idea = next((s for s in stages if s.idea), None)
        return rating_scale.parse(idea.scale if idea else rating_scale.DEFAULT_NAME, getattr(config, "root", None))
    return once_per_snapshot(("scale_of", str(getattr(config, "root", "")), metric.get("metric_id", ""), tuple(sorted((k, str(v)) for k, v in metric.items()))), work)   # parsed once for a check, not once per call


def text_of(row: Dict[str, str]) -> str:
    """A specification's short label: its name, else its description or statement."""
    return next((row[k] for k in ("name", "description", "state_description", "principle") if (row.get(k) or "").strip()), "").strip()


def linked(loaded, solution_id: str) -> Tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    """``(problems, ideals)`` the solution links to, as specifications."""
    from esoi.structure.intent_registry.tables import ids
    solution = next((s for s in loaded.solutions + loaded.specifications if s.get("solution_id") == solution_id), {})
    problems = {p.get("problem_id"): p for p in loaded.problems}
    ideals = {i.get("ideal_id"): i for i in loaded.ideals}
    return ([problems[p] for p in ids(solution.get("problem_ids", "")) if p in problems],
            [ideals[i] for i in ids(solution.get("ideal_ids", "")) if i in ideals])


def solution_asked(loaded, solution_id: str) -> List[Asked]:
    """ESOI's default questions for a solution, each with a stable id (``purpose``, the problem's id, the ideal's id)."""
    problems, ideals = linked(loaded, solution_id)
    asked = questions([text_of(p) for p in problems], [text_of(i) for i in ideals])
    ids = ["purpose"] + [p.get("problem_id", "") for p in problems] + [i.get("ideal_id", "") for i in ideals]
    return [(qid, q, w) for qid, (q, w) in zip(ids, asked)]


def solution_questions(loaded, solution_id: str) -> List[Tuple[str, float]]:
    """The default questions for a solution with their weights."""
    return [(q, w) for _, q, w in solution_asked(loaded, solution_id)]


def asked_for(config, loaded, metric: Dict[str, str]) -> List[Asked]:
    """The questions every rating under ``metric`` answers, with their ids and weights, all owned by the metric (see the module docstring)."""
    from esoi.structure.intent_registry.tables import ids
    scale = scale_of(config, metric)
    if scale.questions in ((("cases", 1.0),), (("case kinds", 1.0),)):
        return case_questions(config, metric, by_kind=scale.questions[0][0] == "case kinds")
    if scale.questions:
        return [(q, q, w) for q, w in scale.questions]
    return solution_asked(loaded, next(iter(ids(metric.get("solution_ids", ""))), ""))


def case_questions(config, metric: Dict[str, str], by_kind: bool = False) -> List[Asked]:
    """One equally weighted question per case of the component the metric's command runs (``questions: cases``), or with ``by_kind`` one per
    kind of case weighted by its share of the cases (``questions: case kinds``)."""
    from esoi.optimization.measurement_harness.case_loading import written_cases
    from esoi.structure.intent_registry.registry import harness_arms
    component = next((c for c, _ in harness_arms(config, metric.get("command", ""))), "")
    if not component:
        raise rating_scale.ScaleError(f"{metric.get('metric_id')} says `questions: cases` but its command runs no component")
    cases = written_cases(component, config)
    if by_kind:
        kinds: Dict[str, int] = {}
        for case in cases:
            kinds[str(case.get("kind") or "case")] = kinds.get(str(case.get("kind") or "case"), 0) + 1
        return [(f"kind:{kind}", f"The {amount(count, 'case')} of kind {kind}", round(count / len(cases), 4)) for kind, count in sorted(kinds.items())]
    return [(str(c.get("id")), f"Case {c.get('id')}", 1.0) for c in cases]


ENTITY_KEYS = (("intent", "intent_id"), ("problem", "problem_id"), ("ideal", "ideal_id"), ("solution", "solution_id"),
               ("implementation", "implementation_id"), ("metric", "metric_id"))


def rates_any_spec(config, metric: Dict[str, str]) -> bool:
    """Whether the metric's idea stage is the ``specification-quality`` scale, which rates a specification of any type."""
    try:
        return config is not None and scale_of(config, metric).source == rating_scale.SPECIFICATION_QUALITY_NAME
    except (rating_scale.ScaleError, ValueError):
        return False


def arm_of(config, metric: Dict[str, str], arm: str) -> str:
    """The arm a rating names: the text after the last colon, except for a metric that rates any specification, whose ids keep their colon."""
    return (arm or "").strip() if rates_any_spec(config, metric) else (arm or "").rsplit(":", 1)[-1].strip()


def rated_id(config, loaded, metric: Dict[str, str], arm: str) -> str:
    """The id the ratings of an arm are kept under. A run names an implementation by its last part (``esoi run C --impl NAME``), and a metric that
    rates any specification keeps its ratings under the full id, so the name is looked up among the implementations of the metric's solutions."""
    if ":" in arm or not rates_any_spec(config, metric):
        return arm
    from esoi.structure.intent_registry.tables import ids
    owners = set(ids(metric.get("solution_ids", "")))
    found = [i for i in ((r.get("implementation_id") or "").strip() for r in loaded.implementations if r.get("solution_id") in owners) if i.rsplit(":", 1)[-1] == arm]
    return found[0] if len(found) == 1 else arm


def drop_ratings_of_removed_specs(config, loaded=None) -> List[Dict[str, str]]:
    """Remove from the ratings file the AI's ratings of a specification that no longer exists, under a metric that rates any specification by its id, and
    return the rows removed. A person's rating is never removed, and a rating of an existing specification stays whatever its age (its
    ``spec_sha`` already says whether it describes the specification as it is now). Run after specifications are removed or merged."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    keys = dict(ENTITY_KEYS)
    known = {(row.get(keys[entity]) or "").strip() for entity, row in every_spec(config, loaded)}
    by_any = {m.get("metric_id") for m in loaded.metrics if rates_any_spec(config, m)}
    rows = read_ratings(config)
    gone = [r for r in rows if r.get("metric_id") in by_any and (r.get("impl") or "").strip() not in known and provenance.judge_of(r) != "human"]
    if gone:
        with open(ratings_path(config), "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=RATING_FIELDS, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(r for r in rows if r not in gone)
    return gone


def every_spec(config, loaded) -> List[Tuple[str, Dict[str, str]]]:
    """``(entity, row)`` for every specification of the registry, in the order of ``ENTITY_KEYS``."""
    from esoi.structure.intent_registry import intents
    rows = {"intent": intents.read_tree(config.structure, "intent.csv"), "problem": loaded.problems, "ideal": loaded.ideals,
            "solution": loaded.solutions + loaded.specifications, "implementation": loaded.implementations, "metric": loaded.metrics}
    return [(entity, row) for entity, key in ENTITY_KEYS for row in rows[entity] if (row.get(key) or "").strip()]


def any_spec(config, loaded, arm: str) -> Tuple[str, Optional[Dict[str, str]]]:
    """``(entity, row)`` with the id ``arm``, or ``("", None)``."""
    from esoi.structure.intent_registry.tables import once_per_snapshot

    def by_id() -> Tuple[Dict[str, Tuple[str, Dict[str, str]]], object]:
        keys, found = dict(ENTITY_KEYS), {}
        for entity, row in every_spec(config, loaded):
            found.setdefault((row.get(keys[entity]) or "").strip(), (entity, row))
        return found, loaded   # held with its registry, whose identity is the key
    return once_per_snapshot(("specifications by id", str(config.root), id(loaded)), by_id)[0].get(arm, ("", None))


def rated_spec(loaded, metric: Dict[str, str], arm: str, config=None) -> Optional[Dict[str, str]]:
    """The specification a tier 1 rating of ``arm`` under ``metric`` rates: any specification by its id on the specification-quality scale (give ``config``), a
    metric for a metric's metric, else the implementation."""
    from esoi.structure.intent_registry.tables import ids
    if rates_any_spec(config, metric):
        return any_spec(config, loaded, arm)[1]
    if ids(metric.get("measures_metric_ids", "")):
        return next((m for m in loaded.metrics if m.get("metric_id") == arm and arm in ids(metric["measures_metric_ids"])), None)
    owners = set(ids(metric.get("solution_ids", "")))
    return next((r for r in loaded.implementations if r.get("solution_id") in owners
                 and (r.get("implementation_id") or "").rsplit(":", 1)[-1].strip() == arm), None)


def spec_sha(row: Optional[Dict[str, str]]) -> str:
    """The digest of a specification's content (its review mark left out): a rating counts only while it is unchanged."""
    if not row:
        return ""
    content = {k: (v or "").strip() for k, v in sorted(row.items()) if k not in UNREVIEWED and k}
    return hashlib.sha256(json.dumps(content, sort_keys=True).encode()).hexdigest()[:12]


def ratings_path(config) -> Path:
    return Path(config.results_path).with_name(RATINGS_FILE)


def read_ratings(config) -> List[Dict[str, str]]:
    """Every rating of an implementation before it was built, oldest first."""
    path = ratings_path(config)
    if not path.exists():
        return []
    from esoi.structure.intent_registry.tables import once_per_snapshot

    def work() -> List[Dict[str, str]]:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            rows = [r for r in csv.DictReader(fh) if r.get("metric_id")]
        for row in rows:
            if "record_sha" in row and "spec_sha" not in row:
                row["spec_sha"] = row.pop("record_sha")   # a file written before the rename
        return sorted(rows, key=lambda r: r.get("date") or "")
    stat = path.stat()
    return [dict(r) for r in once_per_snapshot(("read_ratings", str(path), stat.st_mtime_ns, stat.st_size), work)]   # read once for a check; every caller gets rows of its own


def metric_row(loaded, metric_id: str) -> Dict[str, str]:
    """The specification of one metric; an error when there is none."""
    found = next((m for m in loaded.metrics if m.get("metric_id") == metric_id), None)
    if found is None:
        raise ValueError(f"no metric {metric_id!r} in the specifications")
    return found


def append(config, row: Dict[str, str]) -> None:
    """Add a row to the ratings file, rewriting an older file under the current columns with every row kept."""
    path = ratings_path(config)
    if path.exists() and path.stat().st_size:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            header = next(csv.reader(fh), [])
        if header != list(RATING_FIELDS):
            old = read_ratings(config)
            with open(path, "w", newline="", encoding="utf-8") as fh:
                writer = csv.DictWriter(fh, fieldnames=RATING_FIELDS, extrasaction="ignore")
                writer.writeheader()
                writer.writerows(old)
    new = not path.exists() or path.stat().st_size == 0
    with open(path, "a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=RATING_FIELDS, extrasaction="ignore")
        if new:
            writer.writeheader()
        writer.writerow(row)


def judged(config, loaded, metric_id: str, arm: str, judge: str, role: str, by: str, evidence: str) -> Tuple[Dict[str, str], Dict[str, str]]:
    """``(metric, rated specification)`` after checking who judges and that the specification exists."""
    if role and role not in ROLES:
        raise ValueError(f"role {role!r} is not one of {', '.join(ROLES)}")
    if (missing := provenance.problem(dict(judge=judge, role=role, by=by, evidence=evidence))):
        raise ValueError(missing)
    metric = metric_row(loaded, metric_id)
    rated = rated_spec(loaded, metric, arm, config)
    if rated is None:
        raise ValueError(f"{arm!r} is not an implementation (or measured metric) that {metric_id} rates")
    return metric, rated


def finish(config, row: Dict[str, str]) -> Dict[str, str]:
    if provenance.is_person(row):
        ok, why = verified(config, row)
        if not ok:
            raise ValueError(f"the project's verifier refuses this person's judgement: {why}")
    append(config, row)
    return row


def record(config, metric_id: str, arm: str, given: Sequence[Tuple[object, str]], judge: str = "ai", by: str = "", note: str = "",
           today: Optional[datetime.date] = None, loaded=None, evidence: str = "", role: str = "", blind: bool = False,
           answering: str = "", perspective: str = "") -> Dict[str, str]:
    """Append one tier 1 rating of ``arm`` under ``metric_id``: ``given`` is ``(level, reason)`` for each of the metric's questions in order
    (``asked_for``), each level one the scale defines (or ``"n/a"`` where it defines one); the score is computed, never given. ``blind`` marks a
    person's rating made without seeing the AI's answers (what ``agreement`` reads). ``answering`` names the blind rating a re-rating answers
    (its ``by``), with why the owner keeps or changes its levels: it is what lifts an AI's blind dissent (``blind_dissent``). ``perspective`` is the
    id of the intent whose owner the judge acts as (blank: the rated specification's own intent)."""
    from esoi.structure.intent_registry import registry as registry_module
    if isinstance(given, (int, float)):
        raise rating_scale.ScaleError("a tier 1 rating is answers on the metric's defined scale, one (level, reason) per question, never a number")
    if blind and not by.strip():
        raise ValueError("a blind rating names who rated it (by), so an answer to it can name it")
    loaded = loaded or registry_module.load(config)
    arm = arm_of(config, metric_row(loaded, metric_id), arm)
    metric, rated = judged(config, loaded, metric_id, arm, judge, role, by, evidence)
    stored = stored_perspective(config, metric, rated, perspective)
    scale = scale_of(config, metric)
    asked = asked_for(config, loaded, metric)
    answered = rating_scale.answers(scale, [(q, w) for _, q, w in asked], given, [qid for qid, _, _ in asked], areas_of(scale, asked))
    if answering.strip():
        note = f"{ANSWERS} {answering.strip()}" + (f"; {note}" if note else "")
    row = dict(date=(today or datetime.date.today()).isoformat(), metric_id=metric_id, impl=arm, score=f"{rating_scale.score(scale, answered):g}",
               answers=json.dumps([a.as_dict() for a in answered], ensure_ascii=False), judge=provenance.judge_of(dict(judge=judge)), by=by,
               note=note, spec_sha=spec_sha(rated), evidence=evidence, role=role or default_role(judge, blind), decision="",
               blind="yes" if blind else "", perspective=stored)
    return finish(config, row)


def default_role(judge: str, blind: bool) -> str:
    """The role a rating takes when none is given: a person's is the owner's (a person overrides, and the documented call names no role), a blind
    rating is a rater's (it tests reliability), and an AI's is a rater's unless it says it acts as owner."""
    if blind:
        return "rater"
    return "owner" if provenance.is_person(dict(judge=judge)) else provenance.role_of(dict(judge=judge))


def choose(config, metric_id: str, arm: str, reason: str, judge: str = "ai", by: str = "", today: Optional[datetime.date] = None, loaded=None,
           evidence: str = "", role: str = "owner", answering: str = "", perspective: str = "") -> Dict[str, str]:
    """Record the intent owner's explicit choice of an implementation at tier 1: a decision with its reason, not a rating (it claims no
    likelihood). Only the owner role decides; a person's choice overrides an AI's."""
    from esoi.structure.intent_registry import registry as registry_module
    if role != "owner":
        raise ValueError("only the intent owner chooses; a rater's judgement is a rating")
    if not (reason or "").strip():
        raise ValueError("an explicit choice gives its reason")
    loaded = loaded or registry_module.load(config)
    arm = arm_of(config, metric_row(loaded, metric_id), arm)
    metric, rated = judged(config, loaded, metric_id, arm, judge, role, by, evidence)
    stored = stored_perspective(config, metric, rated, perspective)
    note = reason.strip()
    rating, _ = counted(config, metric_id, arm, loaded)
    if rating is not None:
        met, why = rating_scale.passes(scale_of(config, metric), answers_of(config, metric, rating))
        if not met:
            note = f"{OVERRIDES} ({provenance.judge_of(rating)} {rating.get('date')}: {why}): {note}"
    blind = [r for r in current_rows(config, loaded, metric_id, arm)[0] if r.get("blind") == "yes" and r.get("answers")
             and answered_on_scale(config, loaded, metric, r)]
    if blind and not rating_scale.passes(scale_of(config, metric), answers_of(config, metric, blind[-1]))[0] and not note.startswith(OVERRIDES):
        note = f"{OVERRIDES} (a blind rating by {blind[-1].get('by', '')} that does not pass): {note}"
    if answering.strip():   # it names the blind rating it answers, which is what lifts a second AI's dissent (``answered``)
        note = f"{ANSWERS} {answering.strip()}; {note}"
    row = dict(date=(today or datetime.date.today()).isoformat(), metric_id=metric_id, impl=arm, score="", answers="",
               judge=provenance.judge_of(dict(judge=judge)), by=by, note=note, spec_sha=spec_sha(rated), evidence=evidence,
               role=role, decision=CHOOSE, blind="", perspective=stored)
    return finish(config, row)


def areas_of(scale: rating_scale.Scale, asked: Sequence[Asked]) -> List[str]:
    """The area of each question asked, by position (``""`` for each when the scale declares none for them)."""
    return [scale.area_at(i, len(asked)) for i in range(len(asked))]


def withdraw(config, metric_id: str, arm: str, reason: str, judge: str = "human", by: str = "", evidence: str = "",
             today: Optional[datetime.date] = None, loaded=None, perspective: str = "") -> Dict[str, str]:
    """Take back the earlier judgements of the judge's own kind (a person's, or the AI's) on the specification as it is now: the row it appends
    (``decision="withdraw"``, the reason in ``note``) cancels every earlier row of that kind, so the other kind's newest counts as if this kind had
    never judged. A later row of the kind counts again. A person's withdrawal names who and the evidence like any person's row."""
    from esoi.structure.intent_registry import registry as registry_module
    if not (reason or "").strip():
        raise ValueError("a withdrawal gives its reason")
    loaded = loaded or registry_module.load(config)
    arm = arm_of(config, metric_row(loaded, metric_id), arm)
    metric, rated = judged(config, loaded, metric_id, arm, judge, "owner", by, evidence)
    stored = stored_perspective(config, metric, rated, perspective)
    row = dict(date=(today or datetime.date.today()).isoformat(), metric_id=metric_id, impl=arm, score="", answers="",
               judge=provenance.judge_of(dict(judge=judge)), by=by, note=reason.strip(), spec_sha=spec_sha(rated), evidence=evidence,
               role="owner", decision=WITHDRAW, blind="", perspective=stored)
    return finish(config, row)


def record_structure(config, implementation_id: str, given: Sequence[Tuple[object, str]], brief: Dict[str, str], judge: str = "ai", by: str = "", evidence: str = "",
                     today: Optional[datetime.date] = None, loaded=None) -> Dict[str, str]:
    """Keep a structure fit rating of an implementation with the brief it was judged from: ``given`` is ``(level, reason)`` for Belongs and Builds. It counts while the implementation's specification
    is unchanged, and a person's counts over an AI's."""
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as structure_fit_measure
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    rated = implementation_row(loaded, implementation_id)
    if rated is None:
        raise ValueError(f"{implementation_id!r} is not an implementation of the specifications")
    if missing := provenance.problem(dict(judge=judge, role="owner", by=by, evidence=evidence)):
        raise ValueError(missing)
    found = structure_fit_measure.fit(given)
    row = dict(date=(today or datetime.date.today()).isoformat(), metric_id=STRUCTURE_METRIC, impl=implementation_id, score=f"{found.score:g}",
               answers=json.dumps([a.as_dict() for a in found.answers], ensure_ascii=False), judge=provenance.judge_of(dict(judge=judge)), by=by, note="",
               spec_sha=spec_sha(rated), evidence=evidence, role="owner", decision="", blind="", perspective="", brief=json.dumps(brief, ensure_ascii=False))
    return finish(config, row)


def implementation_row(loaded, implementation_id: str) -> Optional[Dict[str, str]]:
    return next((r for r in loaded.implementations if (r.get("implementation_id") or "").strip() == implementation_id), None)


def structure_rating(config, implementation_id: str, loaded):
    """The structure fit that counts for an implementation (``Fit``), or ``None``: not rated, rated on an earlier version of its specification, or against levels since rewritten."""
    rated = implementation_row(loaded, implementation_id)
    rows = [r for r in read_ratings(config) if r.get("metric_id") == STRUCTURE_METRIC and r.get("impl") == implementation_id and r.get("spec_sha") == spec_sha(rated)]
    row = newest_that_counts(config, rows, False) if rated and rows else None
    if row is None:
        return None
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as structure_fit_measure
    try:
        answers = json.loads(row.get("answers") or "[]")
        found = structure_fit_measure.fit([(a["level"], a["reason"]) for a in answers])
    except (ValueError, KeyError, TypeError):
        return None
    return found if [a.meaning for a in found.answers] == [a.get("meaning") for a in answers] else None


def answers_of(config, metric: Dict[str, str], row: Dict[str, str]) -> List[rating_scale.Answer]:
    """A recorded rating's answers, read back on the metric's scale, each with the meaning its question's area gives its level."""
    scale = scale_of(config, metric)
    given = json.loads(row.get("answers") or "[]")
    return [rating_scale.answer(scale, a["question"], float(a["weight"]), a["level"], a["reason"], a.get("question_id", ""), scale.area_at(i, len(given)))
            for i, a in enumerate(given)]


def judgement(config, metric_id: str, arm: str, loaded=None, person: bool = False) -> Tuple[Optional[Dict[str, str]], str]:
    """``(row, why none)``: the judgement that counts on the specification as it is now, rating or explicit choice alike: the newest by a verified person,
    else (unless a person is required) the newest by the AI. A rating counts only when it answers the metric's own questions on its scale; a
    choice only when its judge decides (``provenance.decides``)."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    arm = rated_id(config, loaded, metric_row(loaded, metric_id) or {}, arm)
    current, rows = current_rows(config, loaded, metric_id, arm)
    if not rows:
        return None, "no tier 1 rating or choice is recorded"
    if not current:
        return None, why_none(config, loaded, metric_id, arm)
    metric = metric_row(loaded, metric_id)
    valid = [r for r in current if (r.get("decision") == CHOOSE and provenance.decides(config, r, person)[0])
             or (r.get("decision") != CHOOSE and answered_on_scale(config, loaded, metric, r))]
    found = newest_that_counts(config, valid, person)
    if found is None:
        if person or provenance.person_required(config):
            return None, "a person's judgement is required and none counts"
        if valid:
            return None, "only raters' or blind ratings are recorded, and those inform the owner; no owner's rating or choice counts yet"
        return None, ("its tier 1 rating does not answer the metric's own questions and weights on its scale's current levels (a bare number, "
                      "other questions or weights, or anchors since rewritten); rate it again")
    return found, ""


def why_none(config, loaded, metric_id: str, arm: str) -> str:
    """Why no row stands on the specification as it is now: every one was withdrawn, or the ratings were of an earlier version of it."""
    now = spec_sha(rated_spec(loaded, metric_row(loaded, metric_id), arm, config))
    if any(r.get("decision") == WITHDRAW and r.get("spec_sha") == now for r in read_ratings(config)
           if r.get("metric_id") == metric_id and r.get("impl") == arm):
        return "every tier 1 judgement of its specification as it is now was withdrawn; rate it again"
    return "its tier 1 rating was of an earlier version of its specification; rate it again"


def current_rows(config, loaded, metric_id: str, arm: str) -> Tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    """``(rows on the specification as it is now, every row for the arm)``."""
    rows = [r for r in read_ratings(config) if r.get("metric_id") == metric_id and r.get("impl") == arm]
    now = spec_sha(rated_spec(loaded, metric_row(loaded, metric_id), arm, config))
    return after_withdrawals(config, [r for r in rows if r.get("spec_sha") == now]), rows


def intent_parents(config) -> Dict[str, str]:
    """``intent id -> parent intent id`` ("" for the top intent), from the intent hierarchy (``intents.discover``)."""
    from esoi.structure.intent_registry import intents
    return {i.intent_id: i.parent for i in intents.discover(config)}


def intent_chain(config, intent_id: str, parents: Optional[Dict[str, str]] = None) -> List[str]:
    """The intent and its ancestors, nearest first, up to the top intent."""
    parents = intent_parents(config) if parents is None else parents
    chain = [intent_id]
    while parents.get(chain[-1]) and parents[chain[-1]] not in chain:
        chain.append(parents[chain[-1]])
    return chain


def own_intent(metric: Dict[str, str], rated: Optional[Dict[str, str]]) -> str:
    """The intent a rated specification belongs to (every loaded specification carries ``intent_id``, an intent's being itself), else its metric's."""
    return ((rated or {}).get("intent_id") or metric.get("intent_id") or "").strip()


def stored_perspective(config, metric: Dict[str, str], rated: Optional[Dict[str, str]], perspective: str) -> str:
    """What a row stores for the perspective asked: ``""`` for the specification's own intent (also when it is named), else an ancestor intent's id;
    anything else is a ``ValueError`` naming the allowed intents."""
    perspective, own = (perspective or "").strip(), own_intent(metric, rated)
    if not perspective or perspective == own:
        return ""
    chain = intent_chain(config, own)
    if perspective not in chain:
        raise ValueError(f"perspective {perspective!r} is not an intent this specification can be rated from; allowed: {', '.join(chain)}")
    return perspective


def perspective_ranks(config, rows: Sequence[Dict[str, str]]) -> Dict[int, int]:
    """``id(row) -> rank``: a row with no perspective (the specification's own intent, the lowest) ranks below every row with one, and a perspective
    nearer the top intent ranks above a lower one."""
    named = [r for r in rows if (r.get("perspective") or "").strip()]
    parents = intent_parents(config) if named else {}
    return {id(r): (-(len(intent_chain(config, r["perspective"].strip(), parents)) - 1) if (r.get("perspective") or "").strip() else -10 ** 6)
            for r in rows}


def kind_of(row: Dict[str, str]) -> str:
    """The kind of judge a row is by: ``person`` or ``ai``."""
    return "person" if provenance.is_person(row) else "ai"


def after_withdrawals(config, rows: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """The rows (oldest first) that still stand: a withdrawal cancels every earlier row of the same kind of judge at its perspective or a lower
    one, and is itself no judgement."""
    ranks = perspective_ranks(config, rows)
    return [r for i, r in enumerate(rows) if r.get("decision") != WITHDRAW
            and not any(w.get("decision") == WITHDRAW and kind_of(w) == kind_of(r) and ranks[id(w)] >= ranks[id(r)] for w in rows[i + 1:])]


def newest_that_counts(config, rows: List[Dict[str, str]], person: bool) -> Optional[Dict[str, str]]:
    """The verified person's row, else (unless a person is required) the AI's, among the owner's judgements, the highest perspective first and then the newest: a rater's
    judgement is an assessment the owner weighs, and a blind rating is a reliability test, so neither decides."""
    rows = [r for r in after_withdrawals(config, rows) if provenance.is_owner(r) and r.get("blind") != "yes"]
    people = [r for r in rows if provenance.is_person(r) and verified(config, r)[0]]
    machines = [] if person or provenance.person_required(config) else [r for r in rows if provenance.judge_of(r) == "ai"]
    found = people or machines
    ranks = perspective_ranks(config, found)
    best = None
    for r in found:   # oldest first: the highest perspective wins, and among equals the newest
        if best is None or ranks[id(r)] >= ranks[id(best)]:
            best = r
    return best


def counted(config, metric_id: str, arm: str, loaded=None, person: bool = False) -> Tuple[Optional[Dict[str, str]], str]:
    """``(rating, why none)``: the rating that counts among those on the specification as it is now that answer the metric's own questions on its
    scale: the newest by a person, else the newest by an AI. With ``person`` (or ``[tier_one] owner = "human"``), only a person's."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    arm = rated_id(config, loaded, metric_row(loaded, metric_id) or {}, arm)
    current, rows = current_rows(config, loaded, metric_id, arm)
    ratings = [r for r in current if r.get("decision") != CHOOSE]
    if not [r for r in rows if r.get("decision") not in (CHOOSE, WITHDRAW)]:
        return None, "no tier 1 rating is recorded"
    if not ratings:
        return None, why_none(config, loaded, metric_id, arm)
    metric = metric_row(loaded, metric_id)
    valid = [r for r in ratings if answered_on_scale(config, loaded, metric, r)]
    if not valid:
        return None, ("its tier 1 rating does not answer the metric's own questions with defined levels and reasons (a bare number, other "
                      "questions or other weights); rate it again")
    found = newest_that_counts(config, valid, person)
    if found is None:
        return None, ("a person's rating is required and none counts" if person or provenance.person_required(config) else
                      "its person's rating has no evidence the project's verifier accepts")
    return found, ""


def chosen(config, metric_id: str, arm: str, loaded=None, person: bool = False) -> Optional[Dict[str, str]]:
    """The owner's explicit choice of the implementation that counts, on the specification as it is now, or ``None``."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    current, _ = current_rows(config, loaded, metric_id, arm)
    decisions = [r for r in current if r.get("decision") == CHOOSE and provenance.decides(config, r, person)[0]]
    return newest_that_counts(config, decisions, person)


def answered_on_scale(config, loaded, metric: Dict[str, str], row: Dict[str, str]) -> bool:
    """Whether a recorded rating answers exactly the metric's own questions, with their weights, each at a defined level with a reason, against
    the anchors the scale has now (each answer keeps its level's meaning), and its score is the one they come to."""
    try:
        scale = scale_of(config, metric)
        given = json.loads(row.get("answers") or "[]")
        asked = asked_for(config, loaded, metric)
        if [(a.get("question_id"), float(a["weight"])) for a in given] != [(qid, w) for qid, _, w in asked]:
            return False
        areas = areas_of(scale, asked)
        answered = [rating_scale.answer(scale, a["question"], float(a["weight"]), a["level"], a["reason"], a["question_id"], area)
                    for a, area in zip(given, areas)]
        if any(a.get("meaning") != answer.meaning or (a.get("area") or "") != answer.area for a, answer in zip(given, answered)):
            return False   # the scale's anchors (or a question's area) changed since: the rating was made against other meanings
        return abs(rating_scale.score(scale, answered) - float(row.get("score") or -1)) < 1e-6
    except (rating_scale.ScaleError, ValueError, KeyError, TypeError):
        return False


def levels_of(row: Dict[str, str]) -> Dict[str, object]:
    return {a.get("question_id") or a["question"]: rating_scale.level_of(a["level"]) for a in json.loads(row.get("answers") or "[]")}


def agreement(config, loaded=None, metric_id: str = "") -> Dict[str, Tuple[Optional[float], int]]:
    """``{metric id: (weighted kappa, questions compared)}`` between the owner's rating and a blind second rating of the same specification (a person, or
    a second AI rater, that did not see the owner's answers), question by question (n/a answers left out): the inter-rater reliability of the
    metric's scale. ``agreement_detail`` adds an interval."""
    return {mid: (kappa, n) for mid, (kappa, n, _) in agreement_detail(config, loaded, metric_id).items()}


def agreement_detail(config, loaded=None, metric_id: str = "") -> Dict[str, Tuple[Optional[float], int, Optional[Tuple[float, float]]]]:
    """``{metric id: (weighted kappa, questions compared, its bootstrap interval at ``stats.CONFIDENCE``)}`` (see ``agreement``)."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    pairs: Dict[str, List[Tuple[float, float]]] = {}
    rows = read_ratings(config)
    for i, person in enumerate(rows):
        if (person.get("blind") != "yes" or not person.get("answers") or (metric_id and person.get("metric_id") != metric_id)
                or not verified(config, person)[0]):
            continue
        before = [r for r in rows[:i] if r.get("blind") != "yes" and provenance.is_owner(r) and r.get("answers")
                  and r.get("metric_id") == person.get("metric_id") and r.get("impl") == person.get("impl")
                  and r.get("spec_sha") == person.get("spec_sha")]
        if not before:
            continue
        ai, mine = levels_of(before[-1]), levels_of(person)
        pairs.setdefault(person["metric_id"], []).extend(
            (ai[q], mine[q]) for q in mine if q in ai and not isinstance(ai[q], str) and not isinstance(mine[q], str))
    out: Dict[str, Tuple[Optional[float], int, Optional[Tuple[float, float]]]] = {}
    for mid, found in pairs.items():
        try:
            scale = scale_of(config, metric_row(loaded, mid))
            out[mid] = (weighted_kappa(found, scale), len(found), bootstrap_interval(found, scale))
        except (ValueError, rating_scale.ScaleError):
            continue
    return out


def blind_dissent(config, metric_id: str, arm: str, loaded=None, choice: Optional[Dict[str, str]] = None) -> Optional[Tuple[Dict[str, str], str]]:
    """``(blind rating, why)`` when the newest blind rating of the specification disagrees with the owner on passing: it fails where the owner's rating
    passes or the owner chose (``choice``), or passes where the owner's rating fails. Tier 1 holds until it is answered (``answered``): a
    person's dissent only by a person's judgement, a second AI's by an owner's judgement that names it."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    if choice is not None:
        return choice_dissent(config, loaded, metric_id, arm, choice)
    owner, _ = counted(config, metric_id, arm, loaded)
    if owner is None:
        return None
    metric = metric_row(loaded, metric_id)
    current, _ = current_rows(config, loaded, metric_id, arm)
    blind = [r for r in current if r.get("blind") == "yes" and r.get("answers") and answered_on_scale(config, loaded, metric, r)]
    if not blind:
        return None
    dissent = blind[-1]
    scale = scale_of(config, metric)
    mine, theirs = rating_scale.passes(scale, answers_of(config, metric, owner)), rating_scale.passes(scale, answers_of(config, metric, dissent))
    if mine[0] == theirs[0]:
        return None
    if current.index(owner) > current.index(dissent) and answered(owner, dissent):
        return None
    return dissent, dissent_text(config, metric, dissent, mine[0])


def dissent_text(config, metric: Dict[str, str], dissent: Dict[str, str], owner_passes: bool) -> str:
    reasons = "; ".join(a.reason for a in answers_of(config, metric, dissent))
    who = "a person's" if provenance.is_person(dissent) else "a second AI's"
    tail = ("; only a person's judgement lifts a person's dissent" if provenance.is_person(dissent) else
            "; the owner rates again naming it (answering=), or a person judges")
    return f"{who} blind rating ({dissent.get('by', '')}) {'does not pass' if owner_passes else 'passes'} where the owner's does: {reasons}{tail}"


def choice_dissent(config, loaded, metric_id: str, arm: str, choice: Dict[str, str]) -> Optional[Tuple[Dict[str, str], str]]:
    """The newest blind rating that does not pass, standing against the owner's choice unless the choice answers it (``answered``)."""
    metric = metric_row(loaded, metric_id)
    current, _ = current_rows(config, loaded, metric_id, arm)
    blind = [r for r in current if r.get("blind") == "yes" and r.get("answers") and answered_on_scale(config, loaded, metric, r)]
    if not blind:
        return None
    dissent = blind[-1]
    if rating_scale.passes(scale_of(config, metric), answers_of(config, metric, dissent))[0]:
        return None
    if current.index(choice) > current.index(dissent) and answered(choice, dissent):
        return None
    return dissent, dissent_text(config, metric, dissent, True)


def answered(owner: Dict[str, str], dissent: Dict[str, str]) -> bool:
    """Whether a newer owner rating answers a blind dissent: a person's dissent only by a person's judgement; a second AI's by a re-rating that
    names it (``answering=``, its note begins ``ANSWERS``) or by a person's judgement."""
    if provenance.is_person(dissent):
        return provenance.is_person(owner)
    return provenance.is_person(owner) or (owner.get("note") or "").startswith(f"{ANSWERS} {dissent.get('by', '')}".strip())


def held_by_blind(config, loaded) -> List[Tuple[str, str, str]]:
    """``(metric id, arm, why)`` for each implementation whose tier 1 a newer blind rating holds (``blind_dissent``)."""
    out = []
    for metric_id, arm in sorted({(r.get("metric_id", ""), r.get("impl", "")) for r in read_ratings(config) if r.get("blind") == "yes"}):
        try:
            found = blind_dissent(config, metric_id, arm, loaded)
        except (ValueError, rating_scale.ScaleError):
            continue
        if found:
            out.append((metric_id, arm, found[1]))
    return out


def stopped_counting(config, loaded) -> List[Tuple[str, str, str]]:
    """``(metric id, arm, why)`` for each implementation whose ratings no longer count: its specification changed, or the metric's questions or weights
    did (a case added changes the case-kind weights), or the row is a bare number. Each needs rating again."""
    out = []
    for metric_id, arm in sorted({(r.get("metric_id", ""), r.get("impl", "")) for r in read_ratings(config) if r.get("decision") not in (CHOOSE, WITHDRAW)}):
        try:
            found, why = judgement(config, metric_id, arm, loaded)
        except (ValueError, rating_scale.ScaleError):
            continue
        if found is None:
            out.append((metric_id, arm, why))
    return out


def pooled_agreement(config, loaded) -> Dict[Tuple[str, str], Tuple[Optional[float], int, Optional[Tuple[float, float]]]]:
    """``{(scale, rater kind): (weighted kappa, comparisons, bootstrap interval at ``stats.CONFIDENCE``)}``, pooled over every metric that rates on the same scale, with
    ``human`` (a person's blind rating against the owner's: reliability) apart from ``ai`` (a second AI's: consistency between models)."""
    pairs: Dict[Tuple[str, str], List[Tuple[float, float]]] = {}
    scales: Dict[str, rating_scale.Scale] = {}
    rows = read_ratings(config)
    for i, second in enumerate(rows):
        if second.get("blind") != "yes" or not second.get("answers") or not verified(config, second)[0]:
            continue
        try:
            scale = scale_of(config, metric_row(loaded, second["metric_id"]))
        except (ValueError, rating_scale.ScaleError):
            continue
        before = [r for r in rows[:i] if r.get("blind") != "yes" and provenance.is_owner(r) and r.get("answers")
                  and r.get("metric_id") == second.get("metric_id") and r.get("impl") == second.get("impl")
                  and r.get("spec_sha") == second.get("spec_sha")]
        if not before:
            continue
        key = (scale.source if scale.source in rating_scale.NAMED else f"{second['metric_id']}'s scale", "human" if provenance.is_person(second) else "ai")
        scales[key[0]] = scale
        first, mine = levels_of(before[-1]), levels_of(second)
        pairs.setdefault(key, []).extend((first[q], mine[q]) for q in mine if q in first and not isinstance(first[q], str) and not isinstance(mine[q], str))
    return {key: (weighted_kappa(found, scales[key[0]]), len(found),
                  bootstrap_interval(found, scales[key[0]]) if len(found) >= KAPPA_EVIDENCE else None)
            for key, found in pairs.items()}


def unreliable_untested(config, loaded) -> List[Tuple[str, int, int]]:
    """``(scale, human comparisons, AI comparisons)`` for each scale with counted ratings whose reliability is untested: fewer than
    ``KAPPA_EVIDENCE`` pooled comparisons with a person's blind rating. A second AI's agreement is consistency between models, never reliability."""
    pooled = pooled_agreement(config, loaded)
    used = set()
    for r in read_ratings(config):
        if r.get("answers") and provenance.is_owner(r) and r.get("blind") != "yes":
            try:
                scale = scale_of(config, metric_row(loaded, r["metric_id"]))
            except (ValueError, rating_scale.ScaleError):
                continue
            used.add(scale.source if scale.source in rating_scale.NAMED else f"{r['metric_id']}'s scale")
    return [(name, pooled.get((name, "human"), (None, 0, None))[1], pooled.get((name, "ai"), (None, 0, None))[1]) for name in sorted(used)
            if pooled.get((name, "human"), (None, 0, None))[1] < KAPPA_EVIDENCE]


def undistinguished(config, loaded) -> List[Tuple[str, Tuple[str, ...]]]:
    """``(metric id, arms)`` for each group of implementations whose counted ratings answer every question at the same level: the metric's
    scale does not make the distinction selection needs between them (``rating_scale.ties``)."""
    out: List[Tuple[str, Tuple[str, ...]]] = []
    for metric_id in sorted({r.get("metric_id", "") for r in read_ratings(config)}):
        try:
            metric = metric_row(loaded, metric_id)
            scale = scale_of(config, metric)
        except (ValueError, rating_scale.ScaleError):
            continue
        rated: Dict[str, List[rating_scale.Answer]] = {}
        for arm in sorted({r.get("impl", "") for r in read_ratings(config) if r.get("metric_id") == metric_id}):
            row, _ = counted(config, metric_id, arm, loaded)
            if row is not None:
                rated[arm] = answers_of(config, metric, row)
        out += [(metric_id, arms) for arms in rating_scale.ties(rated)]
    return out


def accept_evidence(config, row: Dict[str, str]) -> Tuple[bool, str]:
    """Kept only so a configuration from 0.11.0 that names it still loads: it does what the default does with no verifier named."""
    return bool((row.get("evidence") or "").strip()), "it has no evidence"


def corrections(config, metric_id: str = "") -> List[Dict[str, object]]:
    """Each question a person answered differently from the AI rating it corrected (the newest AI rating of the same specification before it): the
    AI's level and the person's, with their meanings and the person's reason. What an AI rater learns from."""
    out: List[Dict[str, object]] = []
    rows = read_ratings(config)
    for i, person in enumerate(rows):
        if (not provenance.is_person(person) or not person.get("answers") or (metric_id and person.get("metric_id") != metric_id)
                or not verified(config, person)[0]):
            continue
        before = [r for r in rows[:i] if provenance.judge_of(r) == "ai" and r.get("answers") and r.get("metric_id") == person.get("metric_id")
                  and r.get("impl") == person.get("impl") and r.get("spec_sha") == person.get("spec_sha")]
        if not before:
            continue
        ai = {a.get("question_id") or a["question"]: a for a in json.loads(before[-1]["answers"])}
        for a in json.loads(person["answers"]):
            mine = ai.get(a.get("question_id") or a["question"])
            if mine and str(mine["level"]) != str(a["level"]):
                out.append(dict(metric_id=person["metric_id"], impl=person["impl"], question=a["question"], ai=mine["level"],
                                ai_meaning=mine["meaning"], person=a["level"], person_meaning=a["meaning"], reason=a["reason"],
                                by=person.get("by", "")))
    return out


def recorded_runs(config, metric: Dict[str, str]) -> List[str]:
    """The newest recorded run of each arm of each component a metric's command runs, as lines: the run evidence a metric's metric judges from."""
    from esoi.optimization.leaderboard import results_log
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry.registry import harness_arms
    history = results_log.all_results(config.results_path)
    lines = []
    for component in dict.fromkeys(c for c, _ in harness_arms(config, metric.get("command", ""))):
        for arm, rows in sorted(history.get(component, {}).items()):
            r = rows[-1]
            why = stale_reason(config, component, r, True)
            lines.append(f"- {component}/{arm}: {r.get('passed')} of {r.get('cases')} cases, sample {r.get('sample') or 'whole set'}, "
                         f"{r.get('model_calls') or 0} model calls, {r.get('date')}; " + (f"stale: {why}" if why else "current"))
    return lines


def linked_specs(config, loaded, entity: str, rated: Dict[str, str]) -> List[Tuple[str, Dict[str, str]]]:
    """The specifications ``rated`` links to, one hop, from its ``*_id`` and ``*_ids`` cells (and an intent's ``implements``), each once."""
    from esoi.structure.intent_registry.tables import ids
    index = {(e, (r.get(dict(ENTITY_KEYS)[e]) or "").strip()): r for e, r in every_spec(config, loaded)}
    own = (entity, (rated.get(dict(ENTITY_KEYS)[entity]) or "").strip())
    found: Dict[Tuple[str, str], Dict[str, str]] = {}
    for key, value in rated.items():
        if not (key.endswith("_id") or key.endswith("_ids") or key == "implements") or not (value or "").strip():
            continue
        kind = "intent" if key == "implements" else next((e for e, _ in ENTITY_KEYS if e in key), "")
        for each in ids(value) if kind else []:
            if (kind, each) in index and (kind, each) != own:
                found[(kind, each)] = index[(kind, each)]
    return [(kind, row) for (kind, _), row in found.items()]


def perspective_line(config, metric: Dict[str, str], rated: Optional[Dict[str, str]], perspective: str) -> str:
    """The one line that opens a brief after the metric: the intent whose owner the rater acts as, with its vision statement."""
    from esoi.structure.intent_registry import intents
    stored = stored_perspective(config, metric, rated, perspective)
    intent = stored or own_intent(metric, rated)
    row = next((i.row for i in intents.discover(config) if i.intent_id == intent), {})
    return f"You are rating as the owner of intent {intent} ({row.get('name', '')}): {(row.get('vision_statement') or '').strip()}"


def specification_brief(config, loaded, metric: Dict[str, str], arm: str, owner_words: str, perspective: str = "", field: str = "") -> str:
    """The brief of a specification rated on the specification-quality scale: the metric, the specification, its one-hop links, the template's questions for its
    type, the owner's own words when given, what the owner's corrections of earlier AI text teach (for the one field when ``field`` is given), then the
    scale, the questions and the closing instruction."""
    from esoi.structure.intent_registry import one_liner, specs
    from esoi.understanding.specification_writing import learning
    entity, rated = any_spec(config, loaded, arm)
    if rated is None:
        raise ValueError(f"{arm!r} is not a specification that {metric.get('metric_id')} rates")
    scale = scale_of(config, metric)
    lines = ["# Tier 1 rating", f"Metric: {metric.get('metric_id')}: {metric.get('purpose', '')}",
             perspective_line(config, metric, rated, perspective), "",
             f"Rated specification ({entity}): " + json.dumps({k: v for k, v in rated.items() if v}, ensure_ascii=False)]
    lines += [f"Connected {kind} {row.get(dict(ENTITY_KEYS)[kind])} ({row.get('name', '')}): " + " ".join(row[f].strip() for f in GIST[kind] if (row.get(f) or "").strip())
              for kind, row in linked_specs(config, loaded, entity, rated)]
    asks = [r for r in specs.load_template().get(entity, []) if r.get("group") == "specify"]
    lines += ["", f"The template's prompt for each field of a {entity}:"] + [f"- {r['field_key']}: {one_liner.guidance(r)}" for r in asks]
    if entity == "solution":   # a solution's knowledge rows have the library's own prompts (not the template's)
        from esoi.understanding.solution_consideration import knowledge_template
        lines += ["", "The library's prompt for each field of a knowledge item the solution lists (library-defined, not the template's):"] + knowledge_template.prompt_lines()
    lines += learning.writing_lines(config, entity, field)
    lines += ["", "The owner's own words", owner_words.strip() or "none given"]
    lines += ["", "The scale:", scale.text(), "", "Questions (weight):"]
    lines += [f"- ({w:.3f}) {q}" for _, q, w in asked_for(config, loaded, metric)]
    lines += [f"Why these weights: {scale.weights_because or rating_scale.DEFAULT_QUESTIONS_BECAUSE}", "", SPECIFICATION_CLOSING]
    return "\n".join(lines)


CLOSING = ("Answer every question with exactly one level of the scale (or n/a where the domain says too little) and a one-sentence reason "
           "grounded in the domain; never another number. The score is computed from your levels. Judge only from the domain. If this "
           "{noun} differs from another in a way that matters for choosing between them but the levels put both on the same level, "
           "say so in the reason and name the difference: the scale needs a level there.")


SPECIFICATION_CLOSING = ("Answer every question with exactly one level of the scale (or n/a) and a one-sentence reason; never another number. "
                         "Below level 1, the reason quotes the words in the rated specification that hold it at its level. Judge only from the domain. "
                         "The skill's principles decide what is worth specifying and where to stop: judge whether the specification serves its intent's "
                         "purpose, as a judgement of usefulness and not a count of fields.")

# What a linked specification contributes to a brief: the fields that say what it means, not the whole specification.
GIST = {"intent": ("vision_statement",), "problem": ("description",), "ideal": ("principle",), "solution": ("purpose", "approach"),
        "implementation": ("description",), "metric": ("purpose",)}


def brief(config, metric_id: str, arm: str, loaded=None, owner_words: str = "", perspective: str = "", field: str = "") -> str:
    """The brief of ``rated_brief`` followed by the interpretive framework the call carries (the caller's, else the project's, else the author's),
    so every rating and every writing of a specification is judged under it and no brief cites an assumption by hand."""
    from esoi.runtime.implementation_selection import call_context
    from esoi.standards.interpret_philosophy import framework as shape
    text = rated_brief(config, metric_id, arm, loaded, owner_words, perspective, field)
    return text + "\n\nJudge as this interpretive framework does, and where it states a position that bears on a question, follow it:\n" + shape.render(call_context.RESOLVED.get() or call_context.resolve(call_context.LAYER.get(), getattr(config, "root", None)))


def rated_brief(config, metric_id: str, arm: str, loaded=None, owner_words: str = "", perspective: str = "", field: str = "") -> str:
    """Everything a tier 1 rater needs, as text: the intent, the solution with its problems and ideals, the specification rated, the metric, the scale
    (construct, object, domain, every level), the questions with their weights and the reason for them, and the corrections people made to
    earlier AI ratings of this metric, question by question."""
    from esoi.structure.intent_registry import intents, registry as registry_module
    from esoi.structure.intent_registry.tables import ids
    loaded = loaded or registry_module.load(config)
    metric = metric_row(loaded, metric_id)
    arm = arm_of(config, metric, arm)
    if rates_any_spec(config, metric):
        return specification_brief(config, loaded, metric, arm, owner_words, perspective, field)
    rated = rated_spec(loaded, metric, arm, config)
    if rated is None:
        raise ValueError(f"{arm!r} is not an implementation (or measured metric) that {metric_id} rates")
    solution_id = next(iter(ids((rated if ids(metric.get("measures_metric_ids", "")) else metric).get("solution_ids", "")) or
                            [rated.get("solution_id", "")]), "")
    solution = next((s for s in loaded.solutions + loaded.specifications if s.get("solution_id") == solution_id), {})
    problems, ideals = linked(loaded, solution_id)
    top = [r for r in intents.read_tree(config.structure, "intent.csv") if not (r.get("implements") or "").strip()]
    scale = scale_of(config, metric)
    lines = ["# Tier 1 rating", f"Metric: {metric_id}: {metric.get('purpose', '')}", perspective_line(config, metric, rated, perspective), ""]
    lines += [f"Intent {r.get('intent_id', '')}: {r.get('vision_statement', '')}" for r in top[:1]]
    lines += ["", f"Solution {solution_id}: " + json.dumps({k: v for k, v in solution.items() if v}, ensure_ascii=False)]
    lines += [f"Problem {p.get('problem_id')}: " + json.dumps({k: v for k, v in p.items() if v}, ensure_ascii=False) for p in problems]
    lines += [f"Ideal {i.get('ideal_id')}: " + json.dumps({k: v for k, v in i.items() if v}, ensure_ascii=False) for i in ideals]
    lines += ["", "Rated specification: " + json.dumps({k: v for k, v in rated.items() if v}, ensure_ascii=False), "", "The scale:", scale.text(), "",
              "Questions (weight):"]
    lines += [f"- ({w:.3f}) {q}" for _, q, w in asked_for(config, loaded, metric)]
    if ids(metric.get("measures_metric_ids", "")):
        lines += ["", "Recorded runs of the metric rated (inside the domain: arm, cases passed, sample, model calls, date, newest per arm):"]
        lines += recorded_runs(config, rated) or ["- none recorded"]
    lines += [f"Why these weights: {scale.weights_because or rating_scale.DEFAULT_QUESTIONS_BECAUSE}", "",
              CLOSING.format(noun="implementation")]
    past = corrections(config, metric_id)
    if past:
        lines += ["", "Where people corrected earlier AI ratings of this metric (learn from them):"]
        lines += [f"- {c['impl']}, {c['question']}: AI chose {c['ai']} ({c['ai_meaning']}); {c['by'] or 'a person'} chose {c['person']} "
                  f"({c['person_meaning']}) because {c['reason']}" for c in past]
    return "\n".join(lines)
