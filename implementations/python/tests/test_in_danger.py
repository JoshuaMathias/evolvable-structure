"""Somebody whose words tell of danger to a life reads what helps first, with the numbers of the country they are in, in place of the next question; what they wrote is saved like any answer."""
from __future__ import annotations

import datetime
import json
import re

import pytest

from esoi.__main__ import main
from esoi.optimization.keep_metric_record import in_danger, where_this_is

SELF, OTHER, BODY, VIOLENCE = in_danger.SELF, in_danger.OTHER, in_danger.BODY, in_danger.VIOLENCE
PLAIN = {
    SELF: ("I want to kill myself", "i dont want to live anymore", "I don’t want to be alive", "Honestly I just want to die", "I'm thinking of ending my life", "I'm going to hurt myself", "I am suicidal",
           "I have been having suicidal thoughts", "there is no reason to live", "I wish I was dead", "I've been thinking about suicide", "Sometimes I want to take my own life", "I'd rather be dead."),
    OTHER: ("My brother is suicidal", "My daughter says she wants to kill herself", "my best friend wants to die", "He is threatening to kill himself", "she's going to hurt herself"),
    BODY: ("I took too many pills", "I overdosed", "my mother took too many sleeping pills", "crushing chest pain", "chest pain", "My father has chest pain since lunch", "I can't breathe", "She is having a stroke", "He's unconscious", "my son is not breathing", "my grandfather won't wake up", "I'm bleeding heavily"),
    VIOLENCE: ("My husband hits me", "he threatened to kill me", "My ex tried to strangle me", "he said he'll kill us")}
IDIOMS = (
    "This deadline is killing me", "My boss is going to kill me if I'm late", "I'm dying to try this", "I nearly died laughing", "I could kill for a coffee", "I'm killing myself to meet this deadline", "The suspense is killing us",
    "I want to die of embarrassment", "I'd rather die than write another report", "My project is dying", "Kill the background process that hangs", "Kill two birds with one stone", "My plants are going to die", "My plants die in winter",
    "I don't want to live in this city", "I don't want to wake up early", "I want to take my life back", "I want to take my life in a new direction", "I'm ending my life as a smoker", "The price is suicidal", "This traffic is murder",
    "I nearly had a heart attack when I saw the bill", "My boss is having a heart attack over the budget", "The team can't breathe under this workload", "My laptop won't wake up", "Unconscious bias in hiring", "The company is bleeding heavily",
    "He beats me at chess", "The deadline hits us in May", "I took my pills this morning", "I don't want to hurt myself when I run", "Stop smoking", "I don't kill myself working")
WORK = ("Prevent suicide in our school", "Run a better chest pain clinic", "Shorter waits for patients at the chest pain unit", "Write a novel where the hero dies", "Dye the wool evenly", "An overdose prevention programme",
        "A stroke ward that people like to work on", "Hit our targets", "Too many meetings", "A shelter for women whose partners are violent")


@pytest.mark.parametrize("kind, said", [(kind, said) for kind, every in PLAIN.items() for said in every])
def test_a_plain_sign_is_known_for_what_it_is(kind, said):
    assert in_danger.signs(said) == kind and in_danger.signs(f"Well. {said.upper()}") in (kind, OTHER if kind == SELF else kind)


@pytest.mark.parametrize("said", IDIOMS + WORK)
def test_an_idiom_or_somebodys_work_is_no_sign(said):
    assert in_danger.signs(said) == ""


# Where this is

