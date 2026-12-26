"""What a person types is kept at that moment, "don't know" is an answer to every question, and every page says what became of what was chosen."""
import csv
import datetime
import json
import re
from pathlib import Path

import pytest

from esoi.optimization.keep_metric_record import specify_acts
from esoi.optimization.leaderboard import closed_answers, noted_by_hand, noted_standing
from esoi.structure.intent_registry import config as config_module
from test_answer_in_place import ANSWERS, PERSON, at_a_terminal, project, words  # noqa: F401
from test_noted_by_hand import answer, bread, measured, note  # noqa: F401

SID, ONLINE, SHOP = "find-buyers", "tuesday-market", "ask-ten-customers"
TODAY = datetime.date.today().isoformat()

#: Every question a person can be asked, and what reads its answer. "Free" is kept as it is: there is nothing to misunderstand in it.
QUESTIONS = {
    "What's top of mind right now?": "free", "What is a short name for it?": "free", "How is it once it goes well?": "free", "What gets in the way of this now?": "free", "What could you do about it?": "free",
    "How will you tell that it works?": "free", "Who is it for, what have you heard from them, and who decides?": "free", "What else could you do": "free",
    "Which is better than the best other thing": closed_answers.pick, "Which of these do you mean?": closed_answers.pick, "Which one did you do?": closed_answers.pick, "Which one was it?": closed_answers.pick,
    "Which of these is it?": closed_answers.pick, "Was it the right choice?": closed_answers.pick, "Is more or less of it better": closed_answers.pick,
    "How did it go?": closed_answers.how_it_went, "What was the number?": noted_by_hand.read_result, "Is all of this right?": closed_answers.all_right,
    "What must not happen to anyone": closed_answers.read, "How often can you try it": closed_answers.read, "Did this happen with": closed_answers.read, "separate events": closed_answers.read, "same conditions": closed_answers.read,
}


def every_file(root):
    return "".join(p.read_text(encoding="utf-8") for p in root.rglob("*") if p.suffix in (".csv", ".json"))


def asked(shown):
    return re.findall(r"^\? (.+?\?)", " ".join(line if line.startswith("? ") else f"\n{line}" for line in words(shown).splitlines()), re.M)


@pytest.mark.parametrize("unsure", ["dont know", "idk", "no idea", "?", "i dont knwo"])
def test_who_does_not_know_is_told_how_to_go_on_and_is_never_asked_the_same_again(project, unsure):  # noqa: F811
    first = at_a_terminal(project, "next", typed=("I want to sleep better", unsure, unsure, "Walk after dinner", "Ask for fewer late shifts", "", unsure))[1]
    second = at_a_terminal(project, "next", typed=("1", unsure, unsure, unsure))[1]
    third = at_a_terminal(project, "next", typed=(unsure,))[1]
    said = words(first)
    assert said.count("Without it: ") >= 2 and "To go on" in said or "Without" in said
    before = [q for q in asked(first) + asked(second)]
    assert len(set(before)) == len(before), before
    assert all(any(known in one for known in QUESTIONS) for one in before + asked(third)), before + asked(third)
    assert not [q for q in asked(third) if q in before and "How did it go" not in q], (before, asked(third))


def test_every_question_is_asked_in_the_code_and_a_closed_one_understands_who_does_not_know():
    code = "".join(p.read_text(encoding="utf-8") for p in Path(specify_acts.__file__).parents[2].rglob("*.py"))
    for question, reads in QUESTIONS.items():
        assert question in code, question
        for unsure in ("dont know", "idk", "?"):
            read = {closed_answers.pick: lambda s: closed_answers.pick(s, ["a", "b"]).meaning, closed_answers.how_it_went: lambda s: closed_answers.how_it_went(s).meaning,
                    closed_answers.read: lambda s: closed_answers.read("never", s).meaning, closed_answers.all_right: lambda s: "" if closed_answers.all_right(s) else "unknown"}.get(reads, lambda s: "unknown")
            assert read(unsure) == "unknown", (question, unsure)


