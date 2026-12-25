"""Read which solutions an implementation needs from the calls in its own code, so what is stated as needed is what is used.

An implementation needs a solution when its code names the solution's interface: called, passed on, or reached through a module
(``schedule.plan_week(...)``). Code of the same package that it uses (a helper function, a class) is read too, and reading stops at each
interface, because what lies behind it is the need's own business. Only names are read, nothing runs. A solution whose name is decided
while running can't be read; it is declared with ``@implementation(..., needs=("solution-id",))``."""
from __future__ import annotations

import ast
import builtins
import enum
import importlib
import inspect
import logging
import sys
import textwrap
from types import FunctionType, GenericAlias, ModuleType, UnionType
from weakref import WeakKeyDictionary
from typing import Any, Dict, FrozenSet, Iterator, List, Mapping, NamedTuple, Optional, Set, Tuple

from esoi.runtime.assemble_by_name import entry_trace
from esoi.runtime.implementation_selection import settings
from esoi.runtime.implementation_selection.declare import Solution, resolve
from esoi.runtime.implementation_selection.rests_on import classes_of
from esoi.structure.intent_registry.interface import AssemblyError

DECLARED = "esoi_needs"    # the attribute ``@implementation(..., needs=...)`` leaves on the implementation
INERT = (logging.Logger, GenericAlias, UnionType)    # what code names without an answer resting on it
READ: Dict[Any, Tuple[Set[Tuple[str, str]], List[Any]]] = {}    # one function or class -> (interfaces it names, package code it uses)
WALKED: Dict[Tuple[Any, Tuple[str, ...]], Tuple[FrozenSet[Tuple[str, str]], FrozenSet[Any]]] = {}    # what ``walk`` found from one of them on, by the modules left out


def called_solutions(target: Any) -> Set[Tuple[str, str]]:
    """``{(scope, solution id)}`` for every solution interface the code of ``target`` names, in its own body or in code of its package it uses."""
    return walk(target)[0]


def code_used(target: Any, apart: Tuple[str, ...] = ()) -> List[Any]:
    """``target`` and every function and class of its package that its code uses, up to the interfaces of other solutions and the modules named in ``apart``."""
    return sorted(walk(target, apart)[1], key=lambda one: (one.__module__, one.__qualname__))


def values_used(target: Any, apart: Tuple[str, ...] = ()) -> List[Tuple[str, Any]]:
    """``(place, value)`` for each value the code of ``target`` reads from a module or a variable around it, as it is now: a constant, a table, an open connection. Functions, classes, modules and
    solutions are the code itself (``code_used``, ``called_solutions``) and are left out, and so is what only types and logs name."""
    used = code_used(target, apart)
    named = ((one, name, value) for one in used for name, value in (*values_named(one), *values_held(one)))
    found = {f"{one.__module__}.{one.__qualname__}: {name}": value for one, name, value in named if holds_something(value)}
    found.update({f"{one.__module__}.{one.__qualname__}: {name}": Unfollowed(module) for one in used for name, module in modules_passed_on(one)})
    return sorted(found.items(), key=lambda pair: pair[0])


class Unfollowed(NamedTuple):
    """A module used whole (``s = settings``, ``getattr(settings, name)``): which of its values are read is decided while running, so it counts with all of them."""
    module: ModuleType

    def values(self) -> Dict[str, Any]:
        return {name: value for name, value in sorted(vars(self.module).items()) if not name.startswith("__") and holds_something(value)}


def holds_something(value: Any) -> bool:
    """Whether a value is one an answer can rest on, and no code, type or log."""
    return not (isinstance(value, (Solution, ModuleType, *INERT)) or inspect.isclass(value) or inspect.isroutine(inspect.unwrap(value) if callable(value) else value)
                or type(value).__module__ in ("typing", "_thread"))


def values_held(one: Any) -> Iterator[Tuple[str, Any]]:
    """The values a class or function carries itself: class attributes, a function's attributes and the defaults of its parameters."""
    if inspect.isclass(one):
        if not issubclass(one, enum.Enum):    # the members of an Enum are its code
            yield from ((name, value) for name, value in vars(one).items() if not name.startswith(("__", "_abc_")) and not hasattr(type(value), "__get__"))
        return
    yield from vars(one).items()
    yield from ((f"default {n}", value) for n, value in enumerate((*(one.__defaults__ or ()), *(one.__kwdefaults__ or {}).values())))


