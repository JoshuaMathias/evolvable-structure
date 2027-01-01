"""What AI builders stumbled over: whose words a field holds, what `esoi new solution` leaves behind, a step for each finding, links of a new block on a page, results of code
that is no longer there, and how the example is set aside."""
import re

import pytest

from esoi.structure.intent_registry import config, registry, rowedit
from esoi.structure.intent_registry.tables import ids, read_csv
from esoi.structure.intent_registry.who_writes import AGENT_VARIABLES, agent_variable, who_writes
from esoi.structure.structure_check import check, correcting_steps
from esoi.understanding.specification_correction import spec_page_sync as sync
from test_beside_code import beside
from test_newcomer import esoi
from test_first_steps import cli  # noqa: F401  (the fixture that runs a command)
from test_spec_pages import SAY, edit_page, written


def written_by_a_person(path, key, ident):
    row = next(r for r in read_csv(path) if r[key] == ident)
    return ids(row.get("human_written_fields", ""))


@pytest.mark.parametrize("name", AGENT_VARIABLES)
def test_each_agent_is_known_by_what_it_sets(name):
    assert who_writes({name: "1"}) == "ai" and agent_variable({name: "1"}) == name
    assert who_writes({name: "0"}) == who_writes({name: ""}) == who_writes({"CODEX_HOME": "/x", "TERM": "xterm"}) == "person"


def test_what_an_ai_sets_is_not_marked_as_a_persons_unless_it_says_so(cli, tmp_path, monkeypatch):  # noqa: F811
    cli("init", ".", "--example", "--package", "trial")
    problems, one = tmp_path / "esoi/problems.csv", "greeting-by-hand"
    monkeypatch.setenv("CLAUDECODE", "1")
    cli("specs", "set", one, "description", "Words of an AI.")
    assert "description" not in written_by_a_person(problems, "problem_id", one)
    cli("specs", "set", one, "description", "Words of a person.", "--by", "person")
    assert "description" in written_by_a_person(problems, "problem_id", one)
    said = cli("specs", "set", one, "description", "Words of an AI again.", code=2)
    assert "--by NAME" in said and "Words of a person." in problems.read_text()
    monkeypatch.delenv("CLAUDECODE")
    cli("specs", "set", one, "significance", "Typed by a person.")
    assert "significance" in written_by_a_person(problems, "problem_id", one)


def test_an_ais_page_edits_and_retiring_are_its_own(cli, tmp_path, monkeypatch):  # noqa: F811
    cli("init", ".", "--example", "--package", "trial")
    cli("check", "--write-docs")
    monkeypatch.setenv("CURSOR_AGENT", "1")
    page = tmp_path / "esoi/SPECS.md"
    before = next(r for r in read_csv(tmp_path / "esoi/solutions.csv") if r["solution_id"] == "greet-a-person")["purpose"]
    page.write_text(page.read_text().replace(f"**Purpose:** {before}", "**Purpose:** Greet them well.", 1))
    cli("specs", "apply")
    assert "Greet them well." in (tmp_path / "esoi/solutions.csv").read_text()
    assert "purpose" not in written_by_a_person(tmp_path / "esoi/solutions.csv", "solution_id", "greet-a-person")
    seen = []
    from esoi.structure.intent_registry.lifecycle import lifecycle
    monkeypatch.setattr(lifecycle, "retire", lambda config, ident, why, into, by, apply: (seen.append(by) or [], None))
    cli("retire", "greet-a-person", "--why", "x")
    cli("retire", "greet-a-person", "--why", "x", "--by", "person")
    assert seen == ["ai", "person"]


