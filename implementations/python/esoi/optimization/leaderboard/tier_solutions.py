"""The measuring solution of each standard tier: the question it asks in plain words, and what a stage that applies it gets unless the stage says otherwise.

``primary-use [applies=measure-primary-use]`` is a whole stage: one real case, tier 3, every case passed, from the perspective of an end user, held by an AI. A key the stage writes itself replaces the
default. What each tier asks for and how to do it is in the solution's specification (``optimization/provide_measuring_solutions/measuring/solutions.csv``)."""
from __future__ import annotations

from typing import Dict, Tuple

FINAL = 99      # the number the final tier sorts as
SCALED = 6      # the first of the tiers that share one solution
BARS = ("gate", "min-pass-rate")

TIER_SOLUTIONS: Dict[int, Tuple[str, str]] = {
    1: ("measure-idea-quality", "Is it worth trying?"),
    2: ("measure-artifact-quality", "Is the implementation itself high quality?"),
    3: ("measure-primary-use", "Does it work for its primary use case?"),
    4: ("measure-diverse-perspectives", "Does it hold for people and situations that differ?"),
    5: ("measure-comprehensive-perspectives", "Is any kind of use or any point of view left out?"),
    SCALED: ("measure-scaled-robustness", "Does it keep holding at a larger scale?"),
    FINAL: ("measure-reality", "What happens when people really rely on it?"),
}

#: The skill's numbers for each tier (principle 10): 30, 100 and 300 cases, and 90% as enough to move on.
DEFAULTS: Dict[str, Dict[str, str]] = {
    "measure-idea-quality": {"tier": "1", "kind": "idea", "scale": "default", "perspective": "intent-owner", "holder": "ai"},
    "measure-artifact-quality": {"tier": "2", "sample": "full", "real": "no", "gate": "all-pass", "perspective": "critic", "holder": "ai"},
    "measure-primary-use": {"tier": "3", "sample": "sample:1", "real": "yes", "gate": "all-pass", "perspective": "end-user", "holder": "ai"},
    "measure-diverse-perspectives": {"tier": "4", "sample": "sample:30", "real": "yes", "min-pass-rate": "0.9", "perspective": "diverse", "holder": "ai"},
    "measure-comprehensive-perspectives": {"tier": "5", "sample": "sample:100", "real": "yes", "min-pass-rate": "0.9", "perspective": "comprehensive", "holder": "ai"},
    "measure-scaled-robustness": {"tier": "6", "sample": "sample:300", "real": "yes", "min-pass-rate": "0.9", "perspective": "automated", "holder": "code"},
    "measure-reality": {"tier": "final", "sample": "full", "real": "yes", "perspective": "real-user", "holder": "human"},
}


def with_defaults(values: Dict[str, str]) -> Dict[str, str]:
    """A stage's own keys over the defaults of the tier solution it applies. A bar the stage writes replaces the default bar, whichever of the two kinds it is."""
    given = DEFAULTS.get(values.get("applies", ""), {})
    if any(bar in values for bar in BARS):
        given = {key: value for key, value in given.items() if key not in BARS}
    return {**given, **values}
