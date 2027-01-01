"""One rule says which results count, and every comparison rests on the same ones: of the code as it is now, each score worked out once, and the same runs for a part of the cases as for all of them."""
import json
import re
import sys

import pytest

from esoi import config as config_module, harness, scaffold
from esoi.__main__ import main
from esoi.optimization.leaderboard import results_log, stage_standings, verdict_labels
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from test_cannot_compare import commit, git

COMP, SOLUTION = "greet_a_person", "greet-a-person"
SCORE = "def score_case(fn, case):\n    return {'ok': bool(fn(case['args']['n']))}\n"
ARM = """import json, os
VERSION = %r


def build(meter):
    def answer(n):
        said = json.loads(os.environ["WAY"])
        meter.cost_usd += said["costs"].get(str(n), 0)
        return n in said["passes"]
    return answer
"""
COUNTS_COST = f"\n[balance.{COMP}]\nweights = {{ accuracy = 0.5, cost = 0.5 }}\ncost_per_case_usd = 0.1\n"


class Ways:
    """A project whose ways pass the cases they are told to, at the cost they are told: the same code can answer differently from run to run."""
    def __init__(self, root, monkeypatch, capsys, cases, table=""):
        self.root, self.monkeypatch, self.capsys, self.cases = root, monkeypatch, capsys, list(range(cases))
        scaffold.init(root, "demo_pkg", say=lambda text: None)
        (root / "esoi.toml").write_text((root / "esoi.toml").read_text() + table)
        self.folder = root / "evaluation" / "components" / COMP
        (self.folder / "impls").mkdir(exist_ok=True)
        (self.folder / "score.py").write_text(SCORE)
        for name in "abc":
            (self.folder / "impls" / f"{name}.py").write_text(ARM % 1)
        (root / "demo_pkg" / "greet.py").write_text('"""Nothing that a call could run instead."""\n')
        (self.folder / "cases.json").write_text(json.dumps([{"id": f"k{n:02d}", "kind": "k", "size": n, "args": {"n": n}} for n in self.cases]))
        (root / ".gitignore").write_text(".esoi_cache/\n__pycache__/\nresults.csv\nper_case.csv\nruns.csv\n")
        self.edit("esoi/solutions.csv", lambda r: r["solution_id"] == SOLUTION and r.update(selected="a", implementations="a;b;c", interface_name=""))
        self.edit("esoi/metrics.csv", lambda r: r["metric_id"] == "greeting-pass-rate" and r.update(
            cascading_conditionals="", cascading_conditionals_instruction="", command="; ".join(f"esoi run {COMP} --impl {way}" for way in "abc")))
        git(root, "init", "-q")
        commit(root)
        harness.prepare_path(self.config)

    @property
    def config(self):
        return config_module.load(self.root)

    def edit(self, name, change):
        path = self.root / name
        rows, head = read_csv(path), read_header(path)
        for row in rows:
            change(row)
        write_csv(path, head, rows)

    def change(self, name):
        (self.folder / "impls" / f"{name}.py").write_text(ARM % "the next")
        for module in [m for m in sys.modules if m.split(".")[0] == COMP]:
            del sys.modules[module]
        commit(self.root)

    def esoi(self, *words):
        self.capsys.readouterr()
        main(list(words))
        return "".join(self.capsys.readouterr())

    def record(self, name, passes, *more, costs=None):
        self.monkeypatch.setenv("WAY", json.dumps({"passes": list(passes), "costs": costs or {}}))
        return self.esoi("run", COMP, "--impl", name, "--record", "--keep-going", "all", *more)

    @property
    def log(self):
        return self.root / self.config.results


