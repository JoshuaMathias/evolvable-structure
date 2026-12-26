"""An answer or a setting is taken in the words it comes in, or it is said what was expected; and nobody erases or rewrites for somebody else without its being said."""
import json

import pytest

from esoi.__main__ import main
from esoi.optimization.keep_metric_record import first_words
from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry.tables import read_csv
from esoi.structure.intent_registry.template_sync.interface import bundled_stamp, template_version
from esoi.structure.structure_check.rules.intents import handle_reason
from test_noted_by_hand import bread, note  # noqa: F401  (the fixture)

WRONG = {str: 3, bool: "yes", int: "many", list: "src", dict: 7}
RIGHT = {str: "x", bool: True, int: 3, list: [], dict: {}}
SETTINGS = [(name, kind) for name, hint in config_module.HINTS.items() if name in config_module.KNOWN and (kind := config_module.get_origin(hint) or hint) in WRONG]


@pytest.mark.parametrize("name,kind", SETTINGS)
def test_every_setting_of_the_wrong_kind_is_named_with_what_is_expected(tmp_path, name, kind):
    with pytest.raises(config_module.ConfigError) as said:
        config_module.from_mapping({name: WRONG[kind]}, tmp_path, tmp_path / "esoi.toml")
    assert "esoi.toml" in str(said.value) and f"{name} is " in str(said.value) and config_module.KINDS[kind] in str(said.value)
    if name not in ("staleness_rule",):
        config_module.from_mapping({"structure_dir": "esoi", name: RIGHT[kind]}, tmp_path)


def test_what_a_table_holds_is_checked_too(tmp_path):
    with pytest.raises(config_module.ConfigError, match='rules.S13 is "off", and it has to be a table'):
        config_module.from_mapping({"rules": {"S13": "off"}}, tmp_path)
    with pytest.raises(config_module.ConfigError, match="place 2 of code_paths is 4"):
        config_module.from_mapping({"code_paths": ["src", 4]}, tmp_path)


def test_a_folder_with_nothing_in_it_is_told_how_to_start(tmp_path):
    with pytest.raises(config_module.ConfigMissing, match="Nothing is started here yet. To start:\n  esoi init"):
        config_module.load(tmp_path / "esoi.toml")


@pytest.mark.parametrize("ident,name,handle", [("farmers", "Farmers", False), ("farmers", "farmers", True), ("night-shift", "Night shift", False), ("night-shift", "night-shift", True), ("s:way-a", "way-a", True), ("farmers", "", True)])
def test_a_name_that_was_typed_is_a_name_although_its_id_is_made_from_it(ident, name, handle):
    assert bool(handle_reason(ident, name)) is handle


@pytest.mark.parametrize("said,route", [
    ("We have 46 strategic initiatives and nobody can say which ones to stop", "too-much"), ("I have too many projects", "too-much"), ("I don't know where to start", "too-much"), ("Which of these comes first?", "too-much"),
    ("So many ideas, what should I pick", "too-much"), ("help me prioritise my week", "too-much"), ("I don't know what I want", "notice-first"), ("Sleep better", ""), ("Which tyres fit my car", ""), ("Learn 12 songs by June", ""),
    ("Too salty bread", ""), ("What to cook for ten guests", "")])
def test_too_much_at_once_is_told_how_to_find_what_comes_first(said, route):
    assert (first_words.unnamed_act(said, {}) or {}).get("route", "") == route


def test_a_remark_that_answers_no_question_is_said_to_be_none(bread):  # noqa: F811
    add = lambda claim: bread("knowledge", "add", "--solution", "find-buyers", "--claim", claim, "--source", "person: me", "--apply")[1]  # noqa: E731
    said = add("Nobody may be hurt")
    assert "not as an answer" in said and "Who is it for" in said
    assert "not as an answer" not in add("Who decides: Ana")


def test_a_note_is_taken_back_by_whoever_wrote_it_or_all_owners_and_that_is_kept(bread):  # noqa: F811
    assert bread("specs", "set", "bread", "owner", "Ana;Ben", "--by", "person")[0] == 0
    log = lambda: [r["said"] for r in read_csv(next(bread.root.rglob("results.csv")))]  # noqa: E731
    note(bread, "Tuesday market", "3/4", "--higher-is-better", "--by", "River")
    for more in ([], ["--by", "Farmers"], ["--by", "Ana"]):
        code, said = bread("attest", "find-buyers", "--undo", *more)
        assert code == 2 and "River noted this" in said and log() == ["3/4"]
    code, said = bread("attest", "find-buyers", "--undo", "--by", "Ana", "--agreed-by", "Ben")
    assert code == 0 and log() == [], said
    kept = (bread.root / "esoi" / "knowledge.csv").read_text()
    assert "Ana, Ben took back what River had noted" in kept and "3/4" in kept
    note(bread, "Tuesday market", "2/4", "--higher-is-better", "--by", "River")
    assert bread("attest", "find-buyers", "--undo", "--by", "river")[0] == 0 and log() == []


