"""Many answers taken at once from what somebody said: where each comes from, what is asked, what is never asked again, and how it goes on to somebody doing it."""
import dataclasses
import csv
import io
import json
import re
from pathlib import Path

import pytest

from esoi.__main__ import main
from esoi.structure.library_adoption import screen
from esoi.structure.library_adoption import take_answers as taking
from esoi.structure.library_adoption.take_answers import Answer, Held

def says(screen_text, label):
    """What stands behind a label of a screen, for each line that has it."""
    return [" ".join(line.split()).removeprefix(label).strip() for line in screen_text.splitlines() if " ".join(line.split()).startswith(label)]


SAID = "I'm wiped after work, mostly because I'm on my phone till 1. I'd love to be asleep by 11 on work nights, and maybe walk a bit before I get home."
BEDTIME = {"name": "Keep a set bedtime", "purpose": "Ensures a person sleeps enough on the nights that matter.", "application_question": "When do you want to be asleep, on what nights, and what helps you stop in time?",
           "parameters": "asleep_by (when to be asleep)\nnights (the nights it holds)\nwind_down (what ends the evening in time)", "inputs": "tonight (whether anything makes tonight different)"}
LINE = {"about": "solution", "answer": "Asleep by 11 on work nights", "origin": "stated", "certainty": "Leaning", "words": "I'd love to be asleep by 11 on work nights", "new": BEDTIME,
        "values": {"asleep_by": "11 pm", "nights": "work nights", "wind_down": {"answer": "phone away at 10:30 pm", "origin": "implied", "words": "I'm on my phone till 1"}}}
FIRST = [{"about": "intent", "field": "name", "answer": "Energy after work"}, {"about": "intent", "field": "vision_statement", "answer": "I come home with energy left", "words": "I'm wiped after work"},
         {"about": "problem", "answer": "I'm on my phone till 1", "origin": "stated", "words": "I'm on my phone till 1"}, LINE,
         {"about": "measure", "for": "Asleep by 11 on work nights", "answer": "Nights asleep by the set time"}, {"about": "way", "for": "Asleep by 11 on work nights", "answer": "Charge the phone in the kitchen"}]


def test_where_an_answer_comes_from_is_checked_against_what_was_said():
    read = lambda **one: taking.read([{"about": "problem", "answer": "x", **one}], [SAID])      # noqa: E731
    assert read()[0][0].origin == "suggested" and read(words="on my phone till 1")[0][0].origin == "implied" and not read(words="I’m wiped ... phone till 1")[1]
    assert not read(origin="suggested", words="wiped")[1]      # a suggestion may quote what prompted it
    assert "not in what they said" in read(words="I never sleep")[1][0] and "give the words" in read(origin="stated")[1][0]
    assert "leave certainty out" in read(words="wiped", certainty="Leaning")[1][0] and "not a level" in " ".join(read(origin="stated", words="wiped", certainty="quite")[1])
    assert not read(answer="", origin="stated", words="maybe", certainty="Open")[1] and "no answer" in read(answer="")[1][0]


def test_an_earlier_answer_is_replaced_only_when_they_mean_it():
    held = {("a", "f"): Held("11 pm", True, "by 11"), ("b", ""): Held("a draft", False)}
    midnight = Answer("a", "f", "midnight", "stated", "midnight")
    assert taking.sort([midnight], held).differs and not taking.sort([midnight], held).keep
    assert taking.sort([midnight], held, [("a", "f")]).keep and taking.sort([Answer("a", "f", "midnight", "stated", "midnight", change=True)], held).keep
    assert taking.sort([Answer("a", "f", "midnight")], held).differs and taking.sort([Answer("b", "", "mine", "stated", "mine"), Answer("a", "f", "11 PM.")], held).keep


@pytest.fixture
def say(tmp_path, monkeypatch, capsys):
    main(["init", str(tmp_path)])
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("AI_AGENT", "test")
    capsys.readouterr()

    def run(*args, given=None, person=""):
        if given is not None:
            (tmp_path / "given.json").write_text(json.dumps(given))
            args = (*args, "--from", "given.json", "--apply", *(["--person", person] if person else []))
        code = main(list(args))
        out = capsys.readouterr()
        return code, out.out + out.err
    run.folder = tmp_path

    def held(waiting=False, *args):
        """What is understood, by the exact field it fills: ``{(line, type, field, part): item}``; with ``waiting`` only what the owner has still to see."""
        found = json.loads(run("answer", *args, "--json")[1])
        return {(i["applied_as"], i["field"]["type"], i["field"]["field"], i["field"]["part"]): i for i in found["understood"] if not (waiting and i.get("seen", True))}
    run.held = held
    return run


