"""Alternatives in words and results a person notes by hand, from the first line to a choice; and the cases, messages and way out around them."""
import json
import shlex
import subprocess
import sys

import pytest

from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry.template_sync.interface import bundled_stamp, template_version
from esoi.__main__ import main
from esoi.optimization.leaderboard import noted_by_hand, noted_standing
from esoi.optimization.measurement_harness.scripted_check import expect
from esoi.structure.intent_registry.specify_from_code.newsolution import first_case
from esoi.structure.intent_registry.tables import read_csv

JUMP = '''from esoi import implementation, solution


@solution("jump-buffer")
def jump_buffer(ms: int, held: bool = False) -> bool:
    """Whether a late jump still counts."""


@implementation("jump-buffer", "simple")
def simple(ms, held=False):
    return ms < 80


@implementation("jump-buffer", "generous")
def generous(ms, held=False):
    return ms < 150
'''


@pytest.fixture
def bread(tmp_path, capsys):
    """A project with no code: one intent, one solution, two alternatives in words, and no metric yet."""
    def run(*argv):
        code = main(["--config", str(tmp_path), *argv])
        said = capsys.readouterr()
        return code, said.out + said.err
    (tmp_path / "esoi.toml").write_text(f"records.template_version = {template_version(bundled_stamp())}\n", encoding="utf-8")
    assert run("intent", "add", "bread", "--vision", "Neighbours buy my bread", "--apply")[0] == 0
    assert run("new", "solution", "find-buyers", "Find people who buy bread", "--apply")[0] == 0
    for words in ("Ask ten customers", "Tuesday market"):
        assert run("new", "implementation", "find-buyers", words, "--apply")[0] == 0
    run.root = tmp_path
    return run


def selected(project, sid="find-buyers"):
    return next(r for r in read_csv(project.root / "esoi" / "solutions.csv") if r["solution_id"] == sid)["selected"]


def note(project, name, result, *more):
    code, said = project("attest", "find-buyers", name, "--result", result, *more)
    assert code == 0, said
    return said


def known(project, sid="find-buyers", answer="yes"):
    """Everything answered that is asked before a figure or a proposal: each note was a separate event, and both ways were tried under the same conditions."""
    config = config_module.load(project.root)
    for _ in range(9):
        asks = noted_standing.comparison(config, sid).verdict.asks
        if asks is None or not asks.claim:
            break
        code, said = project(*shlex.split(asks.command.replace("YOUR ANSWER", answer))[1:])
        assert code == 0, (asks, said)
    return project


def measured(project, words, better="--higher-is-better"):
    assert project("new", "metric", "find-buyers", words, *([better] if better else []), "--apply")[0] == 0
    return project


def test_words_only_from_an_intent_to_a_choice(bread):
    code, said = bread("new", "metric", "find-buyers", "Share of people asked who buy", "--higher-is-better", "--apply")
    assert code == 0 and "No program measures" in said and not (bread.root / "evaluation").exists()
    assert bread("new", "implementation", "find-buyers", "A shop window", "--apply")[0] == 0   # after the metric too
    for name, result in (("Tuesday market", "8/10"), ("tuesday-market", "0.7"), ("Ask ten customers", "30%"), ("ask-ten-customers", "0.2")):
        code, said = bread("attest", "find-buyers", name, "--result", result, "--reason", "what happened")
        assert code == 0
    assert "can't tell yet: tuesday-market has the better average so far" in said and "with so few results" in said and "Share of people asked who buy; higher counts as better" in said
    board = bread("leaderboard")[1]
    assert "75% on average (2 results: 8/10, 0.7)" in board and "NOT MEASURED  find-buyers: A shop window" in board and "tokens" not in board
    assert bread("select", "--promote", "find-buyers")[0] == 0 and selected(bread) == ""   # a lead that may be chance is only proposed
    for name, result in (("Tuesday market", "8/10"), ("Tuesday market", "0.9"), ("Ask ten customers", "30%"), ("Ask ten customers", "0.2")):
        bread("attest", "find-buyers", name, "--result", result)
    code, said = known(bread)("select", "--promote", "find-buyers")
    assert code == 0 and "rarely" in said and "proposed: tuesday-market" in said and selected(bread) == ""
    assert "never choose by themselves" in said and "harder days" in said   # however clear, a person decides, and is told where the gap may come from
    assert bread("select", "--promote", "find-buyers", "--apply")[0] == 0 and selected(bread) == ""
    assert "nothing is chosen yet" in bread("select", "find-buyers")[1]


def test_a_note_and_a_pick_by_feel_need_no_metric(bread):
    assert bread("attest", "find-buyers", "Tuesday market", "--result", "pass", "--on", "2026-12-15", "--author", "Ana")[0] == 0
    rows = read_csv(next(bread.root.rglob("results.csv")))
    assert rows[0]["date"] == "2026-12-15" and rows[0]["sample"] == noted_by_hand.MARK and "Ana" in rows[0]["details"]
    code, said = bread("override", "find-buyers", "--implementation", "Ask ten customers", "--why", "a person tried both and it felt better", "--apply")
    assert code == 0 and "ask-ten-customers" in said and "add code" not in said


@pytest.mark.parametrize("extra, says", [(["--result", "1", "--on", "yesterday"], "YYYY-MM-DD"), (["--on", "2026-12-15"], "--result")])
def test_a_note_that_cannot_be_read_says_what_is_accepted(bread, extra, says):
    code, said = bread("attest", "find-buyers", "Tuesday market", *extra)
    assert code == 2 and says in said and not list(bread.root.rglob("results.csv"))
    assert "Tuesday market" not in bread("attest", "find-buyers", "Radio", "--result", "1")[1] and "not an alternative" in bread("attest", "find-buyers", "Radio", "--result", "1")[1]


def test_running_words_says_how_to_note_them(bread):
    code, said = bread("run", "find-buyers", "--impl", "tuesday-market")
    assert code == 2 and "esoi attest find-buyers" in said and "usage" not in said


def row(impl, value, sample=noted_by_hand.MARK, line="0"):
    return {"impl": impl, "date": "2026-12-01", "cases": "1", "passed": value, "sample": sample, "details": "", "line": line}


def test_a_program_run_is_kept_apart_and_a_line_that_holds_no_number_counts_for_nothing():
    run = {"impl": "a", "date": "2026-12-02", "cases": "9", "passed": "9", "sample": ""}
    held = noted_by_hand.fold({"a": [row("a", "45"), row("a", "oops"), run], "b": [row("b", "60", noted_by_hand.LOWER)]})
    assert held["a"][0] == run and held["a"][-1]["balanced"] == "-45" and held["a"][-1]["cases"] == "1"


def verdict(direction="higher", **values):
    return noted_standing.compare({i: [noted_by_hand.try_of(row(i, str(v))) for v in found] for i, found in values.items()}, direction)


def test_how_sure_is_the_exact_chance_and_turns_sure_with_enough_results():
    assert noted_standing.chance([1, 1], [0, 0]) == pytest.approx(2 / 6)
    assert noted_standing.chance([1] * 4, [0] * 4) == pytest.approx(2 / 70)
    assert noted_standing.chance([5, 6, 7], [1, 2, 3]) == pytest.approx(2 / 20)
    assert noted_standing.chance([1, 0], [1, 0]) == 1.0
    assert noted_standing.chance([2.0] * 15 + [0.0], [0.0] * 16) < 0.01   # too many ways to count: a fixed sample
    assert verdict(a=[1] * 4, b=[0] * 4).sure and "rarely" in verdict(a=[1] * 4, b=[0] * 4).text
    one = verdict(a=[0.9], b=[0.3])
    assert one.ahead == "a" and not one.sure and "can't tell yet" in one.text and "in 100" not in one.text and "at least 4 of each" in one.text
    assert verdict("lower", a=[45], b=[60]).ahead == "a" and verdict("", a=[45], b=[60]).ahead == ""


