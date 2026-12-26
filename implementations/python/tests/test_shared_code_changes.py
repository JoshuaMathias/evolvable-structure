"""Shared code that changed: no result turns stale, and it is said with the command that measures again. And an outage during ``run --stale`` is no measurement."""
import pytest

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import staleness
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import recorded_fingerprint, shared_changes, shared_note, stale_reason
from test_cannot_compare import built, commit, old_row, row_of, shallow
from esoi.structure.intent_registry import registry
from esoi.structure.structure_check import check
from test_scorer_changes import COMP, project   # noqa: F401  (a fixture)

HELPER = "def greeting():\n    return 'Hello'\n"
AGAIN = f"`esoi run {COMP} --impl live --fresh --record`"


def share(project, helper=HELPER, impls=("live", "shout")):
    (project.root / "demo" / "shared.py").write_text(helper)
    for impl in impls:
        (project.folder / "impls" / f"{impl}.py").write_text('import sys\nfrom demo.shared import greeting\nRUNS = sys.modules.setdefault("runs_of_%s", [])\n\n\ndef build(meter):\n    def answer(name):\n'
                                                             '        RUNS.append(name)\n        return greeting() + name\n    return answer\n' % impl)
    commit(project.root, "shared")


def change(project, text="Hi"):
    (project.root / "demo" / "shared.py").write_text(HELPER.replace("Hello", text))
    commit(project.root, "changed")


def test_a_change_in_shared_code_is_said_everywhere_and_fails_nothing(project):   # noqa: F811
    share(project)
    project.run("live", "--record")
    project.run("shout", "--record")
    assert "use too" not in project.plan(plan=True) and "several implementations use" not in project.board()[1]
    change(project)
    plan = project.plan(plan=True)
    assert f"{COMP}/live: current; demo/shared.py, which other implementations use too, changed since; {AGAIN} measures again" in plan
    code, said = project.board(strict=True)
    assert code == 0 and "demo/shared.py, which several implementations use, changed since live, shout were scored" in said and AGAIN in said
    lines = []
    staleness.explain_cli(project.config, COMP, lines.append)
    assert any(line.startswith("  Shared: demo/shared.py") for line in lines)


def test_all_measures_again_what_is_free_and_quick_and_then_it_is_quiet(project):   # noqa: F811
    share(project)
    project.run("live", "--record")
    project.run("shout", "--record")
    change(project)
    before = project.runs()
    project.plan()
    assert project.runs() == before                                          # without --all nothing runs
    said = project.plan(run_all=True)
    assert f"{COMP}/live: run and recorded" in said and project.runs() == before + 4 and "stale" not in said
    assert "use too" not in project.plan(run_all=True) and project.runs() == before + 4


def test_all_leaves_a_slow_or_a_paid_one_alone_and_says_so(project):   # noqa: F811
    share(project, impls=("live", "shout"))
    project.run("live", "--record")
    path = project.config.results_path
    rows = path.read_text().splitlines()
    columns = rows[0].split(",")
    cells = rows[-1].split(",")
    cells[columns.index("seconds")] = "600"
    path.write_text("\n".join([*rows[:-1], ",".join(cells)]) + "\n")
    change(project)
    before = project.runs()
    assert AGAIN in project.plan(run_all=True) and project.runs() == before
    project.plan(include=[f"{COMP}/live"])
    assert project.runs() == before + 4                                       # a person named it


def test_a_remark_in_shared_code_says_nothing(project):   # noqa: F811
    share(project)
    project.run("live", "--record")
    (project.root / "demo" / "shared.py").write_text('"""Words."""\n' + HELPER + "# a remark\n")
    commit(project.root)
    assert shared_note(project.config, COMP, project.row()) == ""


