"""The one-liner of each specification type (SKILL.md's ``(one-liner)`` mark), the fields a metric shares with a solution, and the metric's
``limitations`` (first named ``disadvantages``)."""
from esoi.structure.intent_registry import fields, one_liner, specs
from esoi.structure.intent_registry.template_sync import template
from esoi.understanding.readable_specs.readme_view import list_item, spec_cell

SKILL = """Intent specification:
- **Intent**: A container.
    - Specify:
        - Name: What is it called?
        - Vision Statement (one-liner): What is this intent manifesting?
The five specification templates within an intent (each intent can have multiple of each):
- **Problem**: A problem.
    - Specify:
        - Description (one-liner): What is the problem?
        - Workarounds (optional): What else was tried?
- **Ideal**: An ideal.
    - Specify:
        - Name: What is it called?
        - Principle (one-liner): What does this ideal ask for?
- **Solution**: A solution.
    - Specify:
        - Name: What is it called?
        - Purpose: Why does it exist?
        - Approach (one-liner): How does it solve problems?
- **Implementation**: A way.
    - Specify:
        - Description: What is it?
- **Metric**: A measure.
    - Note: Metrics can also be solutions; the name and purpose fields are the same as solution's fields.
    - Specify:
        - Name: What is measured?
        - Purpose (one-liner, optional; a note): What does it ensure?
        - Limitations (optional): What can it not see?
"""


def parsed():
    rows, _ = template.parse(SKILL)
    out = {}
    for row in rows:
        out.setdefault(row["entity"], []).append(row)
    return out


def test_the_marker_is_read_off_the_label_and_combines_with_optional():
    tpl = parsed()
    assert one_liner.fields(tpl) == {"intent": "vision_statement", "problem": "description", "ideal": "principle",
                                     "solution": "approach", "metric": "purpose"}
    purpose = next(r for r in tpl["metric"] if r["field_key"] == "purpose")
    assert purpose["required"] == "no" and purpose["one_liner"] == "yes" and purpose["question"] == "What does it ensure?"


def test_the_types_follow_the_skill_order_with_ideal_before_solution():
    assert template.ENTITIES == ["intent", "problem", "ideal", "solution", "implementation", "metric"]


def test_a_metric_reuses_the_solution_name_and_purpose_definitions():
    tpl = parsed()
    shared = {r["field_key"]: r["same_as"] for r in tpl["metric"] if r["same_as"]}
    assert shared == {"name": "solution.name", "purpose": "solution.purpose"}
    assert template.shared_definition(tpl, "metric", "purpose")["question"] == "Why does it exist?"
    assert template.shared_definition(tpl, "metric", "limitations")["entity"] == "metric"


def test_the_shipped_template_marks_one_field_per_type_and_implementation_none():
    assert one_liner.fields() == {"intent": "vision_statement", "problem": "description", "ideal": "principle",
                                  "solution": "approach", "metric": "purpose"}
    assert one_liner.field_of("implementation") == ""


def test_lists_show_name_then_one_liner():
    row = {"solution_id": "s1", "name": "Greeter", "approach": "Format the name\n into the greeting.", "purpose": "Other."}
    assert one_liner.line("Greeter", row, "solution") == "Greeter: Format the name into the greeting."
    assert spec_cell(row, "solution_id") == "**Greeter:** Format the name into the greeting."
    assert list_item({"problem_id": "p1", "name": "Cold greetings", "description": "Greetings feel cold. More text."}, "problem_id") == \
        "- Cold greetings (`p1`): Greetings feel cold. More text."
    assert list_item({"ideal_id": "i1", "principle": "Greet warmly."}, "ideal_id") == "- Greet warmly. (`i1`)"


def test_the_one_liner_is_guidance_for_the_writer_never_a_limit():
    row = {"question": "What is the problem?", "one_liner": "yes"}
    assert one_liner.guidance(row).startswith("What is the problem? (One-liner:")
    assert one_liner.guidance({"question": "Why?", "one_liner": "no"}) == "Why?"


def test_a_template_copy_without_the_column_reads_the_shipped_mapping():
    old = {"problem": [{"entity": "problem", "field_key": "description", "question": "?", "group": "specify", "required": "yes"}]}
    assert one_liner.field_of("problem", old) == "description"


def test_a_metric_row_with_the_old_disadvantages_column_reads_as_limitations():
    row = fields.upgrade_row("metric", {"metric_id": "m", "disadvantages": "Blind to tone."})
    assert row["limitations"] == "Blind to tone." and "disadvantages" not in row
    kept = fields.upgrade_row("metric", {"metric_id": "m", "disadvantages": "old", "limitations": "new"})
    assert kept["limitations"] == "new"
    implementation = fields.upgrade_row("implementation", {"disadvantages": "Slow."})
    assert implementation == {"disadvantages": "Slow."}
    assert specs.RENAMED_COLUMNS["metrics.csv"]["disadvantages"] == "limitations"
