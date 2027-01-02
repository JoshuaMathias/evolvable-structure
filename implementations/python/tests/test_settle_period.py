import json
from datetime import date

import pytest

import esoi
from esoi.optimization.plan_in_periods.settle_period import Branch, Level, Part, Scope, Source, check_prompt, checked, claims, next_at_every_level, prompt, read, settle, what_changed

SCOPE = Scope("2027", date(2027, 1, 1), date(2027, 12, 31), (Branch("a", "Finish the thesis"), Branch("b", "Run with friends"), Branch("c", "Learn the cello")),
              (Part("q1", "January to March"), Part("q2", "April to June")),
              (Source("S1", "Wrote for 20 minutes before breakfast", "note"), Source("S2", "Chapter two is due May 3", "goal"), Source("S3", "Felt lighter on writing days", "reflection")))


def reply(**changes):
    said = {"perspectives": [{"view": "Your own notes", "focus": "A full draft", "why": "w", "against": "x", "branch_id": "a", "rests_on": ["S1", "S3", "S9"]}, {"view": "Rest", "focus": "A lighter year", "branch_id": "b", "rests_on": []}],
            "focus": {"perspective": 1, "text": "A full draft", "why": "w", "step": "Open chapter two", "within_days": 3, "branch_id": "a"},
            "branches": [{"id": "b", "role": "lead", "goal": "Run once a week"}, {"id": "c", "role": "rest", "goal": "Practise daily", "why": "after the thesis"}, {"id": "zz", "role": "steady", "goal": "invented"}],
            "parts": [{"id": "q1", "purpose": "Chapter two is written"}, {"id": "q9", "purpose": "invented"}]}
    return json.dumps({**said, **changes})


def test_what_was_not_given_is_dropped_and_what_was_forgotten_is_said():
    found = read(reply(), SCOPE)
    assert found.perspectives[0].rests_on == ("S1", "S3")
    assert [b.branch_id for b in found.branches] == ["a", "b", "c"] and found.parts == (("q1", "Chapter two is written"),)
    assert found.unsettled == ("q2",)


def test_one_branch_leads_and_rest_asks_for_nothing():
    roles = {b.branch_id: (b.role, b.goal) for b in read(reply(), SCOPE).branches}
    assert roles == {"a": ("lead", "A full draft"), "b": ("steady", "Run once a week"), "c": ("rest", "")}


def test_how_well_it_holds_comes_from_what_it_rests_on():
    assert [p.holds for p in read(reply(), SCOPE).perspectives] == ["fairly well", "loosely"]
    strong = reply(perspectives=[{"view": "v", "focus": "f", "rests_on": ["S1", "S2", "S3"]}])
    assert read(strong, SCOPE).perspectives[0].holds == "strongly"


@pytest.mark.parametrize("days,ends,by", [(3, date(2027, 12, 31), date(2027, 1, 4)), (90, date(2027, 12, 31), date(2027, 1, 15)), (9, date(2027, 1, 3), date(2027, 1, 3))])
def test_the_first_step_is_near_in_any_period(days, ends, by):
    scope = Scope("x", SCOPE.today, ends, SCOPE.branches)
    assert read(reply(focus={"text": "f", "within_days": days, "branch_id": "a"}), scope).focus.by == by


def test_the_level_is_only_a_label():
    week = Scope("Week 1", SCOPE.today, date(2027, 1, 7), SCOPE.branches, (Part("mon", "Monday"),), SCOPE.sources)
    assert prompt(SCOPE).replace("2027-12-31", "E").split("Settle three things")[1] == prompt(week).replace("2027-01-07", "E").split("Settle three things")[1]


def test_feedback_carries_the_last_draft():
    seen = []
    settle(SCOPE, lambda text: seen.append(text) or reply(), before={"focus": {"text": "Old"}}, feedback="Let the cello stay")
    assert "Let the cello stay" in seen[0] and '"Old"' in seen[0]


def test_an_unreadable_reply_is_a_failed_call():
    for bad in ("no", '{"focus": {"text": ""}}'):
        with pytest.raises(ValueError):
            read(bad, SCOPE)


def test_what_is_next_is_said_at_every_level():
    found = next_at_every_level([Level("year", "2027", "A full draft"), Level("month", "January", "", (("2027-01-31", "Later"), ("2027-01-09", "Sooner"))), Level("day", "Today")])
    assert [(row["next"], row["state"]) for row in found] == [("A full draft", "confirmed"), ("Sooner", "by date"), ("", "open")]
    later = next_at_every_level([Level("day", "Today", "", (), ("2027-01-12", "Call the lawyer"))])[0]
    assert (later["next"], later["by"], later["state"]) == ("Call the lawyer", "2027-01-12", "by date")


