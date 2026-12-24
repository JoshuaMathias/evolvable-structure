"""Whether the answer of some code rests only on what it is given, read from the code: yes only when everything it reaches is known to give the same each time.

Known are: code of its own package (read in the same way), plain values of that package (compared by what they hold), the interfaces of other solutions (judged where they are called), and what is
listed here of Python itself. Anything else, such as another package, a file, the clock, a name that is only decided while running or code that can't be read, may differ, so the first of it is
returned as the reason. A mistake in these lists or in the reading can therefore only cost time: the answer is worked out again. ``keep="always"`` on a solution says that its author knows better."""
from __future__ import annotations

import ast
import builtins
import inspect
from pathlib import Path, PurePath
from typing import Any, Dict, Iterator, List, Optional

DECLARING = ("esoi.runtime.implementation_selection.declare", "esoi.runtime.implementation_selection.settled_choice")   # code that declares solutions, no part of what they answer
BUILTINS = {"abs", "all", "any", "ascii", "bin", "bool", "bytearray", "bytes", "callable", "chr", "classmethod", "complex", "dict", "divmod", "enumerate", "filter", "float", "format", "frozenset",
            "getattr", "hasattr", "hex", "int", "isinstance", "issubclass", "iter", "len", "list", "map", "max", "memoryview", "min", "next", "object", "oct", "ord", "pow", "property", "range", "repr",
            "reversed", "round", "set", "slice", "sorted", "staticmethod", "str", "sum", "super", "tuple", "type", "zip", "Ellipsis", "NotImplemented"}
MODULES = {"__future__", "abc", "array", "base64", "binascii", "bisect", "cmath", "collections", "colorsys", "contextlib", "copy", "csv", "dataclasses", "datetime", "decimal", "difflib", "enum",
           "fractions", "functools", "graphlib", "hashlib", "heapq", "hmac", "html", "itertools", "json", "keyword", "logging", "math", "numbers", "operator", "pathlib", "re", "statistics", "string",
           "struct", "textwrap", "types", "typing", "unicodedata", "zlib"}
PARTS = {"ast.literal_eval", "ast.parse", "io.BytesIO", "io.StringIO", "os.fspath", "os.linesep", "os.path.basename", "os.path.commonpath", "os.path.commonprefix", "os.path.dirname", "os.path.join",
         "os.path.normpath", "os.path.relpath", "os.path.sep", "os.path.split", "os.path.splitext", "os.pathsep", "os.sep", "pprint.pformat", "random.Random", "sys.byteorder", "sys.float_info",
         "sys.maxsize", "sys.version_info", "time.sleep", "urllib.parse", "uuid.NAMESPACE_DNS", "uuid.NAMESPACE_OID", "uuid.NAMESPACE_URL", "uuid.NAMESPACE_X500", "uuid.UUID", "uuid.uuid3", "uuid.uuid5", "xml.etree.ElementTree.Element", "xml.etree.ElementTree.SubElement",
         "xml.etree.ElementTree.fromstring", "xml.etree.ElementTree.tostring"}    # of modules that also hold what varies
PICKING = {"operator.attrgetter", "operator.methodcaller", "statistics.NormalDist", "types.CodeType", "types.FunctionType", "types.ModuleType"}    # parts of MODULES that reach any name, or draw at random
WHAT = {"random": "random numbers", "secrets": "random numbers", "uuid": "random numbers", "time": "the clock", "os": "the computer it runs on", "sys": "the computer it runs on", "sqlite3": "a database",
        "subprocess": "another program", "socket": "the network", "smtplib": "the network", "urllib": "the network", "http": "the network"}    # better words than "a part of Python not known to ..."
FILES = {name for name in set(dir(Path)) - set(dir(PurePath)) if not name.startswith("_")} - {"copy", "group", "info", "owner", "replace"}    # what a path does to files; five are also names of harmless methods
CLOCK = {"astimezone", "fromtimestamp", "now", "today", "utcnow"}
BACK_DOORS = {"__builtins__", "__dict__", "__getattribute__", "__globals__", "__loader__", "__spec__", "__subclasses__"}    # ways to reach any name while running
CHANGING = {"add", "append", "appendleft", "clear", "discard", "extend", "extendleft", "insert", "move_to_end", "pop", "popitem", "popleft", "remove", "reverse", "setdefault", "sort", "update"}


