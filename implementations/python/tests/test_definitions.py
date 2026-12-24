"""The definitions of an intent: the resolver (own terms, then the terms of each ancestor, each term once) and the sections that show them on the README of an
intent and of a solution folder, and on the generated block of a SPECS.md page."""
from pathlib import Path

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import config, definitions, registry
from esoi.structure.intent_registry.intents import Intent
from esoi.understanding.readable_specs import readme
from esoi.understanding.specification_correction import spec_page_sync as sync
from test_intents import rewrite
from test_readme_hierarchy import hierarchy


def intent(intent_id, parent="", cell=""):
    return Intent(intent_id, Path(intent_id), parent, {"definitions": cell})


TOP = "Evolvable: Changeable towards a different purpose.\nStructure: Something stable over time.\nIntent: A future state a mind motivates."
MIDDLE = "Adaptable: Changeable in the moment.\nstructure: Whatever the middle intent says it is."
LEAF = "Voice: What a greeting is spoken with.\nEvolvable: Changeable by the leaf's own meaning."


def test_a_cell_gives_each_line_as_a_term_and_its_definition_in_the_order_written():
    found = definitions.parse("Evolvable Structure: Structure that balances: longevity.\n\nno colon here\n: nameless\nAdaptable:   Changeable  now.")
    assert [(d.term, d.intended_meaning) for d in found] == [
        ("Evolvable Structure", "Structure that balances: longevity."), ("Adaptable", "Changeable now.")]
    assert definitions.parse("") == ()


def test_an_intent_with_no_definitions_has_none_of_its_own_and_inherits_its_parents():
    found = [intent("top", cell=TOP), intent("sub", "top")]
    assert [(d.term, d.intent_id) for d in definitions.resolve(found, "sub")] == [("Evolvable", "top"), ("Structure", "top"), ("Intent", "top")]
    assert definitions.resolve(found, "missing") == []


def test_definitions_are_the_intents_own_then_each_ancestors_nearest_first():
    found = [intent("top", cell=TOP), intent("middle", "top", MIDDLE), intent("leaf", "middle", "Voice: A greeting's sound.")]
    assert [(d.term, d.intent_id) for d in definitions.resolve(found, "leaf")] == [
        ("Voice", "leaf"), ("Adaptable", "middle"), ("structure", "middle"), ("Evolvable", "top"), ("Intent", "top")]


def test_a_term_defined_again_below_shows_once_with_the_nearest_meaning_whatever_its_case():
    found = [intent("top", cell=TOP), intent("middle", "top", MIDDLE), intent("leaf", "middle", LEAF)]
    got = {d.term.casefold(): d for d in definitions.resolve(found, "leaf")}
    assert len(definitions.resolve(found, "leaf")) == len(got) == 5
    assert (got["evolvable"].intent_id, got["evolvable"].text) == ("leaf", "Changeable by the leaf's own meaning.")
    assert got["structure"].intent_id == "middle"


def test_a_loop_in_the_parents_ends_the_chain():
    found = [intent("a", "b", "One: first."), intent("b", "a", "Two: second.")]
    assert [d.term for d in definitions.resolve(found, "a")] == ["One", "Two"]


def write_definitions(cfg, folder, cell):
    rewrite(folder / "intent.csv", lambda rows, cols: (cols.append("definitions") if "definitions" not in cols else None, rows[0].update(definitions=cell)))


def pages_with_definitions(cfg):
    hierarchy(cfg)   # the root, the sub-intent ``voices`` and the leaf folders
    voices = cfg.root / cfg.package_dir / "voices"
    write_definitions(cfg, cfg.structure, TOP)
    write_definitions(cfg, voices, "Voice: What a greeting is spoken with.")
    after = config.load(cfg.root)
    loaded = registry.load(after)
    return after, loaded, dict(readme.pages(after, loaded)), voices


def test_an_intent_page_lists_its_own_terms_plainly_and_each_inherited_term_with_a_link_to_where_it_is_defined(cfg):
    after, loaded, pages, voices = pages_with_definitions(cfg)
    sub = pages[voices / "README.md"]
    section = sub.split("## Definitions\n", 1)[1].split("\n## ", 1)[0]
    assert section.splitlines()[1] == "- **Voice**: What a greeting is spoken with."
    assert "- **Evolvable** ([defined in Consistent greetings](../../esoi/README.md)): Changeable towards a different purpose." in section
    assert section.index("**Voice**") < section.index("**Evolvable**") < section.index("**Structure**") < section.index("**Intent**")
    top = pages[after.structure / "README.md"].split("## Definitions\n", 1)[1].split("\n## ", 1)[0]
    assert "- **Evolvable**: Changeable towards a different purpose." in top and "defined in" not in top and "Voice" not in top


def test_the_definitions_come_after_the_vision_and_before_the_diagram_and_a_page_without_any_has_no_section(cfg):
    after, loaded, pages, voices = pages_with_definitions(cfg)
    top = pages[after.structure / "README.md"]
    assert top.index("**Vision statement:**") < top.index("## Definitions") < top.index("## Solutions")
    if "## Diagram" in top:
        assert top.index("## Definitions") < top.index("## Diagram")
    write_definitions(cfg, voices, "")
    write_definitions(cfg, cfg.structure, "")
    again = dict(readme.pages(config.load(cfg.root), registry.load(config.load(cfg.root))))
    assert all("## Definitions" not in text for text in again.values())


def test_a_solution_folder_page_shows_the_definitions_of_its_owning_intent_with_links_up(cfg):
    after, loaded, pages, voices = pages_with_definitions(cfg)
    inner = pages[voices / "inner" / "README.md"]
    section = inner.split("## Definitions\n", 1)[1].split("\n## ", 1)[0]
    assert "- **Voice**: What a greeting is spoken with." in section
    assert "- **Evolvable** ([defined in Consistent greetings](../../../esoi/README.md)): Changeable towards a different purpose." in section


def test_a_specs_page_shows_the_inherited_definitions_as_a_generated_quote_beside_the_editable_field(cfg):
    after, loaded, pages, voices = pages_with_definitions(cfg)
    texts = sync.expected_pages(after, loaded)[1]
    sub = texts[voices]
    assert "> **Definitions inherited from the intents above** (generated)" in sub
    assert "> - **Evolvable** ([defined in Consistent greetings](" in sub
    assert "Voice" not in sub.split("> **Definitions inherited", 1)[1].split("\n\n", 1)[0]
    assert "Definitions inherited" not in texts[after.structure]


def test_no_reader_is_disturbed_by_a_shape_the_definitions_have_been_stored_in():
    assert definitions.stored_definitions().disturbed() == []


def test_a_page_shows_the_external_definition_and_each_reference_beneath_its_term():
    line = "- **Structure**: Something stable.\n  - External definition: The arrangement of parts.\n  - Reference: A. (2020). B.\n  - Reference: C. (2021). D."
    from esoi.understanding.readable_specs import readme_definitions
    assert readme_definitions.entry_line(definitions.own("top", "Structure: Something stable.\n    External definition: The arrangement of parts.\n    Reference: A. (2020). B.\n    Reference: C. (2021). D.")[0], "top") == line
