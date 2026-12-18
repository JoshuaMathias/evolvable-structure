"""The interface of ApplySolution: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution


__all__ = ["ApplySolution"]


@solution("apply-solution", kind="evaluate", entry="problems", example=".")
@runtime_checkable
class ApplySolution(Protocol):
    """What is wrong with the solutions that intents apply, one line each (empty when every origin resolves, every binding fits and no applied row copies what its origin says)."""

    def problems(self, project: str) -> List[str]: ...


@implementation("apply-solution", "applied-row")
class AppliedRow:
    """The applied rows of a project, each read through to its origin and checked by the code of ``esoi.structure.library_adoption.applied``."""

    def problems(self, project: str) -> List[str]:
        from esoi.structure.intent_registry import intents
        from esoi.structure.intent_registry.registry import load_project
        from esoi.structure.library_adoption.applied_repo import resolve_all
        from esoi.structure.library_adoption.resolve import Libraries
        config, registry = load_project(project)
        by_id = {each.intent_id: each for each in intents.discover(config)}
        return [f"{each.applied_id or '?'}: {line}" for each in resolve_all(Libraries(config), registry, by_id) for line in each.problems]
