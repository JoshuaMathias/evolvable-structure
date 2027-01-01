import json
from datetime import date

import pytest

import esoi
from esoi.optimization.plan_in_periods.settle_period import Branch, Level, Part, Scope, Source, next_at_every_level, prompt, read, settle

SCOPE = Scope("2027", date(2027, 1, 1), date(2027, 12, 31), (Branch("a", "Finish the thesis"), Branch("b", "Run with friends"), Branch("c", "Learn the cello")),
              (Part("q1", "January to March"), Part("q2", "April to June")),
              (Source("S1", "Wrote for 20 minutes before breakfast", "note"), Source("S2", "Chapter two is due May 3", "goal"), Source("S3", "Felt lighter on writing days", "reflection")))


def reply(**changes):
    said = {"perspectives": [{"view": "Your own notes", "focus": "A full draft", "why": "w", "against": "x", "branch_id": "a", "rests_on": ["S1", "S3", "S9"]}, {"view": "Rest", "focus": "A lighter year", "branch_id": "b", "rests_on": []}],
            "focus": {"perspective": 1, "text": "A full draft", "why": "w", "step": "Open chapter two", "within_days": 3, "branch_id": "a"},
            "branches": [{"id": "b", "role": "lead", "goal": "Run once a week"}, {"id": "c", "role": "rest", "goal": "Practise daily", "why": "after the thesis"}, {"id": "zz", "role": "steady", "goal": "invented"}],
            "parts": [{"id": "q1", "purpose": "Chapter two is written"}, {"id": "q9", "purpose": "invented"}]}
    return json.dumps({**said, **changes})


def test_what_was_not_given_is_dropped_and_what_was_forgotten_is_said():
    found = read(reply(), SCOPE)
    assert found.perspectives[0].rests_on == ("S1", "S3")
    assert [b.branch_id for b in found.branches] == ["a", "b", "c"] and found.parts == (("q1", "Chapter two is written"),)
    assert found.unsettled == ("q2",)


def test_one_branch_leads_and_rest_asks_for_nothing():
    roles = {b.branch_id: (b.role, b.goal) for b in read(reply(), SCOPE).branches}
    assert roles == {"a": ("lead", "A full draft"), "b": ("steady", "Run once a week"), "c": ("rest", "")}


def test_how_well_it_holds_comes_from_what_it_rests_on():
    assert [p.holds for p in read(reply(), SCOPE).perspectives] == ["fairly well", "loosely"]
    strong = reply(perspectives=[{"view": "v", "focus": "f", "rests_on": ["S1", "S2", "S3"]}])
    assert read(strong, SCOPE).perspectives[0].holds == "strongly"


@pytest.mark.parametrize("days,ends,by", [(3, date(2027, 12, 31), date(2027, 1, 4)), (90, date(2027, 12, 31), date(2027, 1, 15)), (9, date(2027, 1, 3), date(2027, 1, 3))])
def test_the_first_step_is_near_in_any_period(days, ends, by):
    scope = Scope("x", SCOPE.today, ends, SCOPE.branches)
    assert read(reply(focus={"text": "f", "within_days": days, "branch_id": "a"}), scope).focus.by == by


def test_the_level_is_only_a_label():
    week = Scope("Week 1", SCOPE.today, date(2027, 1, 7), SCOPE.branches, (Part("mon", "Monday"),), SCOPE.sources)
    assert prompt(SCOPE).replace("2027-12-31", "E").split("Settle three things")[1] == prompt(week).replace("2027-01-07", "E").split("Settle three things")[1]


def test_feedback_carries_the_last_draft():
    seen = []
    settle(SCOPE, lambda text: seen.append(text) or reply(), before={"focus": {"text": "Old"}}, feedback="Let the cello stay")
    assert "Let the cello stay" in seen[0] and '"Old"' in seen[0]


def test_an_unreadable_reply_is_a_failed_call():
    for bad in ("no", '{"focus": {"text": ""}}'):
        with pytest.raises(ValueError):
            read(bad, SCOPE)


def test_what_is_next_is_said_at_every_level():
    found = next_at_every_level([Level("year", "2027", "A full draft"), Level("month", "January", "", (("2027-01-31", "Later"), ("2027-01-09", "Sooner"))), Level("day", "Today")])
    assert [(row["next"], row["state"]) for row in found] == [("A full draft", "confirmed"), ("Sooner", "by date"), ("", "open")]


def test_it_is_found_through_the_library():
    scope = {"label": "2027", "today": "2027-01-01", "ends": "2027-12-31", "branches": [{"id": "a", "name": "Finish the thesis"}]}
    assert esoi.run("settle-what-is-next-in-a-period", scope)["why"] == "no model was given"
