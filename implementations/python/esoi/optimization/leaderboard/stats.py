"""The statistics behind choosing an implementation by its metric, standard library only.

Three standard tools, each small enough to check by hand:

* ``wilson_interval(passed, cases)``: the Wilson score interval for a pass rate (95% by default). It stays inside 0 to 1 and
  behaves for small counts and for rates near 0 or 1, where the plain "rate plus or minus" interval does not.
* ``mcnemar_exact(only_a, only_b)``: the exact two-sided McNemar test for two arms scored on the same cases. Only the cases
  where they disagree carry information; under "neither arm is better" each disagreement goes either way with probability one
  half, so the p-value is a binomial tail on the disagreements.
* ``sign_flip(differences)``: the exact two-sided test of paired differences by their size: how often a sum at least this far from zero comes
  out when the sign of each difference is a coin flip. Where each case is won or lost it is McNemar's test. This two-sided p is what
  every verdict of the leaderboard, every required lead of a cascade and ``esoi compare`` use: the direction is read from the data (it is the sign of
  the same sum), so it is not tested one-sided.
* ``sign_test_greater(wins, losses)``: the exact one-sided sign test, for a direction fixed before the data is seen. No verdict uses it.
* ``fisher_exact_greater(passed_a, cases_a, passed_b, cases_b)``: the exact one-sided Fisher test on two arms' aggregate pass counts, also
  only for a direction fixed beforehand; no verdict uses it.
* ``fisher_exact_two_sided``, ``spending_alpha``, ``in_heldout`` and ``split_cases``: the two-sided unpaired test verdicts use when only
  totals exist (it cannot use the fact that both arms saw the same cases, so it is weaker than the paired test), the
  alpha the k-th look at the same pair may spend (valid however many looks are ever taken), and the deterministic selection and
  held-out parts of a case set (a hash of the case id, so a case never changes part when cases are added).
* ``newcombe_difference(passed_a, cases_a, passed_b, cases_b)``: the Newcombe hybrid-score interval of the difference of two
  independent pass rates (Newcombe 1998, method 10), built from the two Wilson intervals, at the one shared ``CONFIDENCE``.
* ``highest_share(seen, cases)``: how high the true share could still be after seeing it ``seen`` times in ``cases`` (the exact one-sided binomial bound, Clopper and Pearson
  1934), for something rare that must not happen: none in 3 cases still allows 63%.
* ``holm(p_values)``: Holm's correction, which keeps the chance of any false lead below the stated level when one arm is
  compared with several rivals.

All of them take the case as the unit and the cases as independent. Repeated runs of a case are one case (``rival_decisions.case_runs``
aggregates them), and cases judged by AI models of one family share their mistakes, which no p-value here allows for.

``paired_counts`` joins them for two arms' per-case rows and ``describe`` turns the result into one plain sentence.
No model, no network, no third-party package.
"""
from __future__ import annotations

import hashlib
import math
import random
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import comb
from statistics import NormalDist
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple, Union

ALPHA = 0.05
CONFIDENCE = 1 - ALPHA   # the level of every interval in the library (95 percent); an interval at another level takes this one's name, never a number of its own


def interval_shown(passed: int, cases: int) -> str:
    """``0.38 to 0.96``, with as many decimals as it takes to show an interval that holds its own rate."""
    if not cases:      # a result that an earlier version recorded with nothing to measure
        return "anything"
    low, high = wilson_interval(passed, cases)
    places = next((n for n in range(2, 7) if round(low, n) < round(high, n) and round(low, n) <= passed / cases <= round(high, n)), 7)
    return f"{low:.{places}f} to {high:.{places}f}"


def wilson_interval(passed: int, cases: int, confidence: float = CONFIDENCE) -> Tuple[float, float]:
    """``(low, high)`` Wilson score interval of ``passed`` out of ``cases`` (at ``CONFIDENCE`` unless asked otherwise). Zero cases gives ``(0.0, 1.0)``: nothing is known."""
    if cases < 0 or passed < 0 or passed > cases:
        raise ValueError(f"{passed} passed of {cases} cases is not a count")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between 0 and 1")
    if cases == 0:
        return 0.0, 1.0
    z = NormalDist().inv_cdf(1 - (1 - confidence) / 2)
    p = passed / cases
    denominator = 1 + z * z / cases
    centre = (p + z * z / (2 * cases)) / denominator
    half = z * ((p * (1 - p) / cases + z * z / (4 * cases * cases)) ** 0.5) / denominator
    return max(0.0, centre - half), min(1.0, centre + half)


