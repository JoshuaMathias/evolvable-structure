"""What a person at a terminal reads after nine commands that keep a comparison by hand: plain words, and nothing about files, ids or whose words they are."""
import re
import shlex

import pytest

from test_answer_in_place import at_a_terminal, words
from test_noted_by_hand import bread  # noqa: F401

NINE = """esoi init
esoi intent add sell-bread --vision "Neighbours buy my bread every week" --apply
esoi new solution find-buyers "Find people who buy bread" --apply
esoi new implementation find-buyers "Ask ten customers" --apply
esoi new implementation find-buyers "Tuesday market" --apply
esoi new metric find-buyers "Share of people asked who buy" --higher-is-better --apply
esoi attest find-buyers "Tuesday market" --result 8/10 --each-separate --reason "eight of ten who stopped bought"
esoi attest find-buyers "Ask ten customers" --result 3/10 --each-separate --reason "three of ten said yes"
esoi select --promote find-buyers"""
NOT_THEIRS = re.compile(r"\.csv|\.toml|\.md\b|metric-find-buyers|find-buyers:|counts? as the AI|owner's|top intent|alternative|cases? file|selected|\bimplementation\b(?! find-buyers| \"THE WAY)")


def nine():
    return [shlex.split(line)[1:] for line in NINE.splitlines()]


@pytest.fixture(scope="module")
def shown(tmp_path_factory):
    folder = tmp_path_factory.mktemp("bread")
    out = []
    for one in nine():
        code, said = at_a_terminal(folder, *one)
        assert code == 0, said
        out.append(words(said))
    return folder, out


def test_nine_commands_speak_plainly(shown):
    folder, out = shown
    assert len(out) == 9
    for one, said in zip(nine(), out):
        sentences = "\n".join(line for line in said.splitlines() if not line.startswith(("  esoi ", "  https://")))
        assert not NOT_THEIRS.search(sentences), (one, sentences)
        assert "YOUR ANSWER" not in sentences and len(said.splitlines()) <= 24, said
    assert "Next, a second way, to compare it with:" in out[3] and "Next, how you will tell that it works:" in out[4] and "Next, what to do now:\n  esoi next" in out[5]
    assert "Ask ten customers" in out[8] and "3 of 10" in out[8] and 'esoi override find-buyers --implementation "THE WAY"' in out[8]


def test_the_choice_it_asks_for_can_be_made_in_their_words(shown):
    folder, _ = shown
    code, said = at_a_terminal(folder, "override", "find-buyers", "--implementation", "Tuesday market", "--why", "closer", "--look", "2990-02-05", "--by", "Ana", "--apply")
    said = words(said)
    assert code == 0 and "Wrote your choice: Tuesday market. Why: closer" in said and "on 5 February 2990 or later, it begins with this" in " ".join(said.split()) and "--lift" in said and ".csv" not in said


def test_an_ai_and_a_pipe_still_get_the_files(bread):  # noqa: F811
    assert "solutions.csv" in bread("new", "solution", "bake", "Bake it", "--apply")[1]
    assert "find-buyers:flyers" in bread("new", "implementation", "find-buyers", "Flyers", "--apply")[1]


def test_a_result_told_in_words_is_said_back_with_how_to_take_it_back(tmp_path):
    for one in (*nine()[:3], ("new", "implementation", "find-buyers", "Flyers", "--apply"), ("new", "implementation", "find-buyers", "Tuesday market", "--apply"), ("new", "metric", "find-buyers", "Whether somebody buys", "--apply")):
        assert at_a_terminal(tmp_path, *one)[0] == 0
    at_a_terminal(tmp_path, "next", typed=("skip", "skip", "2999-01-01"))
    code, said = at_a_terminal(tmp_path, "next", typed=("2", "no problem, two people bought", "1"))
    assert code == 0 and "You said of “Tuesday market”: “no problem, two people bought”. Which of these is it?" in " ".join(words(said).split())
    assert "✓ How it went         It went well\n  To take this note back:\n    esoi attest find-buyers --undo\n" in words(said), words(said)


def ready(folder, metric, better):
    for one in (*nine()[:5], ("new", "metric", "find-buyers", metric, better, "--apply")):
        assert at_a_terminal(folder, *one)[0] == 0
    at_a_terminal(folder, "next", typed=("skip", "skip", "every day"))


@pytest.mark.parametrize("said, picked, result", [("it worked badly, one cried", "2", "fail"), ("yes and no", "3", "in-between"), ("it worked, but two left", "4", "45")])
def test_what_is_not_plain_is_kept_and_its_meaning_is_picked_by_number(tmp_path, said, picked, result):
    ready(tmp_path, "Whether somebody buys", "--higher-is-better")
    code, shown = at_a_terminal(tmp_path, "next", typed=("1", said, picked, *(["45"] if picked == "4" else [])))
    log = next(tmp_path.rglob("results.csv")).read_text(encoding="utf-8")
    assert code == 0 and said in log and f",{result}," in log and ",pass," not in log, words(shown)


def test_where_the_metric_counts_the_number_is_asked_for(tmp_path):
    ready(tmp_path, "Minutes until they sleep", "--lower-is-better")
    code, shown = at_a_terminal(tmp_path, "next", typed=("1", "it worked, 45 minutes", "4", "45"))
    assert code == 0 and "What was the number?" in words(shown) and "It was 45" not in words(shown) and "it worked, 45 minutes" in (tmp_path / "evaluation" / "components" / "results.csv").read_text(encoding="utf-8")


def test_an_answer_to_how_often_that_is_not_read_is_picked_by_number(tmp_path):
    for one in (*nine()[:5], ("new", "metric", "find-buyers", "Whether somebody buys", "--apply")):
        assert at_a_terminal(tmp_path, *one)[0] == 0
    shown = words(at_a_terminal(tmp_path, "next", typed=("skip", "skip", "in two weeks", "9", "7"))[1])
    assert "You said: “in two weeks”" in shown and "Type a number from 1 to 7" in shown and "✓ How often           Only one time\n" in shown and "Understood: it is done one time" in shown, shown