def test_the_first_new_solution_of_a_project_leaves_nothing_wrong(cli, tmp_path):  # noqa: F811
    cli("init", ".")
    (tmp_path / "mine").mkdir()
    (tmp_path / "esoi.toml").write_text((tmp_path / "esoi.toml").read_text() + 'package = "mine"\n')
    cli("intent", "add", "Mail", "--vision", "Mail is sorted", "--apply")
    (tmp_path / "esoi/metrics.csv").write_text("")   # an empty file holds no metric yet
    assert cli("check").splitlines()[-1].startswith("Structure check: ok")
    cli("new", "solution", "sort-mail", "--apply")
    cli("new", "solution", "file-post", "File the post.", "--apply")
    cli("check", "--write-docs")
    assert cli("check").splitlines()[-1].startswith("Structure check: ok")
    found = config.load(tmp_path)
    assert [r["solution_id"] for r in read_csv(tmp_path / "esoi/implementations.csv")] == ["sort-mail", "file-post"]
    assert {r["layer"] for r in read_csv(tmp_path / "esoi/components.csv")} <= found.component_layers
    assert next(iter(read_csv(tmp_path / "esoi/ideals.csv")))["solution_ids"] == "sort-mail"
    assert next(iter(read_csv(tmp_path / "esoi/metrics.csv")))["solution_ids"] == "sort-mail"


def test_a_new_solution_of_an_intent_below_belongs_to_the_components_there_are(cli, tmp_path):  # noqa: F811
    cli("init", ".", "--example", "--package", "trial")
    cli("intent", "add", "Keep fit", "--vision", "I am fit", "--apply")
    cli("new", "solution", "walk-daily", "--intent", "keep-fit", "--apply")
    cli("check", "--write-docs")
    assert cli("check").splitlines()[-1].startswith("Structure check: ok")
    assert not (tmp_path / "esoi/keep-fit/components.csv").exists()
    assert "walk-daily" in next(r for r in read_csv(tmp_path / "esoi/components.csv") if r["component_id"] == "package")["solutions"]


FINDINGS = [
    ("S12 x/impls/a.py: neither wraps live demo code nor declares itself an alternative", "x/impls/a.py"),
    ("S12 greet: selected x/a.py is an alternative, not live code; select the live", "esoi specs set greet selected"),
    ("S19 tools: serves no solution (name one in the `solutions` column, ", "esoi components set tools solutions SOLUTION_ID --apply"),
    ("S20 greet: `metric_ids` is empty (a solution needs a problem", 'esoi new metric greet "WHAT IT MEASURES" --apply'),
    ("S20 greet: `problem_ids` is empty (a solution needs a problem", "esoi specs set greet problem_ids ID"),
    ("S20 greet: no git_sha; re-run `esoi run greet --impl live --record` on committed code", "esoi run greet --impl live --record"),
    ("S25 greet: evaluation/components/greet_it/broken/ has no naive module (add", "esoi run greet_it --impl greet_it.broken.naive:build"),
    ("S26 R2 greet: template fields not filled: purpose, approach", 'esoi specs set greet purpose "TEXT"'),
    ("S26 R3 greet: lists ideal calm but calm does not list it in solution_ids", 'esoi specs set calm solution_ids "WHAT IT LISTS NOW;greet"'),
    ("S32 metrics.csv metric-greet: unknown key 'x'", "esoi specs set metric-greet cascading_conditionals"),
    ("S33 greet: selected is a but the cascade of metric-greet chooses b (the highest result at whole)", "esoi select greet --promote"),
]


@pytest.mark.parametrize("line, step", FINDINGS)
def test_a_finding_prints_one_step_with_its_own_ids(line, step):
    said = "\n".join(correcting_steps.fix_lines([line]))
    assert said.startswith(f"Fix {line.split()[0]}: ") and said.count("For the first: ") == 1 and step in said.split("For the first: ")[1]
    assert step in correcting_steps.fixes_json([line])[0]["command"] and "no correcting step" not in said


def test_the_stages_a_step_proposes_can_be_read_and_the_naive_module_can_be_run(cli, tmp_path):  # noqa: F811
    cli("init", ".", "--example", "--package", "trial")
    said = correcting_steps.exact_step("S32 metrics.csv greeting-pass-rate: no stage")
    cli("specs", "set", "greeting-pass-rate", "cascading_conditionals", re.search(r'"(.+)"', said).group(1))
    assert not [line for line in check.check(config.load(tmp_path)) if line.startswith("S32")]
    folder = tmp_path / "evaluation/components/greet_a_person/broken"
    folder.mkdir()
    (folder / "naive.py").write_text('def build(meter):\n    return lambda kind, args: {"text": "Hello!"}\n')
    assert "FAIL" in cli("run", "greet_a_person", "--impl", "greet_a_person.broken.naive:build")


