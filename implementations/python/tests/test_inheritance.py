"""A solution inherits every field, the metric and the best implementation it doesn't state from the one it specializes, and nothing of that is written into its row."""
import re
import json

import pytest

from esoi.structure.intent_registry import config as config_module, registry
from esoi.structure.intent_registry.tables import calls, inherited, is_approach, read_csv, read_header, stated, write_csv
from esoi.structure.library_adoption import evolvability, inheritance, move_approaches
from esoi.structure.library_adoption.resolve import unresolved

GENERAL = {"solution_id": "greet", "name": "Greet", "approach": "Say hello", "tags": "quiet", "metric_ids": "m", "authoritative_metric_id": "m", "selected": "plain", "problem_ids": "p", "ideal_ids": "i",
           "interface_name": "greet", "implementations": "plain"}


def completed(*rows):
    rows = [dict(r) for r in rows]
    return {r["solution_id"]: r for r in rows}, inheritance.complete(rows)


def test_all_it_leaves_empty_comes_from_the_nearest_that_states_it_and_no_other_connection_does():
    rows, broken = completed({"solution_id": "greet-a-guest", "name": "Greet a guest", "specializes": "greet-kindly"},
                             {"solution_id": "greet-kindly", "name": "Greet kindly", "specializes": "greet", "purpose": "Kindness"}, GENERAL)
    child = rows["greet-a-guest"]
    assert not broken and (child["name"], child["purpose"], child["approach"], child["metric_ids"], child[inheritance.BEST]) == ("Greet a guest", "Kindness", "Say hello", "m", "greet:plain")
    assert not any(child.get(c) for c in ("problem_ids", "ideal_ids", "implementations", "selected", "interface_name"))
    assert inherited(child)["approach"] == "greet" and inherited(child)["purpose"] == "greet-kindly"
    assert not stated(child).get("approach")
    assert any("the current best implementation (plain)" in t for t in inheritance.told(child))


def test_a_metric_of_its_own_keeps_the_parents_best_and_says_it_is_not_measured_by_it():
    rows, _ = completed({"solution_id": "x", "specializes": "greet", "metric_ids": "own"}, GENERAL)
    assert rows["x"]["metric_ids"] == "own" and "authoritative_metric_id" not in rows["x"] and rows["x"][inheritance.BEST] == "greet:plain"
    assert "not yet measured by this solution's own metric" in " ".join(inheritance.told(rows["x"]))
    rows, _ = completed({"solution_id": "x", "specializes": "greet", "selected": "loud"}, GENERAL)
    assert inheritance.BEST not in rows["x"]


@pytest.mark.parametrize("rows, why", [
    ([{"solution_id": "a", "specializes": "b"}, {"solution_id": "b", "specializes": "a"}], "a cycle"),
    ([{"solution_id": "a", "specializes": "gone"}], "gone is no solution here"),
    ([{"solution_id": "a", "specializes": "b;c"}, {"solution_id": "b"}, {"solution_id": "c"}], "names 2 solutions")])
def test_a_parent_that_cannot_be_followed_is_said_with_the_step_that_corrects_it(rows, why):
    found = inheritance.findings(rows)
    assert why in found[0] and "inherits nothing" in found[0] and "next: " in found[0]


@pytest.fixture
def add(cfg):
    """Put solutions, implementations and the recorded template version into the starter, and load it."""
    def added(solutions, implementations=(), version=16):
        path = cfg.root / "esoi.toml"
        text = path.read_text(encoding="utf-8")
        path.write_text("".join(f"records.template_version = {version}\n" if line.startswith("records.template_version") else line for line in text.splitlines(True)), encoding="utf-8")
        rewrite(cfg, "implementations.csv", lambda rows: rows + [{"implementation_id": i, "solution_id": i.partition(":")[0], "name": i, "uses_solution_ids": uses} for i, uses in implementations])
        found = rewrite(cfg, "solutions.csv", lambda rows: rows + [{"name": r["solution_id"], **r} for r in solutions])
        loaded = registry.load(found)
        return found, {r["solution_id"]: r for r in loaded.every_solution()}, {i["implementation_id"]: i for i in loaded.implementations}
    return added


