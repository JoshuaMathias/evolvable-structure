"""The interface of Specification Writing: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Callable, Dict, List, Protocol, Sequence, Tuple, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.understanding.specification_writing import learning

METRIC_ID = "metric-specification-quality"


@solution("specification-writing", kind="event", entry="describe", example=".")
@runtime_checkable
class SpecificationWriting(Protocol):
    """Rating one specification of any type against its owner's intent, on the one scale every specification type shares."""

    def describe(self, project: str) -> Dict[str, Any]: ...

    def brief(self, config: Any, spec_id: str, owner_words: str = "", perspective: str = "", field: str = "") -> str: ...


def describe(project: str) -> Dict[str, Any]:
    """How many of a project's specifications have a rating on the root metric, and how many of those pass."""
    from esoi.optimization.leaderboard import tier_one
    from esoi.structure.intent_registry import intents
    from esoi.structure.intent_registry.registry import load_project
    config, _ = load_project(project)
    with intents.one_state(config):    # it judges every rated specification, and they ask much the same of the project
        return ratings_that_pass(config, tier_one.read_ratings(config))


def ratings_that_pass(config: Any, ratings: Sequence[Dict[str, str]]) -> Dict[str, Any]:
    """``describe`` for a project that is loaded."""
    rated = sorted({r.get("impl", "") for r in ratings if r.get("metric_id") == METRIC_ID})
    judge = judging(config)    # the results are read once for all of them
    return {"rated": len(rated), "passing": sum(1 for spec_id in rated if judge(spec_id)[0])}


def brief(config: Any, spec_id: str, owner_words: str = "", perspective: str = "", field: str = "") -> str:
    """What a rater or a writer needs: the specification, its links, the template's questions for its type, the owner's words, the scale, and what the owner's
    corrections of earlier AI text teach (``learning.py``). With ``field``, the brief is for writing that field: its template prompt, the author's confirmed
    example, the nearest correction and the lesson."""
    from esoi.optimization.leaderboard import tier_one
    return tier_one.brief(config, METRIC_ID, spec_id, owner_words=owner_words, perspective=perspective, field=field)


def rate(config: Any, spec_id: str, given: Sequence[Tuple[object, str]], judge: str = "ai", role: str = "owner", by: str = "",
         blind: bool = False, perspective: str = "", **more: Any) -> Dict[str, str]:
    """Record one rating of the specification: ``(level, reason)`` per question of the scale, never a number. ``perspective`` is the intent whose owner
    the rater acts as (blank: the specification's own intent)."""
    from esoi.optimization.leaderboard import tier_one
    return tier_one.record(config, METRIC_ID, spec_id, given, judge=judge, role=role, by=by, blind=blind, perspective=perspective, **more)


def judging(config: Any) -> Callable[[str], Tuple[bool, str]]:
    """What says of a specification whether the judgement that counts passes the scale (or is the owner's choice), and why not."""
    from esoi.optimization.leaderboard import tiers
    cascade, why = tiers.load_cascade(config, "specification-writing", None)
    if cascade is None:
        return lambda spec_id: (False, why)
    index = next(i for i, stage in enumerate(cascade.stages) if stage.idea)
    return lambda spec_id: tiers.tier_one_passed(cascade, spec_id, index)


def passes(config: Any, spec_id: str) -> Tuple[bool, str]:
    """Whether the judgement that counts passes the scale (or is the owner's choice), and why not."""
    return judging(config)(spec_id)


@implementation("specification-writing", "rate-and-rewrite")
class RateAndRewrite:
    """The writer is shown what the owner's corrections teach about a field, rates each specification from a brief on the metric's three questions
    (tier 1 of the Implementation Leaderboard) and rewrites; the corrections a person makes are the cases its raters are checked against."""

    def guide(self, config: Any, kind: str, field: str) -> List[str]:
        """What the owner's corrections teach about writing one field of one specification type: the example, the nearest correction and the lesson."""
        return learning.guide(config, kind, field)

    def calibrate(self, config: Any) -> Tuple[List[str], bool]:
        """The offline check of raters against the owner's corrections."""
        return learning.calibrate(config)

    def describe(self, project: str) -> Dict[str, Any]:
        return describe(project)

    def brief(self, config: Any, spec_id: str, owner_words: str = "", perspective: str = "", field: str = "") -> str:
        return brief(config, spec_id, owner_words, perspective, field)

    def rate(self, config: Any, spec_id: str, given: Sequence[Tuple[object, str]], **more: Any) -> Dict[str, str]:
        return rate(config, spec_id, given, **more)

    def passes(self, config: Any, spec_id: str) -> Tuple[bool, str]:
        return passes(config, spec_id)
