"""Cascading conditionals: the stage grammar, the selection rule, expiry, null results and what to run next."""
import datetime

from esoi.optimization.leaderboard import cascade_report, cascade_stages, stage_standings
from esoi.structure.structure_check import check
from esoi.structure.intent_registry import tables
from shared_fixtures.measured_example import under_git

TODAY = datetime.date(2026, 10, 29)
LIST = ("offline [sample=full | real=no | gate=all-pass] > staged [sample=sample | real=yes | gate=competitive | "
        "max-age-days=90] > whole [sample=full | real=yes]")


def row(impl, passed, cases=10, sample="", calls=0, date="2026-10-20", sha="x", model=""):
    return dict(date=date, component="c", impl=impl, passed=str(passed), cases=str(cases), cost_usd="0.0", cases_sha=sha,
                model_calls=str(calls), tokens_in="0", tokens_out="0", heldout="0/0", sample=sample,
                model=model or ("m" if calls else "none"))


def at(result, git_sha):
    """The row as recorded on one commit of the code."""
    return {**result, "git_sha": git_sha}


def offline(impl, passed):
    """A whole-set run of an arm with a simulated model: a free first stage of an arm that does call a model later."""
    return row(impl, passed, model="simulated")


def fresh(result):
    return ""


def stages():
    found, errors = cascade_stages.parse(LIST)
    assert errors == []
    return found


def test_the_list_is_read_into_ordered_stages():
    first, second, third = stages()
    assert [s.name for s in (first, second, third)] == ["offline", "staged", "whole"]
    assert (first.sample, first.real, first.gate) == ("full", False, "all-pass")
    assert (second.gate, second.max_age_days) == ("competitive", 90)
    assert not third.gated


def test_a_stage_s_own_text_lives_beside_the_bracket_by_stage_name():
    metric = {"cascading_conditionals": LIST,
              "cascading_conditionals_instruction": '{"offline": "Run the free check.", "staged": "Sample the cases."}',
              "cascading_conditionals_pass": '{"offline": "All pass."}',
              "cascading_conditionals_when": '{"staged": "a person approved the spend"}'}
    found, errors = cascade_stages.parse(metric["cascading_conditionals"])
    assert errors == []
    texts = cascade_stages.stage_texts(metric)
    assert cascade_stages.unknown_stage_text(found, texts) == []
    offline, staged, whole = cascade_stages.with_texts(found, texts)
    assert (offline.instruction, offline.pass_text) == ("Run the free check.", "All pass.")
    assert (staged.instruction, staged.when) == ("Sample the cases.", "a person approved the spend")
    assert whole.instruction == "" and whole.when == ""
    assert cascade_stages.missing_instruction([offline, staged, whole]) == ["whole"]


def test_a_text_field_naming_an_unknown_stage_is_a_problem():
    found, _ = cascade_stages.parse(LIST)
    texts = cascade_stages.stage_texts({"cascading_conditionals_instruction": '{"nope": "x"}'})
    assert "cascading_conditionals_instruction: text for stage 'nope', which is not one of this metric's stages" in \
        cascade_stages.unknown_stage_text(found, texts)


def test_when_in_the_bracket_is_now_an_unknown_key():
    _, errors = cascade_stages.parse("a [when=x | gate=all-pass]")
    assert any("when=x" in e and "not key=value with a key from" in e for e in errors)


def test_either_is_a_performer():
    stage, problems = cascade_stages.build("a", {"by": "either"})
    assert stage.by == "either" and problems == []


def test_an_empty_cell_is_no_cascade_and_the_unconfirmed_marker_is_not_part_of_the_list():
    assert cascade_stages.parse("") == ([], [])
    marked, errors = cascade_stages.parse("unconfirmed: for Joshua to confirm. a [gate=all-pass] > b")
    assert errors == [] and [s.name for s in marked] == ["a", "b"]


