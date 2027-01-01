"""Claims on held-out cases, two-sided tests, alpha shared across looks, and promotion that never rewrites a metric command."""
import math
import random

import pytest

from esoi.optimization.leaderboard import arm_selection, rival_decisions, switching_policy, verdict_labels
from esoi.optimization.leaderboard import stats
from esoi.structure.intent_registry import tables
from esoi.structure.intent_registry.config import ConfigError
from test_cascade import set_cascade


def row(impl, outcomes, sample="", sha="x"):
    return dict(date="d", component="c", impl=impl, passed=str(sum(outcomes)), cases=str(len(outcomes)), cost_usd="0", cases_sha=sha,
                sample=sample, model_calls="0", tokens_in="0", tokens_out="0", heldout="0/0")


def log(impl, outcomes, sample="", sha="x"):
    return [{"component": "c", "impl": impl, "cases_sha": sha, "sample": sample, "case_id": f"k{i}", "ok": "1" if ok else "0", "score": ""}
            for i, ok in enumerate(outcomes)]


def test_two_sided_fisher_is_twice_the_one_sided_tail_when_symmetric():
    assert stats.fisher_exact_two_sided(8, 10, 2, 10) == pytest.approx(2 * stats.fisher_exact_greater(8, 10, 2, 10))
    assert stats.fisher_exact_two_sided(5, 10, 5, 10) == 1.0


def test_the_split_is_stable():
    ids = [f"k{i}" for i in range(500)]
    selection, held = stats.split_cases(ids, 0.3)
    assert sorted(selection + held) == sorted(ids) and 110 < len(held) < 190
    again = stats.split_cases(ids + ["new"], 0.3)[1]
    assert [c for c in again if c != "new"] == held   # adding cases never moves an old case
    assert stats.split_cases(ids, 0.0)[1] == []


def test_the_alpha_spent_over_any_number_of_looks_never_exceeds_alpha():
    shares = [stats.spending_alpha(0.05, k) for k in range(1, 20001)]
    assert sum(shares) < 0.05 and sum(shares) == pytest.approx(0.05, rel=1e-3)   # the shares of every look to come sum to alpha
    assert shares == sorted(shares, reverse=True) and stats.spending_alpha(0.05, 0) == shares[0]
    assert shares[0] == pytest.approx(0.05 * 6 / math.pi ** 2)


def false_stop_rate(alpha_of_look, trials=2000, looks=60, per_look=4, seed=20261216):
    """Share of runs of a fair coin (two arms that truly tie: each disagreement goes either way with probability one half) that
    are ever declared different when the pair is tested at every look, 4 more disagreements arriving between looks."""
    pick = random.Random(seed)
    stopped = 0
    for _ in range(trials):
        ahead = behind = 0
        for k in range(1, looks + 1):
            wins = sum(pick.random() < 0.5 for _ in range(per_look))
            ahead, behind = ahead + wins, behind + per_look - wins
            if stats.mcnemar_exact(ahead, behind) < alpha_of_look(k):
                stopped += 1
                break
    return stopped / trials


def test_under_the_null_the_false_stop_rate_over_many_looks_stays_at_or_below_alpha():
    assert false_stop_rate(lambda k: stats.spending_alpha(0.05, k)) <= 0.05
    assert false_stop_rate(lambda k: 0.05) > 0.05   # the same looks at the unshared alpha stop falsely far more often, so the simulation can fail


def concentrated(fraction):
    """60 cases where arm b alone passes 10 cases of the selection part and 1 of the held-out part; arm a passes nothing b misses."""
    ids = [f"k{i}" for i in range(60)]
    selection, held = stats.split_cases(ids, fraction)
    wins = set(selection[:10]) | set(held[:1])
    a = [False] * 60
    b = [f"k{i}" in wins for i in range(60)]
    return a, b


def test_in_sample_significant_but_held_out_is_not():
    a, b = concentrated(0.3)
    data = {"a": row("a", a), "b": row("b", b)}
    every = log("a", a) + log("b", b)
    whole = rival_decisions.decisions(data, "a", per_case=every)[0]
    assert whole.significant and whole.p < 0.05                      # in sample the lead looks real
    held = rival_decisions.decisions(data, "a", per_case=every, policy=switching_policy.Policy(holdout=0.3))[0]
    assert not held.significant and held.p > 0.05 and held.outcome == "rival"
    assert "but not by enough to expect the same on other cases" in held.text and "1 of " in held.text   # one case of the held-out part disagrees
    assert held.other["part"] == "heldout" and int(held.other["cases"]) < 30


