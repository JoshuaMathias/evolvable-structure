"""What applies to a change, and one result from it, with no model."""
import json
import subprocess

import pytest

from esoi.optimization.provide_measuring_solutions.measuring.change_quality import interface as quality
from esoi.understanding.spec_search import change_selection as selection, standards_check

TABLE = "| Concern | Solution id | Applies when |\n|---|---|---|\n| Words | `plain-words` | always |\n| Buttons | `one-button`, `gone` | `Button`, `onPress` |\n| Nothing | `never-asked` | never |\n"


@pytest.fixture
def repo(tmp_path):
    files = {
        "esoi.toml": "", "esoi/intent.csv": "intent_id,name\nshop,Shop\n",
        "esoi/solutions.csv": "solution_id,name,purpose,approach,out_of_scope,usage_notes\nsell,Sell,Sell a thing.,Show it.,Prices.,\nplain-words,Plain words,p,Write plainly.,,Review question: is it plain? More.\n"
                              "one-button,One button,p,Lead with one button.,,\nnever-asked,Never,p,Never.,,\n" + "".join(f"s{n},S{n},p,a,,\n" for n in range(6)),
        "esoi/implementations.csv": "implementation_id,solution_id,name,artifacts\nsell:page,sell,Page,src/Shop.tsx::Shop; src/cards\n",
        "esoi/components.csv": "component_id,name,layer,path,role,solutions\nall,All,core,src/**,everything,s0;s1;s2;s3;s4;s5\none,One,core,src/one/*,one,s1\n",
        "docs/standards/screens.md": f"# Screens\n\n**Tags:** screen\n**Paths:** src/**/*.tsx\n**Rule:** Hold what is routed here.\n\n{TABLE}",
        "docs/standards/tags.csv": "tag,mitigates,meaning,keywords,measuring_solution_ids\nscreen,p,Risk of a,screen,measure-screen-quality\n",
        "src/Shop.tsx": "<Button />\n"}
    for name, text in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    for args in (["init", "-q"], ["add", "."], ["-c", "user.name=a", "-c", "user.email=a@example.com", "commit", "-qm", "a"]):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)
    return tmp_path


def test_the_closest_record_names_the_owner_and_a_wide_component_names_nobody(repo):
    held = selection.records(repo)
    assert selection.owning(held, "src/Shop.tsx")[0] == ["sell"] and selection.owning(held, "src/cards/a/Card.tsx")[0] == ["sell"]
    assert selection.owning(held, "src/one/a.ts") == (["s1"], "component one")
    assert selection.owning(held, "src/other.ts") == ([], "only the area all covers it") and selection.owning(held, "lib/x.ts")[0] == []


def test_a_rule_is_routed_by_the_lines_written(repo):
    (repo / "src/Shop.tsx").write_text("<Button />\n<Text />\n")
    assert [r.id for r in selection.select(repo, ["src/Shop.tsx"]).rules] == ["plain-words"]            # the button was there before
    (repo / "src/Shop.tsx").write_text("<Button />\n<Button big />\n")
    found = selection.select(repo, ["src/Shop.tsx"])
    assert [(r.id, r.because) for r in found.rules] == [("plain-words", "always"), ("one-button", "it has Button")] and found.measures == ("measure-screen-quality",)
    assert found.rules[0].question == "is it plain?" and "Sell a thing." in found.brief() and "Lead with one button." in found.brief()
    assert found.key() != selection.select(repo, ["src/other.tsx"]).key()


def test_the_hook_lists_the_routed_rules(repo):
    (repo / "src/Shop.tsx").write_text("<Button />\n<Button big />\n")
    subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
    assert "one-button: Lead with one button." in standards_check.advisory(repo) and "never-asked" not in standards_check.advisory(repo)


def test_a_measure_not_made_is_owed_and_a_broken_rule_is_advice_unless_it_decides(repo):
    chosen = selection.select(repo, ["src/New.tsx"], lambda _: "<Button />")
    broken = [quality.Reading("one-button", quality.BROKEN, "two")]
    unmade = quality.together(chosen, broken, {})                                   # a screen rating is tracked: said, never owed or refused
    assert unmade.passed and unmade.owed == () and unmade.advice[0].rule == "measure-screen-quality"
    advised = quality.together(chosen, broken, {"measure-screen-quality": True})
    assert advised.passed and advised.advice == tuple(broken)
    assert quality.together(chosen, broken, {"measure-screen-quality": True}, ["one-button"]).refused_by == ("one-button",)
    refused = quality.together(chosen, [], {"measure-screen-quality": False})
    assert refused.passed and refused.advice[0].rule == "measure-screen-quality"


def test_a_rule_the_reply_leaves_out_is_never_taken_to_hold(repo):
    rules = selection.select(repo, ["src/New.tsx"], lambda _: "<Button />").rules
    with pytest.raises(ValueError):
        quality.read(json.dumps({"plain-words": {"result": "holds", "where": ""}}), rules)
    with pytest.raises(ValueError):
        quality.read(json.dumps({r.id: {"result": "maybe"} for r in rules}), rules)


def test_a_rule_reaches_every_file_of_a_solution_that_shares_its_tag(repo):
    (repo / "docs/standards/people.md").write_text("# People\n\n**Tags:** writes-to-people\n**Paths:** nowhere/*\n**Rule:** Show the message before it is sent.\n")
    assert "people" not in [r.id for r in selection.select(repo, ["src/cards/new.py"]).rules]
    table = repo / "esoi/solutions.csv"
    table.write_text(table.read_text().replace("usage_notes\n", "usage_notes,tags\n", 1).replace("Prices.,\n", "Prices.,,writes-to-people;idle\n", 1))
    found = {r.id: r.because for r in selection.select(repo, ["src/cards/new.py", "src/Shop.tsx"]).rules}
    assert found["people"] == "the tag writes-to-people: its specification says so"
    assert "people" not in [r.id for r in selection.select(repo, ["src/other.py"]).rules]


def test_a_tag_that_changes_nothing_is_named(repo):
    from esoi.understanding.risk_tags import report
    rows = [{"tags": "screen;idle"}, {"tags": '[{"tag": "asks-outside", "risk_ids": []}]'}]
    assert report.without_effect(repo, rows) == ["asks-outside", "idle"]
    with (repo / "docs/standards/tags.csv").open("a") as table:
        table.write("asks-outside,p,Risk of b,web,measure-b\n")
    assert report.without_effect(repo, rows) == ["idle"]
