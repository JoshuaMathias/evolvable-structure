"""The four statements of the root structure that ``apply-framework``'s review reports, and the form check (tier 2 of Application effort) that
the guidance covers every template field and each statement."""
from types import SimpleNamespace

import pytest

from esoi.ui import apply_esoi
from esoi.standards.the_standard import scaffold


@pytest.fixture()
def project(tmp_path):
    scaffold.init(tmp_path, package="demo", say=lambda text: None)
    return str(tmp_path)


GUIDANCE = ("The intent is specified so others can begin to carry it out. Everything implemented falls under a solution. Each solution has "
            "one authoritative metric and a selected implementation. Structure enables the automatic use of the best implementation.")


def test_a_field_is_named_by_its_key_or_its_label():
    assert apply_esoi.names_field("Solution Coherence: one paragraph", "solution_coherence")
    assert apply_esoi.names_field("see solution_coherence", "solution_coherence")
    assert apply_esoi.names_field("What it's not: scope", "what_it_is_not") is False
    assert apply_esoi.names_field("Measures of Success", "measures_of_success")
    assert not apply_esoi.names_field("a solutions list", "solution_coherence")


def test_the_form_check_names_each_uncovered_field_and_statement(project):
    form = apply_esoi.guidance_form(project, "nothing relevant")
    assert form["passed"] is False and form["fields"] > 0
    assert "intent.name" in form["uncovered_fields"]
    assert form["uncovered_statements"] == ["specified", "comprehensive", "measured", "selected"]


def test_the_form_check_passes_when_every_field_and_statement_is_covered(project):
    from esoi.structure.intent_registry.registry import load_project
    from esoi.structure.intent_registry.template_sync.template import load_for
    keys = {row["field_key"] for rows in load_for(load_project(project)[0]).values() for row in rows}
    form = apply_esoi.guidance_form(project, GUIDANCE + " " + " ".join(sorted(keys)))
    assert form == {**form, "uncovered_fields": [], "uncovered_statements": [], "passed": True}


def test_the_statements_are_reported_with_what_answers_them(project):
    parts = {"understanding": {"specification-writing": {"rated": 4, "passing": 4}}, "structure": {"ownership-map": ["a.py"]}}
    found = {one["statement"]: one for one in apply_esoi.root_structure(project, parts)["statements"]}
    assert list(found) == ["specified", "comprehensive", "measured", "selected"]
    assert found["specified"]["holds"] is True and "4 of 4" in found["specified"]["evidence"]
    assert found["comprehensive"]["holds"] is False and "1 files" in found["comprehensive"]["evidence"]
    assert found["selected"]["holds"] is None and found["selected"]["answered_by"] == "runtime"
    assert all(isinstance(one["covered_by_guidance"], bool) for one in found.values())


def test_a_solution_without_an_authoritative_metric_or_selection_breaks_the_third_statement(project, monkeypatch):
    from esoi.structure.intent_registry import registry
    rows = [{"solution_id": "a", "authoritative_metric_id": "m", "selected": "x"}, {"solution_id": "b", "authoritative_metric_id": "m", "selected": ""}]
    monkeypatch.setattr(registry, "load_project", lambda path: (None, SimpleNamespace(every_solution=lambda: rows)))
    held, evidence = apply_esoi.holds("measured", {"structure": {}}, project)
    assert held is False and "1 of 2" in evidence and "lacking: b" in evidence
    rows[1]["selected"] = "y"
    assert apply_esoi.holds("measured", {"structure": {}}, project)[0] is True


def test_the_fourth_statement_holds_when_the_assembler_offers_the_arm_the_records_select(project):
    chosen = SimpleNamespace(name="rule-script")
    assert apply_esoi.holds("selected", {"runtime": {"implementation-selection": chosen, "assemble-by-name": ["rule-script"]}}, project)[0] is True
    assert apply_esoi.holds("selected", {"runtime": {"implementation-selection": chosen, "assemble-by-name": ["other"]}}, project)[0] is False
