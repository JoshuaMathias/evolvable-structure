"""What code uses of a package's ``__init__.py``, name by name, so that a change there counts for the code that uses what changed and for no other.

Importing any module of a package runs its ``__init__``, so counting the whole file would make every result of the package stale at every change. Most of these files only hand names
on. So a file is asked which names it takes from a package (``names_used``), and an ``__init__`` which of its statements define each name and what those use in turn (``parts_of``,
``reached``). A name it only hands on (``from .words import by_words``) leads to the module that defines it. Everything is read from the source; nothing is run."""
from __future__ import annotations

import ast
import hashlib
from pathlib import Path
from typing import Any, Dict, Iterable, List, NamedTuple, Optional, Set, Tuple

from esoi.structure.intent_registry import kept_facts
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.parsed_source import nodes_of, tree_of
from esoi.structure.intent_registry.tables import once_per_snapshot
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.import_scan import dynamic_import, import_base, relative_prefix
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import git_changes, source_digest
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.source_digest import plain, without_prose

WHOLE = "*"          # every name of a package: ``from pkg import *``, or the package itself handed to something
ASKED = "__getattr__"   # what a package answers with for a name that it doesn't define
MADE_BY = [__file__, source_digest.__file__]
Part = Dict[str, Any]   # one top-level statement: the names it ``binds``, the names it ``refs``, what it ``uses`` of other modules, its ``digest``


class Place(NamedTuple):
    """Where a dotted name leads inside the repository: a module's file (``name`` is blank), or a name of a package's ``__init__``."""
    file: Path
    name: str
    rest: Tuple[str, ...] = ()   # the steps of the dotted name after that


def bound_modules(nodes: Iterable[ast.AST], base: Optional[List[str]]) -> Dict[str, str]:
    """``{name in the file: the dotted name it stands for}`` of every import among the nodes."""
    out: Dict[str, str] = {}
    for node in nodes:
        if isinstance(node, ast.Import):
            for alias in node.names:
                out[alias.asname or alias.name.split(".")[0]] = alias.name if alias.asname else alias.name.split(".")[0]
        elif isinstance(node, ast.ImportFrom):
            out.update({alias.asname or alias.name: dotted for alias, dotted in from_targets(node, base)})
    return out


def from_targets(node: ast.ImportFrom, base: Optional[List[str]]) -> List[Tuple[ast.alias, str]]:
    """Each name of a ``from ... import ...`` with the dotted name it stands for; none when the import climbs out of the search roots."""
    prefix = relative_prefix(node.level, base)
    if prefix is None:
        return []
    start = prefix + ([node.module] if node.module else [])
    return [(alias, ".".join([*start, alias.name])) for alias in node.names]


def chain_of(node: ast.AST) -> List[str]:
    """``["pkg", "words", "split"]`` for ``pkg.words.split``; empty for an expression that doesn't start at a name."""
    rest: List[str] = []
    while isinstance(node, ast.Attribute):
        rest.append(node.attr)
        node = node.value
    return [node.id, *reversed(rest)] if isinstance(node, ast.Name) else []


def names_used(nodes: Iterable[ast.AST], base: Optional[List[str]], bound: Dict[str, str]) -> Set[str]:
    """The dotted names the nodes take from imported modules: ``pkg.words.split`` for an import of that name, and with ``.*`` at the end where the name itself is used, since what is used
    may be a whole package."""
    nodes = list(nodes)
    out: Set[str] = {dotted for node in nodes if isinstance(node, ast.ImportFrom) for _, dotted in from_targets(node, base)}
    inner = {id(node.value) for node in nodes if isinstance(node, ast.Attribute)}
    for node in nodes:
        if isinstance(node, (ast.Name, ast.Attribute)) and id(node) not in inner:
            first, *rest = chain_of(node) or [""]
            if first in bound:
                out.add(".".join([bound[first], *rest, WHOLE]))
        elif isinstance(node, ast.Call) and (name := dynamic_import(node)[0]):
            out.add(f"{name}.{WHOLE}")
    return out