def test_a_new_block_on_a_page_is_linked_from_both_sides(cfg):
    folder, after = beside(cfg)
    written(after)
    problem = "### new\n\n**Name:** Greeting is dull\n\n**Description:** Hellos lack warmth.\n\n**Solution ids:** speak-a-greeting\n\n**Ideal ids:** ideal-warm-hello\n\n"
    edit_page(after, folder, "## Problems\n\n", "## Problems\n\n" + problem + "## Ideals\n\n### new\n\n**Name:** Warm hello\n\n**State description:** Every hello is warm.\n\n")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    made = rowedit.locate(after, "prob-greeting-is-dull").row
    assert ids(made["solution_ids"]) == ["speak-a-greeting"] and ids(made["ideal_ids"]) == ["ideal-warm-hello"]
    assert "prob-greeting-is-dull" in ids(rowedit.locate(after, "speak-a-greeting").row["problem_ids"])
    assert ids(rowedit.locate(after, "ideal-warm-hello").row["problem_ids"]) == ["prob-greeting-is-dull"]   # two new ones may name each other
    assert not [line for line in check.check(after) if "prob-greeting-is-dull" in line and "does not list it" in line]


def outcomes(said):
    return {found.group(1): (found.group(2), "reused" in found.group(3)) for found in re.finditer(r"^\[(G-\d) *\] (PASS|FAIL) (.*)$", said, re.M)}


@pytest.mark.parametrize("where", ["words.txt", "trial/greet.py"])
def test_a_failure_is_not_kept_once_what_made_it_fail_is_mended(tmp_path, where):
    """The version of an implementation is its code: a file it reads can be mended without any version showing it, so a failing case is always run again."""
    esoi(tmp_path, "init", ".", "--example", "--package", "trial")
    code, words = tmp_path / "trial/greet.py", tmp_path / "words.txt"
    words.write_text("Bye")
    code.write_text(code.read_text().replace('return f"Hello, {name}!"', f'return open({str(words)!r}).read() + f", {{name}}!"'))
    run = ("run", "greet_a_person", "--impl", "plain", "--keep-going", "--force", "run-past-unsolved-failures: to see all")
    assert set(outcomes(esoi(tmp_path, *run)).values()) == {("FAIL", False)}
    if where == "words.txt":
        words.write_text("Hello")
    else:
        code.write_text(code.read_text().replace(f"open({str(words)!r}).read()", "'Hello'"))
    seen = outcomes(esoi(tmp_path, *run))
    assert seen["G-1"] == ("PASS", False) and seen["G-3"] == ("FAIL", False)


def test_a_name_given_to_other_code_does_not_keep_its_results(tmp_path):
    esoi(tmp_path, "init", ".", "--example", "--package", "trial")
    code = tmp_path / "trial/greet.py"
    run = ("run", "greet_a_person", "--impl", "plain", "--keep-going", "--force", "run-past-unsolved-failures: to see all")
    assert outcomes(esoi(tmp_path, *run))["G-3"] == ("FAIL", False)
    text = code.read_text().replace('"greet-a-person", "plain"', '"greet-a-person", "typed"').replace('"greet-a-person", "greet"', '"greet-a-person", "plain"')
    code.write_text(text)
    seen = outcomes(esoi(tmp_path, *run))
    assert set(seen.values()) == {("PASS", False)}


def test_init_says_how_the_example_is_set_aside_and_that_is_all_it_takes(cli, tmp_path):  # noqa: F811
    said = cli("init", ".", "--example", "--package", "trial")
    assert 'esoi retire greet-a-person --why "only the example" --apply' in said
    cli("retire", "greet-a-person", "--why", "only the example", "--apply")
    cli("check", "--write-docs")
    assert cli("check").splitlines()[-1].startswith("Structure check: ok")
