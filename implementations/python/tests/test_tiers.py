"""Standard tiers of cascading conditionals: inference, the quality-gate pass rule, tier 1 ratings, archived and unknown implementations,
stopped runs, the stop rule a recorded run follows, and where metric recursion stops."""
import pytest

from esoi.optimization.leaderboard import archived, cascade_stages, metric_recursion, tier_one, tiers
from esoi.structure.intent_registry import registry, tables

LIST = ("idea [kind=idea | scale=default | min-pass-rate=0.6] > offline [sample=full | real=no | gate=all-pass] > "
        "one [sample=sample:1 | real=yes | gate=all-pass] > thirty [sample=sample:30 | real=yes | gate=all-pass] > whole [sample=full | real=yes]")
METRIC = "greeting-pass-rate"
SOLUTION = "greet-a-person"


def parsed(text):
    found, errors = cascade_stages.parse(text)
    assert errors == []
    return found


def test_tiers_follow_the_skill_and_the_last_stage_after_tier_four_is_final():
    assert tiers.stage_tiers(parsed(LIST)) == [1, 2, 3, 4, tiers.FINAL]
    graded = parsed("one [sample=sample:1 | real=yes | gate=all-pass] > three [sample=sample:3 | real=yes | gate=all-pass] > "
                    "ten [sample=sample:10 | real=yes | gate=all-pass] > thirty [sample=sample:30 | real=yes | gate=all-pass] > whole [sample=full | real=yes]")
    assert tiers.stage_tiers(graded) == [3, 3, 3, 4, tiers.FINAL]       # tier 4 is the representative set, not the second stage
    assert tiers.stage_tiers(parsed("free [real=no | gate=all-pass] > whole [sample=full | real=yes]")) == [2, 4]   # no earlier tier 4: not final
    assert tiers.stage_tiers(parsed("unit [real=no | sample=sample:5 | gate=all-pass] > edges [real=no | sample=full | gate=all-pass]")) == [2, 4]   # deterministic edge cases
    assert tiers.stage_tiers(parsed("a [real=no | gate=all-pass] > c [sample=sample:10 | real=yes | tier=6]")) == [2, 6]


def test_written_tiers_never_fall_final_is_last_and_public_evidence_has_none():
    assert any("never fall" in e for e in cascade_stages.parse("a [real=no | gate=all-pass | tier=3] > b [real=yes | tier=2]")[1])
    assert any("not the last stage" in e for e in cascade_stages.parse("a [real=no | gate=all-pass | tier=final] > b [real=yes]")[1])
    assert any("not a tier" in e for e in cascade_stages.parse("public [real=no | tier=2] > b [real=yes]")[1])
    errors = cascade_stages.parse("a [tier=zero | stop=sometimes]")[1]
    assert any("tier=zero" in e for e in errors) and any("stop=sometimes" in e for e in errors)


def test_stop_on_failure_defaults_per_tier():
    stages = parsed(LIST)
    numbers = tiers.stage_tiers(stages)
    assert tiers.stops_on_failure(stages[3], numbers[3], considered=1) == 1
    assert tiers.stops_on_failure(stages[3], numbers[3], considered=2) is False
    assert tiers.stops_on_failure(stages[4], numbers[4], considered=1) is False
    assert tiers.stops_on_failure(stages[2], numbers[2]) is False
    [written] = parsed("x [real=yes | stop=failure]")
    assert tiers.stops_on_failure(written, 9, considered=5) == 1
    [several] = parsed("x [real=yes | stop=failures:3 | by=human]")
    assert tiers.stops_on_failure(several, 4) == 3 and several.by == "human"
    assert any("by=robot" in e for e in cascade_stages.parse("x [by=robot]")[1])


