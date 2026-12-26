"""The rule of ESOI's overall metric, branch by branch on small made-up verdicts, the order of the rounds, and what is kept of the rounds so far."""
import copy
import csv
import json
import sys
from pathlib import Path

import pytest

PYTHON = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PYTHON / "evaluation" / "components"))

from esoi.optimization.leaderboard import cascade_stages, tiers
from esoi.structure.intent_registry import config as config_module
from esoi.understanding.review_tracker import results_sheet
from would_they_use_it import interface, keep_reviews, rounds, rule, score

ROOT = PYTHON.parents[1]


def finding(name="a", **changed):
    """A flaw that was met, clearly counts for both judges and has no way around it, unless said otherwise."""
    return {**dict(id=name, found=f"flaw {name}", true=True, weights=["clearly", "clearly"], met="met", misleads="", supported_way="", way_worked=False, change=["yes", "yes"], same_as="", recheck=""), **changed}


def a_round(number, gate, failing=0, version=None, new=0, **changed):
    """A round in which ESOI fails with the first so many people; everybody brings so many smaller findings."""
    people = [{"id": f"P-{number}{at:03d}", "findings": [finding(f"r{number}-{at}-x")] * (at < failing) + [finding(f"r{number}-{at}-{n}", weights=["partly", "no"]) for n in range(new)]} for at in range(gate)]
    return {"round": number, "gate": gate, "date": "2027-01-01", "version": version or f"v{number}", "hidden": {"planted": 5, "met": 4, "people": []}, "people": people, **changed}


WAY = dict(supported_way="a setting", way_worked=True)


@pytest.mark.parametrize("changed, fails", [
    ({}, True),
    (dict(weights=["partly", "clearly"]), True),                      # the stricter judge stands, whichever of the two it is
    (dict(weights=["clearly", "no"]), True),
    (dict(weights=["partly", "partly"]), False),
    (dict(met="unclear"), True),                                      # unclear counts as met
    (dict(met="probed"), False),                                      # what was found by trying to break it doesn't fail it
    (WAY, False),                                                     # a supported way that was tried excuses it
    (dict(supported_way="a setting", way_worked=False), True),        # one that was only assumed doesn't
    (dict(WAY, misleads="false statement"), True),                    # and nothing excuses these two
    (dict(WAY, misleads="unnoticed wrong result"), True),
    (dict(true=False), False),                                        # what isn't so is no flaw
])
def test_which_finding_fails_it(changed, fails):
    assert rule.fails(finding(**changed)) is fails
    assert rule.person_result({"findings": [finding("b", weights=["no", "no"]), finding(**changed)]})["passed"] is not fails


def test_a_person_s_result_says_what_decided_and_counts_what_is_to_change():
    one = rule.person_result({"findings": [finding("a"), finding("b", met="probed", change=["no", "yes"]), finding("c", weights=["no", "clearly"], change=["no", "no"], **WAY), finding("d", weights=["no", "no"], same_as="a")]})
    assert one == {"passed": False, "why": "Flaw a", "findings": 4, "change": 3, "new": 2, "agree": 3}       # found on purpose still gets fixed; the same thing twice is new once
    assert rule.person_result({"findings": []})["passed"] and "taken care of by a supported way: flaw a" in rule.person_result({"findings": [finding(**WAY)]})["why"]


def test_a_round_has_a_share_with_its_interval_and_a_bar():
    assert [rule.round_result(a_round(1, gate, failing))["passed"] for gate, failing in ((3, 0), (3, 1), (10, 2), (10, 3), (30, 6), (30, 7))] == [True, False, True, False, True, False]
    one = rule.round_result(a_round(1, 10, failing=2, new=1))
    assert (one["held"], one["share"], one["low"], one["high"], one["new_each"], one["agree"], one["findings"]) == (8, 0.8, 0.49, 0.94, 1.2, 12, 12)


def test_a_round_whose_hidden_faults_were_mostly_missed_is_void():
    void, just = (a_round(1, 3, hidden={"planted": 4, "met": met}) for met in (1, 2))
    assert rule.round_result(void)["void"] and not rule.round_result(void)["passed"] and rule.round_result(just)["passed"]
    after = rule.replay([void])
    assert after.gate == 3 and "void" in after.why and not after.problems
    with pytest.raises(interface.NotAsked, match="void"):
        interface.seat([void], 3, 1)


