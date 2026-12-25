"""Applying a solution when it is added to an intent: what is asked and kept, a drafted set, the one-liner, values stated elsewhere, and what `esoi next`, the pages, search and the tracker show."""
import json

import pytest

import esoi
from esoi.__main__ import main
from esoi.structure.intent_registry import one_liner, registry
from esoi.structure.intent_registry.registry import load_project
from esoi.structure.library_adoption import applied, stated_values
from esoi.structure.library_adoption import apply_to_intent as applying, carry_out
from esoi.structure.structure_check import check
from esoi.understanding.spec_search import spec_index

HABIT = {"solution_id": "habit", "name": "Keep a daily habit", "purpose": "Make one thing happen on its days.", "approach": "Tie it to a moment that comes anyway.",
         "application_question": "What do you want to do, on what days, and what will remind you?",
         "parameters": "habit (what is done), days (on what days; every day by default), reminder (the moment that reminds you)", "inputs": "today (whether it happened today)"}
LOOKUP = applied.DictLookup({"lib": {"habit": HABIT, "tidy": {**HABIT, "solution_id": "tidy", "operator": "cleaner (AI)"}, "plain": {"solution_id": "plain", "name": "Plain", "approach": "Do it plainly."}}})
ALL = {"habit": "walk", "reminder": "the dog at the door"}


def use(origin="@lib/habit", **said):
    return applying.apply_to_intent(origin, "rest", LOOKUP, **said)


def test_presenting_a_solution_changes_nothing_and_says_what_is_open():
    one = use()
    assert one.question == HABIT["application_question"] and [c.name for c in one.open] == ["habit", "reminder"] and not one.row["by"]
    assert [i.name for i in one.inputs] == ["today"] and not one.problems
    assert one.line == "Keep a daily habit: Tie it to a moment that comes anyway; its question is not answered yet"
    plain = use("@lib/plain")
    assert not plain.waits_for and plain.line == "Plain: Do it plainly."


def test_values_alone_are_a_complete_answer_and_nothing_is_stored_as_if_somebody_said_it():
    one = use(values=ALL, certainty="Decided")
    assert not one.waits_for and not one.problems and one.row["application_answer"] == ""
    assert one.line == "Use walk as the habit and the dog at the door as the reminder (Keep a daily habit)"


def test_words_that_no_value_was_read_from_leave_what_is_required_open():
    one = use(answer="Move more. A walk counts too.", certainty="Leaning")
    assert one.waits_for == applying.ANSWER and [c.name for c in one.open] == ["habit", "reminder"]
    assert one.line == "Move more (Keep a daily habit)" and one.row["application_answer"] == "Move more. A walk counts too."
    more = use(held=one.row, values={"habit": "walk"}, certainty="Leaning")
    assert [c.name for c in more.open] == ["reminder"]


def test_a_draft_waits_for_its_owner_and_never_replaces_what_a_person_said():
    draft = use(answer="Move more", values=ALL, by=applying.DRAFT)
    assert draft.waits_for == applying.KEEP and draft.row["certainty"] == "" and not draft.problems
    kept = use(held=draft.row, certainty="Decided", keep=True)
    assert kept.wanted and not kept.waits_for and not kept.drafts      # keeping a line keeps the values it was shown with: they are not asked again
    assert not use(held=draft.row, keep=True).problems      # how sure they are is said only when it is known
    sure = use(held=kept.row, certainty="Decided")
    assert not sure.waits_for and json.loads(sure.row["sources"]) == {"habit": "stated", "reminder": "stated"}
    assert use(held=sure.row, values={"habit": "run"}, by=applying.DRAFT).refused
    assert use(held=sure.row, answer="Run", by=applying.DRAFT).row["application_answer"] == "Move more"


def test_giving_what_was_open_confirms_the_drafts_shown_beside_it():
    kept = use(held=use(answer="Move more", values={"habit": "walk"}, by=applying.DRAFT).row, certainty="Decided", keep=True)
    assert not use(held=kept.row, values={"reminder": "the dog"}, certainty="Decided").waits_for