def modules_passed_on(one: Any) -> Iterator[Tuple[str, ModuleType]]:
    """The modules of the same package that the code uses whole and not only to reach one of their names, by the name used."""
    tree = parsed(one)
    if tree is None:
        return
    reached = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    for node, path, root in outside_paths(one, tree):
        value = follow(root, path[1:])
        if id(node) not in reached and isinstance(value, ModuleType) and value.__name__.split(".")[0] == one.__module__.split(".")[0]:
            yield ".".join(path), value


def walk(target: Any, apart: Tuple[str, ...] = ()) -> Tuple[Set[Tuple[str, str]], Set[Any]]:
    """The interfaces named and the code used, from ``target`` on."""
    if not (inspect.isclass(target) or inspect.isfunction(target)):
        return set(), set()
    if (target, apart) in WALKED:    # each function and class is read once (``READ``), so the way through them never changes either
        found, seen = WALKED[target, apart]
        entry_trace.looked_at(seen)
        return set(found), set(seen)
    package = target.__module__.split(".")[0]
    found: Set[Tuple[str, str]] = set()
    seen: Set[Any] = set()
    todo = [target]
    while todo:
        one = todo.pop()
        if one in seen:
            continue
        seen.add(one)
        named, used = read(one)
        found |= named
        todo.extend(other for other in used if other.__module__.split(".")[0] == package and other.__module__ not in apart)
    WALKED[target, apart] = (frozenset(found), frozenset(seen))
    entry_trace.looked_at(seen)
    return found, seen


def read(one: Any) -> Tuple[Set[Tuple[str, str]], List[Any]]:
    """The solution interfaces one function or class names, and the functions and classes it uses; remembered per object."""
    if one not in READ:
        named: Set[Tuple[str, str]] = set()
        used: List[Any] = []
        for _, value in values_named(one):
            value = value if isinstance(value, Solution) else inspect.unwrap(value) if callable(value) else value    # a cached or decorated helper is read as itself
            if isinstance(value, Solution):
                named.add((value.reached(), value.solution_id))
            elif isinstance(value, FunctionType) or inspect.isclass(value):
                used.append(value)
            elif not isinstance(value, ModuleType):    # what a constant object does is written in its class
                used.extend(classes_of(value))
        READ[one] = (named, used)
    return READ[one]


def values_named(one: Any) -> Iterator[Tuple[str, Any]]:
    """The name and the value of each name (dotted names followed) in the code of a function or class that names something outside it."""
    tree = parsed(one)
    if tree is None:
        return
    for _, path, root in outside_paths(one, tree):
        value = follow(root, path[1:])
        if value is not None and not of_python(root):
            yield ".".join(path), value


def outside_paths(one: Any, tree: ast.AST) -> Iterator[Tuple[ast.AST, List[str], Any]]:
    """Each use of a name of the outside: the node, its dotted path (every step of ``a.b.c`` is one of its own), and what the first name stands for."""
    outside, _ = names_outside(tree)
    names = resolved_names(one)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Name, ast.Attribute)) and isinstance(node.ctx, ast.Load):
            path, start = dotted(node), node
            while isinstance(start, ast.Attribute):
                start = start.value
            if path and id(start) in outside and path[0] in names:
                yield node, path, names[path[0]]


def resolved_names(one: Any) -> Dict[str, Any]:
    """What each name of the outside means in the code of a function or class, those its body imports included."""
    return {**outside_names(one), **imported_inside(parsed(one), one.__module__)}


PARSED: "WeakKeyDictionary[Any, ast.AST]" = WeakKeyDictionary()   # a function or class -> its syntax tree


def of_python(value: Any) -> bool:
    """Whether it is a module of the standard library: what it holds, such as ``sys.path``, is the state of the machine, which ``rests_on`` judges, and no value anyone wrote for this code."""
    return isinstance(value, ModuleType) and value.__name__.split(".")[0] in sys.stdlib_module_names


