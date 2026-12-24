"""The interface of ApplySolution: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution


__all__ = ["ApplySolution"]


@solution("apply-solution", kind="evaluate", entry="problems", example=".")
@runtime_checkable
class ApplySolution(Protocol):
    """Adds a solution that exists to an intent: ``apply`` shows its question and its parameters, and keeps what is answered. ``problems`` says what is wrong with the solutions applied so far, one line
    each (empty when every origin resolves, every binding fits and no applied row copies what its origin says)."""

    def problems(self, project: str) -> List[str]: ...

    def apply(self, project: str, solution: str, intent: str, write: bool = False, **said: Any) -> Dict[str, Any]: ...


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

    def apply(self, project: str, solution: str, intent: str, write: bool = False, **said: Any) -> Dict[str, Any]:
        """The solution presented for the intent, or, with ``said`` (``answer``, ``values``, ``by``, ``certainty``: see ``apply_to_intent``), the row that holds it. ``write`` keeps the row when nothing is wrong."""
        from esoi.structure.intent_registry.registry import load_project
        from esoi.structure.library_adoption.apply_in_project import Project, as_data, use_of
        config, registry = load_project(project)
        here = Project(config, registry)
        here.intent(intent)
        one = use_of(here, intent, solution, **said)
        if write and not one.problems:
            here.keep(one)
        return as_data(one)