def test_the_owner_says_once_whether_a_line_is_wanted_whoever_carries_it_out():
    draft = use("@lib/tidy", values=ALL, by=applying.DRAFT)
    assert draft.waits_for == applying.KEEP and not use("@lib/tidy", held=draft.row, keep=True).waits_for
    assert use("@lib/tidy", held=use("@lib/tidy", keep=True, values={"habit": "walk"}).row, values={"reminder": "x"}, by=applying.DRAFT).waits_for == ""      # what its operator settles later stops nobody


def test_who_carries_out_a_use_can_be_said_by_the_intent_and_is_written_name_and_type():
    one = use(values=ALL, operator="Ana (human, required)")
    assert one.said("operator") == "Ana (human, required)" and one.row["operator"] and not one.problems and use(held=one.row).said("operator") == "Ana (human, required)"
    assert "operator" not in use(values=ALL).row
    assert any("name (type)" in p for p in use(operator="human").problems)
    new = {"name": "Prepare for the next day", "purpose": "Start a day without searching.", "inputs": "day (how it went)", "operator": "human"}
    assert any("name (type)" in p for p in applying.apply_set([{"answer": "Lay out my clothes", "new": new}], "rest", LOOKUP).problems)


@pytest.mark.parametrize("values, said", [
    ({}, ""), ({"a_b": "x"}, "Use x as the a b."), ({"a": "x", "b": "y"}, "Use x as the a and y as the b."), ({"a": "x", "b": "y", "c": "z"}, "Use x as the a, y as the b, and z as the c."),
    ({"a": "x", "b": "y", "c": "z", "d": "1", "e": "2"}, "Use x as the a, y as the b, z as the c, and 2 more.")])
def test_values_make_a_sentence(values, said):
    assert one_liner.of_values(values) == said


def test_a_value_that_is_the_default_is_left_out_of_the_sentence():
    optional = applied.DictLookup({"lib": {"o": {**HABIT, "parameters": "days (on what days; every day by default)"}}})
    one = applying.apply_to_intent("@lib/o", "rest", optional, values={"days": "Every day"}, certainty="Decided")
    assert one.line == "Keep a daily habit: Tie it to a moment that comes anyway."


def test_the_first_sentence_of_a_detailed_answer_is_shown_whole():
    assert one_liner.first_of("Sleep enough, e.g. eight hours on work nights. The dog helps.") == "Sleep enough, e.g. eight hours on work nights."
    assert one_liner.first_of("\n A line\nand more") == "A line"
    assert one_liner.applied_field() == "application_answer"


def test_a_parameter_shows_its_default_and_the_choices_it_lists():
    choice = applying.Choice("start", "where to begin: whole life, new intention, or project under way; whole life by default")
    assert choice.default == "whole life" and choice.options == ["whole life", "new intention", "project under way"]
    assert applying.Choice("habit", "what is done").options == []


def test_a_set_is_applied_at_once_and_a_new_solution_is_written_so_that_it_serves_again():
    new = {"name": "Prepare for the next day", "purpose": "Start a day without searching.", "application_question": "What do you lay out?", "parameters": "things (what is laid out)"}
    found = applying.apply_set([{"answer": "Walk after lunch", "solution": "@lib/habit", "values": {"habit": "walk"}}, {"answer": "Stretch", "solution": "@lib/habit", "values": {"habit": "stretch"}},
                                {"answer": "Lay out my clothes", "new": new, "values": {"things": "clothes"}}], "rest", LOOKUP)
    assert not found.problems and len(found.applications) == 3 and [n["solution_id"] for n in found.new_solutions] == ["prepare-for-the-next-day"]
    assert any("reminder" in n for n in found.notes)
    assert applying.apply_set([{"answer": "Lay out my clothes", "new": {**new, "name": "Prepare the clothes"}, "values": {"things": "clothes"}}], "rest", LOOKUP).problems
    assert applying.apply_set([{"answer": "Lay out my clothes"}], "rest", LOOKUP).problems


