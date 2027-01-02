"""How each rival stands against the selected arm, by a two-sided exact test or, where no test is possible, a labelled best guess.

The rule is pragmatic and statistical. The authoritative metric is the pass rate, or the balanced score when the component sets
``[balance.<component>]``. By default the arm with the highest result on it at the latest comparable stage wins, significant or
not; the verdict states whether the lead is significant (McNemar for pass or fail per case, an exact sign-flip test on paired balanced
scores, Holm-adjusted across the rivals at ``alpha`` 0.05 spent by the look the claim is, ``stats.spending_alpha``) or that it may be chance.
The case is the unit of evidence: repeated runs of a case are aggregated within it and never add to the number of cases. Without per-case
rows, aggregate pass counts on the same cases and sample get Fisher's exact two-sided test, and the verdict says it is unpaired. ``pair_tests`` is the one
procedure, which the lead a cascade stage requires (``lead_requirement``) uses too. With
``[selection] holdout = F`` the leader is chosen on the selection part, every claim is computed on the held-out part alone, and a switch takes a lead on both.
Exactly equal estimates keep the selected arm. A project (``[switching]``) or a solution (``[switching.<solution id>]``) may opt
into a stricter policy (``esoi.optimization.leaderboard.switching_policy``)."""
from __future__ import annotations

import functools
import math
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.optimization.leaderboard import gate_cases, stats
from esoi.optimization.leaderboard.arm_kinds import is_ablation
from esoi.optimization.leaderboard.case_identity import cases_key, comparable_with, largest_run, scorers_differ, unverified
from esoi.optimization.leaderboard.held_out_parts import blended_from, case_numbers, case_runs, case_weights, is_blend, mean_over, part_of, part_row, shares_of, whole_row
from esoi.optimization.leaderboard.ranking import estimate, pass_rate, rank, uses_balanced
from esoi.optimization.leaderboard.results_log import OUTDATED, Row, Rows, counting, is_partial, keeps_earlier_passes
from esoi.optimization.leaderboard.rival_pairing import history_of, looks_between, rival_pairs
from esoi.optimization.leaderboard.switching_policy import ALPHA, Policy
from esoi.terminal_text import amount


NOT_ENOUGH = "but not by enough to expect the same on other cases"      # said of every lead that no test shows: what is open is whether these cases are like the ones to come, also where the same case gives the same result each time
NOT_TESTED = "and whether that holds on other cases is not tested"      # said of a lead where no test could be made, which says nothing about how large it is


def fresh_too(row: Row) -> str:
    """What the command needs as well where passes of earlier versions stand in a result: without it they would be kept again."""
    return ' --fresh --force "repeat-settled-cases: to compare it"' if keeps_earlier_passes(row) else ""


def untold(row: Row) -> str:
    """What is missing where a result can't be judged because a time or a cost it counts isn't known, with the command that measures it. Blank for any other."""
    return f"of {row['impl']}, {row['not_known']}. Next: `esoi run {row['component']} --impl {row['impl']} --record{fresh_too(row)}`" if row.get("not_known") else ""


def best_guess(rows: Rows, eval_dir: Optional[Path] = None) -> Tuple[Optional[str], str]:
    """``(arm, why)``: the arm with the best point estimate among arms scored on the same cases as the largest run, labelled a best
    guess; ``verdict_labels.among_the_measured`` tests its lead. Exactly equal leaders are a tie: ``(None, why)``, and nothing is selected."""
    live = {i: r for i, r in rows.items() if not is_partial(r) and not is_ablation(r, eval_dir)}
    if not live:
        return None, "no arm has a result"
    ranked = rank(comparable_with(live, largest_run(live)))
    if ranked[-1].get("not_known"):
        return None, untold(ranked[-1])
    top = [r for r in ranked if estimate(r) == estimate(ranked[0])]
    shown = ", ".join(f"{r['impl']} {pass_rate(r):.3g}" for r in ranked)
    if len(top) > 1:
        return None, f"best guess: a tie on the point estimate ({shown}); nothing is selected"
    return ranked[0]["impl"], f"best guess on the point estimate ({shown})" + ("" if len(ranked) > 1 else "; no other result to compare it with")


