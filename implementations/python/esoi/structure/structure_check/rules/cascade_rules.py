"""Rules about cascading conditionals: S32, S33, S62 and S65.

S32 a metric's cascading conditionals can be read, S33 the selected implementation is the one the cascade chooses, S62 (advisory) metric
recursion stops where the skill's principle 4 says by default, S65 (advisory) a conditional states what it does.
"""
from __future__ import annotations

import datetime
from dataclasses import dataclass
from typing import Dict, List, Tuple

from esoi.terminal_text import amount
from esoi.optimization.leaderboard import arm_selection, cascade_stages, decided, declared_choice, results_log, stats, switching_policy
from esoi.optimization.leaderboard.provenance import UNCHECKED
from esoi.optimization.leaderboard.stage_standings import counted_history, decision_for
from esoi.structure.intent_registry import circumstances
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import defect_reason, stale_reason
from esoi.structure.intent_registry.tables import ids
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S32": "A metric's `cascading_conditionals` is an ordered list of stages (`name [key=value | key=value]` joined by ` > `): "
           "known keys and values, unique stage names, a gate or floor on every stage but the last (not on a `public` or `kind=idea` stage, which needs a `scale`), "
           "and a metric `expiration` (and the project's `[expiration] default`) that is `never`, a number of days, or a sentence, which nothing watches. An idea stage's `scale` "
           "defines every value a rating can take (`default`, a CSV of value,meaning rows, or `<value> means <meaning>` for each), since no "
           "number is given whose meaning the metric does not define. A stage's own text (`instruction`, `rating`, `pass`, `when`: what it does, "
           "how its rating is defined, what passing means in words and only the condition it is worth running under) lives beside the bracket, "
           "one JSON cell per field keyed by stage name (`cascading_conditionals_instruction` and so on), and names only stages the cascade has.",
    "S33": "Where a metric's cascade has counting results, the solution's selected implementation is the one the cascade "
           "chooses (the highest result at the latest stage run, or the arm the stage's `lead`, `lead-on` and `tie-break` requirement lets stand, unless another scored higher at an earlier shared stage "
           "and has not been run there yet), or a waiver names the pending decision (waive as `<solution>`), or a person decided to keep it (`esoi override`) on the results there are now. A lead that may be chance, or that rests on code not committed or changed since, is advice. A metric whose "
           "parent is another metric of the same solution ranks one kind of its work and is not compared with `selected`. "
           "An archived implementation (`archived` on `implementations.csv`) is never chosen and never `selected`. Neither is a baseline "
           "(`baseline` on `implementations.csv`): it is a workaround kept to measure against, not an implementation of the approach.",
    "S63": "Advisory: a rating scale makes the distinctions selection needs. Implementations of one solution whose tier 1 ratings answer every "
           "question at the same level are not told apart by the scale; how many levels a scale has is chosen by the distinctions between the "
           "implementations it must choose between, the fewest that separate them, not by a fixed count. Its anchors also hold raters "
           "together: a person's blind ratings agree with the AI's at a quadratic weighted kappa of at least 0.4 once ten questions are "
           "compared (waive as the metric id).",
    "S62": "Advisory: metric recursion stops at the skill's default (principle 4). The metric of a solution that calls a model is checked, by a "
           "metric's metric (a `metrics.csv` row naming it in `measures_metric_ids`, one tier 1 stage the intent owner rates) or a validity arm; "
           "a metric's metric has no tier above 1 and names existing metrics, each rated by the owner; the metric of a solution that calls no "
           "model has no metric of its own (waive as the metric id).",
    "S65": "Advisory: a conditional (other than `public`, which stands for evidence nobody here ran) says what it does: its `instruction` is "
           "filled in. A stage with none yet is not a failure, since the wording may still be settled; it is a to-do (waive as `<metric>:<stage>`).",
}


def differs(selected: str, decision) -> bool:
    """Whether a standing names a winner other than the selected arm."""
    return bool(decision.winner and selected and selected != decision.winner)


@dataclass(frozen=True)
class Cascade:
    """A metric's stages and what they choose: on the current cases only (``current``) and on every well-formed row (``recorded``)."""
    stages: list
    current: object
    recorded: object