def scored(impl, scores, oks):
    rows = [dict(r, score=str(s)) for r, s in zip(log(impl, oks), scores)]
    return dict(row(impl, oks), balanced=f"{sum(scores) / len(scores):.4f}"), rows


def test_the_held_out_part_is_judged_by_the_score_that_decides_for_the_whole():
    (a, a_log), (b, b_log) = scored("a", [0.5] * 40, [True] * 30 + [False] * 10), scored("b", [0.9] * 40, [False] * 30 + [True] * 10)
    held = rival_decisions.decisions({"a": a, "b": b}, "a", per_case=a_log + b_log, policy=switching_policy.Policy(holdout=0.4))[0]
    assert held.switch and held.significant and f"0.9 against 0.5 on the {held.other['cases']} cases held out" in held.text and (held.own["balanced"], held.other["balanced"]) == ("0.5000", "0.9000")


@pytest.mark.parametrize("fraction, said", [(1e-9, "none is held out"), (1 - 1e-9, "every one is held out")])
def test_without_a_case_in_each_part_there_is_no_verdict_and_a_sentence_says_why(fraction, said):
    a, b = [False] * 8, [True] * 8
    found = rival_decisions.decisions({"a": row("a", a), "b": row("b", b)}, "a", per_case=log("a", a) + log("b", b), policy=switching_policy.Policy(holdout=fraction))
    assert verdict_labels.outcome_label(found)[0] == "UNMEASURED" and said in found[0].text and not found[0].switch
    untold = rival_decisions.decisions({"a": row("a", a), "b": row("b", b)}, "a", policy=switching_policy.Policy(holdout=0.3))[0]
    assert untold.basis == rival_decisions.NO_VERDICT and "isn't kept for both" in untold.text


def test_a_lead_that_the_held_out_cases_do_not_confirm_changes_nothing():
    selection, held = stats.split_cases([f"k{i}" for i in range(60)], 0.3)
    a, b = [f"k{i}" in held for i in range(60)], [f"k{i}" in selection for i in range(60)]
    found = rival_decisions.decisions({"a": row("a", a), "b": row("b", b)}, "a", per_case=log("a", a) + log("b", b), policy=switching_policy.Policy(holdout=0.3))[0]
    assert (found.outcome, found.switch) == ("tie", False) and "on the cases that choose b is ahead of a" in found.text and "do not confirm it" in found.text


def test_the_claim_is_two_sided_and_holm_adjusted():
    a = [False] * 40
    b = [True] * 5 + [False] * 35
    found = rival_decisions.decisions({"a": row("a", a), "b": row("b", b)}, "a", per_case=log("a", a) + log("b", b))[0]
    assert found.p == pytest.approx(2 / 32) and not found.significant   # one-sided it would be 1/32 and pass


def test_a_claim_at_a_later_look_spends_that_looks_share_of_alpha():
    a = [False] * 40
    b = [True] * 7 + [False] * 33                                       # two-sided p = 2/128 = 0.0156
    history = {"a": [row("a", a[:3], "sample:3"), row("a", a[:10], "sample:10"), row("a", a)],
               "b": [row("b", b[:3], "sample:3"), row("b", b[:10], "sample:10"), row("b", b)]}
    every = log("a", a) + log("b", b)
    alone = rival_decisions.decisions({"a": history["a"][-1], "b": history["b"][-1]}, "a", per_case=every)[0]
    assert alone.significant
    looked = rival_decisions.decisions({"a": history["a"][-1], "b": history["b"][-1]}, "a", history=history, per_case=every)[0]
    assert not looked.significant and "look 3, alpha 0.00338" in looked.text


def test_holdout_is_read_from_the_selection_table_and_is_not_a_solution_choice(cfg):
    import dataclasses
    held = dataclasses.replace(cfg, selection={"holdout": 0.3})
    assert switching_policy.holdout_fraction(held) == 0.3 and held.selection_choices == {}
    assert switching_policy.holdout_fraction(cfg) == 0.0
    for wrong in (20, -0.1, 1, "0.2", None):
        with pytest.raises(ConfigError, match="holdout is"):
            dataclasses.replace(cfg, selection={"holdout": wrong})


