"""The interface of SecondReading: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.optimization.leaderboard.second_reading import agreement
from esoi.optimization.leaderboard.second_reading.agreement import bootstrap_interval, weighted_kappa
from esoi.runtime.implementation_selection.declare import implementation, solution


__all__ = ["bootstrap_interval", "weighted_kappa"]


@solution("second-reading", kind="event", entry="agreement", example={"pairs": [[0.5, 0.5], [1, 0.75], [0.25, 0.25], [0.75, 0.75]]})
@runtime_checkable
class SecondReading(Protocol):
    """How far two readers' levels agree on the measurement-quality scale, with an interval."""

    def agreement(self, readings: Dict[str, Any]) -> Dict[str, Any]: ...


@implementation("second-reading", "kappa-bootstrap")
class KappaBootstrap:
    """``weighted_kappa`` of the pairs of levels two readers gave, with its ``bootstrap_interval``."""

    def agreement(self, readings: Dict[str, Any]) -> Dict[str, Any]:
        from esoi.optimization.leaderboard.interface import rating_scale_named_scale   # the parent's entry, read when the arm runs (it imports this interface)
        pairs, scale = [(float(a), float(b)) for a, b in readings["pairs"]], rating_scale_named_scale("measurement-quality")
        return {"kappa": weighted_kappa(pairs, scale), "interval": bootstrap_interval(pairs, scale)}
