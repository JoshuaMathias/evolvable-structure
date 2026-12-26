"""Choosing what to do before it is applied, then doing it and looking back: who does each step, what is saved, and when a step is done again."""
import io
import json
import shlex

import pytest

from esoi.__main__ import main
from esoi.structure.library_adoption import options

SAID = "I'm wiped after work, my shift ends at 11. I'd love to be asleep by midnight on work nights, maybe walk a bit first, or ask about a different shift."


def line(answer, words, name, certainty="Leaning", **more):
    return {"about": "solution", "answer": answer, "origin": "stated", "certainty": certainty, "words": words,
            "new": {"name": name, "purpose": f"Ensures {name.lower()} helps.", "application_question": f"When does it happen, for {name.lower()}?", "parameters": "at (When does it happen?)", "inputs": "today (what is different today)"}, "values": {"at": {"answer": "in the evening", "origin": "suggested"}}, **more}


SLEEP = line("Asleep by midnight", "asleep by midnight on work nights", "Keep a set bedtime", problems=["My shift ends at 11"])
WALK = line("Walk a bit first", "maybe walk a bit first", "Mark the end of work", "Guessing")
SHIFT = line("Ask about a different shift", "ask about a different shift", "Change the hours", "Guessing")
GOAL = [{"about": "intent", "field": "name", "answer": "Energy after work"}, {"about": "intent", "field": "vision_statement", "answer": "I come home with energy left", "words": "I'm wiped after work"},
        {"about": "problem", "answer": "My shift ends at 11", "origin": "stated", "words": "my shift ends at 11"}]
ORDER = [{"option": "asleep-by-midnight", "why": "The other options work better once you are rested"}, {"option": "walk-a-bit-first", "first_if": "You already sleep enough"},
         {"option": "ask-about-a-different-shift", "first_if": "Two weeks of better sleep change nothing"}]
SLEEPS, WALKS, ASKS = (o["option"] for o in ORDER)
INTENT = "energy-after-work"


@pytest.fixture
def say(tmp_path, monkeypatch, capsys):
    main(["init", str(tmp_path)])
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("AI_AGENT", "test")
    capsys.readouterr()

    def run(*args, given=None):
        if given is not None:
            (tmp_path / "given.json").write_text(json.dumps(given))
            args = (*args, "--from", "given.json", "--apply")
        code = main(list(args))
        out = capsys.readouterr()
        return code, out.out + out.err

    def act(*args):
        return json.loads(run("next", *args, "--json")[1]).get("act") or {}

    def person(yes=True):
        monkeypatch.delenv("AI_AGENT", raising=False) if yes else monkeypatch.setenv("AI_AGENT", "test")
        typed = io.StringIO()
        typed.isatty = lambda: yes      # a person types at a terminal
        monkeypatch.setattr("sys.stdin", typed)
    run.act, run.folder, run.person = act, tmp_path, person
    run("next", "--prompt", SAID)
    return run


def compared(say, lines=(SLEEP, WALK, SHIFT)):
    say("answer", given={"answers": [*GOAL, *lines]})
    code, shown = say("answer", given={"compare": ORDER})
    assert code == 0, shown
    return shown


def running(say):
    compared(say)
    code, shown = say("answer", given={"said": "1, all good", "choose": "1", "keep": "all"})
    assert code == 0 and "TO DO NOW" in shown, shown
    return shown


def test_several_options_are_compared_then_shown_and_nothing_is_asked_about_them_before_one_is_chosen(say):
    shown = say("answer", given={"answers": [*GOAL, SLEEP, WALK, SHIFT]})[1]
    act = say.act()
    assert act["kind"] == "compare-options" and act["step"] == {"number": 3, "name": "Compare"} and len(act["options"]) == 3 and act["holder"]["name"] == "" and "PLEASE CHECK" not in shown
    shown = say("answer", given={"compare": ORDER})[1]
    act = say.act()
    assert "NEXT, OUT OF 3 OPTIONS" in shown and "The other options work better once you are rested" in shown and "Two weeks of better sleep change nothing" in shown and "Not compared" not in shown and "most valuable" not in shown
    assert act["kind"] == "choose-option" and act["step"]["number"] == 4 and [o["id"] for o in act["options"]] == [SLEEPS, WALKS, ASKS] and [o["number"] for o in act["options"]] == [1, 2, 3] and all(o["field"]["field"] for o in act["options"])
    chosen = say("answer", given={"said": "the first one", "choose": "1"})[1]
    assert "PLEASE CHECK" in chosen and "Asleep by midnight" in chosen and "Walk a bit" not in chosen.split("PLEASE CHECK")[1] and "different shift?" not in chosen
    assert say.act()["kind"] == "keep-applied" and say.act()["step"]["number"] == 5