def test_tier_one_default_questions_and_weights():
    asked = tier_one.questions(["the old one is slow"], ["every answer is honest", "cheap to run"])
    assert asked[0] == (tier_one.PURPOSE_QUESTION, 0.5)
    assert [w for _, w in asked[1:]] == pytest.approx([0.5 / 3] * 3)
    assert tier_one.questions() == [(tier_one.PURPOSE_QUESTION, 1.0)]
    assert tier_one.score(asked, [1, 0, 1, 1]) == pytest.approx(0.5 + 2 / 6, abs=1e-4)
    with pytest.raises(ValueError):
        tier_one.score(asked, [1.5, 0, 0, 0])
    assert tiers.question(3) == "How likely is it that the implementation works as intended?"


def set_cascade(cfg, text):
    path = cfg.structure / "metrics.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["metric_id"] == METRIC:
            r["cascading_conditionals"] = text
    tables.write_csv(path, cols, rows)


def set_results(cfg, rates):
    """Each arm's whole-set rows pass the given share of their cases (default none)."""
    rows, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    for r in rows:
        passed = int(int(r["cases"]) * rates.get(r["impl"], 0))
        r.update(passed=str(passed), dev=f"{passed}/{r['cases']}")
    tables.write_csv(cfg.results_path, header, rows)


def edit_implementation(cfg, arm, **cells):
    path = cfg.structure / "implementations.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["implementation_id"].rsplit(":", 1)[-1] == arm:
            r.update(cells)
    tables.write_csv(path, cols + [c for c in cells if c not in cols], rows)


def test_a_person_correction_counts_over_the_ai_and_a_rating_goes_stale_with_its_record(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}   # this project takes written evidence on trust
    tier_one.record(cfg, METRIC, "greet-a-person:shout", 0.2, judge="ai", note="too loud")
    assert tier_one.counted(cfg, METRIC, "shout")[0]["score"] == "0.2"
    tier_one.record(cfg, METRIC, "shout", 0.9, judge="owner", by="the intent owner", note="loud is the point", evidence="decision d-1")
    tier_one.record(cfg, METRIC, "shout", 0.1, judge="ai")
    rating, _ = tier_one.counted(cfg, METRIC, "shout")
    assert (rating["score"], rating["judge"], rating["role"]) == ("0.9", "human", "owner")
    assert tier_one.corrections(cfg, METRIC) == [dict(metric_id=METRIC, impl="shout", ai="0.2", person="0.9", by="the intent owner",
                                                    note="loud is the point")]
    assert "AI 0.2, the intent owner 0.9" in tier_one.brief(cfg, METRIC, "shout")       # the next AI rater sees the correction
    edit_implementation(cfg, "shout", description="Greets in capitals, now with an exclamation mark.")
    assert tier_one.counted(cfg, METRIC, "shout") == (None, "its tier 1 rating was of an earlier version of its record; rate it again")
    with pytest.raises(ValueError):
        tier_one.record(cfg, METRIC, "no-such-arm", 1)


def test_a_tier_needs_an_absolute_bar_so_zero_percent_never_passes(cfg):
    set_results(cfg, {})                                                            # every arm fails every case
    set_cascade(cfg, "whole [sample=full | real=no | gate=competitive] > more [sample=full | real=yes | tier=4]")
    assert tiers.passed_tier(cfg, SOLUTION, "live") is None                          # competitive alone is no quality bar
    assert not tiers.tier_allowed(cfg, SOLUTION, 4, "live")[0]
    set_cascade(cfg, "first [sample=full | real=no | gate=all-pass] > last [sample=full | real=yes | tier=final]")
    assert tiers.passed_tier(cfg, SOLUTION, "live") is None
    set_results(cfg, {"live": 1})
    status = tiers.tier_status(cfg, SOLUTION, "live")["live"]
    assert status.passed == 2 and "no absolute bar" in status.why                    # the final stage writes no bar: not passed
    set_cascade(cfg, "first [sample=full | real=no | min-pass-rate=0.5 | gate=competitive] > last [sample=full | real=yes | tier=final | gate=all-pass]")
    set_results(cfg, {"live": 0.5, "shout": 1})
    assert "shout has a better result" in tiers.tier_status(cfg, SOLUTION, "live")["live"].why
    set_results(cfg, {"live": 1, "shout": 0.5})
    assert tiers.passed_tier(cfg, SOLUTION, "live") == tiers.FINAL


