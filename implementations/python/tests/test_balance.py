import pytest

from esoi.optimization.measurement_harness import balance

def run(passed, cases, cost, seconds, table):
    """The score of a run whose cases all cost and took the same."""
    each = lambda total: [None if total == "" else total / cases] * cases  # noqa: E731
    return balance.balanced([1.0] * passed + [0.0] * (cases - passed), each(cost), each(seconds), table)


TABLE = {"weights": {"accuracy": 0.7, "cost": 0.15, "time": 0.15}, "cost_per_case_usd": 0.01, "seconds_per_case": 10}


def test_free_instant_arm_scores_its_accuracy_plus_full_marks():
    out = run(8, 10, 0.0, 0.0, TABLE)
    assert out["balanced"] == pytest.approx(0.7 * 0.8 + 0.3, abs=1e-4)


def test_an_arm_that_spends_the_budget_gets_nothing_for_it():
    out = run(10, 10, 0.1, 100.0, TABLE)
    assert out["balanced"] == pytest.approx(0.7, abs=1e-4)


def test_paid_stage_must_buy_its_price_in_accuracy():
    free = run(8, 10, 0.0, 0.0, TABLE)["balanced"]
    paid = run(9, 10, 0.1, 50.0, TABLE)["balanced"]
    assert free > paid


def test_a_run_scores_the_mean_of_its_cases_each_with_its_own_cost_and_time():
    table = {"weights": {"accuracy": 0.5, "time": 0.5}, "seconds_per_case": 0.1}
    seconds = [0.0] * 9 + [1.2]      # one slow case costs its own score, and no more
    assert balance.balanced([1.0] * 10, [0.0] * 10, seconds, table)["balanced"] == 0.95
    assert sum(balance.case_scores([1.0] * 10, [0.0] * 10, seconds, table)) / 10 == pytest.approx(0.95)
    table = {"weights": {"accuracy": 0.5, "cost": 0.5}, "cost_per_case_usd": 0.1}
    assert balance.balanced([1.0] * 2, [None, None], [1.0, 1.0], table) == {}      # only the total is known: it is not shared out
    assert balance.balanced([1.0, 0.0], [0.0, 0.0], [0.0, 0.0], table, [3, 1])["balanced"] == 0.875


def test_unknown_cost_or_no_table_is_not_scored():
    assert run(1, 1, "", 1.0, TABLE) == {}
    assert run(1, 1, 0.0, 1.0, None) == {}


def test_bad_weights_or_budgets_raise():
    with pytest.raises(ValueError):
        balance.settings({"weights": {"accuracy": 0.9}, "cost_per_case_usd": 1, "seconds_per_case": 1})
    with pytest.raises(ValueError, match="budgets"):
        balance.settings({"weights": TABLE["weights"], "cost_per_case_usd": 0, "seconds_per_case": 1})


def test_a_table_with_no_weights_is_refused_naming_the_weighing_solution_and_never_defaults():
    with pytest.raises(ValueError, match="weighing-metric-parts"):
        balance.settings({"cost_per_case_usd": 1, "seconds_per_case": 1})
    with pytest.raises(ValueError, match="weighing-metric-parts"):
        run(1, 1, 0.0, 1.0, {"cost_per_case_usd": 1, "seconds_per_case": 1})
    assert balance.DEFAULT_WEIGHTS == {}


def test_the_source_of_the_weights_is_recorded_when_the_table_has_one():
    assert balance.settings(TABLE)["source"] == ""
    assert balance.settings({**TABLE, "source": "stated priorities: the owner's rank"})["source"] == "stated priorities: the owner's rank"
