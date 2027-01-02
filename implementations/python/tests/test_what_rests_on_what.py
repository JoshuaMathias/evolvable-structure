"""A change reaches what rests on it: noted results, whoever uses a solution, the pages people read, and a run's result when the data it read changed. One rule for every field of the template."""
import json
import subprocess

import pytest

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import what_it_read
from esoi.structure.intent_registry import config as config_module, rowedit
from esoi.structure.intent_registry.review_the_impact_of_a_change import rests_on, trace
from esoi.structure.intent_registry.specs import FILES, load_template
from esoi.structure.intent_registry.tables import read_csv, write_csv
from test_noted_by_hand import bread, note  # noqa: F401  (the fixture)

FIELDS = [(kind, row["field_key"]) for kind, rows in load_template(None).items() for row in rows if row["group"] not in ("meta", "edge")]
IDENT = {"intent": "bread", "solution": "find-buyers", "metric": "metric-find-buyers", "implementation": "find-buyers:tuesday-market"}


def aside(project):
    return "Set aside" in project("select", "find-buyers")[1]


def write(project, ident, column, text):
    """Any field, through the one writer of a row, without a command's checks of what a field may hold."""
    config = config_module.load(project.root)
    return rowedit.write_changes(config, rowedit.locate(config, ident), {column: text}, "person")


def test_every_field_of_the_template_says_what_rests_on_it():
    said = {(kind, column) for kind, columns in rests_on.FIELDS.items() for column in columns}
    assert not [f for f in FIELDS if f not in said and f[0] in rests_on.FIELDS], "a field of the template that esoi's list of what rests on what (rests_on.FIELDS) doesn't name"
    assert not said - set(FIELDS), "a field that is no longer in the template"


@pytest.fixture
def noted(bread):  # noqa: F811
    """Both ways have a result, and another solution is used by one of them."""
    assert bread("new", "metric", "find-buyers", "Share of loaves sold", "--higher-is-better", "--apply")[0] == 0
    assert bread("new", "solution", "opening-hours", "Say when the shop is open", "--apply")[0] == 0
    assert bread("specs", "set", "find-buyers:tuesday-market", "uses_solution_ids", "opening-hours", "--by", "person")[0] == 0
    for kind, columns in rests_on.FIELDS.items():
        ident = "opening-hours" if kind == "solution" else IDENT.get(kind)
        for column, role in columns.items():
            if role and ident and column not in ("name", "purpose" if kind == "solution" else ""):
                write(bread, ident, column, f"the first {column}")
    write(bread, "find-buyers", "purpose", "the first purpose")
    note(bread, "tuesday-market", "8/10", "--higher-is-better")
    note(bread, "ask-ten-customers", "6/10")
    assert not aside(bread)
    return bread


@pytest.mark.parametrize("kind,column", [f for f in FIELDS if f[0] in ("intent", "solution", "metric") and f[1] != "name"])
def test_a_field_sets_results_aside_or_asks_whoever_uses_it_exactly_when_the_list_says_so(noted, kind, column):
    role, config = rests_on.FIELDS[kind][column], config_module.load(noted.root)
    write(noted, IDENT[kind], column, "something else")
    assert aside(noted) == (rests_on.COUNTS in role or rests_on.SERVES in role)
    if kind == "solution":
        write(noted, "opening-hours", column, "something else")
        asked = trace.open_reviews(config, "find-buyers")
        assert [r["changed"] for r in asked] == (["opening-hours"] if rests_on.GIVES in role else [])
        if asked:
            said = noted("why", "find-buyers")[1]
            assert "Uses: opening-hours" in said and "something else" in said and "opening-hours" in noted("next", "find-buyers")[1]


@pytest.mark.parametrize("late", ["metric", "formula"])
def test_what_a_result_counts_may_be_written_after_it(bread, late):  # noqa: F811
    if late == "formula":
        assert bread("new", "metric", "find-buyers", "Euros left", "--apply")[0] == 0
    note(bread, "tuesday-market", "70", "--lower-is-better")
    note(bread, "ask-ten-customers", "61")
    done = bread("new", "metric", "find-buyers", "Euros left", "--apply") if late == "metric" else bread("specs", "set", "metric-find-buyers", "formula", "after ingredients", "--by", "person")
    assert done[0] == 0 and aside(bread)
    for way in ("tuesday-market", "ask-ten-customers"):
        assert bread("attest", "find-buyers", way, "--reason", "it was euros then too")[0] == 0
    assert not aside(bread)


