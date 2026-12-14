"""The sufficient tier an end user states: the best implementation is decided at that tier, unless a higher tier's results for the same versions supersede."""
import datetime
from types import SimpleNamespace

import pytest

from esoi.optimization.leaderboard import cascade_stages, stage_standings, switching_policy, tiers

TODAY = datetime.date(2026, 10, 29)
LIST = ("offline [sample=full | real=no | gate=all-pass] > staged [sample=sample | real=yes | gate=competitive] > whole [sample=full | real=yes]")


def run(impl, passed, sample="", calls=0, sha="new"):
    return dict(date="2026-10-20", component="c", impl=impl, passed=str(passed), cases="10", cost_usd="0.0", cases_sha="x", model_calls=str(calls),
                tokens_in="0", tokens_out="0", heldout="0/0", sample=sample, model="m" if calls else "none", git_sha=sha)


def staged(impl, passed, sha="new"):
    return run(impl, passed, "sample:10", 3, sha)


def whole(impl, passed, sha="new"):
    return run(impl, passed, "", 3, sha)


def decide(history, sufficient=""):
    stages, errors = cascade_stages.parse(LIST)
    assert errors == []
    standing = stage_standings.standings(stages, history, TODAY, lambda row: "")
    return stage_standings.decide(stages, standing, None, "", sufficient=stage_standings.sufficient_stage(stages, sufficient))


def test_without_the_setting_the_latest_tier_run_decides():
    history = {"a": [staged("a", 6), whole("a", 9)], "b": [staged("b", 5), whole("b", 7)]}
    decision = decide(history)
    assert (decision.winner, decision.stage, decision.sufficient) == ("a", 2, "")


def test_the_stated_tier_decides_though_a_later_tier_was_run_only_on_some():
    # a and c ran the later tier on older code; b has only the stated tier. c is best at the stated tier, a at the later one
    history = {"a": [staged("a", 6, "old"), whole("a", 9, "new")], "b": [staged("b", 8)], "c": [staged("c", 9, "old"), whole("c", 5, "new")]}
    assert decide(history).winner == "b"                       # as before: b led a stage it shares with the latest leader, and was not run at the latest
    decision = decide(history, "staged")
    assert (decision.winner, decision.stage, decision.sufficient) == ("c", 1, "staged")
    assert decide(history, str(tiers.stage_tiers(cascade_stages.parse(LIST)[0])[1])).winner == "c"   # a tier number names the same stage


def test_a_higher_tier_on_the_same_versions_supersedes():
    history = {"a": [staged("a", 6), whole("a", 9)], "b": [staged("b", 8), whole("b", 5)]}
    decision = decide(history, "staged")
    assert decision.winner == "a" and any("supersede" in n for n in decision.notes)


def test_a_higher_tier_on_older_versions_does_not():
    history = {"a": [staged("a", 6), whole("a", 9, "old")], "b": [staged("b", 8), whole("b", 5, "old")]}
    decision = decide(history, "staged")
    assert decision.winner == "b" and decision.sufficient == "staged"


def test_an_unknown_tier_is_an_error_at_once():
    stages = cascade_stages.parse(LIST)[0]
    with pytest.raises(ValueError, match="neither a stage nor a tier"):
        stage_standings.sufficient_stage(stages, "nonsense")
    with pytest.raises(ValueError):
        decide({"a": [staged("a", 6)]}, "9")


def test_the_setting_is_read_per_solution_over_the_project():
    config = SimpleNamespace(switching={"sufficient_tier": "2", "mine": {"sufficient_tier": "staged"}, "other": {"alpha": 0.01}}, selection={})
    assert switching_policy.sufficient_tier_for(config, "mine") == "staged"
    assert switching_policy.sufficient_tier_for(config, "other") == "2"
    assert switching_policy.sufficient_tier_for(SimpleNamespace(switching={}, selection={}), "mine") == ""
