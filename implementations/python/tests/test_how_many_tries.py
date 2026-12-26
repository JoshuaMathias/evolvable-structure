"""How many tries a comparison takes: the numbers hold by the program's own test of chance, the page shows them, and `esoi next` says them before the first try."""
import math
from pathlib import Path

import pytest

from esoi.optimization.leaderboard import how_many_tries, noted_standing
from test_noted_by_hand import answered, bread, measured, note  # noqa: F401

PAGE = Path(__file__).parents[3] / "docs" / "how-to" / "apply-by-hand.md"


def test_the_page_shows_the_table_that_the_program_works_out():
    assert "\n".join(how_many_tries.table()) in PAGE.read_text(encoding="utf-8")


@pytest.mark.parametrize("one, other", [(0.2, 0.9), (0.5, 0.8)])
def test_so_many_tries_show_the_difference_eight_times_in_ten(one, other):
    tries = how_many_tries.of_shares(one, other)

    def likely(share):
        return [math.comb(tries, k) * share ** k * (1 - share) ** (tries - k) for k in range(tries + 1)]
    seen = sum(p * q for i, p in enumerate(likely(one)) for j, q in enumerate(likely(other))
               if p * q > 1e-7 and noted_standing.chance([1.0] * i + [0.0] * (tries - i), [1.0] * j + [0.0] * (tries - j)) < 0.05)
    assert 0.78 < seen < 0.88      # by the test that says how sure a comparison is


def test_it_is_said_before_the_first_try_and_not_after_it(bread):  # noqa: F811
    measured(bread, "Share of people asked who buy")
    answered(bread, often="every day")
    line = how_many_tries.before_you_start(True)
    assert line in bread("next")[1] and "look at an earlier sign, try a bigger change, or choose without comparing" in line
    note(bread, "Tuesday market", "pass")
    assert "Before you start" not in bread("next")[1]


def test_amounts_and_things_done_once_get_what_fits_them(bread):  # noqa: F811
    assert noted_standing.is_share("Share of people asked who buy") and not noted_standing.is_share("Orders lost each week")
    measured(bread, "Orders lost each week (lower is better)")
    answered(bread, often="every day")
    assert how_many_tries.before_you_start(False) in bread("next")[1]
    answered(bread, often="2999-01-01")
    assert "Before you start" not in bread("next")[1]
