"""Dimension 1, scope: one job per solution.

Three parts, each a share of items in good order. An interface is a function or a Protocol class, and both count: an implementation written as a function
matches the parameters of its solution's interface function and does something, held as strictly as a method is. Every arm (a class decorated ``@implementation``) implements every member of the Protocol its
solution declares (scored by the share of members lacking, on a cubic curve) with matching parameters and a body that is more than a stub, under a solution id that exists, and does work of its own instead
of passing each call on to another object unchanged (``conformance.py``; a merge once left a whole family of arms off their interface, and a solution
split finer than its job is a chain of pass-through arms); a unit declares no more groups of Protocols than its budget (several unrelated Protocols in one
folder signal that it holds more than one job; layers that wrap one another count once, ``protocol_groups.py``); and the arms of one solution share one purpose, by the word-overlap measure that rule S49
reads. The specifications are read for the last part only where an ``implementations.csv`` sits beside the code. The arm checks are one part on purpose:
the dimension is a geometric mean of its parts, so a new part that most projects pass would dilute the others.
"""
from __future__ import annotations

import ast
from collections import defaultdict
from typing import Dict, List, Optional, Tuple

from esoi.structure.structure_quality.adopted import adopted_projects, installed_classes
from esoi.structure.structure_quality.conformance import (arm_problems, declared_solutions, decorator_id, function_problems, inherited_members, is_protocol, passes_through,
                                                         protocol_members, protocol_problems)
from esoi.structure.structure_quality.balance import Budgets, Dimension, from_parts, share
from esoi.structure.structure_quality.overlap import ARMS_SHARE_LITTLE, mean_overlap
from esoi.structure.structure_quality.protocol_groups import collect, group_protocols
from esoi.structure.structure_quality.project import Project, resolve_import


INTERFACE_SEVERITY = 3   # the exponent of the share of arms on their interface; stated and justified in docs/explanation/code-quality-is-structure-quality.md


def classes(project: Project):
    for module in project.modules.values():
        for node in module.walk():
            if isinstance(node, ast.ClassDef):
                yield module, node


FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)


def functions(project: Project):
    """Each function defined at the top of a module of the project."""
    for module in project.modules.values():
        for node in (module.tree.body if module.tree is not None else ()):
            if isinstance(node, FUNCTIONS):
                yield module, node


def function_interfaces(projects: list) -> Dict[str, ast.AST]:
    """The interface function of each solution declared as one, the last project winning."""
    return {sid: node for source in projects for _, node in functions(source) if (sid := decorator_id(node, "solution"))}


def function_arm_rows(project: Project, libraries: list) -> List[tuple]:
    """The rows of ``arm_rows`` for implementations written as functions of a solution whose interface is a function. A function that builds an object
    for a Protocol is left out, as before: what it returns can't be read from the code."""
    interfaces = function_interfaces([*libraries, project])
    handed = {node.name for source in [*libraries, project] for _, node in classes(source) if is_protocol(node)}
    return [(module.path, node.name, sid, function_problems(interfaces[sid], node, handed), 1)
            for module, node in functions(project) if (sid := decorator_id(node, "implementation")) in interfaces]


def collect_classes(project: Project, libraries: list):
    """Index every class of the project and its libraries, the Protocols by solution id, the plain Protocols by unit, and the project's arms."""
    protocols: Dict[str, List[ast.ClassDef]] = {}
    plain: Dict[str, List[ast.ClassDef]] = defaultdict(list)
    arms = []
    index: Dict[str, object] = {}
    adopted_index: Dict[str, object] = {}
    for source in [*libraries, project]:
        for module, node in classes(source):
            index[node.name] = node
            if source is not project:
                adopted_index[node.name] = node
            sid = decorator_id(node, "solution")
            if is_protocol(node):
                if sid:
                    protocols.setdefault(sid, []).append(node)
                elif source is project:
                    plain[module.unit].append(node)
            arm = decorator_id(node, "implementation")
            if arm and source is project:
                arms.append((module, node, arm))
    return protocols, plain, arms, index, adopted_index