def test_tier_one_needs_a_floor_or_an_explicit_choice_and_only_a_passed_higher_tier_overrides_it(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}   # this project takes written evidence on trust
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    set_results(cfg, {"shout": 0})
    tier_one.record(cfg, METRIC, "shout", 0.1, judge="owner", by="the owner", evidence="decision d-2")   # the owner rejects it
    status = tiers.tier_status(cfg, SOLUTION, "shout")["shout"]
    assert status.passed is None and "explicit choice" in status.why                 # a failed tier 2 does not override the rejection
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]
    set_results(cfg, {"live": 1})
    status = tiers.tier_status(cfg, SOLUTION, "live")["live"]
    assert status.passed == 4 and "overridden by whole" in status.stages[0][2]       # no rating, but a passed higher tier overrides it
    edit_implementation(cfg, "greet", description="A greeting not built yet.")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    tier_one.record(cfg, METRIC, "greet", 1, judge="human", role="owner", note="explicit choice", by="a person", evidence="decision d-3")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    assert not tiers.tier_allowed(cfg, SOLUTION, 4, "greet")[0]


def test_only_a_recorded_unarchived_implementation_of_the_solution_is_allowed_anything(cfg):
    set_cascade(cfg, "whole [sample=full | real=no | gate=all-pass] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    set_results(cfg, {"live": 1})
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "live")[0]
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "no-such-arm") == (False, f"'no-such-arm' is not a recorded implementation of {SOLUTION}")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "project-purpose:live")[0]      # another solution's prefix
    assert not tiers.tier_allowed(cfg, SOLUTION, "seven", "live")[0]
    assert tiers.passed_tier(cfg, SOLUTION, "no-such-arm") is None
    assert tiers.tier_allowed(cfg, SOLUTION, 3, "live") == (False, f"{METRIC} has no stage of tier 3 (its tiers: 2, 4)")
    assert tiers.tier_allowed(cfg, "no-such-solution", 1, "live")[0] is False


def archive(cfg, arm):
    edit_implementation(cfg, arm, archived="2026-12-11 superseded")


def test_an_archived_implementation_is_out_of_the_cascade_the_tiers_and_selected(cfg):
    from esoi.structure.structure_check import check
    set_cascade(cfg, "whole [sample=full | real=no]")
    set_results(cfg, {"shout": 1})
    assert any(line.startswith("S33") and "shout" in line for line in check.check(cfg))
    before = archived.considered(cfg, SOLUTION)
    archive(cfg, "shout")
    assert archived.considered(cfg, SOLUTION) == before - 1
    assert not any(line.startswith(("S33", "S10")) for line in check.check(cfg))
    assert "shout" not in tiers.tier_status(cfg, SOLUTION)
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "shout")
    assert not allowed and "archived" in why
    archive(cfg, "live")
    assert any(line.startswith("S33") and "archived" in line for line in check.check(cfg))


