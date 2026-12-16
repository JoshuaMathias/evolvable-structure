"""What every weighing shares: parts are named, weights are positive shares that sum to 1, and each result says how it was decided.

No weight here is a default: a function that cannot decide raises ``ValueError`` with the reason, and the caller (``balance.settings``) passes that on.
"""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Sequence


def check_parts(parts: Sequence[str]) -> List[str]:
    names = [str(p) for p in parts]
    if len(names) < 2 or len(set(names)) != len(names):
        raise ValueError(f"weighing needs two or more differently named parts, got {names}")
    return names


def normalized(raw: Mapping[str, float]) -> Dict[str, float]:
    """The shares of ``raw`` (each divided by the total), which sum to 1. A negative or all-zero total cannot be shared."""
    if any(v < 0 for v in raw.values()) or sum(raw.values()) <= 0:
        raise ValueError(f"weights cannot be shared out of {dict(raw)}: none may be negative and they must not all be zero")
    total = sum(raw.values())
    return {k: v / total for k, v in raw.items()}


def result(weights: Mapping[str, float], source: str, **shown: Any) -> Dict[str, Any]:
    """``{weights, source, ...}``: the weights sum to 1 and ``source`` says how they were decided, with what the method shows beside them."""
    out: Dict[str, Any] = {"weights": dict(weights), "source": source}
    out.update(shown)
    return out
