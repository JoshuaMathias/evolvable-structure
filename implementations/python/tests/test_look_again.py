"""A day somebody set to look again speaks once it has come, in `esoi next` and in `esoi check`, whichever way it was entered, until it is answered."""
from __future__ import annotations

import datetime
import json
import shlex

import pytest

from esoi import __main__ as cli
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


def in_words(day):
    return f"{day.day} {day:%B %Y}"


def target(shop, day):
    shop("next", "--target", f"{ID}#first-month", day.isoformat())


def decision(shop, day):
    shop("override", ID, "--implementation", "Paper book", "--why", f"it is free. Look again on {day:%A} {in_words(day)}: fewer than 1 in 10 lost", "--by", "Lena", "--apply")
    in_the_past(shop)


def answer(shop, day):
    shop("knowledge", "add", "--solution", ID, "--claim", f"How often it can be tried: {day.isoformat()}", "--source", "person:Lena", "--apply")


def known(shop, day):
    shop("knowledge", "add", "--solution", ID, "--claim", f"Nobody books by mail. To be reviewed {day.isoformat()}", "--source", "person:Lena", "--apply")
    in_the_past(shop)


def expiring(shop, day):
    shop("knowledge", "add", "--solution", ID, "--claim", "Nobody books by mail", "--source", "person:Lena", "--expiration", day.isoformat(), "--apply")


def experiment(shop, day):
    (shop.root / "esoi" / "experiments.csv").write_text("experiment_id,name,intent_id,research_question,status,starts_on,reevaluate_time\n"
                                                        f"exp-book,Book first,bakery,Is less lost?,running,{(day - 9 * DAY).isoformat()},{day.isoformat()}\n")


WAYS = [target, decision, answer, known, expiring, experiment]


@pytest.mark.parametrize("enter", WAYS, ids=lambda way: way.__name__)
@pytest.mark.parametrize("day", [TODAY - 5 * DAY, TODAY], ids=["past", "today"])
def test_a_day_that_has_come_is_said_by_next_and_by_check(shop, enter, day):
    enter(shop, day)
    failing = 1 if enter is expiring and day < TODAY else 0      # S61: something known past its date is a problem already
    for said in (shop("next"), shop("check", code=failing)):
        assert day.isoformat() in said, said
        assert said.count(day.isoformat()) <= 3


@pytest.mark.parametrize("enter", WAYS, ids=lambda way: way.__name__)
def test_a_day_to_come_says_nothing_yet(shop, enter):
    enter(shop, TODAY + 9 * DAY)
    assert "has come" not in shop("next") + shop("check") and "looked at again" not in shop("next")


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


@pytest.mark.parametrize("said, day", [
    ("Look again Monday 25 January 2027: keep it", "2027-01-25"), ("look again on 2027-01-25", "2027-01-25"), ("Review January 25, 2027", "2027-01-25"), ("we look on 1 March 2027", "2027-03-01"),
    ("revisit this on the 3rd of May 2027", "2027-05-03"), ("Opened on 2027-01-25", None), ("Look again in spring", None), ("Look again on 2027-13-45", None),
    ("Look at the list. It began on 2027-01-25", None),
    ("Don't look again on 25 January 2027", None), ("Look again on 12.4.2027", None), ("Look again on 25.1.2027", "2027-01-25"), ("If it rains, we look on another day, not on 1 March 2027", None)])
def test_a_day_to_look_again_is_read_from_words_and_no_other_date_is(said, day):
    found = look_again.day_to_look(said)
    assert (found.isoformat() if found else None) == day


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
    assert "has come" not in said and f"Look on {(TODAY + DAY).isoformat()}" in said and "in turn" not in said, said


def test_the_offered_command_keeps_a_new_reason_and_the_next_day_and_ends_the_reminder(shop):
    decision(shop, TODAY - DAY)
    assert "has come" in shop("next")
    keeps = next(line.strip() for line in shop("next").splitlines() if "WHY IT STAYS" in line)
    said = shop(*shlex.split(keeps.replace("WHY IT STAYS", "nobody lost one").replace("THE NEXT DAY", in_words(TODAY + 9 * DAY)).replace("--by NAME", "--by Lena"))[1:])
    assert "stays on paper-book" in said and "reminds you on" in said and "nothing to change" not in said
    assert "nobody lost one" in (shop.root / "esoi" / "solutions.csv").read_text(encoding="utf-8") and "has come" not in shop("next") + shop("check")
    assert "nothing to change" in shop("override", ID, "--implementation", "paper-book", "--why", f"nobody lost one. Look again on {in_words(TODAY + 9 * DAY)}", "--by", "Lena", "--apply")


@pytest.mark.parametrize("why, says", [("free. Look again on 12.4.2990", ["1 On 12 April 2990", "2 On 4 December 2990"]), ("free. Look again on 2 January 2020", ["has come already, so nothing reminds you"]),
                                       ("free until 2 May 2990", ["No day to look again is set", "1 On 2 May 2990"]), ("free. Look again in spring", ["No day to look again is set"])])
def test_a_day_that_will_not_remind_is_said_when_it_is_written(shop, why, says):
    said = shop("override", ID, "--implementation", "paper-book", "--why", why, "--by", "Lena", "--apply")
    assert all(one in said for one in says) and "reminds you on" not in said, said
