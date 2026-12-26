"""How many tries of each of two ways it takes to see a difference, so that it is known before anybody starts whether trying both can answer the question at all.

"Can answer" means that a difference which is really there shows eight times in ten (``POWER``), under the rule by which ``noted_standing`` calls a lead more than chance (5 in 100, two-sided). For shares it is the usual
sample size for two shares with the correction for whole tries, which follows the exact test that ``noted_standing.chance`` carries out; for amounts it is the size for two averages, with the difference
measured in the usual ups and downs of one try (one standard deviation). The table on the page about working by hand is ``table()``."""
from __future__ import annotations

import math
from statistics import NormalDist
from typing import List

SURE, POWER = 0.05, 0.8
Z = NormalDist().inv_cdf(1 - SURE / 2), NormalDist().inv_cdf(POWER)
SHARES = ((0.2, 0.9), (0.5, 0.8), (0.4, 0.55))      # the examples of the table
AMOUNTS = ((1, "as large as"), (0.5, "half as large as"))


def of_shares(first: float, second: float) -> int:
    """Tries of each way to tell two shares apart, such as 0.4 from 0.55."""
    gap, middle = abs(first - second), (first + second) / 2
    if not gap:
        raise ValueError("two equal shares can't be told apart by any number of tries")
    plain = (Z[0] * math.sqrt(2 * middle * (1 - middle)) + Z[1] * math.sqrt(first * (1 - first) + second * (1 - second))) ** 2 / gap ** 2
    return math.ceil(plain / 4 * (1 + math.sqrt(1 + 4 / (plain * gap))) ** 2)


def of_amounts(difference: float) -> int:
    """Tries of each way to tell two averages apart that differ by so many times the usual ups and downs of one try."""
    return math.ceil(2 * (sum(Z) / difference) ** 2 + Z[0] ** 2 / 4)


def rounded(tries: int) -> int:
    """A number of tries as it is said: no more exact than it is."""
    step = 1 if tries < 20 else 5 if tries < 100 else 10
    return math.ceil(tries / step) * step


def counted(share: float, of: int) -> str:
    return f"{share * of:g} of {of}"


def table() -> List[str]:
    """The table of the page about working by hand."""
    rows = [(f"{counted(a, of)} with one way, {counted(b, of)} with the other", of_shares(a, b)) for a, b in SHARES for of in [10 if all(float(x * 10).is_integer() for x in (a, b)) else 100]]
    rows += [(f"An amount: a gap {words} its usual ups and downs", of_amounts(size)) for size, words in AMOUNTS]
    return ["| The difference you hope for | Tries of each way |", "|---|---|"] + [f"| {words} | about {rounded(tries)} |" for words, tries in rows]


def before_you_start(share: bool) -> str:
    """One line before the first try: what so many tries can show, and what to do with fewer."""
    if share:
        said = f"to tell 5 of 10 from 8 of 10 takes about {rounded(of_shares(0.5, 0.8))} tries of each way, 2 of 10 from 9 of 10 about {rounded(of_shares(0.2, 0.9))}"
    else:
        said = f"to see a gap as large as the usual ups and downs takes about {rounded(of_amounts(1))} tries of each way, half as large about {rounded(of_amounts(0.5))}"
    return f"Before you start: {said}. If you'll have fewer, look at an earlier sign, try a bigger change, or choose without comparing."


if __name__ == "__main__":
    print("\n".join(table()))