def test_it_is_found_through_the_library():
    scope = {"label": "2027", "today": "2027-01-01", "ends": "2027-12-31", "branches": [{"id": "a", "name": "Finish the thesis"}]}
    assert esoi.run("settle-what-is-next-in-a-period", scope)["why"] == "no model was given"


def test_a_source_id_never_reaches_the_person():
    found = read(reply(perspectives=[{"view": "v", "focus": "f", "why": "It is near. This rests on S1 only. You said so.", "rests_on": ["S1"]}]), SCOPE)
    assert found.perspectives[0].why == "It is near. You said so."


def test_a_redraft_keeps_what_it_left_out():
    before = {"branches": [{"id": "c", "role": "steady", "goal": "Earlier goal"}], "parts": [{"id": "q2", "purpose": "The ending is written"}]}
    found = read(reply(branches=[{"id": "a", "role": "lead", "goal": "A full draft"}], parts=[]), SCOPE, before)
    assert {b.branch_id: b.goal for b in found.branches}["c"] == "Earlier goal" and found.parts == (("q2", "The ending is written"),)


def test_what_speaks_against_is_kept_apart_and_weighs():
    row = {"view": "v", "focus": "f", "rests_on": ["S1", "S2", "S3"], "cuts_against": ["S2", "S3"]}
    found = read(reply(perspectives=[row]), SCOPE).perspectives[0]
    assert (found.rests_on, found.cuts_against, found.holds) == (("S1", "S2", "S3"), ("S2", "S3"), "fairly well")


def test_a_second_reading_only_takes_out_what_is_not_borne_out():
    made = read(reply(perspectives=[{"view": "v", "focus": "f", "why": "You wrote early. It saves you.", "against": "x", "rests_on": ["S1", "S3"], "cuts_against": ["S2"]}]), SCOPE)
    lines = [place for place, _ in claims(made, SCOPE)]
    failed = [{"line": lines.index(place) + 1, "because": "b"} for place in (("why", 0, 1), ("cuts_against", 0, "S2"))]
    left = checked(made, json.dumps({"failed": failed}), SCOPE)
    assert (left.perspectives[0].why, left.perspectives[0].rests_on, left.perspectives[0].cuts_against) == ("You wrote early.", ("S1", "S3"), ())
    assert left.focus.text == made.focus.text and left.parts == made.parts
    again = checked(made, json.dumps({"failed": [{"line": lines.index(("why", 0, 1)) + 1, "instead": "Writing early felt lighter."}]}), SCOPE)
    assert again.perspectives[0].why == "You wrote early. Writing early felt lighter."
    step = checked(made, json.dumps({"failed": [{"line": lines.index(("step",)) + 1, "instead": "Open the draft"}, {"line": lines.index(("purpose", "q1")) + 1, "instead": ""}]}), SCOPE)
    assert step.focus.step == "Open the draft" and step.parts == made.parts          # what is to come is said again, never left empty
    shown = checked(made, json.dumps({"failed": [], "uses": [{"line": lines.index(("against", 0, 0)) + 1, "records": ["S3", "S77"]}]}), SCOPE)
    assert shown.perspectives[0].cuts_against == ("S2", "S3")
    assert "It saves you." in check_prompt(made, SCOPE) and all(checked(made, bad, SCOPE) == made for bad in ("no", "{}", '{"failed": []}', '{"failed": [{"line": 99}]}'))


