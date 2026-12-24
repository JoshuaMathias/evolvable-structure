"""How a metric reads on a specifications page: headed by the solution it measures, a Measured by list, parameters as a sub-list per method."""
import json

from esoi.structure.intent_registry import registry
from esoi.understanding.specification_correction import spec_page_metric as view
from esoi.understanding.specification_correction import spec_page_sync as sync
from test_beside_code import beside
from test_spec_pages import SAY, page_of, written
from esoi.structure.intent_registry.rowedit import add_row

HEADER = ["metric_id", "record", "solution_ids", "measuring_solution_ids", "parameters"]
QUESTION = "What do you measure, and what counts as success?"


def with_metrics(cfg, metrics):
    """The beside fixture plus two measuring solutions and ``metrics`` (rows of HEADER) of the solution speak-a-greeting."""
    folder, after = beside(cfg)
    for sid, name in (("real-measurement", "Real measurement"), ("resource-metering", "Resource metering")):
        add_row(folder, "solutions.csv", ["solution_id", "name", "purpose", "application_question"],
                {"solution_id": sid, "name": name, "purpose": f"Purpose of {name}.", "application_question": QUESTION if sid == "real-measurement" else ""})
    for row in metrics:
        add_row(folder, "metrics.csv", HEADER, dict(zip(HEADER, row)))
    return folder, after


def section(text, heading):
    start = text.index(f"### {heading}")
    end = text.find("\n### ", start + 5)
    return text[start: end if end > 0 else len(text)]


def test_a_metric_is_headed_by_the_solution_it_measures_then_its_id_and_link_then_the_record_then_who_measures_it(cfg):
    answers = json.dumps({"real-measurement": "The tagged requests, held out. Better is a larger share.", "resource-metering": "Calls per request."})
    folder, after = with_metrics(cfg, [["metric-speak-a-greeting", "The share right, from 0 to 1; higher is better.", "speak-a-greeting", "real-measurement;resource-metering", answers]])
    written(after)
    body = section(page_of(after, folder).read_text(encoding="utf-8"), "Metric for Check the project structure")
    lines = [ln for ln in body.splitlines() if ln.strip() and not ln.startswith("<!--")]
    assert lines[1] == "**Metric id:** metric-speak-a-greeting · **Measures:** [speak-a-greeting](#speak-a-greeting)"
    assert body.index("**Metric id:**") < body.index("**Formula:**") < body.index("**Record:**") < body.index("**Measured by:**")
    assert "> - **Real measurement** ([real-measurement](#real-measurement)): Purpose of Real measurement." in body
    assert "> - **Resource metering** ([resource-metering](#resource-metering)): Purpose of Resource metering." in body
    assert "> **Formula:** The share right, from 0 to 1; higher is better." in body   # no formula column: the legacy text stands in
    assert "### metric-speak-a-greeting" not in page_of(after, folder).read_text(encoding="utf-8")


def test_a_solution_with_several_metrics_gets_the_distinguishing_part_of_each_id_and_never_an_invented_label():
    names = {"speak": "Speak"}
    metrics = [{"metric_id": "metric-speak", "solution_ids": "speak"}, {"metric_id": "metric-speak-cost", "solution_ids": "speak"}, {"metric_id": "metric-speak-rate-of-speech", "solution_ids": "speak"}]
    assert view.titles(metrics, names) == {"metric-speak": "Metric for Speak", "metric-speak-cost": "Metric for Speak (cost)", "metric-speak-rate-of-speech": "Metric for Speak (rate-of-speech)"}
    assert view.titles(metrics[:1], names) == {"metric-speak": "Metric for Speak"}
    assert view.titles([{"metric_id": "metric-x", "solution_ids": "unknown"}], names) == {}


def test_parameters_are_a_sub_list_per_method_with_its_question_and_answer_never_a_json_line(cfg):
    answers = json.dumps({"real-measurement": "The tagged requests.", "resource-metering": "Calls per request."})
    folder, after = with_metrics(cfg, [["metric-speak-a-greeting", "The share right.", "speak-a-greeting", "real-measurement;resource-metering", answers]])
    written(after)
    text = page_of(after, folder).read_text(encoding="utf-8")
    assert '{"real-measurement"' not in text
    assert ("**Parameters:**\n\n- **Real measurement** ([real-measurement](#real-measurement))\n"
            f"  - **Question:** {QUESTION}\n  - **Answer:** The tagged requests.\n") in text.replace("**Parameters:**\n- ", "**Parameters:**\n\n- ")
    assert "- **Resource metering** ([resource-metering](#resource-metering))\n  - **Question:** " + QUESTION + "\n  - **Answer:** Calls per request." in text
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []


