"""The interface of Weighing: a Protocol declared with ``@solution`` and the three arms this solution ships. Importing this module runs nothing."""
from typing import Any, Dict, Mapping, Protocol, Sequence, runtime_checkable

from esoi.optimization.measurement_harness.weighing import priorities_to_weights, outcome_fitted, stated_priorities
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["priorities_to_weights", "outcome_fitted", "stated_priorities"]


@solution("weighing-metric-parts", kind="event", entry="weigh",
          example={"parts": ["accuracy", "cost", "time"],
                  "evidence": {"ideal_ids": ["i1", "i2"], "serves": {"accuracy": ["i1", "i2"], "cost": ["i2"], "time": ["i1"]}}})
@runtime_checkable
class Weighing(Protocol):
    """The weights, summing to 1, with the source that says how they were decided, for the named parts of a solution's metric."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]: ...


@implementation("weighing-metric-parts", "stated-priorities")
class StatedPriorities:
    """The owner's pairwise comparisons (or rank) of the parts, turned into weights with a consistency check."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
        return stated_priorities.weigh(parts, evidence)


@implementation("weighing-metric-parts", "priorities-to-weights")
class PrioritiesToWeights:
    """Weights from how many of the solution's ideals each part serves."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
        return priorities_to_weights.weigh(parts, evidence)


@implementation("weighing-metric-parts", "outcome-fitted")
class OutcomeFitted:
    """Weights fitted from recorded results against a real outcome."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
        return outcome_fitted.weigh(parts, evidence)
