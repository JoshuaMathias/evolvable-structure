"""The standard tiers of cascading conditionals (the skill's principle 10), and a small read API over them for other programs.

Every stage of a metric's ``cascading_conditionals`` has a tier, written (``tier=``) or inferred (``stage_tiers``):

* Tier 1: needs no implementation. Qualitative questions about the implementation's fields, answered and turned into a number by weights
  (``tier_one_questions``). It is the preference of the intent's owner or a person, overridden only by higher tiers. Its ratings are kept in
  ``tier_one_ratings.csv`` beside the results log (``record_tier_one``), one row per rating with who judged: ``ai``, ``owner`` or ``human``. A
  person's rating is a correction, kept apart from the AI's rather than written over it: the newest person's rating counts when there is one,
  else the newest AI rating, and the AI's ratings stay to learn from. A person carries out tier 1 by explicit choice with a rating of 1. A
  counting result at a higher tier overrides tier 1, so an implementation with one passes tier 1 whatever its rating.
* Tier 2: free, on the implementation (a unit test, a formal review, a syntax check, a policy). Tier 3: a real single case or end to end, mocking
  nothing relevant to the solution's purpose. Tier 4: a diverse set of 30 representative cases (non-deterministic) or sufficient edge cases
  (deterministic). Tiers 5 and up: as needed. Final: as objective as possible.
* A tier is passed when its stage's gate is met (the condition for running the next stage). A stage with no gate is passed by a counting result.
  Tier 1 with no ``min-pass-rate`` passes at a score of ``TIER_ONE_FLOOR``.
* Stop on failure, by default: ``failure-if-one`` at tier 4 (while one implementation is under consideration), ``never`` at the final tier and
  every other tier (``stops_on_failure``). A stage's ``stop=`` overrides it.

The read API takes a solution id and an implementation (its arm name, or ``solution:arm`` as the records write it):
``passed_tier`` (the highest tier passed, in order), ``tier_allowed`` (whether running tier N is allowed: every stage before it passed) and
``tier_status`` (both, for every implementation, with the reason). Rescoring follows the metric run policy: a result whose implementation or
cases changed is stale and counts as not run, and it is rerun only when what it teaches is worth its cost (``esoi run --stale --for-decision``)."""
from __future__ import annotations

import csv
import datetime
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from esoi.optimization.leaderboard.cascade_stages import FINAL_TIER, Stage, load_stages

FINAL = 99                     # the number the final tier sorts as; written tiers are 1 to 98 below it
TIER_ONE_FLOOR = 0.5           # the tier 1 score that passes when the idea stage writes no min-pass-rate
DEFAULT_SCALE = "default"      # scale=default on an idea stage: ESOI's default questions, each answered as a probability from 0 to 1
SCALE_MEANING = ("each answer is a probability from 0 to 1: 0 means it certainly would not, 0.5 means as likely as not, "
                 "1 means it certainly would; the score is the weighted sum of the answers")
PURPOSE_QUESTION = "How likely would the implementation achieve the purpose of this metric through implementing the solution?"
PROBLEM_QUESTION = "How likely would the implementation solve this problem: {}?"
IDEAL_QUESTION = "How likely would the implementation bring about this ideal: {}?"
TIER_QUESTIONS = {
    2: "How likely is it that the implementation correctly implements its specification?",
    3: "How likely is it that the implementation works as intended?",
    4: "How likely does the implementation correctly handle a diverse set of cases?",
}
JUDGES = ("ai", "owner", "human")
RATINGS_FILE = "tier_one_ratings.csv"
RATING_FIELDS = ("date", "metric_id", "impl", "score", "judge", "by", "note")


def label(tier: Optional[int]) -> str:
    """``"final"`` for the final tier, else the number (blank for no tier)."""
    return "" if tier is None else FINAL_TIER if tier == FINAL else str(tier)


def number(tier) -> int:
    """A tier given as a number, a digit string or ``"final"``, as the number it sorts by."""
    return FINAL if str(tier).strip().lower() == FINAL_TIER else int(tier)


def base_tier(stage: Stage) -> int:
    """The tier a stage's kind suggests when none is written."""
    if stage.idea:
        return 1
    if stage.real is False:
        return 2
    return 3 if stage.sample == "sample:1" else 4


def stage_tiers(stages: Sequence[Stage]) -> List[Optional[int]]:
    """The tier of each stage: the written one, else inferred (see ``cascade_stages``), each at least one above the tier before it. Public
    evidence and a pure inheritance have no tier of their own unless one is written."""
    found: List[Optional[int]] = []
    previous = 0
    for stage in stages:
        if stage.tier:
            tier = number(stage.tier)
        elif stage.public or (stage.unrun and not stage.idea):
            found.append(None)
            continue
        else:
            tier = max(base_tier(stage), previous + 1)
        found.append(tier)
        previous = tier
    return found


