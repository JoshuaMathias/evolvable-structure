"""Checking a project without running its code (``esoi check --no-code``), and what of the environment a child process gets."""
import importlib
import json
import os
import subprocess
import sys

import pytest

from esoi import __main__ as cli
from esoi.structure.intent_registry import config, project_code
from esoi.structure.structure_check import check
from esoi.structure.structure_check.rules import entry_rules

MARK = "import os, pathlib\npathlib.Path({ran!r}).open('a').write({name!r} + ' ' + os.environ.get('SOME_API_KEY', 'no key') + '\\n')\n"


@pytest.fixture
def telling(repo, tmp_path):
    """The scaffold with every way a check can reach project code set up; each file writes its name to ``ran`` when it runs."""
    ran = tmp_path / "ran.txt"

    def mark(rel, text=""):
        path = repo / rel
        path.parent.mkdir(exist_ok=True)
        path.write_text(MARK.format(ran=str(ran), name=rel) + (text or path.read_text()))
    mark("demo/__init__.py")
    mark("tools/plug.py", "RULES = []\n")
    mark("tools/table.py", "SELECTION = {}\n")
    mark("evaluation/components/greet_a_person/case_sources.py", "def publish():\n    pass\n")
    toml = repo / "esoi.toml"
    toml.write_text('plugins = ["tools/plug.py"]\nselection = "tools/table.py:SELECTION"\n' + toml.read_text() + "\n[rules.S37]\nenabled = true\n")
    return repo, ran


def test_check_runs_project_code_and_no_code_runs_none(telling, monkeypatch, capsys):
    repo, ran = telling
    monkeypatch.setenv("SOME_API_KEY", "the key")
    assert cli.main(["--config", str(repo), "check", "--no-code"]) in (0, 1)
    out = capsys.readouterr().out
    assert not ran.exists() and not (repo / ".esoi_cache" / "groups.json").exists()
    for part in ("tools/plug.py", "tools/table.py", "case_sources.py of greet_a_person", "entry examples"):
        assert any(line.startswith("not run (--no-code)") and part in line for line in out.splitlines())
    assert "4 part(s) not checked" in out.splitlines()[-1]
    assert os.environ["SOME_API_KEY"] == "the key" and not project_code.active()
    cli.main(["--config", str(repo), "check", "--no-code", "--json"])
    assert len(json.loads(capsys.readouterr().out)["not_run"]) == 4 and not ran.exists()

    cli.main(["--config", str(repo), "check"])
    seen = ran.read_text().splitlines()
    assert {"tools/plug.py the key", "tools/table.py the key", "evaluation/components/greet_a_person/case_sources.py the key"} <= set(seen)
    assert "demo/__init__.py no key" in seen and "demo/__init__.py the key" not in seen   # the child process of S37 has no credential


def test_no_code_with_write_docs_is_refused(repo):
    lines = []
    assert check.run_cli_without_code(config.load(repo), False, True, lines.append) == 2 and "--write-docs" in lines[0]


def test_a_plain_project_loses_nothing_with_no_code(repo):
    with_code, without = [], []
    assert check.run_cli(config.load(repo), False, False, with_code.append) == check.run_cli_without_code(config.load(repo), False, False, without.append)
    assert with_code[-1] == without[-1]


def test_an_import_of_the_projects_code_is_refused_whoever_asks(tmp_path, monkeypatch):
    (tmp_path / "a_project_module.py").write_text("raise SystemExit('it ran')\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    with project_code.withheld_from(tmp_path) as guard:
        with pytest.raises(project_code.ProjectCodeWithheld):
            importlib.import_module("a_project_module")
        importlib.import_module("colorsys")   # the standard library still imports
        assert guard.skipped == ["the project's module a_project_module"]
    assert guard not in sys.meta_path


def test_credentials_are_known_by_name_and_by_an_address_that_holds_one():
    kept = {"PATH": "/bin", "HOME": "/h", "KEYBOARD": "us", "DATABASE_URL": "postgres://host/db", "ESOI_IN_ENTRY_CHECK": "1", "MONKEY": "m"}
    secret = dict.fromkeys(["SOME_API_KEY", "GITHUB_TOKEN", "AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "PGPASSWORD", "GH_PAT", "SENTRY_DSN", "SSH_AUTH_SOCK", "MY_KEY"], "x")
    address = {"OTHER_URL": "postgres://me:" + "pw@host/db", "REDIS": "redis://:" + "pw@host"}
    assert project_code.without_credentials({**kept, **secret, **address}) == kept


def test_the_entry_check_child_gets_no_credential(repo, monkeypatch):
    monkeypatch.setenv("SOME_API_KEY", "x")
    context, seen = check.build_context(config.load(repo)), {}

    def run(command, **given):
        seen.update(given["env"])
        return subprocess.CompletedProcess(command, 0, "{}", "")
    monkeypatch.setattr(entry_rules.subprocess, "run", run)
    entry_rules.child_json(context, ["any"])
    assert "SOME_API_KEY" not in seen and "PATH" in seen


def test_git_starts_no_program_the_repository_names(tmp_path):
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    monitor = tmp_path / "monitor.sh"
    monitor.write_text(f"#!/bin/sh\ntouch '{tmp_path}/started'\n")
    monitor.chmod(0o755)
    subprocess.run(["git", "config", "core.fsmonitor", str(monitor)], cwd=tmp_path, check=True)
    with project_code.withheld_from(tmp_path):
        subprocess.run(["git", "status"], cwd=tmp_path, check=True, capture_output=True)
    assert not (tmp_path / "started").exists()
