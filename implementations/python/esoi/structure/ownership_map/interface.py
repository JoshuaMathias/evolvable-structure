"""The interface of OwnershipMapping: a Protocol declared with ``@solution``, and the arms this solution ships beside it. Importing this module runs nothing."""
from typing import Dict, List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.registry import load_project
from esoi.structure.intent_registry.tables import ids

__all__ = ["OwnershipMapping"]


@solution("ownership-map", kind="evaluate", entry="unowned", example=".")
@runtime_checkable
class OwnershipMapping(Protocol):
    """The files of the project that no component owns, the solutions each part serves, and the parts that exist for each solution."""

    def unowned(self, project: str) -> List[str]: ...

    def by_solution(self, project: str) -> Dict[str, List[str]]: ...


def solutions_by_component(rows: List[Dict[str, str]]) -> Dict[str, List[str]]:
    """``{component id: the solution ids its row lists}``."""
    return {row.get("component_id", ""): ids(row.get("solutions", "")) for row in rows}


def parts_by_solution(owners: Dict[str, List[str]], components: List[Dict[str, str]]) -> Dict[str, List[str]]:
    """``{solution id: the parts (files) that exist for it}``: each file is listed under every solution of every component that owns it.
    A solution that appears in a component row but owns no file is listed with no parts; the lists are sorted."""
    serves = solutions_by_component(components)
    out: Dict[str, List[str]] = {sid: [] for solutions in serves.values() for sid in solutions}
    for part, owning in sorted(owners.items()):
        for sid in sorted({sid for component in owning for sid in serves.get(component, [])}):
            out[sid].append(part)
    return dict(sorted(out.items()))


@implementation("ownership-map", "component-rows")
class ComponentRows:
    """The path patterns of the components table: which component owns each file, and which solutions each component serves."""

    def unowned(self, project: str) -> List[str]:
        from esoi.structure.structure_check.interface import build_context
        cfg, found = load_project(project)
        return sorted(name for name, owners in build_context(cfg).owners.items() if not owners)

    def by_solution(self, project: str) -> Dict[str, List[str]]:
        """For each solution the components list, the files that exist for it (see ``parts_by_solution``)."""
        from esoi.structure.structure_check.interface import build_context
        cfg, found = load_project(project)
        return parts_by_solution(build_context(cfg).owners, found.components)