@pytest.fixture
def ways(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    yield lambda *asked: Ways(tmp_path, monkeypatch, capsys, *asked)
    for module in [m for m in sys.modules if m.split(".")[0] == COMP]:
        del sys.modules[module]
    sys.path[:] = [entry for entry in sys.path if not entry.startswith(str(tmp_path))]


def after_a_change(ways, before, stages=""):
    """a has a sample of 6, b that and all 30 cases (14 right), and so had c (``before`` right) until its code changed: the new c has only the sample."""
    p = ways(30)
    if stages:
        p.edit("esoi/metrics.csv", lambda r: r["metric_id"] == "greeting-pass-rate" and r.update(cascading_conditionals=stages))
        commit(p.root)
    p.record("a", p.cases, "--sample", "6")
    few = sorted(int(r["case_id"][1:]) for r in read_csv(p.root / p.config.per_case))
    rest = [n for n in p.cases if n not in few]
    p.log.unlink()
    p.record("a", few[:3], "--sample", "6", "--fresh")
    for name, passes in (("b", few + rest[:8]), ("c", few + rest[:before - 6])):
        p.record(name, passes, "--sample", "6")
        p.record(name, passes)
    p.change("c")
    p.record("c", few, "--sample", "6", "--fresh")
    return p


@pytest.mark.parametrize("before, stages", [(30, ""), (8, ""), (30, "few [sample=sample:6 | min-pass-rate=0] > whole [sample=full]")], ids=["was better", "was worse", "in a cascade"])
def test_rivals_are_compared_with_each_other_only_on_results_that_count_today(ways, before, stages):
    p = after_a_change(ways, before, stages)
    assert [(r["impl"], r["passed"], r["cases"]) for r in read_csv(p.log)] == [
        ("a", "3", "6"), ("b", "6", "6"), ("b", "14", "30"), ("c", "6", "6"), ("c", str(before), "30"), ("c", "6", "6")]
    board, chosen = p.esoi("leaderboard"), p.esoi("select", "--promote", SOLUTION, "--dry-run")
    assert "selected 'a' -> 'b'" in chosen and "c is exactly as good by the metric" in chosen, chosen
    assert re.search(r"(?m)^ +c +6/6 ", board) and not re.search(rf"(?m)^ +c +{before}/30 ", board), board
    assert f"c {before}/30 on 30 cases" in board and "doesn't count today, so it is neither ranked nor compared: the measured code changed since its commit" in board
    assert "The metric prefers b and c equally" in board


def test_a_rival_whose_every_result_is_of_an_earlier_version_comes_after_one_that_counts(ways):
    p = ways(6)
    for name, passes in (("a", [0]), ("b", [0, 1, 2]), ("c", p.cases)):
        p.record(name, passes)
    p.change("c")
    board = p.esoi("leaderboard")
    assert re.search(r"(?m)^ +c +6/6 .*\[doesn't count today\]$", board) and "c is a rival the verdict on a rests on, but the measured code changed" in board
    assert "selected 'a' -> 'b'" in p.esoi("select", "--promote", SOLUTION, "--dry-run")


def test_an_earlier_score_is_worked_out_again_once_and_every_run_of_it_counts(ways):
    p = ways(10, COUNTS_COST)
    p.record("a", p.cases, costs={n: 0.05 for n in p.cases})
    p.record("a", p.cases, "--fresh", costs={3: 0.3})
    p.record("b", p.cases, costs={n: 0.02 for n in p.cases})

    def by_an_earlier_version(row):      # it scored the averages of the run as if they were one case
        row.update(score_basis="", slowest_case="", balanced=f"{0.5 + 0.5 * max(0, 1 - float(row['cost_usd']) / 10 / 0.1):.4f}")
    p.edit(p.config.results, by_an_earlier_version)
    assert [(r["impl"], float(r["balanced"])) for r in read_csv(p.log)] == [("a", 0.75), ("a", 0.85), ("b", 0.9)]
    counted = {impl: rows[-1] for impl, rows in stage_standings.counted_results(p.config)[COMP].items()}
    assert (float(counted["a"]["balanced"]), counted["a"]["runs"]) == (0.85, "2") and float(counted["b"]["balanced"]) == 0.9      # 0.75 and 0.95, case by case
    for row in counted.values():
        assert stage_standings.scored_by_case(p.config, COMP, row) == row and stale_reason(p.config, COMP, row) == ""
    board = p.esoi("leaderboard")
    assert "score 0.85 (20/20 passed in 2 runs)" in board and "score isn't known" not in board and "b is better than a (0.9 against 0.85" in board
    assert "selected 'a' -> 'b'" in p.esoi("select", "--promote", SOLUTION, "--dry-run")


def test_the_verdict_for_a_circumstance_rests_on_the_same_runs_as_the_one_for_all_cases(ways):
    p = ways(28)
    (p.root / "esoi" / "circumstances.csv").write_text(f"circumstance_id,case_filter,run_filter,problem_ids,solution_ids\nsmall,size<14,,greeting-by-hand,{SOLUTION}\n")
    commit(p.root)
    p.record("a", [n for n in p.cases if n % 2 == 0])
    for right in (3, 2, 3, 2, 14):
        p.record("b", [n for n in p.cases if n % 14 < right], "--fresh")
    [(circumstance, label, detail)] = verdict_labels.slice_verdicts(p.config, COMP, "a")
    assert (circumstance, label) == ("small", "WIN") and detail.startswith("a is ahead of b") and "(0.5 against 0.343" in detail, detail
    whole = stage_standings.counted_results(p.config)[COMP]["b"][-1]
    part = stage_standings.slice_history(p.config, COMP, "small", stale_reason)["b"][-1]
    assert (whole["runs"], whole["passed_total"], whole["cases_total"]) == ("5", "48", "140")
    assert (part["runs"], part["passed_total"], part["cases_total"]) == ("5", "24", "70") and set(json.loads(part["case_runs"])) == {f"k{n:02d}" for n in range(14)}
    assert "a is ahead of b" in p.esoi("leaderboard")


def test_a_slice_row_knows_what_was_noted_of_its_run(tmp_path):
    path = tmp_path / "results.csv"
    row = "2026-12-01,c,a,{cases},{passed},abc1234,x,{sample},{details}\n"
    path.write_text("date,component,impl,cases,passed,git_sha,cases_sha,sample,details\n" + row.format(cases=4, passed=3, sample="", details="") + row.format(cases=2, passed=1, sample="slice:s", details="derived")
                    + row.format(cases=4, passed=3, sample="", details="reused 4 cases already run for this implementation version") + row.format(cases=2, passed=1, sample="slice:s", details="derived"))
    measured, replayed = results_log.slice_results(path)["c"]["s"]["a"]
    assert not stage_standings.is_replay(measured) and stage_standings.is_replay(replayed) and stage_standings.without_replays([measured, replayed]) == [measured]