def test_a_lead_that_may_be_chance_is_shown_with_its_reasons_and_the_command_to_decide(bread):
    note(measured(bread, "Share of people asked who buy"), "Tuesday market", "9/10", "--reason", "sunny day")
    note(bread, "Ask ten customers", "3/10", "--reason", "two were away")
    for more in ([], ["--apply"]):
        code, said = bread("select", "--promote", "find-buyers", *more)
        assert code == 0 and selected(bread) == ""
    assert "sunny day" in said and "two were away" in said and "can't tell yet" in said and "times in 100" not in said
    assert 'A person decides: `esoi override find-buyers --implementation NAME --why "YOUR REASON" --by NAME --apply`' in said and "nothing is proposed" in said


def test_a_crossed_line_is_never_outweighed_by_the_number(bread):
    measured(bread, "Share of people asked who buy")
    for _ in range(5):
        note(bread, "Tuesday market", "10/10")
        note(bread, "Ask ten customers", "2/10")
    said = note(bread, "Tuesday market", "10/10", "--crossed", "one child fell ill")
    assert "\nfind-buyers: tuesday-market crossed a line: one child fell ill" in said and "--happened in place of --crossed" in said
    code, said = bread("select", "--promote", "find-buyers")
    assert code == 0 and selected(bread) == "" and said.startswith("find-buyers: tuesday-market crossed a line") and "--implementation NAME" in said and "nothing is proposed" in said
    bread("specs", "set", "metric-find-buyers", "purpose", "Loaves sold", "--by", "person")
    assert "crossed a line: one child fell ill" in bread("select", "--promote", "find-buyers")[1]   # other words for the metric don't undo what happened


def stages(project, text, metric="metric-find-buyers"):
    code, said = project("specs", "set", metric, "cascading_conditionals", text, "--by", "person")
    assert code == 0, said


def test_noted_results_obey_the_gate_and_the_person_a_stage_asks_for(bread):
    measured(bread, "Share of people asked who buy")
    for _ in range(4):
        note(bread, "Tuesday market", "9/10")
        note(bread, "Ask ten customers", "2/10")
    stages(bread, "safety [by=human]")
    assert "asks for a person's decision (stage safety)" in bread("select", "--promote", "find-buyers")[1] and selected(bread) == ""
    stages(bread, "safety [gate=all-pass]")
    assert "didn't pass every time" in bread("select", "--promote", "find-buyers")[1] and selected(bread) == ""


def test_a_first_plain_number_asks_which_way_is_better_and_the_answer_is_kept(bread):
    measured(bread, "Minutes in the queue", "")
    code, said = bread("attest", "find-buyers", "Tuesday market", "--result", "45")
    assert code == 0 and "No result is noted yet" in said and "--higher-is-better" in said and "--lower-is-better" in said and not list(bread.root.rglob("results.csv"))
    assert "lower counts as better" in note(bread, "Tuesday market", "45", "--lower-is-better")
    assert "tuesday-market has the better average so far" in note(bread, "Ask ten customers", "60")
    assert "ask-ten-customers has the better average so far" in note(bread, "Ask ten customers", "61", "--higher-is-better")   # what was said last holds


def test_a_metric_that_says_lower_is_better_needs_no_flag(bread):
    note(measured(bread, "Dollars lost per acre", "--lower-is-better"), "Tuesday market", "40")
    assert "lower counts as better (as written with the metric)" in note(bread, "Ask ten customers", "300") and "tuesday-market has the better average so far" in note(bread, "Ask ten customers", "250")


def test_a_persons_override_holds_until_a_person_lifts_it(bread):
    measured(bread, "Share of people asked who buy")
    code, said = bread("override", "find-buyers", "--implementation", "Ask ten customers", "--why", "Council: they voted for it", "--by", "Ana", "--apply")
    assert code == 0 and "holds until a person lifts it" in said and "switching back" not in said
    for _ in range(5):
        note(bread, "Tuesday market", "9/10")
        note(bread, "Ask ten customers", "2/10")
    known(bread)
    for more in ([], ["--apply"]):
        said = bread("select", "--promote", "find-buyers", *more)[1]
        assert "Ana chose ask-ten-customers (“Council: they voted for it”)" in said and "proposed: tuesday-market" in said and selected(bread) == "ask-ten-customers"
    assert bread("override", "find-buyers", "--lift", "--why", "the vote was repeated", "--by", "Ana", "--apply")[0] == 0
    assert bread("select", "--promote", "find-buyers")[0] == 0 and selected(bread) == "ask-ten-customers"   # results noted by hand only propose, also then
    assert bread("override", "find-buyers", "--implementation", "Tuesday market", "--why", "keep it", "--apply")[0] == 0
    assert "nothing to change" in bread("override", "find-buyers", "--implementation", "Tuesday market", "--why", "keep it", "--apply")[1]


def test_an_ai_is_never_recorded_as_the_person_who_overrides(bread, monkeypatch):
    monkeypatch.setenv("AI_AGENT", "1")
    for by in ([], ["--by", "ai"], ["--by", "claude"], ["--by", "Codex agent"]):
        code, said = bread("override", "find-buyers", "--implementation", "Tuesday market", "--why", "I prefer it", *by, "--apply")
        assert code != 0 and "ask them" in said and selected(bread) == ""
    code, said = bread("override", "find-buyers", "--implementation", "Tuesday market", "--why", "her word", "--by", "Ana", "--apply")
    assert code == 0 and "the decision of Ana, written down by an AI agent" in said and "written down by an AI agent" in (bread.root / "esoi" / "knowledge.csv").read_text(encoding="utf-8")


def column(project, name, sid="find-buyers"):
    return next(r for r in read_csv(project.root / "esoi" / "solutions.csv") if r["solution_id"] == sid).get(name, "")


def clear_lead(project, words="Share of people asked who buy"):
    measured(project, words)
    for _ in range(5):
        note(project, "Tuesday market", "pass")
        note(project, "Ask ten customers", "fail")
    known(project)


def test_what_happened_meanwhile_is_shown_and_strikes_nothing_out(bread):
    measured(bread, "Share of good nights")
    note(bread, "Ask ten customers", "2/10")
    said = note(bread, "Tuesday market", "9/10", "--happened", "a slip on the way home")
    assert "[happened meanwhile: a slip" not in said and "crossed a line" not in said
    said = bread("select", "--promote", "find-buyers")[1]
    assert "[happened meanwhile: a slip on the way home]" in said and "nothing is proposed" in said


def test_a_crossing_is_taken_back_by_repeating_the_note_with_happened(bread):
    measured(bread, "Share of good nights")
    note(bread, "Ask ten customers", "2/10")
    assert "crossed a line: a slip" in note(bread, "Tuesday market", "9/10", "--reason", "a hard week", "--crossed", "a slip")
    said = note(bread, "Tuesday market", "9/10", "--happened", "A slip")
    assert "crossed a line" not in said and "(1 result: 9/10)" in said
    assert "a hard week [happened meanwhile: A slip]" in bread("select", "--promote", "find-buyers")[1]
    assert "crossed a line: a slip" in note(bread, "Tuesday market", "9/10", "--crossed", "a slip")   # and the other way round


