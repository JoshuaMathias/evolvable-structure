"""Next focus with nothing but plain data: no product, no database, no model. The cases themselves are in ``evaluation/components/next_focus``."""
import json
import re
from pathlib import Path

import pytest

import esoi
from esoi.optimization.keep_metric_record import next_focus as rules
from esoi.optimization.keep_metric_record.interface import FocusUnderstanding, NeedsOfTheNextPriority

PACKAGE = Path(rules.__file__).resolve().parents[2]
CASES = json.loads((PACKAGE.parent / "evaluation/components/next_focus/cases.json").read_text(encoding="utf-8"))
GARDEN = {"now": "2026-06-15", "intents": [{"intent_id": "garden", "solutions": [
    {"solution_id": "water", "inputs": [{"name": "when", "leads": True}], "milestones": [{"key": "tomatoes", "measured": True}]}]}]}


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_each_case(case, monkeypatch):
    monkeypatch.syspath_prepend(str(PACKAGE.parent / "evaluation/components"))
    from next_focus.impls import needs_first
    got = needs_first.build(None)(case["kind"], case["args"])
    assert {k: got[k] for k in case["expect"]["eq"]} == case["expect"]["eq"], case["description"]


def test_the_steps_are_the_author_s_own_by_number_and_name():
    text = (PACKAGE / "data/skill/evolvable-structure/steps.md").read_text(encoding="utf-8")
    for number, name in rules.STEPS.items():
        written = re.search(rf"^{number}\. \*\*(.+?)\*\*", text, re.M).group(1)
        assert written.startswith(name.rstrip(".")), f"step {number} now reads {written!r}"
    assert {k.step for k in rules.LACKS.values()} <= set(rules.STEPS)


def test_every_gap_names_a_solution_this_library_has():
    from esoi.structure.library_adoption.applied import package_lookup, parse_origin
    for lack, kind in rules.LACKS.items():
        assert package_lookup(parse_origin(f"@esoi/{kind.applies}"), ""), f"{lack} is filled by {kind.applies}"


def test_it_runs_by_its_id_and_its_interface_from_plain_data():
    found = esoi.run("understand-next-focus", GARDEN)
    assert [(c.kind, c.lack, c.needed) for c in found.candidates] == [("answer", "", "holds_up"), ("specify", "plan", "holds_up"), ("specify", "metric", "serves_next")] and found.priority.milestone == "tomatoes"
    assert isinstance(NeedsOfTheNextPriority(), FocusUnderstanding)
    assert esoi.next_focus.situation(json.loads(json.dumps(GARDEN))) == rules.situation(GARDEN)


def test_a_caller_that_can_show_only_some_kinds_gets_those_in_the_same_order():
    everything, some = rules.next_focus(GARDEN), rules.next_focus({**GARDEN, "kinds": ["specify"]})
    assert [c for c in everything.candidates if c.kind == "specify"] == list(some.candidates) and len(everything.candidates) > len(some.candidates)


def test_what_was_put_aside_for_good_stays_listed_and_lets_the_next_ask():
    first, *rest = rules.next_focus(GARDEN).interrupting
    after = rules.next_focus({**GARDEN, "set_aside": [first.candidate_id]})
    assert [c.candidate_id for c in after.interrupting] == [c.candidate_id for c in rest] and after.candidates[0].set_aside


def test_a_misspelled_fact_is_an_error_and_never_ignored():
    with pytest.raises(ValueError, match="milestons"):
        rules.situation({"intents": [{"intent_id": "garden", "solutions": [{"solution_id": "water", "milestons": []}]}]})
    with pytest.raises(ValueError, match="a match is for one of"):
        rules.next_focus({"intents": [{"intent_id": "garden", "matches": [{"lack": "shoes"}]}]})


def test_a_project_s_own_specifications_are_a_situation(cfg):
    held = rules.of_project(cfg)
    found = rules.next_focus(held)
    assert held.intents and found.priority and all(c.kind in (rules.LOOK_BACK, rules.SPECIFY) for c in found.candidates)
    assert not any(c.lack == "problems" for c in found.candidates if c.intent_id == found.priority.intent_id)


def test_the_level_lacks_a_line_for_what_has_only_a_name_and_for_a_problem_nothing_serves():
    from types import SimpleNamespace
    solution = {"solution_id": "water", "intent_id": "garden", "name": "Water", "approach": "Water before the heat.", "problem_ids": "prob-dry"}
    problem = lambda ident, said: {"problem_id": ident, "intent_id": "garden", "description": said}      # noqa: E731
    loaded = SimpleNamespace(problems=[problem("prob-dry", "The soil dries out."), problem("prob-slugs", "Slugs eat the leaves.")], ideals=[],
                             every_solution=lambda: [solution, {**solution, "solution_id": "fence", "approach": ""}, {**solution, "solution_id": "bought", "approach": "", "adopts": "@shop/bought"},
                                                     {**solution, "solution_id": "cook", "intent_id": "kitchen", "approach": ""}])
    assert rules.outline_gaps(loaded, "garden") == ("fence", "prob-slugs")
