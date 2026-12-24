"""The settings of a solution, found without its author having to know them. What says something, in this order:

1. the solution's own declaration (``@solution(..., keep="never")``), which decides;
2. the solution it specializes, and what that one specializes, the nearest first (the ``specializes`` cell of its specification), then the approaches its implementation in use applies
   (among the dependencies of that implementation) and what those specialize;
3. its tags, and those of all of these (the ``settings`` column of the project's ``tags.csv`` beside its standards, such as ``keep=never``);
4. what its code reaches: anything that isn't known to give the same each time (``rests_on``), such as the clock, a file, another package, or an object that is not plain data;
5. the default.

The second to the fourth can only add caution: any of them that says ``never`` is followed, so a general solution or a tag can't hide what the code plainly does. Only the solution's own
declaration takes caution away.

``Setting.why`` says which one it was, and ``esoi select SOLUTION`` shows it. Code is read, never run, up to the interfaces of other solutions and within its own package.

``keep`` says whether an answer may be reused: ``always`` for one that depends only on what it is given, ``never`` for one that can vary or that changes something."""
from __future__ import annotations

import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterator, List, NamedTuple, Set, Tuple

from esoi.runtime.implementation_selection import selection_cascade, selection_registry
from esoi.structure.intent_registry.tables import ids, nearest_first

DEFAULTS = {"keep": "always"}
CAUTIOUS = {"keep": "never"}
VALUES = {"keep": ("always", "never")}   # every setting there is, with the values it can have
READ: Dict[Any, str] = {}   # one function or class -> what in its own body can vary


class Setting(NamedTuple):
    value: str
    why: str


def setting(name: str, solution_id: str, scope: str, target: Any = None) -> Setting:
    """The value of one setting of a solution, and where it came from. ``target`` is the implementation that runs."""
    kinds = list(chain(solution_id, scope))
    applied = applied_among(kinds)

    def how_reached(sid: str) -> str:
        return "applies" if sid in applied else "specializes"

    said = [(getattr(selection_registry.REGISTRY.get((where, sid)), name, ""), "declared" if sid == solution_id else f"it {how_reached(sid)} {sid}, which declares it") for sid, where in kinds]
    if said[0][0]:
        return Setting(*said[0])
    said += [(value, f"the tag {tag}" + ("" if sid == solution_id else f" of {sid}, which it {how_reached(sid)}")) for sid, where in kinds for tag, value in tagged(name, sid, where)]
    found = varying(target) if name == "keep" and target is not None else ""
    said += [(CAUTIOUS[name], f"its code uses {found}")] if found else []
    return next((Setting(*one) for one in said if one[0] == CAUTIOUS[name]), Setting(DEFAULTS[name], "the default"))


def applied_among(kinds: List[Tuple[str, str]]) -> Set[str]:
    """Those of a chain that were reached by applying an approach: the approaches themselves and what they specialize."""
    found: Set[str] = set()
    for sid, where in kinds:
        said = facts(sid, where)
        found.update(cell.rpartition("/")[2] for cell in ids(said.get("applies", "")) + (ids(said.get("specializes", "")) if sid in found else []))
    return found


def chain(solution_id: str, scope: str) -> Iterator[Tuple[str, str]]:
    """The solution, all it specializes and the approaches applied in making it, the nearest first, each with its scope."""
    def above(one: Tuple[str, str]) -> List[Tuple[str, str]]:
        said = facts(*one)
        named = [cell[1:].partition("/") if cell.startswith("@") else (one[1], "/", cell) for cell in ids(said.get("specializes", "")) + ids(said.get("applies", ""))]
        return [(base, where) for where, _, base in named]
    return nearest_first((solution_id, scope), above)


def tagged(name: str, solution_id: str, scope: str) -> List[Tuple[str, str]]:
    return [(tag, value) for tag, key, value in facts(solution_id, scope).get("tag_settings", ()) if key == name]


def facts(solution_id: str, scope: str) -> Dict[str, Any]:
    """What the specifications (or the snapshot of an installed package) say about a solution that settings follow from."""
    try:
        project = selection_cascade.project_for(solution_id, os.environ, scope)
    except Exception:   # specifications that can't be read say nothing; the call itself reports them
        return {}
    if project is None:
        return {}
    return kinds_of(project).get(solution_id) or {k: v for k, v in project.snapshot.get(solution_id, {}).items() if k in ("specializes", "applies", "tag_settings")}


def kinds_of(project: Any) -> Dict[str, Dict[str, Any]]:
    """``facts_of`` a loaded project, worked out when first asked for: finding tags is a solution itself, so it can only run once the project is loaded."""
    if project.kinds is None:
        project.kinds = {}    # what finding the tags asks about its own project meanwhile
        project.kinds = facts_of(project.specifications, project.config.root) if project.specifications is not None else {}
    return project.kinds


def facts_of(registry: Any, root: Path) -> Dict[str, Dict[str, Any]]:
    """The same for every solution of a project, from its specifications, its tag table and the files of its implementations; a solution that says nothing is left out. The tags are found and
    applied by the solutions for that, so whichever implementation finds them, what they set follows."""
    from esoi.structure.intent_registry.tables import ids, stated
    from esoi.understanding.risk_tags.interface import apply_tags, find_tags
    from esoi.understanding.spec_search.standards_nav import load_tags
    table = {name: tag for name, tag in load_tags(root).items() if tag.settings}
    files: Dict[str, Dict[str, str]] = {}
    for spec in registry.implementations if any(tag.applies_when for tag in table.values()) else ():
        held = files.setdefault(spec.get("solution_id", ""), {})
        held.update({name: (root / name).read_text(encoding="utf-8", errors="ignore") for one in ids(spec.get("artifacts", "")) if (name := one.split("::")[0].split(" | ")[0].strip()).endswith(".py")
                     and (root / name).is_file()})
    out: Dict[str, Dict[str, Any]] = {}
    for row in map(stated, registry.every_solution()):    # what it inherits is followed along the chain, so each setting says whose it is
        said: Dict[str, Any] = {name: row[name].strip() for name in ("specializes", "applies") if (row.get(name) or "").strip()}
        found = [list(one) for one in apply_tags(find_tags([row], files.get(row.get("solution_id", ""), {}), table), table, ()).settings] if table else []
        if found:
            said["tag_settings"] = found
        if said:
            out[row.get("solution_id", "")] = said
    return out


def varying(target: Any) -> str:
    """The first thing the code of an implementation uses that may make its answer differ, with where; empty when all it uses is known to give the same each time (``rests_on``)."""
    from esoi.runtime.assemble_by_name.needs_by_call import Unfollowed, code_used, values_used
    from esoi.runtime.implementation_selection.rests_on import DECLARING, foreign_class, handlers_of, what_may_differ
    from esoi.runtime.run_a_solution_flow.kept_values import can_keep
    target = target if inspect.isclass(target) or inspect.isfunction(target) else getattr(target, "func", None) or type(target)
    if handlers_of(target):
        return f"handlers that are picked by type while running ({target.__qualname__})"
    for one in code_used(target, DECLARING) or [target]:
        if one not in READ:
            READ[one] = what_may_differ(one)
        if READ[one]:
            return READ[one]
    for place, value in values_used(target, DECLARING):    # plain data is compared by what it holds; anything else could change without a sign
        if isinstance(value, Unfollowed):
            return f"a whole module, whose values it picks while running ({place})"
        if not can_keep(value):
            return f"a {type(value).__name__} that may change ({place})"
        if other := foreign_class(value, target.__module__.split(".")[0]):
            return f"another package, {other.__module__.split('.')[0]} ({place} is a {other.__name__})"
    return ""
