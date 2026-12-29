"""Refuse to run the cases of a tier while an earlier stage of the component's metric has not passed for the implementation.

Which stage passed is read by the same logic that gates other programs (``leaderboard.tiers``: ``allowed_at`` and ``status_of``, on the recorded
results), for the metric that runs the component. This module only says which stage the chosen cases are a run of:

* a case belongs to the first stage whose own set holds it (an ``only:`` pattern, or the ``sample:N`` cases), so a named part of a tier is that
  tier and never a higher one; a run is of the highest tier any of its cases belongs to;
* cases no stage sets apart belong to the stage the run's sample label is a result of (``stage_standings.stage_index``).

A free stage on the full set stays runnable while it is the stage in hand: a run that cannot call a model is then a part of it. An ablation or
validity arm is not gated, since its results are never a stage's result and so it could never pass one."""
from __future__ import annotations

import argparse
from typing import Any, Callable, Dict, List, Optional

from esoi.optimization.leaderboard import arm_kinds, cascade_report, stage_standings, tiers
from esoi.optimization.leaderboard.cascade_stages import Stage
from esoi.optimization.measurement_harness.case_loading import stratified_sample
from esoi.optimization.measurement_harness.run_arguments import matches_any
from esoi.optimization.measurement_harness.run_errors import TierNotReached
from esoi.optimization.when_metrics_are_run import force_questions
from esoi.optimization.when_metrics_are_run.paid_gating import declared_live
from esoi.structure.intent_registry import intents, registry as registry_module
from esoi.structure.intent_registry.config import Config

Case = Dict[str, Any]


def stage_set(stage: Stage, cases: List[Case]) -> List[str]:
    """The ids of the cases a stage sets apart as its own (empty for a stage on the full set, or one that runs no chosen cases)."""
    kind, _, value = (stage.sample or "").partition(":")
    if kind == "only":
        names = [n.strip() for n in value.split(",")]
        return [str(c["id"]) for c in cases if matches_any(str(c["id"]), names)]
    if kind == "sample" and value.isdigit() and int(value) > 0:
        return [str(c["id"]) for c in stratified_sample(cases, int(value))]
    return []


def run_stage(stages: List[Stage], chosen: List[Case], cases: List[Case], sample: str, live: bool) -> Optional[int]:
    """The index of the stage a run of the ``chosen`` cases is a run of, or ``None`` when no stage claims it."""
    lowest: Dict[str, int] = {}
    for index, stage in enumerate(stages):
        if not (stage.unrun or (live and stage.real is False)):
            for case_id in stage_set(stage, cases):
                lowest.setdefault(case_id, index)
    found = [lowest[str(c["id"])] for c in chosen if str(c["id"]) in lowest]
    if len(found) < len(chosen):
        by_label = stage_standings.stage_index(stages, dict(sample=sample, model_calls="1" if live else "0", model=""))
        found += [] if by_label is None else [by_label]
    return max(found, default=None)


def free_full_stage(stage: Stage, live: bool) -> bool:
    return not live and stage.real is False and stage.sample in ("", "full")


def earlier_command(cascade: tiers.Cascade, stage: Stage, impl: str, max_calls: Optional[int], live: bool) -> str:
    """How the stage that stops the run is passed."""
    if stage.idea:
        return (f"rate it first: esoi.record_tier_one(config, {cascade.metric.get('metric_id', '')!r}, {impl!r}, answers, judge=..., role=\"owner\") "
                "(esoi.tier_one_brief shows the questions)")
    if stage.unrun:
        return f"it passes when the foundation's {stage.inherits} stage does"
    if live and stage.real is False:
        return (f"no run of an arm that may call a model is a result of the {stage.name} stage (real=no), so running cannot pass it; "
                "give this arm a stage it can pass in the metric's cascading_conditionals")
    command = cascade_report.run_command(cascade.component, impl, stage)
    if max_calls is not None and stage.real is not False:
        command = command.replace(" --record", " --max-calls N --record")
    return f"run that one first: `{command}`"


def refusal(config: Config, component: str, impl: str, chosen: List[Case], cases: List[Case], sample: str,
            max_calls: Optional[int]) -> str:
    """Why this run would skip a tier, or an empty string when it may run (also when the component's metric has no cascade)."""
    if arm_kinds.arm_kind(dict(component=component, impl=impl), config.evaluation) in arm_kinds.NOT_RIVALS:
        return ""
    loaded = registry_module.load(config)
    metric, stages = tiers.component_stages(config, component, loaded)
    if metric is None:
        return ""
    live = declared_live(config, component, impl, max_calls)
    index = run_stage(stages, chosen, cases, sample, live)
    numbers = tiers.stage_tiers(stages)
    if index is None or not any(t is not None for t in numbers[:index]):
        return ""
    what = f"tier {tiers.label(numbers[index])}" if numbers[index] is not None else f"stage {stages[index].name}"
    named = f"these cases are {what} ({stages[index].name}) of {metric.get('metric_id', '')}"
    try:
        tiers.provenance_ready(config)
        cascade = tiers.cascade_of(config, loaded, "", metric, stages, component=component)
        allowed, why = tiers.allowed_at(cascade, impl, index, what)
        if allowed:
            return ""
        reached = tiers.status_of(cascade, impl).reached
    except ValueError as exc:
        return f"{named}, and its earlier tiers cannot be read: {exc}"
    by_label = stage_standings.stage_index(stages, dict(sample=sample, model_calls="1" if live else "0", model=""))
    if free_full_stage(stages[reached], live) or (not sample and by_label is not None and by_label <= reached and free_full_stage(stages[by_label], live)):
        return ""
    return f"{named}, and {why}. To pass it, {earlier_command(cascade, stages[reached], impl, max_calls, live)}"


def tier_order_notes(config: Config, component: str, impl: str, chosen: List[Case], cases: List[Case], sample: str,
                     args: argparse.Namespace, say: Callable[[str], None]) -> List[str]:
    """Refuse (``TierNotReached``) a run that skips a tier, unless ``--force`` says why; the note to record in ``details`` is returned."""
    with intents.one_state(config):    # only reads, and every stage asks much the same of the project
        why = refusal(config, component, impl, chosen, cases, sample, args.max_calls)
    if not why:
        return []
    try:
        forced = force_questions.answers(args.force).get("skip-a-tier", "")
    except ValueError as exc:
        raise TierNotReached(str(exc)) from exc
    if not forced:
        raise TierNotReached(f"`{impl}` is not run: {why}. {force_questions.ask('skip-a-tier')}")
    say(f"Forced past tier order: {why}")
    return [f"forced past tier order: {forced}"]
