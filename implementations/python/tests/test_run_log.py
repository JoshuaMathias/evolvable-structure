"""The iterative use of metrics: every run is saved, an unrecorded run stops at the first failure, only the failing cases are rerun,
a recorded run counts first answers, and a later stage reuses the cases an earlier one ran."""
import importlib

import pytest

from esoi.optimization.leaderboard import cascade_stages, results_log, rival_decisions, stage_standings
from esoi.optimization.when_metrics_are_run import run_log
from esoi.optimization.leaderboard import case_identity
from esoi.optimization.measurement_harness import component_folder, record_result
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import code_provenance, stale_reasons
from esoi.optimization.when_metrics_are_run import paid_gating
from esoi.optimization.measurement_harness import run_component
from esoi.optimization.measurement_harness import run_errors
from esoi.structure.intent_registry.config import Config

BUILD = ('def build(meter):\n    def run(kind, args):\n        meter.record()\n        return {"n": args["n"] if args["n"] != 2 '
         'else (2 if __import__("os").environ.get("ESOI_TEST_B") == "1" else 0)}\n    return run\n')


def make(tmp_path, name):
    comp = tmp_path / "evaluation" / "components" / name
    (comp / "impls").mkdir(parents=True)
    for init in (comp / "__init__.py", comp / "impls" / "__init__.py"):
        init.write_text("")
    (comp / "score.py").write_text("from esoi import expect\n\n\ndef score_case(fn, case):\n    return expect.score_kind_case(fn, case)\n")
    (comp / "impls" / "live.py").write_text(BUILD)
    cases = ",".join(f'{{"id": "C{i}", "kind": "k", "args": {{"n": {i}}}, "expect": {{"eq": {{"n": {i}}}}}}}' for i in (1, 2, 3))
    (comp / "cases.json").write_text(f"[{cases}]")
    component_folder.prepare_path(Config(root=tmp_path, package="nopkg"))
    return Config(root=tmp_path, package="nopkg"), importlib.import_module(f"{name}.score").score_case


def run(cfg, score, name, *flags, monkeypatch=None):
    lines = []
    summary, rows = run_component.run_component(name, score, ["--impl", "live", *flags], cfg, lines.append)
    return summary, rows, lines


def entries(cfg, kind):
    return [e for e in run_log.read(cfg.root / cfg.runs_log) if e["kind"] == kind]


def test_an_unrecorded_run_stops_at_the_first_failure_and_still_saves_what_it_scored(tmp_path, monkeypatch):
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    cfg, score = make(tmp_path, "rl_stop")
    summary, rows, lines = run(cfg, score, "rl_stop")
    assert [r["id"] for r in rows] == ["C1", "C2"] and summary["passed"] == 1
    assert [e["case_id"] for e in entries(cfg, "case")] == ["C1", "C2"]
    assert entries(cfg, "end")[0]["status"].startswith("stopped")
    assert not cfg.results_path.exists()   # saved in the run log, never in the results the leaderboard reads
    assert any("run the same command again" in line for line in lines)
    _, rows, _ = run(cfg, score, "rl_stop", "--only", "C1", "--keep-going")
    assert len(rows) == 1


def test_keep_going_and_record_run_every_case(tmp_path, monkeypatch):
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    cfg, score = make(tmp_path, "rl_all")
    _, rows, _ = run(cfg, score, "rl_all", "--keep-going")
    assert len(rows) == 3
    cfg2, score2 = make(tmp_path / "second", "rl_all2") if (tmp_path / "second").mkdir() is None else (None, None)
    _, rows, _ = run(cfg2, score2, "rl_all2", "--record")
    assert len(rows) == 3 and cfg2.results_path.exists()


def test_a_budget_abort_keeps_the_cases_scored_before_it(tmp_path):
    cfg, score = make(tmp_path, "rl_budget")
    with pytest.raises(paid_gating.BudgetExceeded):
        run(cfg, score, "rl_budget", "--max-calls", "1")
    assert [e["case_id"] for e in entries(cfg, "case")] == ["C1"]
    assert entries(cfg, "end")[0]["status"] == "stopped: BudgetExceeded"


