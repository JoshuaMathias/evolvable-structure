"""`esoi init` writes a project that runs, with nothing wrong in it: what is left is only to be written or measured."""

import pytest

from esoi.__main__ import main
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
    assert any("Kept the" in line for line in lines)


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
        assert main(["init", str(tmp_path / name), "--example", "--package", name]) == 0
        capsys.readouterr()
    for name in ("first_shop", "second_shop", "first_shop"):
        assert main(["--config", str(tmp_path / name), "select", "greet-a-person"]) == 0
        said = capsys.readouterr().out
        assert "runs nothing" not in said and f"{name}/greet.py" in said and "choices: greet, plain" in said, said


def files_under(root):
    return {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()}


@pytest.mark.parametrize("flags", [(), ("--no-example",)])
def test_init_writes_only_what_is_needed_to_begin(tmp_path, monkeypatch, capsys, flags):
    monkeypatch.chdir(tmp_path)
    assert main(["init", *flags]) == 0
    said = capsys.readouterr().out
    assert set(files_under(tmp_path)) == {"esoi.toml", "esoi/intent.csv", "esoi/README.md", "esoi/COMPONENTS.md"}
    assert "\n  esoi next\n" in said and "esoi init --example" in said and "software" not in (tmp_path / "esoi.toml").read_text()
    assert (tmp_path / "esoi/README.md").read_text().startswith("# The intent of this project\n")
    assert main(["check"]) == 0


@pytest.mark.parametrize("again", [("init",), ("init", "--example"), ("init", "--package", "other")])
def test_a_second_init_says_so_in_one_line_and_changes_nothing(tmp_path, monkeypatch, capsys, again):
    monkeypatch.chdir(tmp_path)
    main(["init"])
    before = files_under(tmp_path)
    capsys.readouterr()
    assert main(list(again)) == 0
    said = capsys.readouterr()
    assert "already an ESOI project" in said.out and len(said.out.splitlines()) == 1 and not said.err and files_under(tmp_path) == before


@pytest.mark.parametrize("flags", [(), ("--example",)])
def test_init_leaves_files_that_were_there_as_they_were(tmp_path, monkeypatch, flags):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "esoi").mkdir()
    mine = {"README.md": b"mine", "esoi/README.md": b"my own page", ".gitignore": b"x"}
    for name, text in mine.items():
        (tmp_path / name).write_bytes(text)
    assert main(["init", *flags]) == 0
    assert {name: (tmp_path / name).read_bytes() for name in mine} == mine


def test_a_project_configured_in_pyproject_is_not_started_again(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "pyproject.toml").write_text('[tool.esoi]\npackage = "shop"\n')
    main(["init"])
    assert "pyproject.toml" in capsys.readouterr().out and not (tmp_path / "esoi.toml").exists()


def test_a_software_project_goes_on_from_the_small_start_with_what_it_is_told(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def said(*argv, code=0):
        capsys.readouterr()
        assert main(list(argv)) == code
        return capsys.readouterr().out
    package = tmp_path / "src" / "shop"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text("")
    said("init")
    assert "package" not in said("next") + said("check")   # nothing is declared, so nothing is said about code
    (package / "price.py").write_text('"""Prices."""\nfrom esoi import implementation, solution\n\n\n@solution("price-an-order")\ndef price(items: int) -> int:\n    """Say what an order costs."""\n\n\n'
                                      '@implementation("price-an-order", "flat")\ndef flat(items: int) -> int:\n    """The same for every item."""\n    return items * 5\n')
    told = said("next")
    assert told.split("run `esoi specs sync`")[0] in said("specs", "sync") + told and "src/shop/price.py" in said("check")
    lines = [line.strip() for line in told.splitlines() if line.strip().startswith("package")]
    assert lines == ['package = "shop"', 'package_dir = "src/shop"']
    toml = tmp_path / "esoi.toml"
    toml.write_text("\n".join(lines) + "\n" + toml.read_text())
    said("intent", "add", "Shop", "--vision", "Every order is priced right", "--apply")
    assert "add price-an-order" in said("specs", "sync")
    said("new", "metric", "price-an-order", "Share priced right", "--apply")
    cases = tmp_path / "evaluation/components/price_an_order/cases.json"
    cases.write_text('[{"id": "C-1", "kind": "run", "area": "example", "args": {"items": 2}, "expect": {"eq": 10}}]\n')
    assert "1/1 passed" in said("run", "price_an_order", "--impl", "flat", "--record")
    assert "Structure check: ok" in said("check")


def test_a_package_that_is_named_goes_into_the_small_start(tmp_path, monkeypatch):
    (tmp_path / "MyShop").mkdir()
    (tmp_path / "MyShop" / "__init__.py").write_text("")
    monkeypatch.chdir(tmp_path)
    main(["init", "--package", "MyShop"])
    assert config.load(tmp_path).package == "MyShop" and not (tmp_path / "tests").exists()
