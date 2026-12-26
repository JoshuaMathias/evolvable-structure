"""An answer in somebody's own words is said back as it was understood, with how to say it otherwise, and `esoi answer SOLUTION "WORDS"` gives it."""
import datetime

import pytest

from esoi.optimization.keep_metric_record import understood
from esoi.optimization.leaderboard import how_often, noted_by_hand
from esoi.structure.intent_registry import config as config_module
from test_noted_by_hand import bread, measured, selected  # noqa: F401

SID = "find-buyers"


@pytest.fixture
def shop(bread):  # noqa: F811
    return measured(bread, "Share of people asked who buy")


def held(project, key):
    return noted_by_hand.answers(config_module.load(project.root), SID).get(key)


@pytest.mark.parametrize("said, kind, one", [
    ("once with each new company from 11 January to 22 January 2027. Look again on 5 February 2027", "date", False), ("2027-03-01", "date", True), ("once, and I look on 1 March 2027", "date", True),
    ("one time", "once", True), ("once a week", "every", False), ("two evenings a week. 1 March 2027", "date", False), ("in a week", "every", False), ("when it rains", "", False)])
def test_once_or_often_is_read_from_the_words(said, kind, one):
    assert (how_often.rhythm(said)[0], how_often.one_answer(said)) == (kind, one)


def test_what_was_worked_out_is_said_back_with_how_to_say_it_otherwise(shop):
    code, said = shop("answer", SID, "how often: once with each new company from 11 to 22 January 2990. Look again on 5 February 2990", "--apply")
    assert code == 0 and "Understood: it can be tried more than once until you look on 5 February 2990. If not, say it otherwise:\n  esoi answer find-buyers \"how often: YOUR ANSWER\" --apply\n" in said, said
    said = shop("answer", SID, "how often: every week", "--apply")[1]
    assert "in place of “once with each" in said and "about once a week, and no day is set" in said and held(shop, "often") == "every week"
    assert "in place of “every week”" in shop("answer", SID, "how often: 5 February 2990", "--apply")[1]
    assert shop("answer", SID, "how often: every week", "--apply")[0] == 0 and held(shop, "often") == "every week"      # what was replaced once can be said again
    assert "neither how often nor a day" in shop("answer", SID, "how often: when it rains", "--apply")[1]


def test_an_answer_without_its_question_answers_the_open_one_and_shows_without_apply(shop):
    assert "Who is it for" in shop("answer", SID)[1]
    assert "Nothing is kept yet: add --apply" in shop("answer", SID, "for us, and we decide")[1] and held(shop, "who") is None
    shop("answer", SID, "for us, and we decide", "--apply")
    assert held(shop, "who") == "for us, and we decide" and "What must not happen" in shop("answer", SID)[1]
    said = shop("answer", SID, "a slip", "--apply")[1]
    assert "stopped until somebody decides" in said and held(shop, "never") == "a slip"
    assert "nothing is named" in shop("answer", SID, "must not happen: nothing", "--apply")[1] and not held(shop, "never")
    shop("answer", SID, "every day", "--apply")
    assert shop("answer", SID, "and something else", "--apply")[0] == 2      # nothing is open that it could answer


def test_the_longer_command_says_it_back_too_and_keeps_all_that_must_not_happen(shop):
    for what in ("a slip", "a fall"):
        said = shop("knowledge", "add", "--solution", SID, "--claim", f"What must not happen to anyone: {what}", "--source", "person: me", "--apply")[1]
        assert "Understood: a way that causes this is stopped" in said
    assert held(shop, "never") == "a slip; a fall"


def test_a_day_in_a_reason_and_a_direction_in_a_metric_are_said_back(bread):  # noqa: F811
    assert "Understood: less of it is better." in bread("new", "metric", SID, "Minutes lost (lower is better)", "--apply")[1]
    said = bread("override", SID, "--implementation", "tuesday-market", "--why", "closer. Look again on 5 February 2990", "--by", "Ana", "--apply")[1]
    assert "Understood: `esoi next` reminds you on 5 February 2990" in said and selected(bread) == "tuesday-market"
    assert understood.day_said_back("they closed on 5 February 2990")[0].startswith("Understood: 5 February 2990 is part of the reason, and no day to look again")
    assert understood.day_said_back("it is closer") == []


def test_a_day_that_has_come_is_said_to_have_come():
    assert "a day that has come already" in how_often.understood((datetime.date.today() - datetime.timedelta(days=2)).isoformat())
