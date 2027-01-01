"""Standard tiers of cascading conditionals: inference, the quality-gate pass rule, tier 1 ratings, archived and unknown implementations,
stopped runs, the stop rule a recorded run follows, and where metric recursion stops."""
from pathlib import Path

import pytest

from esoi.optimization.leaderboard import archived, cascade_stages, metric_recursion, tier_one, tiers
from esoi.optimization.leaderboard.second_reading import agreement
from esoi.structure.intent_registry import registry, tables
from shared_fixtures.measured_example import under_git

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
    from esoi.optimization.leaderboard import rating_scale
    asked = tier_one.questions(["the old one is slow"], ["every answer is honest", "cheap to run"])
    assert asked[0] == (tier_one.PURPOSE_QUESTION, 0.5)
    assert [w for _, w in asked[1:]] == pytest.approx([0.5 / 3] * 3)
    assert tier_one.questions() == [(tier_one.PURPOSE_QUESTION, 1.0)]
    scale = rating_scale.parse("default")
    answered = rating_scale.answers(scale, asked, [(1, "commits to it"), (0, "rules it out"), (1, "a"), (0.5, "b")])
    assert rating_scale.score(scale, answered) == pytest.approx(0.5 + 1 / 6 + 0.5 / 6, abs=1e-4)
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.answers(scale, asked, [(0.6, "not a defined level"), (0, "x"), (0, "x"), (0, "x")])
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.answers(scale, asked, [(1, ""), (0, "x"), (0, "x"), (0, "x")])     # a level with no reason is no answer
    import csv
    from esoi.optimization.provide_measuring_solutions import measuring
    written = {r["solution_id"]: r["application_question"] for r in csv.DictReader((Path(measuring.__file__).parent / "solutions.csv").open(encoding="utf-8-sig"))}
    assert all(written[guide] == asks for guide, asks in tiers.TIER_SOLUTIONS.values())
    assert tiers.solution_of(300) == tiers.solution_of(6) and tiers.solution_of(tiers.FINAL)[0] == "measure-reality" and tiers.solution_of(None) == ("", "")
    assert tiers.question(3) == "How likely is it that the implementation works as intended?"

def rate(cfg, arm, level, **kwargs):
    """A tier 1 rating: every question answered at one defined level of the metric's scale, with a reason."""
    loaded = registry.load(cfg)
    asked = tier_one.asked_for(cfg, loaded, tier_one.metric_row(loaded, METRIC))
    kwargs.setdefault("role", "owner")   # the owner decides; a test that means a rater says role="rater"
    return tier_one.record(cfg, METRIC, arm, [(level, f"rated {level} for the test")] * len(asked), loaded=loaded, **kwargs)


def set_cascade(cfg, text):
    path = cfg.structure / "metrics.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["metric_id"] == METRIC:
            r["cascading_conditionals"], r["cascading_conditionals_instruction"] = text, ""   # the example's stage text belongs to the stage it had
    tables.write_csv(path, cols, rows)


def set_results(cfg, rates):
    """Each arm's whole-set rows pass the given share of their cases (default none)."""
    rows, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    for r in rows:
        passed = int(int(r["cases"]) * rates.get(r["impl"], 0))
        r.update(passed=str(passed), dev=f"{passed}/{r['cases']}")
    tables.write_csv(cfg.results_path, header, rows)
    under_git(cfg.root)


def edit_implementation(cfg, arm, **cells):
    path = cfg.structure / "implementations.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["implementation_id"].rsplit(":", 1)[-1] == arm:
            r.update(cells)
    tables.write_csv(path, cols + [c for c in cells if c not in cols], rows)


def test_a_person_correction_counts_over_the_ai_and_a_rating_goes_stale_with_its_record(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}   # this project takes written evidence on trust
    rate(cfg, "shout", 0.25, judge="ai")
    assert tier_one.counted(cfg, METRIC, "shout")[0]["score"] == "0.25"
    rate(cfg, "shout", 0.75, judge="owner", by="the intent owner", evidence="decision d-1")
    rate(cfg, "shout", 0, judge="ai")
    rating, _ = tier_one.counted(cfg, METRIC, "shout")
    assert (rating["score"], rating["judge"], rating["role"]) == ("0.75", "human", "owner")
    corrected = tier_one.corrections(cfg, METRIC)
    assert corrected and all(c["ai"] == 0.25 and c["person"] == 0.75 and c["by"] == "the intent owner" for c in corrected)
    assert "AI chose 0.25" in tier_one.brief(cfg, METRIC, "shout") and "the intent owner chose 0.75" in tier_one.brief(cfg, METRIC, "shout")
    edit_implementation(cfg, "shout", description="Greets in capitals, now with an exclamation mark.")
    assert tier_one.counted(cfg, METRIC, "shout") == (None, "its tier 1 rating was of an earlier version of its specification; rate it again")
    with pytest.raises(ValueError):
        rate(cfg, "no-such-arm", 1)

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