def stops_on_failure(stage: Stage, tier: Optional[int], considered: int = 1) -> bool:
    """Whether a run of this stage stops at the first failing case, ``considered`` being how many implementations of the solution are still under
    consideration (not archived: ``esoi.optimization.leaderboard.archived.considered``)."""
    stop = stage.stop or ("failure-if-one" if tier == 4 else "never")
    return stop == "failure" or (stop == "failure-if-one" and considered <= 1)


def tier_one_questions(problems: Sequence[str] = (), ideals: Sequence[str] = ()) -> List[Tuple[str, float]]:
    """ESOI's default tier 1 questions with their weights: half on the purpose question, half shared by one question per problem and ideal
    connected to the solution. With none connected, the purpose question carries all the weight."""
    specs = [PROBLEM_QUESTION.format(p) for p in problems] + [IDEAL_QUESTION.format(i) for i in ideals]
    if not specs:
        return [(PURPOSE_QUESTION, 1.0)]
    return [(PURPOSE_QUESTION, 0.5)] + [(q, 0.5 / len(specs)) for q in specs]


def tier_one_score(questions: Sequence[Tuple[str, float]], answers: Sequence[float]) -> float:
    """The weighted sum of the answers (each a probability from 0 to 1), one per question in order."""
    if len(answers) != len(questions):
        raise ValueError(f"{len(answers)} answers for {len(questions)} questions")
    if any(not 0 <= a <= 1 for a in answers):
        raise ValueError("every answer is a probability from 0 to 1")
    return round(sum(w * a for (_, w), a in zip(questions, answers)), 4)


def ratings_path(config) -> Path:
    return Path(config.results_path).with_name(RATINGS_FILE)


