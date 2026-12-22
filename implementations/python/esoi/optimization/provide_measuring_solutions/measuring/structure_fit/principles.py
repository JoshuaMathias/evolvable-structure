"""How each of the framework's thirteen principles is applied by a metric, at the least cost: a check code runs, an existing rating, or one of the two questions of ``structure-fit``.

The reduction, for each principle: (1) what does it judge: the change, the text of a specification, or a metric? (2) can code check it at no cost? (3) if not, could it ever change a decision that no
question already asked would change? If it could not, it is merged into that question. ``PRINCIPLES`` is the result and the only place it is written: a principle whose reading changes is changed here."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

BELONGS, BUILDS = "Belongs", "Builds"                                          # the two areas of the structure-fit scale
METRIC_FIT, SPECIFICATION_QUALITY = "metric-fit", "specification-quality"      # ratings that already exist, asked where they are asked today
CHANGE, SPECIFICATION, METRIC = "change", "specification", "metric"


@dataclass(frozen=True)
class Principle:
    """``checks``: rules of ``esoi check`` (they run anyway). ``rated_by``: the question or the existing scale that judges what code cannot."""
    number: int
    judges: str
    asks: str
    checks: Tuple[str, ...]
    rated_by: str


PRINCIPLES: Tuple[Principle, ...] = (
    Principle(1, CHANGE, "Does it serve the next priority, as defined by the structure?", (), BELONGS),
    Principle(2, CHANGE, "Is everything under a solution, in the place whose purpose it serves?", ("S1", "S6", "S11", "S19", "S30"), BELONGS),
    Principle(3, CHANGE, "Is there one source of truth for each thing, with a selected implementation and a metric?", ("S7", "S20"), BUILDS),
    Principle(4, METRIC, "Is the best implementation in use, by a metric that measures what its solution needs?", ("S10", "S33"), METRIC_FIT),
    Principle(5, CHANGE, "Can what was made be improved in place?", (), BUILDS),
    Principle(6, SPECIFICATION, "Does every problem have a solution, and every solution a problem and an ideal?", ("S20", "S26"), ""),
    Principle(7, METRIC, "Does the metric admit what it cannot see?", ("S62",), METRIC_FIT),
    Principle(8, CHANGE, "Does it use what exists?", ("S69",), BUILDS),
    Principle(9, CHANGE, "Is nothing written twice?", ("S18", "S29", "S57"), BUILDS),
    Principle(10, METRIC, "Do cheap tiers come before costly ones, toward the real outcome?", ("S32",), METRIC_FIT),
    Principle(11, CHANGE, "Will it be useful the next time?", (), BUILDS),
    Principle(12, SPECIFICATION, "Does each application say only what is different?", (), SPECIFICATION_QUALITY),
    Principle(13, SPECIFICATION, "Is it clear at the moment it is read?", ("S46",), SPECIFICATION_QUALITY),
)


def rated_by(name: str) -> List[int]:
    """The principles a question or scale stands for."""
    return [p.number for p in PRINCIPLES if p.rated_by == name]


def found_by_principle(findings: Iterable[str]) -> Dict[int, List[str]]:
    """The findings of ``esoi check`` (``S1 path: what is wrong``, in the words the check gives) under the principles they bear on. One finding may bear on two."""
    out: Dict[int, List[str]] = {}
    for finding in findings:
        code = finding.split(None, 1)[0].rstrip(":") if finding.strip() else ""
        for principle in PRINCIPLES:
            if code in principle.checks:
                out.setdefault(principle.number, []).append(finding)
    return out
