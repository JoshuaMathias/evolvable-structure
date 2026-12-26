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


def decide(history, sufficient="", incumbent="", text=LIST):
    stages, errors = cascade_stages.parse(text)
    assert errors == []
    standing = stage_standings.standings(stages, history, TODAY, lambda row: "")
    return stage_standings.decide(stages, standing, None, incumbent, sufficient=stage_standings.effective_sufficient(stages, sufficient))


def test_latest_stated_makes_the_latest_tier_run_decide():
    history = {"a": [staged("a", 6), whole("a", 9)], "b": [staged("b", 5), whole("b", 7)]}
    decision = decide(history, "latest")
    assert (decision.winner, decision.stage) == ("a", 2)


def test_without_the_setting_the_template_default_tier_4_decides_when_a_higher_tier_exists():
    # Joshua's SKILL.md, 2026-12-15: "Tier 4 by default (only relevant if any implementation has been run on a higher tier)"
    history = {"a": [staged("a", 6), whole("a", 9)], "b": [staged("b", 5), whole("b", 7)]}
    decision = decide(history)
    assert (decision.winner, decision.stage) == ("a", 1)


def test_the_stated_tier_decides_though_a_later_tier_was_run_only_on_some():
    # a and c ran the later tier on older code; b has only the stated tier. c is best at the stated tier, a at the later one
    history = {"a": [staged("a", 6, "old"), whole("a", 9, "new")], "b": [staged("b", 8)], "c": [staged("c", 9, "old"), whole("c", 5, "new")]}
    assert decide(history, "latest").winner == "a"             # b led a stage it shares with the latest leader but was not run at the latest, and is not selected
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


def test_the_setting_is_read_per_solution_over_the_project(tmp_path):
    config = SimpleNamespace(switching={"sufficient_tier": "2", "mine": {"sufficient_tier": "staged"}, "other": {"alpha": 0.01}}, selection={}, root=tmp_path, structure=tmp_path)
    assert switching_policy.sufficient_tier_for(config, "mine") == "staged"
    assert switching_policy.sufficient_tier_for(config, "other") == "2"
    assert switching_policy.sufficient_tier_for(SimpleNamespace(switching={}, selection={}, root=tmp_path, structure=tmp_path), "mine") == ""


TWO = "staged [sample=sample | real=yes | gate=competitive] > whole [sample=full | real=yes]"
OLD_AND_NEW = {"a": [staged("a", 8), whole("a", 7)], "b": [staged("b", 10)]}   # a passed every tier; b beat it at the first only


def test_a_new_implementation_that_led_only_the_first_tier_does_not_replace_the_old_one():
    decision = decide(OLD_AND_NEW, "latest", incumbent="a", text=TWO)
    assert decision.winner == "a" and decision.challengers == ["b"] and decision.challenger_stages == {"b": "staged"}
    assert any("b leads a at staged and is not yet measured at whole" in n for n in decision.notes)
    assert decide(OLD_AND_NEW, "latest", text=TWO).winner == "a"   # selected by no one: still the best at the latest tier run


def test_once_run_and_leading_at_the_latest_tier_the_new_one_replaces_it():
    history = {**OLD_AND_NEW, "b": OLD_AND_NEW["b"] + [whole("b", 9)]}
    decision = decide(history, incumbent="a", text=TWO)
    assert decision.winner == "b" and decision.challengers == []


def test_with_a_sufficient_tier_the_new_one_replaces_it_at_that_tier():
    tiered = TWO.replace("gate=competitive]", "gate=competitive | tier=1]", 1)   # the first stage is written as tier 1
    for stated in ("1", "staged"):
        decision = decide(OLD_AND_NEW, stated, "a", tiered)
        assert decision.winner == "b" and decision.sufficient == "staged" and decision.challengers == []


def test_the_metric_default_is_used_and_the_caller_overrides_it():
    marked = TWO.replace("gate=competitive]", "gate=competitive | sufficient=yes]", 1)
    assert [s.sufficient for s in cascade_stages.parse(marked)[0]] == [True, False]
    default = decide(OLD_AND_NEW, "", "a", marked)             # the caller states none: the metric's marked tier decides
    assert default.winner == "b" and default.sufficient == "staged"
    assert decide(OLD_AND_NEW, "whole", "a", marked).winner == "a"   # a caller who states the last tier decides there instead


def test_a_default_sufficient_tier_is_validated_where_the_list_is_read():
    assert any("is not yes" in e for e in cascade_stages.parse(TWO.replace("gate=competitive]", "gate=competitive | sufficient=no]", 1))[1])
    both = TWO.replace("gate=competitive]", "gate=competitive | sufficient=yes]", 1).replace("real=yes]", "real=yes | sufficient=yes]")
    assert any("one stage at most" in e for e in cascade_stages.parse(both)[1])


def test_the_report_names_the_challenger_and_the_next_tier_worth_running_on_it():
    from esoi.optimization.leaderboard.cascade_report import challenger_lines
    stages = cascade_stages.parse(TWO)[0]
    standing = stage_standings.standings(stages, OLD_AND_NEW, TODAY, lambda row: "")
    decision = stage_standings.decide(stages, standing, None, "a")
    lines = challenger_lines(stages, standing, decision)
    assert len(lines) == 1 and "b leads a at staged and is not yet measured at whole" in lines[0] and "next worth running on b: whole" in lines[0]
    kept = stage_standings.decide(stages, stage_standings.standings(stages, {"a": [staged("a", 9)], "b": [staged("b", 8), whole("b", 5)]}, TODAY, lambda row: ""), None, "a")
    assert kept.winner == "a" and "a is kept until measured at whole" in challenger_lines(stages, standing, kept)[0]
