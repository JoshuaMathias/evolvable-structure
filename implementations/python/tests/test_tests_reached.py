"""``esoi affects --tests``: the test files a change can reach, and never fewer than those that import it."""
import subprocess

import pytest

from esoi.__main__ import main
from esoi.structure.intent_registry import config
from esoi.structure.intent_registry.review_the_impact_of_a_change import tests_reached

FILES = {
    "demo/low.py": "def low():\n    return 1\n",
    "demo/middle.py": "def middle():\n    from demo.low import low\n    return low()\n",
    "demo/other.py": "OTHER = 1\n",
    "demo/table.txt": "a\n",
    "demo/reader.py": "from pathlib import Path\nTABLE = Path(__file__).parent / 'table.txt'\n",
    "tests/test_middle.py": "from demo.middle import middle\n",
    "tests/test_other.py": "from demo.other import OTHER\n",
    "tests/test_program.py": "import subprocess, sys\nWORDS = [sys.executable, '-m', 'demo.low']\n",
    "tests/test_by_id.py": "import esoi\n\n\ndef test_it():\n    assert esoi.run('greet-a-person', 'Ada')\n",
    "tests/test_unclear.py": "import importlib\n\n\ndef get(name):\n    return importlib.import_module(name)\n",
    "tests/test_reader.py": "from demo import reader\n",
    "tests/deep/conftest.py": "from demo.other import OTHER\n",
    "tests/deep/test_deep.py": "def test_it():\n    pass\n",
}


@pytest.fixture
def small(repo):
    for name, text in FILES.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.org"]
    for words in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "start"]):
        subprocess.run([*git, *words], cwd=repo, check=True, capture_output=True)
    return repo


def reached(root, *changed):
    found, _ = tests_reached.reached(config.load(root), list(changed))
    assert "tests/test_unclear.py" in found    # it imports by a name nobody can read, so any change may reach it
    return {one for one in found if one in FILES} - {"tests/test_unclear.py"}


def test_an_import_reaches_through_functions_and_program_names(small):
    assert reached(small, "demo/low.py") == {"tests/test_middle.py", "tests/test_program.py"}
    assert reached(small, "demo/middle.py") == {"tests/test_middle.py"}


def test_a_solution_named_by_its_id_reaches_its_implementations_and_what_they_import(small):
    assert "tests/test_by_id.py" in reached(small, "demo/greet.py")
    greet = small / "demo" / "greet.py"
    greet.write_text(greet.read_text().replace("\nfrom ", "\nfrom demo.low import low\nfrom ", 1))
    assert "tests/test_by_id.py" in reached(small, "demo/low.py")


def test_a_conftest_counts_for_the_tests_below_it(small):
    assert reached(small, "demo/other.py") == {"tests/test_other.py", "tests/deep/test_deep.py"}


def test_a_changed_test_is_listed_and_a_document_counts_for_who_names_it(small):
    assert reached(small, "tests/test_other.py") == {"tests/test_other.py"}
    assert reached(small, "demo/table.txt") >= {"tests/test_reader.py"}


def test_a_file_that_is_gone_reaches_those_who_still_import_it(small):
    (small / "demo" / "low.py").unlink()
    assert reached(small, "demo/low.py") >= {"tests/test_middle.py"}


def test_what_sets_up_every_test_reaches_them_all(small):
    assert reached(small, "pyproject.toml") == {name for name in FILES if "/test_" in name} - {"tests/test_unclear.py"}


def test_the_command_reads_the_changes_from_git(small, monkeypatch, capsys):
    monkeypatch.chdir(small)
    capsys.readouterr()
    assert main(["affects", "--tests"]) == 0
    assert capsys.readouterr().out == ""
    (small / "demo" / "other.py").write_text("OTHER = 2\n")
    (small / "tests" / "test_new.py").write_text("def test_new():\n    pass\n")    # git does not hold it yet
    assert main(["affects", "--tests"]) == 0
    said = capsys.readouterr()
    assert set(said.out.split()) == {"tests/test_other.py", "tests/deep/test_deep.py", "tests/test_new.py", "tests/test_unclear.py"} and "before a push" in said.err
    assert main(["affects", "--tests", "demo/middle.py"]) == 0
    assert capsys.readouterr().out.split() == ["tests/test_middle.py", "tests/test_unclear.py"]
    assert main(["affects", "--tests", "--since", "no-such-commit"]) == 2


def test_affects_without_an_id_says_what_to_give(small, monkeypatch, capsys):
    monkeypatch.chdir(small)
    assert main(["affects"]) == 2
    assert "esoi affects ID" in capsys.readouterr().err
