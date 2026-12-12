"""Standard tiers of cascading conditionals: written and inferred tiers, stop on failure, tier 1 questions and ratings, and the read API."""
import pytest

from esoi.optimization.leaderboard import cascade_stages, tiers
from esoi.structure.intent_registry import tables

LIST = ("idea [kind=idea | scale=default] > offline [sample=full | real=no | gate=all-pass] > one [sample=sample:1 | real=yes | gate=all-pass] "
        "> thirty [sample=sample:30 | real=yes | gate=all-pass] > whole [sample=full | real=yes | tier=final]")


def parsed(text):
    found, errors = cascade_stages.parse(text)
    assert errors == []
    return found


def test_tiers_are_inferred_from_the_kind_of_each_stage():
    assert tiers.stage_tiers(parsed(LIST)) == [1, 2, 3, 4, tiers.FINAL]
    assert [tiers.label(t) for t in tiers.stage_tiers(parsed(LIST))][-1] == "final"


def test_inferred_tiers_rise_and_a_written_tier_wins():
    found = parsed("a [sample=full | real=no | gate=all-pass] > b [sample=full | real=no | gate=all-pass] > c [sample=sample:10 | real=yes | tier=6]")
    assert tiers.stage_tiers(found) == [2, 3, 6]


def test_written_tiers_must_rise_and_final_must_be_last():
    _, errors = cascade_stages.parse("a [real=no | gate=all-pass | tier=3] > b [real=yes | tier=2]")
    assert any("tiers rise" in e for e in errors)
    _, errors = cascade_stages.parse("a [real=no | gate=all-pass | tier=final] > b [real=yes]")
    assert any("not the last stage" in e for e in errors)
    _, errors = cascade_stages.parse("a [tier=zero | stop=sometimes]")
    assert any("tier=zero" in e for e in errors) and any("stop=sometimes" in e for e in errors)


def test_stop_on_failure_defaults_per_tier():
    stages = parsed(LIST)
    numbers = tiers.stage_tiers(stages)
    assert tiers.stops_on_failure(stages[3], numbers[3], considered=1)          # tier 4, one implementation: stops
    assert not tiers.stops_on_failure(stages[3], numbers[3], considered=2)      # tier 4, rivals: runs on
    assert not tiers.stops_on_failure(stages[4], numbers[4], considered=1)      # final: never stops
    assert not tiers.stops_on_failure(stages[2], numbers[2])                    # tier 3: never by default
    [written] = parsed("x [real=yes | stop=failure]")
    assert tiers.stops_on_failure(written, 9, considered=5)


def test_tier_one_default_questions_and_weights():
    questions = tiers.tier_one_questions(["the old one is slow"], ["every answer is honest", "cheap to run"])
    assert questions[0] == (tiers.PURPOSE_QUESTION, 0.5)
    assert [w for _, w in questions[1:]] == pytest.approx([0.5 / 3] * 3)
    assert "solve this problem: the old one is slow" in questions[1][0]
    assert tiers.tier_one_questions() == [(tiers.PURPOSE_QUESTION, 1.0)]
    assert tiers.tier_one_score(questions, [1, 0, 1, 1]) == pytest.approx(0.5 + 2 / 6, abs=1e-4)
    with pytest.raises(ValueError):
        tiers.tier_one_score(questions, [1.5, 0, 0, 0])


def set_cascade(cfg, text):
    path = cfg.structure / "metrics.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["metric_id"] == "greeting-pass-rate":
            r["cascading_conditionals"] = text
    tables.write_csv(path, cols, rows)


def set_results(cfg, passing):
    """Every arm's whole-set rows pass every case when named in ``passing``, else none."""
    rows, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    for r in rows:
        r.update(passed=r["cases"], dev=f"{r['cases']}/{r['cases']}") if r["impl"] in passing else r.update(passed="0", dev=f"0/{r['cases']}")
    tables.write_csv(cfg.results_path, header, rows)


def test_a_person_correction_counts_over_the_ai_rating_and_both_are_kept(cfg):
    tiers.record_tier_one(cfg, "greeting-pass-rate", "greet-a-person:shout", 0.2, judge="ai")
    assert tiers.tier_one_rating(cfg, "greeting-pass-rate", "shout")["score"] == "0.2"
    tiers.record_tier_one(cfg, "greeting-pass-rate", "shout", 0.9, judge="owner", by="the intent owner")
    tiers.record_tier_one(cfg, "greeting-pass-rate", "shout", 0.1, judge="ai")
    counted = tiers.tier_one_rating(cfg, "greeting-pass-rate", "shout")
    assert (counted["score"], counted["judge"]) == ("0.9", "owner")
    assert tiers.ratings_path(cfg).read_text().count("\n") == 4                 # header and all three ratings kept