def test_a_hundred_also_bring_fewer_new_findings_than_the_thirty_before():
    thirty = a_round(3, 30, new=2)
    more_later = a_round(4, 100, new=1)
    for person in more_later["people"][30:]:
        person["findings"] = person["findings"] * 5
    assert rule.round_result(more_later, thirty)["passed"]                                       # only its first thirty are compared
    assert not rule.round_result(a_round(4, 100, new=2), thirty)["passed"] and not rule.round_result(a_round(4, 100, failing=11), thirty)["passed"]


def test_the_gates_come_in_order_and_a_miss_goes_back():
    passed = [a_round(1, 3), a_round(2, 10), a_round(3, 30, new=1), a_round(4, 100)]
    assert [rule.replay(passed[:n]).gate for n in range(5)] == [3, 10, 30, 100, None] and not rule.replay(passed).problems
    assert rule.replay([a_round(1, 3, failing=1)]).gate == 3 and rule.replay([a_round(1, 3), a_round(2, 10, failing=3)]).gate == 10
    assert rule.replay([*passed[:2], a_round(3, 30, failing=7)]).gate == 10 and rule.replay([*passed[:3], a_round(4, 100, failing=11)]).gate == 10
    assert "asked 30 people where 3 came next" in rule.replay([a_round(1, 30)]).problems[0]
    with pytest.raises(ValueError, match="where 10 came next"):
        interface.seat([a_round(1, 3), a_round(2, 30)], 30, 1)


def test_after_a_miss_come_a_fix_and_new_people():
    missed = a_round(1, 3, failing=1, version="v")
    assert "without a fix" in rule.replay([missed, a_round(2, 3, version="v")]).problems[0]
    again = a_round(2, 3)
    again["people"][0]["id"] = missed["people"][2]["id"]
    assert "had looked before: P-1002" in rule.replay([missed, again]).problems[0]


def test_nobody_of_three_or_two_misses_at_one_gate_stop_the_rounds():
    assert rule.replay([a_round(1, 3, failing=3)]).stop and not rule.replay([a_round(1, 3, failing=2)]).stop
    twice = [a_round(1, 3, failing=1), a_round(2, 3, failing=1)]
    assert "twice in a row" in rule.replay(twice).stop
    assert "`looked`" in rule.replay([*twice, a_round(3, 3)]).problems[0] and not rule.replay([*twice, a_round(3, 3, looked="the tasks were changed")]).problems
    thirty = [a_round(1, 3), a_round(2, 10), a_round(3, 30, failing=9), a_round(4, 10), a_round(5, 30, failing=9)]
    assert "gate of 30" in rule.replay(thirty).stop


def test_verdicts_are_put_together_and_a_missing_one_is_asked_for(tmp_path):
    bare = {**a_round(1, 3), "people": [{"id": f"P-{n}", "findings": [{"id": f"{n}-a", "found": "it breaks"}]} for n in range(3)]}
    weights = [[{"id": f"{n}-A", "weight": weight, "incorporate": "yes"} for n in range(3)] for weight in ("partly", "clearly")]
    third = [{"id": f"{n}-a", "true": True, "met": "unclear", "misleads": "", "supported_way": "a setting" if n else "", "way_worked": True} for n in range(3)]
    one = rounds.gather(copy.deepcopy(bare), weights, third)
    assert [rule.person_result(person)["passed"] for person in one["people"]] == [False, True, True]
    assert rounds.keep(one, tmp_path) == [] and interface.rounds(tmp_path) == [one]
    del third[0]["misleads"]
    assert rounds.keep(rounds.gather(copy.deepcopy(bare), weights, third), tmp_path) == ["0-a: misleads is missing or isn't one of the answers"]
    with pytest.raises(SystemExit, match="2-a wasn't judged by all three"):
        rounds.gather(copy.deepcopy(bare), weights, third[:2])
    assert len(rule.faults({**one, "gate": 10, "hidden": {}})) == 2