def test_the_plain_command_takes_the_failing_case_first(tmp_path, monkeypatch):
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    cfg, score = make(tmp_path, "rl_failed")
    run(cfg, score, "rl_failed")   # stops at C2
    _, rows, lines = run(cfg, score, "rl_failed")   # a plain run takes the failing case first, and says why
    assert [r["id"] for r in rows] == ["C2"] and any("Next: C2, because it has never passed" in line for line in lines)
    with pytest.raises(run_errors.RunError, match="drop --only"):
        run(cfg, score, "rl_failed", "--failed", "--only", "C1")
    _, rows, _ = run(cfg, score, "rl_failed", "--failed")
    assert [r["id"] for r in rows] == ["C2"] and not rows[0]["ok"]
    monkeypatch.setenv("ESOI_TEST_B", "1")
    _, rows, _ = run(cfg, score, "rl_failed", "--failed")
    assert rows[0]["ok"]
    _, rows, _ = run(cfg, score, "rl_failed")   # C2 has failed, so it is asked for a second pass; C1 is settled
    assert [r["id"] for r in rows] == ["C2", "C3"]
    with pytest.raises(run_errors.RunError, match="nothing to rerun"):
        run(cfg, score, "rl_failed", "--failed")


def test_a_recorded_run_counts_the_first_answer_of_each_case_and_says_when_nothing_is_new(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, "rl_first")
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setenv("ESOI_TEST_B", "0")
    run(cfg, score, "rl_first")      # stops at C2
    monkeypatch.setenv("ESOI_TEST_B", "1")
    _, rows, _ = run(cfg, score, "rl_first", "--failed")      # trying again is a way to see progress
    assert [r["ok"] for r in rows] == [True]
    whole, _, lines = run(cfg, score, "rl_first", "--record", "--keep-going", "every one", "--force", "run-past-unsolved-failures: C2 varies")
    assert whole["passed"] == 2 and whole["model_calls"] == 3 and any("a later try on this version passed: C2" in line for line in lines)
    held = cfg.results_path.read_text()
    _, _, lines = run(cfg, score, "rl_first", "--record")
    assert cfg.results_path.read_text() == held and "Nothing new to record" in lines[-1] and "`--fresh --force" in lines[-1] and "about 3 model calls" in lines[-1]
    fresh, _, lines = run(cfg, score, "rl_first", "--fresh", "--record", "--force", "repeat-settled-cases: how much it varies", "--force", "run-past-unsolved-failures: how much it varies")
    assert fresh["passed"] == 3 and any("--fresh runs 3 cases again: about 3 model calls" in line for line in lines)
    assert "Nothing new" in run(cfg, score, "rl_first", "--record")[2][-1]


def test_an_interrupted_fresh_run_is_taken_up_where_it_stopped_and_not_mixed_with_the_run_before(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, "rl_round")
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setenv("ESOI_TEST_B", "1")
    assert run(cfg, score, "rl_round", "--record")[0]["passed"] == 3
    monkeypatch.setenv("ESOI_TEST_B", "0")
    with pytest.raises(paid_gating.BudgetExceeded):
        run(cfg, score, "rl_round", "--fresh", "--record", "--keep-going", "all", "--force", "repeat-settled-cases: noise", "--force", "run-past-unsolved-failures: noise", "--max-calls", "2")
    second, _, lines = run(cfg, score, "rl_round", "--record", "--keep-going", "the rest", "--force", "repeat-settled-cases: noise", "--force", "run-past-unsolved-failures: noise")
    assert second["passed"] == 2 and sum("reused" in line for line in lines) == 2


