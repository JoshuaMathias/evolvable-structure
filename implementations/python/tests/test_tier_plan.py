"""What a tier runs next: the order the recorded results give, how many passes settle a case, what a new version keeps, and when a survey may run."""
import subprocess

import pytest

from esoi.optimization.leaderboard import tiers
from esoi.optimization.measurement_harness import run_errors
from esoi.optimization.when_metrics_are_run import run_log, tier_plan
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import code_provenance, versions
from esoi.structure.intent_registry.config import Config
from test_run_log import make, run


def history(text):
    """``"F1 P1 P2"``: a failure and a pass on version 1, then a pass on version 2."""
    return [tier_plan.Outcome(word[0] == "P", word[1:], at) for at, word in enumerate(text.split(), 1)]


def plan_of(now="2", **found):
    return tier_plan.TierPlan([dict(id=cid) for cid in found], {cid: history(text) for cid, text in found.items()}, now, lambda v: v == now)


def test_the_order_is_never_passed_then_sometimes_then_not_run_then_earlier_passes():
    plan = plan_of(settled="P2", confirmed="P1 P1", old="P1", old_failed="F0 P1", new="", fixed="F1 P2 P2", sometimes="F2 P2", failing_again="P1 F2", never="F1", never_latest="F1 F1 F2")
    assert [d.case_id for d in plan.next_due()] == ["never_latest", "never", "failing_again", "old_failed", "sometimes", "new", "old"]
    assert plan.settled() == ["settled", "confirmed", "fixed"] and plan.confirmed() == ["confirmed"] and plan.unsolved() == ["never_latest", "never", "failing_again", "old_failed", "sometimes"]
    assert plan.describe() == "10 cases: 2 never passed, 3 unsteady, 1 not run yet, 1 passed once on an earlier version, 3 settled"


@pytest.mark.parametrize("text, needed", [("P1", 1), ("P1 P2", 1), ("F1", 2), ("F1 P2", 2), ("P1 F1 P1", 2), ("F1 P1 F1 P1 F1 P1", 2)])
def test_one_pass_settles_a_case_and_two_are_needed_after_a_failure(text, needed):
    assert tier_plan.passes_needed(history(text)) == needed


def test_iterating_hears_each_result_and_ends_when_every_case_is_settled():
    plan, ran = plan_of(a="F1", b="", c="P1"), []
    for case in plan:
        ran.append(case["id"])
        plan.heard(dict(id=case["id"], ok=True))
    assert ran == ["a", "a", "b", "c"] and plan.all_due() == []


def test_a_held_back_recheck_is_counted_and_not_run():
    plan = tier_plan.TierPlan([dict(id="a")], dict(a=history("P1")), "2", lambda v: v == "2", recheck=False)
    assert plan.next_due() == [] and len(plan.all_due()) == 1


def test_a_survey_waits_for_known_failures_and_a_few_passes():
    assert "already" not in tier_plan.survey_refused(plan_of(a="P2", b="P2", c="P2", d="", e="", f=""))
    assert tier_plan.survey_refused(plan_of(a="P2", b="P2", c="P2", d="", e="", f="")) == ""
    assert "not solved yet (a)" in tier_plan.survey_refused(plan_of(a="F2 P2", b="P2", c="P2", d="P2", e="", f=""))
    assert "waits for 3" in tier_plan.survey_refused(plan_of(a="P2", b="", c="", d="", e="", f=""))


def live(tmp_path, name, monkeypatch, solved="1"):
    """A component whose arm may spend, C2 failing unless ``solved``, at a version the test sets."""
    monkeypatch.setenv("ESOI_TEST_B", solved)
    cfg, score = make(tmp_path, name)
    cfg.paid_arms.append(f"{name}/live")
    version = ["abc1234"]
    monkeypatch.setattr(code_provenance, "current_sha", lambda config, *rest: version[0])
    return cfg, score, version