def test_tier_one_passes_on_its_pass_level_or_the_owners_choice_and_only_a_passed_higher_tier_overrides_it(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    set_results(cfg, {"shout": 0})
    rate(cfg, "shout", 0.25, judge="owner", by="the owner", evidence="decision d-2")           # the owner rates it unlikely
    status = tiers.tier_status(cfg, SOLUTION, "shout")["shout"]
    assert status.passed is None and "no `pass:` level" in status.why                      # a failed tier 2 does not override it
    set_results(cfg, {"live": 1})
    status = tiers.tier_status(cfg, SOLUTION, "live")["live"]
    assert status.passed == 4 and "overridden by whole" in status.stages[0][2]           # no rating, but a passed higher tier overrides it
    edit_implementation(cfg, "greet", description="A greeting not built yet.")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    tier_one.choose(cfg, METRIC, "greet", "we build this one first", judge="ai", by="the AI acting as owner")   # a decision, not a rating
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0] and not tiers.tier_allowed(cfg, SOLUTION, 4, "greet")[0]
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    rate(cfg, "shout", 0.75, judge="owner", by="the owner", evidence="decision d-3")           # on balance at least Likely: the defined bar
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]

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
    assert any(line.startswith("S33") and "shout" in line for line in [*check.check(cfg), *check.check_all(cfg)[1]])
    before = archived.considered(cfg, SOLUTION)
    archive(cfg, "shout")
    assert archived.considered(cfg, SOLUTION) == before - 1
    assert not any(line.startswith(("S33", "S10")) for line in check.check(cfg))
    assert "shout" not in tiers.tier_status(cfg, SOLUTION)
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "shout")
    assert not allowed and "archived" in why
    archive(cfg, "live")
    assert any(line.startswith("S33") and "archived" in line for line in check.check(cfg))


def test_a_baseline_stays_under_consideration_but_is_never_proposed_as_selected(cfg):
    from esoi.structure.structure_check import check
    set_cascade(cfg, "whole [sample=full | real=no]")
    set_results(cfg, {"shout": 1, "live": 0})        # shout beats live
    assert any(line.startswith("S33") and "shout" in line for line in [*check.check(cfg), *check.check_all(cfg)[1]])   # shout should replace the selected live
    before = archived.considered(cfg, SOLUTION)
    edit_implementation(cfg, "shout", baseline="2026-12-14 kept only to measure against")
    assert archived.considered(cfg, SOLUTION) == before            # a baseline is still under consideration (not archived)
    lines = check.check(cfg)
    assert not any(line.startswith(("S33", "S10")) for line in lines), lines   # the baseline is never proposed as the selected one
    from esoi.optimization.leaderboard.archived import component_baseline
    assert component_baseline(cfg, "greet_a_person") == frozenset({"shout"})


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
    assert any("gone" in n for n in mine) and any("tier 2" in n for n in mine) and any("not rated" in n for n in mine)


def test_a_persons_rating_counts_with_who_and_evidence_and_a_named_verifier_can_refuse_it(cfg, tmp_path, monkeypatch):
    from esoi.optimization.leaderboard import provenance
    from esoi.structure.intent_registry import config as config_module
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    with pytest.raises(ValueError):
        rate(cfg, "greet", 1, judge="owner", by="anyone")                                   # no evidence of the person's words
    rate(cfg, "greet", 1, judge="owner", by="the owner", evidence="message of 2026-12-11")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                             # recorded human input counts by default
    rate(cfg, "shout", 0.5, judge="ai", by="a rater")
    assert provenance.counts(tier_one.read_ratings(cfg)) == {"person": 1, "ai": 1}      # who judged is tracked
    (tmp_path / "approvals_probe.py").write_text("def verify(config, row):\n    return (row['evidence'] == 'decision d-1', 'not a known decision')\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    cfg.source.write_text(cfg.source.read_text() + '\n[tier_one]\nverifier = "approvals_probe:verify"\n')
    cfg = config_module.load(cfg.source)
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # its verifier refuses the earlier rating
    with pytest.raises(ValueError):
        rate(cfg, "greet", 1, judge="owner", by="anyone", evidence="decision d-9")
    rate(cfg, "greet", 1, judge="owner", by="the owner", evidence="decision d-1")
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
        rate(cfg, "greet", 1, judge="owner", by="anyone", evidence="x")
    assert tier_one.verified(cfg, {"judge": "human", "by": "anyone", "evidence": "x"}) == (False, "the verifier answered 'no', not (True, why)")


def test_an_ai_acting_as_owner_decides_tier_one_and_a_person_overrides_it(cfg):
    cfg.tier_one = {}
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", role="owner", by="the AI acting as intent owner")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                             # the AI as owner rated it Likely
    rate(cfg, "greet", 0.25, judge="human", role="owner", by="the owner", evidence="message m-7")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # the person's override counts
    with pytest.raises(ValueError):
        tier_one.choose(cfg, METRIC, "shout", "it is good", judge="ai", role="rater", by="an AI rater")   # a rater does not decide

def test_a_gate_that_needs_a_persons_decision_never_takes_an_ais(cfg, tmp_path, monkeypatch):
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75 | by=human] > whole [sample=full | real=no | gate=all-pass]")
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_results(cfg, {"live": 1})
    tier_one.choose(cfg, METRIC, "greet", "build it", judge="ai", by="the AI acting as owner")
    rate(cfg, "greet", 1, judge="ai", role="owner", by="the AI acting as owner")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # by=human: no AI decision passes
    assert tiers.passed_tier(cfg, SOLUTION, "live") is None                              # nor do results stand in for the person
    tier_one.choose(cfg, METRIC, "greet", "build it", judge="human", by="the owner", evidence="decision d-5")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "shout", 1, judge="ai", role="owner", by="the AI acting as owner")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                              # the default: the AI decides as owner
    cfg.tier_one = {"owner": "human"}
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "shout")
    assert not allowed and "needs [tier_one] verifier" in why and tiers.passed_tier(cfg, SOLUTION, "shout") is None
    cfg.tier_one = {"owner": "human", "verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                         # the AI owner's rating no longer passes
    rate(cfg, "shout", 1, judge="human", role="rater", by="a reviewer", evidence="note n-1")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                         # a person's rater score is not the owner's decision
    rate(cfg, "shout", 0.75, judge="human", role="owner", by="the owner", evidence="decision d-6")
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
    rate(cfg, "greet", 1, judge="human", role="owner", by="anyone", evidence="x")
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "greet")
    assert not allowed and "needs [tier_one] verifier" in why
    assert tiers.passed_tier(cfg, SOLUTION, "greet") is None


