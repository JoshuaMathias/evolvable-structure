"""What a tier runs next, read from the recorded results of each case for the implementation version being improved.

A tier is worked through one case at a time and a failure stops it, so that the failure is fixed before anything else is measured. The order
is the order in which a result is most likely to change what is done next:

1. **Never passed.** The case that failed last comes first: it is the one just worked on.
2. **Unsteady** (it has failed and it has passed), until it passes ``PASSES_AFTER_FAILURE`` times in a row. When it passed on the same
   version it had failed on, nothing was changed to explain the pass, so one more pass is asked for each time the results on that version
   changed sides, up to ``MOST_PASSES``.
3. **Not run yet**, in the order of the case set. One pass is enough for a case that never failed.
4. **Passed on an earlier version**, once each, those that ever failed first.

A case with none of these left is settled. The history of a case outlives a change to the implementation, because a failure is still
unexplained until the case passes and a pass is still a reason to look elsewhere first. What a change takes away is the right to call the
tier passed on it: a pass on an earlier version is rechecked, last, so that a run of changes costs one recheck and not one each. Two versions
are the same when nothing the implementation measures changed between them (``versions.VersionCheck``), so a commit elsewhere rechecks nothing.

A **survey** runs every case past its failures. It shows all the kinds of failure at once, which pays when no known failure is waiting and
enough cases pass that the failures left are about the cases and not about something broken everywhere: to find causes several cases share, to
choose between designs, or to give two implementations comparable numbers. ``survey_refused`` holds those conditions."""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterator, List, Optional, Sequence, Tuple
from esoi.terminal_text import amount

PASSES_AFTER_FAILURE = 2
MOST_PASSES = 5
SURVEY_PASSES = 3   # the passing cases a survey waits for (fewer in a set too small to have them)

NEVER_PASSED, SOMETIMES, NOT_RUN, EARLIER = "never passed", "unsteady", "not run yet", "passed on an earlier version"
GROUPS = (NEVER_PASSED, SOMETIMES, NOT_RUN, EARLIER)


@dataclass(frozen=True)
class Outcome:
    """One recorded result of a case: whether it passed, on which version, and its place in the log."""
    ok: bool
    version: str
    at: int


@dataclass(frozen=True)
class Due:
    """A case to run, the group it is in and the reason in plain words."""
    case_id: str
    group: str
    why: str


History = Dict[str, List[Outcome]]


def case_digest(case: Dict[str, Any]) -> str:
    """What identifies a case as written, so that its history survives a change to the other cases of its file."""
    return hashlib.sha256(json.dumps(case, sort_keys=True, default=str).encode("utf-8")).hexdigest()[:10]


def passes_needed(history: Sequence[Outcome]) -> int:
    """How many passes in a row settle a case with this history: one when it never failed, else two, and more when it passed and failed on one version."""
    last_failure = max((i for i, o in enumerate(history) if not o.ok), default=None)
    if last_failure is None:
        return 1
    version = history[last_failure].version
    after = history[last_failure + 1:]
    if not after or after[0].version != version:
        return PASSES_AFTER_FAILURE
    same = [o.ok for o in history if o.version == version]
    changed_sides = sum(a != b for a, b in zip(same, same[1:]))
    return min(PASSES_AFTER_FAILURE + changed_sides, MOST_PASSES)


def passes_in_a_row(history: Sequence[Outcome]) -> int:
    count = 0
    for outcome in reversed(history):
        if not outcome.ok:
            break
        count += 1
    return count


def due(case_id: str, history: Sequence[Outcome], is_current: Callable[[str], bool]) -> Optional[Due]:
    """Why the case is run next, or ``None`` when it is settled."""
    if not history:
        return Due(case_id, NOT_RUN, "it has not been run yet")
    passed, failed = sum(o.ok for o in history), sum(not o.ok for o in history)
    if not passed:
        return Due(case_id, NEVER_PASSED, f"it has never passed (failed {failed} of {failed} runs)")
    row, needed = passes_in_a_row(history), passes_needed(history)
    if row < needed:
        return Due(case_id, SOMETIMES, f"it fails sometimes (passed {passed} of {len(history)} runs) and has {row} of the {needed} passes in a row it needs")
    if not is_current(history[-1].version):
        return Due(case_id, EARLIER, "its last pass was on an earlier version of the implementation")
    return None