def test_what_several_lines_need_is_passed_down_from_the_containing_solution():
    found = applying.apply_set([{"answer": a, "solution": "@lib/habit", "values": {"habit": a}} for a in ("walk", "stretch")], "rest", LOOKUP, containing_parameters=["reminder"])
    assert not found.problems and all(json.loads(a.row["parameters"])["reminder"] == {"from": "reminder"} for a in found.applications)


def test_candidates_come_with_their_question_and_parameters():
    line, other = esoi.apply_solution_candidates(["Keep a habit daily", "Zebra"], {"@lib/habit": HABIT})
    assert line["candidates"][0]["solution"] == "@lib/habit" and "reminder" in line["candidates"][0]["parameters"] and other["candidates"] == []


def test_a_value_stated_elsewhere_is_shown_and_neither_asked_nor_kept(tmp_path):
    (tmp_path / "walk.py").write_text("def walk(today, habit='walk', *, reminder='the dog', days=None):\n    pass\n")
    known = stated_values.of_code(tmp_path, "walk.py::walk")
    assert known == {"habit": ("walk", "walk.py::walk"), "reminder": ("the dog", "walk.py::walk")} and stated_values.of_code(tmp_path, "walk.py::none") == {}
    one = use(known=known, values={"habit": "walk"}, certainty="Decided")
    assert not one.open and one.row["parameters"] == ""
    metrics = [{"metric_id": "m", "intent_id": "rest", "measuring_solution_ids": "habit", "parameters": '{"habit": "Habit: a walk, or a run. Reminder: the dog."}'}]
    assert stated_values.of_metrics(metrics, "rest", ["habit"]) == {"habit": ("a walk, or a run", "the metric m"), "reminder": ("the dog", "the metric m")}
    assert stated_values.of_metrics(metrics, "other", ["habit"]) == {}


# ---- in a project ----------------------------------------------------------------------------------------------------------------------------------------------------------------------

@pytest.fixture
def project(tmp_path, monkeypatch, capsys):
    main(["init", str(tmp_path), "--no-example"])
    monkeypatch.chdir(tmp_path)
    main(["intent", "add", "Rest", "--vision", "I wake up rested.", "--owner", "Sam", "--by", "person", "--apply"])
    lines = [{"answer": "Sleep enough on work nights", "new": {k: v for k, v in HABIT.items()}, "values": {"habit": "eight hours in bed"}}, {"solution": "habit", "values": ALL}]
    (tmp_path / "lines.json").write_text(json.dumps(lines))
    capsys.readouterr()
    return tmp_path


def run(capsys, *args):
    code = main(list(args))
    out = capsys.readouterr()
    return code, out.out + out.err


def test_the_whole_flow_in_a_new_project(project, capsys):
    code, said = run(capsys, "apply", "--to", "rest", "--drafts", "lines.json")
    assert code == 0, said
    assert "Nothing is written yet" in said and not list(project.rglob("applied_solutions.csv"))
    assert run(capsys, "apply", "--to", "rest", "--drafts", "lines.json", "--apply")[0] == 0
    shown = run(capsys, "next", "rest")[1]
    assert "For the intent's owner" not in shown and "PLEASE CHECK" in shown and "Sleep enough on work nights" in shown and "What will remind you" not in shown and "The moment that reminds you" in shown and "today" not in shown
    assert run(capsys, "apply", "--to", "rest", "--keep", "all", "--by", "ai", "--apply")[0] != 0      # what an intent keeps is its owner's to say
    assert "is not a level" in run(capsys, "apply", "--to", "rest", "--keep", "all", "--by", "person", "--certainty", "quite sure", "--apply")[1]
    assert run(capsys, "apply", "--to", "rest", "--keep", "all", "--by", "person", "--apply")[0] == 0
    asked = run(capsys, "next", "rest")[1]
    assert "The moment that reminds you" in asked and "today" not in asked and '--set reminder=' in asked and "walk" not in asked
    assert run(capsys, "apply", "sleep-enough-on-work-nights", "--to", "rest", "--set", "reminder=my phone", "--by", "person", "--certainty", "Leaning", "--apply")[0] == 0
    handed = run(capsys, "next", "rest")[1]
    assert "TO DO NOW" in handed and "Whether it happened today" in handed and "--went" in handed
    config, loaded = load_project(str(project))
    assert "whether it happened today" in json.dumps(carry_out.carry_out_act(config, loaded, "rest"))
    assert not [p for p in check.check_all(config)[0] if "S70" in p and "does not bind" not in p]


