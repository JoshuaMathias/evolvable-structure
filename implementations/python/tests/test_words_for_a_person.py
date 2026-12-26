"""What a person at a terminal reads after the nine commands of the page about working by hand: plain words, and nothing about files, ids or whose words they are."""
import re
import shlex
from pathlib import Path

import pytest

from test_answer_in_place import at_a_terminal, words
from test_noted_by_hand import bread  # noqa: F401

PAGE = Path(__file__).parents[3] / "docs" / "how-to" / "apply-by-hand.md"
NOT_THEIRS = re.compile(r"\.csv|\.toml|\.md\b|metric-find-buyers|find-buyers:|counts? as the AI|owner's|top intent|alternative|cases? file|selected|\bimplementation\b(?! find-buyers| \"THE WAY)")


def nine():
    block = next(b for b in re.findall(r"```bash\n(.*?)```", PAGE.read_text(encoding="utf-8"), re.DOTALL) if "sell-bread" in b)
    return [shlex.split(line)[1:] for line in block.strip().splitlines()]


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
        sentences = "\n".join(line for line in said.splitlines() if not line.startswith("  esoi "))
        assert not NOT_THEIRS.search(sentences), (one, sentences)
        assert "YOUR ANSWER" not in sentences and len(said.splitlines()) <= 24, said
    assert "Next, a second way, to compare it with:" in out[3] and "Next, how you will tell that it works:" in out[4] and "Next, what to do now:\n  esoi next" in out[5]
    assert "Ask ten customers" in out[8] and "3 of 10" in out[8] and 'esoi override find-buyers --implementation "THE WAY"' in out[8]


def test_the_choice_it_asks_for_can_be_made_in_their_words(shown):
    folder, _ = shown
    code, said = at_a_terminal(folder, "override", "find-buyers", "--implementation", "Tuesday market", "--why", "closer. Look again on 5 February 2990", "--by", "Ana", "--apply")
    said = words(said)
    assert code == 0 and "Wrote your choice: Tuesday market. Why: closer" in said and "reminds you on 5 February 2990" in " ".join(said.split()) and "--lift" in said and ".csv" not in said


def test_an_ai_and_a_pipe_still_get_the_files(bread):  # noqa: F811
    assert "solutions.csv" in bread("new", "solution", "bake", "Bake it", "--apply")[1]
    assert "find-buyers:flyers" in bread("new", "implementation", "find-buyers", "Flyers", "--apply")[1]


def test_a_result_told_in_words_is_said_back_with_how_to_take_it_back(tmp_path):
    for one in (*nine()[:3], ("new", "implementation", "find-buyers", "Flyers", "--apply"), ("new", "implementation", "find-buyers", "Tuesday market", "--apply"), ("new", "metric", "find-buyers", "Whether somebody buys", "--apply")):
        assert at_a_terminal(tmp_path, *one)[0] == 0
    at_a_terminal(tmp_path, "next", typed=("skip", "skip", "2999-01-01"))
    code, said = at_a_terminal(tmp_path, "next", typed=("2", "no problem, two people bought", "it worked, two people bought"))
    assert code == 0 and words(said).count("I didn't understand that") == 1
    assert "It worked: two people bought\n  To take this note back:\n    esoi attest find-buyers --undo\n" in words(said), words(said)