def test_a_malformed_list_says_what_is_wrong():
    _, errors = cascade_stages.parse("a [gate=sometimes | colour=red | min-pass-rate=2 | max-age-days=0] > a > B C")
    text = " ".join(errors)
    for expected in ("gate=sometimes", "colour=red", "min-pass-rate=2", "max-age-days=0", "used twice", "is not `name"):
        assert expected in text
    assert any("no gate or min-pass-rate" in e for e in cascade_stages.parse("a > b")[1])


def test_a_row_belongs_to_the_first_stage_that_claims_it():
    s = stages()
    assert stage_standings.stage_index(s, row("x", 10)) == 0                           # whole set, no model
    assert stage_standings.stage_index(s, row("x", 5, 5, sample="sample:5", calls=3)) == 1
    assert stage_standings.stage_index(s, row("x", 10, calls=3)) == 2                  # whole set with a model
    assert stage_standings.stage_index(s, row("x", 5, 5, sample="sample:5")) == 1     # no model does not keep a sample out of the sampled stage


def test_an_arm_that_calls_no_model_meets_the_model_arms_at_the_same_stage():
    s = stages()
    free, paid = row("free", 9), row("paid", 8, calls=3)
    standing = stage_standings.standings(s, {"free": [free], "paid": [paid]}, TODAY, fresh)
    assert sorted(standing["free"].rows) == [0, 2] and sorted(standing["paid"].rows) == [2]
    decision = stage_standings.decide(s, standing)
    assert (decision.winner, decision.stage) == ("free", 2)   # compared directly on the same cases, the higher result wins


def test_a_stage_that_was_not_run_has_no_result_and_is_next():
    s = stages()
    standing = stage_standings.standings(s, {"a": [offline("a", 10)]}, TODAY, fresh)
    assert standing["a"].rows.keys() == {0}
    assert stage_standings.next_stage(s, standing["a"])[0] == 1
    assert stage_standings.next_stage(s, standing["a"])[1] == "not run"


def test_a_failed_gate_stops_the_cascade():
    s = stages()
    standing = stage_standings.standings(s, {"a": [row("a", 9)]}, TODAY, fresh)
    index, why = stage_standings.next_stage(s, standing["a"])
    assert index is None and "not every case passed" in why


def test_the_competitive_gate_compares_with_the_selected_implementation():
    s = stages()
    history = {"sel": [row("sel", 10), row("sel", 9, 10, "sample:10", 3)], "new": [row("new", 10), row("new", 3, 10, "sample:10", 3)]}
    standing = stage_standings.standings(s, history, TODAY, fresh)
    index, why = stage_standings.next_stage(s, standing["new"], standing["sel"])
    assert index is None and "sel has a better result at this stage" in why


def test_a_result_expires_when_it_is_stale_or_older_than_the_stage_allows():
    s = stages()
    old = row("a", 9, 10, "sample:10", 3, date="2026-06-01")
    standing = stage_standings.standings(s, {"a": [row("a", 10), old]}, TODAY, fresh)["a"]
    assert 1 in standing.expired and "days old" in standing.expired[1][1] and 1 not in standing.rows
    assert stage_standings.next_stage(s, standing)[1].startswith("expired")
    changed = stage_standings.standings(s, {"a": [row("a", 10)]}, TODAY, lambda r: "the measured code changed")["a"]
    assert changed.rows == {} and 0 in changed.expired


def test_the_latest_stage_run_decides_between_the_implementations_that_reached_it():
    s = stages()
    history = {"a": [offline("a", 10), row("a", 6, 10, "sample:10", 3)], "b": [offline("b", 10), row("b", 9, 10, "sample:10", 3)]}
    decision = stage_standings.decide(s, stage_standings.standings(s, history, TODAY, fresh))
    assert (decision.winner, decision.stage, decision.kept) == ("b", 1, [])


