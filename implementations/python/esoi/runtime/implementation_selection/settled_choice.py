"""A choice kept between calls, so that calling a solution costs little more than calling its implementation.

Finding which implementation runs reads the configuration, the environment and what is declared, which is far more work than a small function does. The answer changes only when one of
these does, so it is kept with what it was decided from, and each call checks just that: the variables that could name another implementation, the project's specifications and what the
code declares. A choice for one call (``using``) or for a block (``override``) is never kept."""
from __future__ import annotations

import os
from typing import Any, Optional, Tuple

from esoi.runtime.implementation_selection import selection_cascade
from esoi.runtime.implementation_selection.selection_registry import OVERRIDES, PROJECTS, REGISTRY, ROOT_ENV, SNAPSHOT_ENV, Entry


class Settled:
    """The implementation a solution runs, and what that was decided from."""

    __slots__ = ("scope", "place", "entry", "declared", "names", "variables", "values", "tag", "project", "target")

    def __init__(self, scope: str, place: Tuple[str, str], entry: Entry, variables: Tuple[str, ...], tag: str, project: Any, target: Any):
        self.scope, self.place, self.entry, self.declared, self.names = scope, place, entry, len(REGISTRY), dict(entry.implementations)
        self.variables, self.values, self.tag, self.project, self.target = variables, tuple(map(os.environ.get, variables)), tag, project, target

    def holds(self) -> bool:
        return (not OVERRIDES.get() and len(REGISTRY) == self.declared and REGISTRY.get(self.place) is self.entry and PROJECTS.get(self.tag) is self.project
                and self.entry.implementations == self.names and tuple(map(os.environ.get, self.variables)) == self.values)


def settle(solution_id: str, scope: str, target: Any) -> Optional[Settled]:
    """Keep ``target`` as the choice for the solution, or None when what it was decided from can't be watched (an override, or no project that is loaded once)."""
    entry = REGISTRY.get((scope, solution_id))
    if OVERRIDES.get() or entry is None or entry.origin is None:
        return None
    project = selection_cascade.project_for(solution_id, os.environ, scope)
    tag = next((name for name, held in PROJECTS.items() if held is project), None)
    if tag is None:
        return None
    older = project.config.selection_env.get(solution_id, []) if project.config else []
    variables = (ROOT_ENV, SNAPSHOT_ENV, selection_cascade.env_name(solution_id), *([selection_cascade.env_name(solution_id, scope)] if scope else []),
                 *([older] if isinstance(older, str) else older))
    return Settled(scope, (scope, solution_id), entry, variables, tag, project, target)
