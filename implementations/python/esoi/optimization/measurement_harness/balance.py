"""The balanced score of a metric run: accuracy, cost and time folded into one number, with the weights and budgets written
down where a person can change them (``[balance.<component>]`` in the configuration) instead of hidden in a scorer.

Why: an implementation that is two points more accurate but ten times as slow and expensive is not necessarily better, so a
metric that ranks by accuracy alone picks it anyway. Each of the three parts is turned into a score between 0 and 1:

  accuracy score = 1 when the case passed and 0 when not (or its graded ``score`` when the scorer grades every case)
  cost score     = 1 - (what the case cost / cost budget per case), never below 0 (a case that spends the whole budget scores 0)
  time score     = 1 - (what the case took / time budget per case), never below 0

and the balanced score of a case is the weighted sum (weights sum to 1). A run scores the mean of its cases, and a part of a run the mean of its own: one definition for the
score, the test and the parts. The weights are never assumed: they express what the solution's own ideals say the parts
are worth against each other, and the solution ``weighing-metric-parts`` (``measurement_harness/weighing``) decides them and says how; a table with no weights
is refused. Free and instant arms score full marks on cost and time, so a
paid stage has to buy its price in accuracy, and the metric says by how much. Standard library only.
"""
from __future__ import annotations

import math
from numbers import Real
from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi.optimization.measurement_harness.run_errors import SetupError

PARTS = ("accuracy", "cost", "time")
BY_CASE = "each case"      # the ``score_basis`` of a result: every case was scored with its own cost and time. A result without it was scored on the averages, by an earlier version
TOTAL_ONLY = "total only"      # the same of a result without a score, because what each case cost or took isn't known
AS_A_SCORE = ("Give each case a score from 0 to 1, where 1 is best. For a count, take the most it can be, the same for every implementation: "
              "count / most where more is better, 1 - count / most where less is. Nothing was recorded")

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


def rounding_matters(table: Optional[Mapping[str, Any]]) -> bool:
    """Whether the time that results lost before version 0.22, when each was kept to 0.1 s, could move this score by a hundredth."""
    cfg = settings(table)
    return cfg is not None and cfg["weights"]["time"] * 0.05 / cfg["seconds_per_case"] >= 0.01


def balanced(credits: Sequence[float], costs: Sequence[Optional[float]], seconds: Sequence[Optional[float]], table: Optional[Mapping[str, Any]],
             shares: Optional[Sequence[float]] = None) -> Dict[str, Any]:
    """``{accuracy, cost_per_case, seconds_per_case, balanced}`` of a run: the mean over its cases (``shares``: how much each counts, where that isn't the same). ``{}`` when the component sets no
    balance, or where the cost or time of a case counts and isn't known: it is neither taken for free nor shared out."""
    scores = case_scores(credits, costs, seconds, table)
    if not scores:
        return {}
    shares = shares or [1.0] * len(scores)

    def mean(values: Sequence[Optional[float]]) -> Any:
        return "" if None in values else math.fsum(s * v for s, v in zip(shares, values)) / math.fsum(shares)
    return {"accuracy": round(mean(credits), 4), "cost_per_case": mean(costs), "seconds_per_case": mean(seconds), "balanced": round(mean(scores), 4)}


def by_score(component: str) -> str:
    """The lines for the configuration that make the graded score of each case decide, and nothing else."""
    return f"  [balance.{component}]\n  weights = {{ accuracy = 1 }}"


def grades(rows: Sequence[Mapping[str, Any]]) -> Optional[List[float]]:
    """The graded ``score`` of each case, or ``None`` when the scorer gives none. A case that raised an error never reached the scorer: it counts 0 beside graded ones.
    Raises ``SetupError`` at the first case whose score or ``ok`` can't be used as it is: none is capped, and none left out."""
    from esoi.optimization.when_metrics_are_run.run_log import raised
    scored = [row for row in rows if not raised(row)]
    graded = any(row.get("score") is not None for row in scored)
    for row in scored:
        ok, score = row.get("ok"), row.get("score")
        if isinstance(ok, Real) and ok not in (0, 1):
            raise SetupError(f"{row['id']}: score.py returned ok = {ok}. ok is True or False: whether the answer is acceptable. How good it is goes into \"score\". {AS_A_SCORE}")
        if graded and (not isinstance(score, Real) or isinstance(score, bool) or not 0 <= score <= 1):
            raise SetupError(f"{row['id']}: score.py returned {'no score, and other cases have one' if score is None else f'score = {score!r}'}. {AS_A_SCORE}")
    return [0.0 if raised(row) else float(row["score"]) for row in rows] if graded else None


def credits_of(rows: Sequence[Mapping[str, Any]]) -> List[float]:
    """What each case counts for accuracy: its graded score, or 1 when it passed and 0 when not."""
    return grades(rows) or [1.0 if row["ok"] else 0.0 for row in rows]


def case_scores(credits: Sequence[float], costs: Sequence[Optional[float]], seconds: Sequence[Optional[float]], table: Optional[Mapping[str, Any]]) -> List[float]:
    """The balanced score of each case, from what it counts for accuracy (``credits_of``), its own cost and its own time, or ``[]`` when the component sets no balance or a cost or time that
    counts isn't known (None). The leaderboard's sign-flip test compares these numbers, and their mean is the score of the run."""
    cfg = settings(table)
    if cfg is None or any(cfg["weights"][part] and None in values for part, values in (("cost", costs), ("time", seconds))):
        return []
    w = cfg["weights"]
    return [round(w["accuracy"] * float(credit) + w["cost"] * clamp(1 - (cost or 0) / cfg["cost_per_case_usd"])
                  + w["time"] * clamp(1 - (sec or 0) / cfg["seconds_per_case"]), 6) for credit, cost, sec in zip(credits, costs, seconds)]