def test_the_selected_one_that_led_at_a_shared_earlier_stage_is_kept_until_run_at_the_latest():
    s = stages()
    base = {"a": [offline("a", 7), row("a", 6, 10, "sample:10", 3)], "b": [offline("b", 7), row("b", 8, 10, "sample:10", 3)]}
    assert stage_standings.decide(s, stage_standings.standings(s, base, TODAY, fresh)).winner == "b"       # b leads the latest stage
    history = stage_standings.standings(s, {**base, "c": [offline("c", 10)]}, TODAY, fresh)
    # c scored higher than b at offline, the stage they share, and has not been run at staged: only the selected arm is kept for that
    kept = stage_standings.decide(s, history, None, "c")
    assert kept.winner == "c" and kept.kept == ["c"] and kept.leader == "b"
    assert any("kept until measured at staged" in n for n in kept.notes)
    other = stage_standings.decide(s, history, None, "a")                                          # a is selected: c is only a challenger
    assert other.winner == "b" and other.kept == [] and other.challengers == ["c"] and other.challenger_stages == {"c": "offline"}
    assert any("c leads b at offline and is not yet measured at staged" in n for n in other.notes)
    run = {**base, "c": [offline("c", 10), row("c", 3, 10, "sample:10", 3)]}                   # once run, its later score decides
    settled = stage_standings.decide(s, stage_standings.standings(s, run, TODAY, fresh), None, "c")
    assert settled.winner == "b" and settled.kept == [] and settled.challengers == []


def test_an_archived_selected_arm_is_not_kept_and_a_non_selected_early_lead_never_wins():
    s = stages()
    base = {"a": [offline("a", 7), row("a", 6, 10, "sample:10", 3)], "b": [offline("b", 7), row("b", 8, 10, "sample:10", 3)], "c": [offline("c", 10)]}
    without_c = {k: v for k, v in base.items() if k != "c"}   # archived arms are removed from the history before the decision (``without_archived``)
    decision = stage_standings.decide(s, stage_standings.standings(s, without_c, TODAY, fresh), None, "c")
    assert decision.winner == "b" and decision.kept == [] and decision.challengers == []
    unselected = stage_standings.decide(s, stage_standings.standings(s, base, TODAY, fresh), None, "")
    assert unselected.winner == "b" and unselected.challengers == ["c"]


def test_a_baseline_is_shown_and_comparable_but_never_the_leader_or_the_winner():
    s = stages()
    history = {"a": [offline("a", 10), row("a", 6, 10, "sample:10", 3)], "base": [offline("base", 10), row("base", 9, 10, "sample:10", 3)]}
    standing = stage_standings.standings(s, history, TODAY, fresh)
    plain = stage_standings.decide(s, standing)
    assert plain.winner == "base"                                               # without marking it, the higher score wins as always
    decision = stage_standings.decide(s, standing, None, "a", baseline=frozenset({"base"}))
    assert decision.winner == "a" and decision.leader == "a"                    # the baseline is never the leader or the winner
    assert decision.challengers == []                                          # and never reported as a challenger worth running further
    assert "base" in standing                                                  # it still stands in the standings: shown and comparable


def test_a_solution_with_only_a_baseline_at_the_latest_stage_falls_back_to_it():
    s = stages()
    history = {"base": [offline("base", 10), row("base", 9, 10, "sample:10", 3)]}
    standing = stage_standings.standings(s, history, TODAY, fresh)
    decision = stage_standings.decide(s, standing, baseline=frozenset({"base"}))
    assert decision.winner == "base"                                          # the only arm at all: falls back rather than choosing nothing


def test_results_on_other_cases_are_not_compared():
    s = stages()
    history = {"a": [row("a", 10)], "b": [row("b", 10, 20, sha="other")]}
    decision = stage_standings.decide(s, stage_standings.standings(s, history, TODAY, fresh))
    assert decision.winner == "b" and any("not compared" in n for n in decision.notes)


