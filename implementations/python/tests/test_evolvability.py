"""Which solutions name the approach that keeps them changeable, and objects with parts in flows and interfaces."""
import json

import pytest

from esoi.runtime.evaluate_a_condition import conditions
from esoi.structure.intent_registry import config as config_module, interface_items, registry
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from esoi.structure.library_adoption import evolvability
from esoi.structure.library_adoption.resolve import unresolved


def classify(cfg, **bases):
    path = cfg.structure / "solutions.csv"
    rows, header = read_csv(path), read_header(path)
    for row in rows:
        row["specializes"] = bases.get(row["solution_id"].replace("-", "_"), "")
    write_csv(path, header + ([] if "specializes" in header else ["specializes"]), rows)
    return config_module.load(cfg.root)


def found(cfg, solution_id):
    return next(t for t in evolvability.traces(cfg, registry.load(cfg)) if t.solution_id == solution_id)


def test_a_chain_reaches_the_root_through_this_repository_and_the_installed_package_with_no_configuration(cfg):
    cfg = classify(cfg, greet_a_person="project-structure", project_structure="@esoi/evolve-python-code")
    got = found(cfg, "greet-a-person")
    assert got.reached and got.links[:2] == ("project-structure", "@esoi/evolve-python-code") and got.links[-1] == evolvability.ROOT
    assert unresolved(cfg, registry.load(cfg)) == []


def test_a_solution_that_names_none_is_listed_and_nothing_fails(cfg):
    lines = []
    assert "5 of" in evolvability.information(cfg, registry.load(cfg))   # the starter's solutions each name one
    cfg = classify(cfg)
    assert evolvability.information(cfg, registry.load(cfg)) == ""   # a project that does not use this reads nothing
    cfg = classify(cfg, greet_a_person="@esoi/evolve-code")
    loaded = registry.load(cfg)
    assert "1 of" in evolvability.information(cfg, loaded)
    assert evolvability.run_cli(cfg, loaded, say=lines.append) == 0
    text = "\n".join(lines)
    assert "Name none yet: " in text and "project-structure" in text and "evolve-data-model: " in text
    assert evolvability.run_cli(cfg, loaded, "no-such", say=lines.append) == 2


@pytest.mark.parametrize("bases, reason", [
    ({"greet_a_person": "project-structure", "project_structure": "greet-a-person"}, "a cycle"),
    ({"greet_a_person": "missing"}, "no solution missing here"),
    ({"greet_a_person": "@esoi/missing"}, "no solution missing in the library esoi"),
    ({"greet_a_person": "@nowhere/x"}, "adopts.nowhere")])
def test_a_broken_chain_says_why(cfg, bases, reason):
    got = found(classify(cfg, **bases), "greet-a-person")
    assert not got.reached and reason in got.error


def test_a_plain_id_that_names_no_solution_is_reported(cfg):
    cfg = classify(cfg, greet_a_person="missing")
    assert unresolved(cfg, registry.load(cfg)) == ["greet-a-person: it specializes missing, which is no solution here"]


def test_every_approach_the_package_ships_reaches_the_root(cfg):
    names = [r["solution_id"] for r in evolvability.approaches(evolvability.Libraries(cfg))]
    assert names[0] == evolvability.ROOT and "evolve-data-model" in names
    cfg = classify(cfg, greet_a_person="@esoi/measure-by-perspective")
    assert found(cfg, "greet-a-person").reached   # the foundational measure is evolvable too


def test_an_interface_item_names_one_part_of_an_object():
    assert interface_items.names("self.energy (how rested), mood") == ["self.energy", "mood"]
    assert interface_items.parse("self. energy") is None and interface_items.parse("self.Energy") is None


def test_a_condition_reads_a_part_of_a_mapping_and_says_which_is_missing():
    values = {"self": {"energy": 3, "sleep": {"hours": 8}}}
    assert conditions.evaluate("self.energy > 2 and self.sleep.hours == 8", values) == {"result": True, "names_read": ["self"], "findings": []}
    assert "no part 'mood'" in conditions.evaluate("self.mood", values)["findings"][0]
    assert conditions.evaluate("self.__class__", values)["findings"] and conditions.evaluate("self.keys()", values)["findings"]


def test_a_flow_writes_one_part_and_leaves_the_earlier_object_as_it_was(tmp_path):
    from esoi.runtime.run_a_solution_flow import flow_run
    run = object.__new__(flow_run.Run)
    before = {"energy": 1, "sleep": {"hours": 5, "deep": 1}}
    run.values = {"self": before, "earlier": before}
    run.put("self.energy", 2)
    run.put("self.sleep.hours", 8)
    run.put("new.part", 1)
    assert run.values["self"] == {"energy": 2, "sleep": {"hours": 8, "deep": 1}} and run.values["new"] == {"part": 1}
    assert run.values["earlier"] == {"energy": 1, "sleep": {"hours": 5, "deep": 1}}
    with pytest.raises(flow_run.Stop, match="self.energy is not an object"):
        run.put("self.energy.level", 1)


def test_the_report_separates_an_approach_carried_out_in_code_from_one_only_named(cfg):
    folder = cfg.root / "stored"
    folder.mkdir()
    (folder / "greeting.py").write_text("from esoi import solution\n\n@solution('greet-a-person')\ndef greet(name): ...\n")
    cfg = classify(cfg, greet_a_person="@esoi/evolve-python-code", project_structure="@esoi/evolve-data-model")
    loaded, lines = registry.load(cfg), []
    assert evolvability.carried_out(cfg, loaded).get("greet-a-person") == ["evolve-python-code"]
    evolvability.run_cli(cfg, loaded, "greet-a-person", say=lines.append)
    evolvability.run_cli(cfg, loaded, "project-structure", say=lines.append)
    assert "[carried out in code: evolve-python-code]" in lines[0] and "[named, not carried out in code]" in lines[1]
    assert any("Evolve a data model asks: Which questions" in line for line in lines[2:])


def test_a_solution_that_names_one_approach_and_carries_out_another_says_so():
    named = evolvability.Trace("x", ("evolve-data-model", evolvability.ROOT), True, named=("evolve-data-model", evolvability.ROOT))
    assert evolvability.standing(named, ["evolve-python-code"]).endswith("evolve-data-model is only named]")
    assert "only named" not in evolvability.standing(evolvability.Trace("x", ("evolve-code", evolvability.ROOT), True, named=("evolve-code", evolvability.ROOT)), ["evolve-python-code"])


def test_a_solution_may_specialize_several_and_one_way_to_the_root_is_enough(tmp_path):
    from esoi.structure.library_adoption.resolve import Libraries
    from esoi.structure.intent_registry.config import Config
    rows = {"x": "judge;evolve-code", "judge": "general", "general": "", "evolve-code": evolvability.ROOT, evolvability.ROOT: "", "round": "around;general", "around": "round", "gone": "missing;general"}
    rows = {sid: {"solution_id": sid, "specializes": cell} for sid, cell in rows.items()}
    found = evolvability.trace(Libraries(Config(root=tmp_path)), rows, "x")
    assert found.reached and found.links == ("evolve-code", evolvability.ROOT) and found.named == ("judge", "evolve-code", "general", evolvability.ROOT) and not found.error
    assert "cycle" in evolvability.trace(Libraries(Config(root=tmp_path)), rows, "round").error
    assert evolvability.trace(Libraries(Config(root=tmp_path)), rows, "gone").error == "no solution missing here"