def test_an_agent_changes_a_persons_words_only_with_the_name_of_whose_the_new_ones_are(bread, monkeypatch):  # noqa: F811
    vision = lambda: read_csv(bread.root / "esoi" / "intent.csv")[0]["vision_statement"]  # noqa: E731
    before = vision()
    monkeypatch.setenv("AI_AGENT", "1")
    for command in (["specs", "set", "bread", "vision_statement", "Mine"], ["specs", "write", "bread", "vision_statement", "Mine", "--apply"]):
        for by in ("person", "Claude"):
            code, said = bread(*command, "--by", by)
            assert code == 2 and vision() == before, said
    code, said = bread("specs", "set", "bread", "vision_statement", "Everybody eats", "--by", "Ana")
    assert code == 0 and vision() == "Everybody eats" and "--by NAME`" in said and "--by person" not in said
    assert bread("rollback", "bread", "--field", "vision_statement", "--why", "too wide", "--apply")[0] == 2
    assert bread("rollback", "bread", "--field", "vision_statement", "--why", "too wide", "--by", "Ana", "--apply")[0] == 0 and vision() == before
    assert bread("specs", "set", "bread", "vision_statement", "An AI's", "--by", "ai", "--replace-human")[0] == 0


GROUP = [{"about": "intent", "field": "name", "answer": "A reading group", "origin": "stated", "words": "a reading group"},
         {"about": "intent", "field": "vision_statement", "answer": "Neighbours read together", "origin": "suggested"},
         {"about": "solution", "answer": "Start a reading group", "origin": "stated", "words": "I want a reading group",
          "new": {"name": "Start a group", "purpose": "Start a group that people stay in", "application_question": "What group?"}},
         {"about": "way", "for": "Start a reading group", "answer": "Open it at the library", "origin": "stated", "words": "Open it at the library"},
         {"about": "way", "for": "Start a reading group", "answer": "Let the circle choose", "origin": "stated", "words": "let the circle choose"}]


@pytest.fixture
def circle(tmp_path, capsys):
    """A project where somebody said what they want, one thing to do and two ways to do it."""
    def run(*argv, answers=None, said="I want a reading group. Open it at the library, or let the circle choose."):
        if answers is not None:
            (tmp_path / "given.json").write_text(json.dumps({"said": said, "answers": answers}))
            argv = (*argv, "--from", str(tmp_path / "given.json"))
        code = main(["--config", str(tmp_path), *argv])
        out = capsys.readouterr()
        return code, out.out + out.err
    (tmp_path / "esoi.toml").write_text(f"records.template_version = {template_version(bundled_stamp())}\n", encoding="utf-8")
    assert run("answer", "--apply", answers=GROUP)[0] == 0
    run.held = lambda: {p.relative_to(tmp_path): p.read_text() for p in sorted(tmp_path.rglob("*.csv"))}
    return run


def test_two_ways_that_nobody_chose_between_are_said_to_be_that_and_asked(circle):
    shown = circle("answer", "--keep", "all", "--said", "all good", "--apply")[1]
    assert "Nobody has chosen a way yet. Which one: Open it at the library; Let the circle choose?" in shown and "One way to do it" in shown and "How to do it" not in shown
    assert "=RESULT" in shown and '--choose "start-a-reading-group:THE WAY YOU CHOOSE"' in shown
    assert "Nobody has chosen yet" in circle("answer", "--options", "start-a-reading-group")[1]
    chosen = circle("answer", "--choose", "start-a-reading-group:Let the circle choose", "--apply")[1]
    assert "Nobody has chosen" not in chosen and "How to do it          Let the circle choose" in chosen


def test_open_is_kept_like_every_other_level(circle):
    circle("answer", "--keep", "all", "--said", "all good", "--apply")
    level = lambda: next(text for name, text in circle.held().items() if name.name == "applied_solutions.csv")  # noqa: E731
    for said in ("Guessing", "Open", "Decided", "Open"):
        code, shown = circle("answer", "--certainty", f"A={said}", "--said", "It waits for them", "--apply")
        assert code == 0 and f": {said}" in shown and f",{said}," in level()


def test_a_field_that_is_not_known_is_refused_by_name_and_nothing_is_written(circle):
    before = circle.held()
    for wrong, name in (({"about": "problem", "field": "banana", "answer": "No time"}, "'banana'"), ({"about": "ideal", "answer": "Time", "operator": "Ana"}, "operator"),
                        ({**GROUP[2], "answer": "Another", "field": "owner"}, "'owner'"), ({**GROUP[3], "answer": "At home", "better": "higher"}, "better")):
        code, said = circle("answer", "--apply", answers=[wrong])
        assert code == 2 and name in said and "is not known" in said, said
    code, said = circle("answer", "--new", "--apply", answers=[*GROUP[:2], {"about": "intent", "field": "owner", "answer": "Ana"}])
    assert code == 2 and "'owner' is not known" in said and circle.held() == before


def test_a_second_intent_without_new_writes_nothing_before_it_is_answered_which_is_meant(circle):
    before, other = circle.held(), [{"about": "intent", "field": "name", "answer": "Better bread", "origin": "stated", "words": "better bread"},
                                    {"about": "intent", "field": "vision_statement", "answer": "Bread that people like", "origin": "suggested"}]
    code, said = circle("answer", "--apply", answers=other, said="better bread")
    assert code == 2 and "a new intent, or a new name" in said and "--new" in said and '"change": true' in said and circle.held() == before
    assert circle("answer", "--new", "--apply", answers=other, said="better bread")[0] == 0
    assert "Neighbours read together" in "".join(circle.held().values()) and "Bread that people like" in "".join(circle.held().values())
