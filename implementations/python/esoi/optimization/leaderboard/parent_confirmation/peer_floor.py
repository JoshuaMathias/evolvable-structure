"""The ``peer`` floor of a stage's ``requires`` key: an arm is selectable at a stage only when the other components it names have results, and with the floor
``peer`` only when its pass rate there is not significantly lower than the best arm's (a two-sided exact Fisher test at alpha). ``lead_requirement`` parses the key
(``requires``, ``PEER``, ``PEER_ALPHA``, ``counts``, ``target``); this unit applies it and imports nothing from its parent, so what it needs of the parent comes in
as a ``Reading``. Standard library only."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple, Union

from esoi.terminal_text import plural
from esoi.runtime.implementation_selection import variants

Row = Dict[str, str]
Requires = Tuple[Tuple[str, Union[float, str, None], int], ...]


@dataclass(frozen=True)
class Reading:
    """What applying a ``requires`` entry takes from the parent: ``target(name)`` gives ``(component, key)``, ``counts(row)`` gives ``(passed, cases)`` or ``None``,
    ``peer`` is the floor that means "not significantly below the best arm", and ``p_value(passed, cases, passed, cases)`` is the two-sided exact test."""
    target: Callable[[str], Tuple[str, str]]
    counts: Callable[[Row], Optional[Tuple[int, int]]]
    peer: str
    p_value: Callable[[int, int, int, int], float]


def variant_named(reading: Reading, have: Dict[str, Row], key: str, impl: str) -> Optional[Tuple[str, Row]]:
    """``(name, row)`` of the component run with ``key=impl`` in its variant name, whatever its base: the one with the most cases, then the most runs, then the
    name (rows of different bases are never pooled), or ``None`` when no run carries it."""
    found = []
    for name, row in have.items():
        try:
            given = variants.split(name)[1]
        except ValueError:
            continue
        if key in given and variants.spell(given[key]) == impl:
            found.append((-(reading.counts(row) or (0, 0))[1], -int(float(row.get("runs") or 1)), name, row))
    if not found:
        return None
    best = min(found, key=lambda f: f[:3])
    return best[2], best[3]


def variant_row(reading: Reading, have: Dict[str, Row], key: str, impl: str) -> Optional[Row]:
    """The row ``variant_named`` finds, or ``None`` when no run carries ``key=impl``."""
    named = variant_named(reading, have, key, impl)
    return named[1] if named else None


@dataclass(frozen=True)
class ParentResult:
    """The parent-level result taken as an arm's result: the component, the name of the row it comes from and its counts, or no row and no counts when the
    arm has none (a missing result is never a pass; ``text`` names the row that is missing)."""
    component: str
    key: str
    impl: str
    row: str = ""
    counts: Optional[Tuple[int, int]] = None

    @property
    def missing(self) -> bool:
        return self.counts is None

    def text(self) -> str:
        if self.counts is None:
            wanted = f"{self.component} run with {self.key}={self.impl}" if self.key else f"{self.component} result"
            return f"no counting {wanted}: the parent result is missing, so the arm is not confirmed"
        return f"{self.counts[0]}/{self.counts[1]} on {self.component} ({self.row})"


def parent_results(requires: Requires, impl: str, rows: Dict[str, Dict[str, Row]], reading: Reading) -> List[ParentResult]:
    """The parent result for ``impl`` under each ``requires`` entry, taken as the arm's result: the row of the component whose variant carries
    ``key=impl`` (or, with no key, the component row named ``impl``), whether or not the requirement is skipped. An arm with no such row gets a
    ``ParentResult`` with no counts, which names the missing row and never counts as a pass."""
    found = []
    for name, _, _ in requires:
        component, key = reading.target(name)
        have = rows.get(component, {})
        named = variant_named(reading, have, key, impl) if key else ((impl, have[impl]) if impl in have else None)
        counts = reading.counts(named[1]) if named else None
        found.append(ParentResult(component, key, impl, named[0] if named and counts else "", counts))
    return found


def unmet(requires: Requires, impl: str, rows: Dict[str, Dict[str, Row]], alpha: float, reading: Reading) -> str:
    """Why ``impl`` is not selectable at a stage that ``requires`` other components' results, or an empty string. ``rows`` is ``{component: {impl:
    its pooled row}}``. A requirement applies once some arm has the runs it asks for (while none has, the requirement is skipped, so a measurement
    nobody has made yet blocks nobody); then an arm needs that many runs and, when a floor is given, a pooled pass rate at or above it. With ``component@key`` the arm's row is the one whose variant name carries ``key=<arm>`` (``variant_row``).
    The floor ``peer`` holds the arm to the best arm instead of to a number: it is met unless the arm's pooled pass rate is lower than that of the best
    arm with a counting result in the component and a two-sided exact Fisher test on the pooled counts calls the difference significant at ``alpha`` (a
    stage's ``lead=significant:<alpha>`` when it declares one, ``Requirement.alpha``). So no arm is blocked for a target nobody has reached, only for doing
    measurably worse than the best; with one arm with a result, it meets ``peer``."""
    for name, floor, runs in requires:
        why = unmet_one(name, floor, runs, impl, rows, alpha, reading)
        if why:
            return why
    return ""


def unmet_one(name: str, floor: Union[float, str, None], runs: int, impl: str, rows: Dict[str, Dict[str, Row]], alpha: float, reading: Reading) -> str:
    """Why ``impl`` fails one ``requires`` entry (its runs and floor), or an empty string, also when no arm has the runs yet."""
    component, key = reading.target(name)
    have = rows.get(component, {})
    if not any(int(float(r.get("runs") or 1)) >= runs for r in have.values()):
        return ""
    row = variant_row(reading, have, key, impl) if key else have.get(impl)
    found = reading.counts(row) if row is not None else None
    if row is None or found is None:
        return f"no counting {component} run with {key}={impl}" if key else f"no counting {component} result"
    if int(float(row.get("runs") or 1)) < runs:
        return f"{int(float(row.get('runs') or 1))} counting {component} {plural('run', int(float(row.get('runs') or 1)))}, {runs} needed"
    if floor not in (None, reading.peer) and found[0] / found[1] < floor:
        return f"{component} pass rate {found[0] / found[1]:.3g} is below the floor {floor:g}"
    return below_peer(component, key, impl, found, have, alpha, reading) if floor == reading.peer else ""


def per_run(counts: Tuple[int, int], runs: int) -> Tuple[int, int]:
    """The mean ``(passed, cases)`` of one run of a pool: running the same cases again adds no case to a test."""
    return round(counts[0] / runs), round(counts[1] / runs)


def below_peer(component: str, key: str, impl: str, found: Tuple[int, int], have: Dict[str, Row], alpha: float, reading: Reading) -> str:
    """Why the arm's pooled counts ``found`` in ``component`` are significantly lower than the best arm's, or an empty string. With ``key`` the arms are the
    variant values of that key, else the rows' names; ties for best go to the name that sorts first."""
    peers: Dict[str, Tuple[str, Tuple[int, int]]] = {}
    runs: Dict[str, int] = {}
    for name, row in have.items():
        arm = name
        if key:
            try:
                given = variants.split(name)[1]
            except ValueError:
                continue
            if key not in given:
                continue
            arm = variants.spell(given[key])
        theirs = reading.counts(row)
        if theirs is not None and (arm not in peers or theirs[1] > peers[arm][1][1]):
            peers[arm], runs[arm] = (arm, theirs), max(int(float(row.get("runs") or 1)), 1)
    if not peers:
        return ""
    best, top = min(peers.values(), key=lambda p: (-p[1][0] / p[1][1], p[0]))
    if best == impl or found[0] * top[1] >= top[0] * found[1]:
        return ""
    p = reading.p_value(*per_run(found, runs.get(impl, 1)), *per_run(top, runs[best]))   # each case counts once, however often it was run
    if p >= alpha:
        return ""
    return f"{component} pass rate {found[0] / found[1]:.2f} is significantly below {best}'s {top[0] / top[1]:.2f} (Fisher p={p:.1g})"