def test_a_later_stage_reuses_cases_run_for_the_same_code_and_reruns_them_after_a_change(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_TEST_B", "1")
    cfg, score = make(tmp_path, "rl_reuse")
    version = ["abc1234"]
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: version[0])
    first, _, _ = run(cfg, score, "rl_reuse", "--sample", "1", "--record")
    assert first["model_calls"] == 1
    second, rows, lines = run(cfg, score, "rl_reuse", "--record")
    assert len(rows) == 3 and second["model_calls"] == 3   # the spend of the reused case is counted once, in its own row
    assert sum("reused" in line for line in lines) == 1 and "reused 1 case" in second["details"]
    version[0] = "def5678"
    _, _, lines = run(cfg, score, "rl_reuse")          # each passed once, on the version before
    assert not any("reused" in line for line in lines)
    again, _, lines = run(cfg, score, "rl_reuse", "--fresh", "--force", "repeat-settled-cases: checking --fresh")
    assert not any("reused" in line for line in lines)
    version[0] = "def5678-dirty"
    assert run_log.reusable(cfg.root / cfg.runs_log, "rl_reuse", "live", case_identity.cases_digest("rl_reuse", cfg.evaluation), "def5678-dirty", lambda version: True, {}) == {}


def confirmed_twice_then_broken(tmp_path, monkeypatch, name, build):
    """A way whose three cases passed on two versions, each recorded; on the third version C2 fails."""
    cfg, score = make(tmp_path, name)
    (tmp_path / "evaluation" / "components" / name / "impls" / "live.py").write_text(build)
    version = ["abc1234"]
    for module in (code_provenance, record_result):
        monkeypatch.setattr(module, "current_sha", lambda config, *rest: version[0])
    monkeypatch.setenv("ESOI_TEST_B", "1")
    for sha in ("abc1234", "def5678"):
        version[0] = sha
        assert run(cfg, score, name, "--record")[0]["passed"] == 3
    version[0] = "fed9876"
    monkeypatch.setenv("ESOI_TEST_B", "0")
    return cfg, score


def test_a_free_way_is_run_again_for_a_recorded_result_also_where_its_cases_were_confirmed(tmp_path, monkeypatch):
    cfg, score = confirmed_twice_then_broken(tmp_path, monkeypatch, "rl_free_kept", BUILD.replace("meter.record()", "pass"))
    third, _, _ = run(cfg, score, "rl_free_kept", "--record", "--keep-going", "every one")
    assert third["passed"] == 2 and results_log.KEPT not in third.get("details", "")


def test_confirmed_passes_that_are_not_paid_for_again_count_for_the_tier_and_not_for_a_comparison(tmp_path, monkeypatch):
    cfg, score = confirmed_twice_then_broken(tmp_path, monkeypatch, "rl_paid_kept", BUILD)
    third, _, _ = run(cfg, score, "rl_paid_kept", "--record")
    assert third["passed"] == 3 and f"{results_log.KEPT} 3 cases, not run on this one" in third["details"] and "already run for this" not in third["details"]
    row = stage_standings.counted_results(cfg)["rl_paid_kept"]["live"][-1]
    assert "enough for the tier and not for a comparison" in row["not_known"] and stale_reasons.not_known(cfg, "rl_paid_kept", row) == ""
    assert "--record --fresh --force" in rival_decisions.untold(row)
    whole, _, _ = run(cfg, score, "rl_paid_kept", "--record", "--keep-going", "all", "--fresh", "--force", "repeat-settled-cases: to compare it")
    assert whole["passed"] == 2 and not stage_standings.counted_results(cfg)["rl_paid_kept"]["live"][-1].get("not_known")


def test_a_recorded_result_says_which_cases_raised_an_error_before_they_answered(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, "rl_errors")
    (tmp_path / "evaluation" / "components" / "rl_errors" / "impls" / "live.py").write_text(
        'import os\n\n\ndef build(meter):\n    def run(kind, args):\n        if args["n"] == 2 and os.environ["ESOI_TEST_B"] == "0":\n            raise TimeoutError("busy")\n'
        '        return {"n": args["n"]}\n    return run\n')
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setenv("ESOI_TEST_B", "0")
    run(cfg, score, "rl_errors")
    monkeypatch.setenv("ESOI_TEST_B", "1")
    done, _, lines = run(cfg, score, "rl_errors", "--record")
    assert done["passed"] == 3 and "1 case raised an error on this version before answering (C2)" in done["details"] and any("does this way often fail?" in line for line in lines)


