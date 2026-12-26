"""The first minutes of a newcomer, with code and without: one question at a time, nothing called wrong that is only not written yet, and a lost file named as what it is."""
import csv
import json
import re
import shlex

import pytest

from esoi.__main__ import main
from esoi.structure.intent_registry import config, intents, lost_files
from esoi.structure.structure_check import check, to_write

CODE_WORDS = re.compile(r"\bS\d+\b|flow|retrofit|COMPONENTS|evaluation|\bcode\b|life design|specification", re.I)


@pytest.fixture
def cli(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(*argv, code=0):
        capsys.readouterr()
        found = main(list(argv))
        said = capsys.readouterr()
        assert found == code, said.out + said.err
        return said.out + said.err
    return run


def answered(said, answer):
    """The command ``esoi next`` prints, with the answer put in, as the words a person types."""
    command = next(line for line in said.splitlines() if line.startswith("  esoi ")).strip()
    return shlex.split(re.sub(r"YOUR ANSWER|SHORT NAME|HOW IT IS ONCE IT GOES WELL", answer, command))[1:]


def test_a_project_without_software_is_led_by_one_question_at_a_time(cli):
    cli("init")
    assert cli("check").splitlines()[-1].startswith("Structure check: ok")
    asked, said = [], ""
    for answer in ("my beds dry out", "Beds", "The beds dry out", "Every bed stays moist", "Water on Sunday", "Weeks the bed was moist", "Water by hand", "Lay a drip hose"):
        said = cli("next") if asked[-1:] != ["next"] else said
        assert len([line for line in said.splitlines() if line]) == 3 and not CODE_WORDS.search(said), said
        words = answered(said, answer)
        asked.append(words[0])
        said = cli(*words)
        assert cli("check").splitlines()[-1].startswith("Structure check: ok"), answer
    assert asked == ["next", "intent", "specs", "specs", "specs", "specs", "new", "new"]
    for asks, answer in (("who decides", "skip"), ("What must not happen", "a flooded bed"), ("How often can you try it", "every week")):   # before it says to go
        said = cli("next")
        assert asks in said and "go and do it" not in said and len([line for line in said.splitlines() if line]) == 3 and not CODE_WORDS.search(said), said
        cli(*answered(said, answer))
    said = cli("next")
    assert "try both in turn: Water by hand; Lay a drip hose" in said and "your choice, not advice" in said and "Look again on" in said and "a flooded bed" in said and not CODE_WORDS.search(said)
    cli(*answered(said.replace("THE-WAY-YOU-TRIED", "water-by-hand").replace("NUMBER", "3"), ""))
    said = cli("next")
    assert "Is more or less of it better (“Weeks the bed was moist”)?" in said
    cli(*answered(said, ""))
    said = cli("next")
    assert "Fewer tries so far: Lay a drip hose" in said
    cli(*answered(said.replace("NUMBER", "4"), ""))
    said = cli("next")
    assert "go and do it" in said and "Who or what has the problem" not in said    # the details wait for --all
    said = cli("next", "--all")
    assert "Who or what has the problem" in said and "To bring in a document you already have" in said


def test_a_person_finds_the_intent_that_exists_and_each_intent_its_name(cli):
    cli("init")
    assert "top of mind" in cli("next", "--person", "me")
    cli("intent", "add", "Beds", "--vision", "Beds stay moist", "--apply")
    assert "What gets in the way" in cli("next", "--person", "you")
    assert "known: beds" in cli("flow", "new", "my-intent", code=2)


def test_the_entry_question_comes_with_an_installed_package(monkeypatch):
    from types import SimpleNamespace
    from esoi.optimization.keep_metric_record import next_milestone
    monkeypatch.setattr(config, "load", lambda *a, **k: (_ for _ in ()).throw(config.ConfigError("no esoi.toml")))
    empty = SimpleNamespace(solutions=[], implementations=[], every_solution=lambda: [])
    assert next_milestone.entry_act(empty)["question"] == "What's top of mind right now?"


def test_a_draft_passes_and_a_mistake_or_the_strict_way_fails(cli, tmp_path):
    cli("init", ".", "--example", "--package", "trial")
    said = cli("check")
    assert "To write:" in said and "What is trial for?" in said and "S8" not in said
    assert "to write" not in cli("check", "--strict", code=1)
    data = json.loads(cli("check", "--json"))
    assert data["ok"] and data["to_write"] and not data["problems"]
    cli("specs", "set", "greet-a-person", "description", "Another text", "--by", "person")
    assert cli("check").splitlines()[-1].startswith("Structure check: ok")                       # a page to write again is no mistake while the draft is open
    toml = tmp_path / "esoi.toml"
    toml.write_text(toml.read_text().replace("records.template_version", "records.complete = true\nrecords.template_version"))
    assert "FAIL" in cli("check", code=1)
    toml.write_text(toml.read_text().replace("records.complete = true\n", ""))
    path = tmp_path / "esoi/metrics.csv"
    path.write_text(path.read_text().replace(",greet-a-person,", ",greet-a-persn,"))
    assert "greet-a-persn" in cli("check", code=1)


@pytest.mark.parametrize("line, waits", [("S26 R3 a: has no metric", True), ("S26 R3 a: metric_ids names 'x', which is not a specification", False), ("S26 R1 solutions.csv a: id appears more than once", False),
                                         ("S26 R3 a: addresses no problem of its own intent b (it may also)", False), ("S28 a/intent.csv: holds 2 rows; an intent has exactly one specification", False)])
def test_only_what_is_not_written_waits(line, waits):
    assert to_write.divided([line], False)[1] == ([line] if waits else [])


def test_the_owner_of_no_life_design_is_not_asked_for_one(cli, tmp_path):
    cli("init", ".", "--example", "--package", "trial")
    assert "life design" not in cli("check", "--findings") + cli("next", "--all")
    toml = tmp_path / "esoi.toml"
    toml.write_text(toml.read_text() + "\n[rules.S28]\nlife_design = true\n")
    assert "life design" in cli("check", "--findings")
    assert "so the )" not in cli("next", "--all")


@pytest.mark.parametrize("software", [True, False])
def test_every_type_of_specs_add_leaves_nothing_wrong(cli, tmp_path, software):
    cli("init", *([".", "--example", "--package", "trial"] if software else []))
    if not software:
        cli("intent", "add", "Trial", "--vision", "It works", "--apply")
    long = "Every person who comes by is greeted by the name they use for themselves, whatever the hour is and whoever is at the door that day, always"
    for kind, extra in (("problem", ()), ("ideal", ()), ("solution", ()), ("metric", ("--solution", "greet-at-the-door"))):
        text = "Greet at the door" if kind == "solution" else long
        cli("specs", "add", "trial", kind, text, *extra, "--apply")
        assert cli("check", "--findings").splitlines()[-1].startswith("Structure check: ok"), kind
        with (tmp_path / f"esoi/{kind}s.csv").open() as handle:
            row = list(csv.DictReader(handle))[-1]
        assert text in row.values() and all(row[c] for c in row["human_written_fields"].split(";"))    # the whole text is kept, and only real, filled columns are listed


@pytest.mark.parametrize("empty", [True, False])
def test_a_lost_file_is_named_first_and_sync_does_not_write_over_it(cli, tmp_path, empty):
    cli("init", ".", "--example", "--package", "trial")
    path = tmp_path / "esoi/solutions.csv"
    held = path.read_text()
    path.write_text("") if empty else path.rename(tmp_path / "kept.csv")
    said = cli("check", code=1).splitlines()
    assert "esoi/solutions.csv: the file is" in said[0] and "git restore esoi/solutions.csv" in said[0] and said[1].startswith("Held back:") and len(said) == 3
    assert "git restore esoi/solutions.csv" in cli("next")
    assert "Nothing is written" in cli("specs", "sync", code=2) and lost_files.lost(config.load(tmp_path))
    path.write_text(held)
    assert cli("check").splitlines()[-1].startswith("Structure check: ok")
    path.rename(tmp_path / "kept-again.csv")
    assert "add greet-a-person" in cli("specs", "sync", "--start-over") and path.is_file()


def test_a_lost_file_is_not_seen_where_nothing_was_lost(cfg):
    assert lost_files.lost(cfg) == [] and check.check(cfg) == [] and "known: demo" in intents.unknown(cfg, "x")


def test_what_a_person_said_first_is_saved_and_taken_up_again(cli, tmp_path):
    cli("init")
    assert "Your words are saved in esoi/interactions/anonymous.json" in cli("next", "--prompt", "my flat is full of half done stuff")
    said = cli("next")
    assert said.startswith('You said: "my flat is full of half done stuff". Next: Say how it is once it goes well [Intent: Vision Statement]') and "top of mind" not in said
    cli("next", "--prompt", "my flat is full of things that I began and never finished")
    assert "Next: Give it a short name [Intent: Name]" in cli("next")      # too long to be the name too
    cli("next", "--prompt", "my flat is full of half done stuff")
    cli("next", "--person", "me", "--prompt", "a shelf")
    assert 'You said: "a shelf"' in cli("next", "--person", "me") and "half done" in cli("next")   # each person's own words
    cli("intent", "add", "Flat", "--vision", "Every started thing is finished", "--apply")
    assert "What gets in the way" in cli("next") and "You said" not in cli("next")
    cli("next", "--prompt", "the bike squeaks")
    said = cli("next")
    assert said.startswith("What gets in the way") and 'Also open: you said: "the bike squeaks"' in said


def test_words_that_can_not_be_saved_are_said_to_be_lost(cli, tmp_path):
    assert "Your words are not saved" in cli("next", "--prompt", "my flat", code=2)   # no project here yet
    cli("init")
    (tmp_path / "esoi" / "interactions").write_text("in the way", encoding="utf-8")
    said = cli("next", "--prompt", "my flat")
    assert 'You said: "my flat"' in said and "Your words are not saved" in said and "keep them yourself" in said


def test_among_several_intents_what_the_others_wait_on_is_asked_before_anything_is_written(cli):
    cli("init")
    for name in ("Framework", "Product", "Company"):
        cli("intent", "add", name, "--vision", f"{name} is there", "--apply")
    said = cli("next")
    assert "others wait on" in said and "company (Company)" in said and "What gets in the way" not in said
    words = [w.replace("ID", "company") if w == "ID" else w for w in answered(said, "the other two are paid from it")]
    cli(*words)
    said = cli("next")
    assert said.startswith("Company comes first, because the others wait on it: the other two are paid from it. After it: Framework, Product.")
    assert "What gets in the way" in said and "specs add company problem" in said   # and it goes on with that one
    assert "What gets in the way" in cli("next", "product")   # another can be begun anyway


def test_when_none_waits_what_gets_worse_is_asked_and_with_neither_nothing_is_made_up(cli):
    cli("init")
    for name in ("Framework", "Product"):
        cli("intent", "add", name, "--vision", f"{name} is there", *(["--peer"] if name == "Product" else []), "--apply")
    cli("knowledge", "add", "--intent", "product", "--claim", "The others wait on it: none", "--source", "person: me", "--apply")
    assert "gets worse if it is late" in cli("next")
    cli("knowledge", "add", "--intent", "product", "--claim", "It gets worse if late: the fair is in May", "--source", "person: me", "--apply")
    assert cli("next").startswith("Product comes first, because it gets worse if it is late: the fair is in May.")
    cli("knowledge", "add", "--intent", "product", "--claim", "It gets worse if late: none", "--source", "person: me", "--apply")
    said = cli("next")
    assert "Which of these is this about" in said and "comes first" not in said


def test_a_further_intent_can_be_an_equal_and_is_never_placed_below_another_silently(cli):
    cli("init")
    cli("intent", "add", "Farmers", "--vision", "Fields are watered", "--owner", "Ana", "--apply")
    said = cli("intent", "add", "Boats", "--vision", "Boats run", "--owner", "Bo", "--apply")
    assert "placed below farmers" in said and "the owner of farmers decides (Ana)" in said and "esoi place boats --solution none" in said
    said = cli("intent", "add", "Fishers", "--vision", "Salmon return", "--owner", "Finn;River", "--peer", "--apply")
    assert "an equal of the others, with no parent" in said and "placed below" not in said
    assert "no parent, so nobody above it decides" in cli("place", "fishers", "--show") and "farmers" not in cli("place", "fishers", "--show")
    assert "its owners to say" in cli("place", "boats", "--solution", "none", "--by", "Ana", "--apply", code=2)
    cli("place", "boats", "--solution", "none", "--by", "Bo", "--apply")
    assert all(i.is_top and not i.row["implements"] for i in intents.discover(config.load(".")))
    assert "Structure check: ok" in cli("check")
    cli("check", "--write-docs")
    cli("intent", "add", "Extra", "--vision", "x", "--peer", "--under", "esoi/boats", "--apply", code=2)


def test_a_solution_carried_out_by_an_intent_shows_its_latest_result_or_that_there_is_none(cli, tmp_path):
    cli("init")
    cli("intent", "add", "Bakery", "--vision", "Neighbours buy my bread", "--apply")
    cli("specs", "add", "bakery", "solution", "Find buyers", "--apply")
    cli("admit", "find-buyers", "Market", "--why", "near")
    cli("intent", "add", "Market days", "--vision", "Every stall day is easy", "--implements", "find-buyers", "--apply")
    cli("check", "--write-docs")
    page = (tmp_path / "esoi" / "README.md").read_text(encoding="utf-8")
    assert "**Latest result:** not measured yet" in page
    cli("specs", "add", "bakery", "metric", "Loaves sold", "--solution", "find-buyers", "--apply")
    cli("attest", "find-buyers", "market", "--result", "12", "--higher-is-better")
    cli("check", "--write-docs")
    page = (tmp_path / "esoi" / "README.md").read_text(encoding="utf-8")
    assert "**Latest result:** noted by hand" in page and "12" in page.split("**Latest result:**")[1].splitlines()[0]
