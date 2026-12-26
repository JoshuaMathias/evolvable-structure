"""An answer in somebody's own words is said back as it was understood, with how to say it otherwise, and `esoi answer SOLUTION "WORDS"` gives it."""
import datetime
import re
import shlex
from pathlib import Path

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


def test_what_was_worked_out_is_said_back_with_how_to_say_it_otherwise(shop):
    said = shop("answer", SID, "how often: every week", "--apply")[1]
    assert 'Understood: it can be tried about once a week, and no day is set to look. If not, say it otherwise:\n  esoi answer find-buyers "how often: YOUR ANSWER" --apply\n' in said and held(shop, "often") == "every week"
    assert "in place of “every week”" in shop("answer", SID, "how often: 5 February 2990", "--apply")[1]
    assert shop("answer", SID, "how often: every week", "--apply")[0] == 0 and held(shop, "often") == "every week"      # what was replaced once can be said again


def test_what_is_not_read_is_kept_and_asked_about_and_a_choice_settles_it(shop):
    shop("answer", SID, "who decides: skip", "--apply")
    shop("answer", SID, "must not happen: skip", "--apply")
    words = "once with each new company from 11 to 22 January 2990. Look again on 5 February 2990"
    code, said = shop("answer", SID, f"how often: {words}", "--apply")
    assert code == 0 and "nothing is worked out from them" in said and "Understood" not in said and "1 Again and again, and I look on 5 February 2990:\n  esoi answer" in said, said
    assert "You said" in shop("next", SID)[1]
    command = next(line for line in said.splitlines() if "again and again, look on 5 February 2990" in line or "again and again, look on 2990-02-05" in line)
    said = shop(*shlex.split(command)[1:])[1]
    assert "Understood: it can be tried again and again, and you look on 5 February 2990" in said and words in held(shop, "often")
    assert "Which is it" not in shop("next", SID)[1] and "You said" not in shop("next", SID)[1]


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
    assert understood.day_said_back("they closed on 5 February 2990")[0].startswith("No day to look again is set")
    assert understood.day_said_back("it is closer") == []


def test_a_day_that_has_come_is_said_to_have_come():
    assert "a day that has come already" in how_often.understood((datetime.date.today() - datetime.timedelta(days=2)).isoformat())


def test_the_direction_is_turned_and_the_words_of_the_metric_stay(bread):  # noqa: F811
    said = bread("new", "metric", SID, "Minutes lost, fewer is better", "--apply")[1]
    turn = next(line.strip() for line in said.splitlines() if "-is-better --apply" in line)
    code, said = bread(*shlex.split(turn)[1:])
    assert code == 0 and "Minutes lost (higher is better)" in said and "more of it is better" in said, said
    assert "Minutes lost (higher is better)" in (bread.root / "esoi" / "metrics.csv").read_text(encoding="utf-8")


def test_a_share_that_can_be_meant_either_way_asks_with_both_commands(bread):  # noqa: F811
    measured(bread, "Share of singers who sing the song without the sheet")
    code, said = bread("attest", SID, "Tuesday market", "--result", "8/10")
    assert code == 0 and "No result is noted yet" in said and re.search(r"1 More of it is better:\n  esoi attest find-buyers tuesday-market --result 8/10 --on \S+ --higher-is-better", said) and "2 Less of it is better:" in said
    assert "--higher-is-better" in (Path(__file__).parents[3] / "docs" / "how-to" / "apply-by-hand.md").read_text(encoding="utf-8")


def test_two_ways_of_counting_are_shown_and_not_averaged(shop):
    shop("attest", SID, "Tuesday market", "--result", "3/10", "--each-separate")
    said = shop("attest", SID, "Tuesday market", "--result", "7/10")[1]
    assert "33.6%" not in said and "not averaged, because they are counted in two ways (2 results): 3/10 as separate answers, 7/10 as one try" in said
