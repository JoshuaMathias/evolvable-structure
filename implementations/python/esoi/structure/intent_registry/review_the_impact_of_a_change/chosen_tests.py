"""Which tests are worth their time when somebody starts all of them: first those that ran what changed, then those that together run the most of everything else.

It rests on what each test was seen to run (``pytest_hook`` notes it during the runs that happen anyway), never on one full run: a test nobody has seen yet takes its turn in the
time that is left, so what is known grows with every run. It can miss a fault that all tests would have found; a test that fails is always run again until it passes."""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Set, Tuple

SECONDS = 600.0      # of tests, added up; several processes finish sooner
UNSEEN = 1.0         # the seconds a test is taken to need while hardly any was seen; after that, the average of those seen
OTHERS = 0.3         # the share of the time kept for tests that did not run the change, or that nobody has seen: what is known has to grow
ENOUGH = 20          # so many seen tests give an average
STORE = ".esoi_cache/tests_ran.json"


@dataclass
class Seen:
    """What one test ran: the functions and files of the project (``file::function`` or ``file``), how long it took and whether it passed."""
    seconds: float
    ran: Set[str] = field(default_factory=set)
    passed: bool = True


@dataclass
class Choice:
    """The tests to run, and the numbers the one line about them says."""
    tests: List[str]
    changed: int = 0           # chosen because they ran what changed
    unseen: int = 0            # chosen because nobody has seen yet what they run
    others: int = 0            # the spread over everything else
    left_out: int = 0
    unreached: List[str] = field(default_factory=list)    # changed files that no test was seen to run


def load(root: Path) -> Dict[str, Seen]:
    """What is known of the tests; nothing when there is no store or it can't be read."""
    try:
        kept = json.loads((root / STORE).read_text(encoding="utf-8"))
        names = kept["names"]
        return {test: Seen(seconds, {names[i] for i in ran}, passed) for test, (seconds, ran, passed) in kept["tests"].items()}
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        return {}


def save(root: Path, seen: Dict[str, Seen]) -> None:
    names = sorted({one for s in seen.values() for one in s.ran})
    number = {name: i for i, name in enumerate(names)}
    path = root / STORE
    path.parent.mkdir(parents=True, exist_ok=True)
    fresh = path.with_suffix(".new")
    fresh.write_text(json.dumps({"names": names, "tests": {t: [round(s.seconds, 3), sorted(number[r] for r in s.ran), s.passed] for t, s in seen.items()}}), encoding="utf-8")
    fresh.replace(path)


def unseen_seconds(seen: Dict[str, Seen]) -> float:
    """What a test that nobody has seen is taken to need, so that a project of many quick tests runs them all from the second time on."""
    return sum(s.seconds for s in seen.values()) / len(seen) if len(seen) >= ENOUGH else UNSEEN


def expected_seconds(tests: Iterable[str], seen: Dict[str, Seen]) -> float:
    each = unseen_seconds(seen)
    return sum(seen[t].seconds if t in seen else each for t in tests)


def covering(tests: Sequence[str], seen: Dict[str, Seen], wanted: Set[str], room: float) -> Tuple[List[str], float]:
    """The tests that run the most of ``wanted`` for their time, within ``room`` seconds: what no chosen test runs yet counts first, and once everything was
    run the count begins again, so that what matters is run by several tests while there is time. Returns them with the room that is left."""
    left, chosen, open_ = [t for t in tests if seen[t].ran & wanted], [], set(wanted)
    while left:
        fitting = [t for t in left if seen[t].seconds <= room]
        if not fitting:
            break
        best = max(fitting, key=lambda t: (len(seen[t].ran & open_) / max(seen[t].seconds, 0.01), t))
        if not seen[best].ran & open_:
            if open_ == wanted:
                break
            open_ = set(wanted)
            continue
        chosen.append(best)
        left.remove(best)
        open_ -= seen[best].ran
        room -= seen[best].seconds
    return chosen, room


def choose(tests: Sequence[str], seen: Dict[str, Seen], changed: Sequence[str], seconds: float = SECONDS) -> Choice:
    """The tests to run of ``tests`` (pytest's ids, ``file::name``) after ``changed`` files, within ``seconds`` of tests added up."""
    moved = set(changed)
    first = [t for t in tests if t in seen and not seen[t].passed]
    own = [t for t in tests if t.partition("::")[0] in moved and t not in set(first)]    # in a test file that changed; a spread of them when they alone would take over half of the time
    first += own[::max(1, math.ceil(expected_seconds(own, seen) / (seconds / 2)))]
    taken, room = set(first), seconds - expected_seconds(first, seen)
    known = [t for t in tests if t in seen and t not in taken]
    touched = {one for t in known for one in seen[t].ran if one.partition("::")[0] in moved}
    kept = max(0.0, room * OTHERS)
    near, room = covering(known, seen, touched, room - kept)
    room += kept
    taken |= set(near)
    unseen = [t for t in tests if t not in seen and t not in taken]
    each = unseen_seconds(seen)
    step = max(1, round(len(unseen) * each / max(room / 2 if known else room, each, 0.001)))    # half of the room, spread over the files
    new = unseen[::step] if room > 0 else []
    taken |= set(new)
    room -= len(new) * each
    rest = [t for t in known if t not in taken]
    far, _ = covering(rest, seen, {one for t in rest for one in seen[t].ran}, room)
    taken |= set(far)
    reached = {one.partition("::")[0] for s in seen.values() for one in s.ran}
    return Choice([t for t in tests if t in taken], len(first) + len(near), len(new), len(far), len(tests) - len(taken),
                  sorted(one for one in moved if one.endswith(".py") and one not in reached and one not in {t.partition("::")[0] for t in tests}))