def test_a_verifier_that_cannot_be_loaded_is_refused_up_front(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 1, judge="ai", role="owner", by="the AI acting as owner")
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


def test_a_scale_defines_every_value_and_a_bare_number_is_never_a_rating(cfg):
    from esoi.optimization.leaderboard import rating_scale
    from esoi.structure.structure_check import check
    custom = rating_scale.parse("checks rated 0 to 2; 0 means it fails every folder; 1 means about half; 2 means every folder")
    assert custom.values == [0, 1, 2] and custom.position(1) == 0.5
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse("rated from 0 to 10")                                          # no value's meaning is written
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse("0 means it fails; 1 means it passes")                          # no scope: what is rated, within what bounds
    scoped = rating_scale.parse("scope: the whole greeting as a visitor reads it; 0 means unreadable; 1 means clear")
    assert scoped.construct == "the whole greeting as a visitor reads it" and "Construct (what is judged): the whole greeting" in scoped.text()
    with pytest.raises(rating_scale.ScaleError):
        tier_one.record(cfg, METRIC, "greet", 0.8, judge="ai")                            # a number is not an answer
    set_cascade(cfg, "idea [kind=idea | scale=rated from 0 to 10] > whole [sample=full | real=no | gate=all-pass]")
    assert any(line.startswith("S32") and "does not define its values" in line for line in check.check(cfg))
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    row = rate(cfg, "greet", 0.75)
    assert all(a["meaning"] and a["reason"] and a["scope"] for a in __import__("json").loads(row["answers"]))  # meaning, reason and scope kept
    rows, header = tables.read_csv(tier_one.ratings_path(cfg)), tables.read_header(tier_one.ratings_path(cfg))
    rows.append(dict(rows[-1], score="1", answers=""))                                    # a bare number written into the file
    tables.write_csv(tier_one.ratings_path(cfg), header, rows)
    assert tier_one.counted(cfg, METRIC, "greet")[0]["score"] == "0.75"                  # it never counts


def test_an_older_ratings_file_gains_the_new_columns_and_keeps_its_rows(cfg):
    path = tier_one.ratings_path(cfg)
    path.write_text("date,metric_id,impl,score,judge,by,note,spec_sha\n2026-12-01,m,a,0.5,ai,x,,abc\n")
    rate(cfg, "greet", 1, judge="ai", role="owner", by="the AI acting as owner")
    rows = tier_one.read_ratings(cfg)
    assert path.read_text().splitlines()[0] == ",".join(tier_one.RATING_FIELDS) and len(rows) == 2
    assert rows[-1]["answers"] and rows[0]["impl"] == "a"


def test_a_scale_that_cannot_tell_implementations_apart_is_found(cfg):
    from esoi.structure.structure_check import check
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", role="owner", by="the AI acting as owner")
    rate(cfg, "shout", 0.75, judge="ai", role="owner", by="the AI acting as owner")
    assert tier_one.undistinguished(cfg, registry.load(cfg)) == [(METRIC, ("greet", "shout"))]
    assert any(line.startswith("S63 greeting-pass-rate") for line in check.findings(cfg)) if hasattr(check, "findings") else True
    rate(cfg, "shout", 0.25, judge="ai", role="owner", by="the AI acting as owner")
    assert tier_one.undistinguished(cfg, registry.load(cfg)) == []


def test_a_scale_states_its_construct_object_domain_and_why_its_levels(cfg):
    from esoi.optimization.leaderboard import rating_scale
    full = ("construct: fit of a greeting; object: one greeting; domain: its text only; levels because: fit or not is the only distinction; "
            "0 means unfit; 1 means fit")
    scale = rating_scale.parse(full)
    assert (scale.construct, scale.object, scale.domain) == ("fit of a greeting", "one greeting", "its text only") and rating_scale.problem(full) == ""
    assert "object, domain, levels because" in rating_scale.problem("fit of a greeting; 0 means unfit; 1 means fit")   # S32 asks for them
    text = rating_scale.parse("default").text()
    assert "Construct (what is judged)" in text and "Domain (what counts" in text and "Why these levels" in text and "n/a (not scored)" in text
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse(full + "; something stray")                                       # a scale is read exactly or not at all
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse(full + "; 1.0 means fit again")                                   # a value defined twice
    reversed_scale = rating_scale.parse(full.replace("levels because", "direction: lower is better; levels because"))
    assert reversed_scale.position(0) == 1.0 and reversed_scale.position(1) == 0.0          # the direction is stated, never assumed
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse("default; pass: 0.6")                                              # the bar is a defined level