def stage_notes(text, ideas=False):
    """The expectation notes, leaving out the one about a missing idea stage unless ``ideas`` asks for it."""
    found, errors = cascade_stages.parse(text)
    assert errors == []
    return [n for n in cascade_stages.expectation_notes(found) if ideas or "kind=idea" not in n]


def test_a_free_full_set_stage_then_one_real_case_then_more_is_the_expected_order():
    assert stage_notes("free [sample=full | real=no | gate=all-pass] > one [sample=sample:1 | real=yes | gate=all-pass] > "
                       "three [sample=sample:3 | real=yes | gate=all-pass] > real-use [real=yes]") == []
    assert stage_notes("free [sample=full | real=no | gate=all-pass] > one [sample=sample:1 | real=yes]") == []


def test_the_cascade_expectations_are_notes_about_a_free_first_stage_and_growing_model_stages():
    assert stage_notes("free [sample=full | real=no | gate=all-pass] > one [sample=sample:1 | real=yes | gate=all-pass] > "
                       "ten [sample=sample:10 | real=yes | gate=all-pass] > all [sample=full | real=yes]") == []
    assert stage_notes("one [sample=full | real=no]") == []
    assert len(stage_notes("a [sample=sample:3 | real=yes | gate=all-pass] > b [sample=sample:10 | real=yes]")) == 2
    shrinking = stage_notes("free [real=no | gate=all-pass] > a [sample=sample:10 | real=yes | gate=all-pass] > b [sample=sample:3 | real=yes | gate=all-pass] > c [sample=full]")
    assert any("fewer cases" in note for note in shrinking)


def test_the_idea_stage_needs_a_scale_claims_no_result_and_is_the_expected_first_stage():
    text = ("ideas [kind=idea | scale=ratings 1 to 5, each value defined in the metric specification | min-pass-rate=0.6] > "
            "free [sample=full | real=no | gate=all-pass] > one [sample=sample:1 | real=yes | gate=all-pass] > "
            "ten [sample=sample:10 | real=yes]")
    found, errors = cascade_stages.parse(text)
    assert errors == [] and found[0].idea and found[0].unrun and cascade_stages.expectation_notes(found) == []
    assert cascade_stages.parse("ideas [kind=idea | gate=all-pass] > free [real=no]")[1] == ["stage ideas: kind=idea needs scale=, where the meaning of every rating value is specified"]
    assert cascade_stages.parse("a [kind=guess]")[1] == ["stage a: kind=guess is not one of idea"]
    assert not stage_standings.matches(found[0], {"sample": "", "model_calls": "0"})
    missing = stage_notes("free [sample=full | real=no | gate=all-pass] > one [sample=sample:1 | real=yes]", ideas=True)
    assert len(missing) == 1 and "kind=idea" in missing[0]
    late = stage_notes("free [real=no | gate=all-pass] > ideas [kind=idea | scale=s | gate=all-pass] > one [sample=sample:1 | real=yes]", ideas=True)
    assert len(late) == 1 and "should come first" in late[0]
    wide = stage_notes("ideas [kind=idea | scale=s | gate=all-pass] > free [real=no | gate=all-pass] > ten [sample=sample:10 | real=yes | gate=all-pass] > "
                       "thirty [sample=sample:30 | real=yes]", ideas=True)
    assert len(wide) == 1 and "real single case" in wide[0]


