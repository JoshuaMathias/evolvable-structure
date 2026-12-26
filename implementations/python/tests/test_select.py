"""Selection tables and the resolver."""
import pytest

from esoi.runtime.implementation_selection.select import Selector, load_table

TABLE = {"pick": {"default": "counter", "implementations": {
    "counter": "collections:Counter", "ordered": {"target": "collections:OrderedDict", "config": "dataclasses:dataclass"},
    "broken": "no.such.module:Thing"}}}


def test_default_explicit_and_override_precedence():
    s = Selector(TABLE)
    assert s.resolve("pick").__name__ == "Counter"
    assert s.resolve("pick", "ordered").__name__ == "OrderedDict"
    assert s.resolve("pick", overrides={"pick": "ordered"}).__name__ == "OrderedDict"
    assert s.resolve("pick", "counter", overrides={"pick": "ordered"}).__name__ == "Counter"


def test_unknown_names_fail_loudly_with_the_choices():
    s = Selector(TABLE)
    with pytest.raises(ValueError, match="choices: broken, counter, ordered"):
        s.resolve("pick", "ordred")
    with pytest.raises(ValueError, match="known: \\['pick'\\]"):
        s.resolve("ghost")


def test_targets_load_lazily_and_a_chosen_broken_target_fails():
    s = Selector(TABLE)
    assert s.resolve("pick", "counter")
    with pytest.raises(ModuleNotFoundError):
        s.resolve("pick", "broken")


def test_config_class_and_none():
    s = Selector(TABLE)
    assert s.resolve_config("pick", "ordered").__name__ == "dataclass"
    assert s.resolve_config("pick", "counter") is None


def test_register_adds_and_can_become_the_default():
    s = Selector(TABLE)
    s.register("pick", "Chain", "collections:ChainMap", default=True)
    assert s.default_name("pick") == "chain" and s.resolve("pick").__name__ == "ChainMap"
    assert "chain" in s.names("pick")
    assert Selector(TABLE).default_name("pick") == "counter"


def test_load_table_by_file_path_and_by_module(tmp_path):
    (tmp_path / "table.py").write_text('SELECTION = {"x": {"default": "a", "implementations": {"a": "collections:deque"}}}\n')
    assert Selector(load_table("table.py:SELECTION", tmp_path)).resolve("x").__name__ == "deque"


def test_promote_names_the_winner_as_the_records_do():
    from esoi.optimization.promote_the_winner.promote import spec_name
    rows = [{"implementation_id": "rel:index-with-links"}, {"implementation_id": "rel:lexical-index"}, {"implementation_id": "other:lexical_index"}]
    assert spec_name(rows, "rel", "lexical_index") == "lexical-index"
    assert spec_name(rows, "rel", "Index_With_Links") == "index-with-links"
    assert spec_name(rows, "rel", "new_arm") == "new_arm"


def test_the_only_implementation_is_the_default_without_any_default_named():
    s = Selector({"solo": {"implementations": {"only": "collections:Counter"}}})
    assert s.default_name("solo") == "only"
    assert s.resolve("solo").__name__ == "Counter"
    with pytest.raises(ValueError, match="has no default"):
        Selector({"two": {"implementations": {"a": "collections:Counter", "b": "collections:OrderedDict"}}}).default_name("two")


def test_a_solution_with_one_implementation_and_no_selected_cell_has_it_selected():
    from esoi.structure.intent_registry.registry import select_only_implementations
    rows = [{"solution_id": "a", "selected": ""}, {"solution_id": "b", "selected": ""}, {"solution_id": "c", "selected": "x"}]
    impls = [{"solution_id": "a", "implementation_id": "a:one"}, {"solution_id": "b", "implementation_id": "b:one"},
             {"solution_id": "b", "implementation_id": "b:two"}, {"solution_id": "c", "implementation_id": "c:y"}]
    select_only_implementations(rows, impls)
    assert [r["selected"] for r in rows] == ["one", "", "x"]


def test_explaining_a_selection_finds_the_specification_folders_once(monkeypatch):
    """Every recorded result's staleness asks for the folders; without one shared state a repository with many results waited minutes for a read-only answer."""
    import argparse
    from types import SimpleNamespace
    from esoi.optimization import commands
    from esoi.structure.intent_registry import intents, tables
    held = []
    monkeypatch.setattr(commands, "explain_selection", lambda config, args: held.append((intents.OPEN[0] > 0, tables.HOLDING_SNAPSHOT[0] > 0)) or 0)
    args = argparse.Namespace(promote=False, snapshot="", standalone="", solution="pick", name="")
    assert commands.run_select(SimpleNamespace(root="/nowhere", cache="", records={}), args) == 0
    assert held == [(True, True)]
    assert not intents.OPEN[0] and not tables.HOLDING_SNAPSHOT[0]


def test_promotion_finds_the_folders_and_compares_each_commit_once_however_many_solutions_it_asks_about(monkeypatch):
    from collections import Counter
    from pathlib import Path

    from esoi.optimization.promote_the_winner import promote
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import staleness
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry import intents
    from esoi.structure.intent_registry import registry as registry_module
    config = config_module.load(Path(__file__).resolve().parents[3] / "esoi.toml")
    loaded = registry_module.load(config)
    searched, compared = [], Counter()
    located, changed = intents.located, staleness.changed_files_of
    monkeypatch.setattr(intents, "located", lambda c: searched.append(1) or located(c))
    monkeypatch.setattr(staleness, "changed_files_of", lambda c, sha, until: compared.update([(sha, until)]) or changed(c, sha, until))
    promote.propose(config, loaded, explain=True)
    assert len(searched) <= 1, f"the folders were searched {len(searched)} times; each search reads the whole tree"
    assert compared and max(compared.values()) == 1, f"a commit was compared with the code more than once: {compared.most_common(3)}"