def test_reliability_is_chance_corrected_agreement_with_blind_ratings(cfg):
    from esoi.optimization.leaderboard import rating_scale
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", role="owner", by="the AI acting as owner")
    rate(cfg, "greet", 0.25, judge="human", role="owner", by="the owner", evidence="message m-1")    # an override seen after the AI's: not blind
    assert tier_one.agreement(cfg) == {}
    rate(cfg, "shout", 0.5, judge="ai", role="owner", by="the AI acting as owner")
    rate(cfg, "shout", 0.5, judge="human", role="rater", by="a second rater", evidence="blind sheet b-1", blind=True)
    kappa, n = tier_one.agreement(cfg)[METRIC]
    assert n == len(tier_one.asked_for(cfg, registry.load(cfg), tier_one.metric_row(registry.load(cfg), METRIC)))
    scale = rating_scale.parse("default")
    assert agreement.weighted_kappa([(0, 0), (0.5, 0.5), (1, 1), (0.25, 0.25)], scale) == 1.0
    assert agreement.weighted_kappa([(0, 1), (1, 0), (0.25, 0.75), (0.75, 0.25)], scale) < 0

def test_a_rating_with_other_questions_or_weights_than_the_metrics_never_counts(cfg):
    import json as json_module
    from esoi.optimization.leaderboard import rating_scale
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    row = rate(cfg, "greet", 0.5, judge="ai", role="owner", by="the AI acting as owner")
    forged = [dict(question="Is it good?", question_id="is-it-good", weight=5, level=1.0, meaning="x", reason="I say so", scope="")]
    rows, header = tables.read_csv(tier_one.ratings_path(cfg)), tables.read_header(tier_one.ratings_path(cfg))
    rows.append(dict(row, score="1", answers=json_module.dumps(forged)))
    tables.write_csv(tier_one.ratings_path(cfg), header, rows)
    assert tier_one.counted(cfg, METRIC, "greet")[0]["score"] == "0.5"                  # the forged row is not the metric's questions
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    scale = rating_scale.parse("default")
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.answer(scale, "q", -4, 0, "a negative weight")


def test_not_applicable_is_unscored_and_all_not_applicable_gives_no_number(cfg):
    from esoi.optimization.leaderboard import rating_scale
    scale = rating_scale.parse("default")
    given = rating_scale.answers(scale, [("a", 0.5), ("b", 0.5)], [(1, "commits to it"), ("n/a", "the specifications say nothing")])
    assert rating_scale.score(scale, given) == 1.0 and not given[1].scored
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.score(scale, rating_scale.answers(scale, [("a", 1.0)], [("n/a", "nothing to go on")]))


def test_validity_is_the_rank_correlation_of_tier_one_with_what_the_implementations_passed(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.25] > whole [sample=full | real=no | gate=all-pass] > more [sample=full | real=yes | tier=4 | gate=all-pass]")
    set_results(cfg, {"live": 1, "greet": 1})
    for arm, level in (("live", 1), ("greet", 0.75), ("shout", 0.25)):
        rate(cfg, arm, level, judge="ai", role="owner", by="the AI acting as owner")
    rho, n = tiers.validity(cfg, SOLUTION)
    assert n == 2 and rho is None      # greet never ran above tier 1, so only live and shout count, and two say nothing: untested


def test_the_docs_level_table_is_the_codes():
    from esoi.optimization.leaderboard import rating_scale
    from pathlib import Path
    doc = (Path(__file__).resolve().parents[3] / "docs" / "explanation" / "choosing-by-metric.md").read_text()
    for value, meaning in rating_scale.parse("default").levels:
        assert f"| {value:g} | {meaning[0].upper() + meaning[1:]}. |" in doc, (value, meaning)


def test_a_persons_later_rating_undoes_an_ais_choice_and_a_choice_over_a_failing_rating_is_listed(cfg):
    from esoi.structure.structure_check import check
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.25, judge="ai", role="owner", by="the AI acting as owner")
    row = tier_one.choose(cfg, METRIC, "greet", "good enough", judge="ai", by="the AI acting as owner")
    assert row["note"].startswith(tier_one.OVERRIDES) and tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    rate(cfg, "greet", 0.25, judge="human", role="owner", by="the owner", evidence="message m-9")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # the person's later rating undoes the AI's choice


def test_not_applicable_never_passes_and_the_floor_is_not_averaged_away(cfg):
    from esoi.optimization.leaderboard import rating_scale
    scale = rating_scale.parse("default; pass: 0.75; floor: 0.5")
    asked = [("purpose", 0.5), ("problem", 0.25), ("ideal", 0.25)]
    hidden_zero = rating_scale.answers(scale, asked, [(1, "a"), (0, "nothing in it"), (1, "b")])
    assert rating_scale.score(scale, hidden_zero) >= 0.75 and not rating_scale.passes(scale, hidden_zero)[0]   # the floor holds
    unjudged = rating_scale.answers(scale, asked, [(1, "a"), ("n/a", "too little"), ("n/a", "too little")])
    met, why = rating_scale.passes(scale, unjudged)
    assert not met and "cannot judge" in why
    assert rating_scale.passes(scale, rating_scale.answers(scale, asked, [(0.75, "a"), (0.75, "b"), (0.75, "c")]))[0]


