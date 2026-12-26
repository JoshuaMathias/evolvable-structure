"""The help is what somebody reads before anything else: it works in a folder without a project, for every command, and the first page is short."""
import argparse

import pytest

from esoi import __main__ as cli

COMMANDS = next(action for action in cli.build_parser()._actions if isinstance(action, argparse._SubParsersAction)).choices


@pytest.fixture
def helped(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("ESOI_ROOT", raising=False)

    def ask(*words):
        with pytest.raises(SystemExit) as end:
            cli.main(list(words))
        assert end.value.code == 0 and not list(tmp_path.iterdir())
        return capsys.readouterr().out
    return ask


@pytest.mark.parametrize("name", COMMANDS)
def test_every_command_says_what_it_takes(helped, name):
    said = helped(name, "--help")
    assert said.startswith("usage: esoi ") and len(said.splitlines()) > 3


def test_the_first_page_shows_a_few_commands_that_exist_and_how_to_see_all(helped):
    first, whole = helped("--help"), helped("--help", "--all")
    named = [line.split()[0] for line in first.splitlines() if line.startswith("  ") and not line.startswith("  esoi")]
    assert len(named) == 8 and set(named) <= set(COMMANDS) and "esoi --help --all" in first and "esoi COMMAND --help" in first and len(first.splitlines()) < 26
    listed = {line.split()[0] for line in whole.splitlines() if line.startswith("  ")}
    aliases = {name for name, parser in COMMANDS.items() if parser.prog.split()[-1] != name}
    assert set(COMMANDS) - aliases <= listed and not aliases & listed


def test_run_says_how_to_run_again_what_is_stale(helped):
    said = helped("run", "--help")
    assert "--impl" in said and "esoi run --stale" in said and "--include-paid" in said and said == helped("run", "--stale", "-h")
