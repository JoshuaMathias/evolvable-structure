"""What a page or a message promises is what happens: settings, dates, the leaderboard's words, what is set aside, and the forms."""
import re
import subprocess

import pytest

import esoi
from esoi.__main__ import main
from esoi.optimization.leaderboard import noted_standing, tier_one
from esoi.optimization.leaderboard.cascade_stages import parse, unwatched
from esoi.optimization.leaderboard.rival_decisions import NAMED_CASES, where_they_differ
from esoi.optimization.leaderboard.tried_in_order import one_after_the_other
from esoi.optimization.measurement_harness.resource_metering import access
from esoi.structure.intent_registry import config as config_module, days, milestone_migration, registry, setting_names
from esoi.structure.intent_registry.specs import load_template
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from esoi.structure.intent_registry.template_sync import templates
from esoi.structure.structure_check import correcting_steps, rules
from esoi.understanding.solution_consideration import experiments
from test_noted_by_hand import bread, measured, note  # noqa: F401  (the fixture)


@pytest.fixture
def example(tmp_path, monkeypatch, capsys):
    """The example `esoi init --example` writes, committed, with both ways measured."""
    monkeypatch.chdir(tmp_path)

    def run(*words, code=0):
        capsys.readouterr()
        found = main(list(words))
        said = capsys.readouterr()
        assert code is None or found == code, said
        return said.out + said.err
    run.root = tmp_path
    run("init", "--example", "--package", "shop")
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
    for words in (["init", "-q"], ["add", "."], ["commit", "-qm", "Start"]):
        subprocess.run([*git, *words], cwd=tmp_path, check=True, capture_output=True)
    for way in ("plain", "greet"):
        run("run", "greet_a_person", "--impl", way, "--record", code=None)
    return run


@pytest.mark.parametrize("text, said", [
    ("[switching]\nrequire_significanc = true", "[switching] has no setting require_significanc. Did you mean require_significance?"),
    ("[switching.greet]\nalpa = 0.1", "[switching.greet] has no setting alpa. Did you mean alpha?"),
    ("[switching]\nbest_guess_switch = false", "[switching] has no setting best_guess_switch. Write require_significance = true for false"),
    ("[balance.greet]\nweigths = {accuracy = 1}", "Did you mean weights?"), ("[records]\ncomplet = true", "Did you mean complete?"),
    ("[rules.S74]\nstale_after = 3", "Did you mean stale_after_days?"), ("[rules.S99]\nenabled = true", "is no rule")])
def test_a_mistyped_setting_is_an_error_that_names_the_nearest(tmp_path, text, said):
    (tmp_path / "esoi.toml").write_text(text + "\n")
    with pytest.raises(ValueError, match=re.escape(said)):
        config_module.load(tmp_path)


def test_a_table_whose_names_are_the_projects_own_stays_open(tmp_path):
    (tmp_path / "esoi.toml").write_text('[selection]\nmy-solution = "fast"\n[hygiene.patterns]\nmine = "x+"\n[switching.my-solution]\nalpha = 0.01\n[balance.greet.own]\nshares = {real = 0.2}\n[rules.S38]\nenabled = true\n')
    assert config_module.load(tmp_path).switching["my-solution"]["alpha"] == 0.01


def test_every_part_of_a_balance_is_known(tmp_path):
    parts = "".join(f"{name} = {value}\n" for name, value in {**dict.fromkeys((*access.PRICES, *access.LIMITS), 1), "allowed_scopes": '["a"]', "forbid_full_scan": "true"}.items())
    (tmp_path / "esoi.toml").write_text(f"[balance.greet.source_access]\n{parts}[balance.greet.diagnostics.cards]\nmin = 1\nmax = 9\n")
    assert access.settings(config_module.load(tmp_path).balance["greet"])


def test_every_rule_is_known_to_the_settings(tmp_path):
    assert setting_names.RULE_COUNT == max(int(rule[1:]) for rule in rules.summaries(config_module.Config(root=tmp_path)) if re.fullmatch(r"S\d+", rule))


