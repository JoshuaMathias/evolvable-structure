"""The fields of an intent at the top of its README: every filled field of the intent template as a bold labelled line in the template's order, the
fields with a section of their own and the internal columns left out, a person's fields marked, artifacts as links."""
from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import config, registry
from esoi.structure.intent_registry.specs import HUMAN_COLUMN, load_template
from esoi.understanding.readable_specs import readme, readme_intent_fields
from esoi.understanding.readable_specs.readme_view import view_of
from test_intents import rewrite
from test_readme_hierarchy import hierarchy


def fill(path, **cells):
    def edit(rows, cols):
        cols += [c for c in cells if c not in cols]
        rows[0].update(cells)
    rewrite(path, edit)


def pages_with_fields(cfg):
    hierarchy(cfg)
    voices = cfg.root / cfg.package_dir / "voices"
    fill(cfg.structure / "intent.csv", opportunities="Every greeting could be warmer.", owner="Ada", background="She greets people for a living.", **{HUMAN_COLUMN: "owner"})
    fill(voices / "intent.csv", artifacts="demo/voices/inner; https://example.org/greetings | The public page; nothing-here", **{HUMAN_COLUMN: "vision_statement;opportunities"})
    after = config.load(cfg.root)
    loaded = registry.load(after)
    return after, loaded, dict(readme.pages(after, loaded)), voices


def test_the_keys_follow_the_templates_order_and_leave_out_the_title_and_the_fields_with_a_section_of_their_own(cfg):
    view = view_of(config.load(cfg.root), registry.load(config.load(cfg.root)))
    got = readme_intent_fields.keys(view)
    template = load_template()
    order = [r["field_key"] for r in template["intent"] if r["group"] in ("specify", "interface")]
    assert [k for k in got if k in order] == [k for k in order if k in got]
    assert got[:3] == ["opportunities", "owner", "background"]
    assert {"description", "advantages", "disadvantages", "artifacts"} <= set(got)
    assert not {"name", "vision_statement", "solution_coherence", "solution_diagram", "definitions", "uses_solution_ids", "intent_id", "implements"} & set(got)


def test_a_top_intent_page_shows_each_filled_field_as_a_bold_label_in_order_and_skips_the_empty_ones(cfg):
    after, loaded, pages, voices = pages_with_fields(cfg)
    top = pages[after.structure / "README.md"]
    head = top.split("## ", 1)[0]
    assert head.index("**Vision statement:**") < head.index("**Opportunities:**") < head.index("**Owner [human]:** Ada") < head.index("**Background:** She greets people for a living.")
    assert "Opportunities: " not in top.replace("**Opportunities:** ", "")
    assert "**Description" not in head and "**Artifacts" not in head


def test_a_sub_intent_page_shows_its_implementation_fields_a_person_mark_and_artifacts_as_links(cfg):
    after, loaded, pages, voices = pages_with_fields(cfg)
    head = pages[voices / "README.md"].split("## ", 1)[0]
    assert "**Vision statement [human]:** The voices are spoken well." in head
    assert "**Opportunities [human]:**" in head
    order = [head.index(f"**{label}") for label in ("Opportunities", "Description", "Advantages", "Disadvantages", "Artifacts")]
    assert order == sorted(order)
    assert "**Description:** Spoken." in head and "**Advantages:** Warm." in head and "**Disadvantages:** Slower." in head
    assert "[demo/voices/inner](inner)" in head or "[demo/voices/inner](inner/" in head
    assert "[https://example.org/greetings](https://example.org/greetings) | The public page" in head
    assert "; nothing-here" in head
    for hidden in ("intent_id", "implements", "human_written_fields", "Solution coherence", "voices"):
        assert f"**{hidden}" not in head


def test_the_full_layout_shows_the_same_fields(cfg):
    after, loaded, pages, voices = pages_with_fields(cfg)
    view = view_of(after, loaded)
    intent = view.intent("voices")
    from esoi.understanding.readable_specs import readme_intent_page
    text = readme_intent_page.render_full(loaded, intent, view)
    assert "**Description:** Spoken." in text and "**Opportunities [human]:**" in text
