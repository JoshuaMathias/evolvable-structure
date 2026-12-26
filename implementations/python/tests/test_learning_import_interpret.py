"""Interpreting a request (no keyword reading), learning ESOI, importing and retrofitting, reviewing labels and an owner's feedback."""
import json
import sys
from pathlib import Path

import pytest

from esoi.optimization.keep_metric_record import next_milestone
from esoi.optimization.leaderboard import case_identity
from esoi.optimization.measurement_harness.case_loading import load_cases
from esoi.standards.the_standard.scaffold import init, init_bare
from esoi.structure.intent_registry import add_intent, config as config_module, specs_edit
from esoi.structure.intent_registry.import_existing_material import import_material
from esoi.structure.intent_registry.record_the_latest_interaction import interactions
from esoi.structure.intent_registry.interpret_a_request import interpret
from esoi.structure.intent_registry.label_cases import labels
from esoi.ui.the_steps.learn_esoi import learn
from esoi.structure.intent_registry.tables import read_csv


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.delenv("ESOI_CLASSIFIER", raising=False)
    monkeypatch.delenv("ESOI_JUDGE", raising=False)
    (tmp_path / "esoi.toml").write_text("records.template_version = 12\n", encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    add_intent.run_cli(cfg, "My life", "I live well.", "key-ann", None, True, say=lambda t: None)
    (tmp_path / "esoi" / "solutions.csv").write_text("solution_id,name,purpose\nkeep-fit,Keep fit,Move daily.\n", encoding="utf-8")
    return tmp_path, cfg


def test_interpreting_hands_the_words_to_the_callers_classifier_or_asks_one_question_and_records_the_arm(project, monkeypatch):
    tmp, cfg = project
    a = interpret.interpret(cfg, "key-ann", "I want to get fitter")
    b = interpret.interpret(cfg, "key-ann", "how do I get more fit")
    assert a["arm"] == b["arm"] == "model-free" and a["choices"] == b["choices"]   # it reads nothing of the words: two wordings, one question
    assert {c["command"] for c in a["choices"]} >= {"esoi next --person key-ann --focus keep-fit"}
    assert interpret.interpret(cfg, "", "x")["error"].startswith("interpret needs the person key")
    (tmp / "fake_cls.py").write_text("def classify(text, candidates):\n    return {'choice': 'keep-fit'}\n", encoding="utf-8")
    (tmp / "paid_cls.py").write_text("PAID = True\ndef classify(text, candidates):\n    return {'choice': 'keep-fit'}\n", encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp))
    monkeypatch.setenv("ESOI_CLASSIFIER", "fake_cls:classify")
    assert interpret.interpret(cfg, "key-ann", "anything")["chosen"]["id"] == "keep-fit"
    monkeypatch.setenv("ESOI_CLASSIFIER", "paid_cls:classify")
    refused = interpret.interpret(cfg, "key-ann", "anything")
    assert refused["arm"] == "model-free" and "PAID = True" in refused["note"]   # a paid classifier is not called without approval
    assert interpret.interpret(cfg, "key-ann", "anything", paid_ok=True)["arm"] == "paid_cls:classify"
    monkeypatch.setenv("ESOI_CLASSIFIER", "fake_cls:classify")
    assert interpret.interpret(cfg, "key-ann", "x", classifier=lambda text, pool: {"choice": "not-offered"})["arm"] == "model-free"   # an answer outside the candidates is not taken
    arms = [i["arm"] for i in interactions.store_for(cfg).load("key-ann")["interpretations"]]
    assert "paid_cls:classify" in arms and arms.count("model-free") >= 4 and "I want to get fitter" not in json.dumps(interactions.store_for(cfg).load("key-ann"))   # the arm is kept, the words are not


def test_learn_explains_from_esois_own_text_only_when_the_person_lacks_it_and_never_guesses_a_topic(project, monkeypatch):
    tmp, cfg = project
    assert "intent" in "\n".join(learn.learn(cfg, "", "")[0]) and "problem" in "\n".join(learn.learn(cfg, "", "")[0])
    assert learn.learn(cfg, "no-such-topic", "key-bo")[1].startswith("'no-such-topic' is not a topic")
    asked = learn.learn(cfg, "problem", "key-bo")[0]
    assert asked[0].startswith("Do you already know") and "--explain" in asked[1] and "--known --apply" in asked[2]   # the model-free question with exact commands
    shown = "\n".join(learn.learn(cfg, "problem", "key-bo", explain=True)[0])
    assert "What a problem is:" in shown and "What it is not:" in shown
    learn.learn(cfg, "problem", "key-bo", known=True, apply=True)
    assert "has said they know problem" in learn.learn(cfg, "problem", "key-bo")[0][0]   # not asked again
    (tmp / "paid_judge.py").write_text("PAID = True\ndef judge(record, topic):\n    return {'lacks': False}\n", encoding="utf-8")
    (tmp / "judge.py").write_text("def judge(record, topic):\n    return {'lacks': False}\n", encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp))
    monkeypatch.setenv("ESOI_JUDGE", "paid_judge:judge")
    assert "PAID = True" in learn.learn(cfg, "ideal", "key-cy")[0][-1]
    monkeypatch.setenv("ESOI_JUDGE", "judge:judge")
    assert "has what ideal needs" in learn.learn(cfg, "ideal", "key-cy")[0][0]


