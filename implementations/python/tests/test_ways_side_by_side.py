"""Two ways done at the same time: both are in use wherever somebody looks, a decision about one leaves the other, and the question is whether each was worth it."""
import datetime
import json
import shlex

import pytest

from esoi import __main__ as cli
from esoi.structure.intent_registry.tables import read_csv

A, B = "Offer a weekday", "Message old clients"
TODAY = datetime.date.today().isoformat()


@pytest.fixture
def chair(tmp_path, monkeypatch, capsys):
    """A hairdresser's empty weekdays, with three ways to fill them."""
    monkeypatch.chdir(tmp_path)

    def run(line, code=0):
        capsys.readouterr()
        assert cli.main(shlex.split(line)) == code, capsys.readouterr()
        said = capsys.readouterr()
        return said.out + said.err
    run.root = tmp_path
    run("init")
    run('intent add weekdays --vision "I am booked on weekdays" --owner Lina --by person --apply')
    run('new solution fill "Fill the quiet days" --apply')
    for way in (A, B, "A deal with the gym"):
        run(f'new implementation fill "{way}" --apply')
    run('new metric fill "Extra clients on a quiet day" --higher-is-better --apply')
    return run


@pytest.fixture
def both(chair):
    chair(f'override fill --implementation "{A}" --implementation "{B}" --why "Neither costs an evening" --by Lina --look 2990-02-05 --apply')
    return chair


def page(run):
    return (run.root / "esoi" / "README.md").read_text(encoding="utf-8")


def lines(run):
    return {row["implementation_id"].partition(":")[2]: row for row in read_csv(run.root / "esoi" / "applied_solutions.csv")}


def test_both_are_in_use_wherever_somebody_looks(both):
    said = page(both)
    assert f"Also in use: {B}, because: Neither costs an evening" in said
    table = [line for line in said.splitlines() if line.startswith("| ") and line.rstrip().endswith("in use |")]
    assert len(table) == 2 and A in table[0] and B in table[1]
    assert f"Also in use: {B}" in both("find fill")
    told = both("next")
    assert "Nothing until 2990-02-05: go and do it" in told and A in told and B in told
    assert set(json.loads(both("next --json"))["act"]["ways"]) == {"offer-a-weekday", "message-old-clients"}
    form = json.dumps(json.loads(both("answer weekdays --json"))["understood"])
    assert form.count("how (in use)") == 2 and "Structure check: ok" in both("check")


def test_a_decision_about_one_leaves_the_other(both):
    both(f'override fill --implementation "{A}" --why "It still costs nothing" --by Lina --apply')
    both(f'override fill --implementation "{B}" --why "They like to hear from me" --by Lina --apply')
    assert lines(both)["message-old-clients"]["reason"] == "They like to hear from me" and "It still costs nothing" in page(both)
    said = both('override fill --implementation "A deal with the gym" --why "They asked" --by Lina --apply')
    assert "side by side: Offer a weekday; Message old clients; A deal with the gym" in said and page(both).count("Also in use: ") == 2


@pytest.mark.parametrize("stopped, stays", [("message-old-clients", A), ("offer-a-weekday", B)])
def test_one_is_stopped_with_the_command_that_is_offered_and_the_other_goes_on(both, stopped, stays):
    offered = next(line.strip() for line in both(f'override fill --implementation "{A}" --implementation "{B}" --why "Both" --by Lina --apply').splitlines() if f'--ruled-out "{stopped}' in line)
    both(offered.removeprefix("esoi ").replace("NAME", "Lina").replace("WHY IT GOES ON", "it brings clients").replace(": WHY", ": too much work"))
    said = page(both)
    assert "too much work" in said and "Also in use" not in said and f"{stays}, because" in said


def test_each_is_measured_against_the_limit_and_none_has_to_come_first(both):
    both('specs set metric-fill cascading_conditionals "by-hand [limit=4]"')
    both(f'attest fill "{A}" --result 6 --nothing-crossed')
    said = both(f'attest fill "{B}" --result 5 --nothing-crossed')
    assert said.index("both passed your limit of 4: keep both, or say which to stop") < said.index("Ranked by") < said.index("How sure") and "at least 4 of each" not in said
    said = both("select --promote fill")
    assert said.startswith("fill: both passed your limit of 4") and "stay in use" in said and "at least" not in said
    both(f'attest fill "{B}" --result 3 --instead --nothing-crossed')
    assert "offer-a-weekday passed your limit of 4; message-old-clients has 3, below its limit of 4: change it or stop it" in both("select --promote fill")


def test_without_a_limit_it_is_asked_whether_each_was_worth_it(both):
    both(f'attest fill "{A}" --result 6 --nothing-crossed')
    said = both(f'attest fill "{B}" --result 5 --nothing-crossed')
    assert "Were offer-a-weekday and message-old-clients worth it? No limit is set" in said and "[limit=NUMBER]" in said and "is ahead" not in said