def test_an_arm_is_compared_on_its_earlier_row_on_the_same_cases_when_its_latest_covers_others():
    s = stages()
    history = {"a": [at(row("a", 25, 30, "sample:30", 3, "2026-12-14"), "c1")],
               "b": [at(row("b", 19, 30, "sample:30", 3, "2026-12-15"), "c1"), at(row("b", 9, 10, "sample:10", 3, "2026-12-16"), "c1")]}
    standing = stage_standings.standings(s, history, TODAY, fresh)
    assert standing["b"].rows[1]["cases"] == "10"
    decision = stage_standings.decide(s, standing)
    assert decision.winner == "a" and "b compared on its 2026-12-15 row on the same 30 cases" in decision.notes
    assert not any("not compared" in n for n in decision.notes)


def test_an_expired_or_other_case_row_is_not_borrowed():
    s = stages()
    history = {"a": [at(row("a", 25, 30, "sample:30", 3, "2026-12-14"), "c1")],
               "b": [at(row("b", 19, 30, "sample:30", 3, "2026-12-15", sha="old"), "c1"), at(row("b", 9, 10, "sample:10", 3, "2026-12-16"), "c1")]}
    standing = stage_standings.standings(s, history, TODAY, lambda r: "stale" if r["cases_sha"] == "old" else "")
    assert any("not compared" in n for n in stage_standings.decide(s, standing).notes)


def test_nothing_counting_chooses_nothing():
    decision = stage_standings.decide(stages(), stage_standings.standings(stages(), {}, TODAY, fresh))
    assert decision.winner == "" and decision.stage == -1


def test_the_run_line_reproduces_the_stage_sample():
    s = cascade_stages.parse("a [sample=sample:10 | real=yes | gate=all-pass] > b [sample=full]")[0]
    assert cascade_report.run_command("comp", "impl", s[0]) == "esoi run comp --impl impl --sample 10 --record"
    assert cascade_report.run_command("comp", "impl", s[1]) == "esoi run comp --impl impl --record"


def set_cascade(cfg, text):
    path = cfg.structure / "metrics.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    assert "cascading_conditionals" in cols
    for r in rows:
        if r["metric_id"] == "greeting-pass-rate":
            r["cascading_conditionals"] = text
    tables.write_csv(path, cols, rows)


def test_s32_reports_a_list_that_cannot_be_read(cfg):
    assert not any(line.startswith("S32") for line in check.check(cfg))
    set_cascade(cfg, "offline [gate=maybe]")
    assert any(line.startswith("S32 metrics.csv greeting-pass-rate") and "gate=maybe" in line for line in check.check(cfg))


def test_s33_follows_the_cascade_and_a_waiver_names_the_pending_decision(cfg):
    set_cascade(cfg, "whole [sample=full | real=no]")
    selected = "live"
    assert not any(line.startswith("S33") for line in check.check(cfg))
    results = tables.read_csv(cfg.results_path)
    for r in results:
        if r["impl"] != "live":
            r["passed"], r["dev"] = "0", "0/2"                              # the selected arm is the best: still clean
    assert not any(line.startswith("S33") for line in check.check(cfg))
    for r in results:
        r["passed"], r["dev"] = ("2", "2/2") if r["impl"] == "shout" else ("0", "0/2")
    tables.write_csv(cfg.results_path, tables.read_header(cfg.results_path), results)
    problems, advice = check.check_all(cfg)[:2]
    assert not any(line.startswith("S33") for line in problems) and any(line.startswith("S33") and "may be chance" in line for line in advice)      # 2 of 2 against none is no sure lead
    for r in results:
        r["cases"], r["passed"], r["dev"] = ("40", "40", "40/40") if r["impl"] == "shout" else ("40", "0", "0/40")
    tables.write_csv(cfg.results_path, tables.read_header(cfg.results_path), results)
    found = [line for line in check.check(cfg) if line.startswith("S33")]
    assert found and "shout" in found[0] and selected in found[0]


def test_the_cascade_command_reports_stages_results_and_the_next_run(cfg, capsys):
    set_cascade(cfg, "whole [sample=full | real=no]")
    under_git(cfg.root)
    assert cascade_report.run_cli(cfg, "greet-a-person", strict=False) == 0
    out = capsys.readouterr().out
    assert "greeting-pass-rate: whole" in out and "Ahead in the cascade: " in out and "Next for" in out