def arm_rows(project: Project) -> List[tuple]:
    """Each arm with what it lacks of its solution's Protocol: ``(path, class, solution id, problems, members)``, where ``members`` is how many members the
    Protocol it was measured against declares, or 0 when the arm has none to be measured against (see ``conformance.arm_problems``). The Protocols and
    base classes of the libraries the project adopts from and of installed packages count (``adopted.py``), and a Protocol counts the members of the
    Protocols it extends; an arm whose solution id names no solution, or whose solution declares no Protocol, has that as its one problem. An arm that
    does not implement its solution's Protocol but does implement a plain Protocol (one with no ``@solution``) in its own folder is told so: the
    solution's interface was demoted beside it, the way a merge once stripped the declaration from 22 Protocols and left their arms registered."""
    libraries = adopted_projects(project)
    protocols, plain, arms, index, adopted_index = collect_classes(project, libraries)
    wanted = {getattr(b, "id", getattr(b, "attr", "")) for _, node, _ in arms for b in node.bases} - set(index)
    index.update(installed_classes(project, wanted))
    known = declared_solutions([project, *libraries], set(protocols))
    rows = []
    for module, node, sid in arms:
        if sid in protocols:
            arm_index = imported_bases(node, module, project, base_index(node, module, index, adopted_index))
            problems, members = arm_problems(node, [protocol_members(p, arm_index) for p in protocols[sid]], arm_index)
            if problems:
                problems = problems + beside_statements(node, plain[module.unit], index)
        else:
            problems, members = ["its solution declares no Protocol" if sid in known else "its solution id names no solution the project declares"], 0
        rows.append((module.path, node.name, sid, problems, members))
    return rows + function_arm_rows(project, libraries)


def base_index(arm: ast.ClassDef, module, index: Dict[str, object], adopted_index: Dict[str, object]) -> Dict[str, object]:
    """The class index an arm is read against. An arm that extends a library class of its own name (``class Serper(hub.Serper)``, the way an adopter
    re-declares a library arm under its own solution) takes that base from the library, not from itself; a base imported under another name
    (``from lib import Store as HubStore``) is read as the class it names."""
    out = index
    if any(getattr(b, "id", getattr(b, "attr", "")) == arm.name for b in arm.bases) and arm.name in adopted_index:
        out = {**out, arm.name: adopted_index[arm.name]}
    for node in module.walk():
        if isinstance(node, ast.ImportFrom):
            renamed = {a.asname: adopted_index[a.name] for a in node.names if a.asname and a.name in adopted_index and a.asname not in out}
            out = {**out, **renamed}
    return out


def imported_class(node: ast.ImportFrom, module, project: Project, wanted: set) -> Dict[str, object]:
    """The classes of other project modules that one import statement brings in under a name the arm's bases use."""
    found_classes: Dict[str, object] = {}
    resolved = resolve_import(node, module.path)
    for position, alias in enumerate(node.names):
        if alias.name not in wanted or (alias.asname or alias.name) not in wanted:
            continue
        base = resolved[0][0] if len(resolved) == 1 else resolved[position][0]
        target = project.index.get(f"{base}.{alias.name}") or project.index.get(base)
        if target in project.modules:
            for node_class in classes_named(project, project.modules[target].path, alias.name):
                found_classes[alias.asname or alias.name] = node_class
    return found_classes


def classes_named(project: Project, path: str, name: str) -> List[ast.ClassDef]:
    """The classes called ``name`` that the module at ``path`` defines."""
    return [node_class for found, node_class in classes(project) if found.path == path and node_class.name == name]


