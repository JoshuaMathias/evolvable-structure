"""Apply a solution to an intent, read from a repository's own files: the lookup, scopes and containing parameters of ``applied_solutions.csv`` rows.

``applied`` resolves rows against any ``lookup``; this module builds the one a repository needs: ``@<library>/<id>`` through the libraries ``esoi.toml`` names
under ``[adopts]`` (chains followed by ``resolve.follow``), ``@esoi/<id>`` from the installed package, and ``@intent:<intent>/<id>`` from the repository's own
intent tree. A repository's libraries are git checkouts, so no older version of a solution can be read: ``RepoLookup.knows_versions`` is False and a pinned
version is not checked. Standard library only.
"""
from __future__ import annotations

from typing import Any, List, Mapping, Optional

from esoi.structure.intent_registry import interface_items
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.library_adoption import applied
from esoi.structure.library_adoption.applied import Applied, IntentScope, Origin, OriginError
from esoi.structure.library_adoption.resolve import Libraries, follow


class RepoLookup:
    """The lookup of a repository's ``applied_solutions.csv`` rows (see the module text)."""
    knows_versions = False

    def __init__(self, libraries: Libraries, registry: Registry) -> None:
        self.libraries, self.registry = libraries, registry

    def __call__(self, origin: Origin, version: str = "") -> Optional[Mapping[str, Any]]:
        if origin.kind == "esoi":
            return applied.package_lookup(origin, version)
        if origin.kind == "intent":
            return next((r for r in self.registry.every_solution() if r.get("solution_id") == origin.solution_id and r.get("intent_id") == origin.owner), None)
        library = self.libraries.get(origin.owner)
        if library.error:
            raise OriginError(library.error)
        row = library.solution(origin.solution_id)
        if row is None:
            raise OriginError(f"the library {origin.owner} has no solution {origin.solution_id}")
        found = follow(self.libraries.of(library), row)
        if found.error or found.row is None:
            raise OriginError(found.error)
        return found.row


def scope_of(registry: Registry, intent_id: str) -> IntentScope:
    """What the intent holds: its own problems, ideals and solutions, and the solutions it applies (its applied rows of kind ``solution``)."""
    problems = frozenset(r.get("problem_id", "") for r in registry.problems if r.get("intent_id", intent_id) == intent_id)
    ideals = frozenset(r.get("ideal_id", "") for r in registry.ideals if r.get("intent_id", intent_id) == intent_id)
    solutions = frozenset(r.get("solution_id", "") for r in registry.every_solution() if r.get("intent_id", intent_id) == intent_id)
    taken = frozenset(r.get("applied_id", "") for r in registry.applied if r.get("intent_id") == intent_id and r.get("kind", "solution") == "solution")
    return IntentScope(problems, ideals, solutions | taken)


def containing_parameters(registry: Registry, intents_by_id: Mapping[str, Any], intent_id: str) -> Optional[List[str]]:
    """The parameter names of the solution that contains the intent (the solution its ``implements`` cell names), None when it has none or free text."""
    intent = intents_by_id.get(intent_id)
    implements = (intent.row.get("implements", "") if intent is not None else "").partition(":")[0].strip()
    row = next((r for r in registry.every_solution() if r.get("solution_id") == implements), None) if implements else None
    items = interface_items.parse(row.get("parameters", "")) if row is not None else None
    return None if items is None else [i.name for i in items]


def resolve_all(libraries: Libraries, registry: Registry, intents_by_id: Mapping[str, Any]) -> List[Applied]:
    """Every applied row of the repository resolved (the code view and the rule S70 read these)."""
    lookup = RepoLookup(libraries, registry)
    out: List[Applied] = []
    for row in registry.applied:
        intent_id = row.get("intent_id", "")
        out.append(applied.apply_solution(row, lookup, scope_of(registry, intent_id), containing_parameters(registry, intents_by_id, intent_id),
                                          applier_owns_origin=True, check_version=False))
    return out