def test_a_run_that_may_spend_goes_past_a_failure_only_with_a_reason_and_nothing_to_fix(tmp_path, monkeypatch):
    cfg, score, _ = live(tmp_path, "tp_survey", monkeypatch, solved="0")
    with pytest.raises(run_errors.RunError, match="--keep-going needs a reason"):
        run(cfg, score, "tp_survey", "--keep-going")
    with pytest.raises(run_errors.RunError, match="a survey waits for 1"):
        run(cfg, score, "tp_survey", "--keep-going", "which failures share a cause")
    run(cfg, score, "tp_survey")
    for flags in (("--keep-going", "which failures share a cause"), ("--record",), ("--only", "C*", "--keep-going", "a reason")):
        with pytest.raises(run_errors.RunError, match="C2"):
            run(cfg, score, "tp_survey", *flags)
    summary, rows, _ = run(cfg, score, "tp_survey", "--keep-going", "comparing two designs", "--force", "run-past-unsolved-failures: C2 waits for a decision")
    assert len(rows) == 3 and "survey past failures: comparing two designs" in summary["details"]


def test_a_recorded_run_that_may_spend_stops_at_a_failure_by_default(tmp_path, monkeypatch):
    cfg, score, _ = live(tmp_path, "tp_record", monkeypatch, solved="0")
    summary, rows, _ = run(cfg, score, "tp_record", "--record")
    assert [r["id"] for r in rows] == ["C1", "C2"] and "may spend" in summary["stopped"]


def test_a_settled_tier_is_recorded_from_the_runs_it_already_has_and_a_change_rechecks_it(tmp_path, monkeypatch):
    cfg, score, version = live(tmp_path, "tp_settled", monkeypatch)
    run(cfg, score, "tp_settled")
    _, rows, lines = run(cfg, score, "tp_settled")
    assert any("every case is settled" in line for line in lines) and sum("reused" in line for line in lines) == 3
    summary, _, lines = run(cfg, score, "tp_settled", "--record")
    assert summary["passed"] == 3 and sum("reused" in line for line in lines) == 3
    version[0] = "def5678"
    _, rows, lines = run(cfg, score, "tp_settled")
    assert len(rows) == 3 and any("earlier version" in line for line in lines)
    version[0] = "aaa9999"                                         # each case has passed twice: a third version runs none of them
    _, rows, lines = run(cfg, score, "tp_settled")
    assert any("every case is settled" in line for line in lines) and sum("reused" in line for line in lines) == 3
    summary, _, lines = run(cfg, score, "tp_settled", "--record")
    assert summary["passed"] == 3 and sum("reused" in line for line in lines) == 3
    _, rows, lines = run(cfg, score, "tp_settled", "--only", "C1")   # a change that bears on a case: named, it runs
    assert [r["id"] for r in rows] == ["C1"] and not any("reused" in line for line in lines)


def test_passes_on_an_earlier_version_wait_for_the_commit_where_a_run_may_spend(tmp_path, monkeypatch):
    cfg, score, version = live(tmp_path, "tp_dirty", monkeypatch)
    run(cfg, score, "tp_dirty")
    version[0] = "def5678-dirty"
    with pytest.raises(run_errors.NothingDue, match="once the code is committed"):
        run(cfg, score, "tp_dirty")


def test_a_case_that_failed_and_then_passed_on_the_same_version_is_recorded_as_failed(tmp_path, monkeypatch):
    cfg, score, _ = live(tmp_path, "tp_unsteady", monkeypatch, solved="0")
    run(cfg, score, "tp_unsteady")
    monkeypatch.setenv("ESOI_TEST_B", "1")
    _, rows, _ = run(cfg, score, "tp_unsteady")
    assert [r["id"] for r in rows] == ["C2", "C2", "C3"]
    summary, _, lines = run(cfg, score, "tp_unsteady", "--record")      # with nothing open it may be recorded
    assert summary["passed"] == 2 and any("a later try on this version passed: C2" in line for line in lines)


