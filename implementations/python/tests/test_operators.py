"""Who normally carries out a solution: how the field is written, who is needed, and where it is shown."""
import re

import pytest

from esoi.optimization.keep_metric_record import next_focus, next_milestone
from esoi.structure.intent_registry import config as config_module, operators, registry
from esoi.structure.intent_registry.rowedit import edit_row


@pytest.mark.parametrize("text", ["", "Ana (human)", "Ana (human, required)", "Ana (human); nightly run (automation)", "[Ana (human); Ben (human, required)]; [auditor (entity)]",
                                  "[[Ana (human)]; [Ben (AI)]]; [[auditor (entity)]]"])
def test_what_is_written_is_what_is_read(text):
    assert operators.render(operators.parse(text)) == text


@pytest.mark.parametrize("text, present, lacks", [
    ("Ana (human)", [], []),                                                # who normally does it: anyone can
    ("Ana (human); Ben (human)", [], []),
    ("Ana (human, required)", [], [["Ana"]]),
    ("Ana (human, required); Ben (human)", ["ben"], [["Ana"]]),             # all that are marked, not any one
    ("Ana (human, required); Ben (human, required)", ["Ana"], [["Ana", "Ben"]]),
    ("[Ana (human); Ben (human)]; [auditor (entity)]", ["ben"], [["auditor"]]),   # every inner list, by at least one of it
    ("[Ana (human); Ben (human)]; [auditor (entity)]", ["Ana", "Auditor"], []),
    ("[Ana (human, required); Ben (human)]; [auditor (entity)]", ["Ben", "auditor"], [["Ana"]]),
    ("[[Ana (human)]; [Ben (AI)]]; [[auditor (entity)]]", ["Ana", "auditor"], [["Ben"]])])   # the innermost lists count
def test_who_is_missing(text, present, lacks):
    assert [[o.name for o in group] for group in operators.missing(operators.parse(text), present)] == lacks


@pytest.mark.parametrize("text, why", [("Ana", "doesn't say what kind"), ("Ana (robot)", "no kind of operator"), ("Ana (human, sometimes)", "more than a type"),
                                       ("[Ana (human)", "never closed"), ("Ana (human); [Ben (AI)]", "mixes"), ("[]", "is not one list")])
def test_a_field_that_cannot_be_read_says_why_and_how_to_write_it(text, why):
    (line,) = operators.findings([{"solution_id": "x", "operator": text}])
    assert line.startswith("R9 x: ") and why in line and "next: write `name (type)`" in line


def test_nothing_is_said_of_an_empty_field_and_a_project_adds_its_own_types():
    assert operators.findings([{"solution_id": "x"}, {"solution_id": "y", "operator": ""}]) == []
    assert operators.findings([{"solution_id": "x", "operator": "Weavers (guild)"}], ["guild"]) == []
    assert operators.as_data("Weavers (Guild, required)", ["guild"]) == [{"name": "Weavers", "type": "guild", "required": True}]


def test_in_words():
    assert operators.in_words("Ana (human); Ben (human)") == "Ana (human) or Ben (human)"
    assert operators.in_words("Ana (human, required)") == "Ana (human), who can't be replaced"


def test_a_solution_says_who_does_it_and_next_and_the_pages_show_it(cfg):
    from esoi.structure.intent_registry.rowedit import valid_fields, locate
    assert "operator" in valid_fields(locate(cfg, "greet-a-person"))
    edit_row(cfg.structure, "solutions.csv", "solution_id", "greet-a-person", {"operator": "Weavers (guild)"})
    toml = cfg.root / "esoi.toml"
    toml.write_text(re.sub(r"(?m)^\[records\]$", '[records]\noperator_types = ["guild"]', toml.read_text(encoding="utf-8")), encoding="utf-8")
    cfg = config_module.load(cfg.root)
    loaded = registry.load(cfg)
    row = next(r for r in loaded.every_solution() if r["solution_id"] == "greet-a-person")
    assert next_milestone.operator_of(cfg, row) == {"operator": "Weavers (guild)", "operator_briefing": "esoi spec prompt greet-a-person"}
    assert next_milestone.operator_of(cfg, {"solution_id": "x"}) == {}
    from esoi.structure.intent_registry import intents
    top = intents.discover(cfg)[0]
    result = next_milestone.for_intent(cfg, loaded, top, all_solutions=True)
    assert "Normally done by:  Weavers (guild) (what to know first: `esoi spec prompt greet-a-person`)" in "\n".join(next_milestone.render(loaded, result))
    lines = []
    assert next_focus.run_cli(cfg, say=lines.append) == 0
    held = next_focus.of_project(cfg)
    assert [s.operator for i in held.intents for s in i.solutions if s.solution_id == "greet-a-person"] == ["Weavers (guild)"]
    from esoi.__main__ import main
    main(["--config", str(cfg.root), "check", "--write-docs"])
    assert "**Normally carried out by:** Weavers (guild)" in (cfg.structure / "README.md").read_text(encoding="utf-8")


def test_the_focus_carries_the_operator_of_the_solution_applied():
    found = next_focus.next_focus({"now": "2026-12-24", "intents": [{"intent_id": "garden", "solutions": [
        {"solution_id": "water", "operator": "Ana (human)", "inputs": [{"name": "question", "leads": True}]}]}]})
    assert [c.operator for c in found.candidates if c.solution_id == "water" and c.kind == next_focus.ANSWER] == ["Ana (human)"]


def ask(*inputs):
    found = next_focus.next_focus({"now": "2026-12-24", "intents": [{"intent_id": "garden", "solutions": [{"solution_id": "water", "inputs": list(inputs)}]}]})
    return [(c.kind, c.waits_on) for c in found.candidates if c.candidate_id == "use:garden:water"]


def test_the_application_question_stands_for_the_parameters_and_never_for_an_input():
    question, answered = {"name": "question", "leads": True}, {"name": "question", "leads": True, "held": {"text": "by hand", "by_owner": True, "certainty": 1.0, "at": "2026-12-23"}}
    draft = {"held": {"text": "roses", "at": "2026-12-23"}}
    assert ask(question, {"name": "how", **draft}) == []                                             # a parameter given one by one: the question isn't asked over it
    assert ask(question, {"name": "bed", "is_input": True, "held": {"text": "roses", "by_owner": True}}) == [(next_focus.ANSWER, ("question",))]
    assert ask(answered, {"name": "how", **draft}) == []                                             # the answer stands for the draft of a parameter
    assert ask(answered, {"name": "bed", "is_input": True, **draft}) == [(next_focus.CONFIRM, ("bed",))]
