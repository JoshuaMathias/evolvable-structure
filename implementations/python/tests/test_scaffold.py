"""`esoi init` writes a project that runs, with nothing wrong in it: what is left is only to be written or measured."""

from esoi.structure.structure_check import check
from esoi.structure.intent_registry import config, tables
from esoi.optimization.measurement_harness import component_folder
from esoi.optimization.measurement_harness import run_component
from esoi.standards.the_standard import scaffold


def test_init_passes_every_rule_but_the_top_intent_and_solution_and_does_not_overwrite(tmp_path):
    lines = []
    written = scaffold.init(tmp_path, "my-demo", say=lines.append)
    assert "esoi.toml" in written and (tmp_path / "my_demo" / "greet.py").exists()
    cfg = config.load(tmp_path)
    assert cfg.package == "my_demo" and {l[:3] for l in check.check(cfg)} == {"S24", "S26", "S28"}
    assert all(line.startswith(("S24", "S28")) or "project-purpose" in line for line in check.check(cfg))   # only the top is left to you, and the first runs
    (tmp_path / "my_demo" / "greet.py").write_text('"""Mine."""\n')
    again = scaffold.init(tmp_path, "my-demo", say=lines.append)
    assert "my_demo/greet.py" not in again and (tmp_path / "my_demo" / "greet.py").read_text() == '"""Mine."""\n'
    assert any("kept existing" in line for line in lines)


def test_a_new_project_claims_no_result_and_its_two_ways_differ_when_they_are_run(tmp_path):
    scaffold.init(tmp_path, "numbers_demo", say=lambda text: None)
    cfg = config.load(tmp_path)
    assert tables.read_csv(cfg.results_path) == [] and tables.read_header(cfg.results_path)
    component_folder.prepare_path(cfg)
    from esoi import expect
    passed = {name: run_component.run_component("greet_a_person", expect.score_kind_case, ["--impl", name], cfg, lambda text: None)[0]["passed"] for name in ("plain", "greet")}
    assert passed["plain"] < passed["greet"] == 5


def test_python_name_makes_a_valid_package_name():
    assert scaffold.python_name("My Repo-1") == "my_repo_1" and scaffold.python_name("9lives") == "pkg_9lives"
    assert scaffold.python_name("---") == "mypackage"


def test_the_example_is_declared_in_code_and_its_specifications_live_in_the_default_folder(tmp_path):
    scaffold.init(tmp_path, "declared_demo", say=lambda text: None)
    assert (tmp_path / "esoi" / "intent.csv").is_file() and (tmp_path / "esoi" / "README.md").is_file()
    source = (tmp_path / "declared_demo" / "greet.py").read_text()
    assert '@solution("greet-a-person", kind="event", example="Ada")' in source and '@implementation("greet-a-person", "greet")' in source and '@implementation("greet-a-person", "plain")' in source
    assert not (tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "greet.py").exists()   # no wrapper needed
    assert scaffold.DEFAULT_STRUCTURE_DIR == "esoi" == config.DEFAULT_STRUCTURE_DIR


def test_two_projects_loaded_together_each_select_their_own(tmp_path, capsys):
    from esoi.__main__ import main
    for name in ("first_shop", "second_shop"):
        (tmp_path / name).mkdir()
        assert main(["init", str(tmp_path / name), "--package", name]) == 0
        capsys.readouterr()
    for name in ("first_shop", "second_shop", "first_shop"):
        assert main(["--config", str(tmp_path / name), "select", "greet-a-person"]) == 0
        said = capsys.readouterr().out
        assert "runs nothing" not in said and f"{name}/greet.py" in said and "choices: greet, plain" in said, said
