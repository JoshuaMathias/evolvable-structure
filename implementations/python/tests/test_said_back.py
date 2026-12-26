"""An answer about a solution is kept as it was said, what is made of an exact one is said back, and `esoi answer SOLUTION "WORDS"` gives it."""
import datetime
import re
import shlex
from pathlib import Path

import pytest

from esoi.optimization.keep_metric_record import understood
from esoi.optimization.leaderboard import noted_by_hand
from esoi.structure.intent_registry import config as config_module
from test_noted_by_hand import bread, measured, selected  # noqa: F401

SID = "find-buyers"


@pytest.fixture
def shop(bread):  # noqa: F811
    return measured(bread, "Share of people asked who buy")


def held(project, key):
    return noted_by_hand.answers(config_module.load(project.root), SID).get(key)


def test_what_is_made_of_an_exact_answer_is_said_back_with_how_to_say_it_otherwise(shop):
    said = shop("answer", SID, "how often: every week", "--apply")[1]
    assert 'Understood: it can be tried every week. If not, say it otherwise:\n  esoi answer find-buyers "how often: YOUR ANSWER" --apply\n' in said and held(shop, "often") == "every week"
    said = shop("answer", SID, "how often: 2990-02-05", "--apply")[1]
    assert "when you type `esoi next` on 5 February 2990 or later, it begins with this" in said and "set an alarm on your phone" in said
    assert held(shop, "often") == "every week" and held(shop, "look") == "2990-02-05"      # a day takes no answer of the list away
    assert "in place of “2990-02-05”" in shop("answer", SID, "--look", "2990-03-01", "--apply")[1] and held(shop, "look") == "2990-03-01"
    assert shop("answer", SID, "--look", "5 February 2990", "--apply")[0] == 2 and held(shop, "look") == "2990-03-01"


def test_a_sentence_is_kept_and_the_list_is_shown_and_a_choice_settles_it(shop):
    shop("answer", SID, "who decides: skip", "--apply")
    shop("answer", SID, "must not happen: skip", "--apply")
    words = "once with each new company from 11 to 22 January 2990. Look again on 5 February 2990"
    code, said = shop("answer", SID, f"how often: {words}", "--apply")
    assert code == 0 and "nothing is worked out from them" in said and "Understood" not in said and "1 Every day:\n  esoi answer" in said and "--look YYYY-MM-DD" in said, said
    assert "You said" in shop("next", SID)[1]
    command = next(line for line in said.splitlines() if '--meaning "again and again"' in line)
    assert "Understood: it can be tried again and again" in shop(*shlex.split(command)[1:])[1] and words in held(shop, "often")
    assert "You said" not in shop("next", SID)[1]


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


def test_a_day_of_a_decision_and_a_direction_of_a_metric_are_said_back(bread):  # noqa: F811
    said = bread("new", "metric", SID, "Minutes lost", "--lower-is-better", "--apply")[1]
    assert "Understood: less of it is better." in said and "One sign ranks the ways" in said
    said = bread("override", SID, "--implementation", "tuesday-market", "--why", "closer. Look again on 5 February 2990", "--by", "Ana", "--apply")[1]
    assert "Understood" not in said and "--look YYYY-MM-DD" in said and held(bread, "look") is None      # a day in a reason is only words
    said = bread("override", SID, "--implementation", "tuesday-market", "--why", "closer", "--look", "2990-02-05", "--by", "Ana", "--apply")[1]
    assert "on 5 February 2990 or later" in said and held(bread, "look") == "2990-02-05" and selected(bread) == "tuesday-market"
    assert "has come already" in understood.day_said_back(datetime.date.today() - datetime.timedelta(days=2))


def test_the_direction_is_turned_and_the_words_of_the_metric_stay(bread):  # noqa: F811
    said = bread("new", "metric", SID, "Minutes lost, all told", "--lower-is-better", "--apply")[1]
    turn = next(line.strip() for line in said.splitlines() if "-is-better --apply" in line)
    code, said = bread(*shlex.split(turn)[1:])
    assert code == 0 and "Minutes lost, all told (higher is better)" in said and "more of it is better" in said, said
    assert "Minutes lost, all told (higher is better)" in (bread.root / "esoi" / "metrics.csv").read_text(encoding="utf-8")


def test_which_way_is_better_is_asked_once_whatever_the_words_say(bread):  # noqa: F811
    measured(bread, "Share of singers who sing without the sheet, more is better", "")
    code, said = bread("attest", SID, "Tuesday market", "--result", "8/10")
    assert code == 0 and "No result is noted yet" in said and re.search(r"1 More of it is better:\n  esoi attest find-buyers tuesday-market --result 8/10 --on \S+ --higher-is-better", said) and "2 Less of it is better:" in said
    bread("attest", SID, "Tuesday market", "--result", "8/10", "--higher-is-better")
    assert "Noted tuesday-market: 7/10" in bread("attest", SID, "Tuesday market", "--result", "7/10")[1]
    assert "--higher-is-better" in (Path(__file__).parents[3] / "docs" / "reference" / "attest.md").read_text(encoding="utf-8")


def test_two_ways_of_counting_are_shown_and_not_averaged(shop):
    shop("attest", SID, "Tuesday market", "--result", "3/10", "--each-separate")
    said = shop("attest", SID, "Tuesday market", "--result", "7/10")[1]
    assert "33.6%" not in said and "not averaged, because they are counted in two ways (2 results): 3/10 as separate answers, 7/10 as one try" in said
