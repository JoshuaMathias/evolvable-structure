import csv
import math

import pytest

from esoi.optimization.measurement_harness.weighing import priorities_to_weights, outcome_fitted, stated_priorities
from esoi.optimization.measurement_harness.weighing.interface import PrioritiesToWeights, OutcomeFitted, StatedPriorities

PARTS = ["accuracy", "cost", "time"]


def pair(a, b, ratio):
    return {"a": a, "b": b, "ratio": ratio}


def sums_to_one(out):
    assert abs(sum(out["weights"].values()) - 1.0) < 1e-9 and out["source"]


def test_consistent_comparisons_give_their_ratios_and_a_source():
    out = StatedPriorities().weigh(PARTS, {"comparisons": [pair("accuracy", "cost", 4), pair("accuracy", "time", 8), pair("cost", "time", 2)]})
    sums_to_one(out)
    w = out["weights"]
    assert w["accuracy"] / w["cost"] == pytest.approx(4) and w["cost"] / w["time"] == pytest.approx(2)
    assert out["consistency"] == pytest.approx(0.0, abs=1e-9) and "pairwise" in out["source"]


def test_comparisons_that_contradict_are_refused_naming_the_pair():
    with pytest.raises(ValueError, match="contradict"):
        stated_priorities.weigh(PARTS, {"comparisons": [pair("accuracy", "cost", 9), pair("cost", "time", 9), pair("time", "accuracy", 9)]})


def test_an_incomplete_or_repeated_comparison_is_refused():
    with pytest.raises(ValueError, match="missing"):
        stated_priorities.weigh(PARTS, {"comparisons": [pair("accuracy", "cost", 2)]})
    with pytest.raises(ValueError, match="twice"):
        stated_priorities.weigh(["a", "b"], {"comparisons": [pair("a", "b", 2), pair("b", "a", 2)]})


def test_a_rank_gives_the_rank_order_centroid_and_no_evidence_gives_nothing():
    out = stated_priorities.weigh(PARTS, {"rank": ["cost", "accuracy", "time"]})
    sums_to_one(out)
    assert out["weights"]["cost"] == pytest.approx(11 / 18) and out["weights"]["time"] == pytest.approx(1 / 9)
    with pytest.raises(ValueError, match="no weights are assumed"):
        stated_priorities.weigh(PARTS, {})


def test_priorities_to_weights_counts_the_ideals_each_part_serves(tmp_path):
    path = tmp_path / "ideals.csv"
    with open(path, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["ideal_id", "solution_ids"])
        writer.writerows([["i1", "s"], ["i2", "s;t"], ["i3", "s"], ["i4", "t"]])
    ids = priorities_to_weights.ideals_of("s", path)
    assert ids == ["i1", "i2", "i3"]
    out = PrioritiesToWeights().weigh(PARTS, {"ideal_ids": ids, "serves": {"accuracy": ["i1", "i2", "i3"], "cost": ["i2"], "time": []}})
    sums_to_one(out)
    assert out["counts"] == {"accuracy": 3, "cost": 1, "time": 0}
    assert out["weights"] == {"accuracy": 0.75, "cost": 0.25, "time": 0.0}


def test_priorities_to_weights_refuses_ideals_the_solution_lacks_and_no_ideals_served():
    with pytest.raises(ValueError, match="does not have"):
        priorities_to_weights.weigh(PARTS, {"ideal_ids": ["i1"], "serves": {"cost": ["zzz"]}})
    with pytest.raises(ValueError, match="serves any"):
        priorities_to_weights.weigh(PARTS, {"ideal_ids": ["i1"], "serves": {"cost": []}})
    with pytest.raises(ValueError, match="no weights are assumed"):
        priorities_to_weights.weigh(PARTS, {})


def rows(n=24):
    out = []
    for i in range(n):
        a, c, t = (i * 7 % 10) / 10, (i * 3 % 10) / 10, (i * 5 % 10) / 10
        out.append({"accuracy": a, "cost": c, "time": t, "outcome": 0.6 * a + 0.3 * c + 0.1 * t})
    return out


def test_outcome_fitted_recovers_the_weights_with_an_interval():
    out = OutcomeFitted().weigh(PARTS, {"rows": rows()})
    sums_to_one(out)
    for part, expected in zip(PARTS, (0.6, 0.3, 0.1)):
        assert out["weights"][part] == pytest.approx(expected, abs=1e-6)
        low, high = out["interval"][part]
        assert low <= out["weights"][part] + 1e-9 <= high + 2e-9
    assert out == OutcomeFitted().weigh(PARTS, {"rows": rows()})   # the same rows give the same interval


def test_outcome_fitted_never_gives_a_negative_weight():
    data = [{"accuracy": a, "cost": c, "time": 0.5, "outcome": 0.9 * a - 0.0 * c} for a, c in [(i / 9, (9 - i) / 9) for i in range(10)]]
    out = outcome_fitted.weigh(PARTS, {"rows": data})
    assert all(w >= 0 for w in out["weights"].values()) and out["weights"]["accuracy"] > 0.99


def test_outcome_fitted_refuses_with_a_named_reason_when_rows_are_too_few_or_the_outcome_is_flat():
    with pytest.raises(ValueError, match="too few rows"):
        outcome_fitted.weigh(PARTS, {"rows": rows(3)})
    flat = [dict(r, outcome=0.0) for r in rows(10)]
    with pytest.raises(ValueError, match="moves with none"):
        outcome_fitted.weigh(PARTS, {"rows": flat})
    assert math.isfinite(sum(outcome_fitted.weigh(PARTS, {"rows": rows(5)})["weights"].values()))
