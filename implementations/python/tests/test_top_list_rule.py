"""Rule S73 (a solution in an intent's top list is connected or marked) and `esoi new solution` placing a new solution beside its code."""
from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import config, rowedit
from esoi.structure.intent_registry.tables import read_csv
from esoi.structure.structure_check import check
from test_beside_code import beside, keep_beside
from test_intents import add_solution


def s73(cfg):
    problems, advisory = check.check_all(cfg)
    assert not [p for p in problems if p.startswith("S73")]   # advisory: never a failure
    return [line for line in advisory if line.startswith("S73")]


def test_an_unconnected_unmarked_solution_in_the_top_list_is_informed(cfg):
    base = read_csv(cfg.structure / "solutions.csv")[0]
    rows = read_csv(cfg.structure / "solutions.csv")
    from esoi.structure.intent_registry.tables import read_header, write_csv
    write_csv(cfg.structure / "solutions.csv", read_header(cfg.structure / "solutions.csv"),
              rows + [dict(base, solution_id="stray-solution", implementations="", selected="", human_written_fields="")])
    found = s73(config.load(cfg.root))
    assert any(line.startswith("S73 stray-solution:") for line in found)


def test_a_marked_or_used_solution_is_not_informed(cfg):
    from esoi.structure.intent_registry.tables import read_header, write_csv
    base = read_csv(cfg.structure / "solutions.csv")[0]
    rows = read_csv(cfg.structure / "solutions.csv")
    header = read_header(cfg.structure / "solutions.csv")
    header += [c for c in ("human_written_fields",) if c not in header]
    write_csv(cfg.structure / "solutions.csv", header,
              rows + [dict(base, solution_id="stray-solution", implementations="", selected="", human_written_fields=""),
                      dict(base, solution_id="named-top", implementations="", selected="", human_written_fields="name")])
    after = config.load(cfg.root)
    assert not any(line.startswith("S73 named-top") for line in s73(after))   # a person marked it
    first = next(r for r in read_csv(cfg.structure / "implementations.csv"))["implementation_id"]
    rowedit.set_fields(after, first, {"uses_solution_ids": "stray-solution"})
    assert not any(line.startswith("S73 stray-solution") for line in s73(after))   # an implementation uses it


def test_a_solution_beside_its_code_is_not_in_a_top_list(cfg):
    folder, after = beside(cfg)
    assert not any("speak-a-greeting" in line for line in s73(after))


def test_a_new_solution_is_placed_beside_its_code_when_specs_are_kept_beside_code(cfg):
    from esoi.structure.intent_registry.specify_from_code import newsolution
    keep_beside(cfg)
    after = config.load(cfg.root)
    newsolution.create(after, "voice-greeting", None, True)
    folder = cfg.root / cfg.package_dir / "voice_greeting"
    assert (folder / "voice_greeting.py").is_file() and (folder / "__init__.py").is_file()
    assert [r["solution_id"] for r in read_csv(folder / "solutions.csv")] == ["voice-greeting"]
    assert "voice-greeting" not in {r["solution_id"] for r in read_csv(cfg.structure / "solutions.csv")}
    assert {r["implementation_id"] for r in read_csv(folder / "implementations.csv")} == {"voice-greeting:simple"}
