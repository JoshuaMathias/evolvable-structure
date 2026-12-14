"""The interface of ImplementationSelecting: a Protocol declared with ``@solution``, and the arms this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.runtime.assemble_by_name.lazy_need import Lazy
from esoi.optimization.leaderboard.interface import Leaderboarding
from esoi.structure.intent_registry.interface import IntentRegistering
from esoi.runtime.implementation_selection import lock  # noqa: F401  (re-exported: other units call this unit through its interface)
from esoi.runtime.implementation_selection.lock_command import run_lock  # noqa: F401  (re-exported: the command line calls this unit through its interface)

__all__ = ["ImplementationSelecting", "implementation", "lock", "run_lock", "solution"]


@solution("implementation-selection", kind="event", entry="choose", example="structure-check")
@runtime_checkable
class ImplementationSelecting(Protocol):
    """The implementation that serves a solution of the calling project now, and the layer of the cascade that chose it."""

    def choose(self, solution_id: str) -> Any: ...


@implementation("implementation-selection", "declarations")
class Declarations:
    """The runtime cascade of ``esoi.runtime.implementation_selection.declare``: call, context, environment, deployment, then the specifications' default.

    Two uses are declared as needs, each taken on first use only: the intent registry, which holds the default the last layer reads,
    and the leaderboard (Cascading comparison), whose verdict and p-value ``lock`` stores beside each pinned arm (``lock.specs_evidence``
    reaches it through the leaderboard's interface)."""

    def __init__(self, registry: Lazy[IntentRegistering], leaderboard: Lazy[Leaderboarding]):
        self.registry = registry
        self.leaderboard = leaderboard

    def choose(self, solution_id: str) -> Any:
        from esoi.runtime.implementation_selection import selection_cascade
        return selection_cascade.choose(solution_id)