def test_a_metrics_metric_brief_shows_the_runs_its_domain_names(cfg):
    import csv as csv_module
    path = cfg.structure / "metrics.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    fit = {c: "" for c in cols}
    fit.update(metric_id="fit", name="Fit", purpose="p", record="r", solution_ids="greet-a-person",
               cascading_conditionals="idea [kind=idea | scale=metric-fit]")
    tables.write_csv(path, cols + ["measures_metric_ids"], rows + [dict(fit, measures_metric_ids=METRIC)])
    text = tier_one.brief(cfg, "fit", METRIC)
    assert "Recorded runs of the metric rated" in text and "cases, sample" in text


def test_case_kinds_ask_one_question_per_kind_weighted_by_share(cfg):
    from esoi.optimization.leaderboard import rating_scale
    scale_text = ("construct: how many cases a proposal would pass; object: the cases of one kind; domain: the proposal; levels because: share "
                  "of cases; 0 means none; 1 means some; 2 means all; questions: case kinds; weights because: share of cases; pass: 1")
    set_cascade(cfg, f"idea [kind=idea | scale={scale_text}] > whole [sample=full | real=no | gate=all-pass]")
    loaded = registry.load(cfg)
    asked = tier_one.asked_for(cfg, loaded, tier_one.metric_row(loaded, METRIC))
    assert asked and all(qid.startswith("kind:") for qid, _, _ in asked) and abs(sum(w for _, _, w in asked) - 1) < 1e-3


def test_the_remembered_state_sees_a_second_edit_to_a_changed_file(cfg):
    import subprocess
    root = cfg.root
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run(["git", "-c", "user.email=a@b.c", "-c", "user.name=a", "commit", "-q", "-m", "init"], cwd=root, check=True)
    target = next(p for p in root.rglob("*.py") if "evaluation" not in str(p))
    target.write_text(target.read_text() + "\n# one\n")
    first = tiers.tree_state(cfg)
    target.write_text(target.read_text() + "# two\n")                                    # git status shows " M" both times
    assert tiers.tree_state(cfg) != first
    (root / "untracked_note.py").write_text("x = 1\n")
    second = tiers.tree_state(cfg)
    (root / "untracked_note.py").write_text("x = 2\n")
    assert tiers.tree_state(cfg) != second


def test_a_multi_question_pass_needs_a_floor_and_a_blind_second_ai_rater_counts_for_reliability(cfg):
    from esoi.optimization.leaderboard import rating_scale
    assert "no `floor:`" in rating_scale.problem("default; pass: 0.75") and rating_scale.problem("metric-fit") == ""
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75; floor: 0.5] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", role="owner", by="the AI acting as owner")
    rate(cfg, "greet", 0.75, judge="ai", role="rater", by="a second AI, blind", blind=True)
    kappa, n = tier_one.agreement(cfg)[METRIC]
    assert n == len(tier_one.asked_for(cfg, registry.load(cfg), tier_one.metric_row(registry.load(cfg), METRIC)))
    edit_implementation(cfg, "greet", description="Changed after it was rated.")
    assert any(arm == "greet" and "earlier version" in why for _, arm, why in tier_one.stopped_counting(cfg, registry.load(cfg)))


def test_a_blind_or_rater_judgement_never_decides(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75; floor: 0.5] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", by="the AI acting as owner")
    rate(cfg, "greet", 0, judge="ai", role="rater", by="a second AI, blind", blind=True)
    rate(cfg, "greet", 0, judge="ai", role="rater", by="an AI rater")
    assert tier_one.counted(cfg, METRIC, "greet")[0]["score"] == "0.75"                  # the owner's rating is the one that counts
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "greet")
    assert not allowed and "held" in why                                                 # yet the newer blind dissent holds it


def test_the_documented_person_override_counts_and_a_newer_blind_dissent_holds_tier_one(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75; floor: 0.5] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", by="the AI acting as owner")
    loaded = registry.load(cfg)
    asked = tier_one.asked_for(cfg, loaded, tier_one.metric_row(loaded, METRIC))
    tier_one.record(cfg, METRIC, "greet", [(0.25, "too thin")] * len(asked), judge="human", by="the owner", evidence="message m-3")   # no role named
    assert tier_one.read_ratings(cfg)[-1]["role"] == "owner" and not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]
    rate(cfg, "shout", 0.75, judge="ai", by="the AI acting as owner")
    rate(cfg, "shout", 0.25, judge="ai", role="rater", by="a second AI", blind=True)
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "shout")
    assert not allowed and "blind rating" in why                                         # held until the owner answers it
    rate(cfg, "shout", 0.75, judge="ai", by="the AI acting as owner")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                         # re-recording without answering it lifts nothing
    rate(cfg, "shout", 0.75, judge="ai", by="the AI acting as owner", answering="a second AI: its case is covered by the specification")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]
    rate(cfg, "shout", 0.25, judge="human", role="rater", by="the owner, blind", evidence="sheet s-1", blind=True)   # no higher tier passes for shout
    rate(cfg, "shout", 0.75, judge="ai", by="the AI acting as owner", answering="the owner, blind: not so")
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "shout")
    assert not allowed and "only a person's judgement lifts" in why                    # an AI cannot brush aside a person's dissent
    rate(cfg, "shout", 0.75, judge="human", by="the owner", evidence="message m-4", answering="the owner, blind: on reflection it holds")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "shout")[0]                              # a person's judgement answers it
    from esoi.optimization.leaderboard import tier_one as t1
    assert any(name == "default" and human < t1.KAPPA_EVIDENCE and ai >= 1 for name, human, ai in t1.unreliable_untested(cfg, registry.load(cfg)))
    with pytest.raises(ValueError):
        rate(cfg, "greet", 0.25, judge="ai", role="rater", blind=True)                   # a blind rating names who rated it


