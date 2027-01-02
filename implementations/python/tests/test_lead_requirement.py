"""The lead a cascade stage requires: the grammar, the test statistic, the default, part scoping and the tie-break."""
import datetime
import json
from math import comb

from esoi.optimization.leaderboard import cascade_stages, lead_requirement, rival_decisions, stage_standings, stats, switching_policy
from esoi.optimization.leaderboard.parent_confirmation.interface import peer_floor
from esoi.optimization.leaderboard.stage_standings import PEER_READING

TODAY = datetime.date(2026, 11, 12)


def result(impl, passed, cases, cost="1.0", seconds="10", date="2026-11-10", sha="s1", runs=1):
    """A whole-run row of a model arm; a pool of runs carries the summed counts as ``stage_standings.pooled_row`` writes them."""
    found = dict(date=date, component="c", impl=impl, passed=str(passed), cases=str(cases), cost_usd=cost, seconds=seconds, cases_sha="x",
                 git_sha=sha, model_calls="3", tokens_in="0", tokens_out="0", heldout="0/0", sample="", model="m")
    if runs > 1:
        found.update(runs=str(runs), passed_total=str(passed), cases_total=str(cases * runs))
    return found


def fresh(row):
    return ""


def stage(cell):
    found, errors = cascade_stages.parse(f"whole [sample=full | real=yes | {cell}]" if cell else "whole [sample=full | real=yes]")
    assert errors == []
    return found


def decide(cell, rows, incumbent="", parts=None):
    stages = stage(cell)
    standing = stage_standings.standings(stages, {r["impl"]: [r] for r in rows}, TODAY, fresh)
    part_standing = {name: stage_standings.standings(stages, {impl: [r] for impl, r in found.items()}, TODAY, fresh)
                     for name, found in (parts or {}).items()}
    return stage_standings.decide(stages, standing, None, incumbent, part_standing)


# the grammar

def test_the_keys_are_read_into_a_requirement():
    found = stage("lead=margin:0.05+significant:0.05 | lead-on=code:significant:0.1,prose:margin:0.2 | tie-break=cost_usd:low,seconds:low")[0].requirement
    assert [(l.kind, l.value) for l in found.whole] == [("margin", 0.05), ("significant", 0.05)]
    assert [(n, [(l.kind, l.value) for l in ls]) for n, ls in found.parts] == [("code", [("significant", 0.1)]), ("prose", [("margin", 0.2)])]
    assert found.tie_break == (("cost_usd", "low"), ("seconds", "low"))
    assert found.declared and found.part_names == ["code", "prose"]


def test_a_stage_without_the_keys_declares_nothing_and_any_is_the_default():
    assert not stage("")[0].requirement.declared
    assert not stage("lead=any")[0].requirement.declared


def test_a_malformed_requirement_says_what_is_wrong():
    cell = "whole [sample=full | lead=margin:-1+significant:2 | lead-on=Bad:margin:0.1,code:any,kind:margin:0.1,kind:margin:0.2,x | tie-break=price:low,seconds:up]"
    _, errors = cascade_stages.parse(cell)
    text = " ".join(errors)
    for expected in ("margin:-1", "significant:2", "Bad", "code:any", "twice", "not part:requirement", "price:low", "seconds:up"):
        assert expected in text
    assert any("no effect without a lead" in e for e in cascade_stages.parse("whole [tie-break=cost_usd:low]")[1])


# the statistic, against hand-computed values

def test_fisher_25_of_27_against_24_of_27_is_exactly_one():
    # margins 27, 27 and 49 passes: the six tables k=22..27 have 80730, 473850, 1026675, 1026675, 473850, 80730 of C(54, 5) = 3162510 ways,
    # and the table seen (k=25) is among the least likely or equal to the largest, so every table counts and p = 1
    assert sum(comb(27, k) * comb(27, 49 - k) for k in range(22, 28)) == comb(54, 5) == 3162510
    assert stats.fisher_exact_two_sided(25, 27, 24, 27) == 1.0