def test_a_shared_name_of_a_package_init_is_named_and_an_unshared_one_stays_the_arms_own(tmp_path):
    root, cfg = built(tmp_path)
    init = "SCALE = 1\nMINE = 1\n"
    (root / "pkg" / "__init__.py").write_text(init)
    (root / "pkg" / "gamma.py").write_text("from pkg import SCALE, MINE\n\n\ndef run():\n    return SCALE * MINE\n")
    (root / "pkg" / "beta.py").write_text("from pkg import SCALE\n\n\ndef run():\n    return SCALE\n")
    commit(root)
    row = row_of(cfg)
    (root / "pkg" / "__init__.py").write_text(init.replace("SCALE = 1", "SCALE = 2"))
    commit(root)
    assert stale_reason(cfg, "gamma_eval", row) == "" and shared_changes(cfg, "gamma_eval", row) == ["pkg/__init__.py"]
    (root / "pkg" / "__init__.py").write_text(init.replace("MINE = 1", "MINE = 2"))
    commit(root)
    assert "pkg/__init__.py" in stale_reason(cfg, "gamma_eval", row) and shared_changes(cfg, "gamma_eval", row) == []


def test_a_shallow_clone_sees_it_by_the_stored_digest(tmp_path):
    root, cfg = built(tmp_path)
    (root / "pkg" / "both.py").write_text("ONE = 1\n")
    for name in ("gamma", "beta"):
        (root / "pkg" / f"{name}.py").write_text("from pkg.both import ONE\n\n\ndef run():\n    return ONE\n")
    commit(root)
    row = row_of(cfg)
    assert ";shared=" in recorded_fingerprint(cfg, "gamma_eval", "live", row["git_sha"])
    commit(root, "result")
    here = shallow(root, tmp_path)
    assert shared_changes(here, "gamma_eval", row) == []
    (here.root / "pkg" / "both.py").write_text("ONE = 2\n")
    assert shared_changes(here, "gamma_eval", row) == ["pkg/both.py"] and stale_reason(here, "gamma_eval", row) == ""
    assert shared_changes(here, "gamma_eval", old_row(row)) == []             # that one can't be compared at all, which its own reason says


def test_an_outage_during_a_stale_run_is_told_and_is_no_result(project):   # noqa: F811
    project.run("live", "--record")
    (project.folder / "impls" / "live.py").write_text("def build(meter):\n    def answer(name):\n        raise ConnectionError('service down')\n    return answer\n")
    project.score('got.startswith("H")')
    said = project.plan(run_all=True)
    assert f"{COMP}/live: ERROR, every case raised an error" in said and "looks like an outage" in said and f"{COMP}/live: run and recorded" not in said
    assert project.row()["passed"] == "4"


@pytest.mark.parametrize("repeated", [False, True])
def test_a_lead_on_code_that_cannot_be_compared_recommends_nothing(project, repeated):   # noqa: F811
    for impl, text in (("live", "Bye"), ("shout", "Hello")):
        (project.folder / "impls" / f"{impl}.py").write_text(f"def build(meter):\n    return lambda name: '{text}' + name\n")
    project.score('got.startswith("H")')
    for impl in ("live", "shout") * (2 if repeated else 1):
        project.run(impl, "--record", "--fresh")
    assert "Shout is ahead, and is not promoted: a call can't run shout" in project.board()[1] and "S10" in "".join([*check.check(project.config), *check.check_all(project.config)[1]])
    path = project.config.results_path
    lines = path.read_text().splitlines()
    columns = lines[0].split(",")
    kept = [lines[0]]
    for line in lines[1:]:
        cells = line.split(",")
        if cells[columns.index("impl")] == "shout":
            cells[columns.index("git_sha")], cells[columns.index("code_fingerprint")] = "abcdef1", ""
        kept.append(",".join(cells))
    path.write_text("\n".join(kept) + "\n")
    code, said = project.board(strict=True)
    assert code == 1 and "! shout" not in said and "prefers shout" not in said and "beaten by" not in said and "shout scored higher than live, but that decides nothing: shout: it can't be compared" in said
    assert "S10" not in "".join(check.check(project.config))