def disagreement_lines(ctx: Context, metric: Dict[str, str], component: str, selected: str, cascade: Cascade, policy=None) -> Tuple[List[str], List[str]]:
    """(problems, advice) for each solution of a metric whose selected arm is not the one its cascade chooses."""
    stages, current, recorded = cascade.stages, cascade.current, cascade.recorded
    bad: List[str] = []
    advice: List[str] = []
    mid = metric.get("metric_id", "")
    for sid in ids(metric.get("solution_ids", "")):
        if refines_own_metric(metric, sid, ctx.registry.metrics):
            continue
        selected = recorded_selection(ctx, sid, component, selected)
        if not (differs(selected, current) or differs(selected, recorded)):
            continue
        owner = next((s for s in ctx.registry.solutions if s["solution_id"] == sid), None)
        ahead = current.winner if differs(selected, current) else recorded.winner
        said = decided.answer(ctx.config, ctx.registry, owner or {"solution_id": sid}, component, selected, [ahead], ("S33",))
        if said is not None and said.waiver[0]:
            ctx.mark_used([said.waiver])
            continue
        line = disagreement_line(sid, mid, selected, current if differs(selected, current) else recorded, stages)
        if said is not None and not said.changed:
            advice.append(f"{line}. {said.beside(sid, selected)}")
        elif current.winner == recorded.winner and declared_choice.unsure(current, selected, policy):
            advice.append(line + "; that lead isn't enough to expect the same on other cases, and more would settle it")
        elif current.winner == recorded.winner and (wait := declared_choice.not_counting_yet(ctx.config, component, current.compared.get(selected), current.compared.get(current.winner))):
            advice.append(f"{line}. {wait}")
        elif current.winner == recorded.winner and current.winner != selected:   # current and recorded results agree: a real disagreement
            bad.append(f"{line}. " + (said.beside(sid, selected) if said is not None else f"Switch `selected` (`esoi select --promote`), or say why {selected} stays: {decided.keep_command(sid, selected)}"))
        else:   # the choice differs only because some results were recorded on other cases, so it informs
            advice.append(line + advice_tail(component, selected))
    return bad, advice


def refines_own_metric(metric: Dict[str, str], sid: str, metrics: list) -> bool:
    """Whether ``metric`` measures one kind of the solution's work under another metric of the same solution (its
    ``parent_metric_ids`` names a metric that also lists ``sid``). A solution has one authoritative metric and `selected`
    is that metric's choice; a metric beneath it ranks the arms for its own kind of work (hard work, say, with its own
    budget), which a consumer asks for by kind, so its winner is not a disagreement with `selected`."""
    parents = set(ids(metric.get("parent_metric_ids", "")))
    return any(m.get("metric_id") in parents and sid in ids(m.get("solution_ids", "")) for m in metrics)


def recorded_selection(ctx: Context, sid: str, component: str, selected: str) -> str:
    """The arm the specifications' `selected` names for the solution, else the one given."""
    owner = next((s for s in ctx.registry.solutions if s["solution_id"] == sid), None)
    if owner is None:
        return selected
    return arm_selection.selected_arm(ctx.config, owner, component, ctx.registry)[1] or selected


def disagreement_line(sid: str, mid: str, selected: str, decision, stages) -> str:
    """The S33 line saying the selected arm is not the one the cascade chooses, with the cascade's reasons."""
    return (f"S33 {sid}: selected is {selected} but the cascade of {mid} chooses {decision.winner} "
            f"({'; '.join(decision.notes + ([decision.why] if decision.why else [])) or 'the highest result at ' + stages[decision.stage].name})")


def advice_tail(component: str, selected: str) -> str:
    """The advice appended to a disagreement that only informs."""
    return f"; some results were recorded on other cases or changed code, so re-run `esoi run {component} --impl {selected} --record` when the decision depends on it"


def unknown_parts(ctx: Context, stages: list, component: str) -> List[str]:
    """The parts a stage's ``lead-on`` names that are not circumstances of the component's solutions (a part is a circumstance id)."""
    named = sorted({n for s in stages for n in s.requirement.part_names})
    if not named:
        return []
    known = {c.circumstance_id for c in circumstances.for_component(ctx.config, component)}
    return [f"lead-on names part {n}, which is not a circumstance of {component} (circumstances.csv)" for n in named if n not in known]


def archived_selected(ctx: Context) -> List[str]:
    """S33 lines for each solution whose ``selected`` names an archived implementation, one that people carry out too."""
    from esoi.structure.intent_registry.specs import is_archived
    found = []
    for s in ctx.registry.every_solution():
        arm = (arm_selection.selected_arm(ctx.config, s, "", ctx.registry)[1] or arm_selection.chosen_name(s, ctx.registry)) if s.get("selected") else ""
        mine = [r for r in ctx.registry.implementations if r.get("solution_id") == s["solution_id"]
                and (r.get("implementation_id") or "").rsplit(":", 1)[-1].strip() == arm]
        if arm and mine and all(is_archived(r) for r in mine) and not ctx.waived("S33", s["solution_id"]):
            found.append(f"S33 {s['solution_id']}: selected is {arm}, which was retired (archived); choose another: `esoi override {s['solution_id']} --implementation NAME --why TEXT --by NAME --apply`")
    return found


