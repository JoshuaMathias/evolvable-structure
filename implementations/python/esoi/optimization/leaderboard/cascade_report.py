"""``esoi cascade [SOLUTION]``: print each stage, every implementation's result per stage, the implementation the cascade chooses and the next stage worth running."""
from __future__ import annotations

import datetime
from dataclasses import dataclass
from typing import Callable, List, Optional, Tuple

from esoi.terminal_text import failure, sentence
from esoi.optimization.leaderboard import arm_selection, inherited_gate, results_log, switching_policy
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
from esoi.optimization.leaderboard.ranking import result_words
from esoi.optimization.leaderboard.results_log import Row
from esoi.optimization.leaderboard.scorer_history import with_scorers
from esoi.optimization.leaderboard.cascade_stages import Stage, expectation_notes, load_stages, unwatched
from esoi.optimization.leaderboard.stage_standings import decision_for, next_stage
from esoi.structure.intent_registry.specs import is_archived


def run_command(component: str, impl: str, stage: Stage) -> str:
    """The ``esoi run`` line that records a result for this stage. It is a suggestion: a stage with ``real=yes`` calls a
    model, so it needs the metric run policy's estimate, budget and approval first."""
    flag = f" --sample {stage.sample[len('sample:'):]}" if stage.sample.startswith("sample:") else ""
    if stage.sample.startswith("only:"):
        flag = f" --only '{stage.sample[len('only:'):]}'"
    pick = " (choose the sample size)" if stage.sample == "sample" else ""
    return f"esoi run {component} --impl {impl}{flag} --record{pick}"


def describe(row: Optional[Row]) -> str:
    if row is None:
        return "not run"
    if int(float(row.get("runs") or 0)) > 1:
        return f"{row.get('passed_total', '?')}/{row.get('cases_total', '?')} over {row['runs']} runs of the same {row.get('cases', '?')} cases, newest {row.get('date', '?')}"
    return f"{result_words(row)} on {row.get('date', '?')}"


def public_lines(config, registry, solution_id: str, graded, stages: List[Stage], say: Callable[[str], None]) -> None:
    """The graded public evidence of each implementation of a solution, labelled as such. It is not a result: it is never in the
    standings, never chooses an implementation, and a ``public`` stage reads it only to say whether it is satisfied."""
    if not graded:
        return
    from esoi.optimization.when_metrics_are_run.public_evidence import evidence_grading, evidence_records
    stage = next((s for s in stages if s.public), None)
    for impl, keys in evidence_records.implementation_candidates(config, registry, solution_id).items():
        found = evidence_grading.lines_for_implementation(graded, keys)
        if not found:
            continue
        met, why = evidence_grading.public_stage_met(found)
        gate = f" [public stage {'satisfied' if met else 'not satisfied'}: {why}]" if stage else ""
        say(f"  Public evidence for {impl} (others' measurements, not our result){gate}")
        for estimate in found:
            say(f"    {estimate.line()}")
            if estimate.needs_own_run:
                say(f"      To settle it: {estimate.settle}")


def report_standings(stages, standing, decision, say: Callable[[str], None]) -> None:
    """Print each implementation's result per stage and the cascade's choice (``decision``, with the phrase saying why it stands when the stage
    declares a lead requirement)."""
    for impl, s in sorted(standing.items()):
        say(f"  {impl}: " + "; ".join(f"{stage.name} {describe(s.rows.get(i))}"
                                       + (f" (expired: {s.expired[i][1]})" if i in s.expired else "")
                                       for i, stage in enumerate(stages) if not stage.unrun))
    for note in decision.notes:
        say(f"  Note: {note}")
    if not decision.winner:
        return
    latest = stages[max(st.reached for st in standing.values())].name
    deciding = f"decided at {decision.sufficient}, the tier stated as sufficient for switching; latest stage run: {latest}" if decision.sufficient \
        else f"latest stage run: {stages[decision.stage].name}"
    say(f"  Ahead in the cascade: {decision.winner} ({deciding})")
    if decision.why:
        say(f"  Why it stands: {decision.why}")
    for line in challenger_lines(stages, standing, decision):
        say(f"  {line}")