class TierPlan:
    """The cases of one tier, their history, and the order to run them in. Iterating yields the next case until none is due; ``heard`` tells the
    plan how it went, so a case that passes is asked for again only when it needs another pass."""

    def __init__(self, cases: Sequence[Dict[str, Any]], history: History, version: str, is_current: Callable[[str], bool],
                 say: Callable[[str], None] = lambda text: None, recheck: bool = True):
        self.cases = {str(c["id"]): c for c in cases}
        self.history: History = {cid: list(history.get(cid, [])) for cid in self.cases}
        self.version, self.is_current, self.say, self.recheck = version, is_current, say, recheck
        self.clock = max((o.at for found in self.history.values() for o in found), default=0)
        self.passed_over: set = set()      # failed in this run without ending it: still unsolved, and not handed out again before a fix

    def all_due(self) -> List[Due]:
        """Every case that is not settled, in the order to run them (the recheck of earlier passes included, whether or not it may run now)."""
        place = {cid: i for i, cid in enumerate(self.cases)}

        def order(item: Due) -> Tuple:
            history = self.history[item.case_id]
            latest = -history[-1].at if history else 0
            within = {NEVER_PASSED: (0, latest), SOMETIMES: (int(history[-1].ok) if history else 0, latest),
                      EARLIER: (int(all(o.ok for o in history)), 0)}.get(item.group, (0, 0))
            return (GROUPS.index(item.group), *within, place[item.case_id])
        return sorted((d for cid in self.cases if (d := due(cid, self.history[cid], self.is_current))), key=order)

    def next_due(self) -> List[Due]:
        """What may run now: ``all_due`` without the recheck when it is held back."""
        return [d for d in self.all_due() if (self.recheck or d.group != EARLIER) and d.case_id not in self.passed_over]

    def ordered(self) -> List[Dict[str, Any]]:
        """Every case once, the due ones first and in order, for a run that covers the whole tier."""
        first = [d.case_id for d in self.all_due()]
        return [self.cases[cid] for cid in first + [cid for cid in self.cases if cid not in set(first)]]

    def heard(self, row: Dict[str, Any]) -> None:
        self.clock += 1
        self.history[str(row["id"])].append(Outcome(bool(row.get("ok")), self.version, self.clock))
        if not row.get("ok") and not row.get("halts", True):
            self.passed_over.add(str(row["id"]))

    def __iter__(self) -> Iterator[Dict[str, Any]]:
        while found := self.next_due():
            self.say(f"Next: {found[0].case_id}, because {found[0].why}")
            yield self.cases[found[0].case_id]

    def unsolved(self) -> List[str]:
        """The cases that failed and have not passed as often as they need to since."""
        return [d.case_id for d in self.all_due() if d.group in (NEVER_PASSED, SOMETIMES)]

    def settled(self) -> List[str]:
        waiting = {d.case_id for d in self.all_due()}
        return [cid for cid in self.cases if cid not in waiting]

    def passing(self) -> List[str]:
        return [cid for cid, found in self.history.items() if found and found[-1].ok]

    def describe(self) -> str:
        """How many cases are in each group, in the order they run."""
        found = self.all_due()
        counts = [(group, sum(d.group == group for d in found)) for group in GROUPS]
        parts = [f"{n} {group}" for group, n in counts if n] + [f"{len(self.cases) - len(found)} settled"]
        return f"{amount(len(self.cases), 'case')}: {', '.join(parts)}"


def named(ids: Sequence[str], shown: int = 8) -> str:
    return ", ".join(ids[:shown]) + (f" and {len(ids) - shown} more" if len(ids) > shown else "")


def survey_refused(plan: TierPlan) -> str:
    """Why running every case past its failures teaches less now than fixing what is known, or an empty string when a survey can pay."""
    if known := plan.unsolved():
        return f"{amount(len(known), 'case')} failed and are not solved yet ({named(known)}), so there is something to fix before looking for more"
    wanted = min(SURVEY_PASSES, len(plan.cases) // 2)
    if len(plan.passing()) < wanted:
        return (f"only {amount(len(plan.passing()), 'case')} pass so far and a survey waits for {wanted}: the first failures often share one cause, "
                "which a single case shows")
    return ""
