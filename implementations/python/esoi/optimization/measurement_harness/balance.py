"""The balanced score of a metric run: accuracy, cost and time folded into one number, with the weights and budgets written
down where a person can change them (``[balance.<component>]`` in the configuration) instead of hidden in a scorer.

Why: an implementation that is two points more accurate but ten times as slow and expensive is not necessarily better, so a
metric that ranks by accuracy alone picks it anyway. Each of the three parts is turned into a score between 0 and 1:

  accuracy score = cases passed / cases run (or the mean of each case's graded ``score`` when the scorer grades every case)
  cost score     = 1 - (dollars per case / cost budget per case), never below 0 (a run that spends the whole budget scores 0)
  time score     = 1 - (seconds per case / time budget per case), never below 0

and the balanced score is the weighted sum (weights sum to 1). The weights are never assumed: they express what the solution's own ideals say the parts
are worth against each other, and the solution ``weighing-metric-parts`` (``measurement_harness/weighing``) decides them and says how; a table with no weights
is refused. Free and instant arms score full marks on cost and time, so a
paid stage has to buy its price in accuracy, and the metric says by how much. Standard library only.
"""
from __future__ import annotations

import math
from typing import Any, Dict, List, Mapping, Optional, Sequence

PARTS = ("accuracy", "cost", "time")

# Deprecated, kept only so a consumer that still imports it (the hub's arm_choice.py) loads: it holds no weights, so a table without them fails loudly there
# instead of scoring on invented numbers. Use ``weights_of(table)``.
DEFAULT_WEIGHTS: Dict[str, float] = {}


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def weights_of(table: Optional[Mapping[str, Any]]) -> Dict[str, float]:
    """The weights a ``[balance.<component>]`` table states, validated (accuracy, cost and time, summing to 1). Raises ValueError when the table states none: no
    weights are assumed, and the solution ``weighing-metric-parts`` decides them from the solution's ideals and says how."""
    stated = (table or {}).get("weights")
    if not stated:
        raise ValueError("balance has no weights: none are assumed. Decide them with the solution weighing-metric-parts (esoi.run('weighing-metric-parts', "
                         "parts=['accuracy', 'cost', 'time'], evidence=...): stated priorities, ideal derived or outcome fitted) and write the result, with its "
                         "source, into the table")
    weights = {**dict.fromkeys(PARTS, 0.0), **{k: float(v) for k, v in stated.items()}}      # a part that isn't named counts nothing
    if set(weights) != set(PARTS) or abs(sum(weights.values()) - 1.0) > 1e-6:
        raise ValueError(f"balance weights need accuracy, cost and time summing to 1 (a part left out counts nothing), got {weights}")
    return weights


def settings(table: Optional[Mapping[str, Any]]) -> Optional[Dict[str, Any]]:
    """The validated ``[balance.<component>]`` table, or None when there is none. Raises ValueError for a table with no weights (none are assumed; see
    ``weights_of``), weights that do not sum to 1, or no budget above zero for cost or time that counts. ``source`` is how the weights were decided, when the table records it."""
    if not table:
        return None
    weights = weights_of(table)
    cost_budget = float(table.get("cost_per_case_usd", 0))
    seconds_budget = float(table.get("seconds_per_case", 0))
    if (weights["cost"] and cost_budget <= 0) or (weights["time"] and seconds_budget <= 0):
        raise ValueError("balance needs cost_per_case_usd and seconds_per_case budgets above zero for the parts that count")
    return {"weights": weights, "cost_per_case_usd": cost_budget or 1.0, "seconds_per_case": seconds_budget or 1.0, "source": str(table.get("source", ""))}


def balanced(passed: int, cases: int, cost_usd: Any, seconds: float, table: Optional[Mapping[str, Any]]) -> Dict[str, Any]:
    """``{accuracy, cost_per_case, seconds_per_case, balanced}`` for one run, or ``{}`` when the component sets no balance
    or a cost that counts is unknown (a score never treats an unknown price as free)."""
    cfg = settings(table)
    unknown = cost_usd == "" or cost_usd is None
    if cfg is None or cases <= 0 or (unknown and cfg["weights"]["cost"]):
        return {}
    accuracy = passed / cases
    per_cost, per_time = 0.0 if unknown else float(cost_usd) / cases, float(seconds) / cases
    w = cfg["weights"]
    score = (w["accuracy"] * accuracy + w["cost"] * clamp(1 - per_cost / cfg["cost_per_case_usd"])
             + w["time"] * clamp(1 - per_time / cfg["seconds_per_case"]))
    return {"accuracy": round(accuracy, 4), "cost_per_case": "" if unknown else round(per_cost, 6), "seconds_per_case": round(per_time, 2),
            "balanced": round(score, 4)}


def by_score(component: str) -> str:
    """The lines for the configuration that make the graded score of each case decide, and nothing else."""
    return f"  [balance.{component}]\n  weights = {{ accuracy = 1 }}"


def grades(rows: Sequence[Mapping[str, Any]]) -> Optional[List[float]]:
    """The graded ``score`` of each case, between 0 and 1, or ``None`` unless the scorer grades every one. A case that raised an error never reached the scorer: it counts 0 beside graded ones."""
    from esoi.optimization.when_metrics_are_run.run_log import raised
    given = [row.get("score") for row in rows]
    found = [0 if v is None and raised(row) else v for v, row in zip(given, rows)]
    if all(v is None for v in given) or any(not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 <= v <= 1 for v in found):
        return None
    return [float(v) for v in found]


def graded_credit(rows: Sequence[Mapping[str, Any]]) -> Optional[float]:
    """The accuracy credit of a run whose scorer grades every case (such as an F-score of a multi-label case): the sum of the scores, so ``balanced`` takes the mean score as its accuracy.
    ``None`` when any row has no score, and the accuracy is then the share of cases passed."""
    found = grades(rows)
    return None if found is None else math.fsum(found)      # the same whatever the order of the cases


def case_scores(accuracies: Sequence[float], costs: Sequence[float], seconds: Sequence[float], table: Optional[Mapping[str, Any]]) -> List[float]:
    """The balanced score of each case on its own (its graded score, or 1 when it passed and 0 when not; that case's share of the cost and its own seconds, against the
    same budgets and weights as ``balanced``), or ``[]`` when the component sets no balance. These are the per-case numbers the
    leaderboard's exact sign test compares when a solution's authoritative metric is the balanced score."""
    cfg = settings(table)
    if cfg is None:
        return []
    w = cfg["weights"]
    return [round(w["accuracy"] * float(accuracy) + w["cost"] * clamp(1 - cost / cfg["cost_per_case_usd"])
                  + w["time"] * clamp(1 - sec / cfg["seconds_per_case"]), 6) for accuracy, cost, sec in zip(accuracies, costs, seconds)]