def test_expiration_is_never_by_default_and_the_stage_then_the_metric_then_the_project_decides(tmp_path):
    cfg = Config(root=tmp_path, package="nopkg", expiration={"default": "30 days"})
    cells = "a [sample=full | real=no | gate=all-pass] > b [sample=sample:1 | real=yes | max-age-days=7]"
    ages = lambda config, metric: [s.max_age_days for s in cascade_stages.load_stages(config, dict(cascading_conditionals=cells, **metric))[0]]
    assert ages(cfg, {}) == [30, 7]                          # project default fills the stage with no setting of its own
    assert ages(cfg, {"expiration": "90 days"}) == [90, 7]   # the metric overrides the project; the stage is the most specific
    assert ages(cfg, {"expiration": "never"}) == [None, 7]   # a metric can say never against a project default
    assert ages(Config(root=tmp_path, package="nopkg"), {}) == [None, 7]   # neither set: never expires by age
    assert cascade_stages.parse_expiration("") == (None, "") and cascade_stages.parse_expiration("unconfirmed: guess to confirm. 14 days") == (14, "")
    assert cascade_stages.load_stages(cfg, dict(cascading_conditionals=cells, expiration="sometimes"))[1]
    assert cascade_stages.parse_expiration("Results expire when the standard changes how an owner contributes.") == (None, "")   # a condition in words
    bad = Config(root=tmp_path, package="nopkg", expiration={"default": "soon"})
    assert "[expiration] default" in cascade_stages.load_stages(bad, dict(cascading_conditionals=cells))[1][0]


def test_an_expired_result_is_not_counted_but_an_old_one_without_expiration_is(tmp_path):
    import datetime
    old = dict(date="2026-01-01", component="c", impl="x", passed="1", cases="1", cost_usd="0.0", cases_sha="s", model_calls="0",
               tokens_in="0", tokens_out="0", heldout="0/0", sample="", model="none")
    fresh = lambda row: ""
    today = datetime.date(2026, 11, 2)
    for days, counted in ((None, True), (30, False)):
        cfg = Config(root=tmp_path, package="nopkg", expiration={"default": f"{days} days"} if days else {})
        stages, _ = cascade_stages.load_stages(cfg, dict(cascading_conditionals="a [sample=full | real=no]"))
        standing = stage_standings.standings(stages, {"x": [old]}, today, fresh)["x"]
        assert (0 in standing.rows) is counted and (0 in standing.expired) is (not counted)


def test_a_recorded_run_stops_at_the_first_failure_when_its_stage_says_so_and_records_what_it_ran(tmp_path, monkeypatch):
    from esoi.optimization.leaderboard import tiers
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    monkeypatch.setattr(tiers, "run_stop_rule", lambda config, component, impl, sample: (True, "the stop rule of m's thirty stage (tier 4)"))
    cfg, score = make(tmp_path, "rl_tier_stop")
    summary, rows, lines = run(cfg, score, "rl_tier_stop", "--record")
    assert [r["id"] for r in rows] == ["C1", "C2"] and cfg.results_path.exists()
    assert "after 2 of 3" in summary["stopped"] and "tier 4" in summary["stopped"]
    assert any("recorded as a stopped run" in line for line in lines)
    from esoi.optimization.leaderboard import results_log
    assert results_log.all_results(cfg.results_path).get("rl_tier_stop") is None             # never a result
    assert results_log.all_results(cfg.results_path, stopped=True)["rl_tier_stop"]["live"]
    _, rows, _ = run(cfg, score, "rl_tier_stop", "--record", "--keep-going", "--force", "run-past-unsolved-failures: checking keep-going")   # --keep-going still runs every case
    assert len(rows) == 3


def test_a_stage_can_stop_after_several_failing_cases(tmp_path, monkeypatch):
    from esoi.optimization.leaderboard import tiers
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    monkeypatch.setattr(tiers, "run_stop_rule", lambda config, component, impl, sample: (2, "the stop rule of m's stage (failures:2)"))
    cfg, score = make(tmp_path, "rl_two")
    summary, rows, _ = run(cfg, score, "rl_two", "--record")
    assert len(rows) == 3 and not summary.get("stopped")                                    # only one case fails, so it runs on


