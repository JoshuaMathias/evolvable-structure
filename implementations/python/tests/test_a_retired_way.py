"""A way that was retired is in use nowhere: it can't be retired while it is in use, and once it is, no choice, no new result and no comparison takes it, while what was noted stays, marked as retired."""
import datetime
import os
import re
import shlex
import subprocess
import sys

import pytest

from esoi.structure.intent_registry.tables import read_csv
from test_noted_by_hand import bread, measured, note  # noqa: F401  (the fixture)

WAY = "find-buyers:tuesday-market"


def solution(bread):  # noqa: F811
    return next(r for r in read_csv(bread.root / "esoi" / "solutions.csv") if r["solution_id"] == "find-buyers")


def choose(bread, way):  # noqa: F811
    return bread("override", "find-buyers", "--implementation", way, "--why", "near", "--by", "Ana", "--apply")


def test_the_way_in_use_is_not_retired_before_another_is_chosen(bread):  # noqa: F811
    assert choose(bread, "tuesday-market")[0] == 0
    for apply in ([], ["--apply"]):
        code, said = bread("retire", WAY, "--why", "it closed", *apply)
        assert code == 2 and "is the way in use" in said and "esoi override find-buyers --implementation ask-ten-customers" in said and 'selected ""' in said
    assert choose(bread, "ask-ten-customers")[0] == 0 and bread("retire", WAY, "--why", "it closed", "--apply")[0] == 0


def test_a_retired_way_is_taken_by_nothing_and_what_was_noted_stays(bread):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    note(bread, "Tuesday market", "3/4")
    assert bread("retire", WAY, "--why", "it closed", "--apply")[0] == 0
    offered = re.search(r"`esoi (rollback [^`]*)`", bread("attest", "find-buyers", "Tuesday market", "--result", "4/4", "--reason", "x")[1])[1]
    said = note(bread, "Ask ten customers", "1/4")
    assert "[retired]" in said and "is the only one left to choose" in said
    assert "proposed: tuesday-market" not in bread("select", "--promote", "find-buyers")[1] and "Tuesday market" not in bread("next", "find-buyers")[1]
    bread("check", "--write-docs")
    page = (bread.root / "esoi" / "README.md").read_text()
    assert "(`tuesday-market`, retired) | 75%" in page
    assert bread(*shlex.split(offered))[0] == 0 and "retired" not in bread("select", "find-buyers")[1] and note(bread, "Tuesday market", "4/4")


def test_a_change_of_mind_is_one_command_and_the_reason_before_stays_wherever_somebody_looks(bread):  # noqa: F811
    def choose_for(way, why):
        return bread("override", "find-buyers", "--implementation", way, "--why", why, "--by", "Ana", "--apply")
    assert bread("override", "find-buyers", "--implementation", "ask-ten-customers", "--why", "they know the bread", "--ruled-out", f"{WAY}: nobody comes when it rains", "--by", "Ana", "--apply")[0] == 0
    code, said = choose_for("Tuesday market", "a roof was built")
    assert code == 0 and "was ruled out" in said and "nobody comes when it rains" in said and "takes it up again" in said
    bread("check", "--write-docs")
    page, today = (bread.root / "esoi" / "README.md").read_text(), datetime.date.today().isoformat()
    for place, text in (("find", bread("find", "find buyers")[1]), ("page", page), ("why", bread("why", "find-buyers")[1]), ("why the way", bread("why", WAY)[1])):
        before = next(line for line in text.splitlines() if "Before that: " in line)
        assert "a roof was built" in text and "Ruled out: Tuesday" not in text, place
        assert f"Ask ten customers, because: they know the bread ({today} by Ana)" in before and f"Tuesday market was ruled out, because: nobody comes when it rains ({today})" in before, place
    assert bread("why", "find-buyers")[1].startswith("Decided: Tuesday market, because: a roof was built")
    held = {r["claim"].split(" @ ")[0]: r["status"] for r in read_csv(bread.root / "esoi" / "knowledge.csv")}
    assert held[f"retired implementation {WAY}: nobody comes when it rains"] == "superseded"
    assert choose_for("ask-ten-customers", "the roof leaks")[0] == 0      # as often as they like
    before = next(line for line in bread("why", "find-buyers")[1].splitlines() if "Before that: " in line)
    assert "a roof was built" in before


