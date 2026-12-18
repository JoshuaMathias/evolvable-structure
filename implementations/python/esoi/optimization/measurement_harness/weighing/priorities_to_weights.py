"""Weights from the solution's own ideals: how many of them each part serves.

``ideal_ids`` are the ideals linked to the solution in ``ideals.csv`` (``solution_ids`` names it) and ``serves`` says, for each part, which of those ideals it
serves. A part's weight is its count over the total of the counts, and the counts are shown. An ideal several parts serve counts for each. A part that serves no
ideal gets no weight, which says it has no place in the score. Nothing is decided when no ideal is served.
"""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence, Union

from esoi.optimization.measurement_harness.weighing import shares


def ideals_of(solution_id: str, ideals_csv: Union[str, Path]) -> List[str]:
    """The ids of the ideals in an ``ideals.csv`` whose ``solution_ids`` name the solution."""
    with open(ideals_csv, newline="", encoding="utf-8") as handle:
        return [row["ideal_id"] for row in csv.DictReader(handle) if solution_id in (row.get("solution_ids") or "").split(";")]


def weigh(parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
    names = shares.check_parts(parts)
    serves = evidence.get("serves")
    ideals = [str(i) for i in evidence.get("ideal_ids") or []]
    if not serves or not ideals:
        raise ValueError("priorities-to-weights weights need the solution's ideal ids and which of them each part serves; none was given, and no weights are assumed")
    unknown = {p for p in serves if p not in names}
    stray = {i for ids in serves.values() for i in ids if i not in ideals}
    if unknown or stray:
        raise ValueError(f"serves names parts {sorted(unknown)} outside {names} or ideals {sorted(stray)} the solution does not have")
    counts = {p: len(set(serves.get(p, []))) for p in names}
    if sum(counts.values()) == 0:
        raise ValueError(f"no part serves any of the solution's {len(ideals)} ideals, so ideals say nothing about what the parts are worth")
    return shares.result(shares.normalized({p: float(c) for p, c in counts.items()}),
                         "ideal derived: ideals served per part " + ", ".join(f"{p} {c}" for p, c in counts.items()) + f" of {len(ideals)} ideals",
                         counts=counts)
