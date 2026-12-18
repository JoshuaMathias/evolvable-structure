"""The field-examples page: it covers every kind the configuration names (intent, problem, ideal, solution, implementation,
metric), a metric's cascading conditionals render as nested settings and text, and the skill copy refreshes from it."""
from esoi.understanding.readable_specs import field_examples
from esoi.structure.intent_registry.tables import read_csv, write_csv, read_header


def set_metric_example(cfg):
    """Give the scaffold's one metric a cascade with a text field, and name it in [examples]."""
    path = cfg.structure / "metrics.csv"
    rows, cols = read_csv(path), read_header(path)
    cols = cols + [c for c in ("cascading_conditionals", "cascading_conditionals_instruction") if c not in cols]
    for row in rows:
        if row["metric_id"] == "purpose-met":
            row["cascading_conditionals"] = "offline [sample=full | real=no | gate=all-pass]"
            row["cascading_conditionals_instruction"] = '{"offline": "Run the free check by hand."}'
    write_csv(path, cols, rows)
    cfg.examples = {"page": "field-examples.md", "records": ["purpose-met"]}


def test_a_metric_is_covered_and_its_cascade_renders_nested(cfg):
    set_metric_example(cfg)
    page = field_examples.render(cfg)
    assert "## Metric for Greetings sent (`purpose-met`)" in page   # never the bare id: the solution it measures names it
    assert "<sub>Applies: Purpose met</sub>" in page
    assert "- **offline** (sample=full, real=no, gate=all-pass)" in page
    assert "  - **Instruction**: Run the free check by hand." in page


def test_the_skill_text_drops_the_page_s_own_title_and_intro_and_covers_every_kind(cfg):
    set_metric_example(cfg)
    text = field_examples.skill_text(cfg)
    assert text.startswith(field_examples.SKILL_INTRO)
    assert "an implementation or a metric" in field_examples.SKILL_INTRO
    assert "# Field examples" not in text[len(field_examples.SKILL_INTRO):]
    assert "## Metric for Greetings sent (`purpose-met`)" in text


def test_refresh_skill_source_writes_once_and_is_then_current(cfg, tmp_path):
    set_metric_example(cfg)
    skill_dir = tmp_path / "skill"
    (skill_dir / "principles").mkdir(parents=True)
    assert field_examples.refresh_skill_source(cfg, skill_dir, say=lambda t: None) == 1
    assert field_examples.refresh_skill_source(cfg, skill_dir, say=lambda t: None) == 0
    written = (skill_dir / "principles" / "field_examples.md").read_text(encoding="utf-8")
    assert written == field_examples.skill_text(cfg)