@pytest.mark.parametrize("name", [WAY, "tuesday-market", "Tuesday market"])
def test_a_way_is_the_same_by_its_id_its_key_and_its_words_and_an_unknown_one_is_never_made(bread, name):  # noqa: F811
    rows = read_csv(bread.root / "esoi" / "implementations.csv")
    for unknown in ("tuesday", "other:tuesday-market", "find-buyers:tuesday"):
        for command in (["override", "find-buyers", "--ruled-out", f"{unknown}: too cold", "--by", "Ana", "--apply"], ["override", "find-buyers", "--implementation", unknown, "--why", "near", "--by", "Ana", "--apply"],
                        ["attest", "find-buyers", unknown, "--result", "pass", "--reason", "x"]):
            code, said = bread(*command)
            assert code == 2 and "there: tuesday-market, ask-ten-customers" in said.replace("ask-ten-customers, tuesday-market", "tuesday-market, ask-ten-customers"), said
    assert read_csv(bread.root / "esoi" / "implementations.csv") == rows
    assert bread("override", "find-buyers", "--ruled-out", f"{name}: too cold", "--by", "Ana", "--apply")[0] == 0
    now = {r["implementation_id"]: r["archived"] for r in read_csv(bread.root / "esoi" / "implementations.csv")}
    assert set(now) == {r["implementation_id"] for r in rows} and "too cold" in now[WAY]


def test_a_retirement_is_taken_back_by_the_command_that_is_printed(bread):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    for ident in (WAY, "metric-find-buyers", "find-buyers"):
        bread("retire", ident, "--why", "it closed", "--apply")
        assert "is already retired" in bread("retire", ident)[1], ident
        assert "Would take up again" in bread("rollback", ident)[1]
        assert bread("rollback", ident, "--why", "it opened", "--by", "Ana", "--apply")[0] == 0
        assert "Would retire" in bread("retire", ident)[1], ident


def test_why_shows_the_day_in_force_only_and_cuts_no_word(bread):  # noqa: F811
    long = "Bake the bread that the people of the whole street said they would buy again, every single one of them, also in the winter when nobody goes out"
    bread("specs", "set", "find-buyers", "name", long, "--by", "Ana")
    for day in ("2099-01-29", "2099-01-22"):
        assert bread("override", "find-buyers", "--implementation", "tuesday-market", "--why", "near", "--look", day, "--by", "Ana", "--apply")[0] == 0
    said = bread("why", "find-buyers")[1]
    assert "2099-01-22" in said and "2099-01-29" not in said and long in said


def test_what_takes_the_place_of_the_way_in_use_is_in_use(bread):  # noqa: F811
    choose(bread, "tuesday-market")
    assert bread("retire", WAY, "--into", "find-buyers:ask-ten-customers", "--why", "the same people", "--apply")[0] == 0
    assert solution(bread)["selected"] == "ask-ten-customers" and "merged into" in solution(bread)["selected_by"]


def test_a_choice_of_a_retired_way_from_before_is_named_by_the_check(bread):  # noqa: F811
    choose(bread, "tuesday-market")
    bread("specs", "set", WAY, "archived", "2026-12-01: retired; it closed")
    code, said = bread("check")
    assert code == 1 and "find-buyers: selected is tuesday-market, which was retired" in said
    choose(bread, "ask-ten-customers")
    assert "was retired" not in bread("check")[1]


def test_a_retired_implementation_that_code_names_still_runs_and_says_once_that_it_is_deprecated(tmp_path):
    def esoi(*words):
        subprocess.run([sys.executable, "-m", "esoi", *words], cwd=tmp_path, check=True, capture_output=True)
    esoi("init", "--example", "--package", "shop")
    esoi("override", "greet-a-person", "--implementation", "greet", "--why", "it did better", "--by", "Ana", "--apply")
    esoi("retire", "greet-a-person:plain", "--why", "never needed", "--apply")
    ran = subprocess.run([sys.executable, "-c", "from shop.greet import greet\nprint(greet('ADA', using='plain'), greet('ADA', using='plain'), greet('ada'))"],
                         cwd=tmp_path, check=True, capture_output=True, text=True, env={**os.environ, "PYTHONPATH": os.pathsep.join([str(tmp_path), *sys.path])})
    assert ran.stdout.strip() == "Hello, ADA! Hello, ADA! Hello, Ada!" and ran.stderr.count("is deprecated") == 1
