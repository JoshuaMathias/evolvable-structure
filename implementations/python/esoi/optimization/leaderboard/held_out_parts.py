"""The selection part and held-out part of a case set: per-case outcomes of a run, and rows restricted to one part so a claim is computed on cases the choice never saw, and the held-out part set against the development part with an interval on the difference."""
from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, Iterable, List, Mapping, Optional, Tuple

from esoi.optimization.leaderboard import stats
from esoi.optimization.leaderboard.case_identity import unverified
from esoi.optimization.leaderboard.results_log import DERIVED, Row
from esoi.structure.intent_registry.tables import HOLDING_SNAPSHOT, SNAPSHOT


def part_of(row: Row) -> str:
    """``"selection"`` or ``"heldout"`` for a row made by ``part_row``, else ``""`` (the whole case set)."""
    return (row.get("part") or "").strip()


def is_blend(row: Row) -> bool:
    """Whether a result blends its own cases with those of other repositories, each part at its share. Its count of passed cases is then the score times the cases, and nobody passed so many.
    The slices of such a run hold own cases only."""
    return bool((row.get("builds_on") or "").strip()) and not (row.get("details") or "").startswith(DERIVED)


def blended_from(row: Row) -> List[Tuple[str, str]]:
    """``(name, cases_sha)`` of each part of another repository that a blend holds."""
    return [(part.partition("=")[0], part.rpartition("/")[2]) for part in (row.get("builds_on") or "").split(";") if part]


def shares_of(row: Row) -> Dict[str, Fraction]:
    """``{part: its share of the score}`` of a blend, the own cases under a blank name; empty where an earlier version recorded it without them."""
    found = (part.rpartition("=") for part in (row.get("shares") or "").split(";") if part)
    return {name: Fraction(share).limit_denominator(10 ** 6) for name, _, share in found}


def case_weights(row: Row, cases: Iterable[str]) -> Dict[str, Fraction]:
    """How much each of these cases of a blend counts in its score: the cases of a part carry its share together. The cases of a part are logged as ``<its name>:<case id>``. Empty where the shares aren't known."""
    shares = shares_of(row)
    if not shares:
        return {}
    part = {c: c.partition(":")[0] if ":" in c and c.partition(":")[0] in shares else "" for c in cases}
    sizes = Counter(part.values())
    return {c: shares.get(name, Fraction(0)) / sizes[name] for c, name in part.items()}


def mean_over(row: Row, values: Mapping[str, float]) -> float:
    """The mean of a number per case as the score of the row takes it: each case alike, or in a blend by its weight."""
    weights = case_weights(row, values) if is_blend(row) else {}
    whole = sum(weights.values())
    return float(sum(weights[c] * Fraction(v) for c, v in values.items()) / whole) if whole else sum(values.values()) / max(len(values), 1)


def part_row(per_case: Optional[List[Row]], row: Row, fraction: float, heldout: bool) -> Optional[Row]:
    """A copy of a results row restricted to the selection part or the held-out part of its cases (``stats.in_heldout``), with the figures of that part on the metric that decides for the whole:
    the mean score of its cases where the row has a score, else its passes, over every pooled run whose outcomes are kept. ``None`` when the outcomes or scores of exactly that run are not kept.
    Cost and calls stay those of the whole run; the row is marked with ``part`` so the tests read only that part."""
    scored = bool(str(row.get("balanced") or "").strip())
    found, scores = case_runs(per_case, row), case_numbers(per_case, row) if scored else {}
    if not found or scores is None:
        return None
    mine = {c: runs for c, runs in found.items() if stats.in_heldout(c, fraction) == heldout}
    out = {k: v for k, v in row.items() if k != "runs" or row.get("case_runs")}      # a pool whose earlier runs are not kept case by case is judged by its newest run
    out.update({"cases": str(len(mine)), "passed": f"{mean_over(row, {c: runs[-1] == '1' for c, runs in mine.items()}) * len(mine):.6g}", "part": "heldout" if heldout else "selection", "split": f"{fraction:g}", "whole": json.dumps(row),
                "passed_total": str(sum(runs.count("1") for runs in mine.values())), "cases_total": str(sum(map(len, mine.values()))),
                "balanced": f"{mean_over(row, {c: scores[c] for c in mine}):.4f}" if scored and mine else ""})
    return out


