"""Which rival rows are compared with the selected arm: the newest cases both were scored on, the rivals that share none, and the looks a pair had."""
from __future__ import annotations

from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry.config import Config
from esoi.optimization.leaderboard.arm_kinds import is_ablation
from esoi.optimization.leaderboard.case_identity import cases_key, describe_cases, scorers_differ
from esoi.optimization.leaderboard.results_log import OUTDATED, Row, Rows, counting, is_partial


def history_of(rows: Rows, history: Optional[Dict[str, List[Row]]] = None) -> Dict[str, List[Row]]:
    """The rows each arm has, oldest first: ``history`` when given, else just each arm's latest row."""
    return history if history is not None else {impl: [row] for impl, row in rows.items()}


def newest_shared(mine: List[Row], theirs: List[Row]) -> Optional[Tuple[int, int]]:
    """``(rival position, selected position)`` of the newest pair of rows scored on the same cases and sample by the same scorer, or None."""
    by_key: Dict[tuple, List[int]] = {}
    for j, own in enumerate(mine):   # comparable rows share a key
        by_key.setdefault(cases_key(own), []).append(j)
    for i in range(len(theirs) - 1, -1, -1):
        for j in reversed(by_key.get(cases_key(theirs[i]), [])):
            if not scorers_differ(mine[j], theirs[i]):
                return (i, j)
    return None


SCORED_APART = "another version of the scorer"


def scored_apart(own: Optional[Row], rival: Row) -> str:
    """Why a rival's latest result is not read beside the selected arm's latest one although the cases are the same: different scorers gave the two numbers. '' when none is known to."""
    if own is None or cases_key(own) != cases_key(rival) or not scorers_differ(own, rival):
        return ""
    return f"the latest result of {rival['impl']} was given by {SCORED_APART} than the latest one of {own['impl']}"


def why_unmatched(selected: str, mine: List[Row], theirs: List[Row], recorded: List[Row]) -> str:
    """Why a rival shares no cases and sample with the selected arm: it has only named cases or slices, or the two ran on other cases."""
    if not theirs:
        return f"scored on {recorded[-1].get('sample')} only; not comparable: named cases only (no run of the whole set)"
    if why := scored_apart(mine[-1], theirs[-1]):
        return f"{why}, so the two numbers are not compared"
    return f"scored on {describe_cases(theirs[-1])}, {selected} on {describe_cases(mine[-1])}: no run of the two on the same cases and sample" + " that counts today" * any(r.get(OUTDATED) for r in recorded)


def rival_pairs(rows: Rows, selected: str, eval_dir: Optional[Path] = None,
                history: Optional[Dict[str, List[Row]]] = None) -> Tuple[List[Tuple[Row, Row]], List[Tuple[str, str]]]:
    """``(pairs, unmatched)`` for ``selected``. A pair is ``(selected row, rival row)`` scored on the same cases (see
    ``cases_key``): for each rival, the newest key both arms have a row for, and on it each arm's newest row, among the results that count today (``results_log.counting``).
    ``unmatched`` is ``(rival, why)`` for each rival (ablation and validity arms excluded) that shares no key, so it is
    not compared at all."""
    every = history_of(rows, history)
    arms = {impl: counting([r for r in found if not is_partial(r)]) for impl, found in every.items()}
    mine = arms.get(selected) or []
    pairs: List[Tuple[Row, Row]] = []
    unmatched: List[Tuple[str, str]] = []
    for impl in sorted(arms):
        theirs = arms[impl]
        if impl == selected or is_ablation((theirs or every[impl])[-1], eval_dir):
            continue
        best = newest_shared(mine, theirs)
        if best is not None:
            pairs.append((mine[best[1]], theirs[best[0]]))
        elif mine:   # never silently skipped
            unmatched.append((impl, why_unmatched(selected, mine, theirs, every[impl] + [r for r in every[selected] if not is_partial(r)] if theirs else every[impl])))
    return pairs, unmatched


def incomparable_rivals(rows: Rows, selected: str, eval_dir: Optional[Path] = None,
                        history: Optional[Dict[str, List[Row]]] = None) -> List[Tuple[str, str]]:
    """``(implementation, reason)`` for each rival that shares no cases and sample with ``selected``: not stale, not
    comparable. Re-run it on the selected arm's sample (``esoi run --stale`` does)."""
    return rival_pairs(rows, selected, eval_dir, history)[1]


def stale_rivals(config: Config, component: str, rows: Rows, selected: str,
                 stale: Callable[[Config, str, Row, bool], str],
                 history: Optional[Dict[str, List[Row]]] = None) -> List[Tuple[str, str]]:
    """``(implementation, reason)`` for each compared rival of ``selected`` whose row no longer counts under the strict
    rules (other cases than on disk, uncommitted code, or measured code that changed since its commit): a verdict that
    rests on it (WIN or TIE) compares the selected arm's current number with a rival's old one. A rival on another
    sample is not stale, it is not compared (``incomparable_rivals``). ``stale`` is ``stale_reasons.stale_reason``, passed in
    because it needs git and the leaderboard is the inner layer."""
    pairs, _ = rival_pairs(rows, selected, config.evaluation, history)
    return [(r["impl"], why) for _, r in pairs if (why := stale(config, component, r, True))]


def looks_between(history: Optional[Dict[str, List[Row]]], first: str, second: str, cases_sha: str) -> int:
    """How many looks two arms had at the same case file: the distinct samples (3, 10, 30 cases, the full set) both have a run of.
    A claim is the latest look, so its number is this count, and it spends that look's share of alpha (``stats.spending_alpha``), which is valid however many looks follow."""
    if not history:
        return 1
    def samples(impl: str) -> set:
        return {(r.get("sample") or "").strip() for r in history.get(impl, []) if r.get("cases_sha") == cases_sha and not is_partial(r)}
    return max(1, len(samples(first) & samples(second)))
