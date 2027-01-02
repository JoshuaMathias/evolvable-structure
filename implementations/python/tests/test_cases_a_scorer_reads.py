"""What a person gets who measures an amount with a ``score.py`` of their own, which reads the cases from the file where they already were: a tested comparison, a choice nobody made that isn't called one, and no verdict on
scores while the metric says that less is better."""
import csv
import os
import subprocess
import sys

import pytest

from esoi.optimization.leaderboard import case_identity, results_log, rival_decisions
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import stale_reasons
from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry.tables import read_csv

CODE = "def rough(size):\n    return 100 * size\n\n\ndef close(size):\n    return 110 * size + 1\n"
SCORE = '''"""How near each way comes."""
import csv
from pathlib import Path
from esoi import register

WHERE = "../../../parcels.csv"
register("weigh-a-parcel", "rough", "weigh.py:rough")
register("weigh-a-parcel", "close", "weigh.py:close")


def load_cases():
    with (Path(__file__).parent / WHERE).open(newline="") as file:
        return [{"id": row["id"], "expect": int(row["grams"]), "args": {"size": int(row["size"])}} for row in csv.DictReader(file)]


def score_case(fn, case):
    error = abs(fn("", case["args"]) - case["expect"])
    return {"ok": error <= 1000, "score": max(0, 1 - error / 1000)}
'''


def esoi(folder, *words):
    env = {k: v for k, v in os.environ.items() if k != "ESOI_ROOT"}
    done = subprocess.run([sys.executable, "-m", "esoi", *words], cwd=folder, capture_output=True, text=True, env=env)
    assert "Traceback" not in done.stderr, done.stderr
    return done.stdout + done.stderr


def parcels(folder, *, last=1210):
    with open(folder / "parcels.csv", "w", newline="") as file:
        csv.writer(file).writerows([("id", "size", "grams"), *((f"P{n}", n, 110 * n) for n in range(1, 11)), ("P11", 11, last)])


@pytest.fixture
def project(tmp_path):
    (tmp_path / "weigh.py").write_text(CODE)
    parcels(tmp_path)
    esoi(tmp_path, "init")
    for file, row in {"solutions": {"solution_id": "weigh-a-parcel", "name": "Weigh a parcel", "purpose": "Estimate a weight", "metric_ids": "metric-weigh-a-parcel", "authoritative_metric_id": "metric-weigh-a-parcel"},
                      "metrics": {"metric_id": "metric-weigh-a-parcel", "purpose": "Closeness to the true weight", "solution_ids": "weigh-a-parcel",
                                  "command": "esoi run weigh_a_parcel --impl rough; esoi run weigh_a_parcel --impl close"}}.items():
        with open(tmp_path / "esoi" / f"{file}.csv", "w", newline="") as out:
            csv.writer(out).writerows([row, row.values()])
    component = tmp_path / "evaluation" / "components" / "weigh_a_parcel"
    component.mkdir(parents=True, exist_ok=True)
    (component / "score.py").write_text(SCORE)
    settings = (tmp_path / "esoi.toml").read_text()
    (tmp_path / "esoi.toml").write_text('code_paths = ["weigh.py"]\n' + settings + "\n[balance.weigh_a_parcel]\nweights = { accuracy = 1 }\n")
    return tmp_path


def test_a_lead_on_cases_that_the_scorer_reads_itself_is_tested(project):
    for name in ("rough", "close"):
        esoi(project, "run", "weigh_a_parcel", "--impl", name, "--record")
    rows = read_csv(project / "evaluation/components/results.csv")
    assert len({row["cases_sha"] for row in rows}) == 1 and rows[0]["cases_sha"].startswith(case_identity.READ), rows
    said = esoi(project, "leaderboard")
    assert "close is better than rough" in said and "sign-flip test" in said and "not tested" not in said and "not by enough" not in said, said
    assert "nothing is selected yet; compared with rough" in said and "the selected" not in said and "none (" in said, said      # it only comes first in the metric's command
    told = esoi(project, "select", "--promote", "weigh-a-parcel")
    chosen = read_csv(project / "esoi/solutions.csv")[0]
    assert chosen["selected"] == "close" and "sure: close is better than rough" in chosen["selected_by"] and "no incumbent" not in chosen["selected_by"], told


def test_other_cases_in_the_file_it_reads_are_other_cases(project):
    esoi(project, "run", "weigh_a_parcel", "--impl", "close", "--record")
    config = config_module.load(project)
    row = results_log.latest_by_impl(results_log.all_results(config.results_path))["weigh_a_parcel"]["close"]
    assert "other cases" not in stale_reasons.stale_reason(config, "weigh_a_parcel", row)
    parcels(project, last=5)
    assert "other cases" in stale_reasons.stale_reason(config, "weigh_a_parcel", row)
    (project / "parcels.csv").unlink()      # kept somewhere else, and not on this machine
    assert case_identity.cases_now(config, "weigh_a_parcel") == "" and "other cases" not in stale_reasons.stale_reason(config, "weigh_a_parcel", row)


def test_a_result_from_before_read_cases_were_told_apart_still_counts_and_its_lead_is_called_untested(project):
    for name in ("rough", "close"):
        esoi(project, "run", "weigh_a_parcel", "--impl", name, "--record")
    path = project / "evaluation/components/results.csv"
    rows = read_csv(path)
    path.write_text(path.read_text().replace(rows[0]["cases_sha"], ""))
    config = config_module.load(project)
    rows = results_log.latest_by_impl(results_log.all_results(config.results_path))["weigh_a_parcel"]
    assert "other cases" not in stale_reasons.stale_reason(config, "weigh_a_parcel", rows["close"])
    found = rival_decisions.decisions(rows, "rough", per_case=results_log.per_case_rows(config))[0]
    assert rival_decisions.NOT_TESTED in found.text and "doesn't say which cases" in found.text and rival_decisions.NOT_ENOUGH not in found.text
    assert rival_decisions.NOT_ENOUGH not in rival_decisions.standing_words(found, "rough")


def test_scores_say_so_while_the_metric_says_that_less_is_better(project):
    for name in ("rough", "close"):
        esoi(project, "run", "weigh_a_parcel", "--impl", name, "--record")
    assert "less is better" not in esoi(project, "leaderboard")
    esoi(project, "specs", "set", "metric-weigh-a-parcel", "purpose", "Average error in grams (lower is better)", "--by", "person")
    assert "less is better" in esoi(project, "leaderboard")
    assert "less is better" in esoi(project, "run", "weigh_a_parcel", "--impl", "close")      # also where every case is reused


def test_cases_without_a_lasting_form_have_no_digest(project):
    score = project / "evaluation/components/weigh_a_parcel/score.py"
    score.write_text(SCORE.replace('"expect": int(row["grams"])', '"expect": object()'))
    assert case_identity.cases_now(config_module.load(project), "weigh_a_parcel") == ""