def baseline_selected(ctx: Context) -> List[str]:
    """S33 lines for each solution whose ``selected`` names a baseline implementation: a workaround kept to measure against is never the
    solution's best, so it may never be ``selected``."""
    from esoi.structure.intent_registry.specs import is_baseline
    found = []
    for s in ctx.registry.solutions:
        arm = arm_selection.selected_arm(ctx.config, s, "", ctx.registry)[1] if s.get("selected") else ""
        mine = [r for r in ctx.registry.implementations if r.get("solution_id") == s["solution_id"]
                and (r.get("implementation_id") or "").rsplit(":", 1)[-1].strip() == arm]
        if arm and mine and all(is_baseline(r) for r in mine) and not ctx.waived("S33", s["solution_id"]):
            found.append(f"S33 {s['solution_id']}: selected is {arm}, which is a baseline (a workaround kept to measure against); "
                        "select an implementation of the solution's approach")
    return found


def run(ctx: Context) -> list:
    bad: list = archived_selected(ctx) + baseline_selected(ctx)
    if not ctx.config.is_disabled("S63"):
        from esoi.optimization.leaderboard import tier_one
        ctx.advisory.extend(f"S63 {mid}: {', '.join(arms)} are answered at the same level on every question, so its scale cannot choose "
                            "between them; if they differ in a way that matters, define a level that separates them"
                            for mid, arms in tier_one.undistinguished(ctx.config, ctx.registry) if not ctx.waived("S63", mid))
        ctx.advisory.extend(f"S63 {mid}: a person's blind ratings agree with the AI's at weighted kappa {kappa:g} ({UNCHECKED}) over {n} questions "
                            f"({stats.CONFIDENCE:.0%} interval {interval[0]:g} to {interval[1]:g}), below {tier_one.KAPPA_FLOOR:g}, so its anchors leave raters "
                            "choosing differently; rewrite the levels so each describes the whole construct unmistakably"
                            if interval else f"S63 {mid}: blind agreement weighted kappa {kappa:g} ({UNCHECKED}) over {n} questions, below {tier_one.KAPPA_FLOOR:g}"
                            for mid, (kappa, n, interval) in tier_one.agreement_detail(ctx.config, ctx.registry).items()
                            if kappa is not None and n >= tier_one.KAPPA_EVIDENCE and kappa < tier_one.KAPPA_FLOOR and not ctx.waived("S63", mid))
        ctx.advisory.extend(f"S63 {mid}: {arm}'s tier 1 rating no longer counts: {why}" for mid, arm, why in tier_one.stopped_counting(ctx.config, ctx.registry)
                            if not ctx.waived("S63", mid))
        ctx.advisory.extend(f"S63 {name}: its ratings count but its reliability is untested: {amount(human, 'comparison')} with a person's blind rating "
                            f"(under {tier_one.KAPPA_EVIDENCE}), and {ai} with a second AI's, which is consistency between models, not reliability; "
                            "ask a person to rate a few implementations without seeing the owner's answers (blind=True)"
                            for name, human, ai in tier_one.unreliable_untested(ctx.config, ctx.registry) if not ctx.waived("S63", name))
        ctx.advisory.extend(f"S63 {mid}: {arm}'s tier 1 is held: {why[:200]}" for mid, arm, why in tier_one.held_by_blind(ctx.config, ctx.registry)
                            if not ctx.waived("S63", mid))
        ctx.advisory.extend(f"S63 {r.get('metric_id')}: {r.get('impl')} passes tier 1 by an explicit choice made over a rating that does not pass "
                            f"({r.get('note', '')[:160]})" for r in tier_one.read_ratings(ctx.config)
                            if r.get("decision") == tier_one.CHOOSE and (r.get("note") or "").startswith(tier_one.OVERRIDES)
                            and not ctx.waived("S63", r.get("metric_id", "")))
    if not ctx.config.is_disabled("S62"):
        from esoi.optimization.leaderboard import metric_recursion
        ctx.advisory.extend(f"S62 {mid}: {note}" for mid, note in metric_recursion.notes(ctx.config, ctx.registry) if not ctx.waived("S62", mid))
    in_words = [m["metric_id"] for m in ctx.registry.metrics if cascade_stages.unwatched(m.get("metric_id", ""), m.get("expiration", ""))]
    if in_words:
        ctx.advisory.append(f"S32 metrics.csv: the expiration of {', '.join(in_words[:3])}{f' and {len(in_words) - 3} more' if len(in_words) > 3 else ''} is a sentence, which ESOI can't watch: you decide when to measure "
                            f"again. To be told after some days: `esoi specs set {in_words[0]} expiration \"90 days\"`")
    from esoi.structure.library_adoption.applied import package_solutions
    known = {r.get("solution_id") for r in ctx.registry.every_solution()} | set(package_solutions())
    chosen = switching_policy.policies(ctx.config, ctx.registry, results_log.per_case_rows(ctx.config))
    for metric in ctx.registry.metrics:
        stages, errors = cascade_stages.load_stages(ctx.config, metric)
        mid = metric.get("metric_id", "")
        bad.extend(f"S32 metrics.csv {mid}: {why}" for why in errors)
        ctx.advisory.extend(f"S32 metrics.csv {mid}: stage {st.name} applies {st.applies}, which is no solution of this project or of ESOI. Correct the id, or adopt it from the project "
                            f"that has it: a row in solutions.csv with `{st.applies}` and `@<project>/{st.applies}` under adopts"
                            for st in stages if st.applies and st.applies not in known)
        from esoi.optimization.leaderboard import rating_scale
        bad.extend(f"S32 metrics.csv {mid}: stage {st.name}'s scale does not define its values: {why}"
                   for st in stages if st.idea and (why := rating_scale.problem(st.scale, ctx.config.root)))
        bad.extend(f"S32 metrics.csv {mid}: stage {st.name} rates on levels, so its bar is a level: write `pass: <level>` in its scale, not "
                   "min-pass-rate" for st in stages if st.idea and st.min_pass_rate is not None)
        if not ctx.config.is_disabled("S65"):
            ctx.advisory.extend(f"S65 {mid}:{name}: this conditional has no instruction yet (what it does)"
                                for name in cascade_stages.missing_instruction(stages) if not ctx.waived("S65", f"{mid}:{name}"))
        component, selected = next(iter(ctx.harness_arms(metric.get("command", ""))), ("", ""))   # the command names the selected arm
        if errors or not stages or component not in ctx.history or set(ids(metric.get("solution_ids", ""))) & ctx.registry.retired:
            continue
        bad.extend(f"S32 metrics.csv {mid}: {why}" for why in unknown_parts(ctx, stages, component))
        owner = next(iter(ids(metric.get("solution_ids", ""))), "")
        incumbent = recorded_selection(ctx, owner, component, selected) if owner else selected   # the selected arm of the metric's solution
        today = datetime.date.today()
        from esoi.optimization.leaderboard.switching_policy import sufficient_tier_for
        sufficient = sufficient_tier_for(ctx.config, ids(metric.get("solution_ids", "")))
        current = decision_for(ctx.config, component, stages, counted_history(ctx.config, component, ctx.history[component], stale_reason), lambda row, c=component: stale_reason(ctx.config, c, row, False),
                               today, incumbent, lambda c: (lambda row: stale_reason(ctx.config, c, row, False)),
                               sufficient=sufficient)[1]   # rows on the current cases only
        recorded = decision_for(ctx.config, component, stages, ctx.history[component], lambda row, c=component: defect_reason(ctx.config, c, row),
                                today, incumbent, lambda c: (lambda row: defect_reason(ctx.config, c, row)),
                                sufficient=sufficient)[1]   # every well-formed row, whatever changed since
        rivals = [arm for arm in ctx.history[component] if owner and not arm_selection.implementation_of_arm(ctx.registry.implementations, owner, component, arm.split("@")[0])]
        if rivals and len(ctx.history[component]) > 1 and not ctx.waived("S75", owner):
            ctx.advisory.append(f"S75 {owner}: no specification has the name of these measured implementations, so no rating reaches them: {', '.join(rivals)}; next: add "
                                f"`esoi run {component} --impl NAME` to the artifacts of the implementation each one measures")
        if (current.unrated or current.unnamed) and not ctx.waived("S75", owner):
            from esoi.optimization.leaderboard.structure_tie import what_to_rate
            ctx.advisory.append(f"S75 {owner or mid}: {what_to_rate(current)}")
        found, advice = disagreement_lines(ctx, metric, component, selected, Cascade(stages, current, recorded), chosen.get(component))
        bad += found
        ctx.advisory.extend(advice)
    return bad


READS = frozenset({"tree", "records", "code", "docs", "results", "config", "git", "env"})   # cascade: results, ratings, staleness and expirations
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
