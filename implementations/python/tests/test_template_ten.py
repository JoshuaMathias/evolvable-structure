"""Template version 10 in the library: sub-fields, column order, the ideal's link to solutions, the one-liner guidance and the field examples page."""
from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import fields, one_liner
from esoi.structure.intent_registry.specs import load_template
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from esoi.structure.intent_registry.template_sync import template as template_module
from esoi.understanding.readable_specs import field_examples

SKILL = """Intent specification:
- **Solution**: A strategic definition.
    - Specify:
        - Name: What is it called?
        - Approach (one-liner): An inspiring sentence.
        - Application Question (optional): What question would prompt the user to choose?
            - Application Answer (optional)
            - Certainty (optional)
        - Out of Scope (optional): What is avoided?
        - Measures of Success: What would indicate success?
        - Milestones: What are the priorities?
            - End condition (optional): When it stops being a priority.
"""


def test_a_bare_label_under_a_field_is_a_field_of_its_own_and_a_deeper_line_with_a_colon_is_guidance():
    rows, _ = template_module.parse(SKILL)
    keys = [r["field_key"] for r in rows if r["entity"] == "solution" and r["group"] == "specify"]
    assert keys == ["name", "approach", "application_question", "application_answer", "certainty", "out_of_scope", "measures_of_success", "milestones"]
    answer = next(r for r in rows if r["field_key"] == "certainty")
    assert answer["required"] == "no" and answer["question"] == "Certainty"


def test_the_shipped_template_has_the_template_ten_fields_in_the_skill_order():
    solution = [r["field_key"] for r in load_template()["solution"] if r["group"] == "specify"]
    assert solution.index("measures_of_success") < solution.index("milestones")
    assert solution[solution.index("application_question"):solution.index("application_question") + 3] == ["application_question", "application_answer", "certainty"]
    assert "artifacts" in [r["field_key"] for r in load_template()["implementation"]]


def test_the_template_fields_of_a_header_trade_places_in_the_template_order_and_the_other_columns_stay():
    order = ["name", "approach", "measures_of_success", "milestones"]
    header = ["solution_id", "name", "approach", "milestones", "knowledge", "measures_of_success", "problem_ids"]
    assert fields.reordered(header, order) == ["solution_id", "name", "approach", "measures_of_success", "knowledge", "milestones", "problem_ids"]


def test_renaming_adds_the_template_ten_columns_orders_them_and_fills_the_ideals_solutions(tmp_path):
    folder = tmp_path / "f"
    folder.mkdir()
    write_csv(folder / "solutions.csv", ["solution_id", "name", "approach", "milestones", "measures_of_success", "ideal_ids"],
              [{"solution_id": "s1", "name": "S", "approach": "Do.", "milestones": "1. m", "measures_of_success": "ok", "ideal_ids": "i1"}])
    write_csv(folder / "ideals.csv", ["ideal_id", "name", "problem_ids"], [{"ideal_id": "i1", "name": "I", "problem_ids": "p1"}])
    write_csv(folder / "implementations.csv", ["implementation_id", "filepath", "name", "disadvantages"],
              [{"implementation_id": "s1:x", "filepath": "a/b.py::X", "name": "X", "disadvantages": "d"}])
    done = fields.rename_tree([folder], load_template(), True)
    solutions = read_header(folder / "solutions.csv")
    assert solutions[:4] == ["solution_id", "name", "approach", "research_question"] and solutions.index("milestones") > solutions.index("measures_of_success")
    assert solutions[solutions.index("application_question"):][:3] == ["application_question", "application_answer", "certainty"]
    assert read_header(folder / "implementations.csv") == ["implementation_id", "name", "disadvantages", "artifacts"]
    assert read_csv(folder / "implementations.csv")[0]["artifacts"] == "a/b.py::X"   # the code reference moved with its column
    assert read_header(folder / "ideals.csv") == ["ideal_id", "name", "problem_ids", "solution_ids"] and read_csv(folder / "ideals.csv")[0]["solution_ids"] == "s1"
    assert any("solution_ids filled" in line for line in done)
    assert fields.rename_tree([folder], load_template(), True) == []   # a second run changes nothing


def test_the_one_liner_guidance_is_no_stricter_than_the_author_and_the_approach_alone_is_kept_to_one_sentence():
    ask = {"question": "What is it?", "one_liner": "yes", "field_key": "description"}
    text = one_liner.guidance(ask)
    assert "not always one sentence nor always more than one" in text and "specification quality metric decides" in text
    assert "single short sentence" not in text and "one sentence" in one_liner.guidance(dict(ask, field_key="approach")).split("not always")[1]
    assert "limit it to one sentence" not in text and "limit it to one sentence" in one_liner.guidance(dict(ask, field_key="approach"))


def test_the_field_examples_page_quotes_the_records_and_is_reported_when_it_drifts(cfg):
    problem = read_csv(cfg.structure / "problems.csv")[0]["problem_id"]
    cfg.examples = {"page": "docs/reference/field-examples.md", "records": [problem]}
    (cfg.root / "docs" / "reference").mkdir(parents=True)
    assert field_examples.stale(cfg) and field_examples.write(cfg, say=lambda text: None) == 1
    page = (cfg.root / "docs" / "reference" / "field-examples.md").read_text()
    row = read_csv(cfg.structure / "problems.csv")[0]
    assert f"`{problem}`" in page and f"> {row['description']}" in page and "_Prompt:" in page
    assert field_examples.stale(cfg) == []
