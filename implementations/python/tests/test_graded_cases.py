"""A scorer that gives each case a score of its own decides by those scores: in the run's number, in each circumstance, and in the paired test."""
from __future__ import annotations

import json
import re
import shlex
import sys
from pathlib import Path

import pytest

from esoi import config as config_module, harness, scaffold
from esoi.__main__ import main
from esoi.optimization.leaderboard import results_log, rival_decisions, stage_standings
from esoi.optimization.measurement_harness import balance

SCORE = "def score_case(fn, case):\n    return {'ok': True, 'score': fn(case['args']['n'])}\n"
ARM = "def build(meter):\n    return lambda n: %s\n"
ONLY_THE_SCORE = "\n[balance.greet_a_person]\nweights = { accuracy = 1 }\n"


@pytest.fixture
def measured(tmp_path, monkeypatch, capsys):
    """Twenty cases, every one passed; ``near`` scores a little higher than ``far`` on eighteen and lower on two."""
    monkeypatch.chdir(tmp_path)

    def measure(table, near="0.9 if n > 2 else 0.5", far="0.8"):
        scaffold.init(tmp_path, "demo_pkg", say=lambda text: None)
        with open(tmp_path / "esoi.toml", "a") as fh:
            fh.write(table)
        component = tmp_path / "evaluation" / "components" / "greet_a_person"
        (component / "impls").mkdir(exist_ok=True)
        (component / "score.py").write_text(SCORE)
        (component / "cases.json").write_text(json.dumps([{"id": f"c{n}", "kind": "k", "size": n, "args": {"n": n}} for n in range(1, 21)]))
        (tmp_path / "esoi" / "circumstances.csv").write_text("circumstance_id,case_filter,run_filter,problem_ids,solution_ids\nbig,size>2,,greeting-by-hand,greet-a-person\n")
        said = []
        config = config_module.load(tmp_path)
        harness.prepare_path(config)
        for name, body in (("near", near), ("far", far)):
            (component / "impls" / f"{name}.py").write_text(ARM % body)
            capsys.readouterr()
            assert main(["run", "greet_a_person", "--impl", name, "--record"]) == 0
            said.append(capsys.readouterr().out)
        return config, said
    return measure


def compared(config):
    rows = results_log.latest_by_impl(results_log.all_results(config.results_path))["greet_a_person"]
    return rival_decisions.decisions(rows, "far", per_case=results_log.per_case_rows(config))[0]


@pytest.mark.parametrize("table", [ONLY_THE_SCORE, "\n[balance.greet_a_person]\nweights = { accuracy = 0.8, cost = 0.1, time = 0.1 }\ncost_per_case_usd = 1\nseconds_per_case = 100\n"], ids=["only the score", "weighed"])
def test_the_test_compares_the_scores_that_the_result_is_made_of(measured, table):
    config, _ = measured(table)
    found = compared(config)
    assert found.outcome == "rival" and found.switch and not found.significant and found.p == pytest.approx(0.0632, abs=1e-4) and found.disagree == 20 and "sign-flip test" in found.text
    for row in results_log.per_case_rows(config):
        near = row["impl"] == "near"
        accuracy = (0.9 if int(row["case_id"][1:]) > 2 else 0.5) if near else 0.8
        assert float(row["score"]) == pytest.approx(accuracy if table == ONLY_THE_SCORE else 0.8 * accuracy + 0.2, abs=0.01)
    big = results_log.slice_results(config.results_path)["greet_a_person"]["big"]
    assert float(big["near"][-1]["balanced"]) > float(big["far"][-1]["balanced"])


def test_scores_that_decide_nothing_yet_are_said_with_what_makes_them_decide(measured):
    config, said = measured("")
    assert all("only pass or fail decides yet" in one and "weights = { accuracy = 1 }" in one for one in said)
    found = compared(config)
    assert found.outcome == "tie" and "their scores differ on 20 of 20 cases" in found.text and "weights = { accuracy = 1 }" in found.text


def test_scores_that_only_repeat_pass_or_fail_are_not_mentioned(measured):
    config, said = measured("", near="1.0", far="1.0")
    assert not any("decides yet" in one for one in said) and "scores differ" not in compared(config).text


def test_a_part_that_is_not_named_counts_nothing_and_needs_no_budget_or_price():
    table = {"weights": {"accuracy": 1}}
    assert balance.balanced(3, 4, "", 900.0, table)["balanced"] == 0.75 and balance.case_scores([0.3], [5.0], [900.0], table) == [0.3]
    with pytest.raises(ValueError, match="budgets"):
        balance.settings({"weights": {"accuracy": 0.5, "time": 0.5}})
    with pytest.raises(ValueError, match="summing to 1"):
        balance.settings({"weights": {"accuracy": 1, "size": 0}})