def test_a_comparison_without_its_reasons_is_refused(say):
    say("answer", given={"answers": [*GOAL, SLEEP, WALK, SHIFT]})
    assert "say why it comes first" in say("answer", given={"compare": [{"option": SLEEPS}, ORDER[1]]})[1]
    assert "what would make it come first" in say("answer", given={"compare": [ORDER[0], {"option": WALKS}]})[1]
    assert "at least two" in say("answer", given={"compare": ORDER[:1]})[1]


def test_one_option_or_a_plain_decision_costs_no_turn(say):
    assert "PLEASE CHECK" in say("answer", given={"answers": [*GOAL, SLEEP]})[1]
    assert say.act()["kind"] == "keep-applied"


def test_an_owner_who_already_decided_is_not_asked_to_choose_and_a_better_option_is_mentioned_once(say):
    shown = say("answer", given={"answers": [*GOAL, {**SHIFT, "certainty": "Decided"}, SLEEP, WALK]})[1]
    assert "OPTIONS" not in shown and "Ask about a different shift" in shown and say.act()["kind"] == "keep-applied"
    shown = say("answer", given={"compare": ORDER})[1]
    assert shown.count("Maybe better") == 1 and "Asleep by midnight" in shown
    assert "Maybe better" not in say("answer", given={"said": "ok", "keep": "all"})[1]


def test_something_else_in_their_own_words(say):
    compared(say)
    shown = say("answer", given={"said": "none of those, I'll take the tram home", "choose": "take the tram home"})[1]
    act = say.act()
    assert act["kind"] == "apply-option" and act["step"]["number"] == 5 and "Take the tram home" in shown and "PLEASE CHECK" not in shown
    shown = say("answer", given={"answers": [line("Take the tram home", "take the tram home", "Go home without driving", "")]})[1]
    assert "PLEASE CHECK" in shown and "Take the tram home" in shown and "Asleep" not in shown
    assert "is not an option" in say("answer", given={"said": "9", "choose": "9"})[1]


def test_show_all_lists_every_option_with_what_is_known(say):
    more = [{"answer": f"Idea number {n}"} for n in "abcd"]
    compared(say)
    shown = say("answer", given={"options": more})[1]
    act = say.act()
    assert act["kind"] == "compare-options"      # what is new is compared once
    say("answer", given={"compare": ORDER})
    shown = say("next")[1]
    assert "NEXT, OUT OF 7 OPTIONS" in shown and '"Show all" lists the other 4' in shown and "Idea number" not in shown and "Compared with each other: 3 of the 7" in shown
    every = say("answer", "--options")[1]
    assert "ALL 7 OPTIONS" in every and all(f"Idea number {n}" in every for n in "abcd") and "Not compared yet" in every


def test_choosing_and_correcting_in_one_reply(say):
    compared(say)
    code, shown = say("answer", given={"said": "2, but at noon", "choose": "2", "keep": "all", "answers": [{"about": WALKS, "field": "at", "answer": "noon", "origin": "stated", "words": "at noon"}]})
    assert code == 0 and "TO " in shown and "Walk a bit first" in shown and "Noon" in shown and "PLEASE CHECK" not in shown
    assert "Asleep by midnight" not in shown and "asleep-by-midnight" in (say.folder / "esoi" / "applied_solutions.csv").read_text()


