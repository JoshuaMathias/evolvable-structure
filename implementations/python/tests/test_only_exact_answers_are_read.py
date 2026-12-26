"""ESOI has no model: it takes a yes, a no, one of a list, a day as YYYY-MM-DD, a number or a line's number, and keeps every other answer as words without working anything out of it."""
import pytest

from esoi.optimization.leaderboard import closed_answers
from esoi.optimization.leaderboard.noted_by_hand import NUMBER, SHARE, read_result

LIST = ["Drip bottles", "Ask a neighbour to water", "Give them away"]
EXACT = [("often", "Every week", "every week"), ("often", "once", "once"), ("often", "twice a week.", "twice a week"), ("look", "2027-02-05", "2027-02-05"), ("alike", "Yes.", "yes"), ("alike", "no", "no"),
         ("harm", "I don’t know", "unknown"), ("never", "nothing", "none"), ("never", "more than 10 hours a week", "named"), ("often", "skip", "skipped"), ("went", "It didn’t work.", "fail"), ("went", "8/10", "8/10"), ("went", "45", "45")]
WORDS = [("often", "only when it rains"), ("often", "every day until 5 February 2027"), ("often", "twice"), ("look", "5 February 2027"), ("look", "2027-02-31"), ("alike", "yes, except on Monday"), ("alike", "the same people"),
         ("harm", "nobody, except my son"), ("harm", "nobody"), ("separate", "each one noted it"), ("went", "it worked, 45 minutes"), ("went", "34 min"), ("went", "nobody came")]


@pytest.mark.parametrize("key, said, meaning", EXACT)
def test_an_exact_answer_is_read(key, said, meaning):
    assert closed_answers.read(key, said).meaning == meaning


@pytest.mark.parametrize("key, said", WORDS)
def test_any_other_words_are_kept_and_nothing_is_worked_out(key, said):
    assert closed_answers.read(key, said) == closed_answers.Reading("", said)


@pytest.mark.parametrize("key", ["often", "alike", "separate", "harm"])
def test_everything_on_a_list_is_read_as_it_says_and_keeps_the_words(key):
    for one in closed_answers.choices(key):
        found = closed_answers.read(key, closed_answers.with_meaning(one.meaning, "as it comes"))
        assert found.meaning and found.words == "as it comes"


@pytest.mark.parametrize("said, meaning, why", [("2", "2", ""), ("1, 3", "1,3", ""), ("2, because I can start tonight", "2", "I can start tonight"), ("Drip bottles", "1", ""), ("don't know", "unknown", ""),
                                                ("4", "", ""), ("0", "", ""), ("2 glasses of water a day", "", ""), ("the cheap one", "", ""), ("1 or 2", "", ""), ("two", "", ""), ("not 1", "", "")])
def test_a_choice_is_a_number_or_an_options_own_words(said, meaning, why):
    assert closed_answers.pick(said, LIST) == closed_answers.Picked(meaning, why)


def test_a_result_is_a_number_a_share_or_one_of_three_words():
    assert read_result("45").kind != SHARE and read_result("8/10").kind == SHARE and read_result("€900").kind == NUMBER
    assert closed_answers.how_it_went("2").meaning == "fail" and closed_answers.how_it_went("4").meaning == "counted" and closed_answers.how_it_went("it was ok, 10 min late").meaning == ""


def test_which_way_is_better_stands_only_in_its_own_mark():
    assert closed_answers.better("Minutes lost (lower is better)") == "lower" and closed_answers.without_better("Minutes lost (lower is better)") == "Minutes lost"
    assert not any(closed_answers.better(words) for words in ("Minutes lost, fewer is better", "Orders lost each week", "Lower is better", "Share of people who fell"))
