"""A day somebody set to look again speaks once it has come, in `esoi next` and in `esoi check`, whichever way it was entered, until it is answered."""
from __future__ import annotations

import datetime
import json
import shlex

import pytest

from esoi import __main__ as cli
from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry.tables import read_csv, write_csv
from esoi.understanding.solution_consideration import look_again

DAY = datetime.timedelta(days=1)
TODAY = datetime.date.today()
ID = "keep-orders"


@pytest.fixture
def shop(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(*args, code=0):
        capsys.readouterr()
        assert cli.main(list(args)) == code, capsys.readouterr()
        said = capsys.readouterr()
        return said.out + said.err
    run("init")
    run("intent", "add", "bakery", "--vision", "Neighbours buy my bread", "--apply")
    run("new", "solution", ID, "Keep the orders", "--apply")
    for way in ("Paper book", "A shared phone"):
        run("new", "implementation", ID, way, "--apply")
    run("specs", "set", ID, "milestones", "first-month [target=2099-01-01]", "--by", "person")
    run("specs", "set", ID, "milestones_sentence", '{"first-month": "Nothing was lost for a month"}', "--by", "person")
    run.root = tmp_path
    return run


def in_the_past(shop, days=30):
    """What was written down is moved back, as if it had been written a month ago."""
    path = shop.root / "esoi" / "knowledge.csv"
    held = read_csv(path)
    write_csv(path, list(held[0]), [dict(row, recorded=(TODAY - days * DAY).isoformat()) for row in held])


def target(shop, day):
    shop("next", "--target", f"{ID}#first-month", day.isoformat())


def decision(shop, day):
    shop("override", ID, "--implementation", "Paper book", "--why", "it is free", "--look", day.isoformat(), "--by", "Lena", "--apply")
    in_the_past(shop)


def answer(shop, day):
    shop("knowledge", "add", "--solution", ID, "--claim", f"The day to look: {day.isoformat()}", "--source", "person:Lena", "--apply")


def expiring(shop, day):
    shop("knowledge", "add", "--solution", ID, "--claim", "Nobody books by mail", "--source", "person:Lena", "--expiration", day.isoformat(), "--apply")


def experiment(shop, day):
    (shop.root / "esoi" / "experiments.csv").write_text("experiment_id,name,intent_id,research_question,status,starts_on,reevaluate_time\n"
                                                        f"exp-book,Book first,bakery,Is less lost?,running,{(day - 9 * DAY).isoformat()},{day.isoformat()}\n")


WAYS = [target, decision, answer, expiring, experiment]


@pytest.mark.parametrize("enter", WAYS, ids=lambda way: way.__name__)
@pytest.mark.parametrize("day", [TODAY - 5 * DAY, TODAY], ids=["past", "today"])
def test_a_day_that_has_come_is_said_by_next_and_by_check(shop, enter, day):
    enter(shop, day)
    failing = 1 if enter is expiring and day < TODAY else 0      # S61: something known past its date is a problem already
    for said in (shop("next"), shop("check", code=failing)):
        assert day.isoformat() in said, said
        assert said.count(day.isoformat()) <= 3


def test_a_day_in_the_words_of_a_reason_sets_nothing(shop):
    shop("override", ID, "--implementation", "Paper book", "--why", f"it is free. Look again on {TODAY.isoformat()}", "--by", "Lena", "--apply")
    in_the_past(shop)
    assert "has come" not in shop("next") + shop("check")


@pytest.mark.parametrize("enter", WAYS, ids=lambda way: way.__name__)
def test_a_day_to_come_says_nothing_yet(shop, enter):
    enter(shop, TODAY + 9 * DAY)
    assert "has come" not in shop("next") + shop("check")


def test_each_command_answers_the_day(shop):
    target(shop, TODAY - DAY)
    data = json.loads(shop("next", "--json"))["look_again"]
    assert [one["id"] for one in data] == [f"{ID}#first-month"]
    met, later = data[0]["commands"]
    shop(*later.replace("ANOTHER-DAY", (TODAY + DAY).isoformat()).split()[1:])
    assert "has come" not in shop("next")
    target(shop, TODAY - DAY)
    shop(*met.split()[1:])
    assert "has come" not in shop("next") + shop("check")
    decision(shop, TODAY - DAY)
    assert "The decision was" in shop("next")
    shop("override", ID, "--implementation", "A shared phone", "--why", "quicker", "--by", "Lena", "--apply")
    assert "has come" not in shop("next") + shop("check")


def test_one_solution_is_told_only_of_its_own_days(shop):
    shop("new", "solution", "sell-flowers", "Sell flowers", "--apply")
    target(shop, TODAY - DAY)
    assert "has come" in shop("next", ID) and "has come" not in shop("next", "sell-flowers")


def test_at_a_terminal_the_day_is_shown_once_before_the_first_question(shop):
    pytest.importorskip("pty")
    from test_answer_in_place import at_a_terminal, words
    decision(shop, TODAY - DAY)
    said = words(at_a_terminal(shop.root, "next", typed=("",))[1])
    assert said.count("has come") == 1 and "Traceback" not in said


def test_a_day_that_has_come_offers_the_other_way_beside_staying(shop):
    decision(shop, TODAY - DAY)
    said = shop("next")
    assert "WHY IT STAYS" in said and "WHY IT CHANGES" in said
    kept, other = (next(line.split("--implementation ")[1].split()[0] for line in said.splitlines() if words in line) for words in ("WHY IT STAYS", "WHY IT CHANGES"))
    assert kept != other


def test_the_day_to_look_is_said_first_also_when_nothing_was_noted(shop):
    shop("new", "metric", ID, "Orders lost each week", "--lower-is-better", "--apply")
    for asked, answer in (("Who it is for and who decides", "me"), ("What must not happen to anyone", "nothing"), ("How often it can be tried", TODAY.isoformat())):
        shop("knowledge", "add", "--solution", ID, "--claim", f"{asked}: {answer}", "--source", "person: me", "--apply")
    said = shop("next")
    assert said.count("has come") == 1 and "nothing is noted yet" in said and "Look on" not in said and "Nothing more to write" not in said, said
    shop("knowledge", "add", "--solution", ID, "--claim", f"How often it can be tried: {(TODAY + DAY).isoformat()}", "--source", "person: me", "--apply")
    said = shop("next")
    assert "has come" not in said and f"Look on {(TODAY + DAY).isoformat()}" in said, said


def test_the_offered_command_keeps_a_new_reason_and_the_next_day_and_answers_the_old_one(shop):
    decision(shop, TODAY - DAY)
    said = shop("next")
    assert "has come" in said and said.index("esoi attest") < said.index("WHY IT STAYS")      # nothing is noted, so how it went comes first
    keeps = next(line.strip() for line in said.splitlines() if "WHY IT STAYS" in line)
    said = shop(*shlex.split(keeps.replace("WHY IT STAYS", "nobody lost one").replace("YYYY-MM-DD", (TODAY + 9 * DAY).isoformat()).replace("--by NAME", "--by Lena"))[1:])
    assert "stays on paper-book" in said and "set an alarm on your phone" in said and "nothing to change" not in said
    assert "nobody lost one" in (shop.root / "esoi" / "solutions.csv").read_text(encoding="utf-8") and "has come" not in shop("next") + shop("check")


def test_deciding_closes_the_day_that_was_set_before(shop):
    answer(shop, TODAY + DAY)
    said = shop("override", ID, "--implementation", "Paper book", "--why", "it is free", "--by", "Lena", "--apply")
    assert f"The day that was set before, {(TODAY + DAY).isoformat()}, is closed" in said and look_again.passed(config_module.load(shop.root), on=TODAY + 5 * DAY) == []
    assert "take a day as YYYY-MM-DD" not in said and "--look YYYY-MM-DD" in said
    shop("override", ID, "--implementation", "Paper book", "--why", "it is free", "--look", "in spring", "--by", "Lena", "--apply", code=2)
