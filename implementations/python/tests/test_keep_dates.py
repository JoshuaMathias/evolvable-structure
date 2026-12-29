import json
from datetime import date

import pytest

from esoi.optimization.plan_in_periods.keep_dates import Dated, prompt, read_moves

TODAY = date(2027, 1, 10)


def reply(*rows):
    return json.dumps({"moves": [dict(zip(("number", "to", "why", "over"), row)) for row in rows]})


def moved(items, *rows):
    return [(m.id, m.to, m.reason) for m in read_moves(reply(*rows), items, TODAY)]


def test_a_persons_date_moves_only_when_passed_or_the_order_changes():
    items = [Dated("passed", "a", date(2027, 1, 2)), Dated("small", "b", date(2027, 1, 15)), Dated("large", "c", date(2027, 1, 20))]
    assert moved(items, (1, "2027-01-12", "w", None)) == [("passed", "2027-01-12", "passed")]
    assert moved(items, (2, "2027-01-18", "w", None)) == []
    assert moved(items, (2, "2027-01-18", "w", 3)) == [], "still first, so nothing changes what comes next"
    assert moved(items, (2, "2027-01-25", "w", 3)) == [("small", "2027-01-25", "wrong-first")]


def test_an_ai_date_moves_freely_but_never_into_the_past_or_without_why():
    items = [Dated("a", "a", date(2027, 1, 15), "ai")]
    assert moved(items, (1, "2027-01-20", "w", None)) == [("a", "2027-01-20", "better")]
    assert moved(items, (1, "2027-01-09", "w", None)) == moved(items, (1, "2027-01-20", "", None)) == moved(items, (1, "2027-01-15", "w", None)) == []


def test_unknown_origin_is_shown_as_the_persons_and_a_bad_reply_fails():
    assert "date set by the person" in prompt([Dated("a", "a", date(2027, 1, 15), "")], "", TODAY)
    with pytest.raises(ValueError):
        read_moves("no", [], TODAY)


def test_the_guards_judge_the_day_a_move_lands_on():
    items = [Dated("small", "b", date(2027, 1, 31)), Dated("large", "c", date(2027, 2, 15))]
    month_end = lambda one, to: date(2027, 1, 31) if to.month == 1 else date(2027, 2, 28)      # noqa: E731
    assert read_moves(reply((1, "2027-01-20", "w", 2)), items, TODAY, month_end) == [], "lands where it already is"
    assert [(m.to, m.reason) for m in read_moves(reply((1, "2027-02-10", "w", 2)), items, TODAY, month_end)] == [("2027-02-28", "wrong-first")]
    early = [Dated("small", "b", date(2027, 1, 31)), Dated("large", "c", date(2027, 2, 28))]
    assert read_moves(reply((1, "2027-03-01", "w", 2)), early, TODAY, lambda one, to: date(2027, 2, 28)) == [], "a tie with the other item changes nothing that comes first"