def test_a_retired_solution_is_said_to_whoever_uses_it(noted):
    code, said = noted("retire", "opening-hours", "--why", "we are always open", "--apply")
    assert code == 0 and "find-buyers uses it" in said
    assert "always open" in noted("why", "find-buyers")[1]


def test_everything_inside_an_intent_depends_on_it(noted):
    assert noted("intent", "add", "ovens", "--under", "esoi", "--vision", "Bread is warm", "--apply")[0] == 0
    config = config_module.load(noted.root)
    found, _ = trace.dependents(config, "bread")
    everything = {r[key] for kind, (name, key) in FILES.items() for r in read_csv(noted.root / "esoi" / name)} | {"ovens"}
    assert {d["id"] for d in found} >= everything - {""}


def test_the_pages_follow_every_command_that_writes(bread):  # noqa: F811
    page, record = bread.root / "esoi" / "README.md", bread.root / "esoi" / "SPECS.md"
    assert bread("new", "metric", "find-buyers", "Share of loaves sold", "--higher-is-better", "--apply")[0] == 0
    assert bread("check", "--write-docs")[0] in (0, 1)
    assert bread("new", "solution", "warm-shop", "Keep the shop warm", "--apply")[0] == 0
    assert "warm-shop" in record.read_text() and "Keep the shop warm" in page.read_text()
    assert "Anna" in note(bread, "tuesday-market", "pass", "--reason", "Anna cried") and "Anna cried" in page.read_text()
    assert bread("attest", "find-buyers", "--undo")[0] == 0
    assert not [p for p in (bread.root / "esoi").rglob("*.md") if "Anna cried" in p.read_text()]
    page.write_text("my own page\n")
    assert bread("new", "solution", "late-shop", "Open late", "--apply")[0] == 0
    assert page.read_text() == "my own page\n", "a page that a person wrote is theirs"


def test_a_file_that_a_run_read_makes_its_result_stale_once_it_holds_something_else(tmp_path):
    git = lambda *a: subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@example.com", *a], cwd=tmp_path, capture_output=True, text=True, check=True).stdout.strip()  # noqa: E731
    (tmp_path / "esoi.toml").write_text('package = "shop"\n')
    config = config_module.load(tmp_path)
    from esoi.optimization.measurement_harness.seen_inputs import digest_of
    from esoi.optimization.when_metrics_are_run import run_log
    data = tmp_path / "visits.csv"
    data.write_text("1\n")
    git("init", "-q"), git("add", "-A"), git("commit", "-qm", "one")
    first = git("rev-parse", "--short", "HEAD")
    run_log.append(tmp_path / config.runs_log, {"run_id": "1", "kind": "case", "component": "visits", "impl": "table", "case_id": "a", "git_sha": first, "ok": "1",
                                                "row": json.dumps({"id": "a", "inputs": {"visits.csv": digest_of(data)}})})
    assert what_it_read.changed(config, "visits", "table", first) == []
    data.write_text("2\n")
    assert what_it_read.changed(config, "visits", "table", first) == ["visits.csv"]
    git("add", "-A"), git("commit", "-qm", "two")
    second = git("rev-parse", "--short", "HEAD")
    assert what_it_read.changed(config, "visits", "table", first) == what_it_read.changed(config, "visits", "table", first, until=second) == ["visits.csv"]
    assert what_it_read.changed(config, "visits", "table", second) == [], "a person who attested the change through the second commit is not asked again"
    assert what_it_read.changed(config, "visits", "other", first) == []


def test_a_sample_rests_on_the_cases_of_its_last_finished_run(tmp_path):
    (tmp_path / "esoi.toml").write_text('package = "shop"\n')
    config = config_module.load(tmp_path)
    from esoi.optimization.when_metrics_are_run import run_log

    def run(number, case, status="done"):
        row = {"run_id": number, "component": "visits", "impl": "table", "sample": "1", "git_sha": "abc"}
        run_log.append(tmp_path / config.runs_log, {**row, "kind": "case", "case_id": case, "ok": "1", "row": json.dumps({"id": case, "inputs": {f"{case}.csv": "x"}})})
        run_log.append(tmp_path / config.runs_log, {**row, "kind": "end", "status": status})
    run("1", "a"), run("2", "b")
    assert list(what_it_read.read_by(config, "visits", "table", "1")) == ["b.csv"], "the case drawn last time is not what this run stands on"
    run("3", "c", "stopped")
    assert sorted(what_it_read.read_by(config, "visits", "table", "1")) == ["b.csv", "c.csv"]