def test_a_setting_for_nothing_here_is_said(example):
    toml = example.root / "esoi.toml"
    toml.write_text(toml.read_text() + "\n[switching.greet-a-persn]\nalpha = 0.01\n\n[balance.greet_a_person]\nweights = {accuracy = 0.5, cost = 0.5}\n")
    said = example("check", code=None)
    assert "[switching.greet-a-persn] changes nothing" in said and "Did you mean greet-a-person?" in said
    assert "[balance.greet_a_person] is not used" in said and "[balance.greet_a_person] is not used" in example("leaderboard")


def test_a_date_that_does_not_exist_is_saved_nowhere(bread):  # noqa: F811
    assert not days.is_day("2026-02-30") and not days.is_day("2026-13-45") and days.is_day("2028-02-29")
    measured(bread, "Share of people asked who buy")
    bread("specs", "set", "find-buyers", "milestones", "first [target=2027-01-01]", "--by", "person")
    bread("specs", "set", "find-buyers", "milestones_sentence", '{"first": "Ten buyers"}', "--by", "person")
    before = (bread.root / "esoi" / "solutions.csv").read_text()
    for words in (["next", "--met", "find-buyers#first", "2026-13-45"], ["next", "--target", "find-buyers#first", "2026-02-30"],
                  ["attest", "find-buyers", "Tuesday market", "--result", "pass", "--reason", "x", "--on", "2026-02-30"],
                  ["knowledge", "add", "--solution", "find-buyers", "--claim", "x", "--source", "me", "--expiration", "2026-02-30", "--apply"]):
        code, said = bread(*words)
        assert code != 0, (words, said)
    assert (bread.root / "esoi" / "solutions.csv").read_text() == before and not any("2026-02-30" in p.read_text() for p in bread.root.rglob("*.csv"))


def test_a_date_typed_into_a_file_by_hand_is_named_by_the_check():
    assert "2026-02-30, which is not a date" in str(experiments.row_problems({"reevaluate_time": "2026-02-30"})) and not days.wrong_day({"reevaluate_time": "2026-02-28", "claim": "2026-02-30"})


def test_a_date_in_a_milestones_words_becomes_its_target_or_is_named():
    def migrated(day):
        return milestone_migration.convert(f"1. Ten buyers. Target completion time: {day}.", {"solution_id": "find-buyers"}, [])
    assert migrated("2026-12-20").milestones[0].target == "2026-12-20" and not migrated("2026-12-20").untranslated
    assert "2026-02-30" in str(migrated("2026-02-30").unparsed) and migrated("next spring").untranslated


def test_an_expiration_in_words_says_that_nobody_watches_it(bread):  # noqa: F811
    assert unwatched("m", "never") == unwatched("m", "90 days") == "" and "90 days" in unwatched("m", "Count again when the wording changes")
    measured(bread, "Share of people asked who buy")
    said = bread("specs", "set", "metric-find-buyers", "expiration", "Count again when the wording changes", "--by", "person")[1]
    assert "can't watch" in said and 'expiration "90 days"' in said


def test_one_stage_in_words_is_no_cascade():
    assert parse("None: one stage.") == ([], []) and parse("none") == ([], []) and parse("nonsense here")[1] and parse("none [sample=full | gate=all-pass]")[0]


def test_what_is_set_aside_is_ranked_and_selected_no_more(example):
    assert "Component greet_a_person" in example("leaderboard")
    example("retire", "greet-a-person", "--why", "only the example", "--apply")
    said = example("leaderboard")
    assert "Component greet_a_person" not in said and "Retired, so not ranked: greet-a-person" in said and "NOT MEASURED  greet" not in said
    assert "greet-a-person" not in example("select", "--promote") and "S10 greet" not in example("check", "--findings", code=None)
    assert "greet_a_person" in example("run", "greet_a_person", "--impl", "greet", code=None)      # it still runs for whoever calls it


