"""The assembled system a call runs inside: a call of a solution made anywhere beneath it runs the part that system was built with.

A call of a solution looks here first (``esoi.runtime.implementation_selection.declare.Solution``). Outside every system it goes through the selection cascade,
as before. A thread starts outside every system; give it the caller's context (``contextvars.copy_context().run``) to stay inside."""
from __future__ import annotations

import functools
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any, Callable, Iterator, Optional

RUNNING: ContextVar[Optional[Any]] = ContextVar("esoi_running_system", default=None)   # the wiring of the innermost system, see assemble_by_name.wiring

RECORDER: ContextVar[Optional[Any]] = ContextVar("esoi_flow_recorder", default=None)   # the run of a flow function, which records the calls its function makes (run_a_solution_flow.flow_function)


def part_for(scope: str, solution_id: str) -> Optional[Callable[..., Any]]:
    """The part of the running system that answers a call of the solution, or None when no system runs or the solution isn't one of its own."""
    wiring = RUNNING.get()
    return None if wiring is None else wiring.part_for(scope, solution_id)


@contextmanager
def inside(wiring: Any) -> Iterator[None]:
    """Everything called inside the block runs on the parts of ``wiring``."""
    token = RUNNING.set(wiring)
    try:
        yield
    finally:
        RUNNING.reset(token)


def bound(function: Callable[..., Any], wiring: Any) -> Callable[..., Any]:
    """``function``, always run inside ``wiring``, whoever calls it. It keeps the function's own name, also when options are already filled in."""
    @functools.wraps(function.func if isinstance(function, functools.partial) else function, updated=())
    def run(*args: Any, **kwargs: Any) -> Any:
        with inside(wiring):
            return function(*args, **kwargs)
    return run