def parsed(one: Any) -> Any:
    """The syntax tree of a function or class; None when it has no source to read and nothing in it could be a solution's name. Read once: a function
    or class that is loaded again is another one."""
    if one in PARSED:
        return PARSED[one]
    try:
        tree = PARSED[one] = ast.parse(textwrap.dedent(inspect.getsource(one)))
        return tree
    except (OSError, TypeError, SyntaxError) as error:
        if isinstance(one, FunctionType) and any(isinstance(one.__globals__.get(name), Solution) for name in one.__code__.co_names):
            raise AssemblyError(f"cannot read the code of {one.__qualname__!r} to find the solutions it calls ({error}); remedy: declare them with "
                                "@implementation(..., needs=(...))") from error
        return None


def outside_names(one: Any) -> Dict[str, Any]:
    """What a name means where the function or class was written: its module, and the variables a nested function closes over."""
    names = dict(vars(inspect.getmodule(one) or builtins))
    if isinstance(one, FunctionType):
        names.update(one.__globals__)
    inner = [one] if isinstance(one, FunctionType) else [f for f in (inspect.unwrap(getattr(held, "__func__", held)) for held in vars(one).values() if callable(getattr(held, "__func__", held))) if isinstance(f, FunctionType)]
    for function in inner:    # a class written in a function lends its methods what is around it
        for name, cell in zip(function.__code__.co_freevars, function.__closure__ or ()):
            try:
                names[name] = cell.cell_contents
            except ValueError:    # not set yet
                pass
    return names


def imported_inside(tree: ast.AST, module: str) -> Dict[str, Any]:
    """The names imported in the body itself. An import that fails is left out: the part's own requirements say what must be installed."""
    found: Dict[str, Any] = {}
    package = module.rpartition(".")[0]
    for node in ast.walk(tree):
        try:
            if isinstance(node, ast.ImportFrom):
                source = importlib.import_module("." * node.level + (node.module or ""), package or None)
                for alias in node.names:
                    value = getattr(source, alias.name, None)
                    found[alias.asname or alias.name] = value if value is not None else importlib.import_module(f"{source.__name__}.{alias.name}")
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    loaded = importlib.import_module(alias.name)
                    found[alias.asname or alias.name.split(".")[0]] = loaded if alias.asname else importlib.import_module(alias.name.split(".")[0])
        except Exception:
            continue
    return found


SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)
COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
OUTSIDE: "WeakKeyDictionary[ast.AST, Tuple[Set[int], Set[int]]]" = WeakKeyDictionary()    # a syntax tree -> what ``names_outside`` found in it


def names_outside(tree: ast.AST) -> Tuple[Set[int], Set[int]]:
    """The ``id`` of each name that means something outside the code, and of each node that only states a type. Names are looked up as Python does: in the function they stand in, the functions
    around it, then the module; a class body lends its names to no function in it. A name the body imports counts as outside, because ``imported_inside`` knows what it stands for."""
    if tree in OUTSIDE:
        return OUTSIDE[tree]
    outside: Set[int] = set()
    types: Set[int] = set()

    def visit(node: ast.AST, bound: Set[str], of_class: Set[str]) -> None:
        if isinstance(node, SCOPES):
            here = node.args
            for part in (*getattr(node, "decorator_list", ()), *here.defaults, *(one for one in here.kw_defaults if one)):
                visit(part, bound, of_class)
            for part in filter(None, (getattr(node, "returns", None), *(one.annotation for one in ast.walk(here) if isinstance(one, ast.arg)))):
                states_type(part, bound, of_class)
            own, shared = bound_directly(node.body if isinstance(node.body, list) else [node.body])
            inner = (bound - shared) | {one.arg for one in ast.walk(here) if isinstance(one, ast.arg)} | own
            for part in node.body if isinstance(node.body, list) else [node.body]:
                visit(part, inner, set())
        elif isinstance(node, ast.ClassDef):
            for part in (*node.decorator_list, *node.bases, *(one.value for one in node.keywords)):
                visit(part, bound, of_class)
            for part in node.body:
                visit(part, bound, bound_directly(node.body)[0])
        elif isinstance(node, COMPREHENSIONS):
            visit(node.generators[0].iter, bound, of_class)
            inner = bound | {one.id for each in node.generators for one in ast.walk(each.target) if isinstance(one, ast.Name)}
            for position, each in enumerate(node.generators):
                for part in (*([each.iter] if position else []), *each.ifs, each.target):
                    visit(part, inner, of_class)
            for part in (node.key, node.value) if isinstance(node, ast.DictComp) else (node.elt,):
                visit(part, inner, of_class)
        elif isinstance(node, ast.AnnAssign):
            states_type(node.annotation, bound, of_class)
            for part in filter(None, (node.target, node.value)):
                visit(part, bound, of_class)
        elif isinstance(node, ast.Name):
            if node.id not in bound and node.id not in of_class:
                outside.add(id(node))
        else:
            for part in ast.iter_child_nodes(node):
                visit(part, bound, of_class)

    def states_type(node: ast.AST, bound: Set[str], of_class: Set[str]) -> None:
        types.update(id(one) for one in ast.walk(node))
        visit(node, bound, of_class)

    visit(tree, set(), set())
    OUTSIDE[tree] = (outside, types)
    return OUTSIDE[tree]


