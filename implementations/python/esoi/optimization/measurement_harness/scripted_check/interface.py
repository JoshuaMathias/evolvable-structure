"""The interface of ScriptedChecking: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, List, Protocol, runtime_checkable

from esoi.optimization.measurement_harness.scripted_check.expect import check
from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = []   # nothing is taken from here by name: the harness and the evaluation components read ``expect`` directly


@solution("scripted-check", kind="event", entry="problems", example={"out": {"n": 1}, "expect": {"eq": {"n": 1}}})
@runtime_checkable
class ScriptedChecking(Protocol):
    """The problems a case's output has against what the case expects (none when it keeps its promise)."""

    def problems(self, case: Dict[str, Any]) -> List[str]: ...


@implementation("scripted-check", "expect-checks")
class ExpectChecks:
    """The case's ``expect`` checks run on its ``out`` with no model."""

    def problems(self, case: Dict[str, Any]) -> List[str]:
        return check(case["out"], case["expect"])