def test_looking_back_asks_both_and_a_wrong_choice_leads_to_another_option(say):
    running(say)
    looked = say("answer", "--went", "fail", "--said", "slept, still wiped", "--apply")[1]
    assert "THIS DIDN'T WORK" in looked and "WAS IT THE RIGHT CHOICE?" in looked and say.act()["step"]["number"] == 7
    code, shown = say("answer", "--wrong", "I sleep enough now and it changes nothing", "--apply")
    act = say.act()
    assert code == 0 and act["kind"] == "gather-options" and act["step"]["number"] == 1 and "I sleep enough now" in shown
    say("answer", given={"options": [{"answer": "See a doctor", "origin": "suggested"}], "compare": [{"option": ASKS, "why": "Sleep was not it"}, {"option": "See a doctor", "first_if": "The shift can't change"}, {"option": WALKS, "first_if": "A walk is easier"}]})
    shown, act = say("next")[1], say.act()
    assert act["kind"] == "choose-option" and act["options"][0]["id"] == ASKS and act["options"][-1]["id"] == SLEEPS and "Chosen before" in say("answer", "--options")[1] and "wrong" in shown.lower()
    assert "Ask about a different shift" in say("answer", given={"said": "the shift", "choose": ASKS, "keep": "all"})[1]


def test_nothing_compared_is_said_plainly(say):
    say("answer", given={"answers": [*GOAL, SLEEP, WALK, SHIFT]})
    say.person()
    shown = say("next")[1]
    assert "NEXT, OUT OF 3 OPTIONS" in shown and "Not compared with anything else yet" in shown and "Why:" not in shown and "esoi answer --choose 1 --apply" in shown
    act = say.act()
    assert [a["kind"] for a in act["could_come_first"]] == ["compare-options"]
    assert say("answer", "--choose", "2", "--apply")[0] == 0 and say.act()["kind"] == "keep-applied"


def test_two_owners_share_one_choice_and_nobody_else_makes_it(say):
    compared(say)
    say("specs", "set", INTENT, "owner", "Ana;Ben", "--by", "person")
    refused = say("answer", "--choose", "1", "--said", "1", "--person", "Cleo", "--apply")
    assert refused[0] == 2 and "Ana or Ben" in refused[1]
    assert say("answer", "--choose", "1", "--said", "1", "--keep", "all", "--person", "Ana", "--apply")[0] == 0
    assert say.act("--person", "Ben")["kind"] == "carry-out"


def test_the_next_day_nothing_that_is_settled_is_asked_again(say, monkeypatch):
    first = running(say)
    monkeypatch.setattr(options, "today", lambda: "2099-01-01")
    say("answer", "--went", "pass", "--said", "slept", "--apply")
    for _ in range(2):
        act = say.act()
        assert act["kind"] == "carry-out" and act["applied_id"] == SLEEPS and act["step"] == {"number": 6, "name": "Run"}
    assert "Asleep by midnight" in first


def rows(say, name="applied_solutions"):
    from esoi.structure.intent_registry.tables import read_csv
    return {next(iter(r.values())): r for r in read_csv(say.folder / "esoi" / f"{name}.csv")}


def shared(say):
    return json.loads((say.folder / "esoi" / "interactions" / "anonymous.json").read_text())["choosing"][INTENT]


def test_the_reason_of_a_choice_is_kept_with_its_line_and_not_twice(say):
    running(say)
    kept = rows(say)
    assert kept[SLEEPS]["reason"] == ('The other options work better once you are rested. It was chosen instead of "Walk a bit first" (comes first if: You already sleep enough) and "Ask about a different shift" '
                                      '(comes first if: Two weeks of better sleep change nothing).')
    assert not kept[SLEEPS].get("human_written_fields") and not kept[WALKS]["reason"] and "why" not in shared(say)["notes"][SLEEPS] and not shared(say)["choice"]["reasons"]
    assert "work better once" not in say("next")[1] and "work better once" in say("answer", "--options")[1]      # not on the daily screen
    (say.folder / "esoi" / "interactions" / "anonymous.json").rename(say.folder / "elsewhere.json")
    assert "work better once" in say("answer", "--options")[1] and "S70" not in say("check", "--findings")[1]


