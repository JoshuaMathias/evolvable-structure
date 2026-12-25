"""A limit that somebody wrote in words is said to be unchecked, wherever it was written, until it stands as a number; the command that is shown makes it one."""
from __future__ import annotations

import shlex

import pytest

from esoi import __main__ as cli
from esoi.optimization.leaderboard import limits_in_words

ID = "keep-orders"
SAID = "No more than 1 in 10 orders lost"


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
    for way in ("Paper book", "Shared phone"):
        run("new", "implementation", ID, way, "--apply")
    return run


def with_metric(shop, words="Share of orders that arrive"):
    shop("new", "metric", ID, words, "--apply")


def in_the_metric(shop):
    with_metric(shop, f"Share of orders that arrive. {SAID}")


def in_a_reason(shop):
    with_metric(shop)
    shop("override", ID, "--implementation", "Paper book", "--why", f"it is free. {SAID}, or we stop", "--by", "Lena", "--apply")


def in_a_milestone(shop):
    with_metric(shop)
    shop("specs", "set", ID, "milestones", "first-month [target=2099-01-01]", "--by", "person")
    shop("specs", "set", ID, "milestones_sentence", '{"first-month": "%s"}' % SAID, "--by", "person")


def in_an_answer(shop):
    with_metric(shop)
    shop("knowledge", "add", "--solution", ID, "--claim", f"What must not happen to anyone: {SAID.lower()} is the line", "--source", "person:Lena", "--apply")


def in_something_known(shop):
    with_metric(shop)
    shop("knowledge", "add", "--solution", ID, "--claim", f"The owner wants {SAID.lower()}", "--source", "person:Lena", "--apply")


@pytest.mark.parametrize("write", [in_the_metric, in_a_reason, in_a_milestone, in_an_answer, in_something_known], ids=lambda way: way.__name__)
def test_a_limit_in_words_is_said_to_be_unchecked_until_its_command_is_run(shop, write):
    write(shop)
    noted = shop("attest", ID, "Paper book", "--result", "48/60", "--reason", "twelve lost", "--higher-is-better", "--by", "Lena")
    for said in (noted, shop("select", "--promote", ID), shop("leaderboard")):
        assert "Not checked yet: “" in said and "1 in 10" in said and "at least 90% have to go well" in said, said
    command = next(line.strip() for line in said.splitlines() if "min-pass-rate=" in line)
    shop(*shlex.split(command)[1:])
    said = shop("select", "--promote", ID)
    assert "Not checked yet" not in said and "below its floor of 90%" in said


def test_a_limit_on_an_amount_is_given_in_the_unit_of_the_results(shop):
    with_metric(shop, "Minutes until the order is found")
    shop("override", ID, "--implementation", "Paper book", "--why", "at most 5 minutes, else we stop", "--by", "Lena", "--apply")
    said = shop("attest", ID, "Paper book", "--result", "7", "--lower-is-better", "--reason", "slow", "--by", "Lena")
    assert "“at most 5 minutes”" in said and "[limit=5]" in said


def test_no_limit_no_remark(shop):
    with_metric(shop)
    shop("override", ID, "--implementation", "Paper book", "--why", "it is free and we have 3 of them since 2020", "--by", "Lena", "--apply")
    assert "Not checked" not in shop("attest", ID, "Paper book", "--result", "48/60", "--reason", "fine", "--by", "Lena")


@pytest.mark.parametrize("said, share", [
    ("no more than 1 in 10", 0.9), ("fewer than 1 in 10 bookings gone wrong", 0.9), ("at most 5% late", 0.95), ("more than one in ten lost, then we stop", 0.9), ("at least 8 out of 10 come back", 0.8),
    ("at least 80 percent", 0.8), ("less than half", 0.5), ("no fewer than 9 of 10", 0.9), ("fewer than 8 in 10 come, then we stop", 0.8), ("under a tenth fail", 0.9)])
def test_the_share_that_has_to_go_well_is_worked_out_from_the_words(said, share):
    found = next(limits_in_words.limits(said))
    assert found.share and found.went_well() == pytest.approx(share)


@pytest.mark.parametrize("said", ["We have 3 in 10 shops", "over the hill", "more than enough", "at least it works", "under 0 of 0", "Look again on 2027-01-25"])
def test_other_numbers_are_no_limit(said):
    assert not list(limits_in_words.limits(said))