@dataclass(frozen=True)
class HeldOutGap:
    """The held-out part of a run against the rest of its cases (the development part), with the interval of the difference."""
    held: Tuple[int, int]          # passed, cases
    development: Tuple[int, int]
    difference: float              # held-out pass rate minus development pass rate
    low: float                     # the Newcombe interval of that difference at ``stats.CONFIDENCE``
    high: float

    @property
    def lower_than_chance(self) -> bool:
        """The held-out part passed less than the development part by more than chance: the whole interval is below zero."""
        return self.high < 0

    @property
    def higher_than_chance(self) -> bool:
        return self.low > 0

    def text(self) -> str:
        """One plain sentence: the two rates, the interval of their difference and whether the gap is larger than chance."""
        (hp, hn), (dp, dn) = self.held, self.development
        figures = (f"held-out {hp}/{hn} against development {dp}/{dn}, difference {self.difference:+.3f} "
                   f"({stats.CONFIDENCE:.0%} interval {self.low:+.3f} to {self.high:+.3f})")
        if self.lower_than_chance:
            return f"{figures}: the held-out part is lower than development by more than chance, so the result is not trusted to hold on new cases"
        if self.higher_than_chance:
            return f"{figures}: the held-out part is higher than development by more than chance"
        return f"{figures}: no difference larger than chance"


def counts_of(cell: object) -> Optional[Tuple[int, int]]:
    """``(passed, cases)`` from a ``passed/cases`` cell, or ``None`` when it is blank or not that."""
    passed, slash, cases = str(cell or "").partition("/")
    try:
        found = (int(passed), int(cases)) if slash else None
    except ValueError:
        return None
    return found if found and 0 <= found[0] <= found[1] else None


def held_out_gap(row: Row) -> Optional[HeldOutGap]:
    """The held-out part of a whole-run row against the rest of its cases, with the interval of the difference of the two pass rates
    (``stats.newcombe_difference``), or ``None`` when the row has no held-out cases, no development cases, or is itself a part."""
    held = counts_of(row.get("heldout"))
    try:
        total, passed = int(float(row.get("cases") or 0)), int(float(row.get("passed") or 0))
    except ValueError:
        return None
    if held is None or part_of(row) or held[1] == 0 or total - held[1] <= 0 or not 0 <= passed - held[0] <= total - held[1]:
        return None
    rest = (passed - held[0], total - held[1])
    low, high = stats.newcombe_difference(held[0], held[1], rest[0], rest[1])
    return HeldOutGap(held, rest, held[0] / held[1] - rest[0] / rest[1], low, high)


def whole_row(row: Row) -> Row:
    """The results row a ``part_row`` was made from (its whole case set again)."""
    return json.loads(row["whole"]) if part_of(row) else row


def selection_view(history: Dict[str, List[Row]], per_case: Optional[List[Row]], fraction: float) -> Dict[str, List[Row]]:
    """The history to choose a leader with: with a holdout, every run restricted to the selection part of its cases (a run that can't be split is left out); without one, as given."""
    if not fraction:
        return history
    part = {impl: [p for r in rs if (p := part_row(per_case, r, fraction, False)) is not None] for impl, rs in history.items()}
    return {impl: rs for impl, rs in part.items() if rs}


def case_runs(per_case: Optional[List[Row]], row: Row) -> Optional[Dict[str, str]]:
    """``{case id: its outcomes, oldest first, "1" or "0" for each run}`` of a result, or ``None`` when they are not kept. The case is the unit of
    evidence, so repeated runs of one case are kept together under it: a pool carries them (``case_runs``, from the log of runs, ``stage_standings.with_case_runs``);
    any other result, and a pool whose earlier runs are not kept, has the one outcome per case of the run the per-case log holds."""
    if row.get("case_runs"):
        found = json.loads(row["case_runs"])
        return {c: o for c, o in found.items() if stats.in_heldout(c, float(row.get("split") or 0)) == (part_of(row) == "heldout")} if part_of(row) else found
    single = case_outcomes(per_case, row)
    return None if single is None else {c: "1" if ok else "0" for c, ok in single.items()}


