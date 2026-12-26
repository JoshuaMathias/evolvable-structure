"""The command line, end to end over a scaffolded repository."""
import json
import os

import pytest

from esoi import __main__ as cli
from shared_fixtures.measured_example import under_git


def run(repo, *argv):
    cwd = os.getcwd()
    os.chdir(repo)
    try:
        return cli.main(list(argv))
    finally:
        os.chdir(cwd)


def test_check_rules_records_and_tracker(repo, capsys):
    assert run(repo, "check") == 0 and "Structure check: ok" in capsys.readouterr().out
    assert run(repo, "rules") == 0 and "S1 " in capsys.readouterr().out
    assert run(repo, "rules", "--markdown") == 0 and "- **S1**" in capsys.readouterr().out
    assert run(repo, "records") == 0
    assert run(repo, "tracker", "check") == 0 and "Tracker: ok" in capsys.readouterr().out
    assert run(repo, "tracker", "build") == 0


def test_run_and_leaderboard(repo, capsys):
    assert run(repo, "run", "greet_a_person", "--impl", "live") == 0
    assert "2/2 passed" in capsys.readouterr().out
    assert run(repo, "leaderboard") == 0 and "WIN" in capsys.readouterr().out
    assert run(repo, "run", "nothing") == 2


def test_check_fails_with_exit_code_one(repo, capsys):
    (repo / "stray.py").write_text('"""x."""\n')
    assert run(repo, "check") == 1 and "S3 stray.py" in capsys.readouterr().out


def test_a_missing_config_is_reported(tmp_path, capsys):
    assert run(tmp_path, "check") == 2 and "No esoi.toml" in capsys.readouterr().err


def test_template_sync_needs_a_source(repo, capsys):
    assert run(repo, "template", "check") == 2 and "not found" in capsys.readouterr().out


def test_select_needs_a_table(repo, capsys):
    assert run(repo, "select", "x") == 2


def test_init_and_hygiene(tmp_path, capsys):
    target = tmp_path / "fresh"
    target.mkdir()
    assert cli.main(["init", str(target), "--example", "--package", "fresh_pkg"]) == 0
    assert (target / "esoi.toml").exists() and "esoi run greet_a_person --impl plain --record" in capsys.readouterr().out
    os.system(f"git -C {target} init -q && git -C {target} add -A")
    assert cli.main(["hygiene", "--root", str(target)]) == 0


def test_version(capsys):
    with pytest.raises(SystemExit) as exit_info:
        cli.main(["--version"])
    assert exit_info.value.code == 0 and "esoi" in capsys.readouterr().out


def test_run_stale_passes_its_flag_to_the_harness(repo, capsys):
    under_git(repo)
    assert run(repo, "run", "--stale", "--no-record") == 0
    assert "greet_a_person/live: current" in capsys.readouterr().out


def test_hygiene_outside_a_git_checkout_scans_the_folder(tmp_path, capsys):
    (tmp_path / "a.txt").write_text("fine\n")
    assert cli.main(["hygiene", "--root", str(tmp_path)]) == 0 and "clean" in capsys.readouterr().out
    assert cli.main(["hygiene", "--root", str(tmp_path), "--staged"]) == 2 and "not a git checkout" in capsys.readouterr().out


def test_a_bad_hygiene_pattern_in_the_config_is_a_message_not_a_traceback(tmp_path, capsys):
    (tmp_path / "esoi.toml").write_text('[hygiene.patterns]\nbad = "("\n')
    assert cli.main(["hygiene", "--root", str(tmp_path)]) == 2 and "not a regular expression" in capsys.readouterr().err


def test_run_stale_lists_paid_arms_and_accepts_the_opt_in_flags(repo, capsys):
    (repo / "esoi.toml").write_text((repo / "esoi.toml").read_text() + '\npaid_arms = ["greet_a_person/shout"]\n')
    results = repo / "evaluation" / "components" / "greet_a_person" / "cases.json"
    results.write_text(results.read_text() + " ")
    assert run(repo, "run", "--stale", "--no-record", "--all") == 0
    out = capsys.readouterr().out
    assert "greet_a_person/shout: stale" in out and "SKIPPED" in out and "--include greet_a_person/shout" in out
    assert run(repo, "run", "--stale", "--no-record", "--include", "greet_a_person/shout") == 0
    assert "greet_a_person/shout: run" in capsys.readouterr().out


def test_run_says_what_is_wrong_instead_of_a_traceback(repo, capsys):
    assert run(repo, "run", "greet_a_person", "--impl", "nope") == 2 and "no implementation 'nope'; known: live, shout" in capsys.readouterr().out
    assert run(repo, "run", "greet_a_person", "--impl", "live", "--only", "ZZ") == 2 and "matches no case" in capsys.readouterr().out
    assert run(repo, "run", "greet_a_person", "--impl", "live", "--sample", "0") == 2 and "at least 1" in capsys.readouterr().out


def test_a_malformed_config_is_a_message_for_every_command(tmp_path, capsys):
    (tmp_path / "esoi.toml").write_text("bad = [\n")
    for argv in (["check"], ["hygiene", "--root", str(tmp_path)]):
        assert cli.main(["--config", str(tmp_path / "esoi.toml"), *argv]) == 2
        assert "not valid TOML" in capsys.readouterr().err