@dataclass
class Decision:
    """How one rival stands against the selected arm. ``outcome``: ``rival`` (higher on the metric), ``incumbent`` (the selected
    arm is higher) or ``tie`` (exactly equal, or the policy requires significance and there is none; the selected arm stays).
    ``basis`` is ``significance`` (a two-sided exact test on shared cases was possible) or ``best guess`` (point estimates only).
    ``significant`` says whether the test passed. ``switch`` says whether a ``rival`` outcome replaces the selected arm."""
    rival: str
    outcome: str
    basis: str
    text: str
    own: Row
    other: Row
    p: Optional[float] = None          # Holm-adjusted two-sided p of the pair
    disagree: int = 0                  # cases where the two differ
    shared: int = 0
    switch: bool = False
    significant: bool = False          # the lead (or deficit) passed the two-sided test at the policy's alpha
    p_incumbent: Optional[float] = None   # the same two-sided p, read from the selected arm's side
    barred: str = ""                  # why the rival may not be adopted whatever its result: a gate case failed, or was not run
    chosen_on: Tuple[Row, ...] = ()    # with a holdout, the selected arm's and the rival's result on the cases that choose; ``own`` and ``other`` then hold the held-out ones
    choosing: List[Row] = field(default_factory=list, repr=False, compare=False)   # every result of the rival the choice may rest on: where several rivals are ahead, they are compared with each other on these

    @property
    def how_sure(self) -> str:
        """What is said of a lead that isn't shown: that the test didn't show it, or that there was none."""
        return NOT_TESTED if self.basis == "best guess" else NOT_ENOUGH

    @property
    def unsure(self) -> bool:
        """Whether the rival is ahead by no more than chance may explain. Such a lead is told and can be adopted, and is never an error. A selected arm that failed a gate case is to be replaced whatever the lead."""
        return self.outcome == "rival" and self.switch and not self.significant and not gate_cases.why_failed(self.own)

    @property
    def rule(self) -> str:
        if self.basis != "significance":
            return "best guess"
        return "two-sided exact Fisher test" if "Fisher" in self.text else "two-sided paired test"


def same_cases(a: Optional[Dict[str, Any]], b: Optional[Dict[str, Any]]) -> bool:
    """Whether both runs have per-case figures and over the same cases."""
    return bool(a) and b is not None and a.keys() == b.keys()


SCORE_UNITS = 10 ** 6      # a case's score is kept with six decimals, and compared in whole numbers


