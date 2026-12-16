"""Weights fitted from recorded results against a real outcome, when one exists.

``rows`` each hold the score of every part (0 to 1) and the ``outcome`` observed for that result in real use (a number, such as the share of results people kept).
The weights are the non-negative least squares fit of outcome on the parts, normalized to sum to 1 (every subset of parts is solved and the lowest residual among
fits with no negative weight is kept, which is exact for the few parts a metric has). The 95 percent interval of each weight comes from resampling the rows
(``resamples`` times, a fixed seed, so the same rows give the same interval). Refused with the reason when the rows are no more than the parts (no residual is left
to judge the fit by) or when the outcome moves with none of the parts.
"""
from __future__ import annotations

import random
from itertools import combinations
from typing import Any, Dict, List, Mapping, Sequence

from esoi.optimization.measurement_harness.weighing import shares

MAX_PARTS = 10


def solve(matrix: List[List[float]], rhs: List[float]):
    """The solution of ``matrix x = rhs`` by Gaussian elimination with partial pivoting, or None when it is singular."""
    n = len(rhs)
    a = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-12:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        for r in range(n):
            if r != col:
                factor = a[r][col] / a[col][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[col])]
    return [a[i][n] / a[i][i] for i in range(n)]


def nonnegative_fit(table: Sequence[Sequence[float]], outcome: Sequence[float]) -> List[float]:
    """Non-negative least squares: the weights (zero for parts left out) with the lowest residual and no negative weight."""
    k = len(table[0])
    best, best_residual = [0.0] * k, sum(y * y for y in outcome)
    for size in range(1, k + 1):
        for subset in combinations(range(k), size):
            cols = [[row[j] for row in table] for j in subset]
            gram = [[sum(x * y for x, y in zip(ci, cj)) for cj in cols] for ci in cols]
            found = solve(gram, [sum(x * y for x, y in zip(ci, outcome)) for ci in cols])
            if found is None or any(w < 0 for w in found):
                continue
            weights = [0.0] * k
            for j, w in zip(subset, found):
                weights[j] = w
            residual = sum((y - sum(w * x for w, x in zip(weights, row))) ** 2 for row, y in zip(table, outcome))
            if residual < best_residual - 1e-12:
                best, best_residual = weights, residual
    return best


def shares_of(table, outcome) -> List[float]:
    fitted = nonnegative_fit(table, outcome)
    total = sum(fitted)
    if total <= 0:
        raise ValueError("the outcome moves with none of the parts, so the rows give no weights")
    return [w / total for w in fitted]


def weigh(parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
    names = shares.check_parts(parts)
    if len(names) > MAX_PARTS:
        raise ValueError(f"outcome fitting solves every subset of parts and is limited to {MAX_PARTS} parts, got {len(names)}")
    rows = list(evidence.get("rows") or [])
    if len(rows) <= len(names):
        raise ValueError(f"too few rows to fit weights: {len(rows)} rows for {len(names)} parts leaves no residual to judge the fit by (needs more rows than parts); "
                         f"no weights are assumed")
    table = [[float(r[p]) for p in names] for r in rows]
    outcome = [float(r["outcome"]) for r in rows]
    fitted = shares_of(table, outcome)
    rng = random.Random(0)
    resamples = int(evidence.get("resamples", 1000))
    draws: List[List[float]] = []
    for _ in range(resamples):
        pick = [rng.randrange(len(rows)) for _ in rows]
        try:
            draws.append(shares_of([table[i] for i in pick], [outcome[i] for i in pick]))
        except ValueError:
            continue
    interval = {}
    for j, p in enumerate(names):
        ordered = sorted(d[j] for d in draws)
        interval[p] = (ordered[int(0.025 * (len(ordered) - 1))], ordered[int(round(0.975 * (len(ordered) - 1)))]) if ordered else (0.0, 1.0)
    return shares.result(dict(zip(names, fitted)), f"outcome fitted: non-negative least squares of the observed outcome on {', '.join(names)} over {len(rows)} "
                         f"recorded results, normalized, 95 percent interval from {len(draws)} resamples", interval=interval, rows=len(rows))