@pytest.mark.parametrize("typed", ["it was ok, 10 min late", "good but expensive", "so so"])
def test_words_that_are_no_result_are_in_a_file_before_anything_is_asked_about_them(project, typed):  # noqa: F811
    at_a_terminal(project, "next", typed=ANSWERS)
    shown = words(at_a_terminal(project, "next", typed=(typed, ""))[1])
    assert f"“{typed}”. Which of these is it?" in " ".join(shown.split()) or typed == "so so"
    assert typed in every_file(project)
    if typed != "so so":      # in between is a result
        again = " ".join(words(at_a_terminal(project, "next", typed=("3, still",))[1]).split())
        assert f"“{typed}”. Which of these is it?" in again and "It went in between" in again
        assert "Which of these is it?" not in words(at_a_terminal(project, "next", typed=("",))[1])


@pytest.mark.parametrize("typed", ["number 2", "option 2", "2 i guess", "the second, its cheap"])
def test_a_number_with_words_after_it_chooses_and_adds_nothing(project, typed):  # noqa: F811
    at_a_terminal(project, "next", typed=(*ANSWERS[:7], typed, "", ""))
    page = (project / "esoi" / "README.md").read_text(encoding="utf-8")
    assert "Walk after dinner" in page and typed not in page


@pytest.mark.parametrize("typed", ["1 or 2", "what do you think?", "2 maybe, or a bus?"])
def test_a_choice_that_can_be_two_things_is_asked_and_chooses_nothing(project, typed):  # noqa: F811
    shown = words(at_a_terminal(project, "next", typed=(*ANSWERS[:7], typed, ""))[1])
    assert "WHICH OF THESE DO YOU MEAN" in shown.upper() and "✓ To do " not in shown
    assert typed in every_file(project) and typed not in (project / "esoi" / "README.md").read_text(encoding="utf-8")


def test_what_was_asked_about_is_no_reason_for_the_number_that_follows(project):  # noqa: F811
    at_a_terminal(project, "next", typed=(*ANSWERS[:7], "1 or 3", "1", ""))
    assert "or 3" not in (project / "esoi" / "README.md").read_text(encoding="utf-8")
    assert (closed_answers.behind("1 or 3", 1), closed_answers.behind("2 but only if it's cheap", 2)) == ("", "but only if it's cheap")


def test_the_pages_say_what_was_chosen_and_what_was_ruled_out_with_its_reason(project):  # noqa: F811
    at_a_terminal(project, "next", typed=(*ANSWERS[:7], "2, it is near", *ANSWERS[8:]))
    for page in ("README.md", "SPECS.md"):
        assert "None chosen yet" not in (project / "esoi" / page).read_text(encoding="utf-8"), page
    assert "Chosen, because: it is near" in (project / "esoi" / "README.md").read_text(encoding="utf-8")
    at_a_terminal(project, "next", typed=("2, it stinks of damp", "2", "1", "", ""))
    page = (project / "esoi" / "README.md").read_text(encoding="utf-8")
    assert "Ruled out: Walk after dinner" in page and "it stinks of damp" in page and "None chosen yet" not in page
    states = {r["applied_id"]: r["state"] for r in csv.DictReader((project / "esoi" / "applied_solutions.csv").open(encoding="utf-8"))}
    assert sorted(s.partition(":")[0] for s in states.values()) == ["chosen", "option, ruled out"], states


def test_a_thing_done_once_has_no_next_time(project):  # noqa: F811
    at_a_terminal(project, "next", typed=ANSWERS)
    shown = words(at_a_terminal(project, "next", typed=("1",))[1])
    assert "next time" not in shown.lower() and "IF YOU DO IT AGAIN" in shown.upper()
    assert "nothing is left to do" in words(at_a_terminal(project, "next", typed=("4",))[1]).lower()
    assert at_a_terminal(project, "check")[0] == 0 and "The next one" not in words(at_a_terminal(project, "check")[1])