def test_fisher_9_of_9_against_3_of_9_is_168_over_18564():
    # k=9 and k=3 are the only tables as unlikely as the one seen: each C(9, 9) * C(9, 3) / C(18, 12) = 84 / 18564
    assert comb(18, 12) == 18564
    assert abs(stats.fisher_exact_two_sided(9, 9, 3, 9) - 168 / 18564) < 1e-12


def test_a_significant_lead_needs_a_higher_pass_rate_and_a_p_below_alpha():
    lead = lead_requirement.Lead("significant", 0.05)
    shown, text = lead_requirement.lead_over(lead, result("a", 25, 27), result("b", 24, 27))
    assert not shown and text.startswith("lead 25/27 vs 24/27 not significant at 0.05 (difference +0.037; two-sided exact Fisher test") and "unpaired" in text
    assert lead_requirement.lead_over(lead, result("a", 9, 9), result("b", 3, 9))[0] is True
    assert lead_requirement.lead_over(lead, result("a", 3, 9), result("b", 9, 9)) == (False, "lead 3/9 vs 9/9 is not a higher pass rate")


def test_a_pool_counts_each_case_once_in_the_test():
    pool = result("a", 27, 9, runs=3)   # 27 of 27 over three runs of nine cases
    other = result("b", 18, 9, runs=3)  # 18 of 27: six of the nine cases a run
    assert lead_requirement.counts(pool) == (27, 27)                       # the rate reads every run
    shown, text = lead_requirement.lead_over(lead_requirement.Lead("significant", 0.05), pool, other)
    assert not shown and text.startswith("lead 9/9 vs 6/9 not significant")   # nine cases, never twenty-seven


def outcomes(impl, passed, sha="x", **more):
    return [dict(component="c", impl=impl, cases_sha=sha, sample="", case_id=f"k{i}", ok="1" if ok else "0", score="", **more) for i, ok in enumerate(passed)]


REUSED = "reused 5 case(s) already run for this implementation version"


def test_replayed_runs_are_never_new_evidence_and_the_lead_is_tested_by_case():
    """Five cases, 4 of 5 against 1 of 5, recorded three times of which two are replays: it was once '12/15 vs 3/15 significant'."""
    stages = stage("lead=significant:0.05")
    history = {impl: [result(impl, n, 5), dict(result(impl, n, 5), details=REUSED), dict(result(impl, n, 5), details=REUSED)] for impl, n in (("a", 4), ("b", 1))}
    standing = stage_standings.standings(stages, history, TODAY, fresh)
    assert all("runs" not in s.rows[0] for s in standing.values())
    log = outcomes("a", [1, 1, 1, 1, 0]) + outcomes("b", [1, 0, 0, 0, 0])
    found = stage_standings.decide(stages, standing, None, "b", evidence=lead_requirement.Evidence(log, history))
    assert found.winner == "b" and "lead 4/5 vs 1/5 not significant" in found.why
    assert "McNemar" in found.why and "p=0.25 " in found.why and "3 of 5 cases disagree" in found.why and "unpaired" not in found.why


def test_a_replay_of_a_run_that_was_never_recorded_is_kept_once():
    only = [dict(result("a", 4, 5), details=REUSED, date=f"2026-11-0{d}") for d in (1, 2)]
    assert stage_standings.without_replays(only) == only[:1]
    other = result("a", 3, 5)
    assert stage_standings.without_replays([other] + only) == [other, only[0]]
    partly = dict(result("a", 4, 5), details="reused 2 case(s) already run for this implementation version")
    assert not stage_standings.is_replay(partly) and stage_standings.is_replay(dict(result("a", 4, 5), model_calls="0", details="replayed 5 model call(s) from the cassette"))