def imported_bases(arm: ast.ClassDef, module, project: Project, index: Dict[str, object]) -> Dict[str, object]:
    """The index with each base of the arm that the module imports from another module of the project read as the class of that module, so two
    classes of one name in different modules (two ``CardsMixin``) are not mixed up."""
    wanted = {getattr(b, "id", getattr(b, "attr", "")) for b in arm.bases}
    out = index
    for node in module.walk():
        if isinstance(node, ast.ImportFrom):
            out = {**out, **imported_class(node, module, project, wanted)}
    return out


def beside_statements(arm: ast.ClassDef, plain: List[ast.ClassDef], index: Dict[str, object]) -> List[str]:
    """For an arm off its solution's interface: the plain Protocols of its folder that it implements in full (they declare at least one member)."""
    methods, attributes = inherited_members(arm, index, {arm.name})
    found = [p.name for p in plain if (m := protocol_members(p, index)) and not protocol_problems(m, methods, attributes)]
    return [f"implements {', '.join(found)} beside it, a plain Protocol without the solution declaration, and not its solution's interface"] if found else []


def arms_on_interface(project: Project):
    """``(path, class, solution id, problems)`` for each arm (``arm_rows`` without the member count)."""
    return [row[:4] for row in arm_rows(project)]


def arm_severity(row: tuple) -> float:
    """How far off its interface one arm is, 0 to 1: the share of its solution's Protocol members it lacks (a stub, a missing member and a method with
    parameters that do not match each count as one lacking member). An arm with no Protocol to be measured against is wholly off."""
    problems, members = row[3], row[4]
    lacking = [p for p in problems if " " not in p or ":" in p]
    return 0.0 if not problems else (1.0 if members <= 0 else min(1.0, len(lacking) / members))


def own_module_names(project: Project, path: str) -> set:
    """The local names a module binds, by any import in it, to a module of its own unit: a call through them is the unit's own work."""
    module = project.modules[path]
    out = set()
    for node in module.walk():
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            out |= own_unit_bindings(project, module, path, node)
    return out


def own_unit_bindings(project: Project, module, path: str, node: ast.AST) -> set:
    """The local names one import binds to a module of the importing module's own unit."""
    resolved = resolve_import(node, path)
    bases = [b for b, _ in resolved] if isinstance(node, ast.Import) else [resolved[0][0]] * len(node.names)
    out = set()
    for base, alias in zip(bases, node.names):
        full = base if isinstance(node, ast.Import) else f"{base}.{alias.name}"
        target = project.index.get(full) or project.index.get(base)
        if target in project.modules and project.modules[target].unit == module.unit:
            out.add((alias.asname or alias.name).split(".")[0])
    return out


def pass_through_arms(project: Project) -> List[tuple]:
    """``(path, class, solution id, members)`` for each arm whose every public method passes its call on unchanged (see ``conformance.passes_through``)."""
    index = {node.name: node for _, node in classes(project)}
    out = []
    own: Dict[str, set] = {}
    for module, node in classes(project):
        sid = decorator_id(node, "implementation")
        if not sid:
            continue
        methods, _ = inherited_members(node, index, {node.name})
        if module.path not in own:
            own[module.path] = own_module_names(project, module.path)
        if methods and all(passes_through(fn, own[module.path]) for fn in methods.values()):
            out.append((module.path, node.name, sid, sorted(methods)))
    return out


def interface_score(conformance: Optional[float]) -> Optional[float]:
    """The score of the mean conformance of the arms (1 for an arm that implements every member of its Protocol, 0 for one that lacks them all, the
    share of members it has in between; see ``arm_severity``): ``conformance ** INTERFACE_SEVERITY``, the same cubic curve as the reuse dimension. A mean
    is linear in the arms and members, so a merge that strips the interface from a third of the arms would cost a third of one part of one dimension;
    cubed it costs 70 percent of the part (0.95 scores 0.86, 0.9 scores 0.73, 0.67 scores 0.30), so the failure the metric exists to catch is not
    outweighed by what a merge improves elsewhere."""
    return None if conformance is None else round(conformance ** INTERFACE_SEVERITY, 4)