def challenger_lines(stages, standing, decision) -> List[str]:
    """What the cascade says about the arms that lead at an earlier stage and are not yet measured at the latest one (``Decision.challengers``), and about the
    selected arm kept until it is measured there, each naming the stage worth running next."""
    out: List[str] = []
    latest = stages[decision.stage].name if 0 <= decision.stage < len(stages) else ""
    for impl in decision.kept:
        out.append(f"{impl} is kept until measured at {latest}: it scored higher than {decision.leader} at an earlier stage; next worth running on it: {latest}")
    for impl in decision.challengers:
        index, why = next_stage(stages, standing[impl], standing.get(decision.winner))
        nxt = f"{stages[index].name} ({why})" if index is not None else f"nothing ({why})"
        out.append(f"challenger: {impl} leads {decision.leader} at {decision.challenger_stages.get(impl, 'an earlier stage')} and is not yet measured at "
                   f"{latest}, so {decision.winner} stays chosen; next worth running on {impl}: {nxt}")
    return out


def report_next_stages(config, stages, standing, component: str, chosen: str, say: Callable[[str], None]) -> None:
    """Print, per implementation, the next stage worth running and the command for it."""
    selected = standing.get(chosen)
    for impl, s in sorted(standing.items()):
        gate = inherited_gate.inherited_gate(config, component, impl) if any(st.inherited for st in stages) else None
        index, why = next_stage(stages, s, selected, config.evaluation, gate)
        if index is None:
            say(f"  Next for {impl}: nothing ({why})")
            continue
        extra = f"; also check: {stages[index].when}" if stages[index].when else ""
        say(f"  Next for {impl}: {stages[index].name} ({why}): {run_command(component, impl, stages[index])}{extra}")


def rate_ideas(config, loaded, metric: dict, stages, owners: List[str]) -> str:
    """How to rate the ways of a metric whose stage judges ideas, before any is built; blank when every way is rated or no stage does."""
    from esoi.optimization.leaderboard import tier_one
    if not any(s.idea for s in stages):
        return ""
    mid = metric.get("metric_id", "")
    rated = {r.get("impl", "") for r in tier_one.read_ratings(config) if r.get("metric_id") == mid}
    ways = [name for i in loaded.implementations if i.get("solution_id") in owners and not is_archived(i) and (name := i["implementation_id"].split(":", 1)[-1]) not in rated]
    if not ways:
        return ""
    return (f"  Not rated yet, and it can be done before anything is built: {', '.join(ways)}. The questions: "
            f"`python3 -c 'from esoi.structure.intent_registry.config import load; import esoi; print(esoi.tier_one_brief(load(\".\"), \"{mid}\", \"{ways[0]}\"))'`; "
            "docs/how-to/gate-work-by-tier.md says how to keep the answers")


def metric_arm(config, loaded, metric: dict, owners: List[str]) -> Tuple[str, str]:
    """``(component, arm)`` a metric measures first, the arm being its owner's selected one when it has one."""
    from esoi.structure.intent_registry import registry as registry_module
    component, chosen = next(iter(registry_module.harness_arms(config, metric.get("command", ""))), ("", ""))
    owner = next((s for s in loaded.solutions if s["solution_id"] in owners), None)
    if owner is not None and component:
        chosen = arm_selection.selected_arm(config, owner, component, loaded)[1] or chosen
    return component, chosen


@dataclass(frozen=True)
class CascadeRun:
    """What every metric's report reads: the specifications, the public evidence graded, the results, the day and the printer."""
    config: object
    loaded: object
    graded: dict
    history: dict
    today: Optional[datetime.date]
    say: Callable[[str], None]