def test_a_plain_text_parameters_cell_is_the_answer_of_its_one_method_and_reads_back_unchanged(cfg):
    folder, after = with_metrics(cfg, [["metric-speak-a-greeting", "The share right.", "speak-a-greeting", "real-measurement", "Held out requests."]])
    written(after)
    text = page_of(after, folder).read_text(encoding="utf-8")
    assert "- **Real measurement** ([real-measurement](#real-measurement))\n  - **Question:** " + QUESTION + "\n  - **Answer:** Held out requests." in text
    found = sync.plans(after, registry.load(after))
    assert all(not (p.human or p.conflicts or p.problems or p.stale) for p in found)


def test_an_edited_answer_and_a_heading_edit_reach_the_right_metric(cfg):
    answers = json.dumps({"real-measurement": "Old answer.", "resource-metering": "Calls."})
    folder, after = with_metrics(cfg, [["metric-speak-a-greeting", "The share right.", "speak-a-greeting", "real-measurement;resource-metering", answers]])
    written(after)
    path = page_of(after, folder)
    path.write_text(path.read_text(encoding="utf-8").replace("  - **Answer:** Old answer.", "  - **Answer:** New answer."), encoding="utf-8")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    row = next(m for m in registry.load(after).metrics if m["metric_id"] == "metric-speak-a-greeting")
    assert json.loads(row["parameters"]) == {"real-measurement": "New answer.", "resource-metering": "Calls."}
    assert "New answer." in path.read_text(encoding="utf-8")


def test_show_prints_the_section_of_a_metric_by_its_id_and_edit_reads_it_back(cfg):
    folder, after = with_metrics(cfg, [["metric-speak-a-greeting", "The share right.", "speak-a-greeting", "real-measurement", "Held out."]])
    written(after)
    from esoi.understanding.specification_correction import spec_page_commands as commands
    doc = commands.document(after, "metric-speak-a-greeting")
    assert doc.startswith("## Metrics\n\n### Metric for Check the project structure") and "Held out." in doc
    out = []
    assert commands.edit_text(after, "metric-speak-a-greeting", doc.replace("The share right.", "The share right, higher is better."), "", "person", lambda: [], out.append) == 0
    assert next(m for m in registry.load(after).metrics if m["metric_id"] == "metric-speak-a-greeting")["record"] == "The share right, higher is better."


def test_one_line_is_the_first_sentence_clipped_and_an_id_adds_its_distinguishing_part():
    assert view.one_line("First one. Second one.") == "First one."
    assert len(view.one_line("x" * 500)) == view.ONE_LINE_CHARS
    assert view.distinguishing_part("metric-speak-cost", "speak") == "cost"


def test_a_metric_without_any_formula_or_legacy_text_says_so_and_still_lists_who_measures_it(cfg):
    folder, after = with_metrics(cfg, [["metric-speak-a-greeting", "", "speak-a-greeting", "real-measurement", ""]])
    written(after)
    body = section(page_of(after, folder).read_text(encoding="utf-8"), "Metric for Check the project structure")
    assert "> **Formula:** No formula is written yet" in body
    assert body.index("**Formula:**") < body.index("**Measured by:**")
    assert "> - **Real measurement** ([real-measurement](#real-measurement)): Purpose of Real measurement." in body


def test_a_solution_section_lists_its_fields_in_the_order_of_the_template_with_bold_labels(cfg):
    folder, after = with_metrics(cfg, [])
    written(after)
    body = section(page_of(after, folder).read_text(encoding="utf-8"), "speak-a-greeting")
    labels = [ln.split(":**")[0][2:] for ln in body.splitlines() if ln.startswith("**") and ":**" in ln]
    assert labels
    order = ["Name", "Approach", "Purpose", "Description", "Out of scope", "Application question"]
    seen = [x for x in labels if x in order]
    assert seen == sorted(seen, key=order.index)