def test_the_page_search_and_the_tracker_lead_with_the_answer(project, capsys):
    run(capsys, "apply", "--to", "rest", "--drafts", "lines.json", "--apply")
    run(capsys, "check", "--write-docs")
    page = next(p for p in project.rglob("README.md") if "What it applies" in p.read_text()).read_text()
    assert "**Sleep enough on work nights** ([Keep a daily habit]" in page and "Still open: reminder" in page
    assert "**Use walk as the habit and the dog at the door as the reminder.**" in page
    config, _ = load_project(str(project))
    index = spec_index.build(config)
    assert spec_index.find_specs(index, "sleep on work nights")[0]["id"] == "sleep-enough-on-work-nights"
    from esoi.understanding.review_tracker import tracker
    names = [r["name"] for r in tracker.build(config, registry.load(config))["solutions"]]
    assert "Sleep enough on work nights (Keep a daily habit)" in names


def test_an_intent_only_and_a_single_solution(project, capsys):
    code, said = run(capsys, "apply", "measure-daily-streak", "--to", "rest")
    assert code == 0 and "What makes a day count as done (--set done_definition=VALUE)" in said and "None" in said and "Given at each use, by" in said and "not now" in said
    said = run(capsys, "apply", "measure-daily-streak", "--to", "rest", "--set", "done_definition=in bed by eleven", "--by", "ai", "--apply")[1]
    assert "go on with the work" in said and "--answer" not in said.split("Written to")[1]
    assert "there is no solution" in run(capsys, "apply", "no-such-thing", "--to", "rest")[1]
    assert "Draft the whole list at once" in run(capsys, "apply", "--to", "rest", "Sleep more")[1]


def test_the_solution_carries_out_its_own_approach(project):
    from esoi.understanding.apply_solution.interface import AppliedRow
    arm = AppliedRow()
    shown = arm.apply(str(project), "measure-daily-streak", "rest")
    assert shown["question"] and shown["row"]["by"] == ""
    kept = arm.apply(str(project), "measure-daily-streak", "rest", write=True, values={"done_definition": "in bed by eleven"}, by="ai draft")
    assert kept["one_liner"].startswith("Use in bed by eleven as the done definition")
    assert arm.apply(str(project), "measure-daily-streak", "rest")["row"]["by"] == "ai draft"


def test_a_question_with_no_parameters_is_an_advice(project):
    path = next(project.rglob("solutions.csv"))
    path.write_text(path.read_text() if path.read_text().count("\n") > 1 else "solution_id,name,purpose,approach,application_question,parameters\nask,Ask,Know.,Ask.,What do you want?,None.\n")
    config, _ = load_project(str(project))
    assert any(a.startswith("S70 ask: it asks") for a in check.check_all(config)[1])


def test_the_owner_still_sees_what_an_ai_goes_on_with_among_the_rest(project, capsys):
    lines = [{"answer": "Lay out my clothes", "new": {**HABIT, "solution_id": "lay-out", "name": "Prepare for tomorrow", "operator": "helper (AI)"}, "values": ALL}, {"answer": "Walk", "new": HABIT, "values": {"habit": "a stroll"}}]
    (project / "two.json").write_text(json.dumps(lines))
    assert run(capsys, "apply", "--to", "rest", "--drafts", "two.json", "--apply")[0] == 0
    asked = run(capsys, "next", "rest")[1]
    assert "Lay out my clothes" in asked and "Walk" in asked
