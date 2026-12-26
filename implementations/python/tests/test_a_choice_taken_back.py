"""After a person takes a choice back, the page and `esoi next` say what holds now: whose choice it was, and the crossed line that is unanswered again."""
import pytest

from esoi import __main__ as cli


@pytest.fixture
def plan(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(*args, code=0):
        capsys.readouterr()
        assert cli.main(list(args)) == code, capsys.readouterr()
        said = capsys.readouterr()
        return said.out + said.err
    run("init")
    run("intent", "add", "learn", "--vision", "I learn", "--apply")
    run("new", "solution", "get-better", "Get better", "--apply")
    for way in ("Exercise", "Pair"):
        run("new", "implementation", "get-better", way, "--apply")
    run("new", "metric", "get-better", "Minutes to fix a bug", "--lower-is-better", "--apply")
    run.page = tmp_path / "esoi" / "README.md"
    return run


def test_the_page_never_says_that_results_chose_what_a_person_did_and_the_crossed_line_comes_back(plan):
    plan("attest", "get-better", "exercise", "--result", "12", "--crossed", "I lost sleep", "--reason", "week 1")
    plan("override", "get-better", "--implementation", "exercise", "--why", "fast", "--by", "Mika", "--apply")
    assert "crossed a line" not in plan("next")
    plan("override", "get-better", "--lift", "--why", "I want to sleep", "--by", "Mika", "--apply")
    assert "chosen by its results" not in plan.page.read_text() and "a choice that was taken back" in plan.page.read_text()
    for command in ("next", "check"):
        said = plan(command, code=0) if command == "next" else plan("check")
        assert "I lost sleep" in said and "Stop it, keep it or change it?" in said, said