def test_select_and_consumer_report_their_own_mistakes(repo, capsys):
    (repo / "esoi.toml").write_text((repo / "esoi.toml").read_text() + '\nselection = "demo/selection.py:SELECTION"\n')
    (repo / "demo" / "selection.py").write_text('SELECTION = {"greet-a-person": {"default": "plain", "implementations": {"plain": "demo.greet:greet"}}}\n')
    assert run(repo, "select", "greet-a-person") == 0 and "greet-a-person: plain" in capsys.readouterr().out
    assert run(repo, "select", "ghost") == 2 and "No selection table entry" in capsys.readouterr().err
    assert run(repo, "select", "greet-a-person", "--name", "ghost") == 2 and "Unknown implementation" in capsys.readouterr().err
    assert run(repo, "consumer", "check", "--registry", "none.csv") == 2 and "No library named" in capsys.readouterr().err
    assert run(repo, "consumer", "check", "--registry", "none.csv", "--library", "demo") == 1
    assert "registry file not found" in capsys.readouterr().out


FRIENDLY = ('"""Another alternative of the example solution."""\nfrom esoi import implementation\n\n\n'
            '@implementation("greet-a-person", "friendly")\ndef friendly(name):\n    """A friendlier greeting."""\n    return f"Hi {name}!"\n')


def test_specs_sync_writes_what_the_code_declares_and_new_solution_creates_one(repo, capsys):
    (repo / "demo" / "friendly.py").write_text(FRIENDLY)
    assert run(repo, "check") == 1 and "S30 greet-a-person:friendly" in capsys.readouterr().out
    assert run(repo, "records", "sync", "--dry-run") == 0 and "(dry run)" in capsys.readouterr().out
    assert "friendly" not in (repo / "esoi" / "implementations.csv").read_text()
    assert run(repo, "records", "sync") == 0
    assert "greet-a-person:friendly" in (repo / "esoi" / "implementations.csv").read_text()
    assert run(repo, "records", "sync") == 0 and "already match" in capsys.readouterr().out.splitlines()[-1]
    assert run(repo, "new", "solution", "voice-greeting", "--apply") == 0
    assert (repo / "demo" / "voice_greeting.py").is_file() and (repo / "evaluation" / "components" / "voice_greeting" / "cases.json").is_file()
    assert run(repo, "new", "solution", "voice-greeting") == 2 and "Would overwrite" in capsys.readouterr().err


def test_select_explains_the_cascade_and_writes_a_snapshot(repo, capsys, monkeypatch):
    monkeypatch.setenv("ESOI_SELECT_GREET_A_PERSON", "greet")
    assert run(repo, "select", "greet-a-person") == 0
    out = capsys.readouterr().out
    assert "Code layer: greet by the environment layer" in out and "  Project: greet" in out and "Selected implementation of greet-a-person:" in out
    monkeypatch.delenv("ESOI_SELECT_GREET_A_PERSON")
    assert run(repo, "select", "greet-a-person", "--name", "ghost") == 2 and "Unknown implementation 'ghost'" in capsys.readouterr().err
    assert run(repo, "select", "--snapshot", str(repo / "esoi_selection.json")) == 0
    assert '"default": "greet"' in (repo / "esoi_selection.json").read_text()
    assert run(repo, "retire", "greet-a-person", "--why", "Nobody is greeted any more", "--apply") == 0
    assert run(repo, "select", "--snapshot", str(repo / "esoi_selection.json")) == 0
    assert "greet-a-person" not in json.loads((repo / "esoi_selection.json").read_text())   # its code may be gone, and one missing module rejects the whole package


def test_promote_is_automatic_unless_the_solution_opts_out_with_proposal(repo, capsys):
    from esoi.structure.intent_registry import tables
    code = repo / "demo" / "greet.py"    # a call can only switch to a way the code declares
    code.write_text(code.read_text() + '\n\n@implementation("greet-a-person", "shout")\ndef shout(name):\n    """A loud greeting."""\n    return f"HELLO, {name.upper()}!"\n')
    results = repo / "evaluation" / "components" / "results.csv"
    rows, cols = tables.read_csv(results), tables.read_header(results)
    for row in rows:   # the baseline now passes every case and the live arm one: a clear loss
        row.update(cases="40", passed="40", dev="40/40") if row["impl"] == "shout" else row.update(cases="40", passed="20", dev="20/40")
    tables.write_csv(results, cols, rows)
    solutions, header = tables.read_csv(repo / "esoi" / "solutions.csv"), tables.read_header(repo / "esoi" / "solutions.csv")
    for r in solutions:
        r["promotion"] = "proposal"   # the opt-out
    tables.write_csv(repo / "esoi" / "solutions.csv", header + ["promotion"], solutions)
    under_git(repo)
    assert run(repo, "select", "--promote") == 1
    out = capsys.readouterr().out
    assert "greet-a-person: shout beats the selected live" in out and "Proposal only" in out
    assert "live.py" in (repo / "esoi" / "solutions.csv").read_text()   # the proposal changed nothing
    for r in solutions:
        r["promotion"] = ""   # an empty cell is the default: the metric decides, no person
    tables.write_csv(repo / "esoi" / "solutions.csv", header + ["promotion"], solutions)
    assert run(repo, "select", "--promote", "--dry-run") == 1 and "dry run" in capsys.readouterr().out
    assert run(repo, "select", "--promote") == 0
    out = capsys.readouterr().out
    assert "Promoted" in out and "Evidence:" in out   # printed, and kept in selected_by, which is added where it is missing
    row = next(r for r in tables.read_csv(repo / "esoi" / "solutions.csv") if r["solution_id"] == "greet-a-person")
    assert row["selected"].endswith("impls/shout.py") and "esoi select --promote" in row["selected_by"]
    assert "--impl shout" not in (repo / "esoi" / "metrics.csv").read_text()   # the command lists arms to measure; promotion never rewrites it