def used_by(here: Path, roots: List[Path]) -> List[str]:
    """``names_used`` of a whole file, worked out once per content."""
    base = import_base(here, roots)

    def work_out() -> List[str]:
        tree = tree_of(here)
        return [] if tree is None else sorted(names_used(nodes_of(tree), base, bound_modules(nodes_of(tree), base)))
    return kept_facts.of_file("names used of modules", here, work_out, MADE_BY, base)


def binds_of(statement: ast.stmt) -> Set[str]:
    """The names a top-level statement defines in the module, not those inside its functions and classes."""
    out: Set[str] = set()
    todo: List[ast.AST] = [statement]
    while todo:
        node = todo.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.add(node.name)
            continue
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            out |= {alias.asname or (alias.name.split(".")[0] if isinstance(node, ast.Import) else alias.name) for alias in node.names}
        elif isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            out.add(node.id)
        todo += ast.iter_child_nodes(node)
    return out


def one_name_each(statement: ast.stmt) -> List[ast.stmt]:
    """An import as one statement for each name, so that a name handed on beside others is judged by itself."""
    if isinstance(statement, ast.Import):
        return [ast.Import(names=[alias]) for alias in statement.names]
    if isinstance(statement, ast.ImportFrom):
        return [ast.ImportFrom(module=statement.module, names=[alias], level=statement.level) for alias in statement.names]
    return [statement]


def parts_in(tree: ast.Module, base: Optional[List[str]]) -> List[Part]:
    """The top-level statements of an ``__init__``, in order."""
    bound = bound_modules(ast.walk(tree), base)
    out: List[Part] = []
    for statement in [one for held in without_prose(tree).body if not isinstance(held, ast.Pass) for one in one_name_each(held)]:
        nodes = list(ast.walk(statement))
        refs = {node.id for node in nodes if isinstance(node, ast.Name)}
        out.append({"binds": sorted(binds_of(statement)), "refs": sorted(refs), "uses": sorted(names_used(nodes, base, {**bound, **bound_modules(nodes, base)})),
                    "digest": hashlib.sha1(plain(statement).encode("utf-8", errors="surrogatepass")).hexdigest()})
    return out


def parts_of(content: bytes, base: Optional[List[str]]) -> Optional[List[Part]]:
    """``parts_in`` of a version of an ``__init__``, worked out once per content; None when it doesn't parse."""
    def work_out() -> Optional[List[Part]]:
        try:
            return parts_in(ast.parse(content.decode("utf-8")), base)
        except (SyntaxError, ValueError):
            return None
    return kept_facts.kept("parts of a package", hashlib.sha1(content).hexdigest(), work_out, MADE_BY, base)


def reached(parts: List[Part], names: Iterable[str]) -> List[Part]:
    """The statements that define the names, and those they use in turn, in the order of the file. A name nothing defines is answered by ``__getattr__`` or a ``from ... import *`` when the
    file has one; otherwise it is a module of the package and nothing here."""
    defined: Dict[str, List[int]] = {}
    for at, part in enumerate(parts):
        for name in part["binds"]:
            defined.setdefault(name, []).append(at)
    todo, found = list(names), set()
    if WHOLE in todo:
        return parts
    while todo:
        name = todo.pop()
        for at in defined.get(name) or [*defined.get(ASKED, []), *defined.get(WHOLE, [])]:
            if at not in found:
                found.add(at)
                todo += [ref for ref in parts[at]["refs"] if ref in defined]
    return [parts[at] for at in sorted(found)]


def digest_of(parts: Optional[List[Part]], names: Iterable[str]) -> str:
    """The digest of what the names stand for, with what the file does besides defining names (a call, a loop), which runs before they are used; '' when it can't be read."""
    if parts is None:
        return ""
    names = list(names)
    mine = {id(part) for part in reached(parts, names)}
    return hashlib.sha1("\n".join(part["digest"] for part in parts if id(part) in mine or not part["binds"]).encode()).hexdigest()