def test_promotion_follows_the_cascade_when_the_metric_has_one(cfg):
    from esoi.optimization.promote_the_winner import promote
    from esoi.structure.intent_registry import registry
    set_cascade(cfg, "whole [sample=full | real=no]")
    results, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    for r in results:   # the baseline passes every case and the live arm one
        r.update(cases="40", passed="40", dev="40/40") if r["impl"] == "shout" else r.update(cases="40", passed="20", dev="20/40")
    tables.write_csv(cfg.results_path, header, results)
    [proposal] = promote.propose(cfg, registry.load(cfg), stale=lambda c, comp, row, strict: "")
    assert (proposal.winner, proposal.current) == ("shout", "live")
    assert "metric cascade" in proposal.selected_by and "latest stage run" in proposal.selected_by
    for r in results:   # the live arm passes every case: the cascade keeps it
        r.update(cases="40", passed="40", dev="40/40") if r["impl"] == "live" else r.update(cases="40", passed="20", dev="20/40")
    tables.write_csv(cfg.results_path, header, results)
    assert promote.propose(cfg, registry.load(cfg), stale=lambda c, comp, row, strict: "") == []


def clear_selected(cfg):
    path = cfg.structure / "solutions.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["solution_id"] == "greet-a-person":
            r["selected"] = ""
    tables.write_csv(path, cols, rows)


def test_an_empty_selected_gets_its_first_choice_from_the_metric_and_a_tie_names_the_arms(cfg):
    from esoi.optimization.promote_the_winner import promote
    from esoi.structure.intent_registry import registry
    set_cascade(cfg, "whole [sample=full | real=no | gate=all-pass]")
    clear_selected(cfg)
    results, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    for r in results:   # a first choice is made only of an implementation a call can run, so the winner is a declared one
        r["impl"] = "greet" if r["impl"] == "shout" else r["impl"]
    for r in results:   # one arm passes every case, the others one
        r.update(passed="2", dev="2/2") if r["impl"] == "greet" else r.update(passed="1", dev="1/2")
    tables.write_csv(cfg.results_path, header, results)
    fresh_rows = lambda c, comp, row, strict: ""
    [proposal] = promote.propose(cfg, registry.load(cfg), stale=fresh_rows)
    assert (proposal.status, proposal.winner, proposal.selected) == ("promote", "greet", "greet")   # an empty `promotion` is automatic
    assert "selected" in proposal.selected_by and "greet 2/2" in proposal.selected_by
    for r in results:   # every arm passes every case: a tie, which the metric cannot break
        r.update(passed="2", dev="2/2")
    tables.write_csv(cfg.results_path, header, results)
    [tied] = promote.propose(cfg, registry.load(cfg), stale=fresh_rows)
    assert tied.status == "blocked" and "a tie at whole" in tied.reason and "greet 2/2" in tied.reason
    for r in results:   # one arm only
        if r["impl"] != "greet":
            r["impl"] = "other"
    only = [r for r in results if r["impl"] == "greet"][:1]
    tables.write_csv(cfg.results_path, header, only)
    [single] = promote.propose(cfg, registry.load(cfg), stale=fresh_rows)
    assert single.status == "promote" and single.winner == "greet"


def test_s33_does_not_fail_because_the_cases_changed_after_the_run(cfg):
    from esoi.optimization.leaderboard import case_identity
    set_cascade(cfg, "whole [sample=full | real=no]")
    path = case_identity.cases_files("greet_a_person", cfg.evaluation)[0]
    path.write_text(path.read_text() + "\n")   # every recorded row is now on other cases: the standing still holds, as advice
    assert not any(line.startswith("S33") for line in check.check(cfg))