def test_their_own_reason_is_kept_as_theirs_and_one_worked_out_is_not(say):
    compared(say)
    code, shown = say("answer", given={"said": "the walk, because sleep comes by itself then", "choose": "2", "reason": "sleep comes by itself then", "keep": "all"})
    assert code == 0 and rows(say)[WALKS]["reason"] == "sleep comes by itself then" and rows(say)[WALKS]["human_written_fields"] == "reason", shown
    assert "Why (own words):  Sleep comes by itself then [Applied solution: Reason]" in say("answer", "--options")[1]
    say("answer", "--again", "I changed my mind", "--apply")
    say("answer", given={"said": "ok, the shift then", "choose": ASKS, "reason": "They expect a walk to change little"})
    now = rows(say)
    assert now[ASKS]["reason"] == "They expect a walk to change little" and "reason" not in now[ASKS]["human_written_fields"] and not now[WALKS]["reason"] and shared(say)["notes"][WALKS]["said"] == "sleep comes by itself then"


def test_a_choice_against_the_comparison_says_so_and_nothing_compared_gives_no_reason(say):
    compared(say)
    say("answer", "--choose", "2", "--said", "2", "--apply")
    assert rows(say)[WALKS]["reason"] == 'It was chosen instead of "Asleep by midnight", which came before it when they were compared: The other options work better once you are rested.'
    say("answer", "--again", "Too cold", "--apply")
    say.person()
    say("answer", "--choose", "2", "--because", "I like it", "--apply")
    assert [(r["reason"], r["human_written_fields"]) for r in rows(say).values() if r["reason"]] == [("I like it", "reason")]


def test_a_choice_without_a_comparison_has_no_made_up_reason(say):
    say("answer", given={"answers": [*GOAL, SLEEP, WALK]})
    say("answer", "--choose", "1", "--said", "1", "--apply")
    assert not any(r.get("reason") for r in rows(say).values())


def test_the_reason_of_an_idea_waits_for_its_line(say):
    compared(say)
    say("answer", given={"options": [{"answer": "Take the tram home"}], "compare": [{"option": "take-the-tram-home", "why": "No more late drives"}, {"option": SLEEPS, "first_if": "The tram is late"}]})
    say("answer", given={"said": "the tram", "choose": "take-the-tram-home"})
    assert "No more late drives" in shared(say)["choice"]["reasons"]["take-the-tram-home"]["text"]
    say("answer", given={"answers": [line("Take the tram home", "the tram", "Go home without driving", "")]})
    kept = next(r for r in rows(say).values() if r["application_answer"] == "Take the tram home")
    assert kept["reason"].startswith('No more late drives. It was chosen instead of "Asleep by midnight" (comes first if: The tram is late)') and not shared(say)["choice"]["reasons"]


def test_the_reason_of_an_answer_is_another_field_and_informs_the_next_answer(say):
    words = "asleep by midnight on work nights, since the alarm is at eight. "
    code, shown = say("answer", given={"said": words, "answers": [*GOAL, {**SLEEP, "certainty": "Decided", "answer_reason": "since the alarm is at eight"}]})
    row = rows(say)[SLEEPS]
    assert code == 0 and row["answer_reason"] == "since the alarm is at eight" and not row["reason"] and row["human_written_fields"] == "answer_reason", shown
    assert "alarm" not in say("next")[1].partition("PLEASE CHECK")[2] and "Why this answer:  Since the alarm is at eight [Application: Reason]" in say("answer", "--options")[1]
    data = json.loads(say("answer", "--json")[1])
    assert {"Why this answer"} == {i["label"] for i in data["understood"] if (i["field"]["type"], i["field"]["field"]) == ("Application", "Reason")}
    assert data["solutions_here"][f"@intent:{INTENT}/keep-a-set-bedtime"]["answers_before"] == [{"answer": "Asleep by midnight", "answer_reason": "since the alarm is at eight"}]
    say("answer", given={"said": "make it eleven", "answers": [{"about": SLEEPS, "answer": "Asleep by eleven", "origin": "stated", "words": "make it eleven", "change": True}]})
    assert not rows(say)[SLEEPS]["answer_reason"]      # it was the reason of the other answer
    say("answer", given={"said": "eleven because of the dog", "answers": [{"about": SLEEPS, "field": "answer_reason", "answer": "because of the dog", "origin": "stated", "words": "eleven because of the dog"}]})
    assert rows(say)[SLEEPS]["answer_reason"] == "because of the dog"
    assert "a reason comes from what they said" in say("answer", given={"answers": [{**WALK, "origin": "suggested", "words": "", "certainty": "", "reason": "It is healthy"}]})[1]