def bound_directly(body: List[ast.stmt]) -> Tuple[Set[str], Set[str]]:
    """The names these statements give a value of their own, not those of the functions and classes in them; and the names they share with the outside (``global``, ``nonlocal``)."""
    own: Set[str] = set()
    shared: Set[str] = set()
    todo: List[ast.AST] = list(body)
    while todo:
        node = todo.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            own.add(node.name)
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            shared.update(node.names)
        elif isinstance(node, COMPREHENSIONS):    # its own names stay in it; one named with `:=` does not
            own.update(one.target.id for one in ast.walk(node) if isinstance(one, ast.NamedExpr))
        elif not isinstance(node, ast.Lambda):
            if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
                own.add(node.id)
            own.update(name for name in (getattr(node, "name", None), getattr(node, "rest", None)) if isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar, ast.MatchMapping)) and name)
            todo.extend(ast.iter_child_nodes(node))
    return own - shared, shared


def dotted(node: ast.AST) -> List[str]:
    """``["a", "b"]`` for ``a.b``; empty when it doesn't start with a plain name."""
    parts: List[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return [node.id, *reversed(parts)] if isinstance(node, ast.Name) else []


def follow(value: Any, path: List[str]) -> Any:
    """What ``value.path`` is, followed only through modules, classes and functions as they are written down, so that reading never runs a property."""
    for name in path:
        if inspect.isclass(value):
            value = next((vars(base)[name] for base in value.__mro__ if name in vars(base)), None)
        elif isinstance(value, (ModuleType, FunctionType)):
            value = vars(value).get(name)
        else:
            return None
    return value


def varies_beneath(solution_id: str, scope: str, using: Optional[str] = None) -> bool:
    """Whether a call of the solution can answer differently the next time: it says so itself, or a solution it calls does."""
    return reuse_beneath(solution_id, scope, using).value == "never"


def reuse_beneath(solution_id: str, scope: str, using: Optional[str] = None, seen: Optional[Set[Tuple[str, str]]] = None) -> settings.Setting:
    """Whether an answer of the solution is reused, and why: its own setting, or that of the first solution it calls whose answer is not."""
    seen = set() if seen is None else seen
    seen.add((scope, solution_id))
    target = resolve(solution_id, using, scope=scope)
    found = settings.setting("keep", solution_id, scope, target)
    if found.value == "never" or found.why == "declared":    # its author says so, whatever it calls
        return found
    for where, other in sorted(called_solutions(getattr(target, "func", target))):
        if (where, other) not in seen and (beneath := reuse_beneath(other, where, None, seen)).value == "never":
            return settings.Setting("never", f"it calls {other}: {beneath.why}")
    return found


def needs_by_call(target: Any, scopes: Mapping[str, Any]) -> List[str]:
    """The ids of the solutions of these scopes the code of ``target`` calls, and the ones it declares because their names are decided while running."""
    return sorted({sid for scope, sid in called_solutions(target) if scope in scopes} | set(getattr(target, DECLARED, ())))
