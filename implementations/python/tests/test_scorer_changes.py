"""A changed scorer: its results aren't read beside those of the one before, kept answers are scored again without running the implementation, and nothing that may cost money runs unasked."""
import json
import sys

import pytest

from esoi.optimization.leaderboard import board_report, case_identity, results_log, score_drop, scorer_history
from esoi.optimization.measurement_harness import kept_answers, rerun_stale
from esoi.optimization.measurement_harness.run_component import run_component
from esoi.optimization.when_metrics_are_run import run_log
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import attest
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import SCORER_CHANGED, other_scorer, scorer_now, stale_reason
from esoi.structure.intent_registry import registry
from esoi.structure.structure_check import check
from test_cannot_compare import commit, git

COMP = "greet_a_person"
SCORE = '''"""Scores."""
{top}

def score_case(fn, case):
    got = fn({asks})
    return dict(ok={ok}, got=str(got), note="")
'''
ARM = '''"""An arm that counts its runs."""
import sys
RUNS = sys.modules.setdefault("runs_of_{name}", [])   # kept when the module is loaded again


def build(meter):
    def answer(name):
        RUNS.append(name)
        return {answer}
    return answer
'''


class Project:
    def __init__(self, root):
        self.root, self.folder = root, root / "evaluation" / "components" / COMP
        (self.folder / "cases.json").write_text(json.dumps([dict(id=f"C-{n}", area="a", args=dict(name=name)) for n, name in enumerate(["Ada", "Bob", "Cy", "Di"])]))
        (self.folder / "impls" / "live.py").write_text(ARM.format(name="live", answer='f"Hello, {name}"'))
        (self.folder / "impls" / "shout.py").write_text(ARM.format(name="shout", answer='f"HELLO, {name}"'))
        (root / "evaluation" / "components" / "results.csv").unlink(missing_ok=True)
        (root / ".gitignore").write_text(".esoi_cache/\n__pycache__/\nresults.csv\nper_case.csv\nruns.csv\n")
        git(root, "init", "-q")
        self.score('got.startswith("H")')

    @property
    def config(self):
        from esoi.structure.intent_registry import config
        return config.load(self.root)

    def score(self, ok, asks='case["args"]["name"]', top=""):
        (self.folder / "score.py").write_text(SCORE.format(ok=ok, asks=asks, top=top))
        for name in [m for m in sys.modules if m.split(".")[0] == COMP]:
            del sys.modules[name]
        for kept in (self.folder / "__pycache__").glob("score.*"):      # Python takes a file of the same size, written in the same second, for the one it compiled
            kept.unlink()
        return commit(self.root, "scorer")

    def runs(self, impl="live"):
        return len(sys.modules.get(f"runs_of_{impl}", []))

    def run(self, impl="live", *flags):
        import importlib
        lines = []
        rerun_stale.prepare_path(self.config)
        summary, _ = run_component(COMP, importlib.import_module(f"{COMP}.score").score_case, ["--impl", impl, *flags], self.config, lines.append)
        return summary, "\n".join(lines)

    def row(self, impl="live"):
        return results_log.latest_results(self.config.results_path)[COMP][impl]

    def board(self, **asked):
        lines = []
        code = board_report.board(self.config, registry.load(self.config), stale=stale_reason, attested=attest.note, say=lines.append, **asked)
        return code, "\n".join(lines)

    def plan(self, **asked):
        lines = []
        rerun_stale.rerun_stale(self.config, lines.append, **asked)
        return "\n".join(lines)

    def forget_scorer(self):
        """The results as an earlier esoi recorded them."""
        path = self.config.results_path
        path.write_text(path.read_text().replace(scorer_now(self.config, COMP), ""))


def forget():
    """Other tests have a component and a package of the same names, in another folder."""
    for name in [m for m in sys.modules if m.split(".")[0] in (COMP, "demo") or m.startswith("runs_of_")]:
        del sys.modules[name]