def test_the_first_note_says_where_it_is_kept(bread):
    said = note(bread, "Tuesday market", "pass")
    assert said.startswith("Before your first note: it is stored as plain text") and "git keeps it" in said and "Before your first note" not in note(bread, "Tuesday market", "fail")


def test_promotion_automatic_does_not_select_on_notes_either(bread):
    clear_lead(bread)
    bread("specs", "set", "find-buyers", "promotion", "automatic", "--by", "person")
    assert "proposed: tuesday-market" in bread("select", "--promote", "find-buyers", "--apply")[1] and selected(bread) == ""


def test_who_chose_when_and_why_is_stored_and_shown(bread):
    clear_lead(bread)
    assert bread("override", "find-buyers", "--implementation", "Tuesday market", "--why", "the market is near", "--by", "Ana", "--apply")[0] == 0
    stored = column(bread, "selected_by")
    assert stored.startswith("chosen 20") and "by Ana: the market is near" in stored
    assert bread("check", "--write-docs")[0] == 0
    page = (bread.root / "esoi" / "README.md").read_text(encoding="utf-8")
    assert f"Who chose it:** {stored}" in page and "harder days" in page
    assert bread("override", "find-buyers", "--lift", "--why", "a new season", "--by", "Ana", "--apply")[0] == 0
    assert "the market is near; no longer held since" in column(bread, "selected_by") and "lifted by Ana: a new season" in column(bread, "selected_by")


def test_only_the_owner_or_a_stand_in_they_let_choose_overrides(bread):
    bread("specs", "set", "bread", "owner", "Reed", "--by", "person")
    away = ["away", "Reed", "--intent", "bread", "--until", "2999-01-01", "--stand-in", "Diaz", "--why", "leave", "--apply"]
    choose = ["override", "find-buyers", "--implementation", "Tuesday market", "--why", "near", "--apply"]
    code, said = bread(*choose, "--by", "Nobody")
    assert code == 2 and "'Nobody' does not decide here: the owner of bread decides (Reed)" in said
    assert "Say who decides with --by NAME: the owner of bread is Reed" in bread(*choose)[1]
    assert "may not choose which way is used" in bread(*away)[1]
    code, said = bread(*choose, "--by", "Diaz")
    assert code == 2 and "owner only" in said and "--may-choose" in said and selected(bread) == ""
    assert "Diaz may also choose" in bread(*away, "--may-choose")[1]
    assert bread(*choose, "--by", "diaz")[0] == 0 and selected(bread) == "tuesday-market"
    lift = ["override", "find-buyers", "--lift", "--why", "no", "--apply"]
    assert bread(*lift, "--by", "Nobody")[0] == 2 and bread(*lift, "--by", "Reed")[0] == 0
    assert bread("check", "--write-docs")[0] == 0
    assert "Reed (Reed is away until 2999-01-01; Diaz covers until then and may choose the way in use)" in (bread.root / "esoi" / "README.md").read_text(encoding="utf-8")


def test_a_bare_nought_or_one_of_a_count_is_a_number(bread):
    measured(bread, "Days crashed afterwards", "")
    code, said = bread("attest", "find-buyers", "Tuesday market", "--result", "0")
    assert code == 0 and "No result is noted yet" in said and "--lower-is-better" in said
    for _ in range(4):
        note(bread, "Tuesday market", "0", "--lower-is-better")
        said = note(bread, "Ask ten customers", "1")
    assert "went well" not in said and "0 in 4 tries" in said and "4 in 4 tries" in said and "tuesday-market is ahead" in said
    assert "pass" in bread("attest", "find-buyers", "Tuesday market", "--result", "pass")[1]   # a share beside counts is refused


def test_a_share_above_the_whole_is_refused(bread):
    code, said = bread("attest", "find-buyers", "Tuesday market", "--result", "120%")
    assert code == 2 and "from 0% to 100%" in said and "such as 120" in said and not list(bread.root.rglob("results.csv"))


def test_each_metric_says_how_sure_and_a_count_has_a_limit_in_its_own_unit(bread):
    measured(bread, "Share of weeks with bread left")
    assert bread("specs", "add", "bread", "metric", "Dollars of flour in stock", "--solution", "find-buyers", "--apply")[0] == 0
    stock = next(r["metric_id"] for r in read_csv(bread.root / "esoi" / "metrics.csv") if "flour" in r["purpose"])
    for _ in range(4):
        note(bread, "Tuesday market", "90%")
        note(bread, "Ask ten customers", "70%")
        note(bread, "Tuesday market", "$60000", "--metric", stock, "--lower-is-better")
        note(bread, "Ask ten customers", "$10000", "--metric", stock)
    said = bread("select", "--promote", "find-buyers")[1]
    assert "How sure, “Share of weeks with bread left”: tuesday-market is ahead" in said and "How sure, “Dollars of flour in stock”: ask-ten-customers is ahead" in said
    assert "one is traded for the other" in said and f"{stock} cascading_conditionals \"by-hand [limit=NUMBER]\"" in said
    stages(bread, "by-hand [limit=20000]", stock)
    said = bread("select", "--promote", "find-buyers")[1]
    assert "tuesday-market has $60000 on “Dollars of flour in stock”, above its limit of $20000" in said and "ask-ten-customers is the only one left" in said


def test_how_many_more_tries_fits_how_they_were_paired(bread):
    held = {impl: [noted_by_hand.Try(impl, "2026-12-01", noted_by_hand.read_result(v), v, condition=f"week {n}") for n in range(4)] for impl, v in (("a", "0.9"), ("b", "0.4"))}
    assert "at least 6 conditions (weeks, places) with both tried in each; there are 4" in noted_standing.compare(held, "higher").text
    six = {impl: [noted_by_hand.Try(impl, "2026-12-01", found[0].result, found[0].said, condition=f"week {n}") for n in range(6)] for impl, found in held.items()}
    assert noted_standing.compare(six, "higher").sure


def test_a_vote_counts_each_answer_and_one_try_counts_once(bread):
    measured(bread, "Share of members who vote yes")
    assert "26/30 is one try, not 30 separate answers" in note(bread, "Tuesday market", "26/30")
    assert "26/30 is 30 separate answers" in note(bread, "Tuesday market", "26/30", "--each-separate")   # said again with more: it replaces the note
    said = note(bread, "Ask ten customers", "3/30", "--each-separate")
    assert "26 of 30 (86.7%; 1 result: 26/30)" in said and "rarely" not in said
    assert "rarely" in known(bread)("select", "find-buyers")[1]
    assert {r["said"] for r in read_csv(next(bread.root.rglob("results.csv")))} == {"26/30", "3/30"}
    assert "proposed: tuesday-market" in bread("select", "--promote", "find-buyers")[1] and selected(bread) == ""
    code, said = bread("attest", "find-buyers", "Tuesday market", "--result", "80%", "--each-separate")
    assert code == 2 and "26/30" in said


def test_a_share_and_a_plain_number_are_not_mixed(bread):
    note(measured(bread, "Dollars left per acre"), "Tuesday market", "-40", "--higher-is-better")
    code, said = bread("attest", "find-buyers", "Tuesday market", "--result", "3/10")
    assert code == 2 and "3/10 is a share" in said and "-40, a plain number" in said and len(read_csv(next(bread.root.rglob("results.csv")))) == 1


