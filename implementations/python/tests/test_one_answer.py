"""What is done one time and gets one answer: nobody takes turns or counts tries, and the person's own sign decides, as in the nurse example of the page about working by hand."""
import datetime
from pathlib import Path

import pytest

from test_noted_by_hand import answer, answered, bread, measured, note, selected  # noqa: F401

SIGN, TODAY = "Whether I have the written list", datetime.date.today()


@pytest.fixture
def nurse(bread):  # noqa: F811
    answered(measured(bread, SIGN), often="2999-01-01")
    return bread


def test_before_the_day_nobody_is_told_to_take_turns(nurse):
    said = nurse("next")[1]
    assert "Start with whichever you like, or with all at once" in said and f"You decide by: “{SIGN}”" in said and "Look on 2999-01-01" in said
    assert "in turn" not in said and "4 tries" not in said and "at least 4" not in said


@pytest.mark.parametrize("other", [None, "fail"])
def test_one_yes_points_to_a_way_and_the_person_chooses(nurse, other):
    note(nurse, "Tuesday market", "pass", "--reason", "they sent the list", "--crossed", "nothing")
    if other:
        note(nurse, "Ask ten customers", other, "--reason", "no answer", "--crossed", "nothing")
    for said in (nurse("select", "--promote", "find-buyers")[1], nurse("next")[1]):
        assert SIGN in said and "tuesday-market" in said and "--implementation tuesday-market" in said and "own sign" in said
        assert "at least 4" not in said and "can't tell yet" not in said and "same conditions" not in said, said
    assert selected(nurse) == ""


def test_when_the_day_has_come_it_helps_to_decide(nurse):
    note(nurse, "Tuesday market", "pass", "--crossed", "nothing")
    answer(nurse, "often", TODAY.isoformat())
    said = nurse("next")[1]
    assert "has come" in said and "own sign decides" in said and "--implementation tuesday-market" in said


def test_once_it_is_chosen_nobody_is_sent_to_do_it_again(nurse):
    note(nurse, "Tuesday market", "pass", "--crossed", "nothing")
    nurse("override", "find-buyers", "--implementation", "Tuesday market", "--why", "they sent the list", "--by", "Ana", "--apply")
    assert "go and do it" not in nurse("next")[1]


def test_no_yes_or_two_point_nowhere(nurse):
    note(nurse, "Tuesday market", "fail", "--crossed", "nothing")
    assert "None of them has it, so change a line" in nurse("select", "--promote", "find-buyers")[1] or "nothing yet" in nurse("select", "--promote", "find-buyers")[1]
    note(nurse, "Ask ten customers", "fail", "--crossed", "nothing")
    said = nurse("select", "--promote", "find-buyers")[1]
    assert "None of them has it" in said and "--implementation NAME" in said


def test_a_thing_that_is_tried_again_is_compared_by_its_tries(nurse):
    answer(nurse, "often", "once with each new customer. Look again on 5 February 2999")
    said = nurse("next")[1]
    assert "in turn" in said and "own sign" not in said


def test_the_page_says_the_same():
    page = (Path(__file__).parents[3] / "docs" / "how-to" / "apply-by-hand.md").read_text(encoding="utf-8")
    assert "nobody takes turns or counts tries" in page and "Pay nobody before you have in writing" in page and "the hospital's yes" not in page
