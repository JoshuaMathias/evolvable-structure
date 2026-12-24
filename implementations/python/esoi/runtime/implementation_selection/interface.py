"""The interface of Select implementations by context: a function declared with ``@solution``, and its implementation beside it. Importing this module runs nothing."""
from typing import Any

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.runtime.implementation_selection import lock  # noqa: F401  (re-exported: other units call this unit through its interface)
from esoi.runtime.implementation_selection.lock_command import run_lock  # noqa: F401  (re-exported: the command line calls this unit through its interface)

__all__ = ["choose_implementation", "implementation", "lock", "run_lock", "solution"]


@solution("implementation-selection", kind="event", example="structure-check")
def choose_implementation(solution_id: str) -> Any:
    """The implementation that serves a solution of the calling project now, and the layer of the cascade that chose it."""


@implementation("implementation-selection", "declarations")
def declarations(solution_id: str) -> Any:
    """The runtime cascade of ``esoi.runtime.implementation_selection.declare``: call, context, environment, deployment, then the specifications' default."""
    from esoi.runtime.implementation_selection import selection_cascade
    return selection_cascade.choose(solution_id)