def report_metric(run: CascadeRun, metric: dict, stages, errors, owners: List[str]) -> None:
    """Print one metric's cascade."""
    config, loaded, history, say = run.config, run.loaded, run.history, run.say
    from esoi.optimization.leaderboard.tiers import label, solution_of, stage_tiers
    named = [f"{s.name} (tier {label(t)}{', ' + s.by if s.by else ''})" if t is not None else s.name for s, t in zip(stages, stage_tiers(stages))]
    say(f"{metric.get('metric_id', '')}: {' > '.join(named) or '(no valid stage)'}")
    for tier in dict.fromkeys(t for t in stage_tiers(stages) if t is not None):
        guide, asks = solution_of(tier)
        say(f"  Tier {label(tier)} asks: {asks} ({guide})")
    for line in errors:
        say(f"  Problem: {line}")
    for line in expectation_notes(stages):
        say(f"  Note: {line}")
    if note := unwatched(metric.get("metric_id", ""), metric.get("expiration", "")):
        say(f"  Note: {note}")
    unbarred = [s.name for s in stages if not s.public and not (s.unrun and not s.idea) and s.gate != "all-pass" and s.min_pass_rate is None]
    if unbarred:
        say(f"  Tiers: {', '.join(unbarred)} state no absolute bar (gate=all-pass or min-pass-rate), so no implementation passes their tier; "
            "write one where the tier should gate work")
    for owner in owners:
        public_lines(config, loaded, owner, run.graded, stages, say)
    component, chosen = metric_arm(config, loaded, metric, owners)
    if to_rate := rate_ideas(config, loaded, metric, stages, owners):
        say(to_rate)
    if errors or not component or component not in history:
        say("  Fix the list to read it: nothing is chosen by it" if errors else "  No results yet: every stage is not run")
        return
    standing, decision = decision_for(config, component, stages, history[component], lambda row: stale_reason(config, component, row, True), run.today, chosen,
                                      sufficient=switching_policy.sufficient_tier_for(config, owners, metric))
    report_standings(stages, standing, decision, say)
    report_next_stages(config, stages, standing, component, chosen, say)


def graded_evidence(config, today: Optional[datetime.date]) -> dict:
    """The graded estimates of the public evidence records, or none when there are no records."""
    from esoi.optimization.when_metrics_are_run.public_evidence import evidence_grading, evidence_records, grading_table
    rows = evidence_records.load_for(config)
    return evidence_grading.estimates(rows, today, grading_table.params_for(config)) if rows else {}


def run_cli(config, solution: str = "", strict: bool = False, say: Callable[[str], None] = print,
            today: Optional[datetime.date] = None) -> int:
    """``esoi cascade [SOLUTION]``: each stage, every implementation's result per stage (a stage not run says so), which
    implementation is ahead and which is selected, whether to switch (as ``esoi select --promote`` says it), and the next stage worth running.
    With ``strict`` it exits 1 when another is to replace the selected one, or the selected one fails a gate and none may."""
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.structure.intent_registry.tables import ids
    loaded = registry_module.load(config)
    if solution and solution not in (known := [r["solution_id"] for r in loaded.every_solution()]):
        say(failure(f"{solution!r} is not a solution here; the solutions are: {', '.join(known[:12]) or 'none yet'}"))
        return 2
    history = with_scorers(config, results_log.all_results(config.results_path))
    graded = graded_evidence(config, today)
    run = CascadeRun(config, loaded, graded, history, today, say)
    from esoi.optimization.leaderboard import selection_line
    found, behind, prefers = 0, 0, selection_line.proposals(config, loaded, solution)
    for metric in loaded.metrics:
        stages, errors = load_stages(config, metric)
        owners = ids(metric.get("solution_ids", ""))
        if not stages and not errors or (solution and solution not in owners):
            continue
        found += 1
        report_metric(run, metric, stages, errors, owners)
        for owner in owners:
            if chosen_line := selection_line.line(config, owner, loaded):
                say(f"  {chosen_line}")
            if owner in prefers and (said := selection_line.preference(prefers[owner])):
                say(f"  {sentence(said)}")
                behind += prefers[owner].failing or prefers[owner].status in ("promote", "propose", "blocked") and not prefers[owner].unsure and not prefers[owner].settled
    if solution and not found:
        say(f"No cascading conditionals are recorded for {solution}")
    return 1 if strict and behind else 0