def what_may_differ(one: Any) -> str:
    """The first thing in the body of one function or class that may make its answer differ, or that changes something, with where; empty when there is none."""
    from esoi.runtime.assemble_by_name.needs_by_call import names_outside, parsed, resolved_names
    if inspect.isclass(one) and issubclass(one, tuple) and hasattr(one, "_fields"):    # a named tuple holds what it is given and has no source of its own
        return ""
    tree = parsed(one)
    if tree is None:
        return f"code that can't be read ({one.__qualname__})"
    outside, annotations = names_outside(tree)
    names = resolved_names(one)
    above = {id(child): node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    for node in ast.walk(tree):
        if id(node) in annotations:
            continue
        what = ""
        if isinstance(node, ast.Global):
            what = f"a name it changes for others (`global {', '.join(node.names)}`"
        elif isinstance(node, ast.Name) and id(node) in outside:
            what = of_name(node, names, above, one)
        elif isinstance(node, ast.Attribute):
            what = of_attribute(node, above, one)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "getattr" and id(node.func) in outside:
            what = of_getattr(node)
        if what:
            return f"{what} in {one.__qualname__})"
    return ""


def of_name(node: ast.Name, names: Dict[str, Any], above: Dict[int, ast.AST], one: Any) -> str:
    """What may differ in a name of the outside and in what is reached through it (``name.part.part``)."""
    whole, parts = node, []    # type: ignore[var-annotated]
    while isinstance(above.get(id(whole)), ast.Attribute):
        whole = above[id(whole)]
        parts.append(whole.attr)
    said = ast.unparse(whole)
    if node.id not in names:
        found = getattr(builtins, node.id, None)
        if node.id in BUILTINS or (inspect.isclass(found) and issubclass(found, BaseException)):
            return ""
        return f"files (`{said}`" if node.id == "open" else f"what `{node.id}` gives (`{said}`" if hasattr(builtins, node.id) else f"a name that can't be found (`{said}`"
    value = names[node.id]
    if changed := changes(whole, above):
        return f"something it changes for others (`{changed}`"
    package = one.__module__.split(".")[0]
    while inspect.ismodule(value) and value.__name__.split(".")[0] == package:
        if not parts:
            return f"a whole module, whose values it picks while running (`{said}`"
        if parts[0] not in vars(value):
            return f"a name that can't be found (`{said}`"
        value = vars(value)[parts.pop(0)]
    if handlers_of(value):
        return f"handlers that are picked by type while running (`{said}`"
    if (inspect.isroutine(value) or inspect.isclass(value)) and getattr(value, "__module__", None):
        if value.__module__.split(".")[0] == package or value.__module__ in DECLARING:
            return ""
        full = ".".join([value.__module__.lstrip("_"), value.__qualname__, *parts])
    elif inspect.ismodule(value):
        found = next((vars(value).get(part) for part in parts[:1]), None)
        if getattr(found, "__module__", None) in DECLARING:
            return ""
        while parts and inspect.ismodule(vars(value).get(parts[0])):
            value = vars(value)[parts.pop(0)]
        full = ".".join([value.__name__, *parts])
    elif inspect.isroutine(value):
        return f"code that can't be read (`{said}`"
    else:
        return ""    # a value: ``values_used`` compares it
    return of_python(full, said, above.get(id(whole)))


def handlers_of(value: Any) -> bool:
    """Whether a function hands its work to others by the type it is given (``functools.singledispatch``): any module can add one, so what it runs isn't all to be read."""
    return hasattr(value, "registry") and hasattr(value, "dispatch")


def of_python(full: str, said: str, parent: Optional[ast.AST]) -> str:
    """What may differ in a part of another package, named in full."""
    full = full.replace("posixpath", "os.path", 1).replace("ntpath", "os.path", 1)
    parts = full.split(".")
    if set(parts[1:]) & CLOCK:
        return f"the clock (`{said}`"
    if set(parts[1:]) & FILES:
        return f"files (`{said}`"
    if any(full == part or full.startswith(part + ".") for part in PICKING):
        return f"a part of Python that may differ (`{said}`"
    if parts[0] in MODULES or any(full == part or full.startswith(part + ".") for part in PARTS):
        unseeded = full == "random.Random" and not (isinstance(parent, ast.Call) and parent.args and not (isinstance(parent.args[0], ast.Constant) and parent.args[0].value is None))
        return f"random numbers (`{said}`" if unseeded else ""
    import sys
    kind = WHAT.get({"posix": "os", "nt": "os"}.get(parts[0], parts[0]))
    return f"{kind or ('a part of Python that may differ' if parts[0] in sys.stdlib_module_names else f'another package, {parts[0]}')} (`{said}`"


def of_attribute(node: ast.Attribute, above: Dict[int, ast.AST], one: Any) -> str:
    """What may differ in an attribute whatever it belongs to: a path's work with files, the clock, a way to reach any name."""
    parent = above.get(id(node))
    given = len(parent.args) if isinstance(parent, ast.Call) and parent.func is node else None
    own = isinstance(node.value, ast.Name) and node.value.id in ("self", "cls") and inspect.isclass(one) and hasattr(one, node.attr)
    if own:
        return ""
    if node.attr in FILES or (node.attr == "replace" and given == 1) or (node.attr == "copy" and given and not isinstance(node.value, ast.Name)):
        return f"files (`{ast.unparse(node)}`"
    if node.attr in CLOCK:    # called here, or later through another name
        return f"the clock (`{ast.unparse(node)}`"
    return f"a name picked while running (`{ast.unparse(node)}`" if node.attr in BACK_DOORS else ""


def of_getattr(node: ast.Call) -> str:
    name = node.args[1] if len(node.args) > 1 else None
    if not (isinstance(name, ast.Constant) and isinstance(name.value, str)):
        return f"a name picked while running (`{ast.unparse(node)}`"
    return f"files or the clock (`{ast.unparse(node)}`" if name.value in FILES | CLOCK | BACK_DOORS else ""


def changes(whole: ast.AST, above: Dict[int, ast.AST]) -> str:
    """The code by which something reached from the outside is changed: a part is assigned or deleted, or a method that changes it is named, to be called here or later."""
    at, parent = whole, above.get(id(whole))
    while isinstance(parent, (ast.Attribute, ast.Subscript)) and parent.value is at:
        at, parent = parent, above.get(id(parent))
    if isinstance(at, (ast.Attribute, ast.Subscript)) and isinstance(at.ctx, (ast.Store, ast.Del)):
        return ast.unparse(at)
    return ast.unparse(at) if isinstance(at, ast.Attribute) and at.attr in CHANGING else ""


def readable_parts(value: Any) -> Iterator[Any]:
    """A value and all it holds, one by one."""
    yield value
    if isinstance(value, dict):
        for key, held in value.items():
            yield from readable_parts(key)
            yield from readable_parts(held)
    elif isinstance(value, (list, tuple, set, frozenset)):
        for held in value:
            yield from readable_parts(held)
    elif fields := getattr(type(value), "__dataclass_fields__", None):
        for name in fields:
            yield from readable_parts(getattr(value, name, None))


def foreign_class(value: Any, package: str) -> Optional[type]:
    """The class of a value, or of something it holds, that another package wrote: what its methods do isn't read."""
    plain = {"builtins", "datetime", "decimal", "pathlib", "re", "uuid", package}
    return next((one for one in classes_of(value) if one.__module__.split(".")[0] not in plain), None)


def classes_of(value: Any) -> List[Any]:
    """The classes of a value and of all it holds: what their methods do is part of the code that uses the value."""
    return list(dict.fromkeys(type(one) for one in readable_parts(value)))