def test_on_the_day_each_is_asked_for_with_a_place_for_its_number(both):
    path = both.root / "esoi" / "knowledge.csv"
    path.write_text(path.read_text(encoding="utf-8").replace("2990-02-05", TODAY), encoding="utf-8")
    said = both("next")
    first = said.splitlines()[0]
    assert "How did each of them go" in first and A in first and B in first and "Give the number" in first
    commands = [line.strip() for line in said.splitlines() if line.startswith("  esoi attest")][:2]
    assert all("--result RESULT" in line for line in commands) and "--result pass" not in said
    for line, number in zip(commands, (6, 5)):
        both(line.removeprefix("esoi ").replace("RESULT", str(number)))
    assert "Were Offer a weekday and Message old clients worth it" in both("next").splitlines()[0]


def test_a_copied_blank_is_refused_and_saves_nothing(both):
    both('attest fill "Offer a weekday" --result RESULT --reason "WHAT HAPPENED"', code=2)
    assert not list(both.root.rglob("results.csv"))


def test_a_harm_by_the_second_way_is_said_first_and_answered_for_it_alone(both):
    both(f'attest fill "{B}" --result 5 --crossed "a client was upset" --by Lina')
    said = json.dumps(json.loads(both("next --json"))["act"], ensure_ascii=False).replace("\\", "")
    assert "message-old-clients, one of the ways in use for fill, crossed a line" in said and '--ruled-out "message-old-clients: WHAT HAPPENED"' in said
    both(f'override fill --implementation "{B}" --why "Only to those who agreed" --by Lina --apply')
    assert "crossed a line: a client was upset" not in both("next") and lines(both)["offer-a-weekday"]


def test_what_an_answer_chooses_together_is_done_side_by_side(chair):
    chair(f'override fill --implementation "{A}" --implementation "{B}" --why "Both" --by Lina --apply')
    line = lines(chair)["offer-a-weekday"]["applied_id"]
    (chair.root / "said.json").write_text(json.dumps({"said": "The first and the gym", "choose": [f"{line}:offer-a-weekday", f"{line}:a-deal-with-the-gym"]}), encoding="utf-8")
    chair("answer weekdays --from said.json --person Lina --apply")
    assert set(lines(chair)) == {"offer-a-weekday", "message-old-clients", "a-deal-with-the-gym"}


def test_one_way_alone_is_as_before(chair):
    chair(f'override fill --implementation "{A}" --why "near" --by Lina --apply')
    chair(f'override fill --implementation "{B}" --why "nearer" --by Lina --apply')
    assert not (chair.root / "esoi" / "applied_solutions.csv").exists() and "Also in use" not in page(chair)


def test_check_lists_only_what_would_change_what_somebody_does(both):
    said = both("check")
    assert "still empty" not in said and "To write" not in said and said.splitlines()[-1] == "Structure check: ok"
    assert "still empty: " in both("check --findings") and json.loads(both("check --json"))["to_write"]


def test_what_cannot_be_got_back_comes_before_what_others_wait_on():
    from pathlib import Path
    page = (Path(__file__).parents[3] / "docs" / "how-to" / "choose-what-comes-first.md").read_text(encoding="utf-8")
    pasted, _, paper = page.partition("## By hand")
    assert pasted.index("lost for good") < pasted.index("most others wait on") and paper.index("never get back") < paper.index("most others wait on")


def test_a_question_about_a_way_needs_no_step_of_its_own():
    from esoi.structure.library_adoption import carry_out
    assert carry_out.stepped({"kind": "add-alternative", "question": "What else?"}) == {"kind": "add-alternative", "question": "What else?"}      # it ended `esoi next` with a KeyError


def test_the_solution_alone_is_handed_over_with_both_ways(chair):
    chair(f'override fill --implementation "{A}" --implementation "{B}" --why "Both" --by Lina --apply')
    chair(f'attest fill "{A}" --result 6 --nothing-crossed')
    said = chair("next fill")
    assert A in said and B in said and "attest fill message-old-clients --result NUMBER" in said and "4 tries" not in said


def test_on_the_day_a_long_reason_is_begun_and_not_repeated_whole(chair):
    chair(f'override fill --implementation "{A}" --why "It costs no evening. {"More was said about it. " * 12}" --by Lina --look 2990-02-05 --apply')
    path = chair.root / "esoi" / "knowledge.csv"
    path.write_text(path.read_text(encoding="utf-8").replace("2990-02-05", TODAY), encoding="utf-8")
    first = chair("next").splitlines()[0]
    assert "The decision was: It costs no evening. (the rest stands under “Already decided”" in first and "More was said" not in first and "Then decide whether it stays" in first