def run_rows(per_case: List[Row], row: Row) -> List[Row]:
    """The per-case rows of exactly the run a results row summarises: its component, implementation, cases hash and sample."""
    sample = (row.get("sample") or "").strip()
    wanted = (row.get("component"), row.get("impl"), row.get("cases_sha"), sample)
    if HOLDING_SNAPSHOT[0]:   # a check asks this for each row of each run against the same log: the log is grouped once per snapshot
        return list(runs_of(per_case).get(wanted, ()))
    return [r for r in per_case if (r.get("component"), r.get("impl"), r.get("cases_sha"), (r.get("sample") or "").strip()) == wanted]


def runs_of(per_case: List[Row]) -> Dict[tuple, List[Row]]:
    """The rows of a per-case log grouped by the run they belong to (component, implementation, cases hash, sample), each group in log order;
    held for the snapshot, and again if the log is a different list or has grown."""
    held = SNAPSHOT.get(("runs", id(per_case)))
    if held is not None and held[0] is per_case and held[1] == len(per_case):
        return held[2]
    grouped: Dict[tuple, List[Row]] = {}
    for r in per_case:
        grouped.setdefault((r.get("component"), r.get("impl"), r.get("cases_sha"), (r.get("sample") or "").strip()), []).append(r)
    SNAPSHOT[("runs", id(per_case))] = (per_case, len(per_case), grouped)
    return grouped


def holds_exactly(found: Dict[str, bool], row: Row) -> bool:
    """Whether the per-case outcomes are exactly the run the row summarises: its case count and its pass total (of a blend: what its parts passed, and the score these give)."""
    try:
        total, passed = int(float(row.get("cases") or 0)), float(row.get("passed") or 0)
    except ValueError:
        return False
    if not found or len(found) != total:
        return False
    if not is_blend(row):
        return sum(found.values()) == int(passed)
    counted = [counts_of(row.get(cell)) or (0, 0) for cell in ("dev", "heldout")]
    told = not part_of(row) and sum(cases for _, cases in counted) == total
    return bool(shares_of(row)) and abs(mean_over(row, found) * total - passed) <= 0.5 + 1e-4 and (not told or sum(found.values()) == sum(done for done, _ in counted))


def case_outcomes(per_case: Optional[List[Row]], row: Row) -> Optional[Dict[str, bool]]:
    """``{case id: passed}`` of the run a results row summarises, or ``None`` when the per-case log does not hold exactly that
    run (no rows, another count, or another pass total: the log keeps the newest run of a sample, the row may be older)."""
    if not per_case or unverified(row):
        return None
    found = {r["case_id"]: stats.passed(r.get("ok")) for r in run_rows(per_case, row)}
    if part_of(row):   # a part of the run: the cases of that part must be all the row counts
        found = {c: ok for c, ok in found.items() if stats.in_heldout(c, float(row.get("split") or 0)) == (part_of(row) == "heldout")}
    return found if holds_exactly(found, row) else None


def case_numbers(per_case: Optional[List[Row]], row: Row) -> Optional[Dict[str, float]]:
    """``{case id: balanced score of that case}`` for a run whose authoritative metric is the balanced score, or ``None`` when the
    per-case log holds no complete set of scores for exactly that run."""
    if row.get("case_scores"):      # of a pool of repeated runs: the mean of each case over the runs
        return {c: score for c, score in json.loads(row["case_scores"]).items() if not part_of(row) or stats.in_heldout(c, float(row.get("split") or 0)) == (part_of(row) == "heldout")}
    if case_outcomes(per_case, row) is None:
        return None
    found: Dict[str, float] = {}
    for r in run_rows(per_case or [], row):
        if part_of(row) and stats.in_heldout(r["case_id"], float(row.get("split") or 0)) != (part_of(row) == "heldout"):
            continue
        try:
            found[r["case_id"]] = float(r.get("score") or "")
        except ValueError:
            return None
    return found