def test_results_noted_under_other_words_are_set_aside_until_confirmed(bread):
    note(measured(bread, "Hours covered per euro"), "Tuesday market", "9/10", "--higher-is-better")
    bread("specs", "set", "metric-find-buyers", "purpose", "Share of members who vote yes", "--by", "person")
    said = note(bread, "Ask ten customers", "26/30", "--higher-is-better")
    assert "Set aside: 1 result of tuesday-market from before, when the metric was “Hours covered per euro”" in said and "90%" not in said and "only ask-ten-customers" in said
    code, said = bread("attest", "find-buyers", "Tuesday market", "--reason", "the same count in other words")
    assert code == 0 and "90%" in said and "set aside" not in said
    assert "already counts" in bread("attest", "find-buyers", "Tuesday market", "--reason", "again")[1]


def test_like_is_compared_with_like(bread):
    measured(bread, "Euros per visit")
    note(bread, "Tuesday market", "5000", "--higher-is-better", "--where", "North")
    assert "this comparison isn't fair" in note(bread, "Ask ten customers", "9000", "--where", "south")
    note(bread, "Ask ten customers", "3000", "--where", "north")
    said = bread("select", "--promote", "find-buyers")[1]
    assert "tuesday-market has the better average so far" in said and "Compared only where each was tried: north" in said and selected(bread) == ""


def test_numbers_are_read_and_shown_as_people_write_them(bread):
    for text, value in (("12000", 12000), ("€5200", 5200), ("5200 €", 5200), ("€5.200,00", 5200), ("1,234,567", 1234567), ("1,2", 1.2), ("-€40", -40), ("−40", -40), ("$1,234.50", 1234.5), ("80%", 0.8), ("yes", 1)):
        assert noted_by_hand.read_result(text).value == pytest.approx(value)
    for text in ("12,000", "€1.200", "3/0", "12/10", "€5/10", "nan", ""):
        with pytest.raises(ValueError):
            noted_by_hand.read_result(text)
    assert [noted_by_hand.figure(v) for v in (5360, 5362.54, 4.15, 0.75, 12000000, -40)] == ["5360", "5362.5", "4.15", "0.75", "12000000", "-40"]
    note(measured(bread, "Euros per visit"), "Tuesday market", "€5200", "--higher-is-better")
    assert "€5360 on average" in note(bread, "Tuesday market", "€5520")


def test_each_party_has_a_floor_that_only_acceptable_ways_pass(bread):
    measured(bread, "Share of nights Ana slept")
    assert bread("specs", "add", "bread", "metric", "Share of evenings Ben played (higher is better)", "--solution", "find-buyers", "--apply")[0] == 0
    ben = next(r["metric_id"] for r in read_csv(bread.root / "esoi" / "metrics.csv") if "Ben" in r["purpose"])
    for _ in range(4):
        note(bread, "Tuesday market", "9/10")
        note(bread, "Ask ten customers", "7/10")
        note(bread, "Tuesday market", "1/10", "--metric", ben)
        note(bread, "Ask ten customers", "8/10", "--metric", ben)
    assert "No floor is written for" in bread("select", "--promote", "find-buyers")[1] and selected(bread) == ""
    stages(bread, "by-hand [min-pass-rate=0.6]")
    stages(bread, "by-hand [min-pass-rate=0.6]", ben)
    said = bread("select", "--promote", "find-buyers")[1]
    assert "ask-ten-customers is the only one left" in said and "tuesday-market has 10% on “Share of evenings Ben played”, below its floor of 60%" in said
    stages(bread, "by-hand [min-pass-rate=0.95]", ben)
    said = bread("select", "--promote", "find-buyers")[1]
    assert "no alternative is left to choose" in said and "nothing is proposed" in said and selected(bread) == ""


def test_the_pages_show_what_was_noted(bread):
    note(measured(bread, "Share of people asked who buy"), "Tuesday market", "9/10", "--reason", "sunny | busy")
    assert bread("check", "--write-docs")[0] == 0
    page = (bread.root / "esoi" / "README.md").read_text(encoding="utf-8")
    assert "*Noted by hand*" in page and "sunny / busy" in page and "not measured" not in page and "not backed by a measurement" not in page


def test_a_plain_answer_is_expected_as_itself():
    for value in (True, False, 3, 4.5, "x", [1, 2], None):
        assert expect.check(value, {"eq": {"value": value}}) == [] and (isinstance(value, dict) or expect.check(value, value) == [])
    assert expect.check(True, {"eq": {"text": True}}) == [] and expect.check(True, {"eq": {"text": "True"}}) == [] and expect.check((1, 2), [1, 2]) == []
    assert expect.check(4.23, {"approx": {"value": [4.2, 0.1]}}) == []
    assert expect.check(1, True) and expect.check("True", True) and expect.check(False, {"eq": {"text": True}})
    assert 'write "expect": true' in expect.check(True, "True")[0]
    assert "holds no check" in expect.check(True, {"value": True})[0]   # never passes by checking nothing
    assert "no part named 'total'" in expect.check(4, {"eq": {"total": 4}})[0]


def test_the_first_case_comes_from_the_signature():
    assert json.loads(first_case("ms: int, held: bool=False", "bool"))[0] == {"id": "C-1", "kind": "run", "area": "example", "args": {"ms": 1}, "expect": True}
    assert json.loads(first_case("self, items: List[str], *, rate: float", "Dict[str, int]"))[0]["args"] == {"items": [], "rate": 1.0}


@pytest.fixture
def game(tmp_path, capsys):
    def run(*argv):
        code = main(["--config", str(tmp_path), *argv])
        said = capsys.readouterr()
        return code, said.out + said.err
    (tmp_path / "esoi.toml").write_text('package = "notedgame"\nrecords.template_version = 16\n', encoding="utf-8")
    (tmp_path / "notedgame").mkdir()
    (tmp_path / "notedgame" / "__init__.py").write_text("", encoding="utf-8")
    (tmp_path / "notedgame" / "jump.py").write_text(JUMP, encoding="utf-8")
    assert run("intent", "add", "game", "--vision", "Jumps feel fair", "--apply")[0] == 0
    assert run("specs", "sync", "--apply")[0] == 0
    run.root = tmp_path
    return run


def test_a_new_metric_writes_what_run_needs(game):
    code, said = game("run", "jump-buffer", "--impl", "simple")
    assert code == 2 and "esoi new metric jump-buffer" in said
    assert game("new", "metric", "jump-buffer", "Share judged right", "--apply")[0] == 0
    folder = game.root / "evaluation" / "components" / "jump_buffer"
    assert json.loads((folder / "cases.json").read_text())[0]["expect"] is True and (folder / "score.py").is_file()
    code, said = game("run", "jump_buffer", "--impl", "simple")
    assert code == 0 and "1/1 passed" in said
    assert "S21" not in game("check")[1]
    (folder / "score.py").rename(folder / "score.txt")
    code, said = game("run", "jump_buffer", "--impl", "simple")
    assert code == 2 and "missing" in said and "score.py" in said and "cases.json (" not in said