def test_repeated_runs_of_a_case_are_aggregated_within_it_over_as_many_runs_of_each_arm():
    a = dict(result("a", 14, 5, runs=3), case_runs='{"k0": "111", "k1": "111", "k2": "111", "k3": "111", "k4": "110"}')
    b = dict(result("b", 4, 5, runs=3), case_runs='{"k0": "111", "k1": "100", "k2": "000", "k3": "000", "k4": "000"}')
    test = rival_decisions.pair_tests([(a, b)], None, None, switching_policy.Policy())[0]
    assert (test.shared, test.differ, test.toward, test.paired) == (5, 4, -1, True) and test.p == 2 / 16 and "over 3 runs" in test.test
    single = rival_decisions.pair_tests([(a, result("b", 1, 5))], outcomes("b", [1, 0, 0, 0, 0]), None, switching_policy.Policy())[0]
    assert single.differ == 3 and "McNemar" in single.test and "newest" in single.counted      # one run of b is set against one run of a


def test_a_required_lead_is_corrected_for_the_rivals_and_the_looks_like_the_leaderboard():
    ahead, rivals = [1] * 40, {name: [0] * 7 + [1] * 33 for name in ("b", "c")}      # two-sided p = 1/64 against each alone
    log = outcomes("a", ahead) + [r for name, ok in rivals.items() for r in outcomes(name, ok)]
    one, two = [result("a", 40, 40), result("b", 33, 40)], [result("a", 40, 40), result("b", 33, 40), result("c", 33, 40)]

    def winner(rows, history=None):
        stages = stage("lead=significant:0.05")
        standing = stage_standings.standings(stages, {r["impl"]: [r] for r in rows}, TODAY, fresh)
        return stage_standings.decide(stages, standing, None, "b", evidence=lead_requirement.Evidence(log, history))
    assert winner(one).winner == "a"
    both = winner(two)
    assert both.winner == "b" and "p=0.0312 " in both.why                               # doubled by Holm, over the 0.0304 of a first look
    looks = {r["impl"]: [dict(r, sample="sample:3"), r] for r in one}
    assert winner(one, looks).winner == "b" and "look 2" in winner(one, looks).why
    board = rival_decisions.decisions({r["impl"]: r for r in two}, "a", per_case=log)
    assert [d.p for d in board] == [2 / 64, 2 / 64] and not any(d.significant for d in board)   # the leaderboard says the same


def test_a_part_is_paired_on_the_cases_of_the_part():
    log = [dict(r, circumstances="code" if int(r["case_id"][1:]) < 8 else "") for r in outcomes("a", [1] * 10) + outcomes("b", [0] * 8 + [1] * 2)]
    lead = lead_requirement.Evidence(log).of_part("code")
    test = lead_requirement.lead_tests(0.05, result("a", 8, 8), [result("b", 0, 8)], lead)["b"]
    assert test.paired and (test.differ, test.shared) == (8, 8)


def test_a_significant_p_in_the_other_direction_is_not_a_shown_lead():
    a, b = dict(result("a", 10, 10), balanced="0.9"), dict(result("b", 10, 10), balanced="0.8")   # ahead on average, behind on every case but one
    scores = [dict(r, score="0.5" if r["case_id"] != "k0" else "0.9") for r in outcomes("a", [1] * 10)] + [dict(r, score="0.6" if r["case_id"] != "k0" else "0.1") for r in outcomes("b", [1] * 10)]
    assert lead_requirement.lead_over(lead_requirement.Lead("significant", 0.05), a, b, lead_requirement.lead_tests(0.05, a, [b], lead_requirement.Evidence(scores)))[0] is False
    assert not rival_decisions.decisions({"a": a, "b": b}, "b", per_case=scores)[0].significant


def test_a_stage_judged_by_ai_says_its_p_counts_the_judges_as_independent():
    rows = [result("a", 9, 9), result("b", 3, 9)]
    assert "one model family are not" in decide("lead=significant:0.05 | by=ai", rows, incumbent="b").why
    assert "one model family" not in decide("lead=significant:0.05 | by=human", rows, incumbent="b").why
    assert "one model family" not in decide("lead=margin:0.1 | by=ai", rows, incumbent="b").why