def test_a_stopped_run_is_never_a_result_and_says_why_its_stage_is_not_passed(cfg):
    set_cascade(cfg, "whole [sample=full | real=no | min-pass-rate=0.5] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    set_results(cfg, {"live": 1})
    assert tiers.passed_tier(cfg, SOLUTION, "live") == 4
    rows, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    newest = dict(next(r for r in rows if r["impl"] == "live"), passed="19", cases="20", date="2099-01-01",
                  stopped="stopped at the first failing case, C20 after 20 of 30 case(s), by the stop rule")
    tables.write_csv(cfg.results_path, header + ["stopped"], rows + [newest])
    assert tiers.passed_tier(cfg, SOLUTION, "live") == 4                             # the stopped row hides nothing and counts for nothing
    rows = [r for r in tables.read_csv(cfg.results_path) if r["impl"] != "live" or r.get("stopped")]
    tables.write_csv(cfg.results_path, header + ["stopped"], rows)
    status = tiers.tier_status(cfg, SOLUTION, "live")["live"]
    assert status.passed is None and "stopped at the first failing case" in status.why


def test_a_recorded_run_finds_its_stage_by_the_same_rule_as_its_results(cfg):
    set_cascade(cfg, "free [real=no | gate=all-pass] > thirty [sample=sample:30 | real=yes | gate=all-pass]")
    component = registry.harness_arms(cfg, next(m for m in registry.load(cfg).metrics if m["metric_id"] == METRIC)["command"])[0][0]
    assert tiers.run_stop_rule(cfg, component, "live", "") == (False, "")             # tier 2 never stops
    for arm in ("shout", "greet"):
        archive(cfg, arm)
    cfg.paid_arms.append(f"{component}/live")                                        # it calls a model, so a sample:30 run is the tier 4 stage
    stops, why = tiers.run_stop_rule(cfg, component, "live", "sample:30")
    assert stops and "thirty stage (tier 4, 1 implementation" in why
    set_cascade(cfg, "free [real=no | gate=all-pass | stop=failure] > thirty [sample=sample:30 | real=yes | tier=4 | stop=never]")
    assert not tiers.run_stop_rule(cfg, component, "live", "")[0]                     # a model run of the whole set is no stage of this cascade
    cfg.paid_arms.remove(f"{component}/live")
    assert tiers.run_stop_rule(cfg, component, "live", "")[0]                         # a free run is the free stage, which says stop=failure


def test_metric_recursion_follows_the_solutions_determinism(cfg):
    loaded = registry.load(cfg)
    metric = next(m for m in loaded.metrics if m["metric_id"] == METRIC)
    assert metric_recursion.nondeterministic(cfg, loaded, metric) is False
    fit = {"metric_id": "fit", "cascading_conditionals": "idea [kind=idea | scale=default] > free [real=no]", "measures_metric_ids": f"{METRIC};gone"}
    found = metric_recursion.notes(cfg, loaded, loaded.metrics + [fit])
    assert any(m == METRIC and "calls no model" in n for m, n in found)               # deterministic: no metric's metric by default
    mine = [n for m, n in found if m == "fit"]
    assert any("gone" in n for n in mine) and any("tier(s) 2" in n for n in mine) and any("not rated" in n for n in mine)


def test_a_persons_rating_counts_with_who_and_evidence_and_a_named_verifier_can_refuse_it(cfg, tmp_path, monkeypatch):
    from esoi.optimization.leaderboard import provenance
    from esoi.structure.intent_registry import config as config_module
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    with pytest.raises(ValueError):
        tier_one.record(cfg, METRIC, "greet", 1, judge="owner", by="anyone")              # no evidence of the person's words
    tier_one.record(cfg, METRIC, "greet", 1, judge="owner", by="the owner", evidence="message of 2026-12-11")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                             # recorded human input counts by default
    assert tier_one.read_ratings(cfg)[-1]["judge"] == "human" and tier_one.read_ratings(cfg)[-1]["role"] == "owner"
    tier_one.record(cfg, METRIC, "shout", 0.4, judge="ai", by="a rater")
    assert provenance.counts(tier_one.read_ratings(cfg)) == {"person": 1, "ai": 1}      # who judged is tracked
    (tmp_path / "approvals_probe.py").write_text("def verify(config, row):\n    return (row['evidence'] == 'decision d-1', 'not a known decision')\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    cfg.source.write_text(cfg.source.read_text() + '\n[tier_one]\nverifier = "approvals_probe:verify"\n')
    cfg = config_module.load(cfg.source)                                                # a gate that must not take written claims on trust
    assert cfg.tier_one == {"verifier": "approvals_probe:verify"}
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # its verifier refuses the earlier rating
    with pytest.raises(ValueError):
        tier_one.record(cfg, METRIC, "greet", 1, judge="owner", by="anyone", evidence="decision d-9")
    tier_one.record(cfg, METRIC, "greet", 1, judge="owner", by="the owner", evidence="decision d-1")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]


def test_the_bar_reads_accuracy_never_the_balanced_score(cfg):
    set_cascade(cfg, "whole [sample=full | real=no | min-pass-rate=0.7] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    set_results(cfg, {"live": 0.4})
    rows, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    for r in rows:
        r["balanced"] = "0.9"
    tables.write_csv(cfg.results_path, header + ([] if "balanced" in header else ["balanced"]), rows)
    assert tiers.passed_tier(cfg, SOLUTION, "live") is None and not tiers.tier_allowed(cfg, SOLUTION, 4, "live")[0]


def test_stages_that_share_a_tier_gate_each_other_in_order(cfg):
    set_cascade(cfg, "free [sample=full | real=no | gate=all-pass] > one [sample=sample:1 | real=yes | gate=all-pass] > "
                     "ten [sample=sample:10 | real=yes | gate=all-pass] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    set_results(cfg, {"live": 1})
    assert tiers.tier_allowed(cfg, SOLUTION, 3, "live")[0]                           # tier 3's first stage may run
    assert tiers.stage_allowed(cfg, SOLUTION, "one", "live")[0]
    allowed, why = tiers.stage_allowed(cfg, SOLUTION, "ten", "live")                 # the ten-case stage waits for the one-case stage
    assert not allowed and "one" in why
    assert not tiers.stage_allowed(cfg, SOLUTION, "nine", "live")[0]


def test_the_authoritative_metric_alone_decides(cfg):
    set_cascade(cfg, "whole [sample=full | real=no | gate=all-pass]")
    set_results(cfg, {"live": 1})
    path = cfg.structure / "solutions.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["solution_id"] == SOLUTION:
            r["authoritative_metric_id"] = "a-metric-with-no-cascade"
    tables.write_csv(path, cols + ([] if "authoritative_metric_id" in cols else ["authoritative_metric_id"]), rows)
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "live")
    assert not allowed and "authoritative metric" in why


def test_a_verifier_that_answers_anything_but_true_refuses(cfg, tmp_path, monkeypatch):
    (tmp_path / "loose_probe.py").write_text("def verify(config, row):\n    return 'no'\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    cfg.tier_one = {"verifier": "loose_probe:verify"}
    with pytest.raises(ValueError):
        tier_one.record(cfg, METRIC, "greet", 1, judge="owner", by="anyone", evidence="x")
    assert tier_one.verified(cfg, {"judge": "human", "by": "anyone", "evidence": "x"}) == (False, "the verifier answered 'no', not (True, why)")


def test_an_ai_acting_as_owner_decides_tier_one_and_a_person_overrides_it(cfg):
    cfg.tier_one = {}
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    tier_one.record(cfg, METRIC, "greet", 1, judge="ai", role="owner", by="the AI acting as intent owner")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                             # the AI as owner chose it
    tier_one.record(cfg, METRIC, "greet", 0.2, judge="human", role="owner", by="the owner", evidence="message m-7")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # the person's override counts
    tier_one.record(cfg, METRIC, "shout", 1, judge="ai", by="an AI rater")              # a rater's 1 is not the owner's choice
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0] or tiers.passed_tier(cfg, SOLUTION, "shout") is not None


def test_a_gate_that_needs_a_persons_decision_never_takes_an_ais(cfg, tmp_path, monkeypatch):
    set_cascade(cfg, "idea [kind=idea | scale=default | by=human] > whole [sample=full | real=no | gate=all-pass]")
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_results(cfg, {"live": 1})
    tier_one.record(cfg, METRIC, "greet", 1, judge="ai", role="owner", by="the AI acting as owner")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # by=human: the AI owner's choice does not pass
    assert tiers.passed_tier(cfg, SOLUTION, "live") is None                              # nor do results stand in for the person
    tier_one.record(cfg, METRIC, "greet", 1, judge="human", role="owner", by="the owner", evidence="decision d-5")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    tier_one.record(cfg, METRIC, "shout", 1, judge="ai", role="owner", by="the AI acting as owner")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                              # the default: the AI decides as owner
    cfg.tier_one = {"owner": "human"}                                                    # a person required, but nobody checks their word
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "shout")
    assert not allowed and "needs [tier_one] verifier" in why and tiers.passed_tier(cfg, SOLUTION, "shout") is None
    cfg.tier_one = {"owner": "human", "verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                         # the AI owner's choice no longer passes
    set_cascade(cfg, "idea [kind=idea | scale=default | min-pass-rate=0.6] > whole [sample=full | real=no | gate=all-pass]")
    tier_one.record(cfg, METRIC, "shout", 0.7, judge="human", role="rater", by="a reviewer", evidence="note n-1")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                         # a person's rater score is not the owner's decision
    tier_one.record(cfg, METRIC, "shout", 0.7, judge="human", role="owner", by="the owner", evidence="decision d-6")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]


def test_by_human_on_tier_one_also_holds_the_metrics_case_corrections(cfg):
    from esoi.optimization.measurement_harness import case_corrections, case_loading
    component = registry.harness_arms(cfg, next(m for m in registry.load(cfg).metrics if m["metric_id"] == METRIC)["command"])[0][0]
    first = str(case_loading.written_cases(component, cfg)[0]["id"])
    (cfg.evaluation / component / "case_corrections.csv").write_text(
        f"case_id,field,value,judge,role,by,evidence,date\n{first},include,no,ai,owner,the AI acting as owner,,2026-12-11\n")
    assert first not in [str(c["id"]) for c in case_loading.load_cases(component, cfg)]    # the default: the AI owner may take it out
    set_cascade(cfg, "idea [kind=idea | scale=default | by=human] > whole [sample=full | real=no | gate=all-pass]")
    with pytest.raises(ValueError):
        case_loading.load_cases(component, cfg)                                             # by=human with no verifier is refused
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    with pytest.raises(case_corrections.CorrectionError):
        case_loading.load_cases(component, cfg)                                             # the stage needs a person: the AI's exclusion is refused


def test_by_human_with_nobody_checking_the_persons_word_is_refused(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default | by=human] > whole [sample=full | real=no | gate=all-pass]")
    tier_one.record(cfg, METRIC, "greet", 1, judge="human", role="owner", by="anyone", evidence="x")
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "greet")
    assert not allowed and "needs [tier_one] verifier" in why
    assert tiers.passed_tier(cfg, SOLUTION, "greet") is None


def test_a_verifier_that_cannot_be_loaded_is_refused_up_front(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    tier_one.record(cfg, METRIC, "greet", 1, judge="ai", role="owner", by="the AI acting as owner")
    cfg.tier_one = {"verifier": "no_such_module_here:verify"}
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "greet")                         # only AI ratings, yet the bad name is caught
    assert not allowed and "cannot be loaded" in why
    assert not tiers.stage_allowed(cfg, SOLUTION, "whole", "greet")[0] and tiers.passed_tier(cfg, SOLUTION, "greet") is None


def test_a_verifier_that_fails_refuses_instead_of_raising(cfg, tmp_path, monkeypatch):
    (tmp_path / "broken_probe.py").write_text("def verify(config, row):\n    raise RuntimeError('decision service down')\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    cfg.tier_one = {"verifier": "broken_probe:verify"}
    ok, why = tier_one.verified(cfg, {"judge": "human", "by": "the owner", "evidence": "decision d-1"})
    assert not ok and "decision service down" in why
