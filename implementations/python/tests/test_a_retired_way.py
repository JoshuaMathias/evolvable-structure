"""A way that was retired is in use nowhere: it can't be retired while it is in use, and once it is, no choice, no new result and no comparison takes it, while what was noted stays, marked as retired."""
import os
import subprocess
import sys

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
    assert "was retired" in bread("attest", "find-buyers", "Tuesday market", "--result", "4/4", "--reason", "x")[1] and "was retired" in choose(bread, "tuesday-market")[1]
    said = note(bread, "Ask ten customers", "1/4")
    assert "[retired]" in said and "is the only one left to choose" in said
    assert "proposed: tuesday-market" not in bread("select", "--promote", "find-buyers")[1] and "Tuesday market" not in bread("next", "find-buyers")[1]
    bread("check", "--write-docs")
    page = (bread.root / "esoi" / "README.md").read_text()
    assert "(`tuesday-market`, retired) | 75%" in page
    assert bread("specs", "set", WAY, "archived", "")[0] == 0 and choose(bread, "tuesday-market")[0] == 0      # taken up again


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