def test_from_one_rambling_answer_to_somebody_doing_it_in_five_steps(say):
    said = say("next", "--prompt", SAID)[1]      # 1. what is on their mind
    assert "esoi answer --from FILE --apply" in said and "SHORT NAME" not in said
    code, shown = say("answer", given={"answers": FIRST})      # 2. everything it says or implies, at once
    assert code == 0 and "For the intent's owner" in shown
    held, ident = say.held(), "asleep-by-11-on-work-nights"
    wind, way, problem = held[(ident, "Application", "Arguments", "wind_down")], held[(ident, "Implementation", "Description", "")], held[("", "Problem", "Description", "")]
    assert (wind["value"], wind["origin"], wind["words"], wind["seen"]) == ("phone away at 10:30 pm", "implied", "I'm on my phone till 1", False) and way["origin"] == "suggested" and problem["seen"]
    assert held[(ident, "Application", "Arguments", "asleep_by")]["value"] == "11 pm"      # what the line says already is only in the data
    code, handed = say("answer", given={"said": "yes", "keep": "all"})      # 3. and 4. one reply, taken apart
    assert code == 0 and says(handed, "What to do") == ["Asleep by 11 on work nights [Application: Answer]"] and says(handed, "Who does it")[0].startswith("Anyone") and "Whether anything makes tonight different" in handed and "Charge the phone in the kitchen" in handed      # 5. the use
    human = (say.folder / "esoi" / "problems.csv").read_text()
    assert "human_written_fields" in human and "name;description" in human      # their own words are marked as theirs, and a reworded text is not
    assert "vision_statement" not in (say.folder / "esoi" / "intent.csv").read_text().split("\n")[1]