def test_import_makes_knowledge_with_its_source_and_never_overwrites_and_retrofit_writes_only_what_is_missing(project, tmp_path_factory):
    tmp, cfg = project
    doc = tmp / "notes.md"
    doc.write_text("Our garden has six raised beds.\n\nshort\n\nThe beds are weeded by hand every Sunday.\n", encoding="utf-8")
    lines, error = import_material.import_document(cfg, "my-life", str(doc), "person", False)
    assert error is None and "2 paragraphs of notes.md" in lines[0] and "Would import" in lines[0] and import_material.import_document(cfg, "nope", str(doc))[1]
    import_material.import_document(cfg, "my-life", str(doc), "person", True)
    assert any("0 new, 2 already held" in line for line in import_material.import_document(cfg, "my-life", str(doc), "person", True)[0])   # held text is kept, not written again
    assert "Our garden has six raised beds." in next_milestone.existing_material(cfg, "my-life")
    built = tmp_path_factory.mktemp("built")
    for folder, name in (("src", "app.py"), ("docs", "a.md")):
        (built / folder).mkdir()
        (built / folder / name).write_text("x", encoding="utf-8")
    assert not (built / "esoi.toml").exists() and "Would write" in import_material.retrofit(str(built), "", False)[0][0]
    import_material.retrofit(str(built), "", True)
    rows = read_csv(built / "esoi" / "components.csv")
    assert {r["component_id"] for r in rows} == {"docs", "src"} and all(r["role"] == "" for r in rows)   # a role is the owner's to say
    (built / "esoi" / "components.csv").write_text("component_id,name,layer,path,role,solutions,documents\nsrc,src,core,src/**,The code,,\n", encoding="utf-8")
    import_material.retrofit(str(built), "", True)
    assert [r["role"] for r in read_csv(built / "esoi" / "components.csv") if r["component_id"] == "src"] == ["The code"]   # an existing row is never overwritten


def test_the_label_review_sheet_and_a_persons_correction_are_kept_apart_from_the_first_labels(tmp_path):
    init(tmp_path, "pkg", say=lambda t: None)
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    sheet = "\n".join(labels.sheet(cfg, "greet_a_person")[0])
    assert "a person has looked at 0" in sheet and "not looked at by a person" in sheet
    assert labels.correct(cfg, "greet_a_person", "G-9", "include", "yes", "w", "key-ann", True)[1].startswith("'G-9' is not a case")
    assert labels.correct(cfg, "greet_a_person", "G-2", "expect.eq.text", "Hi", "", "key-ann", True)[1].startswith("a label is a person's judgement")
    assert "Would write" in labels.correct(cfg, "greet_a_person", "G-2", "expect.eq.text", "Hello, Grace!", "owner review", "key-ann", False)[0][0]
    assert not (tmp_path / "evaluation" / "components" / "greet_a_person" / "case_corrections.csv").exists()   # a dry run writes nothing
    before = case_identity.cases_digest("greet_a_person", cfg.evaluation)
    assert "every result keeps counting" in labels.correct(cfg, "greet_a_person", "G-1", "", "", "owner review", "key-ann", True)[0][1]
    assert case_identity.cases_digest("greet_a_person", cfg.evaluation) == before and "corrected_by" not in load_cases("greet_a_person", cfg)[0]
    assert "looked at by key-ann" in "\n".join(labels.sheet(cfg, "greet_a_person")[0])
    labels.correct(cfg, "greet_a_person", "G-2", "expect.eq.text", "Hello, Grace!", "owner review", "key-ann", True)
    assert read_csv(tmp_path / "evaluation" / "components" / "greet_a_person" / "case_corrections.csv")[0]["judge"] == "human"
    corrected = case_identity.cases_digest("greet_a_person", cfg.evaluation)
    labels.correct(cfg, "greet_a_person", "G-3", "", "", "owner review", "key-ann", True)
    assert corrected != before and case_identity.cases_digest("greet_a_person", cfg.evaluation) == corrected
    assert "a person has looked at 3" in "\n".join(labels.sheet(cfg, "greet_a_person")[0])


def test_an_owners_feedback_waits_as_a_review_with_the_commands_that_look_put_back_and_write_better(project):
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    tmp, cfg = project
    lines, error = trace.feedback(cfg, "keep-fit", "The purpose misses shared gardens.", "key-ann", True)
    assert error is None and "esoi rollback keep-fit" in "\n".join(lines) and "esoi specs write keep-fit" in "\n".join(lines)
    out = []
    next_milestone.run_cli(cfg, "keep-fit", True, say=out.append)
    act = json.loads(out[0])["act"]
    assert act["kind"] == "review-after-change" and "key-ann says ESOI was applied wrongly on keep-fit" in act["text"]
    assert trace.feedback(cfg, "ghost", "x", "key-ann")[1].startswith("'ghost' is not a specification")