def place_of(roots: List[Path], dotted: str) -> Optional[Place]:
    """Where a dotted name leads: the longest run of packages, then a module's file or a name of the last package's ``__init__``. None outside the repository, and for a package by itself."""
    steps = dotted.split(".")
    for root in roots:
        folder, at = root, 0
        while at < len(steps) and (folder / steps[at]).is_dir():
            folder, at = folder / steps[at], at + 1
        if at == len(steps):
            return None
        module, start = folder / f"{steps[at]}.py", folder / "__init__.py"
        if at and start.is_file():
            return Place(start, steps[at], tuple(steps[at + 1:]))
        if module.is_file():
            return Place(module, "", tuple(steps[at + 1:]))
    return None


def names_changed(config: Config, path: str, base: str, until: str, names: Iterable[str]) -> bool:
    """Whether what the names of an ``__init__`` stand for differs between a commit and another one, or the files as they are now."""
    before = digest_at(config, path, base, names)
    after = digest_at(config, path, until, names) if until else digest_now(config, path, names)
    return not before or before != after


def digest_at(config: Config, path: str, commit: str, names: Iterable[str]) -> str:
    held = git_changes.object_of(config.root, f"{commit}:{path}")
    return digest_of(parts_of(held[1], None), names) if held else ""


def digest_now(config: Config, path: str, names: Iterable[str]) -> str:
    try:
        return digest_of(parts_of((config.root / path).read_bytes(), None), names)
    except OSError:
        return ""


PLACES: Dict[tuple, Optional[Place]] = {}


def place(roots: List[Path], dotted: str) -> Optional[Place]:
    """``place_of``, once per process (a module that appears meanwhile is seen by the next one, as in ``import_scan.module_files``)."""
    key = (tuple(map(str, roots)), dotted)
    if key not in PLACES:
        PLACES[key] = place_of(roots, dotted)
    return PLACES[key]


def taken(roots: List[Path], dotted: Iterable[str]) -> Set[Tuple[Path, str]]:
    """``(file, name)`` for each name that the dotted names take from a module or an ``__init__``, followed through each ``__init__`` that only hands it on (``*`` for a module used as a whole)."""
    out: Set[Tuple[Path, str]] = set()
    todo, seen = list(dotted), set()
    while todo:
        one = todo.pop()
        found = place(roots, one)
        if one in seen or found is None:
            continue
        seen.add(one)
        beside = found.file.parent / f"{found.name}.py"
        if not found.name or beside.is_file():
            if found.rest:
                out.add((beside if found.name else found.file, found.rest[0]))
            continue
        out.add((found.file, found.name))
        try:
            parts = parts_of(found.file.read_bytes(), import_base(found.file, roots))
        except OSError:
            continue
        todo += [use for part in reached(parts or [], [found.name]) for use in part["uses"]]
    return out


def followed(here: Path, roots: List[Path]) -> Tuple[Dict[Path, Set[str]], Set[Path]]:
    """``follow`` for what a file uses, worked out once per file in a snapshot (every start that reaches the file asks)."""
    return once_per_snapshot(("names followed", str(here), tuple(map(str, roots))), lambda: follow(roots, used_by(here, roots)))


def follow(roots: List[Path], dotted: Iterable[str]) -> Tuple[Dict[Path, Set[str]], Set[Path]]:
    """``(names, modules)``: the names that the dotted names use of each ``__init__`` that defines them, directly or through another ``__init__``, and the modules they lead to."""
    names: Dict[Path, Set[str]] = {}
    modules: Set[Path] = set()
    todo = list(dotted)
    while todo:
        found = place(roots, todo.pop())
        if found is None:
            continue
        if not found.name:
            modules.add(found.file)
            continue
        if found.name in names.get(found.file, ()):
            continue
        try:
            parts = parts_of(found.file.read_bytes(), import_base(found.file, roots))
        except OSError:
            continue
        beside = found.file.parent / f"{found.name}.py"
        if beside.is_file():   # a module of the package: the ``__init__`` counts only when it gives the name itself
            modules.add(beside)
            if parts is not None and not any(found.name in part["binds"] for part in parts):
                continue
        mine = None if parts is None else reached(parts, [found.name])
        if mine == []:
            continue
        names.setdefault(found.file, set()).add(found.name)
        todo += [use for part in mine or [] for use in part["uses"]]
    return names, modules