def test_nothing_is_asked_twice_and_a_contradiction_is_shown_with_both(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    ident = "asleep-by-11-on-work-nights"
    later = {"about": ident, "field": "asleep_by", "answer": "midnight", "origin": "stated", "words": "midnight is more like it"}
    shown = say("answer", given={"said": "fine, but midnight is more like it", "keep": "all", "answers": [later]})[1]
    assert says(shown, "Before:") == ["11 pm"] and says(shown, "Now:") == ["Midnight"] and "YOU SAID TWO DIFFERENT THINGS" in shown and "I'd love to be asleep by 11" in shown and not say.held(True)
    assert "11 pm" in (say.folder / "esoi" / "applied_solutions.csv").read_text()
    settled = say("answer", given={"said": "midnight", "answers": [{**later, "words": "midnight"}]})[1]
    assert "TO DO NOW" in settled and says(settled, "Asleep by")[0].startswith("Midnight")


def test_what_did_not_work_is_looked_at_and_a_change_is_the_owners(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    say("answer", "--keep", "all", "--said", "yes", "--apply")
    ident = "asleep-by-11-on-work-nights"
    looked = say("answer", "--went", f"{ident}=fail", "--said", "fell asleep on the sofa", "--apply")[1]
    assert says(looked, "What happened")[0].startswith('"fell asleep on the sofa"') and says(looked, "Another value for wind down?") == ["Now: Phone away at 10:30 pm [Application: Arguments, wind down]"]
    assert "noted" not in looked and "charge" in (say.folder / "esoi" / "implementations.csv").read_text().lower()
    asked = say("answer", given={"answers": [{"about": "knowledge", "for": ident, "answer": "The sofa keeps me up", "words": "fell asleep on the sofa"}, {"about": ident, "field": "wind_down", "answer": "in bed at 10:30 pm"}]})[1]
    change = json.loads(say("answer", "--json")[1])["differs"]
    assert [(c["value"], c["before"], c["origin"], c["field"]["part"]) for c in change] == [("in bed at 10:30 pm", "phone away at 10:30 pm", "suggested", "wind_down")] and "In bed at 10:30 pm" in asked
    again = say("answer", "--keep", "all", "--said", "ok", "--apply")[1]
    assert "In bed at 10:30 pm" in again and says(again, "Learned before")[0].startswith("The sofa keeps me up")


def test_only_the_owner_keeps_and_everything_is_written_or_nothing(say):
    say("next", "--prompt", SAID)
    broken = [*FIRST, {"about": "measure", "for": "Asleep by 11 on work nights", "answer": "Asleep by 11 pm"}]
    code, why = say("answer", given={"answers": broken})
    assert code == 2 and "a value of this use" in why and "energy" not in (say.folder / "esoi" / "intent.csv").read_text() if (say.folder / "esoi" / "intent.csv").is_file() else code == 2
    say("answer", given={"answers": FIRST})
    assert say("answer", "--keep", "all", "--apply")[0] == 2      # nobody said it
    main(["specs", "set", "energy-after-work", "owner", "Ana", "--by", "person"])
    assert "is for Ana to say" in say("answer", "--keep", "all", "--said", "sure", "--person", "Ben", "--apply")[1]
    assert say("answer", "--keep", "all", "--said", "sure", "--person", "Ana", "--apply")[0] == 0


def test_a_program_cannot_keep_or_cut_without_their_words_though_no_agent_variable_says_it_is_one(say, monkeypatch):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    from esoi.structure.intent_registry.who_writes import AGENT_VARIABLES
    for name in AGENT_VARIABLES:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr("sys.stdin", io.StringIO(""))      # nobody is typing
    for words in ({"keep": "all"}, {"cut": ["A"]}):
        code, why = say("answer", given=words)
        assert code == 2 and "for its owner to say" in why
    assert say("answer", "--keep", "all", "--apply")[0] == 2
    typed = io.StringIO("")
    typed.isatty = lambda: True
    monkeypatch.setattr("sys.stdin", typed)      # a person at a terminal
    assert say("answer", "--keep", "all", "--apply")[0] == 0


def test_the_next_question_of_an_intent_is_another_act_and_what_is_answered_is_not_left_open(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": [{**a, "values": {"asleep_by": "11 pm"}} if a["about"] == "solution" else a for a in FIRST]})
    say("answer", "--keep", "all", "--said", "yes", "--person", "pat", "--apply")
    ident = "asleep-by-11-on-work-nights"
    first = json.loads(say("next", "--json", "--person", "pat")[1])["act"]
    say("answer", given={"said": "work nights", "answers": [{"about": ident, "field": "nights", "answer": "work nights", "origin": "stated", "words": "work nights"}]}, person="pat")
    second = json.loads(say("next", "--json", "--person", "pat")[1])["act"]
    assert first["kind"] == second["kind"] == "answer-application-question" and first["question"] != second["question"] and first["act_id"] != second["act_id"]
    assert [a["id"] for a in json.loads(say("pending", "--json", "--person", "pat")[1])] == [second["act_id"]]


def test_the_way_and_how_to_tell_are_changed_by_their_numbers(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    ident = "asleep-by-11-on-work-nights"
    held = say.held(True)
    way, tells = held[(ident, "Implementation", "Description", "")]["number"], held[(ident, "Solution", "Measures of Success", "")]["number"]
    code, shown = say("answer", given={"said": "by the door, and nights I cook", "answers": [{"about": way, "answer": "Leave the phone by the door", "origin": "stated", "words": "by the door"},
                                                                                    {"about": tells, "answer": "Nights I cook", "origin": "stated", "words": "nights I cook"}]})
    assert code == 0, shown
    now = say.held()
    assert now[(ident, "Implementation", "Description", "")]["value"] == "Leave the phone by the door" and now[(ident, "Solution", "Measures of Success", "")]["value"] == "Nights I cook"


def test_a_person_the_caller_says_may_decide_keeps_what_another_owns(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    main(["specs", "set", "energy-after-work", "owner", "Our family", "--by", "person"])
    keep = ("answer", "--keep", "all", "--person", "Ben", "--apply")
    assert "is for Our family to say" in say(*keep, "--said", "sure")[1]
    assert say(*keep, "--may-decide")[0] == 2      # still nothing they said
    assert say(*keep, "--said", "sure", "--may-decide")[0] == 0 and "sure" in (say.folder / "esoi" / "interactions" / "Ben.json").read_text()


def test_a_required_operator_is_waited_for_and_an_automation_is_run(say):
    say("next", "--prompt", SAID)
    for who, expected in (("Ana (human, required)", "Only they can do it, so wait for them"), ("phone (automation)", "nobody needs to be asked")):
        lines = [{**a, "operator": {"answer": who, "origin": "suggested"}} if a["about"] == "solution" else a for a in FIRST]
        if "Ana" in who:
            say("answer", given={"answers": lines})
        else:
            say("answer", given={"answers": [{"about": "asleep-by-11-on-work-nights", "field": "operator", "answer": who, "origin": "stated", "words": "my phone", "change": True}], "said": "no, my phone"})
        done = say("answer", "--keep", "all", "--said", "yes", "--apply")[1]
        assert expected in done and "[Applied solution: Operator]" in done and "[Solution: Operator]" not in done      # this use names its own
    data = json.loads(say("answer", "--json")[1])
    assert {"intent", "said", "understood", "differs", "open", "solutions_here", "how", "answer_with"} == set(data) and data["how"][0].startswith("Read everything they said") and all(i["origin"] in (*taking.ORIGINS, "") for i in data["understood"])


def test_what_they_do_not_know_is_not_asked_again(say):
    say("next", "--prompt", SAID)
    lines = [{**a, "values": {"asleep_by": "11 pm", "nights": "work nights", "wind_down": {"answer": "", "origin": "stated", "words": "maybe", "certainty": "Open"}}} if a["about"] == "solution" else a for a in FIRST]
    shown = say("answer", given={"answers": lines})[1]
    assert "YOU DON'T KNOW THIS YET" in shown and "PLEASE ANSWER" not in shown and "What ends the evening in time" in shown


def test_after_a_failure_the_new_way_the_owner_kept_comes_first(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    say("answer", "--keep", "all", "--said", "yes", "--apply")
    ident = "asleep-by-11-on-work-nights"
    say("answer", "--went", f"{ident}=fail", "--said", "got it at one", "--apply")
    say("answer", given={"answers": [{"about": "way", "for": ident, "answer": "Lend the phone out overnight", "words": "got it at one"}]})
    handed = say("answer", "--keep", "all", "--said", "ok", "--apply")[1]
    assert says(handed, "How to do it")[0].startswith("Lend the phone out overnight") and says(handed, "Didn't work before")[0].startswith("Charge the phone in the kitchen") and f"{ident}:lend-the-phone-out-overnight=pass" in handed


WALK = {"about": "solution", "answer": "Walk home", "new": {"name": "Mark the end of work", "purpose": "Leaves work behind.", "application_question": "What do you do to leave work behind?", "parameters": "activity (what marks the end)", "inputs": "day (how it went)"}, "values": {"activity": "a walk home"}}


def test_what_they_do_not_mention_is_neither_kept_nor_cut_and_stays_an_option(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": [*FIRST, WALK]})
    assert ("walk-home", "Application", "Answer", "") in say.held(True)
    ident = "asleep-by-11-on-work-nights"
    handed = say("answer", given={"said": "the sleep one is good", "keep": [ident, "energy-after-work"]})[1]
    assert "TO DO NOW" in handed and "Walk home" not in handed and "walk-home" in (say.folder / "esoi" / "applied_solutions.csv").read_text()
    later = say("answer", "--went", f"{ident}=pass", "--said", "slept", "--apply")[1]
    assert "Walk home" not in later and "IF YOU DO IT AGAIN" in later      # it stays an option, and isn't shown each time
    assert "Walk home" in say("answer", "--options")[1]


def test_with_nobody_to_read_them_the_words_are_the_value(say, monkeypatch):
    monkeypatch.delenv("AI_AGENT")
    main(["intent", "add", "Rest", "--vision", "I wake up rested.", "--by", "person", "--apply"])
    assert "Still open" not in say("apply", "measure-daily-streak", "--to", "rest", "--answer", "in bed by eleven", "--by", "person", "--apply")[1]
    handed = say("next", "rest")[1]
    assert "In bed by eleven" in handed and "done definition" not in handed
    went = say("answer", "--went", "in-bed-by-eleven=pass", "--said", "easy", "--apply")
    assert went[0] == 0 and "in_bed_by_eleven" in next(say.folder.rglob("*results*.csv")).read_text()      # a library's solution: how it went stays at this use of it
    assert (say.folder / "esoi" / "interactions" / ".gitignore").read_text() == "*\n"


def test_a_tier_is_said_by_what_it_shows(say):
    main(["intent", "add", "Garden", "--vision", "It feeds us.", "--by", "person", "--apply"])
    asked = say("apply", "optimize-intent", "--to", "garden", "--answer", "It has to have worked once", "--set", "switching_tier=3", "--by", "person", "--apply")[1]
    handed = say("next", "garden")[1]
    assert asked and says(handed, "Enough proof") == ["It worked once in real use [Application: Arguments, switching tier]"] and "take part, not who they are" in handed


NAMED = [{"about": "intent", "field": "name", "answer": "Calmer days"}, {"about": "intent", "field": "vision_statement", "answer": "People come when they booked."}]


def test_everything_wrong_with_a_result_is_said_before_anything_is_written(say, capsys):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    say("answer", "--keep", "all", "--said", "yes", "--apply")
    ident, log = "asleep-by-11-on-work-nights", lambda: "".join(p.read_text() for p in say.folder.rglob("*results*.csv"))
    before = (say.folder / "esoi" / "applied_solutions.csv").read_text()
    change = {"about": ident, "field": "wind_down", "answer": "a bath", "origin": "stated", "words": "a bath", "change": True}
    for wrong in ({"answer": "pass", "field": "a way nobody named"}, {"answer": "4", "better": "more"}):
        assert say("answer", given={"said": "a bath, so so", "answers": [change, {"about": "outcome", "for": ident, "origin": "stated", "words": "so so", **wrong}]})[0] == 2
        assert (say.folder / "esoi" / "applied_solutions.csv").read_text() == before and not log()
    went = {"about": "outcome", "for": ident, "answer": "4 out of 5", "origin": "stated", "words": "4 out of 5"}
    asked = say("answer", given={"said": "4 out of 5 nights", "answers": [went]})
    assert asked[0] == 0 and not log() and "Is more or less of it better" in asked[1] and "4 out of 5" in (say.folder / "esoi" / "README.md").read_text()      # kept as what they said, and which way is better is asked
    handed = say("answer", given={"said": "4 out of 5 nights, never near the pills", "answers": [{**went, "better": "higher"},
                                                                                              {"about": "knowledge", "field": "never", "for": ident, "answer": "sleeping pills", "origin": "stated", "words": "never near the pills"}]})
    assert handed[0] == 0 and "4 out of 5" in log() and "IF YOU DO IT AGAIN" in handed[1] and says(handed[1], "Must not happen")[0].startswith("Sleeping pills")


def test_a_new_solution_takes_its_parameters_as_a_list_and_a_suggested_change_is_one_question(say):
    say("next", "--prompt", SAID)
    line = {**WALK, "new": {**WALK["new"], "parameters": ["activity (what marks the end)", "moment (when)"]}, "values": {"activity": "a walk home", "moment": "at six"}}
    say("answer", given={"answers": [*FIRST, line]})
    say("answer", "--keep", "all", "--said", "yes", "--apply")
    say("answer", given={"answers": [{"about": "walk-home", "answer": "Cycle to the lake", "origin": "suggested"}, {"about": "walk-home", "field": "activity", "answer": "cycling to the lake", "origin": "suggested"},
                                     {"about": "walk-home", "field": "moment", "answer": "at seven", "origin": "suggested"}]})
    differs = json.loads(say("answer", "--json")[1])["differs"]
    assert [(d["value"], d["before"]) for d in differs] == [("Cycle to the lake", "Walk home"), ("cycling to the lake", "a walk home"), ("at seven", "at six")]
    assert len({d["number"] for d in differs}) == 3 and "Cycle to the lake [Application: Answer]" in say("answer", given={"said": "do it", "keep": "all"})[1]


SHOP = {"about": "solution", "answer": "Text everyone three days before", "origin": "stated", "words": "text them", "operator": "the booking system (automation)", "values": {"timing": "three days before"},
        "new": {"name": "Remind people of what they booked", "purpose": "People come when they said they would.", "application_question": "When do people need reminding?", "parameters": "timing (when it goes out)", "inputs": "bookings (who booked, and for when)"}}


def test_an_automation_is_nobodys_work_and_a_share_of_something_bad_is_asked_about(say):
    line = SHOP["answer"]
    say("answer", given={"said": "text them", "answers": [*NAMED, SHOP, {"about": "measure", "for": line, "answer": "Share of bookings where the person doesn't come"}, {"about": "way", "for": line, "answer": "Automatic texts"}]})
    handed = say("answer", "--keep", "all", "--said", "yes", "--apply")[1]
    assert "The booking system (automation). It does this by itself, so nobody needs to be asked" in handed
    ident = "text-everyone-three-days-before"
    outcome = {"about": "outcome", "for": ident, "answer": "4 out of 38", "words": "4 of 38"}
    asked = say("answer", given={"said": "4 of 38 stayed away", "answers": [outcome]})
    assert asked[0] == 0 and "Is more or less of it better" in asked[1] and "Last time" not in asked[1]      # nobody knows from the words alone whether more is better
    assert "Last time" in say("answer", given={"said": "4 of 38 stayed away", "answers": [{**outcome, "better": "lower"}]})[1]


def test_what_was_learned_for_one_use_stays_there_and_a_second_intent_takes_what_worked(say):
    line = SHOP["answer"]
    say("answer", given={"said": "text them", "answers": [*NAMED, SHOP, {"about": "way", "for": line, "answer": "Automatic texts"}, {"about": "way", "for": line, "answer": "A call"}]})
    say("answer", "--keep", "all", "--said", "yes", "--apply")
    ident = "text-everyone-three-days-before"
    say("answer", given={"said": "the call worked, replies reach my phone, two texts are too many", "answers": [{"about": "outcome", "for": ident, "field": "A call", "answer": "pass", "words": "the call worked"},
        {"about": "knowledge", "for": ident, "field": "here", "answer": "Replies reach the owner's phone", "words": "replies reach my phone"}, {"about": "knowledge", "for": ident, "answer": "Two texts are too many", "words": "two texts are too many"}]})
    assert sorted(says(say("next")[1], "Learned before")) == [f"{t} [Solution: Knowledge]" for t in ("Replies reach the owner's phone", "Two texts are too many")]
    second = {**{k: v for k, v in SHOP.items() if k != "new"}, "answer": "Text the Saturday people", "solution": "remind-people-of-what-they-booked"}
    shown = say("answer", "--new", given={"said": "the same for Saturdays, text them", "answers": [{**a, "answer": f"{a['answer']} on Saturdays"} for a in NAMED] + [second]})[1]
    assert "What is one way" not in shown      # the ways came with the solution, and nothing about them waits for a yes
    intent = "calmer-days-on-saturdays"
    handed = say("answer", intent, "--keep", "all", "--said", "yes", "--apply")[1]
    assert says(handed, "How to do it")[0].startswith("A call") and "Automatic texts" not in handed
    assert says(handed, "Learned before")[0].startswith("Two texts are too many") and "owner's phone" not in handed


def test_a_reply_can_name_what_waits_by_its_number(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": [*FIRST, WALK], "choose": [LINE["answer"]]})      # the options stay unasked until they are chosen
    assert not any(k[0] == "walk-home" and "number" in i for k, i in say.held(True).items())
    say("answer", given={"said": "and the walk", "choose": [LINE["answer"], "Walk home"]})
    numbers = {k: i["number"] for k, i in say.held(True).items() if "number" in i}
    assert len(set(numbers.values())) == len(numbers)
    ident = "asleep-by-11-on-work-nights"
    wind, way, walk = numbers[(ident, "Application", "Arguments", "wind_down")], numbers[(ident, "Implementation", "Description", "")], "B"
    assert "Nothing here has the number 99" in say("answer", given={"said": "drop 99", "cut": [99]})[1] and ("walk-home", "Application", "Answer", "") in say.held()
    assert say("answer", given={"said": f"{wind}: a bath, drop {way} and {walk}", "cut": [way, walk], "answers": [{"about": wind, "answer": "a bath", "origin": "stated", "words": "a bath"}]})[0] == 0
    now = say.held()
    assert now[(ident, "Application", "Arguments", "wind_down")]["value"] == "a bath" and (ident, "Implementation", "Description", "") not in now and not any(k[0] == "walk-home" for k in now)
    assert all(numbers[k] == i["number"] for k, i in say.held(True).items() if "number" in i) and say.held(True)


# ---- the exact field of everything, and how it is printed --------------------------------------------------------------------------------------------------------------------------------

def whole_walk(say):
    """Every screen and act of the flow, from the first words to a second try: ``(printed, acts, data)``."""
    printed, acts, data = [], [], []

    def step(*args, **given):
        printed.append(say(*args, **given)[1])
        found = json.loads(say("next", "--json")[1])
        acts.append(found.get("act") or found)
        data.append(json.loads(say("answer", "--json")[1]))
        printed.append(say("answer")[1])
    ident = "asleep-by-11-on-work-nights"
    step("next", "--prompt", SAID)
    lacking = [{**a, "values": {"asleep_by": "11 pm", "nights": "work nights"}, "problems": ["I'm on my phone till 1"]} if a["about"] == "solution" else a for a in FIRST]
    step("answer", given={"answers": [*lacking, WALK]})
    step("answer", given={"said": "yes, 11", "keep": "all"})      # a required value is still open
    step("answer", given={"said": "a bath", "answers": [{"about": ident, "field": "wind_down", "answer": "a bath", "origin": "stated", "words": "a bath"}]})
    step("answer", "--went", f"{ident}=fail", "--said", "got it at one", "--apply")
    step("answer", given={"answers": [{"about": "way", "for": ident, "answer": "Lend the phone out overnight"}, {"about": ident, "field": "wind_down", "answer": "in bed at ten", "origin": "implied", "words": "got it at one"},
                                      {"about": "knowledge", "for": ident, "answer": "The next room is close enough", "words": "got it at one"}]})
    step("answer", "--keep", "all", "--said", "ok", "--apply")
    step("answer", given={"said": "midnight is fine", "answers": [{"about": ident, "field": "asleep_by", "answer": "midnight", "origin": "stated", "words": "midnight is fine"}]})
    printed.append(say("apply", ident, "--to", "energy-after-work")[1])
    return printed, acts, data


def test_every_item_of_the_flow_says_the_exact_field_it_fills(say):
    from esoi.structure.library_adoption import exact_fields
    with exact_fields.TEMPLATE.open(encoding="utf-8", newline="") as handle:
        template = {(r["entity"], r["field_key"]) for r in csv.DictReader(handle)}
    skill = (Path(exact_fields.TEMPLATE).parent / "skill" / "evolvable-structure" / "SKILL.md").read_text(encoding="utf-8")
    _, acts, data = whole_walk(say)
    items = [i for a in acts for k in ("understood", "differs", "open", "items") for i in a.get(k, [])] + [i for d in data for k in ("understood", "differs", "open") for i in d[k]]
    assert {a.get("kind") for a in acts} >= {"keep-applied", "answer-application-question", "look-back", "carry-out"} and len(items) > 100
    for i in items:
        assert {"label", "value", "applied_as"} <= set(i), i
        if "result_of" in i:      # the one thing that fills no field says so
            assert "field" not in i and i["no_field"] and i["result_of"]["field"] == "Formula", i
        for place in [i.get("field") or i["result_of"], *i.get("also_fills", [])]:
            assert set(place) == {"type", "id", "field", "part"} and (place["type"].lower().replace(" ", "_"), place["field"].lower().replace(" ", "_")) in template, i
            assert place["field"] in skill or place["field"] == "Connects To", i      # as the author writes it
            assert place["part"] or place["field"] not in ("Arguments", "Parameters", "Inputs") or i["label"] in ("parameters", "inputs"), i
    for kind, act in ((a["kind"], a) for a in acts if a.get("screen")):
        assert any(p.get("field") for p in act["screen"]), kind


CODE_LINE = re.compile(r"^(esoi\b|[{}\[\]\"]|`)")


def test_no_printed_line_starts_in_lowercase(say):
    printed, _, _ = whole_walk(say)
    for line in (line for text in printed for line in text.splitlines()):
        words = re.sub(r"^\s*(-\s+|\d+\s+)?", "", line)
        assert not words or CODE_LINE.match(words) or not words[0].islower(), line


def test_a_styled_screen_holds_the_same_words_and_never_overflows(say):
    _, acts, _ = whole_walk(say)
    screens = [screen.of_data(a["screen"]) for a in acts if a.get("screen")]
    assert len(screens) > 4
    for pieces in screens:
        signs = re.compile(r"[│:]|(?<!\S)\?(?!\S)")
        kept = [dataclasses.replace(p, label=p.short, text=f"{p.text} {p.mark}") if p.short and p.column else dataclasses.replace(p, text=f"{p.text} {p.mark}") for p in pieces if p.only != "plain"]
        words = re.sub(":", "", " ".join(screen.plain(kept)).lower())      # a heading is told apart by its look instead of capitals
        for width in (60, 80, 120):
            lines = screen.rendered(pieces, width)
            bare = [screen.without_codes(line) for line in lines]
            assert max(screen.columns(line) for line in bare if not line.startswith("  esoi ")) <= min(width, 100) and any("\033[" in line for line in lines)
            assert sorted(signs.sub("", " ".join(f"{line}  " for line in bare).lower()).split()) == sorted(words.split())
            assert all(line.count("\033[0m") * 2 == line.count("\033[") for line in lines)
    assert not any("\033[" in line for line in screen.lines(screens[0]))      # no terminal here


def test_only_a_person_at_a_terminal_gets_it_styled():
    class Terminal:
        def isatty(self):
            return True
    assert screen.styled({"TERM": "xterm"}, Terminal())
    assert not any(screen.styled(env, Terminal()) for env in ({"TERM": "dumb"}, {}, {"TERM": "xterm", "NO_COLOR": "1"}, {"TERM": "xterm", "AI_AGENT": "x"})) and not screen.styled({"TERM": "xterm"}, None or open(__file__))


def test_the_screen_to_confirm(say):
    """What they said needs no yes; what was worked out or suggested is counted, and each has its number, its question, its answer, its field and where it came from."""
    say("next", "--prompt", SAID)
    say("answer", given={"answers": [*FIRST, {**WALK, "values": {"activity": "music on"}}]})
    say("answer", given={"said": "both", "choose": ["1", "2"]})
    text = "\n".join(line for line in say("next")[1].splitlines())
    told, checks = text.split("WHAT YOU TOLD ME")[1].split("PLEASE CHECK THESE ")
    waiting = [k for k in say.held(True)]
    n = int(checks.split()[0])
    asked = re.findall(r"^  (\d+) +(.+) \[(\w+): (.+)\]$", checks, re.M)
    assert [int(a[0]) for a in asked] == list(range(1, n + 1)) and n <= len(waiting) and "Answer:" not in told and "From:" not in told
    assert re.search(r"What will you do\? +A\. Asleep by 11 on work nights \[Application: Answer\]", told) and not re.search(r"^ +\d", told, re.M)
    assert "About your goal overall" in checks and "About A: Asleep by 11 on work nights" in checks and "About B: Walk home" in checks
    assert 'From:   "I\'m on my phone till 1"' in checks and "(Just an idea" not in checks and len(says(checks, "Answer:")) == n
    dropped = say("answer", given={"said": "drop B", "cut": ["B"], "keep": "all"})[1]
    assert "Walk home" not in dropped and "TO DO NOW" in dropped


def test_a_person_alone_answers_by_number_with_no_file(say, monkeypatch):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    monkeypatch.delenv("AI_AGENT")
    shown = say("next")[1]
    assert says(shown, "All good:") == ["esoi answer --keep all --apply"] and "--from" not in shown
    wind = say.held()[("asleep-by-11-on-work-nights", "Application", "Arguments", "wind_down")]["number"]
    after = say("answer", "--answer", f"{wind}=A bath", "--keep", "all", "--apply")
    assert after[0] == 0 and says(after[1], "Wind down")[0].startswith("A bath")


def test_a_parameter_is_asked_as_its_question_and_a_measure_is_read_with_the_value(say):
    say("next", "--prompt", SAID)
    asks = {**BEDTIME, "parameters": "asleep_by (When do you want to be asleep?)\nnights (On what nights?)\nwind_down (How will you wind down?)"}
    answers = [{**a, "new": asks} if a["about"] == "solution" else {**a, "answer": "Nights asleep by {asleep_by}"} if a["about"] == "measure" else a for a in FIRST]
    assert "there is no parameter 'bedtime'" in say("answer", given={"answers": [{**a, "answer": "Nights asleep by {bedtime}"} if a["about"] == "measure" else a for a in answers]})[1]
    shown = say("answer", given={"answers": answers})[1]
    assert "How will you wind down? [Application: Arguments, wind down]" in shown and "Answer: Nights asleep by 11 pm" in shown and "After that: You start with A" in shown
    assert "{asleep_by}" in (say.folder / "esoi" / "solutions.csv").read_text() and "{" not in shown      # the solution keeps the general form
    assert "Nights asleep by 11 pm" in say("answer", "--keep", "all", "--said", "yes", "--apply")[1]


def test_a_phrase_that_is_no_question_is_shown_as_a_label(say):
    say("next", "--prompt", SAID)
    assert "Wind down: What ends the evening in time [Application: Arguments, wind down]" in say("answer", given={"answers": FIRST})[1]


def test_what_is_only_an_idea_comes_after_what_is_sure_and_is_tried_out(say):
    say("next", "--prompt", SAID)
    idea = {**{k: v for k, v in WALK.items() if k != "origin"}, "origin": "stated", "words": "maybe walk a bit before I get home", "certainty": "Guessing", "certainty_words": "maybe"}
    shown = say("answer", given={"said": "both of them", "answers": [idea, *FIRST], "choose": "all"})[1]      # said first, and still not the one to start with
    told = shown.split("PLEASE CHECK")[0]
    assert 'Certainty: Just an idea so far ("maybe") [Application: Certainty]' in told and "Certainty: Leaning [Application: Certainty]" in told and "From:" not in told and "After that: You start with B" in shown
    handed = say("answer", "--keep", "all", "--said", "yes", "--apply")[1]
    assert "TO DO NOW" in handed and says(handed, "What to do")[0].startswith("Asleep by 11") and says(handed, "Ready to be tried out")[0].startswith("Walk home")
    handed = say("answer", "--went", "pass", "--said", "slept", "--apply")[1]
    assert "TO TRY OUT NOW" in handed and says(handed, "What to do")[0].startswith("Walk home") and says(handed, "Certainty") == ['Just an idea so far ("maybe") [Application: Certainty]']
    handed = say("answer", given={"said": "A is definite", "answers": [{"about": "A", "certainty": "Decided", "origin": "stated", "words": "A is definite"}]})
    assert handed[0] == 0 and "TO DO NOW" in handed[1] and "Certainty" not in handed[1]
    assert "Decided" in (say.folder / "esoi" / "applied_solutions.csv").read_text()


def test_how_sure_they_are_is_taken_by_number_too_and_only_where_there_is_a_field_for_it(say):
    say("next", "--prompt", SAID)
    say("answer", given={"answers": FIRST})
    held, ident = say.held(True), "asleep-by-11-on-work-nights"
    wind, name = held[(ident, "Application", "Arguments", "wind_down")]["number"], held[("", "Intent", "Name", "")]["number"]
    assert say("answer", given={"said": "that name is definite", "answers": [{"about": name, "field": "certainty", "answer": "Decided", "origin": "stated", "words": "that name is definite"}]})[0] == 2
    assert say("answer", given={"said": "the phone, definitely", "answers": [{"about": wind, "field": "certainty", "answer": "Decided", "origin": "stated", "words": "definitely"}]})[0] == 0
    now = say.held()[(ident, "Application", "Arguments", "wind_down")]
    assert now["certainty"] == "Decided" and now["seen"] and now["value"] == "phone away at 10:30 pm"