def test_the_peer_floor_counts_each_case_once():
    req = stage("requires=end_to_end:peer")[0].requirement
    run = {"a": result("a", 12, 5, runs=3), "b": result("b", 3, 5, runs=3)}     # 4 of 5 against 1 of 5, three times
    assert peer_floor.unmet(req.requires, "b", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == ""


def test_a_margin_is_an_absolute_difference_in_the_score():
    lead = lead_requirement.Lead("margin", 0.1)
    assert lead_requirement.lead_over(lead, result("a", 8, 10), result("b", 7, 10))[0] is True     # 0.8 - 0.7, within rounding
    assert lead_requirement.lead_over(lead, result("a", 8, 10), result("b", 75, 100))[0] is False


# the decision

def test_default_behaviour_is_unchanged_the_highest_result_wins():
    found = decide("", [result("a", 25, 27), result("b", 24, 27, cost="0.1")], incumbent="b")
    assert (found.winner, found.why, found.required) == ("a", "", False)


def test_a_lead_that_is_shown_lets_the_leader_win():
    found = decide("lead=significant:0.05 | tie-break=cost_usd:low", [result("a", 9, 9, cost="5"), result("b", 3, 9, cost="0.1")], incumbent="b")
    assert found.winner == "a" and found.required and found.contenders == []


def test_without_the_lead_the_cheaper_arm_per_case_wins_and_says_why():
    found = decide("lead=significant:0.05 | tie-break=cost_usd:low", [result("a", 25, 27, cost="5"), result("b", 24, 27, cost="1")], incumbent="a")
    assert found.winner == "b"
    assert found.why.startswith("lead 25/27 vs 24/27 not significant at 0.05 (") and found.why.endswith("; b cheaper per case")
    assert found.contenders == ["a", "b"] and found.leader == "a"


def test_tie_break_is_per_case_and_an_unknown_figure_comes_last():
    rows = [result("a", 25, 27, cost="5"), result("b", 24, 27, cost=""), result("c", 24, 27, cost="2")]
    assert decide("lead=significant:0.05 | tie-break=cost_usd:low", rows).winner == "c"
    assert decide("lead=significant:0.05 | tie-break=seconds:high", [result("a", 25, 27, seconds="5"), result("b", 24, 27, seconds="50")]).winner == "b"
    second = decide("lead=significant:0.05 | tie-break=cost_usd:low,seconds:low", [result("a", 25, 27, cost="1", seconds="9"), result("b", 24, 27, cost="1", seconds="3")])
    assert second.winner == "b"


def test_without_a_tie_break_the_selected_arm_stays_when_the_lead_is_not_shown():
    rows = [result("a", 25, 27), result("b", 24, 27)]
    kept = decide("lead=significant:0.05", rows, incumbent="b")
    assert kept.winner == "b" and kept.why.startswith("lead 25/27 vs 24/27 not significant at 0.05 (") and kept.why.endswith("; b stays as the selected arm")
    assert decide("lead=significant:0.05", rows, incumbent="").winner == "a"          # no incumbent among the contenders: the leader
    assert decide("lead=significant:0.05", rows, incumbent="z").winner == "a"


def test_a_margin_requirement_decides_the_same_way():
    rows = [result("a", 9, 10), result("b", 8, 10)]
    assert decide("lead=margin:0.2", rows, incumbent="b").winner == "b"
    assert decide("lead=margin:0.1", rows, incumbent="b").winner == "a"


def test_a_part_carries_its_own_requirement():
    rows = [result("a", 9, 9), result("b", 3, 9)]
    code = {"a": result("a", 5, 6), "b": result("b", 4, 6)}              # not significant on the code cases
    assert decide("lead=significant:0.05", rows, incumbent="b").winner == "a"
    scoped = decide("lead=significant:0.05 | lead-on=code:significant:0.05", rows, incumbent="b", parts={"code": code})
    assert scoped.winner == "b" and scoped.why.startswith("on code: lead 5/6 vs 4/6 not significant at 0.05")
    only_part = decide("lead-on=code:margin:0.1", rows, incumbent="b", parts={"code": {"a": result("a", 6, 6), "b": result("b", 4, 6)}})
    assert only_part.winner == "a"


def test_an_arm_with_no_rows_for_the_part_has_not_shown_its_lead_there():
    found = decide("lead-on=code:margin:0.1", [result("a", 9, 9), result("b", 3, 9)], incumbent="b", parts={"code": {"a": result("a", 6, 6)}})
    assert found.winner == "b" and "no recorded rows for b" in found.why


def test_the_requirement_of_the_stage_the_choice_rests_on_is_the_one_that_applies():
    found, errors = cascade_stages.parse("offline [sample=full | real=no | gate=all-pass | lead=significant:0.05] > whole [sample=full | real=yes]")
    assert errors == []
    rows = {"a": [result("a", 9, 9)], "b": [result("b", 8, 9)]}
    for impl in rows:
        rows[impl][0].update(model_calls="3")
    standing = stage_standings.standings(found, rows, TODAY, fresh)
    assert stage_standings.decide(found, standing, None, "b").winner == "a"      # the latest stage run declares nothing: the highest result


# requires: another component's results gate the stage

def test_requires_is_read_and_a_malformed_one_says_what_is_wrong():
    found = stage("requires=open:0.9,depth:0.8:3,hard::2")[0].requirement
    assert found.requires == (("open", 0.9, 1), ("depth", 0.8, 3), ("hard", None, 2)) and found.declared
    assert any("requires `x:2`" in e for e in cascade_stages.parse("whole [sample=full | requires=x:2]")[1])


def test_an_arm_without_what_a_stage_requires_is_not_selectable_and_a_requirement_nobody_meets_yet_is_skipped():
    stages = stage("requires=depth:0.8:3")
    req = stages[0].requirement
    depth = {"a": result("a", 24, 10, runs=3), "b": result("b", 15, 10, runs=3)}
    assert peer_floor.unmet(req.requires, "a", {"depth": depth}, lead_requirement.PEER_ALPHA, PEER_READING) == ""
    assert peer_floor.unmet(req.requires, "b", {"depth": depth}, lead_requirement.PEER_ALPHA, PEER_READING) == "depth pass rate 0.5 is below the floor 0.8"
    assert peer_floor.unmet(req.requires, "c", {"depth": depth}, lead_requirement.PEER_ALPHA, PEER_READING) == "no counting depth result"
    assert peer_floor.unmet(req.requires, "c", {"depth": {"a": result("a", 8, 10)}}, lead_requirement.PEER_ALPHA, PEER_READING) == ""     # no arm has three depth runs yet: skipped
    rows = [result("a", 9, 10, cost="5"), result("b", 9, 10, cost="1")]
    standing = stage_standings.standings(stages, {r["impl"]: [r] for r in rows}, TODAY, fresh)
    other = stage_standings.standings(stages, {"a": [result("a", 24, 10, runs=3)]}, TODAY, fresh)
    found = stage_standings.decide(stages, standing, None, "", None, {"depth": other})
    assert found.winner == "a" and any("b is not selectable" in n and "no counting depth result" in n for n in found.notes)


# requires=<component>@<key>: a child arm is held to its parent's whole result run with it

def test_requires_with_a_variant_key_is_read_and_a_bad_key_says_what_is_wrong():
    found = stage("requires=end_to_end@route_arm:0.8:2")[0].requirement
    assert found.requires == (("end_to_end@route_arm", 0.8, 2),) and found.required_components == ["end_to_end"]
    assert any("requires `e@Bad`" in e for e in cascade_stages.parse("whole [sample=full | requires=e@Bad]")[1])


def test_a_variant_run_is_found_above_the_floor_and_blocks_below_it_and_the_most_cases_base_is_taken():
    req = stage("requires=end_to_end@route_arm:0.8")[0].requirement
    run = {"qar_live@route_arm=good": result("qar_live@route_arm=good", 9, 10), "qar_live@route_arm=bad": result("qar_live@route_arm=bad", 5, 10),
           "qar_live": result("qar_live", 10, 10)}
    assert peer_floor.unmet(req.requires, "good", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == ""
    assert peer_floor.unmet(req.requires, "bad", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == "end_to_end pass rate 0.5 is below the floor 0.8"
    assert peer_floor.unmet(req.requires, "none", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == "no counting end_to_end run with route_arm=none"
    two = {"a@route_arm=x": result("a@route_arm=x", 1, 2), "b@route_arm=x": result("b@route_arm=x", 9, 10)}
    assert peer_floor.unmet(req.requires, "x", {"end_to_end": two}, lead_requirement.PEER_ALPHA, PEER_READING) == ""     # b has more cases, so a's 0.5 is not pooled in
    assert peer_floor.unmet(req.requires, "x", {"end_to_end": {}}, lead_requirement.PEER_ALPHA, PEER_READING) == ""      # no run yet by any arm: skipped


def test_decide_blocks_a_child_arm_whose_parent_run_is_missing_or_below_the_floor():
    stages = stage("requires=end_to_end@route_arm:0.8")
    rows = [result("good", 9, 10, cost="5"), result("bad", 9, 10, cost="1")]
    standing = stage_standings.standings(stages, {r["impl"]: [r] for r in rows}, TODAY, fresh)
    parent = {n: [result(n, p, 10)] for n, p in (("q@route_arm=good", 9), ("q@route_arm=bad", 5))}
    other = stage_standings.standings(stages, parent, TODAY, fresh)
    found = stage_standings.decide(stages, standing, None, "", None, {"end_to_end": other})
    assert found.winner == "good" and any("bad is not selectable" in n and "below the floor" in n for n in found.notes)


# requires=<component>:peer: held to the best arm of the component, never to a target nobody has reached

def test_peer_is_read_and_a_floor_that_is_neither_a_number_nor_peer_is_wrong():
    assert stage("requires=end_to_end:peer:2")[0].requirement.requires == (("end_to_end", "peer", 2),)
    assert stage("requires=end_to_end@route_arm:peer")[0].requirement.requires == (("end_to_end@route_arm", "peer", 1),)
    assert any("requires `e:best`" in e for e in cascade_stages.parse("whole [sample=full | requires=e:best]")[1])


def test_an_arm_not_significantly_lower_than_the_best_is_selectable():
    req = stage("requires=end_to_end:peer")[0].requirement
    run = {"a": result("a", 9, 10), "b": result("b", 7, 10), "c": result("c", 10, 10)}   # 7/10 vs 10/10: Fisher p = 0.2105
    assert peer_floor.unmet(req.requires, "a", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == ""
    assert peer_floor.unmet(req.requires, "b", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == ""
    assert peer_floor.unmet(req.requires, "c", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == ""


def test_an_arm_significantly_lower_than_the_best_is_blocked_with_both_rates_and_p():
    req = stage("requires=end_to_end:peer")[0].requirement
    run = {"examples_classifier": result("examples_classifier", 90, 100), "weak": result("weak", 62, 100)}
    why = peer_floor.unmet(req.requires, "weak", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING)
    assert why.startswith("end_to_end pass rate 0.62 is significantly below examples_classifier's 0.90 (Fisher p=")
    assert peer_floor.unmet(req.requires, "examples_classifier", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == ""
    assert peer_floor.unmet(req.requires, "missing", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == "no counting end_to_end result"


def test_peer_with_a_variant_key_compares_the_arms_of_that_key():
    req = stage("requires=end_to_end@route_arm:peer")[0].requirement
    run = {"q@route_arm=good": result("q@route_arm=good", 90, 100), "q@route_arm=bad": result("q@route_arm=bad", 50, 100), "q": result("q", 100, 100)}
    assert peer_floor.unmet(req.requires, "good", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == ""
    assert "end_to_end pass rate 0.50 is significantly below good's 0.90" in peer_floor.unmet(req.requires, "bad", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING)
    assert peer_floor.unmet(req.requires, "none", {"end_to_end": run}, lead_requirement.PEER_ALPHA, PEER_READING) == "no counting end_to_end run with route_arm=none"


def test_the_stage_alpha_is_used_when_declared():
    run = {"a": result("a", 9, 10), "b": result("b", 3, 10)}   # Fisher p = 0.0198
    default = stage("requires=end_to_end:peer")[0].requirement
    strict = stage("lead=significant:0.01 | requires=end_to_end:peer")[0].requirement
    assert default.alpha == 0.05 and strict.alpha == 0.01
    assert "significantly below a's 0.90" in peer_floor.unmet(default.requires, "b", {"end_to_end": run}, default.alpha, PEER_READING)
    assert peer_floor.unmet(strict.requires, "b", {"end_to_end": run}, strict.alpha, PEER_READING) == ""


def test_a_single_arm_meets_peer():
    req = stage("requires=end_to_end:peer")[0].requirement
    assert peer_floor.unmet(req.requires, "a", {"end_to_end": {"a": result("a", 1, 10)}}, lead_requirement.PEER_ALPHA, PEER_READING) == ""


def test_decide_keeps_a_child_arm_the_parent_did_not_do_measurably_worse_for_and_blocks_one_it_did():
    stages = stage("requires=end_to_end@route_arm:peer")
    rows = [result("good", 9, 10, cost="5"), result("near", 8, 10, cost="1"), result("bad", 10, 10, cost="1")]
    standing = stage_standings.standings(stages, {r["impl"]: [r] for r in rows}, TODAY, fresh)
    parent = {f"q@route_arm={n}": [result(f"q@route_arm={n}", p, 100)] for n, p in (("good", 90), ("near", 85), ("bad", 50))}
    other = stage_standings.standings(stages, parent, TODAY, fresh)
    found = stage_standings.decide(stages, standing, None, "", None, {"end_to_end": other})
    assert found.winner == "good" and any("bad is not selectable" in n and "significantly below" in n for n in found.notes)
    assert not any("near is not selectable" in n for n in found.notes)


# the parent result is taken as the leaders' result; a missing one is named and never a pass

def test_parent_results_name_the_row_taken_and_the_missing_row_of_an_arm_without_one():
    req = stage("requires=end_to_end@route_arm:peer")[0].requirement
    run = {f"q@route_arm={n}": result(f"q@route_arm={n}", p, 100) for n, p in (("good", 90), ("near", 85))}
    got = peer_floor.parent_results(req.requires, "good", {"end_to_end": run}, PEER_READING)
    assert [(g.row, g.counts, g.missing) for g in got] == [("q@route_arm=good", (90, 100), False)] and got[0].text() == "90/100 on end_to_end (q@route_arm=good)"
    gone = peer_floor.parent_results(req.requires, "none", {"end_to_end": run}, PEER_READING)[0]
    assert gone.missing and gone.counts is None and "no counting end_to_end run with route_arm=none" in gone.text() and "not confirmed" in gone.text()
    assert peer_floor.parent_results(req.requires, "none", {}, PEER_READING)[0].missing


def test_decide_reports_each_leaders_parent_result_and_names_a_missing_one_even_when_the_requirement_is_skipped():
    stages = stage("requires=end_to_end@route_arm:peer")
    rows = [result("good", 9, 10, cost="5"), result("fresh", 8, 10, cost="1")]
    standing = stage_standings.standings(stages, {r["impl"]: [r] for r in rows}, TODAY, fresh)
    parent = {"q@route_arm=good": [result("q@route_arm=good", 90, 100)]}
    other = stage_standings.standings(stages, parent, TODAY, fresh)
    found = stage_standings.decide(stages, standing, None, "", None, {"end_to_end": other})
    assert any("fresh is not selectable" in n and "no counting end_to_end run with route_arm=fresh" in n for n in found.notes)
    assert found.winner == "good" and found.parent_results == {"good": ["90/100 on end_to_end (q@route_arm=good)"]}
    alone = stage_standings.decide(stages, standing, None, "", None, {"end_to_end": {}})   # no parent run by any arm: skipped, but the leaders' missing result is named
    assert alone.winner == "good" and all("parent result is missing" in t for texts in alone.parent_results.values() for t in texts)
    assert any(n.startswith("good: no counting end_to_end run with route_arm=good") for n in alone.notes)


def test_the_outcomes_of_repeated_runs_are_read_from_the_log_of_runs_and_only_when_it_holds_exactly_those_runs(tmp_path):
    from esoi.optimization.when_metrics_are_run import run_log
    from esoi.structure.intent_registry.config import Config
    cfg = Config(root=tmp_path)
    for number, passed in enumerate(([1, 1, 0], [1, 0, 0], [1, 1, 0])):
        log = run_log.RunLog(cfg.root / cfg.runs_log, dict(component="c", impl="a", cases_sha="x", git_sha="s1", sample="", recorded="yes"), f"r{number}")
        for i, ok in enumerate(passed):
            log.case(dict(id=f"k{i}", ok=bool(ok)), reused=number == 2)      # the third run only replays the first
        log.end("done")
    history = {"a": [result("a", 2, 3), result("a", 1, 3), dict(result("a", 2, 3), details="reused 3 case(s) already run for this implementation version")]}
    pool = stage_standings.pooled_history(history, fresh, cfg)["a"][-1]
    assert (pool["runs"], pool["passed_total"]) == ("2", "3") and rival_decisions.case_runs(None, pool) == {"k0": "11", "k1": "10", "k2": "00"}
    other = {k: v for k, v in pool.items() if k != "case_runs"}
    assert "case_runs" not in stage_standings.with_case_runs(cfg, "c", dict(other, passed_total="4"))


def test_cases_that_grew_between_two_looks_are_said_beside_the_chance():
    from esoi.optimization.leaderboard import rival_decisions
    row = lambda impl, passed, cases, sha: {"component": "c", "impl": impl, "passed": str(passed), "cases": str(cases), "cases_sha": sha, "git_sha": "g"}      # noqa: E731
    history = {"a": [row("a", 5, 10, "one"), row("a", 9, 20, "two")], "b": [row("b", 6, 10, "one"), row("b", 15, 20, "two")]}
    said = lambda found: rival_decisions.decisions({impl: rows[-1] for impl, rows in found.items()}, "a", history=found)[0].text      # noqa: E731
    assert "the cases grew since" in said(history) and "the cases grew since" not in said({impl: rows[1:] for impl, rows in history.items()})


def pool(impl, outcomes_of_cases):
    """A pool of repeated runs from the outcomes of each case, oldest first."""
    runs, listed = len(outcomes_of_cases[0]), "".join(outcomes_of_cases)
    return dict(result(impl, listed.count("1"), len(outcomes_of_cases), runs=runs), passed=str(sum(o[-1] == "1" for o in outcomes_of_cases)),
                case_runs=json.dumps({f"k{i}": o for i, o in enumerate(outcomes_of_cases)}))


def test_runs_added_between_two_looks_are_said_beside_the_chance_like_cases_that_grew():
    said = lambda a, b: rival_decisions.decisions({"a": a, "b": b}, "a")[0].text      # noqa: E731
    once, twice = pool("a", ["1", "0", "0"]), pool("b", ["11", "01", "01"])
    assert "runs were added since" in said(once, twice) and "misled more often than p says" in said(once, twice)
    assert "runs were added" not in said(once, pool("b", ["1", "1", "1"]))


def test_a_p_of_fewer_runs_than_the_scores_count_says_for_which_way_it_speaks():
    a, b = pool("a", ["1"] * 10 + ["0"] * 10), pool("b", ["11111"] * 2 + ["10101"] * 2 + ["00001"] * 16)      # 10/20, and 4, 2, 4, 2 and 20
    found = rival_decisions.decisions({"a": a, "b": b}, "a")[0]
    assert found.outcome == "incumbent" and not found.significant and found.p < 0.01
    assert "p compares only the newest run of each, in which b did better, and the scores count every run" in found.text
    assert "p compares only" not in rival_decisions.decisions({"a": pool("a", ["11", "10"]), "b": pool("b", ["01", "00"])}, "a")[0].text