def test_leaving_esoi_keeps_the_calls_working_without_the_package(game):
    assert game("specs", "set", "jump-buffer", "selected", "generous", "--by", "person")[0] == 0
    code, said = game("select", "--standalone", str(game.root / "plain.py"))
    assert code == 0 and "notedgame/jump.py" in said and "delete esoi/" in said
    (game.root / "notedgame" / "jump.py").write_text(JUMP.replace("from esoi", "from plain"), encoding="utf-8")
    code = ("import sys; from notedgame.jump import jump_buffer, simple; from plain import override\n"
            "assert jump_buffer(100) and not jump_buffer(100, using='simple') and not simple(100) and 'esoi' not in sys.modules\n"
            "with override('jump-buffer', 'simple'): assert not jump_buffer(100)")
    assert subprocess.run([sys.executable, "-c", code], cwd=game.root, capture_output=True, text=True).stderr == ""


def test_a_call_without_specifications_names_the_ways_on(tmp_path):
    (tmp_path / "lonely.py").write_text(JUMP, encoding="utf-8")
    done = subprocess.run([sys.executable, "-c", "import lonely; lonely.jump_buffer(1)"], cwd=tmp_path, capture_output=True, text=True)
    assert "esoi select --snapshot" in done.stderr and "--standalone" in done.stderr


def harmed(project):
    """The way in use has hurt someone, and the owner has not answered it."""
    measured(project, "Share of people asked who buy")
    assert project("override", "find-buyers", "--implementation", "tuesday-market", "--why", "it is near", "--by", "Mara", "--apply")[0] == 0
    note(project, "Tuesday market", "8/10", "--crossed", "a neighbour was hurt")


def test_a_harm_from_the_way_in_use_is_said_first_until_a_person_answers_it(bread):
    harmed(bread)
    said = bread("check")[1]
    assert said.splitlines()[0].startswith("tuesday-market, the way in use for find-buyers, crossed a line: a neighbour was hurt") and "Stop it:" in said and "Keep it:" in said
    assert "a neighbour was hurt" in json.loads(bread("check", "--json")[1])["harms_in_use"][0]
    assert json.loads(bread("next", "--json")[1])["act"]["kind"] == "harm-in-use" and "a neighbour was hurt" in bread("next")[1]
    code, said = bread("override", "find-buyers", "--implementation", "tuesday-market", "--why", "the stall is fenced off now", "--by", "Mara", "--apply")
    assert code == 0 and "knowing that it crossed a line: a neighbour was hurt" in column(bread, "selected_by")
    assert "a neighbour was hurt" not in bread("check")[1] and json.loads(bread("next", "--json")[1])["act"]["kind"] != "harm-in-use"
    note(bread, "Tuesday market", "7/10", "--crossed", "a child was hurt")   # a new harm is asked about again, and only that one
    assert "a child was hurt" in bread("check")[1].splitlines()[0] and "neighbour" not in bread("check")[1].splitlines()[0]


def test_a_harm_from_a_way_not_in_use_is_not_an_alarm(bread):
    harmed(bread)
    bread("override", "find-buyers", "--implementation", "ask-ten-customers", "--why", "someone was hurt", "--by", "Mara", "--apply")
    assert "the way in use" not in bread("check")[1]


def test_words_an_ai_adds_are_recorded_as_the_ais(bread, monkeypatch):
    def words(sid):
        return column(bread, "human_written_fields", sid)
    assert "purpose" in words("find-buyers")
    monkeypatch.setenv("AI_AGENT", "1")
    assert bread("new", "solution", "keep-buyers", "Keep people coming back", "--apply")[0] == 0
    assert bread("new", "metric", "keep-buyers", "Share who come back", "--higher-is-better", "--apply")[0] == 0
    metric = next(r for r in read_csv(bread.root / "esoi" / "metrics.csv") if "come back" in " ".join(r.values()))
    assert "purpose" not in words("keep-buyers") and not metric.get("human_written_fields", "")
    assert bread("new", "solution", "thank-buyers", "Thank them", "--by", "person", "--apply")[0] == 0 and "purpose" in words("thank-buyers")


@pytest.mark.parametrize("name", ["パンを焼く", "Испечь хлеб", "خبز الخبز", "做面包 2"])
def test_a_name_in_any_script_gets_an_id_of_its_own(bread, name):
    from esoi.structure.intent_registry.tables import id_of
    assert id_of("Café à la crème") == "cafe-a-la-creme" and id_of("Straße") == "strasse" and id_of(" ?! ") == ""
    assert id_of(name).isascii() and "name-" in id_of(name) and id_of(name) != id_of(name + name)
    code, said = bread("new", "implementation", "find-buyers", name, "--apply")
    assert code == 0, said
    assert name in (bread.root / "esoi" / "implementations.csv").read_text(encoding="utf-8")
    assert bread("attest", "find-buyers", name, "--result", "pass")[0] == 0


def answer(project, key, words):
    code, said = project("knowledge", "add", "--solution", "find-buyers", "--claim", f"{noted_by_hand.ASKED[key]}: {words}", "--source", "person: Ana", "--apply")
    assert code == 0, said


def answered(project, never="skip", often="skip"):
    for key, words in (("who", "skip"), ("never", never), ("often", often)):
        answer(project, key, words)


def test_before_it_says_go_next_asks_who_decides_what_must_not_happen_and_how_often(bread):
    measured(bread, "Share of people asked who buy")
    for key, asks in (("who", "who decides"), ("never", "What must not happen to anyone"), ("often", "How often can you try it")):
        said = bread("next")[1]
        assert asks in said and "answer skip" in said and "go and do it" not in said
        answer(bread, key, {"who": "skip", "never": "Someone falls ill", "often": "twice a week"}[key])
    said = bread("next")[1]
    assert "go and do it" in said and "Must not happen: Someone falls ill" in said
    said = note(bread, "Tuesday market", "9/10")
    assert "must not happen: Someone falls ill" in said and "Did anything happen that must not (Someone falls ill)?" in said and "--crossed" in said and "--happened" in said


def test_next_never_presents_the_way_typed_first_as_advice(bread):
    measured(bread, "Share of people asked who buy")
    answered(bread)
    said = bread("next")[1]
    assert "try both in turn" in said and "None has been tried yet" in said and "your choice, not advice" in said and "attest find-buyers ask-ten-customers" not in said and "20" not in said.split("Look again")[1]
    note(bread, "Ask ten customers", "5/10")
    said = bread("next")[1]
    assert "Fewer tries so far: Tuesday market (tries: Ask ten customers 1, Tuesday market 0)" in said and "attest find-buyers tuesday-market" in said
    for way in ("Ask ten customers", "Tuesday market") * 4:
        note(bread, way, "5/10")
    assert "esoi select --promote find-buyers" in bread("next")[1]
    assert json.loads(bread("next", "--all", "--json")[1])["act"].get("look_on") is None   # --all goes on to the empty fields
    bread("override", "find-buyers", "--implementation", "tuesday-market", "--why", "near", "--apply")
    assert "this way: Tuesday market, which was chosen" in bread("next")[1]


def test_the_day_to_look_follows_how_often_it_can_be_tried(bread):
    import datetime
    measured(bread, "Share of people asked who buy")
    answered(bread, often="every day")
    assert (datetime.date.today() + datetime.timedelta(days=8)).isoformat() in bread("next")[1]
    answer(bread, "often", "when it rains")
    assert "go and do it" in bread("next")[1]      # a sentence takes no answer of the list away
    answer(bread, "often", "2999-01-01")
    assert "Look on 2999-01-01, the day you chose" in bread("next")[1]
    answer(bread, "look", "skip")
    answer(bread, "often", "once")
    said = bread("next")[1]
    assert "Start with whichever you like, or with all at once" in said and "You decide by" in said and "won't work" not in said