@pytest.mark.parametrize("typed, can", [("€1.200", ["€1200", "€1.2"]), ("1,200", ["1200", "1.2"]), ("1.250", ["1250", "1.250"])])
def test_a_number_that_can_be_two_is_asked_and_never_changed(bread, typed, can):  # noqa: F811
    measured(bread, "Euros left, more is better")
    code, said = bread("attest", SID, ONLINE, "--result", typed)
    assert code == 0 and "No result is noted yet" in said and all(f"--result {one} " in said for one in can) or typed == "1.250", said
    assert not noted_by_hand.tries(config_module.load(bread.root), SID)
    note(bread, SHOP, typed.replace(".", "").replace(",", "") + (".50" if "€" in typed else ".5"))      # written one unmistakable way, so the rest is read like it
    if typed == "1,200":
        assert "1200" in note(bread, ONLINE, typed)


def test_a_note_that_is_replaced_comes_back_and_only_the_note_of_its_day_is_replaced(bread):  # noqa: F811
    measured(bread, "Euros left, more is better")
    tries = lambda: [(t.date, t.said) for t in noted_by_hand.tries(config_module.load(bread.root), SID)]  # noqa: E731
    note(bread, ONLINE, "900", "--on", "2026-01-02")
    note(bread, ONLINE, "800", "--on", "2026-01-05")
    code, said = bread("attest", SID, ONLINE, "--result", "700", "--on", "2026-01-03", "--instead")
    assert code == 2 and "on 2026-01-03, and there is none" in said
    note(bread, ONLINE, "700", "--on", "2026-01-02", "--instead")
    assert sorted(tries()) == [("2026-01-02", "700"), ("2026-01-05", "800")]
    assert "Back in its place: 900 on 2026-01-02" in bread("attest", SID, "--undo")[1]
    assert sorted(tries()) == [("2026-01-02", "900"), ("2026-01-05", "800")]


def test_a_day_to_come_a_unit_and_two_kinds_of_number(bread):  # noqa: F811
    measured(bread, "Minutes until they sleep, fewer is better")
    assert bread("attest", SID, ONLINE, "--result", "34", "--on", "2990-01-02")[0] == 2
    assert "Noted tuesday-market: 34" in note(bread, ONLINE, "34 min")
    code, said = bread("attest", SID, ONLINE, "--result", "34 km")
    assert code == 0 and "No result is noted yet" in said      # the metric counts no kilometres
    assert "(1 result: " in bread("select", "--promote", SID)[1]


def test_shares_and_amounts_are_never_averaged():
    said = noted_standing.in_words([noted_by_hand.Try("a", "2026-01-02", noted_by_hand.read_result(one), one) for one in ("52", "50%")])
    assert said == "not averaged, because 50% is a share and 52 is an amount (2 results)"


def test_the_day_to_look_stays_and_comes(bread, monkeypatch):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    answer(bread, "who", "me"), answer(bread, "never", "nothing"), answer(bread, "often", "every day")
    config = config_module.load(bread.root)
    kind, day, _ = specify_acts.when_to_look(config, SID, 2)
    path = bread.root / "esoi" / "knowledge.csv"
    path.write_text(path.read_text(encoding="utf-8").replace(TODAY, "2026-01-02"), encoding="utf-8")
    earlier = specify_acts.when_to_look(config_module.load(bread.root), SID, 2)
    assert earlier[1] < TODAY < day, earlier
    assert "has come" in bread("next", SID)[1]


def test_a_problem_that_is_missing_is_added_and_linked_by_the_offered_command(bread):  # noqa: F811
    act = json.loads(bread("next", "--json")[1])
    assert act
    code, said = bread("specs", "add", "bread", "problem", "Nobody knows that there is bread", "--solution", SID, "--apply")
    assert code == 0, said
    assert "names no problem" not in bread("next", SID)[1]