def protocols_per_unit(project: Project) -> Dict[str, List[str]]:
    """Per folder, one name for each group of Protocols that are one job (see ``protocol_groups.py``): layered Protocols used by the same arms or
    chained by delegation or extending one another count once, Protocols that different arms implement count apart."""
    protocols, arms, extends = collect(classes(project))
    out = {unit: [members[0] for members in group_protocols(found, arms, extends)] for unit, found in protocols.items()}
    for module, node in functions(project):    # a solution declared as a function is one interface of its folder
        if decorator_id(node, "solution"):
            out.setdefault(module.unit, []).append(node.name)
    return out


def arm_purposes(project: Project) -> Dict[str, List[str]]:
    """Per solution id, the name and description of each of its arms, from every implementations.csv under the project."""
    out: Dict[str, List[str]] = defaultdict(list)
    for row in project.rows("implementations.csv"):
        out[row.get("solution_id", "")].append(" ".join([row.get("name", ""), row.get("description", "")]))
    return out


def arm_line(path: str, name: str, sid: str, problems: List[str]) -> str:
    lacking = [p for p in problems if ":" not in p and " " not in p]
    mismatched = [p for p in problems if ":" in p]
    statements = [p for p in problems if p not in lacking and p not in mismatched]
    parts = ([f"lacks {', '.join(lacking)}"] if lacking else []) + ["has " + m.replace(": ", " (", 1) + ")" for m in mismatched] + statements
    return f"{path}: arm {name} of {sid}: " + "; ".join(parts)


def measure(project: Project, budgets: Budgets) -> Dimension:
    full_rows = arm_rows(project)
    rows = [r[:4] for r in full_rows]
    off = [r for r in rows if r[3]]
    unit_protocols = protocols_per_unit(project)
    split = {u: n for u, n in unit_protocols.items() if len(n) > budgets.protocols_per_unit}
    purposes, unfocused = unfocused_purposes(project)
    hollow = pass_through_arms(project)
    severity = {(r[0], r[1]): arm_severity(r) for r in full_rows}
    severity.update({(h[0], h[1]): 1.0 for h in hollow})   # one part, so a new check does not dilute the others in the geometric mean; a pass-through arm lacks all of its own work
    parts = {"arms_on_interface": interface_score(None if not rows else round(1 - sum(severity.values()) / len(rows), 4)),
             "protocols_within_budget": share(len(unit_protocols) - len(split), len(unit_protocols)),
             "arms_share_one_purpose": share(len(purposes) - len(unfocused), len(purposes))}
    offenders = scope_offenders(off, hollow, split, unfocused)
    return from_parts("scope", parts, offenders)


def unfocused_purposes(project: Project) -> Tuple[Dict[str, List[str]], Dict[str, float]]:
    """The purposes of each solution that has three or more arms, and the mean overlap of those whose arms share little."""
    purposes = {sid: texts for sid, texts in arm_purposes(project).items() if sid and len(texts) >= 3}
    return purposes, {sid: round(mean_overlap(texts), 3) for sid, texts in purposes.items() if mean_overlap(texts) < ARMS_SHARE_LITTLE}


def scope_offenders(off: list, hollow: list, split: Dict[str, List[str]], unfocused: Dict[str, float]) -> List[str]:
    """The offender lines of the scope dimension: arms off the interface, pass-through arms, crowded units, arms of little shared purpose."""
    offenders = [arm_line(p, c, s, m) for p, c, s, m in off]
    offenders += [f"{p}: arm {c} of {s} passes every call on unchanged ({', '.join(m)}): it adds no work of its own, so the solution may be split finer than its job"
                  for p, c, s, m in hollow]
    offenders += [f"{u}: {len(n)} Protocols ({', '.join(n[:4])}) signal more than one job" for u, n in sorted(split.items(), key=lambda kv: -len(kv[1]))]
    offenders += [f"{s}: its arms share little purpose (mean overlap {v})" for s, v in unfocused.items()]
    return offenders
