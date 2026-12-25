"""Template version 10 in the library: sub-fields, column order, the ideal's link to solutions, the one-liner guidance and the field examples page."""
from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import fields, one_liner
from esoi.structure.intent_registry.specs import load_template
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from esoi.structure.intent_registry.template_sync import template as template_module
from esoi.understanding.readable_specs import field_examples

N_SENTENCE = "The below fields are not part of the solution's spec as there can be many answers; instead, end users may specify them per use:"
SKILL = """Intent specification:
- **Solution**: A strategic definition.
    - Specify:
        - Name: What is it called?
        - Approach (one-liner): An inspiring sentence.
        - Application Question (optional): What question would prompt the user to choose? The below fields are not part of the solution's spec as there can be many answers; instead, end users may specify them per use:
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
    assert keys == ["name", "approach", "application_question", "out_of_scope", "measures_of_success", "milestones"]
    answer = next(r for r in rows if r["field_key"] == "certainty")      # the guidance says they are not part of the spec: recorded per use
    assert answer["group"] == "use" and answer["required"] == "no" and answer["question"] == "Certainty"
    plain = SKILL.replace(" " + N_SENTENCE, "")
    rows, _ = template_module.parse(plain)      # without that sentence the sub-fields stay fields of their own
    assert [r["group"] for r in rows if r["field_key"] in ("application_answer", "certainty")] == ["specify", "specify"]


def test_per_use_fields_are_no_column_and_are_documented_apart():
    template = load_template()
    assert [r["field_key"] for r in template["application"]] == ["answer", "arguments", "certainty", "reason"] and [r["field_key"] for r in template["applied_solution"]] == ["reason", "operator", "implementation"]
    assert {r["group"] for k in ("application", "applied_solution") for r in template[k]} == {"edge"} and "certainty" not in [r["field_key"] for r in template["solution"]]
    assert "application_answer" not in fields.reordered(["solution_id"], [r["field_key"] for r in template["solution"] if r["group"] in ("specify", "interface")])
    section = template_module.render_section([r for rows in template.values() for r in rows])
    assert "Recorded where the solution is applied to an intent, not in the specification" in section and "| Application: Arguments | `parameters` | For each parameter" in section


def test_the_shipped_template_has_the_template_ten_fields_in_the_skill_order():
    solution = [r["field_key"] for r in load_template()["solution"] if r["group"] == "specify"]
    assert solution.index("measures_of_success") < solution.index("milestones")
    assert "application_answer" not in solution and "certainty" not in solution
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
    assert solutions[:3] == ["solution_id", "name", "approach"] and "research_question" not in solutions and solutions.index("milestones") > solutions.index("measures_of_success")
    assert "application_answer" not in solutions and "certainty" not in solutions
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


CONNECTIONS = """
    - Connects to:
        - **Metrics** that measure it
            - *Limitations* edge field (optional): What is not measured?
        - **Intents** the solution is applied to
            - *Reason* edge field (optional): Why was this solution chosen, instead of other solutions?
            - *Application* edge field (optional):
                - Answer (optional): This is used as the one-liner when a solution is applied.
                    - A deeper line is guidance.
                - Arguments (optional): For each parameter, what is its value?
                - Reason (optional): Why was this answer chosen?
            - *Operator* edge field (optional): Who carries it out?
        - **Problems** the solution addresses
            - Limitations (optional): What is left?
"""


def test_what_stands_beneath_a_link_is_a_field_of_it_by_its_place_with_or_without_the_words():
    from esoi.structure.intent_registry import edges, one_liner
    said = SKILL.rstrip() + CONNECTIONS
    rows, notes = template_module.parse(said)
    found = {(r["entity"], r["field_key"]): r for r in rows if r["group"] == "edge"}
    assert list(found) == [("applied_solution", "reason"), ("application", "answer"), ("application", "arguments"), ("application", "reason"), ("applied_solution", "operator")] and any("5 field(s) of a link" in n for n in notes)
    assert found[("application", "answer")]["one_liner"] == "yes" and found[("application", "answer")]["question"].endswith("A deeper line is guidance.")
    assert found[("application", "reason")]["question"] == "Why was this answer chosen?" and found[("applied_solution", "reason")]["question"].startswith("Why was this solution chosen")
    held = {"solution": [r for r in rows if r["entity"] == "solution"]}
    assert edges.columns_of(held, "solution") == ["metric_ids_limitations", "problem_ids_limitations"]      # a link that is a list of ids has a column beside it
    for other in (said.replace(" edge field", ""), said.replace("*", "").replace("Metrics that", "**Metrics** that").replace("Intents the", "**Intents** the").replace("Problems the", "**Problems** the").replace("- Solution:", "- **Solution**:")):
        assert template_module.parse(other)[0] == rows
    assert [edges.row_column(*k) for k in found] == ["reason", "application_answer", "parameters", "answer_reason", "operator"] and one_liner.applied_field() == "application_answer"