def test_each_place_is_shown_before_any_average_and_one_that_goes_the_other_way_is_named(bread):
    measured(bread, "Dollars earned in a week")
    for place, market, asked in (("downtown", "3000", "4000"), ("airport", "6000", "4000"), ("mall", "6000", "5000")):
        said = note(bread, "Tuesday market", market, "--where", place, "--higher-is-better")
        assert "by place" not in said or place != "downtown"
        note(bread, "Ask ten customers", asked, "--where", place)
    said = bread("select", "--promote", "find-buyers")[1]
    assert "  downtown: ask-ten-customers has the better average, over few results (ask-ten-customers 4000, tuesday-market 3000)" in said and "  airport: tuesday-market has the better average, over few results" in said
    assert "downtown goes the other way: ask-ten-customers has the better average there, although tuesday-market has it over all" in said and said.index("goes the other way") < said.index("on average")


def test_a_line_crossed_at_one_place_asks_whether_it_rules_the_way_out_everywhere(bread):
    measured(bread, "Dollars earned in a week")
    for place in ("airport", "mall"):
        note(bread, "Tuesday market", "6000", "--where", place, "--higher-is-better")
        note(bread, "Ask ten customers", "4000", "--where", place)
    said = note(bread, "Tuesday market", "5000", "--where", "mall", "--crossed", "a cook quit")
    assert "This happened at mall, and tuesday-market is ruled out everywhere for now. Is that right?" in said and "--only-there" in said
    assert "  airport: only ask-ten-customers is left (4000); tuesday-market (6000) is ruled out\n" in said
    said = note(bread, "Tuesday market", "5000", "--where", "mall", "--crossed", "a cook quit", "--only-there")   # said again: it replaces the note
    assert "ruled out only there" in said and "airport: tuesday-market has the better average, over few results" in said and "tuesday-market (5500) is ruled out there" in said and "(2 results: 4000, 4000)" in said
    said = bread("select", "--promote", "find-buyers")[1]
    assert "can't be the one way for every place" in said and "proposed: tuesday-market" not in said and said.count("a cook quit (20") == 1
    assert bread("attest", "find-buyers", "Tuesday market", "--result", "5", "--crossed", "x", "--only-there")[0] == 2


def test_after_a_harm_it_says_that_nobody_knows_whether_the_other_way_prevents_it(bread):
    measured(bread, "Share of errors caught")
    note(bread, "Ask ten customers", "24/40", "--higher-is-better")
    said = note(bread, "Tuesday market", "36/40", "--crossed", "one patient died")
    unknown = "It is not known whether ask-ten-customers would have prevented that"
    assert unknown in said and "Did anything happen that must not" not in said
    said = bread("select", "--promote", "find-buyers")[1]
    assert unknown in said and "proposed: ask-ten-customers" not in said and "A person decides" in said


def test_a_floor_passed_on_few_cases_is_not_shown_safe_yet(bread):
    from esoi.optimization.leaderboard.stats import highest_share
    assert highest_share(0, 3) == pytest.approx(1 - 0.05 ** (1 / 3)) and highest_share(0, 300) < 0.01 and highest_share(3, 3) == 1.0
    measured(bread, "Share of grave cases found")
    stages(bread, "by-hand [min-pass-rate=1.0]")
    assert "not shown safe yet on “Share of grave cases found”: it went wrong 0 times in 3, and with so few cases the true share could still be as high as 63.2%" in note(bread, "Tuesday market", "3/3")
    stages(bread, "by-hand [min-pass-rate=0.5]")
    assert "not shown safe" not in note(bread, "Tuesday market", "20/20")
    assert "doesn't say of how many" in note(bread, "Tuesday market", "90%")


def test_a_bare_number_under_a_metric_is_a_number_from_the_first_reading(bread):
    measured(bread, "Temperature error in C", "--lower-is-better")
    assert "10%" not in note(bread, "Tuesday market", "0.1")
    assert "0.65 on average (2 results: 0.1, 1.2)" in note(bread, "Tuesday market", "1.2")


def test_a_limit_can_hold_for_every_single_reading(bread):
    measured(bread, "Temperature error in millidegrees", "--lower-is-better")
    for reading in ("100", "100", "100", "1200"):
        note(bread, "Tuesday market", reading)
        note(bread, "Ask ten customers", "400")
    stages(bread, "by-hand [limit=500]")
    assert "below a floor" not in bread("select", "--promote", "find-buyers")[1]
    stages(bread, "by-hand [limit=500 each]")
    said = bread("select", "--promote", "find-buyers")[1]
    assert "tuesday-market has a reading of 1200" in said and "above the limit of 500 that every single one keeps" in said


def test_nothing_is_proposed_while_the_numbers_cannot_tell(bread):
    measured(bread, "Share of people asked who buy")
    note(bread, "Tuesday market", "9/10")
    said = bread("select", "--promote", "find-buyers")[1]
    assert "nothing is proposed. What each showed: tuesday-market: 90% (1 result: 9/10); ask-ten-customers: no result" in said and "proposed: tuesday-market" not in said and "A person decides" in said


def test_a_changed_total_asks_whether_anyone_left(bread):
    measured(bread, "Share of the squad attending")
    note(bread, "Tuesday market", "12/16")
    said = note(bread, "Tuesday market", "12/12")
    assert "the total changed from 16 to 12. Did anyone leave" in said and "12/16" in said
    assert "the total changed" not in note(bread, "Tuesday market", "11/12") and "Did anyone join" in note(bread, "Tuesday market", "12/14")


def test_the_last_note_can_be_taken_back(bread):
    measured(bread, "Share of people asked who buy")
    assert "`esoi attest find-buyers --undo --by Ana`" in note(bread, "Tuesday market", "3/4", "--by", "Ana")
    log = next(bread.root.rglob("results.csv"))
    before = log.read_bytes()
    assert "(Ana)" in before.decode()
    note(bread, "Tuesday market", "0/4", "--reason", 'a "slip", of the pen')
    code, said = bread("attest", "find-buyers", "--undo")
    assert code == 0 and "Taken back: tuesday-market: 0/4" in said and "75%" in said and log.read_bytes() == before
    assert "nothing to take back" in bread("attest", "find-buyers", "Ask ten customers", "--undo")[1]
    assert bread("attest", "find-buyers", "--undo", "--by", "Ana")[0] == 0 and bread("attest", "find-buyers", "--undo", "--by", "Ana")[0] == 2


def test_a_usage_error_prints_only_the_usage_of_its_command(bread, capsys):
    with pytest.raises(SystemExit) as stopped:
        main(["--config", str(bread.root), "attest", "find-buyers", "tuesday-market", "--result", "1", "--nonsense"])
    said = capsys.readouterr().err
    assert stopped.value.code == 2 and said.startswith("usage: esoi attest") and "Unrecognized arguments: --nonsense" in said and "leaderboard" not in said


def test_when_every_way_loses_it_says_so(bread):
    measured(bread, "Money left per oven hour")
    for _ in range(4):
        note(bread, "Tuesday market", "-1", "--higher-is-better")
        note(bread, "Ask ten customers", "-3")
    said = bread("select", "--promote", "find-buyers")[1]
    assert "every way loses on “Money left per oven hour”: tuesday-market -1, ask-ten-customers -3" in said and "proposed: tuesday-market" not in said


