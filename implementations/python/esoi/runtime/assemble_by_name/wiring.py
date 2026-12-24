"""The parts of one system while it is built and while it runs: what a call of a solution reaches inside that system."""
from __future__ import annotations

import inspect
import logging
import threading
from typing import Any, Callable, Dict, List, Optional

from esoi.runtime.implementation_selection.running_system import bound
from esoi.structure.intent_registry.interface import AssemblyError


log = logging.getLogger("esoi.runtime.assemble_by_name.assemble")


class Wiring:
    """The system's parts by solution id. The assembler fills it while it builds. ``undeclared`` lists each solution that was reached without its need
    being read from the code or declared: it is built then, from this system's own choices, so what was checked before the start did not include it."""

    def __init__(self, assembler: Any):
        self.scopes = frozenset(one.scope for one in assembler.chain())
        self.parts: Dict[str, Any] = {}
        self.build: Optional[Callable[[str], Any]] = None
        self.undeclared: List[str] = []
        self.lock = threading.RLock()

    def part_for(self, scope: str, solution_id: str) -> Optional[Callable[..., Any]]:
        """The part that answers a call, or None for a solution of another package. The choice is always this system's, never another one's."""
        if solution_id in self.parts:
            return self.parts[solution_id]
        if scope not in self.scopes:
            return None
        with self.lock:
            if solution_id not in self.parts:
                remedy = (f"its need could not be read from the code of what calls it; declare it there, @implementation(..., needs=({solution_id!r},)), "
                          "so that it is checked before the start")
                try:
                    self.build(solution_id)
                except AssemblyError as error:
                    raise AssemblyError(f"{solution_id!r} was reached while running and can't be built: {error}; {remedy}") from error
                self.undeclared.append(solution_id)
                log.warning("%s was built while the system was running: %s", solution_id, remedy)
            return self.parts[solution_id]


def enter_on_call(part: Any, wiring: Wiring) -> Any:
    """A constructed part whose public methods run inside the system, for a class whose code calls solutions."""
    for name, method in inspect.getmembers(type(part), inspect.isfunction):
        if not name.startswith("_") and not isinstance(inspect.getattr_static(type(part), name), staticmethod):
            try:
                setattr(part, name, bound(getattr(part, name), wiring))
            except (AttributeError, TypeError) as error:
                raise AssemblyError(f"{type(part).__name__} calls solutions from its methods but takes no attributes (slots or frozen), so it "
                                    "cannot be tied to its system; remedy: write it as a function, or let it take attributes") from error
    return part