def test_runs_from_before_the_scores_decided_are_not_pooled_with_the_ones_after():
    before = {"date": "2026-01-01", "impl": "near", "cases": "20", "passed": "20", "balanced": ""}
    after = [dict(before, date=f"2026-01-0{day}", balanced=score) for day, score in ((2, "0.8"), (3, "0.9"))]
    assert float(stage_standings.pooled_row([before, *after])["balanced"]) == pytest.approx(0.85)
    assert stage_standings.pooled_row([before, after[0]])["balanced"] == "0.8"
    assert stage_standings.pooled_row([before, before])["balanced"] == ""


def test_the_page_that_says_how_to_score_a_case_works_as_it_is_written(measured, tmp_path):
    page = (Path(__file__).parents[3] / "docs" / "how-to" / "apply-with-tools.md").read_text(encoding="utf-8")
    part = page[page.index("## When a case is more than right or wrong"):page.index("## When to run what")]
    scorer, table = (re.search(rf"```{kind}\n(.*?)```", part, re.S)[1] for kind in ("python", "toml"))
    config, _ = measured("\n" + table.replace("forecast_the_depth", "greet_a_person"))
    component = tmp_path / "evaluation" / "components" / "greet_a_person"
    (component / "score.py").write_text(scorer)
    (component / "cases.json").write_text(json.dumps([{"id": f"c{n}", "kind": "k", "size": n, "args": {"n": n}, "expect": n} for n in range(1, 21)]))
    for name, off in (("near", 2), ("far", 8)):
        (component / "impls" / f"{name}.py").write_text(f"def build(meter):\n    return lambda kind, args: args['n'] + {off}\n")
        for module in [m for m in sys.modules if m.startswith("greet_a_person")]:
            del sys.modules[module]
        assert main(["run", "greet_a_person", "--impl", name, "--record"]) == 0
    found = compared(config)
    assert found.significant and found.disagree == 20 and "near is better than far (0.8 against 0.2; " in found.text


def test_answers_that_are_each_separate_are_counted_one_by_one(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    for command in ("init", 'intent add sell-bread --vision "Neighbours buy my bread" --apply', 'new solution find-buyers "Find people who buy" --apply', 'new implementation find-buyers "Ask ten customers" --apply',
                    'new implementation find-buyers "Tuesday market" --apply', 'new metric find-buyers "Share of people asked who buy" --higher-is-better --apply', 'attest find-buyers "Tuesday market" --result 8/10 --each-separate',
                    'attest find-buyers "Ask ten customers" --result 3/10 --each-separate', "select --promote find-buyers"):
        capsys.readouterr()
        assert main(shlex.split(command)) == 0, command
    said = capsys.readouterr().out
    assert "8 of 10" in said and "3 of 10" in said and "is one try" not in said


@pytest.mark.parametrize("scorer, said", [
    ("{'ok': True, 'score': 44}", "score = 44"), ("{'ok': True, 'score': -0.5}", "score = -0.5"), ("{'ok': True, 'score': float('nan')}", "score = nan"), ("{'ok': True, 'score': '0.5'}", "score = '0.5'"),
    ("{'ok': True, 'score': True}", "score = True"), ("{'ok': 44}", "ok = 44"), ("{'ok': True, **({} if case['id'] == 'c2' else {'score': 0.5})}", "no score, and other cases have one")])
@pytest.mark.parametrize("table", ["", ONLY_THE_SCORE], ids=["pass or fail decides", "the score decides"])
def test_a_score_that_cannot_be_used_stops_the_run_at_its_case(measured, tmp_path, capsys, scorer, said, table):
    config, _ = measured(table)
    recorded = config.results_path.read_text()
    (tmp_path / "evaluation" / "components" / "greet_a_person" / "score.py").write_text(f"def score_case(fn, case):\n    return {scorer}\n")
    del sys.modules["greet_a_person.score"]
    capsys.readouterr()
    assert main(["run", "greet_a_person", "--impl", "near", "--record"]) == 2
    out = "".join(capsys.readouterr())
    assert f"{'c2' if 'case' in scorer else 'c1'}: score.py returned {said}. " in out and "from 0 to 1, where 1 is best" in out and "[c3" not in out
    assert config.results_path.read_text() == recorded


def test_scores_are_not_ranked_while_the_metric_says_that_less_is_better(measured, capsys):
    config, _ = measured(ONLY_THE_SCORE)
    recorded = config.results_path.read_text()
    assert main(["new", "metric", "greet-a-person", "--lower-is-better", "--apply"]) == 0
    capsys.readouterr()
    assert main(["run", "greet_a_person", "--impl", "near", "--record", "--fresh"]) == 2
    out = "".join(capsys.readouterr())
    command = re.search(r"`esoi (new metric [^`]*)`", out)[1]
    assert "less is better" in out and config.results_path.read_text() == recorded
    assert main(shlex.split(command)) == 0 and main(["run", "greet_a_person", "--impl", "near", "--record", "--fresh"]) == 0