def test_people_are_drawn_at_random_and_never_twice():
    everyone, held = keep_reviews.cases(), interface.rounds()[:1]
    looked = {"P-037", "P-062", "P-099", "P-035", "P-050"}
    first = rounds.draw(everyone, held, 3, seed=1)
    assert first == rounds.draw(everyone, held, 3, seed=1) != rounds.draw(everyone, held, 3, seed=2)
    assert {rounds.group(case) for case in first["counted"]} == set(rounds.GROUPS) and len(first["uncounted"]) == 2
    for gate in (3, 10, 30, 100):
        drawn = rounds.draw(everyone, held, gate, seed=4)
        counted = {case["id"] for case in drawn["counted"]}
        assert len(counted) == gate and (gate == 100 or not counted & looked and not counted & {case["id"] for case in drawn["uncounted"]})
        assert gate > 10 or all(int(name[2:]) > 30 for name in counted)
    assert {case["id"] for case in rounds.draw(everyone, held, 30, seed=4)["counted"]} == {f"P-{n:03d}" for n in range(1, 31)}
    with pytest.raises(SystemExit, match="Write more people"):
        rounds.draw(everyone[:32], held, 3, seed=1)


def test_a_folder_for_each_person_has_no_history_and_only_the_uncounted_get_faults(tmp_path):
    people = {"counted": [{"id": "P-1"}], "uncounted": [{"id": "P-2"}]}
    for name in ("P-1", "P-2"):
        (tmp_path / "mine" / name).mkdir(parents=True)
        (tmp_path / "mine" / name / "task.md").write_text("my own work")
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    faults = [{"file": "LICENSE", "old": next(line for line in text.splitlines() if len(line) > 30 and text.count(line) == 1), "new": "something else"}]
    rounds.setup(tmp_path / "out", people, tmp_path / "mine", faults, install=False)
    kept, changed = ((tmp_path / "out" / name / "project/LICENSE").read_text(encoding="utf-8") for name in ("P-1", "P-2"))
    assert faults[0]["old"] in kept and "something else" in changed and faults[0]["old"] not in changed
    assert not (tmp_path / "out/P-1/project/.git").exists() and (tmp_path / "out/P-1/mine/task.md").is_file()
    held = tmp_path / "out/P-1/project" / rounds.HERE.relative_to(ROOT)
    assert (held / "rule.py").is_file() and not any((held / found).exists() for found in rounds.TOLD_BEFORE)   # nobody reads what earlier people found
    with pytest.raises(SystemExit, match="P-3"):
        rounds.setup(tmp_path / "other", {"counted": [{"id": "P-3"}], "uncounted": []}, tmp_path / "mine", faults, install=False)


def test_what_was_found_has_to_be_checked_again():
    ran = []
    one = a_round(1, 3)
    one["people"][0]["findings"] = [finding("a", recheck="test: tests/test_a.py::test_b"), finding("b", recheck="read: somebody else, it is gone"), finding("c"), finding("d", change=["no", "no"])]
    out = interface.known([one], lambda tests: ran.append(tests) or [])
    assert out == {"of": 3, "open": ["c"], "tests": 1, "failing": []} and ran == [["tests/test_a.py::test_b"]]
    case = {"kind": "known", "args": {}}
    assert not score.score_case(lambda kind, args: out, case)["ok"] and score.score_case(lambda kind, args: {**out, "open": []}, case)["ok"]
    assert not score.score_case(lambda kind, args: {**out, "open": [], "failing": ["1 failed"]}, case)["ok"]


def test_round_one_is_kept_as_it_was():
    first = interface.rounds()[0]
    assert rule.faults(first) == [] and first["version"] == "edf9967d" and "AI" in first["reviewers"]
    found = rule.round_result(first)
    assert (found["held"], found["people"], found["passed"], found["change"], found["new_each"]) == (1, 3, False, 15, 5)
    assert (found["agree"], found["findings"], found["hidden_met"], found["hidden"]) == (14, 16, 4, 5)
    assert [person["id"] for person in first["people"] if rule.person_result(person)["passed"]] == ["P-099"]


