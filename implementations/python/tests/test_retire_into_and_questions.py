"""Merging a solution moves everything that names it, what ESOI's own structure states about its measures, and how its application questions are worded."""
from pathlib import Path

import pytest

from esoi.structure.intent_registry import config as config_module, registry
from esoi.structure.intent_registry.lifecycle import lifecycle
from esoi.structure.intent_registry.measuring import with_general_kinds
from esoi.structure.intent_registry.tables import ids, read_csv, write_csv
from esoi.structure.library_adoption import evolvability
from esoi.structure.library_adoption.stated_values import labelled
from esoi.understanding.solution_consideration.knowledge import archived_ids

ROOT = Path(__file__).resolve().parents[3]


@pytest.fixture(scope="module")
def own():
    cfg = config_module.load(ROOT)
    return cfg, registry.load(cfg)


def test_a_merge_moves_formulas_values_tiers_and_knowledge_and_leaves_the_record_of_the_retirement(cfg):
    folder = cfg.structure
    metrics = read_csv(folder / "metrics.csv")
    old, new = [r["solution_id"] for r in read_csv(folder / "solutions.csv")][:2]
    metrics[0].update({"formula": f"[({old}, 1), ({old}-more, 1)]", "parameters": '{"%s": "Cases: all."}' % old, "measuring_solution_ids": old, "cascading_conditionals": f"idea [kind=idea] > walk [applies={old}]"})
    write_csv(folder / "metrics.csv", list(dict.fromkeys([*metrics[0]])), metrics)
    write_csv(folder / "knowledge.csv", ["knowledge_id", "claim", "kind", "source", "solution_ids"], [{"knowledge_id": "k1", "claim": "It rains.", "kind": "lesson", "source": "x", "solution_ids": old}])
    lines, error = lifecycle.retire(cfg, old, "the same thing", new, "person", True)
    assert error is None and any("formula" in line for line in lines)
    row = read_csv(folder / "metrics.csv")[0]
    assert row["formula"] == f"[({new}, 1), ({old}-more, 1)]" and f'"{new}"' in row["parameters"] and row["measuring_solution_ids"] == new and f"applies={new}]" in row["cascading_conditionals"]
    kept = {r["knowledge_id"]: r for r in read_csv(folder / "knowledge.csv")}
    assert kept["k1"]["solution_ids"] == new and f"merged into {new}" in archived_ids(cfg)[old]


def test_a_general_way_of_measuring_is_of_use_through_its_narrower_kinds():
    rows = {"narrow": {"specializes": "general"}, "general": {"specializes": "root"}, "root": {}, "other": {}}
    assert with_general_kinds({"narrow"}, rows) == {"narrow", "general", "root"}


def test_the_code_answers_the_approach_for_python_and_nobody_writes_it(own):
    cfg, loaded = own
    said = evolvability.answers_in_code(cfg, loaded, "leaderboard")
    assert "interface.py" in said["stable_part"] and "margin-leaderboard" in said["changeable_part"] and said["evidence"].startswith("esoi run ")
    assert evolvability.answers_in_code(cfg, loaded, "evaluate-a-condition") == {}


def test_every_metric_states_the_values_of_what_it_measures_with_and_names_nothing_retired(own):
    cfg, loaded = own
    retired = set(archived_ids(cfg))
    assert {"measure-measurement-quality", "measure-rating-quality", "measure-case-discrimination", "measure-structure-completeness"} <= retired
    for metric in loaded.metrics:
        assert not retired & set(ids(metric.get("measuring_solution_ids", ""))), metric["metric_id"]
    of = {m["metric_id"]: m for m in loaded.metrics}
    focus = labelled(of["metric-understand-next-focus"]["parameters"].partition('": "')[2].rstrip('"}'))
    assert focus["perspective"] == "the intent owner" and "0.75" in focus["right_outcome"]
    assert of["metric-specify-integrated-self"]["formula"] == "[(measure-success-share, 1)]"


def test_an_application_question_asks_about_the_subject_and_never_which_option_or_which_intent(own):
    """``principles/application_questions.md``: "Which" presupposes options, and a person never sees an intent. The wording of the six top-level solutions is the
    author's to change."""
    cfg, loaded = own
    top = {r["solution_id"] for r in read_csv(cfg.structure / "solutions.csv")} | {r["solution_id"] for r in read_csv(ROOT / "implementations/python/esoi/solutions.csv")}
    top |= {"measure-artifact-quality"}   # worded by the author himself (2027-01-01)
    retired = archived_ids(cfg)
    wrong = [(r["solution_id"], r["application_question"]) for r in loaded.every_solution() if r["solution_id"] not in retired and r["solution_id"] not in top
             and ({"which", "intent", "intents", "implementation", "implementations"} & set(r.get("application_question", "").lower().replace(",", " ").replace("?", " ").split()))]
    assert wrong == []