def test_an_ais_explicit_choice_cannot_get_past_a_persons_blind_no(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75; floor: 0.5] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", by="the AI acting as owner")
    rate(cfg, "greet", 0.25, judge="human", role="rater", by="the owner, blind", evidence="sheet s-2", blind=True)
    row = tier_one.choose(cfg, METRIC, "greet", "keep it", judge="ai", by="the AI acting as owner")
    assert row["note"].startswith(tier_one.OVERRIDES)                                     # the choice says what it overrides
    allowed, why = tiers.tier_allowed(cfg, SOLUTION, 2, "greet")
    assert not allowed and "only a person's judgement lifts" in why
    tier_one.choose(cfg, METRIC, "greet", "keep it, having read the blind no", judge="human", by="the owner", evidence="decision d-7")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]


def test_an_owners_choice_that_names_a_second_ais_dissent_answers_it(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75; floor: 0.5] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", by="the AI acting as owner")
    rate(cfg, "greet", 0.25, judge="ai", role="rater", by="a second AI", blind=True)
    tier_one.choose(cfg, METRIC, "greet", "keep it", judge="ai", by="the AI acting as owner")
    assert not tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]                         # a choice that does not name it answers nothing
    tier_one.choose(cfg, METRIC, "greet", "keep it", judge="ai", by="the AI acting as owner", answering="a second AI: the gap it names is a detail")
    assert tiers.tier_allowed(cfg, SOLUTION, 2, "greet")[0]


TWO_AREAS = ("construct: how well the greeting greets; object: one greeting; domain: its text only; levels because: three levels separate keep, mend and rewrite; "
             "direction: higher is better; 0 (Bad) means it fails; 0.5 (Fair) means it half works; 1 (Good) means it works; n/a (Unknown) means nothing to judge; "
             "questions: Does it name the person? = 0.5, Is it short? = 0.5; weights because: both matter equally; areas: Naming, Brevity; "
             "0 for Naming (No name) means it never names the person; 0.5 for Naming (Some names) means it names some; 1 for Naming (Names all) means it names everyone; "
             "0 for Brevity (Long) means it rambles; 0.5 for Brevity (Medium) means it runs on a bit; 1 for Brevity (Tight) means no word could go; "
             "pass: 0.5; floor: 0.5")


def test_a_scale_names_every_value_or_none_and_keeps_phrases_of_several_words():
    from esoi.optimization.leaderboard import rating_scale
    scale = rating_scale.parse(TWO_AREAS)
    assert [scale.phrase(v) for v in scale.values] == ["Bad", "Fair", "Good"] and scale.phrase("n/a") == "Unknown"
    assert scale.phrase(1, "Brevity") == "Tight" and scale.phrase(1, "Naming") == "Names all"
    base = "construct: c; object: o; domain: d; levels because: l; "
    assert rating_scale.parse(base + "0 (No spare word) means a; 1 (Full) means b").phrase(0) == "No spare word"
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse(base + "0 (Bad) means a; 1 means b")                       # a mix of phrased and unphrased values
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse(base + "0 (Bad) means a; 1 (Good) means b; n/a means nothing")
    plain = rating_scale.parse("default")
    assert plain.phrase(0) == "" and plain.areas == () and "0: " in plain.text()


def test_areas_are_one_per_question_and_an_area_defines_every_scored_value_or_none():
    from esoi.optimization.leaderboard import rating_scale
    for bad in (TWO_AREAS.replace("areas: Naming, Brevity", "areas: Naming"),                          # a count that differs
                TWO_AREAS.replace("areas: Naming, Brevity", "areas: Naming, Naming"),                  # a duplicate
                TWO_AREAS.replace("0 for Brevity (Long) means it rambles; ", ""),                       # an area short of a value
                TWO_AREAS.replace("1 for Brevity (Tight)", "0.75 for Brevity (Tight)"),                 # a value the base does not define
                TWO_AREAS.replace("1 for Brevity (Tight)", "1 for Length (Tight)"),                     # an undeclared area
                TWO_AREAS.replace("0 for Brevity (Long) means it rambles; ", "0 for Brevity (Long) means it rambles; 0 for Brevity (Long) means again; "),
                TWO_AREAS.replace("0.5 for Brevity (Medium)", "0.5 for Brevity"),                      # some phrases and not others
                "construct: c; object: o; domain: d; levels because: l; 0 means a; 1 means b; areas: One"):   # areas with no questions
        with pytest.raises(rating_scale.ScaleError):
            rating_scale.parse(bad)
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse("default; areas: One")
    with pytest.raises(rating_scale.ScaleError):
        rating_scale.parse("construct: c; object: o; domain: d; levels because: l; 0 means a; 1 means b; questions: cases; areas: One")