def highest_share(seen: int, cases: int, confidence: float = CONFIDENCE) -> float:
    """The highest true share that still fits seeing something ``seen`` times in ``cases``: above it, so few would be seen less often than ``1 - confidence`` (exact, one-sided)."""
    if cases <= 0 or seen >= cases:
        return 1.0
    low, high = seen / cases, 1.0
    for _ in range(60):   # the chance of so few falls as the share rises, so halving finds where it meets the level
        middle = (low + high) / 2
        few = sum(math.comb(cases, k) * middle ** k * (1 - middle) ** (cases - k) for k in range(seen + 1))
        low, high = (middle, high) if few > 1 - confidence else (low, middle)
    return high


def mcnemar_exact(only_a: int, only_b: int) -> float:
    """Exact two-sided McNemar p-value from the two disagreement counts (cases only A passed, cases only B passed). With no
    disagreement at all the arms are indistinguishable and the p-value is 1."""
    if only_a < 0 or only_b < 0:
        raise ValueError("counts cannot be negative")
    n = only_a + only_b
    if n == 0:
        return 1.0
    tail = sum(comb(n, i) for i in range(min(only_a, only_b) + 1))
    return float(min(Fraction(1), Fraction(2 * tail, 2 ** n)))


EXACT_WORK = 5 * 10 ** 9   # bits to go through for an exact figure: about half a second, enough for 30 cases of any scores, 100 with four decimals, or thousands that are won or lost
FLIPS = 100_000            # beyond that so many random flips, always the same ones; near a p of 0.03 the figure is then right to about 0.001


