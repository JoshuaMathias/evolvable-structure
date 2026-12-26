"""What was decided stays decided: whichever way a decision, a choice against something or a limit was entered, `esoi find`, the README and the specifications page say it, and a choice that was
lifted or replaced is said nowhere as current."""
from __future__ import annotations

import csv
import json
from pathlib import Path

import pytest

from esoi import __main__ as cli
from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry.registry import load
from esoi.understanding.readable_specs import already_decided
from esoi.understanding.solution_consideration import knowledge

pytestmark = pytest.mark.no_finder
DECIDE = ("override", "keep-orders", "--implementation", "Paper book", "--why", "everyone can read it", "--by", "Lena", "--apply")
RULED_OUT = ("override", "keep-orders", "--ruled-out", "SQLite: it needs a computer", "--by", "Lena", "--apply")


@pytest.fixture
def shop(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(*args, code=0):
        capsys.readouterr()
        assert cli.main(list(args)) == code, capsys.readouterr()
        said = capsys.readouterr()
        return said.out + said.err
    run("init")
    run("intent", "add", "bakery", "--vision", "Neighbours buy my bread", "--apply")
    run("new", "solution", "keep-orders", "Keep the orders", "--apply")
    for way in ("Paper book", "A shared phone", "SQLite"):
        run("new", "implementation", "keep-orders", way, "--apply")
    run.root = tmp_path
    return run


def places(shop, job):
    """What each place where somebody looks first says."""
    return {"find": shop("find", job), "README.md": (shop.root / "esoi" / "README.md").read_text(), "SPECS.md": (shop.root / "esoi" / "SPECS.md").read_text()}


@pytest.mark.parametrize("entered, said", [
    ((DECIDE,), ["Paper book", "everyone can read it"]),
    ((RULED_OUT,), ["Ruled out: SQLite, because: it needs a computer"]),
    ((("override", "keep-orders", "--ruled-out", "SQLite", "--why", "it needs a computer", "--by", "Lena", "--apply"),), ["Ruled out: SQLite, because: it needs a computer"]),
    ((DECIDE[:-1] + ("--ruled-out", "SQLite: it needs a computer", "--ruled-out", "A shared phone: it was lost twice", "--apply"),),
     ["Paper book", "everyone can read it", "Ruled out: SQLite, because: it needs a computer", "Ruled out: A shared phone, because: it was lost twice"]),
    ((("retire", "keep-orders:a-shared-phone", "--why", "it was lost twice", "--by", "person", "--apply"),), ["Ruled out: A shared phone, because: it was lost twice"]),
    ((("knowledge", "add", "--solution", "keep-orders", "--claim", "Must not happen: keep orders in SQLite", "--source", "person:Lena", "--apply"),), ["Must not happen: keep orders in SQLite"])])
def test_a_decision_is_seen_wherever_somebody_looks_first_however_it_was_entered(shop, entered, said):
    for command in entered:
        shop(*command)
    for place, text in places(shop, "keep the orders in sqlite").items():
        assert all(" ".join(one.split()) in " ".join(text.split()) for one in said), (place, text)


@pytest.mark.parametrize("entered", [RULED_OUT, ("knowledge", "add", "--solution", "keep-orders", "--claim", "Must not happen: keep the orders in SQLite", "--source", "person:Lena", "--apply")])
def test_what_was_ruled_out_is_never_offered_to_be_created_or_applied(shop, entered):
    shop(*entered)
    text = shop("find", "orders in sqlite")
    assert "SQLite" in text and "esoi specs add" not in text and "esoi apply" not in text and "esoi new solution" not in text
    data = json.loads(shop("find", "orders in sqlite", "--json"))
    assert data["act"] is None and data["ruled_out"]
    assert "esoi specs add" in shop("find", "paint the front door")     # a job nobody decided about is as before


def test_an_answer_somebody_is_sure_of_is_a_decision_and_a_guess_is_none(shop):
    path = shop.root / "esoi" / "applied_solutions.csv"
    from esoi.structure.library_adoption.applied import COLUMNS
    for certainty, settled in (("Decided", True), ("Guessing", False)):
        with open(path, "w", newline="") as f:
            out = csv.DictWriter(f, COLUMNS)
            out.writeheader()
            out.writerow({"applied_id": "in-a-book", "intent_id": "bakery", "kind": "solution", "origin": "@intent:bakery/keep-orders", "application_answer": "In a book at the till", "certainty": certainty,
                          "answer_reason": "it never crashes", "by": "person"})
        config = config_module.load(shop.root)
        found = already_decided.decisions(config, load(config))
        assert ("keep-orders" in found) is settled
        shop("specs", "pages")
        shop("readmes")
        page = (shop.root / "esoi" / "README.md").read_text()
        assert ("## Already decided" in page) is settled
    assert "- **In a book at the till** ([Keep orders]" in page and "**Way in use:** None chosen yet" not in page      # somebody does it, though they aren't sure


def test_a_settled_solution_is_never_shown_as_without_a_choice(shop):
    path = shop.root / "esoi" / "applied_solutions.csv"
    path.write_text("applied_id,intent_id,kind,origin,application_answer,certainty,by\nin-a-book,bakery,solution,@intent:bakery/keep-orders,In a book at the till,Decided,person\n")
    shop("readmes")
    shop("specs", "pages")
    for page in ("README.md", "SPECS.md"):
        text = (shop.root / "esoi" / page).read_text()
        assert "In a book at the till" in text and not any(none in text for none in ("None selected", "None chosen yet", "No implementation is selected yet")), page


def test_a_choice_that_was_withdrawn_or_corrected_is_current_nowhere(shop):
    shop(*DECIDE)
    shop("override", "keep-orders", "--lift", "--why", "I never said that", "--by", "Lena", "--apply")
    assert "## Already decided" not in (shop.root / "esoi" / "README.md").read_text()
    shop("override", "keep-orders", "--implementation", "Paper book", "--why", "it is cheap", "--by", "Lena", "--apply")
    held = [r for r in csv.DictReader(open(shop.root / "esoi" / "knowledge.csv")) if r["kind"] == "override"]
    assert [r["status"] for r in held] == ["superseded", "superseded", "active"] and held[0]["status_by"] == held[1]["knowledge_id"]
    listed = [line for line in shop("knowledge", "list").splitlines() if "override" in line]
    assert sum("SUPERSEDED" in line for line in listed) == 2
    for place, text in places(shop, "keep orders").items():
        said = [line for line in text.partition("## Knowledge")[0].splitlines() if "everyone can read it" in line]
        assert "it is cheap" in text and all("Before that: " in line for line in said), place


def test_records_written_before_the_status_was_kept_read_as_replaced_too(shop):
    shop(*DECIDE)
    shop("override", "keep-orders", "--implementation", "A shared phone", "--why", "it is quicker", "--by", "Lena", "--apply")
    path = shop.root / "esoi" / "knowledge.csv"
    path.write_text(path.read_text().replace("superseded,k-bakery-2", "active,"))
    config = config_module.load(shop.root)
    assert [i["status"] for i in knowledge.all_items(config) if i["kind"] == "override"] == ["superseded", "active"]


def test_the_way_in_use_can_be_stopped_before_another_is_chosen_and_never_in_one_command_with_choosing_it(shop):
    shop(*DECIDE)
    assert "can't be ruled out" in shop(*DECIDE[:-1], "--ruled-out", "Paper book: too slow", "--apply", code=2)
    shop("override", "keep-orders", "--ruled-out", "Paper book: too slow", "--by", "Lena", "--apply")
    assert "Ruled out: Paper book, because: too slow" in (page := (shop.root / "esoi" / "README.md").read_text()) and "None chosen yet" in page
    shop("override", "keep-orders", "--implementation", "A shared phone", "--why", "quicker", "--by", "Lena", "--apply")
    assert "say why" in shop("override", "keep-orders", "--ruled-out", "Paper book", "--by", "Lena", "--apply", code=2).lower()


def test_init_and_the_install_page_offer_the_line_for_the_projects_own_instructions_and_write_none(tmp_path, capsys, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert cli.main(["init"]) == 0
    said = capsys.readouterr().out
    line = next(one.strip() for one in said.splitlines() if "read \"Already decided\"" in one)
    assert not (tmp_path / "CLAUDE.md").exists() and not (tmp_path / "AGENTS.md").exists()
    assert line in (Path(__file__).resolve().parents[3] / "docs" / "how-to" / "install-the-skill.md").read_text()


def test_the_code_view_lists_each_call_once(shop):
    (shop.root / "esoi.toml").write_text('package = "bakery"\n')
    (shop.root / "esoi" / "applied_solutions.csv").write_text("applied_id,intent_id,kind,origin,application_answer,by\nin-a-book,bakery,solution,@intent:bakery/keep-orders,In a book,person\n")
    shop("readmes")
    assert (shop.root / "esoi" / "README.md").read_text().count("keep_orders(") == 1
