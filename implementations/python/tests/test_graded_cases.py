"""A scorer that gives each case a score of its own decides by those scores: in the run's number, in each circumstance, and in the paired test."""
from __future__ import annotations

import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

from esoi.optimization.when_metrics_are_run import run_log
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
    assert found.outcome == "rival" and found.switch and not found.significant and found.p == pytest.approx(0.0632, abs=1e-4 if table == ONLY_THE_SCORE else 0.02)      # the time of each case tells equal differences apart
    assert found.disagree == 20 and "sign-flip test" in found.text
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
    assert balance.balanced([1, 1, 1, 0], [None] * 4, [900.0] * 4, table)["balanced"] == 0.75 and balance.case_scores([0.3], [5.0], [900.0], table) == [0.3]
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


def test_a_reused_case_keeps_the_time_it_took_and_a_time_written_down_as_nothing_is_not_known(measured, capsys):
    table = "\n[balance.greet_a_person]\nweights = { accuracy = 0.5, time = 0.5 }\nseconds_per_case = 0.02\n"
    config, _ = measured(table, near="(__import__('time').sleep(0.004), 0.8)[1]", far="0.8")

    def commit():
        for words in (["init", "-q", "."], ["add", "-A"], ["-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "all"]):
            subprocess.run(["git", *words], check=True)

    def newest(name):
        return results_log.latest_by_impl(results_log.all_results(config.results_path))["greet_a_person"][name]

    commit()
    for name in ("near", "far"):
        assert main(["run", "greet_a_person", "--impl", name, "--keep-going"]) == main(["run", "greet_a_person", "--impl", name, "--record", "--keep-going"]) == 0
        commit()
    again = newest("near")
    took = sum([float(e["seconds"] or 0) for e in run_log.read(config.root / config.runs_log) if (e["impl"], e["kind"], e["status"]) == ("near", "case", "")][-20:])
    assert "reused 20 cases" in again["details"] and float(again["seconds"]) == pytest.approx(took) and 0.08 < took < 5
    assert compared(config).outcome == "incumbent" and compared(config).disagree == 20      # far is as good, and quicker in every case
    log = config.root / config.runs_log
    older = re.sub(rf",{again['seconds']},{again['balanced']},", ",0.0,1.0,", config.results_path.read_text().replace(f",each case,{again['slowest_case']}", ",,"))
    for kept in (True, False):      # an earlier version's score is worked out again from the log of runs, and isn't known without it
        config.results_path.write_text(older if not kept else config.results_path.read_text().replace(",each case,", ",,"))
        if not kept:
            log.write_text("")
            (config.root / config.per_case).write_text("")
        commit()
        capsys.readouterr()
        main(["leaderboard"])
        said = capsys.readouterr().out
        assert ("score not known" in said and "worked it out on the averages" in said and "best guess: near" not in said) is not kept, said


COUNTS_COST = "\n[balance.greet_a_person]\nweights = { accuracy = 0.5, cost = 0.5 }\ncost_per_case_usd = 0.1\n"
SPEND = "(setattr(meter, 'cost_usd', meter.cost_usd + ({})), 1.0)[1]"


def test_the_score_its_parts_and_the_test_are_one_quantity_when_a_case_costs_more_than_the_others(measured, capsys):
    config, said = measured(COUNTS_COST, near=SPEND.format("0.4 if n == 1 else 0"), far=SPEND.format("0.02"))
    assert "the mean of its cases" in said[0] and "$0.4 in all" in said[0]
    rows = results_log.latest_by_impl(results_log.all_results(config.results_path))["greet_a_person"]
    assert float(rows["near"]["balanced"]) == 0.975 and float(rows["far"]["balanced"]) == 0.9      # on the averages both would have 0.9
    kept = {name: [r for r in results_log.per_case_rows(config) if r["impl"] == name] for name in rows}
    assert sum(float(r["score"]) for r in kept["near"]) / 20 == pytest.approx(0.975) and sum(float(r["cost_usd"]) for r in kept["near"]) == pytest.approx(0.4)
    assert compared(config).outcome == "rival" and compared(config).significant and compared(config).disagree == 20
    big = results_log.slice_results(config.results_path)["greet_a_person"]["big"]["near"][-1]
    assert (float(big["balanced"]), float(big["cost_usd"])) == (1.0, 0.0)      # the dear case isn't one of them

    older = config.results_path.read_text().replace(",each case,", ",,").replace(",0.975,", ",0.9,")
    config.results_path.write_text(older)
    capsys.readouterr()
    main(["leaderboard"])
    assert "score 0.975 (20/20 passed)" in capsys.readouterr().out      # worked out again from the log of runs
    config.results_path.write_text(older.replace(",0.9,", ",0.7,"))
    main(["leaderboard"])
    assert "score not known (20/20 passed)" in capsys.readouterr().out      # what is kept doesn't give the score that was recorded


def test_a_cost_that_is_known_only_in_total_is_shown_and_gives_no_score(measured, tmp_path, capsys):
    config, _ = measured(COUNTS_COST, near=SPEND.format("0"), far=SPEND.format("0"))
    arm = tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "near.py"
    arm.write_text(arm.read_text().replace("def build(meter):\n", "def build(meter):\n    meter.cost_usd += 0.4\n"))
    sys.modules.pop("greet_a_person.impls.near", None)
    capsys.readouterr()
    assert main(["run", "greet_a_person", "--impl", "near", "--record", "--fresh"]) == 0
    said = capsys.readouterr().out
    assert "cost $0.4" in said and "No balanced score" in said
    main(["leaderboard"])
    said = capsys.readouterr().out
    assert "near                 score not known (20/20 passed)" in said and "only the total was kept" in said and "p=" not in said


def test_a_small_cost_is_not_rounded_away():
    from esoi.optimization.measurement_harness.run_component import figure
    table = {"weights": {"accuracy": 0.5, "cost": 0.5}, "cost_per_case_usd": 0.00002}
    assert [balance.balanced([1] * 10, [cost] * 10, [0.1] * 10, table)["balanced"] for cost in (0.000001, 0.000004, 0.000009)] == [0.975, 0.9, 0.775]
    assert (figure(0.0000132), figure(0), figure(1.5), figure(0.0)) == ("0.0000132", "0", "1.5", "0")
    assert not balance.rounding_matters(table) and not balance.rounding_matters(None)
    assert balance.rounding_matters({"weights": {"accuracy": 0.5, "time": 0.5}, "seconds_per_case": 0.1})