def test_an_ordinary_solution_may_be_called_evolve(add):
    cfg, rows, built = add([{"solution_id": "evolve-our-pricing", "purpose": "Prices follow what they cost"}, {"solution_id": "price-a-trial", "specializes": "evolve-our-pricing"},
                            {"solution_id": "sell"}], [("evolve-our-pricing:by-hand", ""), ("sell:shop", "evolve-our-pricing;@esoi/evolve-code")])
    assert not is_approach(rows["evolve-our-pricing"]) and rows["price-a-trial"]["purpose"] == "Prices follow what they cost"
    assert rows["price-a-trial"][inheritance.BEST] == "evolve-our-pricing:by-hand"
    assert calls(built["sell:shop"]) == ["evolve-our-pricing"] and rows["sell"]["applies"] == "@esoi/evolve-code"
    lines = []
    move_approaches.run_cli(cfg, False, lines.append)
    assert "No solution names an approach" in lines[0]


def test_an_approach_is_one_by_what_it_specializes_whatever_its_id(add):
    cfg, rows, built = add([{"solution_id": "our-tables", "specializes": "@esoi/evolve-data-model"}, {"solution_id": "our-large-tables", "specializes": "our-tables"}, {"solution_id": "keep-orders"}],
                           [("keep-orders:tables", "our-large-tables;greet-a-person")])
    assert is_approach(rows["our-tables"]) and is_approach(rows["our-large-tables"]) and not is_approach(rows["keep-orders"])
    assert rows["our-large-tables"]["purpose"] and inherited(rows["our-large-tables"])["purpose"] == "@esoi/evolve-data-model"
    assert calls(built["keep-orders:tables"]) == ["greet-a-person"] and rows["keep-orders"]["applies"] == "our-large-tables"
    assert not inheritance.applies_as_parent(rows["our-tables"]) and "migrate approaches" not in evolvability.information(cfg, registry.load(cfg))


def test_an_approach_of_a_library_is_followed_there_and_libraries_that_name_each_other_end(tmp_path):
    for name, other, rows in (("shop", "hub", "sell,\nround,@hub/round\n"), ("hub", "shop", "our-tables,@esoi/evolve-data-model\nround,@shop/round\ncount,\n")):
        (tmp_path / name / "esoi").mkdir(parents=True)
        (tmp_path / name / "esoi.toml").write_text(f'records.template_version = 16\n[adopts.{other}]\nrepo = "../{other}"\n', encoding="utf-8")
        (tmp_path / name / "esoi/solutions.csv").write_text("solution_id,specializes\n" + rows, encoding="utf-8")
    cfg = config_module.load(tmp_path / "shop")
    found = inheritance.Approaches(read_csv(cfg.structure / "solutions.csv"), cfg)
    assert [one in found for one in ("@hub/our-tables", "@hub/count", "round", "@hub/round", "@gone/x")] == [True, False, False, False, False]
    assert "gone" in found.unread["@gone/x"]


def test_an_approach_an_older_project_names_as_the_parent_gives_no_field_and_its_own_approach_can_be_kept(add):
    cfg, rows, _ = add([{"solution_id": "our-tables", "specializes": "@esoi/evolve-data-model"}, {"solution_id": "keep-orders", "specializes": "@esoi/evolve-data-model"},
                        {"solution_id": "keep-notes", "specializes": "our-tables"}], [("keep-orders:tables", ""), ("keep-notes:files", "")], version=15)
    assert not rows["keep-orders"].get("purpose") and inheritance.BEST not in rows["keep-orders"] and inheritance.applies_as_parent(rows["keep-orders"]) == ["@esoi/evolve-data-model"]
    assert "our-tables" in evolvability.becoming_approaches(cfg) and "keep-orders" in evolvability.becoming_approaches(cfg)
    assert move_approaches.run_cli(cfg, True, lambda line: None, keep=["nowhere"]) == 2
    assert move_approaches.run_cli(cfg, True, lambda line: None, keep=["our-tables"]) == 0
    parents = {r["solution_id"]: r["specializes"] for r in read_csv(cfg.structure / "solutions.csv")}
    used = {r["implementation_id"]: r["uses_solution_ids"] for r in read_csv(cfg.structure / "implementations.csv")}
    assert parents["our-tables"] == "@esoi/evolve-data-model" and not parents["keep-orders"] and not parents["keep-notes"]
    assert used["keep-orders:tables"] == "@esoi/evolve-data-model" and used["keep-notes:files"] == "our-tables"