def test_someone_who_does_not_know_what_they_want_is_told_what_to_notice(bread):
    for words in ("I don't know what I want", "I don’t know what I want after dancing", "not sure what I really want"):
        said = bread("next", "--prompt", words)[1]
        assert "what you looked forward to" in said and "Ask two people" in said and "short name" not in said, words
    assert "looked forward" not in bread("next", "--prompt", "I don't know how to sell cakes")[1]


def test_check_names_hand_noted_lines_changed_or_removed_since_their_commit(bread):
    measured(bread, "Share of people asked who buy")
    note(bread, "Tuesday market", "3/10")
    note(bread, "Ask ten customers", "6/10")
    for command in (["init", "-q"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "notes"]):
        subprocess.run(["git", *command], cwd=bread.root, check=True)
    note(bread, "Tuesday market", "4/10")
    assert "results noted by hand that changed" not in bread("check")[1]   # a new note changes nothing that was committed
    log = next(bread.root.rglob("results.csv"))
    log.write_text(log.read_text(encoding="utf-8").replace("3/10", "9/10").replace(",0.3,", ",0.9,"), encoding="utf-8")
    code, said = bread("check")
    assert code == 0 and "changed since they were last committed: 1" in said and "find-buyers, tuesday-market: 3/10" in said and "from “3/10” to “9/10”" in said
    log.write_text("".join(line for line in log.read_text(encoding="utf-8").splitlines(keepends=True) if "6/10" not in line), encoding="utf-8")
    assert any("ask-ten-customers: 6/10" in line and line.endswith("was removed") for line in json.loads(bread("check", "--json")[1])["notes_changed"])


def test_a_bare_number_is_no_pass_or_fail_and_which_way_is_better_is_asked(bread, monkeypatch):
    """No list of words knows what a number means, so whatever a metric counts, which way is better is asked before the first one is a result."""
    monkeypatch.setenv("AI_AGENT", "test")
    for words in ("Open hours with nobody at the desk", "Rings before someone answers", "Tables free at noon", "Wobble"):
        project = measured(bread, words, "")
        metric = read_csv(bread.root / "esoi" / "metrics.csv")[-1]["metric_id"]
        for number in ("0", "1", "0.5", "8/10"):
            code, said = project("attest", "find-buyers", "Tuesday market", "--result", number, "--metric", metric)
            assert code == 0 and "No result is noted yet. Is more or less of it better" in said and f'--metric "{metric}" --lower-is-better' in said, words
    assert not list(bread.root.rglob("results.csv"))
    for _ in range(6):
        note(bread, "Tuesday market", "0", "--metric", metric, "--lower-is-better")
        said = note(bread, "Ask ten customers", "1", "--metric", metric)
    assert "tuesday-market is ahead" in said and "went well" not in said and "0 in 6 tries" in said and "lower counts as better" in said


@pytest.mark.parametrize("what, then, now", [("bread", ("vision_statement", "Neighbours buy my bread"), "I sell my recipes"), ("find-buyers", ("purpose", "Find people who buy bread"), "Find a printer")])
def test_results_from_before_a_new_vision_or_purpose_are_asked_about_and_not_averaged(bread, what, then, now):
    measured(bread, "Share of people asked who buy")
    bread("specs", "set", what, *then, "--by", "person")
    for asked in noted_by_hand.ASKED.values():
        bread("knowledge", "add", "--solution", "find-buyers", "--claim", f"{asked}: skip", "--source", "person: me", "--apply")
    for name, result in (("Tuesday market", "4/5"), ("Ask ten customers", "2/5")):
        note(bread, name, result)
    assert "Something changed" not in bread("next", "find-buyers")[1]
    bread("specs", "set", what, then[0], now, "--by", "person")
    said = bread("next", "find-buyers")[1]
    assert "Do they still apply" in said and then[1] in said and now in said and "tuesday-market 4/5" in said and "esoi attest find-buyers" in said
    said = note(bread, "Tuesday market", "1/5")
    assert "20% (1 result: 1/5)" in said and "from before, when the" in said and "50%" not in said
    assert "go and do it" in bread("next", "find-buyers")[1]   # the new note answered it: the old ones stay aside
    code, said = bread("attest", "find-buyers", "Tuesday market", "--reason", "the same people")
    assert code == 0 and "50% on average" in said


def shared(bread):
    """A solution of two owners, one of whom said that a way crossed a line."""
    measured(bread, "Share of people asked who buy")
    bread("specs", "set", "bread", "owner", "Farmers;River", "--by", "person")
    assert "raised by River" in note(bread, "Tuesday market", "9/10", "--crossed", "salmon run lost", "--by", "River")
    return bread


def test_a_crossed_line_is_taken_back_only_by_whoever_raised_it_or_by_all_owners(bread):
    back = ("attest", "find-buyers", "Tuesday market", "--result", "9/10", "--happened", "salmon run lost")
    project = shared(bread)
    for argv in ((*back, "--by", "Farmers"), back, ("attest", "find-buyers", "--undo", "--by", "Farmers"), ("attest", "find-buyers", "--undo"), (*back, "--by", "Farmers", "--agreed-by", "Boat-club")):
        code, said = project(*argv)
        assert code == 2 and "River said on" in said and "--agreed-by River" in said
    note(project, "Tuesday market", "9/10", "--crossed", "salmon run lost", "--where", "north", "--by", "Farmers")   # they say it too
    assert "raised by River" in note(project, *back[2:3], "9/10", "--happened", "salmon run lost", "--by", "Farmers")   # and take back only their own
    assert project(*back, "--by", "Farmers")[0] == 2 and "crossed a line" in project("select", "--promote", "find-buyers")[1]
    code, said = project(*back, "--by", "Farmers", "--agreed-by", "River")
    assert code == 0 and "crossed a line" not in said and "River had said it was crossed, and Farmers, River took that back" in said


def test_whoever_raised_a_line_can_take_it_back_and_a_line_with_no_name_needs_every_owner(bread):
    project = shared(bread)
    assert "River took that back" in note(project, "Tuesday market", "9/10", "--happened", "salmon run lost", "--by", "River")
    said = note(project, "Ask ten customers", "5/10", "--crossed", "a quarrel")
    assert "Nobody is named" in said
    assert project("attest", "find-buyers", "Ask ten customers", "--result", "5/10", "--happened", "a quarrel", "--by", "River")[0] == 2


def two_owners(cli):
    """A bakery whose hiring belongs to two people, who can go two ways about it."""
    cli("specs", "set", "bread", "owner", "Coo", "--by", "person")
    cli("intent", "add", "Hiring", "--vision", "Good people join", "--owner", "Hanna;Sam", "--apply")
    cli("specs", "add", "hiring", "solution", "Find people", "--apply")
    cli("admit", "find-people", "Central team", "--why", "one place")
    cli("admit", "find-people", "Department recruiters", "--why", "they know the work")
    return lambda by, way, *more: cli("override", "find-people", "--implementation", way, "--by", by, *more, "--apply")