def test_a_stopped_recorded_run_writes_no_slice_or_per_case_rows(tmp_path, monkeypatch):
    from esoi.optimization.leaderboard import tiers
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    monkeypatch.setattr(tiers, "run_stop_rule", lambda config, component, impl, sample: (True, "a stop rule"))
    def never(*args, **kwargs):
        raise AssertionError("a stopped run must not derive slice or per-case rows")
    monkeypatch.setattr(run_component, "record_slices", never)
    cfg, score = make(tmp_path, "rl_no_slices")
    summary, rows, _ = run(cfg, score, "rl_no_slices", "--record")
    assert summary["stopped"] and len(rows) == 2


def test_people_correct_and_choose_cases_apart_from_the_written_labels(tmp_path, monkeypatch):
    from esoi.optimization.leaderboard import case_identity
    from esoi.optimization.measurement_harness import case_corrections, case_loading
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    cfg, score = make(tmp_path, "rl_corrected")
    folder = cfg.evaluation / "rl_corrected"
    before = case_identity.cases_digest("rl_corrected", cfg.evaluation)
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,by,evidence,date\n"
                                                 "C2,expect.eq.n,0,owner,the owner,decision d-1,2026-12-11\n"
                                                 "C3,include,no,owner,the owner,decision d-2,2026-12-11\n")
    assert case_identity.cases_digest("rl_corrected", cfg.evaluation) != before           # results recorded before go stale
    cases = case_loading.load_cases("rl_corrected", cfg)
    assert [c["id"] for c in cases] == ["C1", "C2"] and cases[1]["expect"]["eq"]["n"] == 0 and cases[1]["corrected_by"] == ["owner: the owner"]
    assert case_corrections.pairs(case_loading.written_cases("rl_corrected", cfg), case_corrections.read(folder)) == [
        ("C2", "expect.eq.n", 2, 0, "the owner")]                                           # the written label is kept beside the correction
    _, rows, _ = run(cfg, score, "rl_corrected", "--keep-going")
    assert [r["ok"] for r in rows] == [True, True]                                          # C2 now expects what the arm returns
    assert case_corrections.left_out(case_corrections.read(folder), cfg) == ["C3 (human owner: the owner)"]
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,by,evidence,date\nC2,expect.eq.n,0,owner,,,\n")
    with pytest.raises(case_corrections.CorrectionError):
        case_loading.load_cases("rl_corrected", cfg)
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,by,evidence,date\nC2,expect.eq.nn,0,owner,the owner,decision d-3,2026-12-11\n")
    with pytest.raises(case_corrections.CorrectionError):
        case_loading.load_cases("rl_corrected", cfg)                                        # a mistyped field is refused, never added
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,by,evidence,date\nC2,+expect.note,\"\"\"checked\"\"\",owner,the owner,decision d-4,2026-12-11\n")
    assert case_loading.load_cases("rl_corrected", cfg)[1]["expect"]["note"] == "checked"   # adding a field says so with +
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,role,by,evidence,date\nC1,expect.eq.n,5,ai,owner,a labeller,,2026-12-11\n")
    assert case_loading.load_cases("rl_corrected", cfg)[0]["corrected_by"] == ["ai: a labeller"]   # the AI as owner relabels, marked as the AI's
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,role,by,evidence,date\nC1,include,no,ai,rater,a rater,,2026-12-11\n")
    assert [c["id"] for c in case_loading.load_cases("rl_corrected", cfg)] == ["C1", "C2", "C3"]   # a rater's row is data, never applied
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,role,by,evidence,date\nC1,include,no,ai,owner,the AI owner,,2026-12-11\n")
    assert [c["id"] for c in case_loading.load_cases("rl_corrected", cfg)] == ["C2", "C3"]
    cfg.tier_one = {"owner": "human"}                                                       # a person required, but nobody checks their word
    with pytest.raises(ValueError):
        case_loading.load_cases("rl_corrected", cfg)
    cfg.tier_one = {"owner": "human", "verifier": "esoi.optimization.leaderboard.tier_one:accept_evidence"}
    with pytest.raises(case_corrections.CorrectionError):
        case_loading.load_cases("rl_corrected", cfg)                                        # an AI owner's exclusion is refused
    cfg.tier_one = {}
    (folder / "case_corrections.csv").write_text("case_id,field,value,judge,by,evidence,date\nC1,expect.eq.n,5,,a labeller,,2026-12-11\n")
    with pytest.raises(case_corrections.CorrectionError):
        case_loading.load_cases("rl_corrected", cfg)                                        # every row says whose judgement it is
    with pytest.raises(TypeError):
        case_corrections.apply([], [])                                                      # config is required