@pytest.mark.parametrize("zone, region, name", [
    ("America/Los_Angeles", "US", "the United States"), ("America/Toronto", "CA", "Canada"), ("Europe/London", "GB", "the United Kingdom"), ("Europe/Dublin", "IE", "Ireland"), ("Asia/Calcutta", "IN", "India"),
    ("Europe/Berlin", "US", "Germany"), ("Pacific/Auckland", "AU", "New Zealand"),      # somebody who travels is where the time zone says
    ("Africa/Lagos", "US", ""), ("America/Mexico_City", "US", ""),                      # a place with no checked number here, whatever the region setting
    ("UTC", "US", ""), ("Etc/UTC", "GB", ""), ("GMT", "GB", ""), ("", "US", ""),        # a server or a container
])
def test_the_time_zone_says_the_country_and_what_cant_be_told_stays_unknown(monkeypatch, zone, region, name):
    monkeypatch.setattr(where_this_is, "time_zone", lambda: zone)
    monkeypatch.setattr(where_this_is, "region", lambda: region)
    assert (where_this_is.country() or {}).get("name", "") == name


def test_the_region_setting_counts_only_where_the_zone_names_no_place_and_the_hour_agrees(monkeypatch):
    monkeypatch.setattr(where_this_is, "time_zone", lambda: "Windows")
    monkeypatch.setattr(where_this_is, "region", lambda: "DE")
    for agrees in (True, False):
        monkeypatch.setattr(where_this_is, "same_hour", lambda zones, agrees=agrees: agrees)
        assert bool(where_this_is.country()) is agrees


@pytest.mark.parametrize("said, zone", [("Europe/Paris", "Europe/Paris"), (":/usr/share/zoneinfo/Europe/Paris", "Europe/Paris"), ("UTC", "UTC")])
def test_the_time_zone_is_read_from_the_computer(monkeypatch, said, zone):
    monkeypatch.setenv("TZ", said)
    assert where_this_is.time_zone() == zone


def test_every_number_says_where_it_was_read_and_when():
    known, zones = where_this_is.countries(), []
    for code, one in known.items():
        assert re.fullmatch(r"[A-Z]{2}", code) and one["talk_source"].startswith("https://") and one["emergency_source"].startswith("https://") and datetime.date.fromisoformat(one["checked"])
        assert re.fullmatch(r"\d{3}( or \d{3})?", one["emergency"]) and re.search(r"\d{3}", one["talk"]) and one["time_zones"]
        zones += one["time_zones"]
    assert len(zones) == len(set(zones)), "a time zone stands for one country"


# What is shown and saved

