"""What a run records, what it says next and what a call then runs agree: a half-written log line, a run whose cases raised, cases that can't be read, a promotion between two
implementations in one file, and the one answer to which implementation is in use. Each test works in a new project of its own, through the commands a person types."""
import csv
import json
import os
import subprocess
import sys

import pytest

SCORE = "evaluation/components"


class Project:
    def __init__(self, root):
        self.root = root
        self.log = root / SCORE / "results.csv"
        self.cases = root / SCORE / "greet_a_person" / "cases.json"
        self.code = root / "shop" / "greet.py"

    def python(self, *args):
        env = {**os.environ, "ESOI_REUSE_DIR": str(self.root.parent / "kept"), "PYTHONDONTWRITEBYTECODE": "1"}
        env.pop("ESOI_ROOT", None)
        done = subprocess.run([sys.executable, *args], cwd=self.root, capture_output=True, text=True, env=env)
        return done.returncode, done.stdout + done.stderr

    def esoi(self, *args):
        code, said = self.python("-m", "esoi", *args)
        assert "Traceback" not in said, said
        return code, said

    def commit(self):
        for args in (["add", "."], ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--allow-empty", "-qm", "work"]):
            subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def run(self, *impls):
        return [self.esoi("run", "greet_a_person", "--impl", impl, "--record") for impl in impls]

    def call(self):
        code, said = self.python("-c", "from shop.greet import greet; print(greet('ada'))")
        assert code == 0, said
        return said.strip()

    def select(self, value):
        from esoi.structure.intent_registry.rowedit import edit_row
        edit_row(self.root / "esoi", "solutions.csv", "solution_id", "greet-a-person", {"selected": value})


@pytest.fixture
def shop(tmp_path):
    project = Project(tmp_path / "shop")
    done = subprocess.run([sys.executable, "-m", "esoi", "init", "--example", str(project.root)], capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    subprocess.run(["git", "init", "-q"], cwd=project.root, check=True)
    project.commit()
    return project


@pytest.mark.parametrize("name", ["results.csv", "runs.csv", "per_case.csv"])
def test_a_half_written_last_line_is_skipped_told_of_and_never_continued(shop, name):
    shop.run("plain")
    path = shop.log.parent / name
    whole = path.read_text().rstrip("\n")
    path.write_text(whole + "\n" + whole.splitlines()[-1][:45])   # what a run that was killed while writing leaves
    line = len(whole.splitlines()) + 1
    for command in (["check"], ["next"], ["select", "--promote"], ["leaderboard"]):
        _, said = shop.esoi(*command)
        if name == "results.csv":
            assert f"{name}, line {line}" in said, said
    [(code, said)] = shop.run("greet")
    assert code == 0 and "5/5 passed" in said
    lines = path.read_text().splitlines()
    assert lines[line - 1] == whole.splitlines()[-1][:45] and "greet" in lines[line]   # the new row stands on a line of its own
    assert path.read_text().endswith("\n")
    code, said = shop.esoi("select", "--promote", "--dry-run")
    assert "greet is ahead of the selected plain, but not by enough to expect the same on other cases" in said


def test_a_run_in_which_every_case_raised_is_an_outage_and_promotes_nothing(shop):
    shop.run("plain", "greet")
    shop.select("greet")
    text = shop.code.read_text()
    shop.code.write_text(text.replace("    words = [", "    raise ConnectionError('service away')\n    words = ["))
    shop.commit()
    [(code, said)] = shop.run("greet")
    assert code == 1 and "ERROR" in said and "FAIL" not in said and "looks like an outage" in said and "Run again" in said and "ConnectionError: service away" in said
    assert "Next: `esoi select --promote" not in said
    assert shop.log.read_text().count("every case raised an error") == 1
    _, said = shop.esoi("select", "--promote")
    assert "plain beats" not in said and "promoted 1" not in said
    assert "greet                5/5" in shop.esoi("leaderboard")[1]   # the last real result stands


def test_a_case_that_raised_is_told_apart_from_a_wrong_answer(shop):
    text = shop.code.read_text()
    shop.code.write_text(text.replace("    words = [", "    if name == 'Ada':\n        raise ConnectionError('service away')\n    words = ["))
    shop.commit()
    [(code, said)] = shop.run("greet")
    assert code == 0 and "[G-1      ] ERROR" in said and "1 of 5 cases raised an error" in said
    assert "1 of 5 cases raised an error, not a wrong answer" in shop.log.read_text()


@pytest.mark.parametrize("broken, says", [('[{"id": "G-1", "kind": "greet"},\n {"id": "G-2" "kind"}]', "cases.json, line 2 can't be read"),
                                          ('[{"kind": "greet"}]', 'case 1 of 1 has no "id"')])
def test_cases_that_cannot_be_read_are_a_setup_error_and_no_failure_of_the_implementation(shop, broken, says):
    before = shop.esoi("next", "greet-a-person")[1]
    shop.cases.write_text(broken)
    code, said = shop.esoi("run", "greet_a_person", "--impl", "plain")
    assert code == 2 and says in said and "failure of the solution" not in said and "JSONDecodeError" not in said
    _, after = shop.esoi("next", "greet-a-person")
    assert "failed" not in after.replace(before, "") and "roll back" not in after


def test_csv_cases_that_cannot_be_read_name_their_line(tmp_path):
    from esoi.optimization.measurement_harness.case_loading import case_rows
    from esoi.optimization.measurement_harness.run_errors import SetupError
    path = tmp_path / "cases.csv"
    path.write_text("id,kind\nA,greet\n,greet\n")
    with pytest.raises(SetupError, match="cases.csv, line 3 can't be read: the case has no id"):
        case_rows(path, "cases.csv")
    path.write_bytes(b"id,kind\nA,gr\xffet\n")
    with pytest.raises(SetupError, match="line 2 can't be read: it is not UTF-8"):
        case_rows(path, "cases.csv")


@pytest.mark.parametrize("selected", ["shop/greet.py", "shop/greet.py::plain", "plain", "greet-a-person:plain"])
def test_a_promotion_between_two_implementations_in_one_file_changes_what_a_call_runs(shop, selected):
    shop.select(selected)
    shop.commit()
    assert shop.call() == "Hello, ada!"
    shop.run("plain", "greet")
    code, said = shop.esoi("select", "--promote")
    assert code == 0 and "Checked: a call of greet-a-person now runs greet" in said and "'shop/greet.py' -> 'shop/greet.py'" not in said, said
    assert "already running keeps what it loaded" in said
    assert shop.call() == "Hello, Ada!"
    assert "--impl plain --failed" not in shop.esoi("next", "greet-a-person")[1]   # what was replaced is no failure to recover from


def test_a_winner_a_call_cannot_run_is_not_promoted(shop):
    wrapper = shop.root / SCORE / "greet_a_person" / "impls"
    wrapper.mkdir(exist_ok=True)
    (wrapper / "tidy.py").write_text('def build(config=None):\n    return lambda kind, args: {"text": "Hello, " + (args["name"].strip().title() if args["name"].islower() else args["name"].strip()) + "!"}\n')
    shop.commit()
    said = "".join(s for _, s in shop.run("plain", "tidy"))
    assert "tidy: 5/5 passed" in said, said
    code, said = shop.esoi("select", "--promote")
    assert "a call can't run tidy" in said and "@implementation" in said, said
    assert shop.call() == "Hello, ada!"


def test_a_run_never_announces_a_promotion_the_next_command_refuses(shop):
    shop.code.write_text(shop.code.read_text().replace("    words = [", "    name = str(name)\n    words = ["))   # not committed
    (_, first), (_, said) = shop.run("plain", "greet")
    assert "Next: `esoi select --promote" not in said and "is not promoted" in said and "commit" in said, said
    code, refused = shop.esoi("select", "--promote")
    assert "Not promoted" in refused and "\n  promoted" not in refused and "commit the code" in refused, refused
    shop.commit()
    said = shop.run("plain", "greet")[-1][1]
    assert "Next: `esoi select --promote greet-a-person`" in said, said
    assert "now runs greet" in shop.esoi("select", "--promote", "greet-a-person")[1]


def test_every_command_leads_with_what_a_call_runs_now(shop):
    shop.run("plain", "greet")
    first = "Selected implementation of greet-a-person: plain (a call runs plain now;"
    for command in (["select", "greet-a-person"], ["leaderboard"]):
        said = shop.esoi(*command)[1]
        assert any(line.strip().startswith(first) for line in said.splitlines()) and said.lower().count("the metric prefers greet, by a lead that may be chance: `esoi select --promote greet-a-person`") == 1, said
    assert "(selected: plain)" in shop.esoi("leaderboard")[1]
    shop.select("shout")   # nothing declares it: a real call fails, and the answer says so
    assert "a call fails now" in shop.esoi("spec", "show", "greet-a-person")[1]


def test_a_persons_override_holds_against_measured_results_until_it_is_lifted(shop):
    shop.commit()
    shop.run("plain", "greet")
    shop.esoi("override", "greet-a-person", "--implementation", "plain", "--why", "shorter", "--by", "Ana", "--apply")
    shop.commit()
    for more in ([], ["--apply"]):
        _, said = shop.esoi("select", "--promote", "greet-a-person", *more)
        assert "Ana chose plain (“shorter”)" in said and "--implementation greet" in said and "\n  promoted" not in said, said
    shop.esoi("override", "greet-a-person", "--lift", "--why", "no longer needed", "--by", "Ana", "--apply")
    assert "now runs greet" in shop.esoi("select", "--promote", "greet-a-person")[1]


def test_an_override_says_that_a_running_program_keeps_what_it_loaded_which_it_does(shop):
    shop.commit()
    code, said = shop.python("-c", """import subprocess, sys
from shop.greet import greet
print(greet('ada'))
print(subprocess.run([sys.executable, '-m', 'esoi', 'override', 'greet-a-person', '--implementation', 'greet', '--why', 'nicer', '--by', 'Ana', '--apply'], capture_output=True, text=True).stdout)
print(greet('ada'), 'still')""")
    assert code == 0 and "already running keeps what it loaded, so restart it" in said and "Hello, ada! still" in said, said
    assert shop.call() == "Hello, Ada!"   # a new process uses it


READER = """

@implementation("greet-a-person", "from_file")
def from_file(name: str) -> str:
    from pathlib import Path
    return Path(__file__).parent.parent.joinpath("data", "words.csv").read_text().strip() + " " + name.title()
"""


def reads_a_file(shop):
    (shop.root / "data").mkdir()
    (shop.root / "data" / "words.csv").write_text("Hello,", encoding="utf-8")
    shop.cases.write_text('[{"id": "C-1", "kind": "run", "args": {"name": "ada"}, "expect": "Hello, Ada"}]', encoding="utf-8")
    shop.code.write_text(shop.code.read_text(encoding="utf-8") + READER, encoding="utf-8")
    shop.esoi("specs", "sync")
    shop.commit()


def test_a_kept_pass_is_run_again_once_a_file_it_read_changed(shop):
    reads_a_file(shop)
    assert "PASS" in shop.run("from_file")[0][1]
    assert "reused" in shop.run("from_file")[0][1]
    (shop.root / "data" / "words.csv").write_text("Goodbye,", encoding="utf-8")
    shop.commit()
    said = shop.run("from_file")[0][1]
    assert "reused" not in said and "FAIL" in said


def test_a_kept_pass_of_code_that_reads_the_clock_is_run_again(shop):
    shop.code.write_text(shop.code.read_text(encoding="utf-8") + """

@implementation("greet-a-person", "timed")
def timed(name: str) -> str:
    import datetime
    datetime.datetime.now()
    return "Hello, " + name
""", encoding="utf-8")
    shop.esoi("specs", "sync")
    shop.commit()
    shop.run("timed")
    assert "reused" not in shop.run("timed")[0][1]


def test_a_data_file_a_component_lists_makes_its_results_stale(shop):
    reads_a_file(shop)
    path = shop.root / "esoi" / "components.csv"
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(lines + [",".join({"component_id": "words", "layer": "core", "path": "data/*.csv", "role": "The words.", "solutions": "greet-a-person"}.get(c, "") for c in lines[0].split(","))]) + "\n", encoding="utf-8")
    shop.commit()
    shop.run("from_file")
    shop.commit()
    assert "data/words.csv" not in shop.esoi("stale", "--explain", "greet_a_person")[1]
    (shop.root / "data" / "words.csv").write_text("Goodbye,", encoding="utf-8")
    shop.commit()
    assert "data/words.csv, data that component words lists for its solution" in shop.esoi("stale", "--explain", "greet_a_person")[1]


def test_running_a_solution_without_a_metric_says_which_command_makes_one(shop):
    (shop.root / "shop" / "part.py").write_text('''from esoi import implementation, solution


@solution("say-bye")
def say_bye(name: str) -> str:
    """Say goodbye."""


@implementation("say-bye", "plain")
def plain(name: str) -> str:
    return "Bye, " + name
''', encoding="utf-8")
    shop.esoi("specs", "sync")
    (shop.root / SCORE / "say_bye").mkdir()   # cases kept by hand, and no metric that runs them
    for name in ("score.py", "cases.json", "__init__.py"):
        (shop.root / SCORE / "say_bye" / name).write_text((shop.cases.parent / name).read_text(encoding="utf-8") if (shop.cases.parent / name).exists() else "", encoding="utf-8")
    code, said = shop.esoi("run", "say_bye", "--impl", "plain")
    assert code == 2 and "say-bye has no metric yet" in said and "esoi new metric say-bye" in said


def test_a_reversal_that_rests_on_removed_cases_is_left_to_a_person(shop):
    shop.run("greet", "plain")
    assert "promoted" in shop.esoi("select", "--promote", "greet-a-person")[1] and shop.call() == "Hello, Ada!"
    assert "by esoi select --promote" in (shop.root / "esoi" / "solutions.csv").read_text(encoding="utf-8")   # what chose it is kept beside it
    left = [c for c in json.loads(shop.cases.read_text(encoding="utf-8")) if c["id"] in ("G-1", "G-2")]
    shop.cases.write_text(json.dumps(left + [{"id": "N-1", "kind": "greet", "args": {"name": "bell hooks"}, "expect": {"eq": {"text": "Hello, bell hooks!"}}}]), encoding="utf-8")
    shop.commit()
    for impl in ("greet", "plain"):
        shop.esoi("run", "greet_a_person", "--impl", impl, "--record", "--keep-going", "all")
    for more in ([], ["--apply"]):
        said = shop.esoi("select", "--promote", "greet-a-person", *more)[1]
        assert "removed G-3, G-4, G-5; added N-1; on the earlier cases greet had 5/5 and plain 2/5" in said and "A person decides: `esoi override" in said
        assert shop.call() == "Hello, Ada!"


@pytest.mark.parametrize("rule, path", [("S10", "greet-a-person:greet"), ("S33", "greet-a-person")])
def test_a_written_reason_not_to_switch_is_kept_until_it_is_removed(shop, rule, path):
    shop.select("plain")
    waivers = shop.root / "esoi" / "waivers.csv"
    before = waivers.read_text() if waivers.is_file() else None
    waivers.write_text((before or "rule,path,reason\n").rstrip("\n") + f"\n{rule},{path},Greet fails without a name and no case has that.\n")
    shop.commit()
    shop.run("plain", "greet")
    _, said = shop.esoi("select", "greet-a-person", "--promote")
    assert "plain stays" in said and "Greet fails without a name" in said and "waivers.csv" in said, said
    chosen = shop.root / "esoi" / "solutions.csv"
    assert "promoted 20" not in chosen.read_text()
    waivers.write_text(before or "rule,path,reason\n")
    _, said = shop.esoi("select", "greet-a-person", "--promote")
    assert "plain stays" not in said and "promoted 20" in chosen.read_text(), said


def test_after_a_change_of_the_code_a_promotion_says_that_the_results_are_of_older_code(shop):
    shop.run("plain", "greet")
    shop.select("greet")
    shop.commit()
    assert "older" not in shop.esoi("select", "--promote", "greet-a-person")[1] and "as it is now" not in shop.esoi("select", "--promote", "greet-a-person")[1]
    shop.code.write_text(shop.code.read_text().replace("    words = [", "    raise ValueError('broken')\n    words = ["))
    for commits in (lambda: None, shop.commit):
        commits()
        _, said = shop.esoi("select", "--promote", "greet-a-person")
        assert "Not every result is of the code as it is now (" in said and "greet: " in said and "`esoi run --stale`" in said, said


def noted_rows(shop, *rows):
    """Results of the example's component as somebody recorded them: ``(implementation, passed, cases, sample)`` on the cases and code there are now."""
    shop.run("plain")
    head, first = shop.log.read_text().splitlines()[:2]
    columns = head.split(",")
    base = dict(zip(columns, next(csv.reader([first]))))
    with shop.log.open("w", newline="") as file:
        table = csv.DictWriter(file, columns)
        table.writeheader()
        for impl, passed, cases, sample in rows:
            table.writerow({**base, "impl": impl, "passed": passed, "cases": cases, "sample": sample, "dev": f"{passed}/{cases}", "code_fingerprint": ""})
    shop.commit()


def listed_stages(shop, stages):
    from esoi.structure.intent_registry.rowedit import edit_row
    with (shop.root / "esoi" / "metrics.csv").open() as file:
        metric = next(csv.DictReader(file))["metric_id"]
    edit_row(shop.root / "esoi", "metrics.csv", "metric_id", metric, {"cascading_conditionals": stages, "cascading_conditionals_instruction": ""})


def test_two_that_are_ahead_are_compared_with_each_other(shop):
    listed_stages(shop, "")
    noted_rows(shop, ("plain", 3, 6, "sample:6"), ("greet", 6, 6, "sample:6"), ("greet", 14, 30, ""), ("warm", 6, 6, "sample:6"), ("warm", 30, 30, ""))
    said = shop.esoi("leaderboard")[1]
    assert "Warm is ahead, and is not promoted: a call can't run warm" in said and "equally" not in said, said      # and not greet, which is as good on the six alone


def test_a_list_of_stages_with_a_mistake_stops_every_command_alike(shop):
    noted_rows(shop, ("plain", 3, 30, ""), ("greet", 30, 30, ""))
    assert "greet beats the selected plain" in shop.esoi("leaderboard")[1]
    listed_stages(shop, "few [sample=sample:6] > whole [sample=full | lead=significant:0.05]")
    shop.commit()
    for command in (["leaderboard"], ["select", "--promote", "--dry-run"], ["cascade"]):
        said = shop.esoi(*command)[1]
        assert "few has no gate" in said and "nothing is chosen by it" in said, said
        assert not any(words in said for words in ("prefers", "beats", "->", "Ahead in the cascade")), said
    said = shop.esoi("check", "--findings")[1]
    assert "S32" in said and "S10" not in said