def case_leads(per_case: Optional[List[Row]], own: Row, rival: Row) -> Optional[Tuple[Dict[str, int], str]]:
    """``({case id: by how much the rival did better, below 0 where the selected arm did}, test name)`` in whole numbers from the per-case outcomes of these two
    results, or ``None``. Pass or fail per case is McNemar's exact test; a balanced-score metric compares the scores of each case. Repeated runs of a case are one case: its pass rates over the same
    number of runs of each arm (the newest ones, since one run against several would favour an arm by the number of its runs) are compared, and each case counts once however often it was run.
    Where the results build on other repositories, each case weighs as much as in the score."""
    if not same_parts(own, rival):
        return None
    if uses_balanced(own, rival):
        a, b = case_numbers(per_case, own), case_numbers(per_case, rival)
        if not same_cases(a, b):
            return None
        most = 1 if newest_only(per_case, own, rival) else max(runs_of(own), runs_of(rival))
        return at_their_weight(own, {c: round(b[c] * SCORE_UNITS) - round(a[c] * SCORE_UNITS) for c in a}), ("exact sign-flip test on the scores of each case" if most < 2 else f"exact sign-flip test on the mean score of each case over {most} runs") + AT_ITS_SHARE * is_blend(own)
    a, b = case_runs(per_case, own), case_runs(per_case, rival)
    if not same_cases(a, b):
        return None
    runs = {case: min(len(a[case]), len(b[case])) for case in a}
    whole = math.lcm(*filter(None, runs.values()))
    leads = {case: (b[case][-n:].count("1") - a[case][-n:].count("1")) * whole // n if n else 0 for case, n in runs.items()}
    test = f"exact sign-flip test on each case's pass rate over {max(runs.values())} runs" if whole > 1 else "exact sign-flip test on pass or fail of each case" if is_blend(own) else "exact McNemar test"
    return at_their_weight(own, leads), test + AT_ITS_SHARE * is_blend(own)


AT_ITS_SHARE = ", each repository's cases at its share"


def same_parts(own: Row, rival: Row) -> bool:
    """Whether both results build on the same cases of other repositories at the same shares, or both on none."""
    return is_blend(own) == is_blend(rival) and (not is_blend(own) or (blended_from(own) == blended_from(rival) and shares_of(own) == shares_of(rival)))


def at_their_weight(row: Row, leads: Dict[str, int]) -> Dict[str, int]:
    """The leads on each case, in whole numbers, each as heavy as its case is in the score: in a result that builds on other repositories the cases of a part carry its share together."""
    weights = case_weights(row, leads) if is_blend(row) else {}
    whole = math.lcm(*(w.denominator for w in weights.values()))
    return {c: lead * int(weights[c] * whole) for c, lead in leads.items()} if weights else leads


def newest_only(per_case: Optional[List[Row]], own: Row, rival: Row) -> int:
    """Of how many of the newest runs of each case the test speaks, where the scores beside it count more runs than that; 0 where both speak of the same ones."""
    if uses_balanced(own, rival):
        return int(any(runs_of(row) > 1 and abs(mean_over(row, case_numbers(per_case, row) or {}) - pass_rate(row)) > 0.0006 for row in (own, rival)))
    mine, theirs = case_runs(per_case, own) or {}, case_runs(per_case, rival) or {}
    used = {case: min(len(mine[case]), len(theirs[case])) for case in mine if case in theirs}
    return max(used.values(), default=0) if any(n < max(runs_of(own), runs_of(rival)) for n in used.values()) else 0


NAMED_CASES = 6   # how many cases a line names before it counts the rest


def where_they_differ(per_case: Optional[List[Row]], own: Row, rival: Row, kept_in: str) -> str:
    """The cases on which one of the two did better, by id, a few of each; blank when they never differ or the outcomes are not kept."""
    leads = (case_leads(per_case, own, rival) or ({}, ""))[0]
    said = []
    for row, sign in ((own, -1), (rival, 1)):
        cases = [c for c, lead in leads.items() if lead * sign > 0]
        if cases:
            said.append(f"{row['impl']} did better on {', '.join(cases[:NAMED_CASES])}" + (f" and {len(cases) - NAMED_CASES} more" if len(cases) > NAMED_CASES else ""))
    return "; ".join(said) + (f" (all of them are in {kept_in})" if " more" in "".join(said) else "") if said else ""


def scores_unused(per_case: Optional[List[Row]], own: Row, rival: Row) -> str:
    """What is said beside a test of pass or fail when the cases have graded scores that differ, and nobody said that those decide; blank otherwise."""
    a, b = (None, None) if has_balanced(own, rival) else (case_numbers(per_case, own), case_numbers(per_case, rival))
    differ = sum(abs(a[c] - b[c]) > 1e-9 for c in a) if same_cases(a, b) else 0
    if not differ:
        return ""
    return (f"; their scores differ on {differ} of {len(a)} cases, and only pass or fail decides: to decide by the scores, set `weights = {{ accuracy = 1 }}` under "
            f"[balance.{own['component']}] in esoi.toml and record both again")


def has_balanced(own: Row, rival: Row) -> bool:
    """Whether either row carries a balanced score."""
    return bool(str(own.get("balanced") or rival.get("balanced") or "").strip())


def runs_of(row: Row) -> int:
    """How many runs a result pools (1 for a single run)."""
    return max(int(float(row.get("runs") or 1)), 1)


def pass_counts(row: Row) -> Tuple[int, int]:
    """``(passed, cases)`` of a result, each case counted once: a pool of repeated runs (``stage_standings.pooled_row``) has the mean passes of a run, since
    running the same cases again adds no case."""
    if runs_of(row) > 1:
        return round(int(float(row["passed_total"])) / runs_of(row)), round(int(float(row["cases_total"])) / runs_of(row))
    return int(float(row["passed"])), int(float(row["cases"]))


def interval_label(row: Row) -> str:
    """`` (95% 0.38 to 0.96)``: the Wilson interval of the pass rate, each case counted once, or blank when the row has no usable counts."""
    try:
        return "" if is_blend(row) else f" (95% {stats.interval_shown(*pass_counts(row))})"      # of a blend nobody passed so many cases
    except (KeyError, ValueError):
        return ""


def figures_of(first: Row, second: Row) -> str:
    """Both results on the metric, the higher one first, so a lead never reads as a loss."""
    high, low = sorted((pass_rate(first), pass_rate(second)), reverse=True)
    return f"{high:.3g} against {low:.3g}" + f" on the {amount(int(float(first['cases'])), 'case')} held out" * (part_of(first) == "heldout")


@dataclass(frozen=True)
class PairTest:
    """The exact test of one pair of results on the same cases: the one procedure behind every significance claim (``pair_tests``)."""
    p: float             # two-sided and Holm-adjusted across the pairs asked about together
    alpha: float         # the share of the significance level this look may spend (``stats.spending_alpha``)
    toward: int          # 1 when the cases favour the rival, -1 the selected arm, 0 neither
    differ: int          # cases where the two differ (0 when the test is unpaired)
    shared: int
    test: str
    counted: str
    paired: bool
    unused: str = ""     # graded scores that differ and decide nothing (``scores_unused``)
    once: Optional[int] = None      # ``toward`` when each group of cases that belong together counts once; None where no cases do

    def shows(self, toward: int) -> bool:
        """Whether the test shows the rival (1) or the selected arm (-1) better: the cases must favour that arm, not only differ."""
        return self.p < self.alpha and self.toward == toward


def aggregate_counts(own: Row, rival: Row) -> Optional[Tuple[int, int, int, int]]:
    """``(rival passed, rival cases, selected passed, selected cases)`` when both rows are verified runs of the same cases and sample
    with pass counts and the metric is the pass rate: enough for an unpaired exact test when no per-case rows exist. A result that builds on other repositories has no such count."""
    if is_blend(own) or is_blend(rival) or unverified(own) or unverified(rival) or uses_balanced(own, rival) or has_balanced(own, rival):
        return None
    try:
        counts = (*pass_counts(rival), *pass_counts(own))
    except (KeyError, ValueError):
        return None
    return counts if counts[1] > 0 and counts[3] > 0 and 0 <= counts[0] <= counts[1] and 0 <= counts[2] <= counts[3] else None


def decisions(rows: Rows, selected: str, eval_dir: Optional[Path] = None, history: Optional[Dict[str, List[Row]]] = None,
              per_case: Optional[List[Row]] = None, policy: Optional[Policy] = None) -> List[Decision]:
    """One ``Decision`` per rival scored on the same cases as ``selected``, on the solution's authoritative metric.

    The test is two-sided and exact (the direction is read from the data, so it is not tested one-sided) and says whether a lead is significant: its Holm-adjusted p-value (across the rivals) is below
    ``policy.alpha`` (default 0.05). With per-case rows for both arms the test is paired (McNemar for pass or fail per case, a
    sign-flip test on the size of the differences of per-case balanced scores). With only aggregate pass counts on the same cases and sample it is Fisher's exact test on
    the 2 by 2 table of passed and failed cases. Otherwise (a balanced aggregate, a figure with no case count) the point estimates are
    compared and labelled a best guess. A higher rival replaces the selected arm by default, its text saying whether the lead is
    significant or may be chance; with ``policy.require_significance`` only a significant lead replaces it.
    Exactly equal estimates keep the selected arm."""
    policy = policy or Policy()
    pairs = rival_pairs(rows, selected, eval_dir, history)[0]
    parts = [policy.unread or split_pair(per_case, own, rival, policy.holdout) for own, rival in pairs]
    claims = [part[0] for part in parts if not isinstance(part, str)]
    tests = iter(zip(claims, pair_tests(claims, per_case, history, policy)))
    out: List[Decision] = []
    for (own, rival), part in zip(pairs, parts):
        if isinstance(part, str):
            decision = Decision(rival["impl"], "tie", NO_VERDICT, f"no verdict between {rival['impl']} and {selected}: {part}", own, rival)
        else:
            (own, rival), test = next(tests)
            decision = untested_decision(own, rival, selected, policy, why_no_test(per_case, own, rival)) if test is None else tested_decision(own, rival, selected, policy, test)
            decision.p_incumbent = None if test is None else test.p
            decision = both_parts(replace(decision, chosen_on=part[1]), selected)
        decision.choosing = [r for row in counting([r for r in history_of(rows, history).get(decision.rival, []) if not is_partial(r)]) if not row.get("not_known")
                             and (r := part_row(per_case, row, policy.holdout, False) if policy.holdout else row) is not None]
        out.append(decision if policy.unread else gates_first(decision, selected))
    return out


NO_VERDICT = "no verdict"


def split_pair(per_case: Optional[List[Row]], own: Row, rival: Row, holdout: float) -> "str | Tuple[Tuple[Row, ...], Tuple[Row, ...]]":
    """``(the results the claim is made on, those the choice is made on)`` of a pair: the held-out part of both and the other part with a holdout, else the pair and nothing. A sentence that says why where
    there is no such part, since a claim on other cases would not be the one the project asks for."""
    own, rival = whole_row(own), whole_row(rival)
    if missing := untold(own) or untold(rival):
        return missing
    if not holdout:
        return (own, rival), ()
    held, rest = [tuple(part_row(per_case, row, holdout, part) for row in (own, rival)) for part in (True, False)]
    asked = f"([selection] holdout = {holdout:g} in esoi.toml)"
    if None in held:
        return f"a lead is judged on the held-out cases {asked}, and what came of each case isn't kept for both. Next: `esoi run {own['component']} --impl NAME --record` for each"
    if "0" in (held[0]["cases"], rest[0]["cases"]):
        return f"of {amount(int(own['cases']), 'case')}, {'none' if held[0]['cases'] == '0' else 'every one'} is held out {asked}, so nothing is left to {'judge a lead on' if held[0]['cases'] == '0' else 'choose on'}. More cases, or no holdout, give a verdict"
    return held, rest


def both_parts(decision: Decision, selected: str) -> Decision:
    """With a holdout, the decision where the held-out cases favour the same one as the cases that choose, else that neither is shown to be ahead."""
    if not decision.chosen_on:
        return decision
    mine, theirs = map(estimate, decision.chosen_on)
    there, here = (theirs > mine) - (theirs < mine), (estimate(decision.other) > estimate(decision.own)) - (estimate(decision.other) < estimate(decision.own))
    if there == here:
        return decision
    first, second = (decision.rival, selected) if there > 0 else (selected, decision.rival)
    return replace(decision, outcome="tie", switch=False, significant=False, text=f"on the cases that choose {f'{first} is ahead of {second}' if there else f'{decision.rival} and {selected} are equal'} "
                   f"({figures_of(*decision.chosen_on)}), and the held-out cases do not confirm it, so {selected} stays: {decision.text}")


def replacing(found: List[Decision]) -> List[Decision]:
    """The rivals that are to replace the selected arm, best first: on the cases that choose, where a part is held out. The first of them did at least as well as each other one it was compared with on
    the way, on the most cases the two share (``side_by_side``): both can be ahead of the selected arm on a few cases, and far apart on all. One with a result that counts today comes before any without."""
    ahead = {d.rival: d for d in found if d.outcome == "rival" and d.switch}
    order = [ahead[row["impl"]] for row in rank({name: (d.chosen_on or (d.own, d.other))[1] for name, d in ahead.items()})]
    best = functools.reduce(lambda first, other: other if side_by_side(first, other) > 0 else first, [d for d in order if not d.other.get(OUTDATED)] or order) if order else None
    return sorted(order, key=lambda d: (d is not best, bool(d.other.get(OUTDATED))))


def side_by_side(first: Decision, other: Decision) -> float:
    """By how much one rival did better than another (``first``) on the most cases both were run on, or, where they share none, on the cases each was compared with the selected arm on."""
    shared = [(a, b) for a in first.choosing for b in other.choosing if a.get("cases_sha") == first.other.get("cases_sha") and cases_key(a) == cases_key(b) and not scorers_differ(a, b)]
    a, b = max(reversed(shared), key=lambda pair: int(float(pair[0].get("cases") or 0)), default=(first.other, other.other))
    return estimate(b) - estimate(a)


def as_good(found: List[Decision], winner: str) -> List[str]:
    """The other rivals that are to replace the selected arm as much as ``winner``: exactly as good as it, compared with each other."""
    ahead = replacing(found)
    best = next((d for d in ahead if d.rival == winner), None)
    return [d.rival for d in ahead if best is not None and d is not best and bool(d.other.get(OUTDATED)) == bool(best.other.get(OUTDATED)) and side_by_side(best, d) == 0]


def gates_first(decision: Decision, selected: str) -> Decision:
    """The decision once the gate cases are heard, which count before any result: a rival that failed one, or did not run them all, is never adopted, and one that passes them all replaces a
    selected arm that failed one, whichever has the higher result."""
    name, theirs, mine = decision.rival, gate_cases.why_unconfirmed(decision.other), gate_cases.why_failed(decision.own)
    if theirs:
        return replace(decision, switch=False, barred=theirs, text=f"{name} may not be adopted, whatever its result: {theirs}")
    if mine:
        return replace(decision, outcome="rival", switch=True, text=f"{selected} {mine}, and {name} failed none, so it is to be replaced")
    return decision


def pair_tests(pairs: List[Tuple[Row, Row]], per_case: Optional[List[Row]], history: Optional[Dict[str, List[Row]]], policy: Policy) -> List[Optional[PairTest]]:
    """The test of each ``(selected row, rival row)`` pair, or ``None`` where none is possible. This is the one decision procedure: the leaderboard's verdicts
    (``decisions``) and the lead a cascade stage requires (``lead_requirement``) both use it. Each p is two-sided and exact, paired by case where the
    outcomes of both arms are kept, Holm-adjusted across the pairs, and compared with the share of alpha the pair's look may spend."""
    found = [exact_test_of(per_case, own, rival, policy) for own, rival in pairs]
    adjusted = iter(stats.holm([t.p for t in found if t is not None]))
    tests = sum(t is not None for t in found)
    out: List[Optional[PairTest]] = []
    for (own, rival), test in zip(pairs, found):
        if test is None:
            out.append(None)
            continue
        looks = looks_between(history, own["impl"], rival["impl"], own.get("cases_sha", ""))
        alpha = stats.spending_alpha(policy.alpha, looks)
        p = next(adjusted)
        counted = test.counted + (f"; p={test.p:.3g} before the correction for {tests} rivals" if p > test.p else "")
        needs = f"; look {looks}, alpha {alpha:.3g}" if looks > 1 else f"; a first look needs p below {alpha:.3g}" if alpha <= p < policy.alpha else ""
        out.append(replace(test, p=p, alpha=alpha, counted=counted + needs + looked_before(history, own, rival)))
    return out


ONCE_EACH = "when those that belong together count once"


def looked_before(history: Optional[Dict[str, List[Row]]], own: Row, rival: Row) -> str:
    """What is said where the two could be compared before on less: on fewer cases of an earlier case file, or on fewer runs of these cases. Each such look is one more chance to be misled, and p doesn't
    count them: the log doesn't tell runs that were all planned beforehand, which are one look, from runs added until the result pleased."""
    own, rival = whole_row(own), whole_row(rival)
    grew = ["the cases grew"] * grown(history, own, rival) + ["runs were added"] * (max(runs_of(own), runs_of(rival)) > 1)
    return f"; {' and '.join(grew)} since the two were first compared, and whoever looks after each addition and stops at a good moment is misled more often than p says" if grew else ""


def grown(history: Optional[Dict[str, List[Row]]], own: Row, rival: Row) -> bool:
    """Whether both already had a result on fewer cases of an earlier case file."""
    fewer = [{r.get("cases_sha") for r in (history or {}).get(row["impl"], []) if not is_partial(r) and not (r.get("sample") or "").strip() and pass_counts(r)[1] < pass_counts(row)[1]} for row in (own, rival)]
    return bool((fewer[0] & fewer[1]) - {own.get("cases_sha"), "", None})


def belonging(per_case: Optional[List[Row]], own: Row) -> Dict[str, str]:
    """``{case id: what it belongs to}``, such as the day of an hour, for the cases of a result that say so (``together``). Empty for most."""
    return {row["case_id"]: row["together"] for row in per_case or [] if row.get("together") and row.get("component") == own.get("component") and row.get("cases_sha") == own.get("cases_sha")}


def exact_test_of(per_case: Optional[List[Row]], own: Row, rival: Row, policy: Policy) -> Optional[PairTest]:
    """The exact test of one pair before any correction: paired when the outcomes of the same cases are kept for both, else Fisher on the pass counts (which
    says it is unpaired), else ``None``."""
    found = case_leads(per_case, own, rival)
    if found is not None:
        groups = belonging(per_case, own)
        leads, test = (tuple(stats.by_group(found[0], groups)), "exact sign-flip test on the cases that belong together, each group as one") if groups else (tuple(found[0].values()), found[1])
        differ, toward, shared = sum(map(bool, leads)), sum(leads), len(leads)
        once, more, fewer = stats.each_group_once(found[0], groups) if groups else (None, 0, 0)
        alone = sum(not groups.get(case) for case in found[0]) if groups else 0
        cases = f"{len(found[0])} cases" + (f", {alone} of them in no group and counted as one each" if alone else "")
        two, exact = stats.sign_flip(leads)   # two-sided: a direction picked from the data is not tested one-sided
        runs, ahead = newest_only(per_case, own, rival), f"{(rival if toward > 0 else own)['impl']} did better" if toward else "neither did better"
        newest = f"; p compares only the newest {'run' if runs == 1 else f'{runs} runs'} of each, in which {ahead}, and the scores count every run" if runs else ""
        return PairTest(two, policy.alpha, (toward > 0) - (toward < 0), differ, shared, test.replace("exact", "two-sided exact") if exact else test.replace("exact", "two-sided") + f" ({stats.FLIPS:,} random flips)",
                        f"{differ} of {shared} {f'groups of cases that belong together ({cases})' if groups else 'cases'} disagree{f", {max(more, fewer)} to {min(more, fewer)}" if groups else ''}{newest}{scores_unused(per_case, own, rival)}", True, scores_unused(per_case, own, rival), once)
    agg = aggregate_counts(own, rival)
    if agg is None:
        return None
    xr, nr, xo, no = agg
    return PairTest(stats.fisher_exact_two_sided(xr, nr, xo, no), policy.alpha, (xr * no > xo * nr) - (xr * no < xo * nr), 0, min(nr, no),
                    "two-sided exact Fisher test on the pass counts (unpaired: per-case outcomes are not kept for both)",
                    f"{rival['impl']} passed {xr} of {nr}, {own['impl']} {xo} of {no}", False)


def why_no_test(per_case: Optional[List[Row]], own: Row, rival: Row) -> str:
    """Why two results can't be tested: for those that build on other repositories what is missing, and what gives it."""
    if unknown := [row["impl"] for row in (own, rival) if unverified(row)]:
        return f"the result of {' and of '.join(unknown)} doesn't say which cases it was measured on"
    if not (is_blend(own) or is_blend(rival)):
        return "no case counts or per-case rows allow a test"
    again = lambda row: f"Next: `esoi run {row['component']} --impl {row['impl']} --record`"      # noqa: E731
    names = lambda row: " and ".join(name for name, _ in blended_from(row))      # noqa: E731
    for row in (own, rival):
        if is_blend(row) and not shares_of(row):
            return f"an earlier version of esoi recorded {row['impl']} without how much each case of {names(row)} counts. {again(row)}"
    if not same_parts(own, rival):
        return "the two don't build on the same cases of other repositories at the same shares"
    row = next((row for row in (own, rival) if (case_numbers if uses_balanced(own, rival) else case_runs)(per_case, row) is None), rival)
    return f"what came of each single case of {names(row)} isn't known for {row['impl']}, only the total. Record it again there, then here. {again(row)}"


def untested_decision(own: Row, rival: Row, selected: str, policy: Policy, why: str) -> Decision:
    """No test is possible: the point estimates decide, labelled a best guess, with why."""
    name = rival["impl"]
    mine, theirs = estimate(own), estimate(rival)
    figures = figures_of(rival, own)
    first, second = (name, selected) if theirs > mine else (selected, name)
    note = f"{first} is ahead of {second}, {NOT_TESTED} ({figures}; a best guess, since {why})"
    if theirs > mine and policy.require_significance:
        return Decision(name, "rival", "best guess", note + f"; the {policy.source('require_significance')} requires significance, so {selected} stays", own, rival)
    if theirs > mine:
        return Decision(name, "rival", "best guess", note, own, rival, switch=True)
    if mine > theirs:
        return Decision(name, "incumbent", "best guess", note, own, rival)
    return Decision(name, "tie", "best guess", f"{name} is exactly equal to {selected} on the metric ({figures}), so {selected} stays", own, rival)


def lead_not_shown_reason(policy: Policy, enough: bool, shared: int, p: float) -> str:
    """Why a lead that must be significant does not replace the selected arm."""
    if not enough:
        return f"the {policy.source('min_cases')} requires at least {policy.min_cases} shared cases and there are {shared}"
    if p < ALPHA:
        return f"it is significant at alpha {ALPHA:g} but the {policy.source('alpha')} requires alpha {policy.alpha:g}"
    return f"the {policy.source('require_significance')} requires a significant lead"


def tested_decision(own: Row, rival: Row, selected: str, policy: Policy, found: PairTest) -> Decision:
    """The decision for a pair that has a test (``found``)."""
    name = rival["impl"]
    mine, theirs = estimate(own), estimate(rival)
    figures = figures_of(rival, own)
    tested = f"{found.test}, p={found.p:.3g}, {found.counted}"
    args = (own, rival, found.p, found.differ, found.shared)
    enough = found.shared >= policy.min_cases
    if found.once is not None and mine != theirs and found.once != (1 if theirs > mine else -1):
        said = "neither is ahead" if not found.once else f"{name if found.once > 0 else selected} is ahead"
        return Decision(name, "tie", "significance", f"{name if theirs > mine else selected} is ahead when every case counts, and {ONCE_EACH}, {said}, so {selected} stays ({figures}; {tested})", *args)
    if theirs > mine and found.shows(1) and enough:
        return Decision(name, "rival", "significance", f"{name} is better than {selected} ({figures}; {tested})", *args, switch=True, significant=True)
    if theirs > mine and not policy.require_significance:
        why = f"; {policy.source('min_cases')} asks for {policy.min_cases} shared cases and there are {found.shared}" if not enough else ""
        return Decision(name, "rival", "significance", f"{name} is ahead of {selected}, {NOT_ENOUGH} ({figures}; {tested}); more cases would settle it{why}",
                        *args, switch=True)
    if theirs > mine:
        return Decision(name, "tie", "significance", f"{name} is not shown better than {selected} (p={found.p:.3g}, {found.counted}); more cases "
                        f"would settle it: {lead_not_shown_reason(policy, enough, found.shared, found.p)}, so {selected} stays ({figures})", *args)
    if mine > theirs and found.shows(-1):
        return Decision(name, "incumbent", "significance", f"{selected} is better than {name} ({figures}; {tested})", *args, significant=True)
    if mine > theirs:
        return Decision(name, "incumbent", "significance", f"{selected} is ahead of {name}, {NOT_ENOUGH} ({figures}; {tested})", *args)
    return Decision(name, "tie", "significance", f"{name} is exactly equal to {selected} on the metric ({figures}), so {selected} stays{found.unused}", *args)


def standing_words(decision: Decision, selected: str, chosen: bool = True) -> str:
    """A rival that is to replace the selected arm, in words no surer than the comparison is. Without ``chosen`` nobody selected that arm: it is only the one the others are compared with."""
    kept = f"the selected {selected}" if chosen else selected
    if why := gate_cases.why_failed(decision.own):
        return f"{decision.rival} is to replace {kept}, because it {why}"
    return f"{decision.rival} beats {kept}" if decision.significant else f"{decision.rival} is ahead of {kept}, {decision.how_sure}"


def challengers(*asked: Any, **more: Any) -> List[Row]:
    """The results of the rivals that should replace the selected arm, best first (the arguments of ``decisions``)."""
    return [d.other for d in replacing(decisions(*asked, **more))]