def test_a_reworded_text_asks_once_whether_the_choice_is_still_right(say):
    running(say)
    problems = (say.folder / "esoi" / "problems.csv").read_text()
    say("specs", "add", INTENT, "problem", "The tram is loud", "--by", "person", "--apply")
    say("specs", "set", INTENT, "vision_statement", "I come home with energy to spare", "--by", "person")
    assert say.act()["kind"] == "carry-out"      # nothing the choice rests on
    ident = next(row.split(",")[0] for row in problems.splitlines() if "My shift ends at 11" in row)
    changed = say("answer", given={"said": "my shift ends at 6 now", "answers": [{"about": ident, "answer": "My shift ends at 6", "origin": "stated", "words": "my shift ends at 6 now", "change": True}]})[1]
    asks = 'You changed the wording of "My shift ends at 6". Is your choice still right?'
    assert changed.count(asks) == 1 and say.act()["kind"] == "carry-out" and asks in say.act()["question"]
    say.person()
    assert f'{asks} If not: esoi answer --again "WHY" --apply' in say("next")[1]
    say.person(False)
    say("answer", "--went", "pass", "--said", "slept", "--apply")
    assert "Is your choice still right" not in say("next")[1] and say.act()["kind"] == "carry-out"
    say("answer", "--again", "I am home by seven now", "--apply")
    assert say.act()["kind"] == "gather-options"


def test_a_problem_that_is_gone_reopens_the_choice(say):
    running(say)
    ident = next(iter(rows(say, "problems")))
    say("answer", "--cut", ident, "--said", "that is solved", "--apply")
    assert say.act()["kind"] == "gather-options" and 'no longer holds: "My shift ends at 11" is no longer there' in say("next")[1]


def test_a_new_option_voids_no_choice_and_is_shown_only_when_it_would_beat_it(say):
    running(say)
    say("answer", given={"options": [{"answer": "Nap after lunch"}]})
    act = say.act()
    assert act["kind"] == "compare-options" and "Nap after lunch" in act["question"]
    say.person()
    assert say.act()["kind"] == "carry-out"      # the person isn't stopped for it
    say.person(False)
    say("answer", given={"compare": [{"option": SLEEPS, "why": "Nights matter more"}, {"option": "nap-after-lunch", "first_if": "Nights stay short"}]})
    assert say.act()["kind"] == "carry-out"
    say("answer", given={"options": [{"answer": "Change jobs"}]})
    shown = say("answer", given={"compare": [{"option": "change-jobs", "why": "It ends the late shift"}, {"option": SLEEPS, "first_if": "The job stays"}]})[1]
    assert say.act()["kind"] == "choose-option" and "Change jobs" in shown and "may be better than what you chose" in shown
    say("answer", given={"said": "stay with sleep", "choose": SLEEPS})
    assert say.act()["kind"] == "carry-out"


def hand_over(say, solution, who, limits, words):
    code, shown = say("answer", given={"said": words, "answers": [{"about": "solution", "answer": limits, "solution": f"@esoi/{solution}", "origin": "stated", "words": words, "operator": {"answer": who, "origin": "stated", "words": words}}]})
    assert code == 0, shown


def test_a_step_an_automation_does_asks_nobody(say):
    say("answer", given={"answers": [*GOAL, SLEEP, WALK, SHIFT]})
    hand_over(say, options.STEPS[3].solution, "ranker (automation)", "The ranker compares them", "the ranker compares them")
    act = say.act()
    assert act["kind"] == "compare-options" and act["holder"] == {"type": "automation", "name": "ranker (automation)"} and act["how"] == "run" and act["question"] == "" and "nobody needs to be asked" in say("next")[1]
    assert len(act["options"]) == 3      # who does a step is no option