def test_the_history_of_a_case_survives_a_change_to_the_other_cases_of_its_file(tmp_path, monkeypatch):
    cfg, score, _ = live(tmp_path, "tp_cases", monkeypatch)
    run(cfg, score, "tp_cases")
    path = cfg.evaluation / "tp_cases" / "cases.json"
    path.write_text(path.read_text().replace('"n": 3', '"n": 4'))
    _, rows, _ = run(cfg, score, "tp_cases")
    assert [r["id"] for r in rows] == ["C3"]                       # only the case that changed starts again


def test_the_plain_command_works_the_first_tier_with_a_case_due(tmp_path, monkeypatch):
    cfg, score, _ = live(tmp_path, "tp_tiers", monkeypatch)
    monkeypatch.setattr(tiers, "tiers_to_run", lambda *a, **k: [("tier 3 (one)", "sample:1"), ("tier 4 (named)", "only:C*")])
    _, rows, lines = run(cfg, score, "tp_tiers")
    assert len(rows) == 1 and any(line.startswith("Tier 3 (one)") for line in lines)
    _, rows, lines = run(cfg, score, "tp_tiers")
    assert len(rows) == 2 and any(line.startswith("Tier 3 (one): settled") for line in lines)
    assert run_log.read(cfg.root / cfg.runs_log)[-1]["sample"] == ""   # the pattern took every case of the set


def test_a_version_covers_the_other_repositories_the_arm_runs(tmp_path):
    def git(folder, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=folder, check=True, capture_output=True)
    app, own = tmp_path / "app", tmp_path / "own"
    for folder in (app, own):
        folder.mkdir()
        (folder / "code.py").write_text("X = 1\n")
        (folder / "notes.md").write_text("one\n")
        git(folder, "init", "-q")
        git(folder, "add", "-A")
        git(folder, "commit", "-qm", "one")
    cfg = Config(root=own, package="nopkg", harness={"also_runs": {"comp/live": ["../app/code.py"]}})
    first = versions.VersionCheck(cfg, "comp", "live", "abc", "r1")
    assert first.committed and "../app/code.py@" in first.current
    (app / "notes.md").write_text("two\n")
    git(app, "commit", "-qam", "notes")
    assert versions.VersionCheck(cfg, "comp", "live", "abc", "r2").is_current(first.current)      # what the arm runs did not change
    (app / "code.py").write_text("X = 2\n")
    dirty = versions.VersionCheck(cfg, "comp", "live", "abc", "r3")
    assert not dirty.committed and not dirty.is_current(first.current) and dirty.is_current(dirty.current)
    git(app, "commit", "-qam", "code")
    assert not versions.VersionCheck(cfg, "comp", "live", "abc", "r4").is_current(first.current)


def test_the_pages_of_another_repository_can_be_named_as_no_code(tmp_path):
    def git(*args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=tmp_path / "app", check=True, capture_output=True)
    (tmp_path / "own").mkdir()
    (tmp_path / "app/src").mkdir(parents=True)
    (tmp_path / "app/src/code.py").write_text("X = 1\n")
    (tmp_path / "app/src/README.md").write_text("one\n")
    git("init", "-q")
    git("add", "-A")
    git("commit", "-qm", "one")
    cfg = Config(root=tmp_path / "own", package="nopkg", harness={"also_runs": {"comp/live": ["../app/src", ":(exclude,glob)**/*.md"]}})
    first = versions.VersionCheck(cfg, "comp", "live", "abc", "r1")
    (tmp_path / "app/src/README.md").write_text("two\n")
    assert versions.VersionCheck(cfg, "comp", "live", "abc", "r2").committed      # a page being edited does not hold up a run
    git("commit", "-qam", "page")
    assert versions.VersionCheck(cfg, "comp", "live", "abc", "r3").is_current(first.current)
    (tmp_path / "app/src/code.py").write_text("X = 2\n")
    assert not versions.VersionCheck(cfg, "comp", "live", "abc", "r4").committed