def test_two_owners_who_choose_differently_have_to_agree_and_the_last_one_does_not_win(bread, tmp_path):
    choose = two_owners(bread)
    choose("Hanna", "central-team", "--why", "one standard")
    code, said = choose("Sam", "department-recruiters", "--why", "they know the work")
    assert code == 0 and "not changed: find-people stays on central-team" in said and "Hanna chose central-team (“one standard”)" in said
    assert "Sam chooses department-recruiters (“they know the work”)" in said and "Hanna has to agree" in said and "Coo" in said
    def selected():
        return next(r["selected"] for path in tmp_path.rglob("solutions.csv") for r in read_csv(path) if r["solution_id"] == "find-people")
    assert selected() == "central-team"
    said = bread("next", "hiring")[1]
    assert "chose different ways" in said and "Hanna" in said and "Sam" in said and "They have to agree" in said
    bread("check", "--write-docs")
    assert any("Not agreed yet" in p.read_text(encoding="utf-8") and "they know the work" in p.read_text(encoding="utf-8") for p in tmp_path.rglob("README.md"))
    code, said = bread("override", "find-people", "--lift", "--why", "mine", "--by", "Sam", "--apply")
    assert code == 2 and "Hanna chose central-team" in said and "not lifted by Sam alone" in said
    code, said = choose("Sam", "department-recruiters", "--why", "we talked", "--agreed-by", "Hanna")
    assert code == 0 and "agreed by Hanna" in said and selected() == "department-recruiters"
    assert "chose different ways" not in bread("next", "hiring")[1]


def test_who_differed_can_come_round_and_the_owner_above_settles_only_what_is_open(bread):
    choose = two_owners(bread)
    choose("Hanna", "central-team", "--why", "one standard")
    assert choose("Coo", "department-recruiters", "--why", "x")[0] == 2   # nothing is open between the owners, so it isn't the one above who decides
    choose("Sam", "department-recruiters", "--why", "they know the work")
    assert "Sam now agrees with Hanna" in choose("Sam", "central-team")[1]
    assert "chose different ways" not in bread("next", "hiring")[1]
    choose("Sam", "department-recruiters", "--why", "no, after all")
    code, said = choose("Coo", "department-recruiters", "--why", "closer to the work")
    assert code == 0 and "chosen by Coo" in said and "chose different ways" not in bread("next", "hiring")[1]
    assert "not changed" in choose("Hanna", "central-team", "--why", "still")[1]   # and what was settled isn't undone by one of them


def test_a_count_that_is_the_same_every_time_is_never_called_luck(bread):
    """What is open then is whether other examples show it too, and more notes of the same example can't tell."""
    measured(bread, "Numbers left in the program", "--lower-is-better")
    for at, (way, result) in enumerate((("Tuesday market", "44"), ("ask-ten-customers", "68")) * 3):
        note(bread, way, result, "--reason", f"counted, time {at}")
        said = bread("leaderboard")[1]
        assert "chance" not in said, said
        assert result == "44" or "note other examples" in said or "note results from others" in said, said
    assert "each way gave the same number every time" in said and "note results from others" in said


def table_of(project):
    """The leaderboard's lines about the two ways, in the order they stand, and the sentence on how sure it is."""
    said = project("leaderboard")[1].splitlines()
    return [line.split() for line in said if line.strip().startswith(("ask-ten-customers ", "tuesday-market ")) and " result" in line and "proposed" not in line], next(line for line in said if "How sure" in line)


def test_the_figure_that_decides_is_shown_where_places_count_alike(bread):
    measured(bread, "Loaves sold")
    for n, sold in enumerate((101, 102, 103, 104, 105, 106)):
        note(bread, "Ask ten customers", str(sold), "--where", "north", "--reason", f"day {n}")
    note(bread, "Ask ten customers", "20", "--where", "south")
    note(bread, "Tuesday market", "110", "--where", "north")
    for n, sold in enumerate((29, 30, 31, 32, 33, 34)):
        note(bread, "Tuesday market", str(sold), "--where", "south", "--reason", f"day {n}")
    rows, sure = table_of(bread)
    assert [row[0] for row in rows] == ["tuesday-market", "ask-ten-customers"] and "tuesday-market is ahead" in sure
    assert ["compared by 70.75, with each place or time counted alike" in " ".join(row) for row in rows] == [True, False] and "compared by 61.75," in " ".join(rows[1])
    said = bread("next")[1] + bread("select", "--promote", "--dry-run")[1]
    assert "70.75" in said and "61.75" in said


def test_no_order_is_given_where_one_way_has_no_average(bread):
    measured(bread, "Share of people asked who buy")
    note(bread, "Tuesday market", "90%")
    note(bread, "Tuesday market", "30/100", "--each-separate")
    note(bread, "Ask ten customers", "3/10")
    rows, sure = table_of(bread)
    assert "not averaged" in " ".join(rows[1]) and "no order can be given, because tuesday-market is counted in two ways" in sure and not any(words in bread("leaderboard")[1] + bread("next")[1] for words in ("is ahead", "better average"))


def test_the_correction_for_several_rivals_is_said():
    assert "chance" in verdict(a=[9, 8, 9, 8, 9], b=[5, 9, 5, 9, 5]).text and "multiplied" not in verdict(a=[9, 8, 9, 8, 9], b=[5, 9, 5, 9, 5]).text
    assert "times in 100, already multiplied by 2 because a is compared with 2 others." in verdict(a=[9, 8, 9, 8, 9], b=[5, 9, 5, 9, 5], c=[5, 9, 5, 9, 6]).text


def test_a_number_noted_for_code_that_changed_since_says_so_everywhere(bread):
    measured(bread, "Milliseconds", better="--lower-is-better")
    (bread.root / "market.py").write_text("def go():\n    return 1\n")
    assert bread("specs", "set", "find-buyers:tuesday-market", "artifacts", "market.py::go", "--by", "person")[0] == 0
    note(bread, "Tuesday market", "44")
    note(bread, "Ask ten customers", "60")
    places = ("leaderboard",), ("check", "--findings"), ("stale", "--explain", "find_buyers_by_hand")
    counted = lambda: {line.partition(": ")[2] for line in bread("stale", "--count")[1].splitlines()}
    says = "tuesday-market: market.py changed since it was noted by hand"
    assert not any(says in bread(*words)[1] for words in places) and counted() == {"0 rows stale because measured code changed or can't be compared"}
    explained = bread(*places[2])[1]
    assert "tuesday-market: noted by hand, and no file that it was noted for changed" in explained and "ask-ten-customers: noted by hand, and the notes name no file" in explained
    (bread.root / "market.py").write_text("def go():\n    return 1  # a remark changes nothing\n")
    assert not any(says in bread(*words)[1] for words in places)
    (bread.root / "market.py").write_text("def go():\n    return 2\n")
    for words in places:
        code, said = bread(*words)
        assert code == 0 and says in said, said
    assert counted() == {"1 row stale because measured code changed or can't be compared"}
    note(bread, "Tuesday market", "40")
    assert "market.py changed since 1 of its 2 results were noted by hand" in bread("leaderboard")[1]
    assert bread("run", "--stale", "--plan")[0] == 0


def test_a_direction_said_otherwise_later_holds_and_is_shown(bread):
    measured(bread, "Points")
    note(bread, "Tuesday market", "4")
    assert "before that" not in note(bread, "Ask ten customers", "6")
    said = note(bread, "Ask ten customers", "7", "--lower-is-better")
    assert "lower counts as better (as noted last; before that it was higher)" in said and said.index("tuesday-market ") < said.index("ask-ten-customers ", said.index("Ranked by"))