@pytest.fixture
def project(repo):
    forget()
    yield Project(repo)
    forget()


STRICT = 'got == "HELLO, Ada"'


def test_record_scores_the_kept_answers_again_and_never_writes_the_old_score(project):
    assert project.run("live", "--record")[0]["passed"] == 4
    project.score(STRICT)
    summary, said = project.run("live", "--record")
    assert summary["passed"] == 0 and "4 kept answers scored again without running live" in said
    assert project.runs() == 4                                                   # the implementation wasn't run again
    assert project.row()["passed"] == "0" and project.row()["scorer_fingerprint"] == scorer_now(project.config, COMP)
    assert "scored 4 kept answers again" in project.row()["details"]
    again, said = project.run("live", "--record")
    assert again["passed"] == 0 and "kept answers" not in said                    # settled for this scorer
    before = project.runs()                                                       # a failed case is always run again
    project.score('got.startswith("H")')
    assert project.run("live", "--record")[0]["passed"] == 4 and project.runs() == before   # what was scored again can be scored again


def test_answers_that_are_not_kept_are_run_again_and_that_is_said(project):
    project.run("live", "--record")
    (project.root / ".esoi_cache").rename(project.root.parent / "elsewhere")
    project.score(STRICT)
    summary, said = project.run("live", "--record")
    assert summary["passed"] == 0 and project.runs() == 8 and "4 cases run again, because the answers are not kept here" in said


def test_a_scorer_that_asks_something_else_gets_a_new_run(project):
    project.run("live", "--record")
    project.score('got == "Hello, ada"', asks='case["args"]["name"].lower()')
    assert project.run("live", "--record")[0]["passed"] == 1 and project.runs() == 8


def test_a_remark_or_layout_in_the_scorer_changes_nothing(project):
    project.run("live", "--record")
    path = project.folder / "score.py"
    path.write_text(path.read_text().replace('"""Scores."""', '"""Says how well."""\n# a remark').replace("dict(ok", "dict(  ok"))
    commit(project.root)
    assert other_scorer(project.config, COMP, project.row()) == ""
    assert f"{COMP}/live: current" in project.plan(plan=True)
    assert "kept answers" not in project.run("live", "--record")[1] and project.runs() == 4


def test_helpers_of_the_scorer_count_and_the_implementation_does_not(project):
    (project.root / "evaluation" / "components" / "grading.py").write_text("def good(got):\n    return True\n")
    project.score("good(got)", top="from grading import good")
    before = scorer_now(project.config, COMP)
    (project.folder / "impls" / "live.py").write_text(ARM.format(name="live", answer="name"))
    assert scorer_now(project.config, COMP) == before
    (project.root / "evaluation" / "components" / "grading.py").write_text("def good(got):\n    return False\n")
    assert scorer_now(project.config, COMP) != before


def test_results_of_two_scorers_are_not_compared_and_the_leaderboard_says_what_to_run(project):
    project.run("live", "--record")
    project.run("shout", "--record")
    project.score(STRICT)
    assert f"{COMP}/live: stale, {SCORER_CHANGED}" in project.plan(plan=True) and f"{COMP}/shout: stale, {SCORER_CHANGED}" in project.plan(plan=True)
    project.run("live", "--record")
    code, said = project.board(strict=True)
    assert code == 1 and "  ! " not in said and "another version of the scorer" in said
    assert f"`esoi run {COMP} --impl shout --record`" in said and "dropped" not in said
    project.plan(run_all=True)
    code, said = project.board(strict=True)
    assert project.row("shout")["passed"] == "1" and "shout is ahead of live" in said and "another version" not in said


def test_older_results_that_do_not_note_their_scorer_inform_and_do_not_fail(project):
    project.run("live", "--record")
    project.run("shout", "--record")
    project.forget_scorer()
    assert project.board(strict=True)[0] == 0 and "scorer" not in project.board()[1]
    project.score(STRICT)
    code, said = project.board(strict=True)
    assert code == 0 and "changed since live, shout were scored" in said
    project.run("shout", "--record")
    code, said = project.board(strict=True)
    assert code == 0 and "  ! " not in said and "another version of the scorer" in said