def test_the_read_api_follows_tiers_in_order_and_gates_the_next_one(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass] > more [sample=full | real=yes | tier=4]")
    set_results(cfg, {"live"})
    status = tiers.tier_status(cfg, "greet-a-person", "new-idea")                # an idea with no results yet
    assert status["new-idea"].passed is None and "no tier 1 rating" in status["new-idea"].why
    allowed, why = tiers.tier_allowed(cfg, "greet-a-person", 2, "new-idea")
    assert not allowed and "tier 1" in why
    tiers.record_tier_one(cfg, "greeting-pass-rate", "new-idea", 0.8, judge="ai")
    assert tiers.tier_allowed(cfg, "greet-a-person", 2, "new-idea")[0]
    assert not tiers.tier_allowed(cfg, "greet-a-person", 4, "new-idea")[0]
    assert tiers.passed_tier(cfg, "greet-a-person", "live") == 4               # a run that calls no model counts at every stage taking its cases
    assert tiers.tier_allowed(cfg, "greet-a-person", 4, "live")[0]
    assert tiers.passed_tier(cfg, "greet-a-person", "shout") == 1               # its tier 2 result overrides tier 1, and failed tier 2's all-pass gate
    allowed, why = tiers.tier_allowed(cfg, "greet-a-person", "4", "shout")
    assert not allowed and "not every case passed" in why
    assert tiers.tier_allowed(cfg, "greet-a-person", 3, "live") == (False, "greeting-pass-rate has no stage of tier 3 (its tiers: 1, 2, 4)")
    assert tiers.tier_allowed(cfg, "no-such-solution", 1, "live")[0] is False


def test_a_higher_tier_result_overrides_a_missing_tier_one_rating(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    set_results(cfg, {"live"})
    assert tiers.passed_tier(cfg, "greet-a-person", "live") == 2
    tiers.record_tier_one(cfg, "greeting-pass-rate", "live", 0.1, judge="ai")
    assert tiers.passed_tier(cfg, "greet-a-person", "live") == 2


def archive(cfg, arm):
    path = cfg.structure / "implementations.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["implementation_id"].rsplit(":", 1)[-1] == arm:
            r["archived"] = "2026-12-11 superseded"
    tables.write_csv(path, cols + ([] if "archived" in cols else ["archived"]), rows)


def test_an_archived_implementation_is_out_of_the_cascade_the_tiers_and_selected(cfg):
    from esoi.optimization.leaderboard import archived
    from esoi.structure.structure_check import check
    set_cascade(cfg, "whole [sample=full | real=no]")
    set_results(cfg, {"shout"})                                                   # the rival is better: S33 asks to switch to it
    assert any(line.startswith("S33") and "shout" in line for line in check.check(cfg))
    before = archived.considered(cfg, "greet-a-person")
    archive(cfg, "shout")
    assert archived.considered(cfg, "greet-a-person") == before - 1
    assert "shout" in archived.archived_arms(cfg)
    assert not any(line.startswith(("S33", "S10")) for line in check.check(cfg))   # an archived arm is never chosen
    assert "shout" not in tiers.tier_status(cfg, "greet-a-person")
    allowed, why = tiers.tier_allowed(cfg, "greet-a-person", 2, "shout")
    assert not allowed and "archived" in why
    archive(cfg, "live")                                                          # the selected arm archived: S33 says so
    assert any(line.startswith("S33") and "archived" in line for line in check.check(cfg))


def test_the_stage_a_recorded_run_belongs_to_decides_whether_it_stops(cfg):
    from esoi.structure.intent_registry import registry
    set_cascade(cfg, "free [sample=full | real=no | gate=all-pass] > thirty [sample=sample:30 | real=yes | tier=4]")
    component = registry.harness_arms(cfg, next(m for m in registry.load(cfg).metrics if m["metric_id"] == "greeting-pass-rate")["command"])[0][0]
    assert tiers.run_stop_rule(cfg, component, "") == (False, "")                  # tier 2 never stops by default
    for arm in ("shout", "greet"):                                                # one implementation left under consideration
        archive(cfg, arm)
    stops, why = tiers.run_stop_rule(cfg, component, "sample:30")
    assert stops and "tier 4" in why
    set_cascade(cfg, "free [sample=full | real=no | gate=all-pass | stop=failure] > thirty [sample=sample:30 | real=yes | tier=4 | stop=never]")
    assert tiers.run_stop_rule(cfg, component, "")[0] and not tiers.run_stop_rule(cfg, component, "sample:30")[0]


def test_metric_recursion_stops_where_principle_four_says_by_default(cfg):
    model = {"metric_id": "m", "cascading_conditionals": "free [real=no | gate=all-pass] > one [sample=sample:1 | real=yes]"}
    fixed = {"metric_id": "d", "cascading_conditionals": "free [real=no]"}
    assert [mid for mid, _ in tiers.recursion_notes(cfg, [model, fixed])] == ["m"]          # a model-calling metric wants a metric of its own
    owner = {"metric_id": "m-fit", "cascading_conditionals": "idea [kind=idea | scale=default]", "measures_metric_ids": "m"}
    assert tiers.recursion_notes(cfg, [model, fixed, owner]) == []
    deeper = dict(owner, cascading_conditionals="idea [kind=idea | scale=default] > free [real=no]")
    assert [mid for mid, _ in tiers.recursion_notes(cfg, [model, deeper])] == ["m-fit"]     # a metric's metric stops at tier 1
    extra = {"metric_id": "d-fit", "cascading_conditionals": "idea [kind=idea | scale=default]", "measures_metric_ids": "d"}
    assert [mid for mid, _ in tiers.recursion_notes(cfg, [fixed, extra])] == ["d"]           # a deterministic metric needs none