def test_the_example_is_not_mixed_into_a_package_that_is_there(tmp_path, capsys):
    (tmp_path / "shop").mkdir()
    (tmp_path / "shop" / "till.py").write_text('"""Count the money."""\n')
    assert main(["init", str(tmp_path), "--example", "--package", "shop"]) == 2 and "esoi init --example ../esoi-example" in capsys.readouterr().err
    assert [p.name for p in tmp_path.rglob("*") if p.is_file()] == ["till.py"]


def test_the_entry_call_and_the_check_agree(example):
    metrics = example.root / "esoi" / "metrics.csv"
    before = metrics.read_text()
    metrics.write_text(before.replace("sample=full", "sample=everything", 1))
    assert "Structure check: FAIL" in example("check", code=1) and esoi.run("structure-check", str(example.root))      # a stage that nobody can read
    metrics.write_text(before)
    example("select", "--promote")
    example("check", "--write-docs")
    assert "Structure check: ok" in example("check") and esoi.run("structure-check", str(example.root)) == []


def test_a_winner_comes_first_and_the_cases_are_named(example):
    said = example("leaderboard")
    assert "greet is ahead of plain, but not by enough to expect the same on other cases (1 against 0.4; " in said
    assert re.search(r"Where they differ: greet did better on G-\d, G-\d, G-\d\n", said)


def test_many_cases_are_counted_after_the_first_few():
    row = {"component": "c", "cases": "20", "cases_sha": "s", "sample": "", "git_sha": "g", "date": "2026-01-01"}
    per_case = [{**row, "impl": impl, "id": f"C-{n}", "case": f"C-{n}", "case_id": f"C-{n}", "ok": "1" if impl == "b" else "0", "passed": "1" if impl == "b" else "0"} for impl in "ab" for n in range(20)]
    said = where_they_differ(per_case, {**row, "impl": "a", "passed": "0"}, {**row, "impl": "b", "passed": "20"}, "per_case.csv")
    assert f"and {20 - NAMED_CASES} more" in said and "per_case.csv" in said


def test_every_way_that_is_level_is_named_and_the_one_behind_too(bread):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    bread("new", "implementation", "find-buyers", "A stall at school", "--apply")
    bread("new", "implementation", "find-buyers", "Flyers", "--apply")
    for way, result in (("Tuesday market", "13/13"), ("Ask ten customers", "13/13"), ("A stall at school", "13/13"), ("Flyers", "0/13")):
        bread("attest", "find-buyers", way, "--result", result, "--each-separate", "--where", "town", "--reason", "x")
    said = bread("select", "--promote", "find-buyers")[1]
    assert "a-stall-at-school, ask-ten-customers and tuesday-market are level" in said and "flyers is clearly behind" in said and "can't tell yet" not in said


def test_one_way_after_the_other_is_said():
    early, late = [("2026-12-25", f"9{c}, weeks 1 to 5") for c in "abcd"], [("2026-12-25", f"9{c}, weeks 6 to 10") for c in "abcd"]
    assert "Every try of worksheet came before those of teach" in one_after_the_other({"worksheet": early, "teach": late})
    assert not one_after_the_other({"worksheet": early[:2] + late[2:], "teach": late[:2] + early[2:]})      # half of them the other way round
    assert "came before" in one_after_the_other({"a": [("2026-01-01", ""), ("2026-01-02", "")], "b": [("2026-02-01", ""), ("2026-02-02", "")]})
    assert not one_after_the_other({"a": [("2026-01-01", "")], "b": [("2026-02-01", "")]}) and not one_after_the_other({"a": early})
    assert noted_standing.one_after_the_other is one_after_the_other


def test_groups_of_different_people_are_sent_to_where_they_can_be_compared(example):
    path = example.root / "evaluation" / "components" / "results.csv"
    rows = read_csv(path)
    write_csv(path, read_header(path), [dict(r, cases_sha=f"people-{r['impl']}") for r in rows])
    (example.root / "evaluation" / "components" / "greet_a_person" / "score.py").rename(example.root / "kept.txt")
    said = example("leaderboard")
    assert "with different people" in said and "esoi attest greet-a-person greet --result 5/5 --each-separate" in said
    assert "S7 greet-a-person: the results of greet_a_person were written in by hand" in example("check", "--findings", code=None)