def test_promotion_changes_selected_and_never_the_metric_command(cfg):
    from esoi.optimization.promote_the_winner import promote
    from esoi.structure.intent_registry import registry
    set_cascade(cfg, "whole [sample=full | real=no]")
    metrics_before = (cfg.structure / "metrics.csv").read_bytes()
    results, header = tables.read_csv(cfg.results_path), tables.read_header(cfg.results_path)
    for r in results:
        r.update(cases="40", passed="40", dev="40/40") if r["impl"] == "shout" else r.update(cases="40", passed="20", dev="20/40")
    tables.write_csv(cfg.results_path, header, results)
    loaded = registry.load(cfg)
    [proposal] = promote.propose(cfg, loaded, stale=lambda c, comp, row, strict: "")
    assert proposal.winner == "shout" and not any(edit.startswith("metrics.csv") for edit in proposal.edits)
    promote.apply(cfg, loaded, proposal)
    assert (cfg.structure / "metrics.csv").read_bytes() == metrics_before
    again = registry.load(cfg)
    solution = next(s for s in again.solutions if s["solution_id"] == proposal.solution_id)
    assert arm_selection.selected_arm(cfg, solution, "", again)[1] == "shout"


def test_newcombe_difference_matches_the_published_example_and_widens_with_little_data():
    low, high = stats.newcombe_difference(56, 70, 48, 80)   # Newcombe 1998, table II, method 10: 0.0524 to 0.3339
    assert (round(low, 4), round(high, 4)) == (0.0524, 0.3339)
    assert stats.newcombe_difference(5, 10, 5, 10)[0] < 0 < stats.newcombe_difference(5, 10, 5, 10)[1]
    assert stats.newcombe_difference(0, 0, 3, 4) == (-1.0, 1.0)
    assert stats.CONFIDENCE == pytest.approx(0.95)


def whole_run(held, rest, cases=None):
    """A results row of a run with ``held`` (passed, cases) held-out and ``rest`` (passed, cases) development cases."""
    return dict(cases=str(held[1] + rest[1]), passed=str(held[0] + rest[0]), heldout=f"{held[0]}/{held[1]}", dev=f"{rest[0]}/{rest[1]}")


def test_the_held_out_part_is_lower_only_when_the_interval_of_the_difference_is_below_zero():
    from esoi.optimization.leaderboard import board_report, held_out_parts
    lower = held_out_parts.held_out_gap(whole_run((3, 20), (70, 80)))
    assert lower.lower_than_chance and lower.high < 0 and lower.difference == pytest.approx(0.15 - 0.875)
    assert "lower than development by more than chance" in lower.text() and "95% interval" in lower.text()
    small = held_out_parts.held_out_gap(whole_run((2, 3), (70, 80)))   # two of three is below 70 of 80, but three cases cannot show it
    assert small.difference < -0.2 and not small.lower_than_chance and "no difference larger than chance" in small.text()
    higher = held_out_parts.held_out_gap(whole_run((20, 20), (40, 80)))
    assert higher.higher_than_chance and not higher.lower_than_chance
    assert held_out_parts.held_out_gap(whole_run((0, 0), (5, 10))) is None and held_out_parts.held_out_gap({"cases": "5", "passed": "5"}) is None
    lines = board_report.format_rows({"a": dict(whole_run((3, 20), (70, 80)), impl="a", cost_usd="0", date="d")}, "a")
    assert any(line.strip().startswith("HELD-OUT LOWER") for line in lines)


def test_the_kappa_interval_is_a_bootstrap_at_the_one_shared_confidence_with_a_fixed_seed():
    from types import SimpleNamespace
    from esoi.optimization.leaderboard.second_reading.agreement import bootstrap_interval, weighted_kappa
    scale = SimpleNamespace(levels=[(0.0, "none"), (0.5, "some"), (1.0, "all")])
    given = [0.0] * 5 + [0.5] * 5 + [1.0] * 5 + [0.5, 1.0, 0.0, 0.5, 1.0]
    pairs = list(zip(given, [0.0] * 5 + [0.5] * 5 + [1.0] * 5 + [0.0, 1.0, 0.5, 0.5, 0.5]))
    assert bootstrap_interval(pairs, scale) == bootstrap_interval(pairs, scale, confidence=stats.CONFIDENCE)   # one named constant, no number of its own
    low, high = bootstrap_interval(pairs, scale)
    narrow = bootstrap_interval(pairs, scale, confidence=0.90)
    assert low <= narrow[0] and narrow[1] <= high and (low, high) != narrow   # 95 percent is wider than the 90 percent it replaces
    assert low <= weighted_kappa(pairs, scale) <= high and bootstrap_interval(pairs[:1], scale) is None
