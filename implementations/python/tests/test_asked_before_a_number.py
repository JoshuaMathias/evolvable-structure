"""No chance figure and no proposal from results noted by hand before four things are known: separate events, the same conditions, sizes that can be compared, and whether what must not happen did."""
import re
import shlex

import pytest

from esoi.optimization.leaderboard import noted_by_hand, noted_standing
from esoi.structure.intent_registry import config as config_module
from test_noted_by_hand import bread, note  # noqa: F401  (the fixture)

FIGURE = re.compile(r"in 100|rarely|proposed: ")
MARKET, ASKING = "tuesday-market", "ask-ten-customers"


def look(project):
    return project("select", "--promote", "find-buyers")[1]


def asks(project):
    return noted_standing.comparison(config_module.load(project.root), "find-buyers").verdict.asks


def answer(project, said):
    open_ = asks(project)
    assert open_.command in project("next", "find-buyers")[1], "the next step asks what the figure waits for"
    code, out = project(*shlex.split(open_.command.replace("YOUR ANSWER", said))[1:])
    assert code == 0, out


@pytest.fixture
def shop(bread):  # noqa: F811
    assert bread("new", "metric", "find-buyers", "Share of loaves sold", "--apply")[0] == 0
    for words in ("Who it is for: us", "How often can it be tried: every day"):
        assert bread("knowledge", "add", "--solution", "find-buyers", "--claim", words, "--source", "person: me", "--apply")[0] == 0
    return bread


def tried(project, *more, reasons=True, first="9/10", second="2/10"):
    """Five results of each way, each its own day's."""
    for n in range(5):
        for way, result in ((MARKET, first), (ASKING, second)):
            note(project, way, result, *(["--reason", f"day {n}"] if reasons else []), *more)


def harm(shop):
    shop("knowledge", "add", "--solution", "find-buyers", "--claim", "What must not happen: a child is burnt", "--source", "person: me", "--apply")
    tried(shop, "--where", "the square")


def repeated(shop):
    shop("knowledge", "add", "--solution", "find-buyers", "--claim", "What must not happen to anyone: skip", "--source", "person: me", "--apply")
    tried(shop, "--where", "the square", reasons=False)


def conditions(shop):
    shop("knowledge", "add", "--solution", "find-buyers", "--claim", "what mustn't happen? skip", "--source", "person: me", "--apply")
    tried(shop)


@pytest.mark.parametrize("unknown,words,good", [(harm, "a child is burnt", "no"), (repeated, "separate event", "yes"), (conditions, "same conditions", "yes, the same week")])
def test_a_figure_waits_for_what_is_not_known_and_follows_once_it_is_answered(shop, unknown, words, good):
    unknown(shop)
    before = look(shop)
    assert not FIGURE.search(before) and words in before and asks(shop) and "nothing is proposed" in before
    for _ in range(2):      # one answer for each way, where it is about one way's results
        if asks(shop):
            answer(shop, good)
    after = look(shop)
    assert "rarely" in after and f"proposed: {MARKET}" in after and "knowledge add" not in after, after


@pytest.mark.parametrize("unknown,bad,says", [(harm, "yes, on Friday", "Say with which result"), (repeated, "no, it was one day", "with so few results"), (conditions, "no, the market was in the rain", "in the rain")])
def test_the_other_answer_gives_no_figure_either(shop, unknown, bad, says):
    unknown(shop)
    for _ in range(2):
        if asks(shop):
            answer(shop, bad)
    assert not FIGURE.search(look(shop)) and says in look(shop)


def test_each_result_can_say_that_nothing_happened_and_a_new_one_that_does_not_is_asked_about(shop):
    harm(shop)
    for _ in range(2):
        answer(shop, "no")
    assert asks(shop) is None
    note(shop, MARKET, "8/10", "--reason", "day 6", "--where", "the square", "--crossed", "nothing")
    assert asks(shop) is None and "crossed a line" not in look(shop)
    note(shop, MARKET, "8/10", "--reason", "day 7", "--where", "the square")
    assert "1 result of it doesn't say" in asks(shop).question


@pytest.mark.parametrize("first,second,more", [("1/1", "100/1000", []), ("10/10", "2/30", []), ("9/10", "8/10", ["--each-separate"])])
def test_shares_of_very_different_sizes_give_no_figure(shop, first, second, more):
    conditions(shop)
    note(shop, MARKET, first, "--reason", "one more")
    said = note(shop, MARKET, second, "--reason", "and another", *more)
    assert "--each-separate" in asks(shop).command and not FIGURE.search(look(shop))
    if first == "1/1":
        assert "all together it is" in said


def test_the_average_of_unequal_shares_says_what_all_of_them_give(shop):
    note(shop, MARKET, "1/1")
    assert "all together it is 10.1% (101 of 1,001)" in note(shop, MARKET, "100/1000")


def test_a_total_is_compared_with_the_same_ways_last_one_only(shop):
    note(shop, MARKET, "40/100")
    assert "the total changed" not in note(shop, ASKING, "9/10") and "the total changed" in note(shop, MARKET, "9/10")


def test_a_floor_says_why_it_counts_each_case(shop):
    assert shop("specs", "set", "metric-find-buyers", "cascading_conditionals", "by-hand [min-pass-rate=0.6]", "--by", "person")[0] == 0
    said = note(shop, MARKET, "3/4")
    assert "1 time in 4" in said and "each of them counts here" in said and "3/4 is one try" in said


def test_nothing_noted_and_nothing_chosen_is_said_as_it_is(shop):
    said = look(shop)
    assert "Nothing is noted or measured yet for find-buyers, and nothing is chosen" in said and f"esoi attest find-buyers {'ask-ten-customers'} --result" in said
    code, said = shop("select", "--promote", "find-byers")
    assert code == 2 and "find-buyers" in said


@pytest.mark.parametrize("claim,key,said", [
    ("What must not happen to anyone: a patient waits", "never", "a patient waits"), ("What must not happen: a patient waits.", "never", "a patient waits"), ("must never happen: harm", "never", "harm"),
    ("What must not happen to anyone, however well it goes otherwise? Nobody is hurt", "never", "Nobody is hurt"), ("How often can you try it? Twice a week", "often", "Twice a week"),
    ("How often: daily", "often", "daily"), ("Who is it for: my son", "who", "my son"), ("Who decides: Ana", "who", "Ana"), ("Bread is best warm: ask Ana", "", ""), ("Nothing here answers anything", "", "")])
def test_an_answer_is_known_by_what_it_answers_and_not_by_its_exact_opening(claim, key, said):
    found = noted_by_hand.question_of(claim)
    assert (found[0], found[2]) == (key, said)


@pytest.mark.parametrize("said, yes", [("yes", True), ("Yes, the same kind of people", True), ("they were", True), ("each week was different", False), ("yes, but the second week had exams", False), ("all on other days", False),
                                       ("I can't say", False), ("not known", False), ("maybe", False), ("it wasn't", False)])
def test_an_answer_that_only_begins_like_a_yes_is_none(said, yes):
    from esoi.optimization.leaderboard.asked_before_a_number import is_yes
    assert is_yes(said) == yes


@pytest.mark.parametrize("said, no", [("no", True), ("No, never", True), ("nothing happened", True), ("nobody lost sleep", True), ("not once", True), ("not known", False), ("nobody checked", False), ("I didn't look", False),
                                      ("didn't check", False), ("no, except on Monday", False), ("not often", False), ("no idea", False)])
def test_what_must_not_happen_is_ruled_out_only_by_a_plain_no(said, no):
    from esoi.optimization.leaderboard.asked_before_a_number import is_no
    assert is_no(said) == no