def test_a_guess_is_shown_as_one(example):
    code = example.root / "shop" / "greet.py"
    text = code.read_text()
    at = text.index('"""', text.index('"plain"')) + 3
    code.write_text(text[:at] + "GUESS: " + text[at:])
    assert "A guess, not a measurement: plain" in example("leaderboard")
    example("readmes")
    page = (example.root / "esoi" / "README.md").read_text()
    assert "a guess typed in" in page and "How sure: not yet. The lead of `greet` over `plain` isn't enough to expect the same on other cases" in page


def test_a_fix_fits_its_finding():
    said = "\n".join(correcting_steps.fix_lines(["S7 homework: harness command names review/worksheet, which has no score.py or impls file (and no x)",
                                                 "S34 esoi.toml: run `esoi fields migrate --apply`, then run `esoi version --record` to record version 17"]))
    assert "evaluation/components/review/score.py" in said and "lacks a column" not in said and "No correcting step" not in said and "esoi version --record" in said


def test_the_next_line_of_a_metric_knows_the_ways_that_are_there(bread):  # noqa: F811
    said = bread("new", "metric", "find-buyers", "Share of people asked who buy", "--higher-is-better", "--apply")[1]
    assert "try the 2 ways" in said and "add the alternatives" not in said


def test_all_lists_the_next_milestone_and_no_question_comes_too_late(bread):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    bread("specs", "set", "find-buyers", "milestones", "first [target=2099-01-01]", "--by", "person")
    bread("specs", "set", "find-buyers", "milestones_sentence", '{"first": "Ten buyers"}', "--by", "person")
    assert "the next milestone: Ten buyers (by 2099-01-01)" in bread("next", "--all")[1]


def test_no_question_before_a_try_once_one_is_noted_and_chosen(bread):  # noqa: F811
    bread("new", "metric", "find-buyers", "Share of people asked who buy", "--higher-is-better", "--apply")
    assert "Before you try it" in bread("next", "find-buyers")[1]
    bread("attest", "find-buyers", "Tuesday market", "--result", "pass", "--reason", "x")
    assert "Before the next try" in bread("next", "find-buyers")[1]
    bread("override", "find-buyers", "--implementation", "tuesday-market", "--why", "near", "--by", "Ana", "--apply")
    assert "Before" not in bread("next", "find-buyers")[1]


def test_ideas_that_nobody_rated_are_named_with_the_questions(bread):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    bread("specs", "set", "metric-find-buyers", "cascading_conditionals", "idea [kind=idea | scale=default]", "--by", "person")
    said = bread("cascade", "find-buyers")[1]
    assert "Not rated yet" in said and "tuesday-market" in said and "tier_one_brief" in said


def test_the_form_of_a_solution_has_the_blanks_the_guide_asks_for():
    entities = templates.by_entity([{**row, "group": row["group"]} for rows in load_template().values() for row in rows])
    form = templates.entity_template("solution", entities["solution"])
    assert "(`selected`)" in form and "(`selected_by`)" in form and "Hint: In plain words" in form
    assert "90 days" in templates.entity_template("metric", entities["metric"])
    assert registry.RULE_COLUMNS["solutions.csv"][-1] == "selected" and "selected_by" in templates.LINKS["solution"]


GREET, PLAIN = "greet-a-person:greet", "greet-a-person:plain"


def results(example, *found):
    """The results log with these passes of 5, each ``(way, passed)``, all of the same code."""
    log = example.root / "evaluation/components/results.csv"
    rows = read_csv(log)
    write_csv(log, read_header(log), [{**next(r for r in rows if r["impl"] == way), "passed": passed} for way, passed in found])
    kept = example.root / "evaluation/components/per_case.csv"
    write_csv(kept, read_header(kept), [])


