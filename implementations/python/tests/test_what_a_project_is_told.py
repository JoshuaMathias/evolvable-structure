"""What a project is told fits it: no word of code where people do the work, nothing said to match that wasn't read, and a disagreement or a date leads to what to do."""
import datetime
import re
from pathlib import Path

import pytest

from esoi.__main__ import main
from esoi.optimization.leaderboard import rating_scale
from esoi.structure import commands
from esoi.structure.intent_registry import config as config_module
from esoi.understanding.solution_consideration import experiments
from test_noted_by_hand import bread, measured, note  # noqa: F401  (the fixture)

CODE = '''from esoi import implementation, solution


@solution("add-fee")
def add_fee(n: int) -> int:
    """Add the fee."""


@implementation("add-fee", "flat")
def flat(n):
    return n + 1
'''
OF_CODE = re.compile(r"entry call|code view|```python|function call|cost per pass|not measured|implementation of|none selected|formula", re.IGNORECASE)


def pages(root):
    assert main(["--config", str(root), "check", "--write-docs"]) in (0, 1)
    return (root / "esoi" / "README.md").read_text()


def test_no_page_of_a_project_without_code_speaks_of_code_and_every_way_is_on_it(bread):  # noqa: F811
    for before in (lambda: None, lambda: measured(bread, "Share of people asked who buy"), lambda: note(bread, "Tuesday market", "3/4"),
                   lambda: bread("override", "find-buyers", "--implementation", "Tuesday market", "--why", "closer", "--by", "Ana", "--apply")):
        before()
        page = pages(bread.root)
        assert not OF_CODE.search(page.split("## Specification files")[0]), page
        assert "Tuesday market" in page and "Ask ten customers" in page
    assert "- **Way in use:** **[Tuesday market]" in page and page.count("Who chose it") == 1


@pytest.mark.parametrize("where,setting", [("app/fees.py", 'package = "app"'), ("src/app/fees.py", 'package = "app"\n  package_dir = "src/app"'), ("tools/deep/fees.py", 'package = "tools"'), ("fees.py", 'code_paths = ["fees.py"]')])
def test_sync_never_says_that_what_it_did_not_read_matches(bread, where, setting):  # noqa: F811
    said = bread("specs", "sync")[1]
    assert "No code was read" in said and "match" not in said
    path = bread.root / where
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(CODE)
    if where.startswith(("app", "src")):
        (path.parent / "__init__.py").write_text("")
    said = bread("specs", "sync")[1]
    assert where in said and setting in said and "match" not in said
    toml = bread.root / "esoi.toml"
    toml.write_text(setting.replace("\n  ", "\n") + "\n" + toml.read_text())
    assert "add add-fee" in bread("specs", "sync")[1]
    assert "match the declarations in " in bread("specs", "sync")[1]


def test_an_override_says_how_to_correct_a_metric_that_counts_the_wrong_thing(bread):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    correct = 'counts the wrong thing (now “Share of people asked who buy”)'
    said = bread("override", "find-buyers", "--implementation", "Tuesday market", "--why", "it misses who was left out", "--by", "Ana", "--apply")[1]
    assert correct in said and 'purpose "WHAT TO COUNT"`' in said


@pytest.mark.parametrize("name", sorted(rating_scale.NAMED))
def test_the_reason_for_the_weights_names_no_other_weight(name):
    assert rating_scale.named_beside_no_weight(rating_scale.parse(name)) == ""


def test_a_reason_for_another_weight_is_found():
    text = rating_scale.NAMED[rating_scale.APPROACH_CHOICE_NAME]
    assert "carries half" in text and "a weight of three fifths" in rating_scale.problem(text.replace("carries half", "carries three fifths"))


@pytest.mark.parametrize("flag,way", [("--lower-is-better", "lower"), ("--higher-is-better", "higher")])
def test_which_way_is_better_can_be_said_where_the_metric_is_named(bread, flag, way):  # noqa: F811
    assert bread("new", "metric", "find-buyers", "Hours", flag, "--apply")[0] == 0
    assert f"{way} counts as better" in note(bread, "Tuesday market", "4")
    other = "more is better" if way == "lower" else "less is better"
    assert bread("new", "metric", "find-buyers", f"Hours, {other}", flag)[0] == 2
    assert bread("new", "implementation", "find-buyers", "Walk", flag)[0] == 2


def test_a_reason_that_is_needed_is_shown_as_needed():
    table = Path(commands.__file__).read_text(encoding="utf-8")
    for name in ("retire", "override", "override-finding", "accept", "away", "defer", "rollback"):
        block = re.search(rf"^{name} \|.*?(?=^\S)", table, re.M | re.S)[0]
        line = next(ln for ln in block.splitlines() if ln.strip().startswith("--why"))
        assert "needed with --apply" in line or "required=True" in line, name


def test_an_experiment_past_its_day_is_what_next_offers(bread):  # noqa: F811
    row = {c: "" for c in experiments.COLUMNS}
    top = config_module.load(bread.root / "esoi.toml")
    row.update(experiment_id="x-1", intent_id="bread", name="Two weeks of rye", research_question="Do people come back for rye?", status="running", starts_on="2026-01-01",
               reevaluate_time=(datetime.date.today() + datetime.timedelta(1)).isoformat(), held_fixed="the oven", in_scope="rye")
    file = bread.root / "esoi" / experiments.FILE
    write = lambda: file.write_text(",".join(row) + "\n" + ",".join(row.values()) + "\n")  # noqa: E731
    write()
    assert experiments.reevaluate_act(top, "bread") is None and "Two weeks of rye" not in bread("next", "bread")[1]
    row["reevaluate_time"] = datetime.date.today().isoformat()
    write()
    said = " ".join(bread("next", "bread")[1].split())
    assert "Two weeks of rye” was to be looked at again on" in said and "does it continue, change or end?" in said
    assert "overdue after that day" in " ".join(experiments.running_lines(top, "bread"))
