"""Find what an id reaches in a package and its parents: a solution, or an intent with its root solution and arm."""
from __future__ import annotations

import os
from typing import Any, Optional

from esoi.runtime.assemble_by_name.entry_types import EntryError, Target
from esoi.runtime.assemble_by_name.intent_map import intent_target, packaged_map, specs_root, tree
from esoi.runtime.implementation_selection import selection_cascade, selection_registry


def packaged_target(scope: Any, target: str) -> Optional[Target]:
    """What the packaged intent map of a scope without specifications says about the id, or None."""
    packaged = packaged_map(scope) or {}
    if target in packaged.get("intents", {}):
        info = packaged["intents"][target]
        return Target(target, info["root"], "intent", info.get("arm", ""))
    return Target(target, target, "solution") if target in packaged.get("scopes", {}) else None


def specs_target(root: Any, target: str) -> Optional[Target]:
    """What the specification folder says about the id, or None."""
    found, solutions, _ = tree(root)
    if target in found:
        return intent_target(target, root)
    return Target(target, target, "solution") if target in solutions else None


def locate(assembler: Any, target: str) -> Target:
    """A solution id the Assembler (or a parent) knows, or an intent id of the package's specifications or packaged intent map."""
    assembler.prepare()
    if assembler.known_solution(target) or any(selection_registry.REGISTRY.get((one.scope, target)) for one in assembler.chain()):
        return Target(target, target, "solution")
    for one in assembler.chain():
        root = specs_root(one)
        reached = packaged_target(one, target) if root is None else specs_target(root, target)
        if reached is not None:
            return reached
    raise EntryError(f"{target!r} is neither a solution nor an intent of {assembler.scope}"
                     + "".join(f" or {p.scope}" for p in assembler.chain()[1:]) + of_this_project(target))


def of_this_project(target: str) -> str:
    """How to call it, when the id is a solution of the project in this folder and not of the package that was asked."""
    return f". It is a solution of the project here: call the implementation in use with esoi.resolve({target!r})(...)" if selection_cascade.names(target) or selection_cascade.kept_names(target, selection_cascade.project_for(target, os.environ)) else ""


def declared(assembler: Any, solution_id: str) -> Optional[selection_registry.Entry]:
    """The declaration of a solution's interface: from the modules already imported, else from those its specifications name, so a new solution needs no registering."""
    for one in assembler.chain():
        if found := with_interface(one, solution_id):
            return found
        for module in dict.fromkeys(module for (sid, _), module in one.packaged().modules.items() if sid == solution_id and module):
            one.import_arm(module)
            one.seal()
            if found := with_interface(one, solution_id):
                return found
    return None


def with_interface(one: Any, solution_id: str) -> Optional[selection_registry.Entry]:
    found = selection_registry.REGISTRY.get((one.scope, solution_id))
    return found if found is not None and found.interface is not None else None


def solution_of(assembler: Any, interface: Any) -> str:
    """The solution id an interface class (or function) was declared with ``@solution`` for."""
    for one in assembler.chain():
        for (scope, sid), entry in selection_registry.REGISTRY.items():
            if scope == one.scope and entry.interface is interface:
                return sid
    raise EntryError(f"{getattr(interface, '__name__', interface)!r} is not declared with @solution in {assembler.scope} or its "
                     "parents", code="no-entry")
