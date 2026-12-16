"""Weights from what the owner states: pairwise comparisons of the parts, or a rank of them.

Pairwise: ``comparisons`` is a list of ``{"a": part, "b": part, "ratio": r}``, meaning part a is worth r times part b (r above 0), one entry for every pair. The
weights are the geometric mean of each part's row of the reciprocal matrix, normalized (the logarithmic least squares method of Crawford and Williams, 1985).
The check is the geometric consistency index (Crawford and Williams) against the thresholds Aguaron and Moreno-Jimenez (2003) derived for 3, 4 and larger
sets of parts; a set of comparisons beyond its threshold is refused with the pair that disagrees most with the weights, so the owner can restate it. Two parts
have one comparison and cannot contradict themselves.

Rank: ``rank`` lists the parts, most valued first. The weights are the rank-order centroid of Barron and Barrett (1996), the average of all weight sets that keep
that order. A rank states less than comparisons do, so the result's source says it was a rank.
"""
from __future__ import annotations

import math
from itertools import combinations
from typing import Any, Dict, List, Mapping, Sequence

from esoi.optimization.measurement_harness.weighing import shares

GCI_THRESHOLD = {3: 0.31, 4: 0.35}   # Aguaron and Moreno-Jimenez 2003; 0.37 for five or more parts
GCI_THRESHOLD_LARGER = 0.37


def centroid(rank: Sequence[str]) -> Dict[str, float]:
    n = len(rank)
    return {part: sum(1.0 / j for j in range(i + 1, n + 1)) / n for i, part in enumerate(rank)}


def log_ratios(parts: List[str], comparisons: Sequence[Mapping[str, Any]]) -> Dict[tuple, float]:
    """The natural log of how much more part a is worth than part b, for each ordered pair stated (its reverse is the negative)."""
    found: Dict[tuple, float] = {}
    for entry in comparisons:
        a, b, ratio = str(entry["a"]), str(entry["b"]), float(entry["ratio"])
        if a not in parts or b not in parts or a == b or ratio <= 0:
            raise ValueError(f"comparison {dict(entry)} must name two different parts of {parts} with a ratio above 0")
        if (a, b) in found or (b, a) in found:
            raise ValueError(f"parts {a} and {b} are compared twice; state each pair once")
        found[(a, b)] = math.log(ratio)
        found[(b, a)] = -math.log(ratio)
    missing = [(a, b) for a, b in combinations(parts, 2) if (a, b) not in found]
    if missing:
        raise ValueError(f"every pair of parts needs a comparison; missing {missing}")
    return found


def geometric_weights(parts: List[str], logs: Mapping[tuple, float]) -> Dict[str, float]:
    n = len(parts)
    raw = {a: math.exp(sum(logs[(a, b)] for b in parts if b != a) / n) for a in parts}
    return shares.normalized(raw)


def inconsistency(parts: List[str], logs: Mapping[tuple, float], weights: Mapping[str, float]):
    """``(index, worst pair)``: the geometric consistency index (zero when the comparisons agree perfectly) and the pair whose stated ratio is furthest from
    the ratio of the weights."""
    n = len(parts)
    errors = {(a, b): logs[(a, b)] - math.log(weights[a] / weights[b]) for a, b in combinations(parts, 2)}
    if n < 3:
        return 0.0, None
    index = 2.0 / ((n - 1) * (n - 2)) * sum(e * e for e in errors.values())
    return index, max(errors, key=lambda pair: abs(errors[pair]))


def weigh(parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
    names = shares.check_parts(parts)
    if evidence.get("comparisons"):
        logs = log_ratios(names, evidence["comparisons"])
        weights = geometric_weights(names, logs)
        index, worst = inconsistency(names, logs, weights)
        limit = GCI_THRESHOLD.get(len(names), GCI_THRESHOLD_LARGER)
        if index > limit:
            raise ValueError(f"the owner's comparisons contradict each other (consistency index {index:.3f} above {limit} for {len(names)} parts); "
                             f"the pair {worst} disagrees most with the rest, restate it")
        return shares.result(weights, f"stated priorities: {len(logs) // 2} pairwise comparisons by the owner, geometric mean of each part's row, "
                             f"consistency index {index:.3f} (limit {limit})", consistency=index, limit=limit)
    if evidence.get("rank"):
        rank = [str(p) for p in evidence["rank"]]
        if sorted(rank) != sorted(names):
            raise ValueError(f"the owner's rank {rank} must list each of {names} once")
        return shares.result(centroid(rank), f"stated priorities: the owner's rank {' > '.join(rank)}, rank-order centroid")
    raise ValueError("stated priorities needs the owner's comparisons or rank of the parts; none was given, and no weights are assumed")
