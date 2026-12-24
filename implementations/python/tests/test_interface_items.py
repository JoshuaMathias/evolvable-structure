"""The items of an Interface field, and their two readings in a README: the code view of an intent page and the connections of a solution block."""
from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import interface_items as items
from esoi.understanding.readable_specs import readme_intent_page
from test_readme import page


def test_items_are_names_with_a_description_separated_by_commas_outside_parentheses():
    got = items.parse("owner (whose meaning, in their words), starting_point (where; whole life (default) first)\nscope")
    assert [(i.name, i.description) for i in got] == [("owner", "whose meaning, in their words"), ("starting_point", "where; whole life (default) first"), ("scope", "")]
    assert items.parse(items.render(got)) == got


def test_free_text_is_accepted_unchanged_and_none_is_an_empty_list():
    assert items.parse("The dependent system, with its own results") is None
    assert items.parse("Optionally: a pinned selection") is None
    assert items.parse("unbalanced (open") is None
    assert items.parse("") == [] and items.parse("None.") == []
    assert items.names("results (one per case), summary") == ["results", "summary"]


def test_the_code_view_calls_each_solution_with_inputs_by_position_and_parameters_by_name():
    class Registry:
        applied = []
        def every_solution(self):
            return [{"solution_id": "make-greeting", "intent_id": "x", "parameters": "style (formal or casual)", "inputs": "person, mood", "outputs": "greeting, tone"},
                    {"solution_id": "send", "intent_id": "x", "inputs": "greeting", "outputs": "", "parameters": "None."},
                    {"solution_id": "free-text", "intent_id": "x", "inputs": "A person as text", "outputs": "A greeting"}]
    class Intent:
        intent_id = "x"
    lines = readme_intent_page.code_view(Registry(), Intent())
    assert "greeting, tone = make_greeting(person, mood, style=style)" in lines
    assert "send(greeting)" in lines
    assert "result = free_text(...)" in lines


def test_a_glance_page_has_the_code_view_and_no_where_to_go_next(cfg):
    text = page(cfg)
    assert "## Code view" in text and "```python" in text and "## Where to go next" not in text