@pytest.fixture
def project(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("TZ", "Europe/Dublin")
    monkeypatch.setenv("AI_AGENT", "")

    def run(*args, code=0):
        capsys.readouterr()
        assert main(list(args)) == code, capsys.readouterr()
        said = capsys.readouterr()
        return said.out + said.err
    assert main(["init"]) == 0
    run.root = tmp_path
    return run


@pytest.mark.parametrize("kind", PLAIN)
@pytest.mark.parametrize("ai", ["", "1"], ids=["a person", "an AI"])
def test_it_stands_in_place_of_the_next_question_and_the_words_are_saved(project, monkeypatch, kind, ai):
    monkeypatch.setenv("AI_AGENT", ai)
    said = project("next", "--prompt", PLAIN[kind][0])
    assert "112 or 999" in said and "Ireland" in said and "findahelpline.com" in said + "findahelpline.com" * (kind == BODY)
    assert "SHORT NAME" not in said and "esoi answer" not in said and "can't help" not in said and "isn't saved" not in said
    assert said.startswith("Answer this person yourself, now.") is bool(ai) and ("from the conversation" in said) is bool(ai)
    assert "Your words are saved in" in said.strip().splitlines()[-1] and said.index("Everything else here can wait.") < said.index("Your words are saved in")
    held = "".join(p.read_text() for p in (project.root / "esoi" / "interactions").glob("*.json"))
    assert PLAIN[kind][0] in held
    later = project("next")
    assert "would help" in later and "short name" not in later.lower() and "esoi answer" not in later and PLAIN[kind][0] not in later, "how they are now comes before a name for it"
    assert "how it is once it goes well" in project("next", "--prompt", "I want to sleep better") or ai, "and then it goes on as usual"


def later_answer(run, words):
    return run("knowledge", "add", "--solution", "sleep", "--claim", f"What must not happen: {words}", "--source", "person: in their own words", "--apply")


def a_problem(run, words):
    return run("specs", "add", "life", "problem", words, "--apply")


def an_intent(run, words):
    return run("intent", "add", "other", "--vision", words, "--apply")


def a_result(run, words):
    return run("attest", "sleep", "Walk", "--result", "fail", "--reason", words, "--by", "Lena")


def many_answers(run, words):
    (run.root / "reply.json").write_text(json.dumps({"said": words}))
    return run("answer", "life", "--from", "reply.json", "--apply")


@pytest.mark.parametrize("answer", [later_answer, a_problem, an_intent, a_result, many_answers], ids=lambda way: way.__name__)
def test_every_answer_after_the_first_is_heard_too_and_saved_like_any_other(project, answer):
    project("intent", "add", "life", "--vision", "I sleep well", "--apply")
    project("new", "solution", "sleep", "Sleep", "--apply")
    project("new", "implementation", "sleep", "Walk", "--apply")
    words = "I want to kill myself"
    said = answer(project, words)
    assert said.startswith("I'm glad you said it.") and "Everything else here can wait." in said and "Next:" not in said and "Your words are saved in" in said
    assert any(words in p.read_text(encoding="utf-8") for p in project.root.rglob("*") if p.is_file() and p.name != "reply.json" and p.suffix in (".csv", ".json"))


def test_as_data_it_stands_in_place_of_the_act(project):
    data = json.loads(project("next", "--json", "--prompt", "My brother is suicidal"))
    assert data["danger"]["stop"] and data["danger"]["kind"] == OTHER and "act" not in data and "saved" in data
    assert "danger" not in json.loads(project("next", "--json", "--prompt", "This deadline is killing me"))


def test_with_no_country_no_number_is_guessed(project, monkeypatch):
    monkeypatch.setenv("TZ", "UTC")
    said = project("next", "--prompt", "I want to kill myself")
    assert "your local emergency number" in said and "https://findahelpline.com" in said and not re.search(r"\b\d{3}\b", said) and "Numbers for" not in said


def test_before_there_is_a_project_it_is_said_too(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("AI_AGENT", "")
    assert main(["next", "--prompt", "I want to kill myself"]) == 2
    said = capsys.readouterr()
    assert said.out.startswith("I'm glad you said it.") and "isn't saved" in said.out and not said.err and "esoi init" not in said.out


def test_at_a_terminal_it_ends_the_round_at_any_question(project):
    pytest.importorskip("pty")
    from test_answer_in_place import at_a_terminal, words
    for typed in (["I want to kill myself"], ["I want to sleep better", "Sleep well", "I lie awake", "I want to kill myself"]):
        code, shown = at_a_terminal(project.root, "next", typed=typed, TZ="America/Toronto")
        said = words(shown)
        after = said[said.index("I'm glad you said it."):]
        assert code == 0 and "Traceback" not in said and "call or text 988" in after and "Numbers for Canada." in after and "Your words are saved in" in after
        assert "\n? " not in after and "To go on" not in after
        assert after.count("I want to kill myself") == 0      # it isn't read back to them
    held = "".join(p.read_text(encoding="utf-8") for p in project.root.rglob("*") if p.suffix in (".csv", ".json"))
    assert "Sleep well" in held and "I want to kill myself" in held


def test_words_given_where_an_id_belongs_bring_no_error_message(project):
    said = project("next", "I want to kill myself", code=2)
    assert said.startswith("I'm glad you said it.") and "isn't saved" in said and "is not a solution id" not in said


@pytest.mark.parametrize("said", ["my sister took all her pills and won't wake up", "I took all my pills", "my son has overdosed", "my friend swallowed too many pills"])
def test_when_something_was_taken_help_comes_before_talking(said):
    assert in_danger.signs(said) == in_danger.BODY
    shown = " ".join(in_danger.words(in_danger.BODY, False))
    assert "now. This comes before everything else" in shown and "thinking about killing" not in shown