@lru_cache(maxsize=4096)
def sign_flip(differences: Tuple[int, ...]) -> Tuple[float, bool]:
    """``(p, exact)`` of paired differences in whole numbers: the chance of a sum at least this far from zero, either way, when each keeps its size and its sign is a coin flip. ``exact`` is
    False where the figure comes from ``FLIPS`` random flips. Cases without a difference change nothing."""
    sizes, lead = sorted(abs(d) for d in differences if d), abs(sum(differences))
    if not lead:
        return 1.0, True
    total, unit, width = sum(sizes), math.gcd(*sizes), len(sizes) + 1
    behind = (total - lead) // 2      # what the differences of the side that is behind add up to: as far from zero is every choice of cases with no larger sum, and its mirror image
    if (behind // unit + 1) * width * len(sizes) <= EXACT_WORK:
        ways, keep = 1, (1 << (behind // unit + 1) * width) - 1      # how many choices give each sum, side by side in one number, ``width`` bits for each
        for size in sizes:
            if size <= behind:
                ways = (ways + (ways << size // unit * width)) & keep
        return float(min(Fraction(1), Fraction(2 * (ways % ((1 << width) - 1)), 2 ** len(sizes)))), True
    sums = [[sum(size for bit, size in enumerate(sizes[at:at + 8]) if byte >> bit & 1) for byte in range(256)] for at in range(0, len(sizes), 8)]
    draw = random.Random(0)
    flipped = (sum(of[byte] for of, byte in zip(sums, draw.randbytes(len(sums)))) for _ in range(FLIPS))
    return (1 + sum(one <= behind or one >= total - behind for one in flipped)) / (1 + FLIPS), False


@lru_cache(maxsize=4096)
def leads_needed(differing: int, alpha: float) -> int:
    """How many of so many differences have to go one way for ``mcnemar_exact`` to come out below ``alpha``; one more than there are where none is enough."""
    tail, needed = 0.0, differing + 1
    for behind in range(differing // 2 + 1):
        tail += math.exp(math.lgamma(differing + 1) - math.lgamma(behind + 1) - math.lgamma(differing - behind + 1) - differing * math.log(2))
        if 2 * tail >= alpha:
            break
        needed = differing - behind
    return needed


def binomial(n: int, p: float) -> List[float]:
    """The chance of each count from 0 to ``n``."""
    if p <= 0 or p >= 1:
        return [float(k == (n if p >= 1 else 0)) for k in range(n + 1)]
    return [math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log(1 - p)) for k in range(n + 1)]


def power_of_signs(cases: int, differ: float, lean: float, alpha: float) -> float:
    """How often ``cases`` show a true lead: the two differ on the share ``differ`` of them, and ``lean`` is how much more often one of the two is ahead there (1: always). Counted out up to some hundred differences,
    by the normal approximation beyond."""
    if cases * differ > 300:
        spread = math.sqrt(max(1e-12, differ - (differ * lean) ** 2))
        normal = NormalDist()
        return normal.cdf((math.sqrt(cases) * differ * lean - normal.inv_cdf(1 - alpha / 2) * math.sqrt(differ)) / spread)
    return math.fsum(often * math.fsum(binomial(k, (1 + lean) / 2)[leads_needed(k, alpha):]) for k, often in enumerate(binomial(cases, differ)) if often > 1e-7)


def by_group(leads: Mapping[str, int], groups: Mapping[str, str]) -> List[int]:
    """The leads of the cases that belong together added up, so that a day with eight hours is one chance to be lucky and not eight; a case of no group stands for itself."""
    sums: Dict[Tuple[bool, str], int] = {}
    for case, lead in leads.items():
        key = (True, groups[case]) if groups.get(case) else (False, case)
        sums[key] = sums.get(key, 0) + lead
    return list(sums.values())


def each_group_once(leads: Mapping[str, float], groups: Mapping[str, str]) -> Tuple[int, int, int]:
    """Who leads when the cases that belong together count as one, each group by the average of its leads: ``(1, -1 or 0 for neither, groups in which the lead is above 0, groups in which it is below)``. A sentence
    that three customers sent is then one sentence, and no lead of three."""
    found: Dict[Tuple[bool, str], List[float]] = {}
    for case, lead in leads.items():
        found.setdefault((True, groups[case]) if groups.get(case) else (False, case), []).append(lead)
    means = [Fraction(math.fsum(one)) / len(one) for one in found.values()]
    total = round(float(sum(means, Fraction(0))), 6)
    return (total > 0) - (total < 0), sum(one > 0 for one in means), sum(one < 0 for one in means)


def sign_test_greater(wins: int, losses: int) -> float:
    """Exact one-sided p-value that the arm with ``wins`` cases ahead is better than the one with ``losses`` cases ahead:
    the chance of at least ``wins`` heads in ``wins + losses`` fair coin flips. Cases that tie are left out by the caller; with
    no disagreement at all the answer is 1."""
    if wins < 0 or losses < 0:
        raise ValueError("counts cannot be negative")
    n = wins + losses
    if n == 0:
        return 1.0
    return float(Fraction(sum(comb(n, i) for i in range(wins, n + 1)), 2 ** n))


def fisher_exact_greater(passed_a: int, cases_a: int, passed_b: int, cases_b: int) -> float:
    """Exact one-sided p-value that arm A's true pass rate is higher than arm B's, from the 2 by 2 table of passed and failed cases
    (the hypergeometric tail: given the total passes, the chance A holds at least ``passed_a`` of them)."""
    if min(passed_a, cases_a - passed_a, passed_b, cases_b - passed_b) < 0:
        raise ValueError("pass counts must lie between 0 and the number of cases")
    total, passes = cases_a + cases_b, passed_a + passed_b
    if total == 0:
        return 1.0
    tail = sum(comb(cases_a, k) * comb(cases_b, passes - k) for k in range(passed_a, min(cases_a, passes) + 1))
    return float(min(Fraction(1), Fraction(tail, comb(total, passes))))


def fisher_exact_two_sided(passed_a: int, cases_a: int, passed_b: int, cases_b: int) -> float:
    """Exact two-sided Fisher p-value on the 2 by 2 table of passed and failed cases: the total probability of the tables at most as
    likely as the one seen, given the margins."""
    if min(passed_a, cases_a - passed_a, passed_b, cases_b - passed_b) < 0:
        raise ValueError("pass counts must lie between 0 and the number of cases")
    total, passes = cases_a + cases_b, passed_a + passed_b
    if total == 0:
        return 1.0
    denominator = comb(total, passes)
    seen = comb(cases_a, passed_a) * comb(cases_b, passes - passed_a)
    tail = sum(w for k in range(max(0, passes - cases_b), min(cases_a, passes) + 1)
               if (w := comb(cases_a, k) * comb(cases_b, passes - k)) <= seen)
    return float(min(Fraction(1), Fraction(tail, denominator)))


def spending_alpha(alpha: float, look: int) -> float:
    """The alpha the ``look``-th look (1, 2, 3 ...) at the same pair may spend: ``alpha * 6 / (pi * look) ** 2``.

    This is alpha spending with a stated spending function and no planned number of looks. The shares ``6 / (pi * k) ** 2`` sum
    over every ``k`` from 1 upward to exactly 1 (Euler's sum of the inverse squares is ``pi ** 2 / 6``), so by the union bound the
    chance that any look, however many are ever taken and whenever the next is decided, rejects a true null is at most ``alpha``.
    Unlike a Bonferroni division by a count of looks, nothing has to be planned: a later look takes the next share. The first
    look spends about 61 percent of alpha, the second about 15, the third about 7."""
    return alpha * 6 / (math.pi * max(1, int(look))) ** 2


def newcombe_difference(passed_a: int, cases_a: int, passed_b: int, cases_b: int, confidence: float = CONFIDENCE) -> Tuple[float, float]:
    """``(low, high)`` of the difference ``rate a - rate b`` of two independent pass rates: Newcombe's hybrid score interval
    (Newcombe 1998, method 10), which combines the two Wilson intervals. It stays inside -1 to 1 and, unlike a Wald interval, behaves
    for small counts and rates near 0 or 1. With no cases on either side nothing is known: ``(-1.0, 1.0)``."""
    if cases_a == 0 or cases_b == 0:
        return -1.0, 1.0
    rate = passed_a / cases_a - passed_b / cases_b
    low_a, high_a = wilson_interval(passed_a, cases_a, confidence)
    low_b, high_b = wilson_interval(passed_b, cases_b, confidence)
    pa, pb = passed_a / cases_a, passed_b / cases_b
    return (rate - ((pa - low_a) ** 2 + (high_b - pb) ** 2) ** 0.5, rate + ((high_a - pa) ** 2 + (pb - low_b) ** 2) ** 0.5)


def in_heldout(case_id: str, fraction: float) -> bool:
    """Whether a case belongs to the held-out part: a hash of its id decides, so the split is the same on every machine and run."""
    if fraction <= 0:
        return False
    digest = hashlib.sha256(str(case_id).encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big") / 2 ** 64 < fraction


def split_cases(case_ids: Iterable[str], fraction: float) -> Tuple[List[str], List[str]]:
    """``(selection part, held-out part)`` of the case ids, each in the order given."""
    ids = [str(c) for c in case_ids]
    return [c for c in ids if not in_heldout(c, fraction)], [c for c in ids if in_heldout(c, fraction)]


def holm(p_values: List[float]) -> List[float]:
    """Holm-adjusted p-values, in the order given: the smallest is multiplied by the number of tests, the next by one fewer, and
    so on, never decreasing and capped at 1."""
    m = len(p_values)
    order = sorted(range(m), key=lambda i: p_values[i])
    adjusted = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * p_values[i]))
        adjusted[i] = running
    return adjusted


@dataclass(frozen=True)
class Paired:
    """Two arms scored on the same cases."""
    both: int
    only_a: int
    only_b: int
    neither: int
    p_value: float
    skipped: int = 0   # cases only one arm has a row for, left out

    @property
    def cases(self) -> int:
        return self.both + self.only_a + self.only_b + self.neither

    @property
    def passed_a(self) -> int:
        return self.both + self.only_a

    @property
    def passed_b(self) -> int:
        return self.both + self.only_b

    @property
    def p_a_better(self) -> float:
        return sign_test_greater(self.only_a, self.only_b)

    @property
    def p_b_better(self) -> float:
        return sign_test_greater(self.only_b, self.only_a)


def passed(value: Any) -> bool:
    """A per-case ``ok`` cell or flag read as pass or fail (``"1"``, ``"true"``, ``True``)."""
    return str(value).strip().lower() in ("1", "true", "yes", "pass", "passed")


Outcomes = Union[Mapping[str, Any], Iterable[Mapping[str, Any]]]


def outcomes_of(rows: Outcomes) -> Dict[str, bool]:
    """``{case id: passed}`` from a mapping, or from per-case rows with ``case_id`` (or ``id``) and ``ok``."""
    if isinstance(rows, Mapping):
        return {str(k): passed(v) for k, v in rows.items()}
    return {str(r.get("case_id", r.get("id"))): passed(r.get("ok")) for r in rows}


def paired_counts(rows_a: Outcomes, rows_b: Outcomes) -> Paired:
    """The 2 by 2 counts and the exact McNemar p-value for two arms' per-case rows, on the cases both have."""
    a, b = outcomes_of(rows_a), outcomes_of(rows_b)
    shared = [c for c in a if c in b]
    both = sum(a[c] and b[c] for c in shared)
    only_a = sum(a[c] and not b[c] for c in shared)
    only_b = sum(b[c] and not a[c] for c in shared)
    return Paired(both, only_a, only_b, len(shared) - both - only_a - only_b, mcnemar_exact(only_a, only_b),
                  skipped=len(set(a) ^ set(b)))


def describe(result: Paired, name_a: str = "A", name_b: str = "B", adjusted: Optional[float] = None, alpha: float = ALPHA) -> str:
    """One plain sentence for a pairing. ``adjusted`` is the Holm-adjusted p-value when several rivals were compared."""
    p = result.p_value if adjusted is None else adjusted
    label = "p" if adjusted is None else "Holm-adjusted p"
    head = (f"On {result.cases} shared cases, {name_a} passed {result.only_a} that {name_b} missed and {name_b} passed "
            f"{result.only_b} that {name_a} missed ({result.both} both passed, {result.neither} neither)")
    if result.only_a == result.only_b:
        verdict = "no difference in cases passed"
    else:
        better, worse = (name_a, name_b) if result.only_a > result.only_b else (name_b, name_a)
        verdict = (f"{better} passed more cases than {worse}, and that gap is larger than chance would explain" if p < alpha
                   else f"{better} passed more cases than {worse}, but a gap this size is common by chance")
    return f"{head}; exact McNemar {label} = {p:.3g}: {verdict}."