def test_a_meaning_is_the_areas_own_else_the_base_and_an_answer_keeps_it():
    from esoi.optimization.leaderboard import rating_scale
    scale = rating_scale.parse(TWO_AREAS)
    assert scale.meaning(1, "Naming") == "it names everyone" and scale.meaning(1) == "it works" and scale.meaning("n/a", "Naming") == "nothing to judge"
    with pytest.raises(rating_scale.ScaleError):
        scale.meaning(1, "Colour")
    given = rating_scale.answers(scale, [("a", 0.5), ("b", 0.5)], [(1, "all named"), (0.5, "a bit long")])
    assert [(a.area, a.meaning, a.phrase) for a in given] == [("Naming", "it names everyone", "Names all"), ("Brevity", "it runs on a bit", "Medium")]
    assert given[0].as_dict()["area"] == "Naming" and given[0].as_dict()["phrase"] == "Names all"
    text = scale.text()
    assert "- 1 Good: it works" in text and "Levels for Naming (question 1: Does it name the person?):" in text and "- 0 Long: it rambles" in text
    assert "level 0.5 Fair (it half works)" in text
    assert rating_scale.problem(TWO_AREAS) == ""


def test_a_scale_of_several_questions_needs_areas_phrases_and_every_area_defined():
    from esoi.optimization.leaderboard import rating_scale
    base = "construct: c; object: o; domain: d; levels because: l; questions: Q1 = 0.5, Q2 = 0.5; weights because: w; pass: 1; floor: 1; "
    assert "areas:" in rating_scale.problem(base + "0 (Bad) means a; 1 (Good) means b") and "share one base" in rating_scale.problem(base + "0 means a; 1 means b")
    assert "phrase for every base value" in rating_scale.problem(base + "areas: A, B; 0 means a; 1 means b")
    lacking = base + "areas: A, B; 0 (Bad) means a; 1 (Good) means b; 0 for A (x) means a; 1 for A (y) means b"
    assert "every scored value of B" in rating_scale.problem(lacking)
    assert "phrase for every value of B" in rating_scale.problem(lacking + "; 0 for B means a; 1 for B means b")
    assert rating_scale.problem("specification-quality") == "" and rating_scale.problem("default") == "" and rating_scale.problem("metric-fit") == ""
    one = "construct: c; object: o; domain: d; levels because: l; questions: Only? = 1; weights because: w; 0 means a; 1 means b; pass: 1"
    assert rating_scale.problem(one) == ""


def set_scale(cfg, scale_text):
    set_cascade(cfg, f"idea [kind=idea | scale={scale_text}] > whole [sample=full | real=no | gate=all-pass]")


def test_an_answer_stores_its_areas_meaning_and_rewriting_one_areas_meaning_stops_the_ratings_that_answered_it(cfg):
    import json
    set_scale(cfg, TWO_AREAS)
    row = tier_one.record(cfg, METRIC, "greet", [(1, "names all"), (0.5, "a bit long")], role="owner")
    stored = json.loads(row["answers"])
    assert [(a["area"], a["meaning"]) for a in stored] == [("Naming", "it names everyone"), ("Brevity", "it runs on a bit")]
    assert tier_one.counted(cfg, METRIC, "greet")[0] is not None
    set_scale(cfg, TWO_AREAS.replace("it names everyone", "it names the person asked for"))
    assert tier_one.counted(cfg, METRIC, "greet")[0] is None
    assert tier_one.stopped_counting(cfg, registry.load(cfg))
    set_scale(cfg, TWO_AREAS.replace("it runs on a bit", "it runs on a little"))
    assert tier_one.counted(cfg, METRIC, "greet")[0] is None                              # the other area's rewrite stops it too
    set_scale(cfg, TWO_AREAS)
    assert tier_one.counted(cfg, METRIC, "greet")[0] is not None
    assert "Levels for Naming" in tier_one.brief(cfg, METRIC, "greet")


def test_a_withdrawal_cancels_the_earlier_rows_of_its_kind_and_a_later_row_counts_again(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.25, judge="ai", role="owner", by="the AI acting as owner")
    rate(cfg, "greet", 0.75, judge="human", role="owner", by="the owner", evidence="message m-1")
    assert tier_one.judgement(cfg, METRIC, "greet")[0]["score"] == "0.75"
    for blank in ({"reason": ""}, {"reason": "  "}):
        with pytest.raises(ValueError):
            tier_one.withdraw(cfg, METRIC, "greet", judge="human", by="the owner", evidence="message m-2", **blank)
    with pytest.raises(ValueError):
        tier_one.withdraw(cfg, METRIC, "greet", "I changed my mind", judge="human")             # a person's withdrawal needs by and evidence
    row = tier_one.withdraw(cfg, METRIC, "greet", "I rated too fast", judge="human", by="the owner", evidence="message m-2")
    assert row["decision"] == "withdraw" and row["note"] == "I rated too fast"
    found = tier_one.judgement(cfg, METRIC, "greet")[0]
    assert (found["judge"], found["score"]) == ("ai", "0.25")                                   # as if the person had never judged
    assert tier_one.counted(cfg, METRIC, "greet")[0]["judge"] == "ai"
    rate(cfg, "greet", 1, judge="human", role="owner", by="the owner", evidence="message m-3")
    assert tier_one.judgement(cfg, METRIC, "greet")[0]["score"] == "1"                          # a later row counts again


