"""Where metric recursion stops (the skill's principle 4): the intent owner chooses the metric implementations of the intent's solutions.

A metric is itself an implementation, and a solution may have several alternative metrics. A metric's metric is a ``metrics.csv`` row
naming the metrics it evaluates in ``measures_metric_ids``: its arms are those metric ids, its cascade is by default one tier 1 stage the
intent owner rates (``tier_one``), and those ratings say which metric fits the solution. The default stopping point depends on the
solution's determinism:

* A nondeterministic solution (an implementation of it calls a model: a recorded result called one, or an arm declares it may) has a check
  of its metric: a metric's metric, or a validity arm (``arm_kinds``: the metric's own offline check that it tells good from bad), which is
  a higher tier of that check and overrides tier 1.
* A metric's metric stops at tier 1.
* A deterministic solution, or one where it is not worth the complexity, stops at a single implementation of its metric, with no metric's
  metric.

``notes`` reports where the specifications depart from that default (advisory rule S62): never a failure, since a person may choose otherwise."""
from __future__ import annotations

from typing import Dict, List, Sequence, Tuple

from esoi.terminal_text import plural

MEASURES_COLUMN = "measures_metric_ids"


def measures(metric: Dict[str, str]) -> List[str]:
    from esoi.structure.intent_registry.tables import ids
    return ids(metric.get(MEASURES_COLUMN, ""))


def nondeterministic(config, loaded, metric: Dict[str, str]) -> bool:
    """Whether the solution a metric measures has an implementation that calls a model: a recorded run of one of its implementations called one
    (validity and ablation arms, which check the metric or a part, are not its implementations), or an arm declares it may
    (``paid_gating.declared_live``)."""
    from esoi.optimization.leaderboard import arm_kinds, ranking, results_log
    from esoi.optimization.when_metrics_are_run.paid_gating import declared_live
    from esoi.structure.intent_registry import registry as registry_module
    history = results_log.all_results(config.results_path)
    for component, arm in registry_module.harness_arms(config, metric.get("command", "")):
        rivals = [rows for rows in history.get(component, {}).values() if rows and not arm_kinds.is_ablation(rows[-1], config.evaluation)]
        if declared_live(config, component, arm, None) or any(ranking.is_sampled(r) for rows in rivals for r in rows):
            return True
    return False


def has_validity_arm(config, metric: Dict[str, str]) -> bool:
    """Whether the metric's component has a recorded run of a validity arm (the metric checking itself)."""
    from esoi.optimization.leaderboard import arm_kinds, results_log
    from esoi.structure.intent_registry import registry as registry_module
    history = results_log.all_results(config.results_path)
    return any(arm_kinds.arm_kind(rows[-1], config.evaluation) == "validity"
               for component, _ in registry_module.harness_arms(config, metric.get("command", ""))
               for rows in history.get(component, {}).values() if rows)


def notes(config, loaded, metrics: Sequence[Dict[str, str]] = ()) -> List[Tuple[str, str]]:
    """``(metric id, note)`` for each departure from the default stopping point (see the module docstring), and each metric's metric that names
    a metric that does not exist or has no owner rating yet for a metric it evaluates."""
    from esoi.optimization.leaderboard import tier_one
    from esoi.optimization.leaderboard.cascade_stages import load_stages
    from esoi.optimization.leaderboard.tiers import label, stage_tiers
    metrics = list(metrics or loaded.metrics)
    by_id = {m.get("metric_id", ""): m for m in metrics}
    checked = {target for m in metrics for target in measures(m)}
    out: List[Tuple[str, str]] = []
    for m in metrics:
        mid = m.get("metric_id", "")
        if measures(m):
            out += evaluator_notes(config, loaded, m, by_id, tier_one, load_stages, label, stage_tiers)
            continue
        if not m.get("command", "").strip():
            continue
        random = nondeterministic(config, loaded, m)
        if random and mid not in checked and not has_validity_arm(config, m):
            out.append((mid, f"its solution calls a model, so by default its metric is checked: a metrics.csv row with {MEASURES_COLUMN}={mid} "
                             "and one tier 1 stage the intent owner rates, or a validity arm"))
        elif not random and mid in checked:
            out.append((mid, "its solution calls no model, so by default it stops at this one metric with no metric of its own; "
                             "keep the metric's metric only when it is worth the complexity"))
    return out


def evaluator_notes(config, loaded, m, by_id, tier_one, load_stages, label, stage_tiers) -> List[Tuple[str, str]]:
    """The notes on one metric's metric: unknown targets, tiers past 1, and targets with no owner rating yet."""
    mid = m.get("metric_id", "")
    out: List[Tuple[str, str]] = []
    unknown = [t for t in measures(m) if t not in by_id]
    if unknown:
        out.append((mid, f"{MEASURES_COLUMN} names {', '.join(unknown)}, which is not a metric"))
    stages, errors = load_stages(config, m)
    above = [label(t) for t in stage_tiers(stages) if t is not None and t > 1] if not errors else []
    if above:
        out.append((mid, f"it evaluates metrics, and by default that stops at tier 1 (the intent owner's rating), yet it goes above that, to "
                         f"{plural('tier', len(above))} {', '.join(above)}; keep them only when they are worth their cost"))
    from esoi.optimization.leaderboard import provenance
    unrated = [t for t in measures(m) if t in by_id and not any(provenance.is_owner(r) and provenance.verified(config, r)[0]
                                                              for r in tier_one.read_ratings(config) if r.get("metric_id") == mid and r.get("impl") == t)]
    if unrated:
        out.append((mid, f"the intent owner (an AI acting as owner, or a person) has not rated {', '.join(unrated)} yet (tier 1: "
                         "esoi.tier_one_brief, then esoi.record_tier_one with role=owner)"))
    return out