def test_the_tracker_and_the_folder_page_say_where_an_inherited_value_comes_from(cfg):
    from esoi.structure.intent_registry.intents import discover
    from esoi.understanding.readable_specs import readme_solution_block, readme_top_implementations
    from esoi.understanding.readable_specs.readme_view import View
    from esoi.understanding.review_tracker import tracker
    cfg = narrower(cfg)
    loaded = registry.load(cfg)
    rows = {r["solution_id"]: r for r in tracker.build(cfg, loaded)["solutions"]}
    general, child = rows["greet-a-person"], rows["greet-a-guest"]
    assert child["approach"] == f"(inherited from greet-a-person) {general['approach']}" and child["metric_ids"] == f"(inherited from greet-a-person) {general['metric_ids']}"
    assert child["selected_implementation_id"] == f"(inherited from greet-a-person) {general['selected_implementation_id']}"
    assert not child["verdict"] and child["auto_status"] == "specification" and "inherited" not in general["approach"] and child["name"] == "Greet a guest"
    row = next(r for r in loaded.every_solution() if r["solution_id"] == "greet-a-guest")
    view = View(cfg, discover(cfg))
    text = "\n".join(readme_solution_block.block(loaded, view, cfg.structure, row))
    assert "**Approach (inherited from greet-a-person):**" in text and "**Metric (inherited from greet-a-person):**" in text and "**Selected implementation (inherited from greet-a-person):**" in text
    own = {**row, "metric": next(iter(loaded.metrics))["metric_id"]}
    assert "inherited from greet-a-person until this solution selects its own" in "\n".join(readme_top_implementations.section(loaded, view, own))


def rewrite(cfg, name, change):
    path = cfg.structure / name
    header, rows = read_header(path), read_csv(path)
    rows = change(rows)
    write_csv(path, list(dict.fromkeys(header + [c for r in rows for c in r])), rows)
    return config_module.load(cfg.root)


def narrower(cfg, **own):
    return rewrite(cfg, "solutions.csv", lambda rows: rows + [{"solution_id": "greet-a-guest", "name": "Greet a guest", "specializes": "greet-a-person", **own}])


def test_selection_the_pages_and_the_commands_agree_and_the_files_stay_as_they_were(cfg):
    from esoi.optimization.leaderboard.selected_implementation import describe, selected_implementation
    from esoi.understanding.spec_search import spec_index
    cfg = narrower(cfg)
    before = (cfg.structure / "solutions.csv").read_bytes()
    loaded = registry.load(cfg)
    general = selected_implementation(cfg, "greet-a-person", loaded)
    found = selected_implementation(cfg, "greet-a-guest", loaded)
    assert found["id"] == general["id"] and found["source"] == "inherited" and "inherited from greet-a-person" in describe(found, "greet-a-guest")
    assert unresolved(cfg, loaded) == []
    shown = spec_index.show(cfg, spec_index.build(cfg), "greet-a-guest", 2)
    assert "approach (inherited from greet-a-person): " in shown and "inherited_selected" not in shown
    from esoi.__main__ import main
    main(["--config", str(cfg.root), "check", "--write-docs"])
    page = "\n".join(p.read_text(encoding="utf-8") for p in cfg.structure.rglob("*.md"))
    assert "Inherited, and not written here: " in page
    assert (cfg.structure / "solutions.csv").read_bytes() == before


def test_an_installed_package_runs_the_parents_implementation_from_its_snapshot():
    from esoi.runtime.implementation_selection.selection_cascade import project_default
    from esoi.runtime.implementation_selection.selection_registry import Project
    project = Project(snapshot={"greet": {"default": "plain", "modules": {}}}, inherits={"guest": ["", "greet", "plain"]})
    assert project_default("guest", project) == "plain"


