import json
from datetime import date

import pytest

import esoi
from esoi.optimization.plan_in_periods.interface import choice, choose
from esoi.optimization.provide_measuring_solutions.measuring.leverage.interface import Candidate, prompt, rank, read, scale

CANDIDATES = [Candidate("mail", "Answer the week's mail"), Candidate("guide", "Write the guide every new member asks for")]


def reply(*rows):
    return json.dumps({"candidates": [{"number": n, "Effect": {"reason": "r", "level": a}, "Lasting": {"reason": "r", "level": b}, "Opens": {"reason": "r", "level": c},
                                       "why": f"why {n}", "step": f"step {n}", "within_days": days} for n, a, b, c, days in rows]})


def test_every_level_is_defined_for_every_question():
    held = scale()
    assert list(held.areas) == ["Effect", "Lasting", "Opens"]
    assert all(held.meaning(v, a) and held.phrase(v, a) for a in held.areas for v in held.values)


def test_order_follows_the_computed_score_and_urgency_is_not_asked():
    found = rank(CANDIDATES, "a club that grows", lambda text: reply((1, 0.5, 0, 0, 1), (2, 0.75, 1, 0.75, 5)))
    assert [one.candidate.id for one in found] == ["guide", "mail"] and found[0].score > found[1].score
    assert "how urgent the candidate is" in prompt(CANDIDATES, "")


def test_an_unreadable_reply_is_a_failed_call():
    with pytest.raises(ValueError):
        read("no", CANDIDATES)


@pytest.mark.parametrize("days,ends,by", [(5, date(2027, 1, 31), date(2027, 1, 6)), (14, date(2027, 1, 3), date(2027, 1, 3)), (3, date(2026, 12, 1), date(2027, 1, 2))])
def test_the_date_stays_within_the_period_and_after_today(days, ends, by):
    ranked = read(reply((2, 1, 1, 1, days)), CANDIDATES)
    assert choice(ranked, date(2027, 1, 1), ends).by == by


def test_choose_names_one_and_keeps_the_next_two():
    found = choose(CANDIDATES, "", lambda text: reply((1, 0.25, 0, 0, 2), (2, 1, 1, 1, 7)), date(2027, 1, 1))
    assert found.chosen.candidate.id == "guide" and [o.candidate.id for o in found.others] == ["mail"]


def test_both_run_through_their_solutions():
    model = lambda text: reply((2, 1, 1, 1, 7))
    given = {"candidates": [{"id": "a", "text": "x"}, {"id": "b", "text": "y"}], "context": "", "today": "2027-01-01", "ask_model": model}
    assert esoi.run("choose-highest-leverage", given)["chosen"]["id"] == "b"