def record_tier_one(config, metric_id: str, impl: str, score: float, judge: str = "ai", by: str = "", note: str = "",
                    today: Optional[datetime.date] = None) -> Dict[str, str]:
    """Append one tier 1 rating. A person's rating (``owner`` or ``human``) is a correction kept beside the AI's, never over it."""
    if judge not in JUDGES:
        raise ValueError(f"judge {judge!r} is not one of {', '.join(JUDGES)}")
    if not 0 <= score <= 1:
        raise ValueError("a tier 1 score is from 0 to 1")
    row = dict(date=(today or datetime.date.today()).isoformat(), metric_id=metric_id, impl=arm_name(impl), score=f"{score:g}", judge=judge,
               by=by, note=note)
    path = ratings_path(config)
    new = not path.exists() or path.stat().st_size == 0
    with open(path, "a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=RATING_FIELDS)
        if new:
            writer.writeheader()
        writer.writerow(row)
    return row


def tier_one_rating(config, metric_id: str, impl: str) -> Optional[Dict[str, str]]:
    """The tier 1 rating that counts: the newest by a person, else the newest by an AI, else ``None``."""
    path = ratings_path(config)
    if not path.exists():
        return None
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = [r for r in csv.DictReader(fh) if r.get("metric_id") == metric_id and r.get("impl") == arm_name(impl)]
    rows.sort(key=lambda r: r.get("date") or "")
    people = [r for r in rows if r.get("judge") in ("owner", "human")]
    return (people or rows or [None])[-1]


def arm_name(impl: str) -> str:
    """The arm an implementation id names: ``solution:arm`` and ``arm`` are the same implementation."""
    return (impl or "").rsplit(":", 1)[-1].strip()


@dataclass
class TierStatus:
    """Where one implementation stands on a solution's tiers."""
    impl: str
    metric_id: str = ""
    passed: Optional[int] = None            # the highest tier passed in order, or None
    next_tier: Optional[int] = None         # the first tier not passed, or None when every tier passed
    why: str = ""                           # why the next tier is not passed yet
    stages: List[Tuple[str, Optional[int], str]] = field(default_factory=list)   # (stage, tier, "passed" or why not)

    @property
    def passed_label(self) -> str:
        return label(self.passed)


def walk(config, metric: Dict[str, str], stages: List[Stage], tiers: List[Optional[int]], impl: str, standing, selected, component: str) -> TierStatus:
    """Follow one implementation through the stages in order, stopping at the first stage not passed."""
    from esoi.optimization.leaderboard import inherited_gate
    status = TierStatus(arm_name(impl), metric.get("metric_id", ""))
    gate = inherited_gate.inherited_gate(config, component, status.impl) if any(s.inherited for s in stages) else None
    for index, (stage, tier) in enumerate(zip(stages, tiers)):
        if tier is None:
            continue
        met, why = stage_passed(config, status, stage, index, standing, selected, gate)
        status.stages.append((stage.name, tier, "passed" if met else why))
        if not met:
            status.next_tier, status.why = tier, f"{stage.name} (tier {label(tier)}): {why}"
            return status
        status.passed = tier
    return status


def stage_passed(config, status: TierStatus, stage: Stage, index: int, standing, selected, gate) -> Tuple[bool, str]:
    """Whether one stage is passed for the implementation, and if not, why."""
    from esoi.optimization.leaderboard import stage_standings
    if stage.idea:
        rating = tier_one_rating(config, status.metric_id, status.impl)
        floor = stage.min_pass_rate if stage.min_pass_rate is not None else TIER_ONE_FLOOR
        score = float(rating.get("score") or 0) if rating else None
        if score is not None and score >= floor:
            return True, ""
        mine = standing.get(status.impl)
        if mine and any(i > index for i in mine.rows):   # tier 1 is overridden only by a higher tier's result
            return True, ""
        return False, "no tier 1 rating is recorded" if rating is None else f"its tier 1 score {score:g} ({rating.get('judge')}) is below {floor:g}"
    if stage.inherited and gate is not None:
        met, why = gate(stage)
        if not met or stage.unrun:
            return met, why
    mine = standing.get(status.impl)
    row = mine.rows.get(index) if mine else None
    if row is None:
        return False, f"expired: {mine.expired[index][1]}" if mine and index in mine.expired else "not run"
    return stage_standings.gate_met(stage, row, stage_standings.rival_row(selected, mine, index), config.evaluation)


def solution_cascade(config, loaded, solution_id: str) -> Tuple[Optional[Dict[str, str]], List[Stage], str]:
    """``(metric, stages, why none)``: the first metric of the solution with a readable cascade."""
    from esoi.structure.intent_registry.tables import ids
    solution = next((s for s in loaded.solutions if s.get("solution_id") == solution_id), None)
    if solution is None:
        return None, [], f"no solution {solution_id!r} in the records"
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    linked = ids(solution.get("metric_ids", "")) + [m["metric_id"] for m in loaded.metrics if solution_id in ids(m.get("solution_ids", ""))]
    for metric_id in dict.fromkeys(linked):
        if ids(by_id.get(metric_id, {}).get("measures_metric_ids", "")):
            continue   # a metric's metric evaluates a metric, not the solution's implementations
        stages, errors = load_stages(config, by_id.get(metric_id, {}))
        if stages and not errors:
            return by_id[metric_id], stages, ""
    return None, [], f"{solution_id} has no metric with readable cascading conditionals"


def tier_status(config, solution_id: str, impl: str = "", today: Optional[datetime.date] = None, loaded=None) -> Dict[str, TierStatus]:
    """``{arm: TierStatus}`` for every implementation with results (and ``impl`` whether it has any) on the solution's cascade. Empty, with
    nothing to say, when the solution has no cascade: ``solution_cascade`` gives the reason."""
    from esoi.optimization.leaderboard import cascade_report, results_log, stage_standings
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    metric, stages, why = solution_cascade(config, loaded, solution_id)
    if metric is None:
        return {}
    tiers = stage_tiers(stages)
    component, chosen = cascade_report.metric_arm(config, loaded, metric, [solution_id])
    history = results_log.all_results(config.results_path).get(component, {}) if component else {}
    standing = stage_standings.standings(stages, history, today, lambda row: stale_reason(config, component, row, True), config.evaluation)
    selected = standing.get(chosen)
    from esoi.optimization.leaderboard.archived import archived_arms
    gone = archived_arms(config, loaded)
    arms = sorted((set(standing) - gone) | ({arm_name(impl)} if impl else set()))
    return {arm: walk(config, metric, stages, tiers, arm, standing, selected, component) for arm in arms if not impl or arm == arm_name(impl)}


def passed_tier(config, solution_id: str, impl: str, today: Optional[datetime.date] = None) -> Optional[int]:
    """The highest tier the implementation passed on the solution's cascade, in order (``FINAL`` for the final tier), or ``None``."""
    found = tier_status(config, solution_id, impl, today).get(arm_name(impl))
    return found.passed if found else None


def tier_allowed(config, solution_id: str, tier, impl: str, today: Optional[datetime.date] = None) -> Tuple[bool, str]:
    """``(allowed, why)``: whether running tier ``tier`` (a number or ``"final"``) for the implementation is allowed by the cascade, that is,
    whether every stage before the first stage of that tier passed. A tier the cascade does not have is not allowed, and no tier is allowed
    for an archived implementation."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = registry_module.load(config)
    metric, stages, why = solution_cascade(config, loaded, solution_id)
    if metric is None:
        return False, why
    from esoi.optimization.leaderboard.archived import archived_arms
    if arm_name(impl) in archived_arms(config, loaded):
        return False, f"{arm_name(impl)} is archived, so no metric runs are expected of it"
    wanted = number(tier)
    tiers = stage_tiers(stages)
    if wanted not in tiers:
        return False, f"{metric['metric_id']} has no stage of tier {label(wanted)} (its tiers: {', '.join(label(t) for t in tiers if t is not None)})"
    status = tier_status(config, solution_id, impl, today, loaded)[arm_name(impl)]
    earlier = [t for t in tiers if t is not None and t < wanted]
    if not earlier or (status.passed is not None and status.passed >= max(earlier)):
        return True, f"every tier before {label(wanted)} passed" if earlier else f"tier {label(wanted)} is the first tier"
    return False, f"tier {label(wanted)} waits until tier {label(max(earlier))} passes; stopped at {status.why}"


def sample_matches(stage: Stage, sample: str) -> bool:
    """Whether a run with this sample label (``""`` for the whole set, ``sample:N``, ``only:...``) is a run of this stage, before it has run."""
    label = (sample or "").strip()
    if stage.unrun:
        return False
    if stage.sample == "full":
        return not label
    if stage.sample == "sample":
        return label.startswith("sample:")
    if stage.sample.startswith(("sample:", "only:")):
        return label == stage.sample
    return True


def run_stop_rule(config, component: str, sample: str, loaded=None) -> Tuple[bool, str]:
    """``(stops, why)``: whether a recorded run of ``component`` with this sample stops at its first failing case, by the stop rule of the stage
    it is a run of (``stops_on_failure``), the stage found on the first metric whose command runs the component. No cascade, no stop."""
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.structure.intent_registry.tables import ids
    from esoi.optimization.leaderboard.archived import considered
    loaded = loaded or registry_module.load(config)
    for metric in loaded.metrics:
        if component not in [c for c, _ in registry_module.harness_arms(config, metric.get("command", ""))]:
            continue
        stages, errors = load_stages(config, metric)
        if errors or not stages:
            continue
        numbers = stage_tiers(stages)
        for stage, tier in zip(stages, numbers):
            if tier is not None and sample_matches(stage, sample):
                owner = next(iter(ids(metric.get("solution_ids", ""))), "")
                count = considered(config, owner, loaded) if owner else 1
                if stops_on_failure(stage, tier, count):
                    return True, f"the stop rule of {metric['metric_id']}'s {stage.name} stage (tier {label(tier)}, {count} implementation(s) under consideration)"
                return False, ""
    return False, ""


MEASURES_COLUMN = "measures_metric_ids"   # on metrics.csv: the metrics this metric evaluates (it is their metric's metric)


def nondeterministic(stages: Sequence[Stage]) -> bool:
    """Whether a metric's result can vary between runs of the same implementation: one of its stages calls a model (``real=yes``)."""
    return any(s.real is True for s in stages)


def recursion_notes(config, metrics: Sequence[Dict[str, str]]) -> List[Tuple[str, str]]:
    """``(metric id, note)`` where the records depart from the skill's default stopping point of metric recursion (principle 4): a
    nondeterministic metric has a metric of its own (``measures_metric_ids``) whose cascade is a tier 1 stage the intent owner rates; a
    metric's metric stops at tier 1; a deterministic metric needs no metric's metric. Notes only: a person may choose otherwise."""
    from esoi.structure.intent_registry.tables import ids
    measured_by: Dict[str, List[str]] = {}
    for m in metrics:
        for target in ids(m.get(MEASURES_COLUMN, "")):
            measured_by.setdefault(target, []).append(m.get("metric_id", ""))
    notes: List[Tuple[str, str]] = []
    for m in metrics:
        mid = m.get("metric_id", "")
        stages, errors = load_stages(config, m)
        if errors or not stages:
            continue
        if ids(m.get(MEASURES_COLUMN, "")):
            above = [label(t) for t in stage_tiers(stages) if t is not None and t > 1]
            if above:
                notes.append((mid, f"it measures a metric, and metric recursion stops at tier 1 by default (the intent owner's rating), yet it has "
                                   f"tier(s) {', '.join(above)}; keep them only when they are worth their cost"))
            continue
        if nondeterministic(stages) and mid not in measured_by:
            notes.append((mid, f"a stage calls a model, so by default a metric of this metric (a metrics.csv row with {MEASURES_COLUMN}={mid} "
                               "and one tier 1 stage the intent owner rates) says whether it measures what the solution needs"))
        elif not nondeterministic(stages) and mid in measured_by:
            notes.append((mid, f"its stages call no model, so by default it needs no metric of its own ({', '.join(measured_by[mid])}); "
                               "keep it only when it is worth the complexity"))
    return notes
