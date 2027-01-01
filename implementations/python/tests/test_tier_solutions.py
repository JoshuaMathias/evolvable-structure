"""A stage that applies a tier's measuring solution gets that tier's defaults, and what it writes itself wins."""
import csv
from pathlib import Path

import pytest

from esoi.optimization.leaderboard import cascade_stages, tiers
from esoi.optimization.leaderboard.tier_solutions import DEFAULTS, TIER_SOLUTIONS
from esoi.optimization.provide_measuring_solutions import measuring


def rows():
    return {r["solution_id"]: r for r in csv.DictReader((Path(measuring.__file__).parent / "solutions.csv").open(encoding="utf-8-sig"))}


def test_the_code_and_the_specifications_say_the_same():
    written = rows()
    for guide, asks in TIER_SOLUTIONS.values():
        assert written[guide]["application_question"] == asks
        assert (written[guide]["perspective"], written[guide]["holder"]) == (DEFAULTS[guide]["perspective"], DEFAULTS[guide]["holder"])


def test_a_cascade_of_the_seven_is_whole_without_another_word():
    stages, errors = cascade_stages.parse(" > ".join(f"s{n} [applies={guide}]" for n, (guide, _) in TIER_SOLUTIONS.items()))
    assert not errors and tiers.stage_tiers(stages) == list(TIER_SOLUTIONS)
    assert [s.sample for s in stages] == ["", "full", "sample:1", "sample:30", "sample:100", "sample:300", "full"] and all(s.gated for s in stages[1:-1])


@pytest.mark.parametrize("written,sample,gate,floor,perspective", [
    ("applies=measure-diverse-perspectives", "sample:30", "", 0.9, "diverse"), ("applies=measure-diverse-perspectives | sample=sample:50", "sample:50", "", 0.9, "diverse"),
    ("applies=measure-diverse-perspectives | gate=all-pass | perspective=nurse", "sample:30", "all-pass", None, "nurse")])
def test_what_a_stage_writes_wins(written, sample, gate, floor, perspective):
    (stage,), errors = cascade_stages.parse(f"one [{written}]")
    assert not errors and (stage.sample, stage.gate, stage.min_pass_rate, stage.perspective, stage.tier) == (sample, gate, floor, perspective, "4")


def test_every_tier_has_its_question():
    assert tiers.solution_of(300) == tiers.solution_of(6) and tiers.solution_of(tiers.FINAL)[0] == "measure-reality" and tiers.solution_of(None) == ("", "")