def test_a_handed_over_choice_does_not_ask_the_owner(say):
    compared(say)
    say("specs", "set", INTENT, "owner", "Joan", "--by", "person")
    hand_over(say, options.STEPS[4].solution, "Ana (human)", "Ana chooses, as long as it costs nothing", "Ana chooses, as long as it costs nothing")
    theirs = say.act("--person", "Joan")
    assert theirs["kind"] == "choose-option" and theirs["how"] == "wait" and theirs["question"] == "" and theirs["holder"]["name"] == "Ana (human)"
    hers = say.act("--person", "Ana")
    assert hers["question"] and hers["limits"] == "Ana chooses, as long as it costs nothing" and "as long as it costs nothing" in say("next", "--person", "Ana")[1]
    assert say("answer", "--choose", "1", "--said", "1", "--person", "Joan", "--apply")[0] == 2
    assert say("answer", "--choose", "1", "--said", "1", "--person", "Ana", "--apply")[0] == 0


def test_a_way_that_was_tried_is_dropped_only_with_what_was_tried_and_when_to_try_again(say):
    way = {"about": "way", "for": "Asleep by midnight", "answer": "Phone in the kitchen"}
    say("answer", given={"answers": [*GOAL, SLEEP, way, {**way, "answer": "Read in bed"}]})
    say("answer", given={"said": "yes", "keep": "all"})
    say("answer", "--went", f"{SLEEPS}:phone-in-the-kitchen=fail", "--said", "got it at one", "--apply")
    dropped = {"about": "dropped", "for": SLEEPS, "field": "phone-in-the-kitchen", "answer": "I fetch it"}
    assert "over which range" in say("answer", given={"answers": [dropped]})[1]
    assert say("answer", given={"answers": [{**dropped, "tried": "One night, from 11 to 1", "first_if": "There is a lock on the kitchen"}]})[0] == 0
    act = say.act()
    assert act["kind"] == "carry-out" and [w["id"] for w in act["uses"][0]["ways"]] == ["read-in-bed"]
    ways = say("answer", "--options", SLEEPS)[1]
    assert "I fetch it. Tried: One night, from 11 to 1. Worth another try if: There is a lock on the kitchen. [Implementation: Disadvantages]" in ways and "Set aside:" in ways
    assert rows(say, "implementations")["keep-a-set-bedtime:phone-in-the-kitchen"]["disadvantages"].startswith("I fetch it. Tried: One night")


def test_a_milestone_that_is_reached_leads_back_to_the_options(say):
    running(say)
    shown = say("answer", "--reached", "asleep by midnight for a month", "--apply")[1]
    assert say.act()["kind"] == "gather-options" and "is reached" in shown


def test_every_line_of_these_screens_starts_with_a_capital_and_every_item_says_its_field(say, monkeypatch):
    from esoi.structure.library_adoption import exact_fields
    printed, items = [], []

    def step(*args, **given):
        for person in (False, True):
            say.person(person)
            if not person:
                printed.append(say(*args, **given)[1])
            found = say.act()
            printed.append(say("next")[1])
            items.extend(i for key in ("options", "items") for i in found.get(key, []))
        say.person(False)
    step("answer", given={"answers": [*GOAL, SLEEP, WALK, SHIFT]})
    step("answer", given={"compare": ORDER})
    step("answer", "--options")
    step("answer", given={"said": "1", "choose": "1", "keep": "all"})
    step("answer", "--went", "fail", "--said", "still wiped", "--apply")
    step("answer", "--wrong", "it changes nothing", "--apply")
    step("answer", given={"said": "take the tram", "choose": "take the tram"})
    rest = [w for text in printed for line in text.splitlines() if (w := line.strip().removeprefix("- ")) and w[0].islower() and not w.startswith("esoi ")]
    assert not rest and len(items) > 30, rest
    assert all((i["field"]["type"].lower(), i["field"]["field"]) in {(e, exact_fields.named(k)) for e, k in exact_fields.template()} for i in items if "field" in i)


def test_a_program_that_uses_none_of_this_goes_on_as_before(say):
    say("answer", given={"answers": [*GOAL, SLEEP, WALK]})
    shown = say("answer", "--keep", "all", "--said", "yes", "--apply")[1]      # a yes to all of it chooses all of it
    assert "TO DO NOW" in shown and "Walk a bit first" in shown and "OPTIONS" not in shown