def test_a_scorer_that_may_call_a_model_is_asked_again_only_when_a_person_says_so(project):
    project.run("live", "--record")
    rows = len(project.config.results_path.read_text().splitlines())
    project.score(STRICT, top="PAID = True")
    with pytest.raises(kept_answers.NotRescored, match="--rescore"):
        project.run("live", "--record")
    assert "not run" in project.plan(run_all=True) and len(project.config.results_path.read_text().splitlines()) == rows
    summary, _ = project.run("live", "--record", "--rescore")
    assert summary["passed"] == 0 and project.runs() == 4


def test_a_paid_implementation_is_not_run_again_for_a_new_scorer_unless_asked(project):
    row = dict(run_id="r1", id="C-0", ok=True, noted={}, calls=1)

    class Target:
        config, component, impl = project.config, COMP, "live"
    free = type("Score", (), {"score_case": staticmethod(len)})
    with pytest.raises(kept_answers.NotRescored, match="running live may cost money"):
        kept_answers.to_score_again(Target, {"C-0": row}, free, True, False)
    assert kept_answers.to_score_again(Target, {"C-0": row}, free, True, True)[0] == {}


def test_only_answers_that_json_holds_exactly_are_kept():
    assert kept_answers.exact({"a": [1, "b", None]}) and not kept_answers.exact((1, 2)) and not kept_answers.exact({1: "a"}) and not kept_answers.exact(object())
    answer = kept_answers.replay([[kept_answers.exact([["a"], {}]), '"one"'], [kept_answers.exact([["a"], {}]), '"two"']])
    assert (answer("a"), answer("a")) == ("one", "two")
    with pytest.raises(kept_answers.NotKept):
        answer("a")


def test_rows_of_two_scorers_share_no_comparison_pool_or_drop(project):
    a = dict(component="c", impl="a", cases="4", passed="4", git_sha="s1", cases_sha="x", sample="", scorer_fingerprint="v1:a")
    b = dict(a, passed="0", git_sha="s2", scorer_fingerprint="v1:b")
    assert not case_identity.comparable(a, b) and case_identity.comparable(a, dict(b, scorer_fingerprint=""))
    assert score_drop.dropped({"a": [a, b]}, "a") is None
    unknown = score_drop.dropped({"a": [dict(a, scorer_fingerprint=""), b]}, "a")
    assert not unknown.beyond_chance and "isn't known" in unknown.text()
    assert not scorer_history.noted(dict(a, scorer_from_history="yes"))


def test_the_run_log_notes_the_scorer(project):
    project.run("live")
    noted = {run_log.stored_row(e).get("scorer") for e in run_log.read(project.config.root / project.config.runs_log) if e["kind"] == "case"}
    assert noted == {scorer_now(project.config, COMP)}


def test_repeated_runs_of_two_scorers_never_choose_between_two_implementations(project):
    """The choice that counts every run of the same code keeps apart what two scorers gave."""
    (project.folder / "impls" / "shout.py").write_text("def build(meter):\n    return lambda name: 'HELLO, ' + name\n")
    project.score('got == "HELLO"')
    for _ in range(2):
        project.run("live", "--record", "--fresh")
    project.score('got.isupper() or got == "HELLO, Ada"')
    for _ in range(2):
        project.run("shout", "--record", "--fresh")
    said = project.board()[1]
    assert "shout is not comparable with live" in said and "! shout" not in said and "prefers shout" not in said and "counting every run" not in said
    older = project.config.results_path   # no result notes its scorer: git's history says it, for the check too
    for noted in {row["scorer_fingerprint"] for row in map(project.row, ("live", "shout"))}:
        older.write_text(older.read_text().replace(noted, ""))
    assert "S10" not in "".join(check.check(project.config))
