"""The interface of ParentConfirming: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.optimization.leaderboard.parent_confirmation import peer_floor
from esoi.optimization.leaderboard.parent_confirmation.peer_floor import Reading, unmet
from esoi.runtime.implementation_selection.declare import implementation, solution


__all__ = ["Reading", "peer_floor"]


@solution("parent-confirmation", kind="event", entry="unmet",
          example={"requires": "part:peer", "impl": "a", "rows": {"part": {"a": {"passed": 8, "cases": 10}, "b": {"passed": 9, "cases": 10}}}})
@runtime_checkable
class ParentConfirming(Protocol):
    """Why an arm is not held to the best arm of a parent component (an empty string when it is)."""

    def unmet(self, case: Dict[str, Any]) -> str: ...


@implementation("parent-confirmation", "peer-floor")
class PeerFloor:
    """The ``requires`` floor ``peer``: the arm's pooled pass rate must not be significantly lower than the best arm's."""

    def unmet(self, case: Dict[str, Any]) -> str:
        from esoi.optimization.leaderboard.interface import lead_requirement, stats   # the parent's entry, read when the arm runs (it imports this interface)
        required, problems = lead_requirement.parse_requires(case["requires"])
        reading = Reading(lead_requirement.target, lead_requirement.counts, lead_requirement.PEER, stats.fisher_exact_two_sided)
        return "; ".join(problems) or unmet(required, case["impl"], case["rows"], lead_requirement.PEER_ALPHA, reading)
