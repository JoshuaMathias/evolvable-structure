"""What a command says about a name is one answer that names the cause: never two that contradict each other, and never a missing metric where only the spelling differs."""
from __future__ import annotations

import json

import pytest

from esoi import config as config_module, harness, scaffold
from esoi.__main__ import main

ARM = "def build(meter):\n    return lambda kind, args: args['n']\n"
FILES = {"as_now": "as-now", "Private_Copies": "private-copies", "keep-both": "keep_both"}


@pytest.fixture
def measured(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    scaffold.init(tmp_path, "demo_pkg", say=lambda text: None)
    component = tmp_path / "evaluation" / "components" / "greet_a_person"
    (component / "impls").mkdir(exist_ok=True)
    for name in FILES:
        (component / "impls" / f"{name}.py").write_text(ARM)
    (component / "cases.json").write_text(json.dumps([{"id": "one", "kind": "k", "args": {"n": 1}, "expect": {"eq": 1}}]))
    harness.prepare_path(config_module.load(tmp_path))

    def run(*args):
        capsys.readouterr()
        code = main(list(args))
        said = capsys.readouterr()
        return code, said.out + said.err
    return run


@pytest.mark.parametrize("name", [*FILES, *FILES.values(), "AS-NOW", "as_now@cut=5"])
def test_a_run_finds_an_implementation_in_either_spelling_and_records_one(measured, tmp_path, name):
    code, said = measured("run", "greet_a_person", "--impl", name, "--record")
    if "@" in name:
        assert "takes no parameter cut" in said      # it was found, and only the parameter is wrong
        return
    assert code == 0, said
    rows = (tmp_path / "evaluation" / "components" / "results.csv").read_text().splitlines()
    assert rows[-1].split(",")[2] in FILES


def test_a_name_that_nothing_has_is_answered_with_the_names_there_are(measured):
    code, said = measured("run", "greet_a_person", "--impl", "ghost")
    assert code == 2 and "no implementation 'ghost'" in said and all(name in said for name in FILES) and "no metric" not in said


def test_two_files_that_differ_only_in_spelling_are_both_reached_by_their_own_name(measured, tmp_path):
    (tmp_path / "evaluation" / "components" / "greet_a_person" / "impls" / "as-now.py").write_text(ARM)
    assert all(measured("run", "greet_a_person", "--impl", name)[0] == 0 for name in ("as_now", "as-now"))
    assert measured("run", "greet_a_person", "--impl", "As_Now")[0] == 2      # either could be meant


@pytest.mark.parametrize("declared", [False, True], ids=["nothing is declared", "another is declared"])
def test_select_says_what_is_selected_once_when_no_code_declares_it(measured, declared):
    sid = "greet-a-person"
    if not declared:
        assert measured("new", "solution", "say-goodbye", "Say goodbye", "--apply")[0] == 0
        sid = "say-goodbye"
    for name in ("Wave", "Bow"):
        assert measured("new", "implementation", sid, name, "--apply")[0] == 0
    code, said = measured("override", sid, "--implementation", "Wave", "--why", "it is quiet", "--by", "Lena", "--apply")
    assert code == 0, said
    code, said = measured("select", sid)
    assert code == 0 and said.lower().count(f"selected implementation of {sid}") == 1, said
    assert "wave" in said.lower() and "unknown implementation" not in said.lower() and "nothing can be selected" not in said