def test_a_redraft_changes_only_what_it_says_it_changes():
    first = read(reply(), SCOPE).as_dict()
    kept = first
    less = read(json.dumps({"branches": [{"id": "b", "role": "rest", "goal": "", "why": "You asked for less."}]}), SCOPE, kept)
    assert less.focus == read(reply(), SCOPE).focus and less.perspectives == read(reply(), SCOPE).perspectives and less.parts == (("q1", "Chapter two is written"),)
    assert {b.branch_id: (b.role, b.why) for b in less.branches} == {"a": ("lead", ""), "b": ("rest", "You asked for less."), "c": ("rest", "after the thesis")}
    assert [text for _, text in claims(less, SCOPE, kept)] == ["why Run with friends: You asked for less."]
    assert what_changed(kept, less) == (("branch", "b"),)
    other = read(json.dumps({"perspectives": [{"view": "Your health", "focus": "You sleep", "branch_id": "b"}], "focus": {"text": "You sleep", "step": "Bed at ten", "within_days": 1, "branch_id": "b"}}), SCOPE, kept)
    assert (other.focus.text, other.focus.why, other.focus.by.isoformat(), other.focus.perspective, other.perspectives[0].view) == ("You sleep", "", "2027-01-02", 0, "Your health")
    assert {b.branch_id: (b.role, b.why) for b in other.branches} == {"b": ("lead", ""), "a": ("steady", ""), "c": ("rest", "after the thesis")}
    named = read(json.dumps({"focus": {"perspective": 2, "text": "A year with more rest in it", "branch_id": ""}}), SCOPE, kept)
    assert named.focus.perspective == 1 and read(json.dumps({"focus": {"within_days": 9}}), SCOPE, kept).focus.by.isoformat() == "2027-01-10"


def test_what_a_draft_forgot_is_asked_for_once_and_nothing_else_moves():
    replies = iter([reply(), "{}", json.dumps({"perspectives": [{"number": 2, "against": "The thesis waits."}], "parts": [{"id": "q2", "purpose": "Chapter three is written"}], "focus": {"measure": "I have read it aloud"}})])
    seen = []
    found = settle(SCOPE, lambda text: seen.append(text) or next(replies))
    assert len(seen) == 3 and "part [q2]" in seen[2] and "the reason against perspective 2" in seen[2]
    assert "the measure of the focus" in seen[2] and found.focus.measure == "I have read it aloud"
    assert found.unsettled == () and found.perspectives[1].against == "The thesis waits." and found.perspectives[1].focus == "A lighter year" and found.focus.text == "A full draft"


def test_a_reply_that_cannot_be_read_is_asked_for_once_more():
    replies = iter(["sorry, {", reply(), "{}", "{}"])
    assert settle(SCOPE, lambda text: next(replies)).focus.text == "A full draft"
    with pytest.raises(ValueError):
        settle(SCOPE, lambda text: "no")


def test_someone_else_can_do_a_part_and_it_stands_beside_the_persons_own_goal():
    scope = Scope("2027", SCOPE.today, SCOPE.ends, (Branch("a", "Finish the thesis"), Branch("b", "Run with friends", people=(("u2", "Ana"),)), Branch("c", "Learn the cello")))
    found = read(reply(branches=[{"id": "b", "role": "rest", "by": "u2", "part": "The runs are planned", "why": "Ana plans them"}, {"id": "c", "role": "steady", "goal": "I play on Sundays", "by": "ai", "part": "Three teachers are compared"}]), scope)
    assert {b.branch_id: (b.role, b.goal, b.by, b.part) for b in found.branches if b.by} == {"b": ("rest", "", "u2", "The runs are planned"), "c": ("steady", "I play on Sundays", "ai", "Three teachers are compared")}
    nobody = read(reply(branches=[{"id": "b", "role": "rest", "by": "u9", "part": "x"}, {"id": "c", "role": "rest", "by": "ai"}]), scope)
    assert not any(b.by or b.part for b in nobody.branches)          # a stranger does nothing, and an AI must be told what
    assert "Ana [u2]" in prompt(scope)
    before = found.as_dict()
    assert what_changed(before, read('{"branches": [{"id": "a", "by": "ai", "part": "The sources are listed"}]}', scope, before)) == (("branch", "a"),)


def test_with_many_branches_what_is_not_named_rests_and_few_keep_going():
    scope = Scope("2027", SCOPE.today, SCOPE.ends, (Branch("a", "Finish the thesis"), *(Branch(f"n{n}", f"Quest {n}") for n in range(49))), SCOPE.parts, SCOPE.sources)
    asked, steady = [], [{"id": f"n{n}", "role": "steady", "goal": f"Goal {n}"} for n in range(9)]

    def model(text):
        asked.append(text)
        return json.dumps({"branches": [{"id": f"n{n}", "role": "rest"} for n in range(6, 9)]}) if "go steady, the ones that can wait" in text else '{"failed": []}' if "LINE BY LINE" in text else reply(branches=steady)

    made = settle(scope, model)
    roles = [b.role for b in made.branches]
    assert (roles.count("lead"), roles.count("steady"), roles.count("rest")) == (1, 6, 43)
    assert "50 of these" in asked[0] and '"id": "n40"' not in asked[-1]          # a resting branch costs no line in the next prompt
