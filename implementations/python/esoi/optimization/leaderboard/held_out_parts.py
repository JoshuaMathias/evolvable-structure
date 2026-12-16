"""The selection part and held-out part of a case set: per-case outcomes of a run, and rows restricted to one part so a claim is computed on cases the choice never saw, and the held-out part set against the development part with an interval on the difference."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.optimization.leaderboard import stats
from esoi.optimization.leaderboard.arm_kinds import is_ablation
from esoi.optimization.leaderboard.case_identity import comparable, unverified
from esoi.optimization.leaderboard.ranking import estimate, rank
from esoi.optimization.leaderboard.results_log import Row, Rows, is_partial
from esoi.optimization.leaderboard.switching_policy import Policy
from esoi.structure.intent_registry.tables import HOLDING_SNAPSHOT, SNAPSHOT


def part_of(row: Row) -> str:
    """``"selection"`` or ``"heldout"`` for a row made by ``part_row``, else ``""`` (the whole case set)."""
    return (row.get("part") or "").strip()


def part_row(per_case: Optional[List[Row]], row: Row, fraction: float, heldout: bool) -> Optional[Row]:
    """A copy of a results row restricted to the selection part or the held-out part of its cases (``stats.in_heldout``), with the
    case count and pass count of that part, or ``None`` when the per-case log does not hold exactly that run. Cost and calls stay
    those of the whole run; the row is marked with ``part`` so the tests read only that part."""
    found = case_outcomes(per_case, row)
    if found is None:
        return None
    mine = {c: ok for c, ok in found.items() if stats.in_heldout(c, fraction) == heldout}
    out = dict(row)
    out.update({"cases": str(len(mine)), "passed": str(sum(mine.values())), "part": "heldout" if heldout else "selection",
                "split": f"{fraction:g}", "balanced": "", "balanced_all": row.get("balanced", ""), "cases_all": row.get("cases", ""), "passed_all": row.get("passed", "")})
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
    if not part_of(row):
        return row
    out = {k: v for k, v in row.items() if k not in ("part", "split", "cases_all", "passed_all", "balanced_all")}
    out.update({"cases": row.get("cases_all", ""), "passed": row.get("passed_all", ""), "balanced": row.get("balanced_all", "")})
    return out


def selection_view(history: Dict[str, List[Row]], per_case: Optional[List[Row]], policy: Policy) -> Tuple[Dict[str, List[Row]], Policy]:
    """``(history, policy)`` to choose a leader with: with a holdout, every run restricted to the selection part of its cases (a run the
    per-case log cannot split is left out) and the policy without the holdout, since the choice is made on that part; without one, the
    history and policy as given."""
    if not policy.holdout:
        return history, policy
    part = {impl: [p for r in rs if (p := part_row(per_case, r, policy.holdout, False)) is not None] for impl, rs in history.items()}
    return {impl: rs for impl, rs in part.items() if rs}, Policy(policy.alpha, policy.min_cases, policy.require_stage,
                                                                  policy.require_significance, policy.origin, 0.0)


def selection_leader(rows: Rows, per_case: Optional[List[Row]], fraction: float, selected: str, eval_dir: Optional[Path] = None) -> Optional[str]:
    """The arm with the highest result on the selection part of the cases the selected arm was scored on (the standing rule applied to
    that part: an exact tie keeps ``selected``), or ``None`` when the selected arm has no per-case rows to split."""
    parts = {impl: part_row(per_case, r, fraction, False) for impl, r in rows.items() if not is_partial(r) and not is_ablation(r, eval_dir)}
    parts = {impl: p for impl, p in parts.items() if p is not None}
    own = parts.get(selected)
    if own is None:
        return None
    same = {impl: p for impl, p in parts.items() if comparable(p, own)}
    best = max(estimate(p) for p in same.values())
    top = {impl: p for impl, p in same.items() if estimate(p) == best}
    return selected if selected in top else rank(top)[0]["impl"]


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
    """Whether the per-case outcomes are exactly the run the row summarises: its case count and its pass total."""
    try:
        total, passed = int(float(row.get("cases") or 0)), int(float(row.get("passed") or 0))
    except ValueError:
        return False
    return bool(found) and len(found) == total and sum(found.values()) == passed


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