def test_the_metric_reads_the_rounds_and_the_older_rating_stays_apart():
    looked = interface.reader("esoi")
    rows = [score.score_case(looked, {"kind": "seat", "args": {"gate": 3, "seat": n}}) for n in (1, 2, 3)]
    head = score.aggregate(rows)
    assert (head["does_not_fail"], head["of"], head["gate"], head["low"], head["high"], head["new_each"], head["judges_agree"], head["hidden_met"]) == (1, 3, "missed", 0.06, 0.79, 5.33, "16/16", "3/5")
    person = next(case for case in keep_reviews.cases() if case["id"] == "P-001")
    assert "likely" in score.aggregate([score.score_case(looked, person)])
    with pytest.raises(interface.NotAsked, match="No round with 100"):
        interface.last_round([a_round(1, 3)], 100)
    with pytest.raises(interface.NotAsked, match="Only ESOI"):
        interface.reader("usual_way")("seat", {"gate": 3, "seat": 1})


def test_the_specification_has_the_numbers_of_the_rule_and_the_cases_of_each_gate():
    with (PYTHON / "esoi/optimization/keep_metric_record/metrics.csv").open(encoding="utf-8", newline="") as file:
        metric = next(row for row in csv.DictReader(file) if row["metric_id"] == "metric-would-they-use-it")
    stages, wrong = cascade_stages.parse(metric["cascading_conditionals"])
    assert not wrong and [tier for tier in tiers.stage_tiers(stages)] == [1, 2, 3, 3, 4, 5, 5, tiers.FINAL]
    names = [case["id"] for case in json.loads((interface.HERE / "cases.json").read_text(encoding="utf-8"))]
    for gate, needed in rule.GATES.items():
        stage = next(one for one in stages if one.sample == f"only:R{gate}-*")
        assert sum(name.startswith(f"R{gate}-") for name in names) == gate
        assert needed == gate and stage.gate == "all-pass" or needed == round(stage.min_pass_rate * gate)


def test_the_sheet_gets_what_decided_and_keeps_colors_and_the_person_s_column(tmp_path):
    """Offline: a stand-in for the sheet, with this repository's own settings and table."""
    loaded = config_module.load(ROOT)
    config = loaded[0] if isinstance(loaded, tuple) else loaded
    spec, yours = config.sheets["after_run"]["would_they_use_it"], "Your feedback (never overwritten)"

    class Sheet:
        header, rows, requests = ["Id", "Who", yours], [{"Id": "P-037", "Who": "x", yours: "ask about dates"}], []

        def ensure_tabs(self, wanted):
            assert wanted == ["Perspectives"]

        def titles(self):
            return {"Perspectives": 1}

        def read(self, title):
            return self.header, self.rows

        def write(self, title, header, rows):
            self.header, self.rows = header, rows

        def recolor(self, title, requests):
            self.requests = requests
    api = Sheet()
    assert "100 rows" in results_sheet.update(api, spec, ROOT / spec["csv"])
    assert api.header[:7] == ["Id", "Who", "Passed", "What decided it", yours, "Findings to change", "Rating of ESOI"]
    row = {one["Id"]: one for one in api.rows}
    assert row["P-037"][yours] == "ask about dates" and row["P-037"]["Passed"] == 0 and row["P-099"]["Passed"] == 1 and row["P-037"]["Findings to change"] == "5"
    assert row["P-099"]["What decided it"].startswith("Nothing that clearly counts was met") and row["P-001"]["Passed"] == "" and row["P-001"]["Rating of ESOI"] == 0.55
    colored = {request["addConditionalFormatRule"]["rule"]["ranges"][0]["startColumnIndex"] for request in api.requests if "addConditionalFormatRule" in request}
    assert {api.header[at] for at in colored} == {"Passed", "Rating of ESOI", "Their usual way"}


def test_the_table_for_the_sheet_follows_the_rounds():
    with (interface.HERE / "perspectives.csv").open(encoding="utf-8", newline="") as file:
        rows = {row["Id"]: row for row in csv.DictReader(file)}
    looks = keep_reviews.last_looks()
    assert {name for name, row in rows.items() if row["Passed"]} == set(looks)
    assert all((row["Passed"], row["What decided it"], row["Findings to change"]) == (str(int(look["passed"])), look["why"] + ".", str(look["change"])) for name, look in looks.items() for row in [rows[name]])