def test_a_person_withdrawing_a_choice_leaves_the_ais_newest_rating_and_the_ai_may_withdraw_too(cfg):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.5, judge="ai", role="owner", by="the AI acting as owner")
    tier_one.choose(cfg, METRIC, "greet", "good enough", judge="human", by="the owner", evidence="message m-4")
    assert tier_one.chosen(cfg, METRIC, "greet")["judge"] == "human"
    tier_one.withdraw(cfg, METRIC, "greet", "not good enough", judge="human", by="the owner", evidence="message m-5")
    assert tier_one.chosen(cfg, METRIC, "greet") is None
    assert tier_one.judgement(cfg, METRIC, "greet")[0]["score"] == "0.5"
    tier_one.withdraw(cfg, METRIC, "greet", "rate it again", judge="ai", by="the AI acting as owner")
    found, why = tier_one.judgement(cfg, METRIC, "greet")
    assert found is None and "withdrawn" in why


def under_a_parent(monkeypatch, cfg, parent="parent-intent"):
    """The greeting specifications belong to the top intent of this repository; make a parent intent above it for the perspective tests."""
    loaded = registry.load(cfg)
    own = tier_one.own_intent(tier_one.metric_row(loaded, METRIC), tier_one.rated_spec(loaded, tier_one.metric_row(loaded, METRIC), "greet", cfg))
    monkeypatch.setattr(tier_one, "intent_parents", lambda config: {own: parent, parent: ""})
    return own


def test_a_rating_is_made_from_an_intents_perspective_blank_means_the_records_own(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    row = rate(cfg, "greet", 0.75, judge="ai", role="owner", by="the AI acting as owner")
    assert row["perspective"] == ""
    text = tier_one.brief(cfg, METRIC, "greet")
    line = text.splitlines()[2]
    assert line.startswith("You are rating as the owner of intent ") and "(Consistent greetings): Every person is greeted by their own name." in line
    assert text.splitlines()[1].startswith("Metric: ")
    with pytest.raises(ValueError) as refused:
        rate(cfg, "greet", 0.5, judge="ai", role="owner", perspective="some-other-intent")
    assert "allowed" in str(refused.value)


def test_a_parent_intents_perspective_overrides_a_newer_own_rating_but_not_a_persons(cfg, monkeypatch):
    cfg.tier_one = {"verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    own = under_a_parent(monkeypatch, cfg)
    rate(cfg, "greet", 0.25, judge="ai", role="owner", by="the AI acting as owner", perspective="parent-intent")
    assert tier_one.read_ratings(cfg)[-1]["perspective"] == "parent-intent"
    rate(cfg, "greet", 1, judge="ai", role="owner", by="the AI acting as owner", perspective=own)      # naming the own intent stores blank
    assert tier_one.read_ratings(cfg)[-1]["perspective"] == ""
    assert tier_one.judgement(cfg, METRIC, "greet")[0]["score"] == "0.25"                              # the parent's, though older
    assert "intent parent-intent" in tier_one.brief(cfg, METRIC, "greet", perspective="parent-intent")
    rate(cfg, "greet", 0.75, judge="human", role="owner", by="the owner", evidence="message m-7")
    assert tier_one.judgement(cfg, METRIC, "greet")[0]["score"] == "0.75"                              # a person's own rating still wins
    with pytest.raises(ValueError):
        rate(cfg, "greet", 0.5, judge="ai", role="owner", perspective="not-above-it")


def test_a_withdrawal_at_the_parent_perspective_cancels_an_earlier_own_row_but_not_the_reverse(cfg, monkeypatch):
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    under_a_parent(monkeypatch, cfg)
    rate(cfg, "greet", 0.5, judge="ai", role="owner", by="the AI acting as owner")
    rate(cfg, "greet", 0.25, judge="ai", role="owner", by="the AI acting as owner", perspective="parent-intent")
    tier_one.withdraw(cfg, METRIC, "greet", "the parent rethinks", judge="ai", by="the AI acting as owner", perspective="parent-intent")
    assert tier_one.judgement(cfg, METRIC, "greet")[0] is None                                          # both earlier rows are cancelled
    rate(cfg, "greet", 0.5, judge="ai", role="owner", by="the AI acting as owner")
    rate(cfg, "greet", 0.25, judge="ai", role="owner", by="the AI acting as owner", perspective="parent-intent")
    tier_one.withdraw(cfg, METRIC, "greet", "the child steps back", judge="ai", by="the AI acting as owner")   # own perspective: lower
    assert tier_one.judgement(cfg, METRIC, "greet")[0]["score"] == "0.25"


def test_an_older_ratings_file_without_the_perspective_column_still_reads_and_is_rewritten(cfg):
    set_cascade(cfg, "idea [kind=idea | scale=default; pass: 0.75] > whole [sample=full | real=no | gate=all-pass]")
    rate(cfg, "greet", 0.75, judge="ai", role="owner", by="the AI acting as owner")
    path = tier_one.ratings_path(cfg)
    rows, header = tables.read_csv(path), [c for c in tables.read_header(path) if c != "perspective"]
    tables.write_csv(path, header, rows)
    assert "perspective" not in path.read_text().splitlines()[0]
    assert tier_one.judgement(cfg, METRIC, "greet")[0]["score"] == "0.75"
    rate(cfg, "greet", 1, judge="ai", role="owner", by="the AI acting as owner")
    assert "perspective" in path.read_text().splitlines()[0] and len(tier_one.read_ratings(cfg)) == 2