def test_s33_disagreement_that_exists_only_on_results_from_other_cases_is_advice(cfg):
    from esoi.optimization.leaderboard import case_identity
    set_cascade(cfg, "whole [sample=full | real=no]")
    results = tables.read_csv(cfg.results_path)
    for r in results:
        r["cases"], r["passed"], r["dev"] = ("40", "40", "40/40") if r["impl"] == "shout" else ("40", "0", "0/40")
    tables.write_csv(cfg.results_path, tables.read_header(cfg.results_path), results)
    assert any(line.startswith("S33") for line in check.check(cfg))   # a real disagreement on current cases is still a problem
    path = case_identity.cases_files("greet_a_person", cfg.evaluation)[0]
    path.write_text(path.read_text() + "\n")   # now every result is on other cases: the same finding only informs
    problems, advice = check.check_all(cfg)
    assert not any(line.startswith("S33") for line in problems)
    assert any(line.startswith("S33") and "other cases" in line for line in advice)



def test_a_metric_beneath_the_solutions_own_metric_is_not_compared_with_selected():
    from esoi.structure.structure_check.rules.cascade_rules import refines_own_metric
    main = {"metric_id": "m-main", "solution_ids": "s1", "parent_metric_ids": "m-area"}
    hard = {"metric_id": "m-hard", "solution_ids": "s1", "parent_metric_ids": "m-main"}
    other = {"metric_id": "m-other", "solution_ids": "s2", "parent_metric_ids": "m-main"}
    metrics = [main, hard, other]
    assert refines_own_metric(hard, "s1", metrics)             # a kind of s1's work, ranked under s1's own metric
    assert not refines_own_metric(main, "s1", metrics)         # the authoritative metric still decides `selected`
    assert not refines_own_metric(other, "s2", metrics)        # a parent that belongs to another solution changes nothing


def test_repeated_runs_of_one_arm_are_pooled_when_ranking():
    """One arm's lucky latest run no longer beats an arm whose repeats pooled to the better rate."""
    s = stages()
    history = {"steady": [at(row("steady", p, calls=3, date=f"2026-10-2{d}"), "c1") for d, p in ((0, 9), (1, 8), (2, 9))],
               "lucky": [at(row("lucky", p, calls=3, date=f"2026-10-2{d}"), "c1") for d, p in ((0, 6), (1, 6), (2, 10))]}
    standing = stage_standings.standings(s, history, TODAY, fresh)
    assert standing["steady"].rows[2]["runs"] == "3" and standing["steady"].rows[2]["passed_total"] == "26"
    assert stage_standings.decide(s, standing).winner == "steady"                      # the single latest runs would have chosen "lucky"
    assert "26/30 over 3 runs" in cascade_report.describe(standing["steady"].rows[2])


def test_a_pool_takes_only_runs_of_the_same_commit_that_still_count():
    s = stages()
    history = {"a": [at(row("a", 10, calls=3, date="2026-10-20"), "c0"), at(row("a", 7, calls=3, date="2026-10-21"), "c1"),
                     at(row("a", 9, calls=3, date="2026-10-22"), "c1"), at(row("a", 2, calls=3, date="2026-10-22"), "c2-dirty")],
               "b": [at(row("b", 8, calls=3, date="2026-10-22"), "c1"), at(row("b", 5, calls=3, date="2026-10-23"), "c1-dirty"),
                     at(row("b", 6, calls=3, date="2026-10-24"), "c1-dirty")]}
    standing = stage_standings.standings(s, history, TODAY, fresh)
    assert "runs" not in standing["a"].rows[2]                                          # the newest run is on a dirty tree: one run, not a pool
    assert "runs" not in standing["b"].rows[2] and standing["b"].rows[2]["passed"] == "6"
    history["a"].pop()
    assert stage_standings.standings(s, history, TODAY, fresh)["a"].rows[2]["passed_total"] == "16"   # the run on another commit is left out
    pooled = stage_standings.pooled_history(history, lambda r: "stale" if r["date"] == "2026-10-21" else "")
    assert [r["date"] for r in pooled["a"]] == ["2026-10-20", "2026-10-21", "2026-10-22"] and "runs" not in pooled["a"][2]
    assert stage_standings.pooled_history(history, fresh)["a"][-1]["runs"] == "2"
