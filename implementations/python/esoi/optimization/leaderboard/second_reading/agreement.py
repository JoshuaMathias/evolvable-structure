"""How far two readers' levels agree: the quadratic-weighted kappa of their pairs of levels on one scale and its 90 percent bootstrap interval. A ``scale`` is read
only for its ordered ``levels`` (pairs of value and phrase), so any ``rating_scale.Scale`` serves. Standard library only."""
from __future__ import annotations

from typing import Any, Optional, Sequence, Tuple


def bootstrap_interval(pairs: Sequence[Tuple[float, float]], scale: Any, draws: int = 1000, seed: int = 7) -> Optional[Tuple[float, float]]:
    """A 90 percent bootstrap interval of the weighted kappa over the compared questions (fixed seed, so it is the same every time), or ``None``."""
    import random
    if len(pairs) < 2:
        return None
    pick = random.Random(seed)
    found = sorted(k for k in (weighted_kappa([pairs[pick.randrange(len(pairs))] for _ in pairs], scale) for _ in range(draws)) if k is not None)
    if not found:
        return None
    return found[int(0.05 * (len(found) - 1))], found[int(0.95 * (len(found) - 1))]


def weighted_kappa(pairs: Sequence[Tuple[float, float]], scale: Any) -> Optional[float]:
    """Cohen's kappa with quadratic weights between two raters' levels on the same questions: chance-corrected agreement for ordered levels
    (1 is perfect agreement, 0 is what chance gives). ``None`` when there is nothing to compare or no variation to correct for."""
    if not pairs:
        return None
    k = len(scale.levels)
    index = {v: i for i, (v, _) in enumerate(scale.levels)}
    n = len(pairs)

    def weight(i: int, j: int) -> float:
        return ((i - j) ** 2) / ((k - 1) ** 2)

    observed = sum(weight(index[a], index[b]) for a, b in pairs) / n
    rows = [sum(1 for a, _ in pairs if index[a] == i) / n for i in range(k)]
    cols = [sum(1 for _, b in pairs if index[b] == j) / n for j in range(k)]
    expected = sum(rows[i] * cols[j] * weight(i, j) for i in range(k) for j in range(k))
    if expected == 0:
        return None
    return round(1 - observed / expected, 4)