def test_the_ways_of_one_line_are_compared_and_chosen_like_options(say):
    way = {"about": "way", "for": "Asleep by midnight", "answer": "Phone in the kitchen"}
    say("answer", given={"said": "yes", "keep": "all", "answers": [*GOAL, SLEEP, way, {**way, "answer": "Read in bed"}]})
    say("answer", given={"said": "yes", "keep": "all"})
    assert say.act()["uses"][0]["ways"][0]["id"] == "phone-in-the-kitchen"
    code, shown = say("answer", given={"compare": [{"option": f"{SLEEPS}:read-in-bed", "why": "It needs no kitchen"}, {"option": f"{SLEEPS}:phone-in-the-kitchen", "first_if": "The book is dull"}]})
    assert code == 0 and "Read in bed" in shown and say.act()["uses"][0]["ways"][0]["id"] == "read-in-bed"
    ways = rows(say, "implementations")
    assert ways["keep-a-set-bedtime:read-in-bed"]["advantages"] == "It needs no kitchen." and ways["keep-a-set-bedtime:phone-in-the-kitchen"]["disadvantages"] == "Comes first if: The book is dull."
    assert not any(r.get("reason") for r in rows(say).values()) and "It needs no kitchen. [Implementation: Advantages]" in say("answer", "--options", SLEEPS)[1]
    code, shown = say("answer", "--choose", f"{SLEEPS}:phone-in-the-kitchen", "--said", "the kitchen", "--apply")
    assert code == 0 and say.act()["uses"][0]["ways"][0]["id"] == "phone-in-the-kitchen", shown


def test_a_person_alone_gets_from_an_idea_to_doing_it_by_what_is_printed(say):
    compared(say)
    say.person()
    shown = say("answer", "--option", "Take the tram home", "--choose", "Take the tram home", "--apply")[1]
    command = next(line.partition("esoi ")[2] for line in shown.splitlines() if line.startswith("Something new does it:"))
    code, shown = say(*shlex.split(command))
    assert code == 0, shown
    say("answer", "--keep", "all", "--apply")
    act = say.act()
    assert act["kind"] == "carry-out" and "Take the tram home" in act["question"]


def test_a_person_is_asked_to_compare_only_when_that_was_handed_to_them(say):
    say("answer", given={"answers": [*GOAL, SLEEP, WALK, SHIFT]})
    hand_over(say, options.STEPS[3].solution, "Ana (human)", "Ana compares them", "Ana compares them")
    say("specs", "set", INTENT, "owner", "Joan", "--by", "person")
    say.person()
    assert say.act("--person", "Ana")["kind"] == "compare-options" and say.act("--person", "Joan")["kind"] == "choose-option"


def test_a_copy_of_the_project_without_what_was_said_still_knows_what_was_chosen(say):
    running(say)
    (say.folder / "esoi" / "interactions" / "anonymous.json").rename(say.folder / "elsewhere.json")
    act = say.act()
    assert act["kind"] == "carry-out" and [u["applied_as"] for u in act["uses"]] == [SLEEPS] and "S70" not in say("check", "--findings")[1]


def test_a_copy_where_nothing_is_chosen_yet_asks_for_the_choice(say):
    compared(say)
    (say.folder / "esoi" / "interactions" / "anonymous.json").rename(say.folder / "elsewhere.json")
    say.person()
    assert say.act()["kind"] == "choose-option" and "Not compared with anything else yet" in say("next")[1]


def test_milestones_that_are_all_met_lead_back_to_the_options(say):
    running(say)
    say("specs", "set", "keep-a-set-bedtime", "milestones", "one-week > one-month", "--by", "person")
    assert say.act()["kind"] == "carry-out"
    say("specs", "set", "keep-a-set-bedtime", "milestones", "one-week [met=2026-10-01] > one-month [met=2026-11-01]", "--by", "Ana")
    assert say.act()["kind"] == "gather-options" and '"Asleep by midnight" is reached' in say("next")[1]


def test_an_application_with_its_own_access_rule_lets_somebody_else_choose(say):
    compared(say)
    say("specs", "set", INTENT, "owner", "Joan", "--by", "person")
    refused, shown = say("answer", "--person", "Ana", given={"said": "2", "choose": "2"})
    assert refused and "to choose" in shown
    assert say("answer", "--person", "Ana", "--may-decide", given={"said": "2", "choose": "2"})[0] == 0