def test_in_a_near_tie_the_higher_result_is_used_at_once_and_everything_agrees(example):
    results(example, ("plain", "1"), ("greet", "5"), ("greet", "0"), ("greet", "2"))          # greet's own runs differ by more than its lead
    board, found = example("leaderboard"), example("check", "--findings", code=None)
    assert "LOSS" in board and "! greet is ahead of the selected plain, but not by enough to expect the same on other cases" in board and f"`esoi structure-fit {GREET}`" in board
    assert "S10 greet-a-person: greet is ahead of the selected plain, but not by enough to expect the same on other cases. More cases would settle it" in found and "Structure check: ok" in found
    choice = example("select", "--promote", code=None)
    assert "selected 'plain' -> 'greet'" in choice and f"`esoi structure-fit {PLAIN}`" in choice
    assert "! greet" not in example("leaderboard") and "S10" not in example("check", code=None)


def test_the_leaderboard_counts_the_repeated_runs_that_the_choice_counts(example):
    results(example, ("greet", "2"), ("plain", "5"), ("plain", "5"), ("plain", "0"))          # the latest run of plain is below greet, all its runs together are above
    board = example("leaderboard")
    assert "(selected: plain) AHEAD, but not by enough" in board and "! greet" not in board and "plain is chosen, as the best guess" in board
    assert "S10" not in example("check", code=None) and "->" not in example("select", "--promote", code=None)


def test_equal_results_keep_what_is_in_use_and_structure_can_settle_it(example):
    results(example, ("plain", "2"), ("greet", "2"))
    said = example("select", "--promote", code=None)
    assert "plain is chosen, since the results are equal" in said and "->" not in said
    config = config_module.load(example.root)
    for one, level in ((PLAIN, 0.75), (GREET, 1)):
        tier_one.record_structure(config, one, [(level, "why"), (1, "why")], {"change": "c"})
    assert "greet is to replace the selected plain" in example("leaderboard")
    assert "selected 'plain' -> 'greet'" in example("select", "--promote", code=None)


def test_a_project_that_asks_for_significance_keeps_what_is_in_use(example):
    results(example, ("plain", "1"), ("greet", "5"), ("greet", "0"), ("greet", "2"))
    toml = example.root / "esoi.toml"
    toml.write_text(toml.read_text() + "\n[switching]\nrequire_significance = true\n")
    assert "! greet" not in example("leaderboard") and not re.search("S(10|33) greet", example("check", code=None))
    assert "->" not in example("select", "--promote", code=None)


def test_a_result_that_no_longer_counts_is_the_reason_given(example):
    code = next(p for p in (example.root / "shop").rglob("*.py") if "def greet" in p.read_text())
    code.write_text(code.read_text() + "\n\ndef one_more():\n    return 1\n")
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qam", "Change"], cwd=example.root, check=True)
    example("run", "greet_a_person", "--impl", "greet", "--record", code=None)
    said = example("select", "--promote", code=None)
    assert "the measured code changed since its commit" in said and "no run of the two on the same cases" not in said
    assert "greet beats the selected plain" not in said
    assert "plain is selected, but the measured code changed since its commit" in example("leaderboard")


def test_results_written_in_by_hand_are_not_sent_to_a_run(example):
    log = example.root / "evaluation/components/results.csv"
    write_csv(log, read_header(log), [{**r, "git_sha": ""} for r in read_csv(log)])
    (example.root / "evaluation/components/greet_a_person/score.py").rename(example.root / "scorer-kept.txt")
    said = example("select", "--promote", code=None)
    assert "esoi attest greet-a-person WAY" in said and "commit the code" not in said


def test_an_empty_command_is_named_where_the_results_are(example):
    table = next(p for p in example.root.rglob("metrics.csv") if any("greet_a_person" in (r.get("command") or "") for r in read_csv(p)))
    write_csv(table, read_header(table), [{**r, "command": ""} for r in read_csv(table)])
    said = example("leaderboard", code=None)
    assert "is empty, so nothing says that these are the results of greet-a-person" in said and 'command "esoi run greet_a_person --impl plain"' in said
