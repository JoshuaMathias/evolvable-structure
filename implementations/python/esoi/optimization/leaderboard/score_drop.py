"""Whether the selected implementation scores lower than it did before on the same cases, which a verdict against its rivals doesn't show: it can lose ground and still lead."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional

from esoi.optimization.leaderboard.case_identity import comparable, unverified
from esoi.optimization.leaderboard.ranking import estimate, pass_rate, uses_balanced
from esoi.optimization.leaderboard.results_log import Row, is_partial
from esoi.optimization.leaderboard.rival_decisions import PairTest, pair_tests
from esoi.optimization.leaderboard.scorer_history import COLUMN
from esoi.optimization.leaderboard.switching_policy import Policy


@dataclass(frozen=True)
class Drop:
    """The latest result of an implementation, the earlier one it is lower than, and the test of the two (None when none is possible)."""
    now: Row
    before: Row
    test: Optional[PairTest]

    @property
    def one_scorer(self) -> bool:
        """Whether it is known that one scorer gave both, from the rows or from git's history (``scorer_history``). Two known to differ are never compared."""
        return bool(self.now.get(COLUMN) and self.before.get(COLUMN))

    @property
    def beyond_chance(self) -> bool:
        return self.one_scorer and self.test is not None and self.test.shows(1)

    def text(self) -> str:
        balanced = uses_balanced(self.now, self.before)

        def shown(row: Row) -> str:
            return f"{pass_rate(row):.3g}" if balanced else f"{row['passed']}/{row['cases']}"
        size = ("no test is possible of whether other cases would drop too" if self.test is None else
                f"{'enough' if self.beyond_chance else 'too little'} to expect the same on other cases (p={self.test.p:.3g}, {self.test.test.split(' (')[0]})")
        if not self.one_scorer:
            size = "which scorer gave the earlier result isn't known, so it may have been another one"
        return (f"{self.now['impl']} dropped from {shown(self.before)} to {shown(self.now)} on the same cases since {self.before.get('git_sha') or 'an unnamed commit'} "
                f"({self.before.get('date', '')}): {size}")


def dropped(history: Dict[str, List[Row]], impl: str, per_case: Optional[List[Row]] = None) -> Optional[Drop]:
    """The drop of the implementation's latest whole run below its last one on the same cases, or below the last one of another commit, so that measuring the same code twice doesn't hide it."""
    rows = [r for r in history.get(impl, []) if not is_partial(r)]
    if len(rows) < 2 or unverified(rows[-1]):
        return None
    now = rows[-1]
    earlier = [r for r in rows[:-1] if comparable(r, now) and bool(str(r.get("balanced") or "").strip()) == bool(str(now.get("balanced") or "").strip())]
    other = [r for r in earlier if r.get("git_sha") != now.get("git_sha")]
    for before in (*earlier[-1:], *other[-1:]):
        if estimate(before) > estimate(now):
            return Drop(now, before, pair_tests([(now, before)], per_case, None, Policy())[0])
    return None