def older(cfg):
    """The starter as it was written before version 16: the approach in ``specializes``."""
    path = cfg.root / "esoi.toml"
    path.write_text(re.sub(r"records.template_version = \d+", "records.template_version = 15", path.read_text(encoding="utf-8")), encoding="utf-8")
    approach = {"greet-a-person": "@esoi/evolve-python-code", "project-structure": "@esoi/evolve-way-of-working"}
    cfg = rewrite(cfg, "solutions.csv", lambda rows: [{**r, "specializes": approach.get(r["solution_id"], r.get("specializes", ""))} for r in rows] +
                  [{"solution_id": "bake", "name": "Bake", "specializes": "@esoi/evolve-way-of-working"}])
    return rewrite(cfg, "implementations.csv", lambda rows: [{**r, "uses_solution_ids": ";".join(u for u in r["uses_solution_ids"].split(";") if "/evolve-" not in u)} for r in rows])


def test_an_older_project_works_with_a_hint_and_one_command_moves_its_approaches(cfg):
    from esoi.runtime.implementation_selection import settings
    from esoi.runtime.implementation_selection.selection_cascade import load_project
    from esoi.runtime.implementation_selection.selection_registry import PROJECTS

    def sets():
        PROJECTS.clear()
        project = load_project(cfg.root)
        return {sid: settings.kinds_of(project).get(sid, {}).get("tag_settings") for sid in ("greet-a-person", "project-structure")}

    cfg = older(cfg)
    loaded, arrived = registry.load(cfg), sets()
    assert unresolved(cfg, loaded) == [] and "`esoi migrate approaches`" in evolvability.information(cfg, loaded)
    reached = {t.solution_id for t in evolvability.traces(cfg, loaded) if t.reached}
    before, lines = (cfg.structure / "solutions.csv").read_bytes(), []
    assert move_approaches.run_cli(cfg, False, lines.append) == 0 and (cfg.structure / "solutions.csv").read_bytes() == before
    assert any(line.startswith("bake: no implementation applies @esoi/evolve-way-of-working yet") for line in lines)
    assert move_approaches.run_cli(cfg, True, lines.append) == 0
    loaded = registry.load(cfg)
    solutions = {r["solution_id"]: r for r in read_csv(cfg.structure / "solutions.csv")}
    assert not solutions["greet-a-person"]["specializes"] and solutions["measure-greeting-pass-rate"]["specializes"] == "@esoi/measure-by-perspective"
    selected = [r for r in read_csv(cfg.structure / "implementations.csv") if "@esoi/evolve-python-code" in r["uses_solution_ids"]]
    assert [r["implementation_id"] for r in selected] == ["greet-a-person:greet"]
    assert sets() == arrived and "migrate approaches" not in evolvability.information(cfg, loaded)
    assert {t.solution_id for t in evolvability.traces(cfg, loaded) if t.reached} == reached - {"bake"}
    lines.clear()
    move_approaches.run_cli(cfg, True, lines.append)
    assert "No solution names an approach" in lines[0]


def test_inherited_is_valid_data():
    rows, _ = completed({"solution_id": "x", "specializes": "greet"}, GENERAL)
    assert json.loads(rows["x"]["inherited"])["metric_ids"] == "greet"


def test_an_inherited_milestone_is_offered_once_where_it_is_stated(cfg):
    from esoi.optimization.keep_metric_record import next_focus, next_milestone
    from esoi.structure.intent_registry import intents
    cfg = narrower(cfg)
    loaded = registry.load(cfg)
    assert next(r for r in loaded.every_solution() if r["solution_id"] == "greet-a-guest")["milestones"]
    offered = [e["solution_id"] for e in next_milestone.for_intent(cfg, loaded, intents.discover(cfg)[0], all_solutions=True)["next"]]
    assert "greet-a-person" in offered and "greet-a-guest" not in offered
    held = {s.solution_id: s for i in next_focus.of_project(cfg).intents for s in i.solutions}
    assert held["greet-a-guest"].milestones == () and held["greet-a-guest"].has_last_milestone and held["greet-a-guest"].carried_out