def test_a_result_in_which_failures_were_tried_again_has_no_verdict_until_the_first_answers_are_recorded(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, "rl_older")
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setattr(record_result, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setenv("ESOI_TEST_B", "0")
    run(cfg, score, "rl_older", "--record", "--keep-going", "all")
    head, first = cfg.results_path.read_text().splitlines()
    place = head.split(",").index("details")
    cells = first.split(",")
    cells[head.split(",").index("passed")], cells[place] = "3", "failed and then passed on this version: C2 | reused 2 cases already run for this implementation version"
    later = ",".join(cells)
    counted = lambda: stage_standings.counted_results(cfg)["rl_older"]["live"][-1]      # noqa: E731
    cfg.results_path.write_text("\n".join([head, first, later, ""]))
    assert "tried again until they passed" in counted()["not_known"]
    again, _, _ = run(cfg, score, "rl_older", "--record", "--force", "run-past-unsolved-failures: the answers are there")
    assert again["passed"] == 2 and sum(e["case_id"] == "C2" and e["status"] != "reused" for e in entries(cfg, "case")) == 1
    assert counted()["passed"] == "2" and not counted().get("runs") and not counted().get("not_known")
    assert not stage_standings.tried_again(dict(details="failed and then passed on this version: C2"))      # a whole run of its own


def test_an_earlier_result_is_not_read_with_the_answers_that_another_scorer_judged_since(tmp_path, monkeypatch):
    cfg, score = make(tmp_path, "rl_scorer")
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setattr(record_result, "current_sha", lambda config, *rest: "abc1234")
    monkeypatch.setenv("ESOI_TEST_B", "0")
    run(cfg, score, "rl_scorer", "--record", "--keep-going", "all")
    head, first = cfg.results_path.read_text().splitlines()
    now = first.split(",")[head.split(",").index("scorer_fingerprint")]
    cfg.results_path.write_text("\n".join([head, first, first.replace(now, "v1:other").replace("abc1234", "def5678"), ""]))
    outcomes = lambda: stage_standings.counted_results(cfg)["rl_scorer"]["live"][0]["case_runs"]      # noqa: E731
    assert outcomes() == '{"C1": "1", "C2": "0", "C3": "1"}'
    (cfg.root / cfg.runs_log).write_text("")
    assert outcomes() == "{}"


def test_a_failure_the_scorer_says_does_not_halt_stays_a_failure_and_the_run_goes_on(tmp_path, monkeypatch):
    monkeypatch.delenv("ESOI_TEST_B", raising=False)
    cfg, score = make(tmp_path, "rl_no_halt")
    _, rows, _ = run(cfg, lambda fn, case: {**score(fn, case), "halts": False}, "rl_no_halt")
    assert [r["id"] for r in rows] == ["C1", "C2", "C3"] and not rows[1]["ok"]


def test_a_very_long_row_is_read_and_so_is_every_row_after_it(tmp_path, capsys):
    log = tmp_path / "runs.csv"
    for case, row in (("A", "{}"), ("B", "x" * 200_000), ("C", "{}")):
        run_log.append(log, {"run_id": "r1", "kind": "case", "case_id": case, "row": row})
    assert [(entry["case_id"], len(entry["row"])) for entry in run_log.read(log)] == [("A", 2), ("B", 200_000), ("C", 2)]
    assert "not a whole row" not in capsys.readouterr().err
