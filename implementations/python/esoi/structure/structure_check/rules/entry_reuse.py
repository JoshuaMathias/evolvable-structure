"""Which examples of the entry check (rule S37) a change can reach, so that the others keep the outcome of their last run.

The last check left, for every id, what its example rested on (``esoi.runtime.assemble_by_name.entry_trace``) and what every source file said then. An id is run again when

* it did not answer, unless it failed in the same way twice (the first time may have been a busy machine), and an implementation that didn't load is tried again whenever what a file
  says to its importers changed;
* a function its example ran, or whose code was read to find what it needs, says something else now, or a source file or document it read as data does;
* a file it can import, or a file with any implementation of a solution it built, says something else outside the bodies of its functions: an import, a constant, a class, a
  signature, a function that is gone (``import_scan.reaching``). A function that is new changes nothing for code that did not change.

Every id is run again when something changed that counts for all of them (``shared``): the names of the files, a file that is neither Python nor Markdown (the specifications, a prompt, a
table), what a loaded module does while it loads (a decorator, a call at the top), a function that ran meanwhile, the libraries used, the installed packages,
the configuration or the Python version."""
from __future__ import annotations

import ast
import hashlib
import json
import os
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, NamedTuple, Optional, Set, Tuple

from esoi.structure.intent_registry import artifacts, kept_facts
from esoi.structure.intent_registry.parsed_source import nodes_of, tree_of
from esoi.structure.intent_registry.tables import glob_re
from esoi.structure.structure_check.rules.base import Context

VERSION = 1
ANSWERING = ("ok", "pending-key", "pending-install", "pending-network")
DEFINITIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
INERT_DECORATORS = {"property", "staticmethod", "classmethod", "abstractmethod", "overload", "override", "final", "dataclass", "runtime_checkable", "total_ordering", "wraps",
                    "contextmanager", "lru_cache", "cache", "cached_property", "setter", "getter", "deleter"}   # they change only what they stand on, which the outline holds
PLAIN_STATEMENTS = (ast.Import, ast.ImportFrom, ast.Pass, ast.Assign, ast.AnnAssign, *DEFINITIONS)   # at the top of a module: they change nothing outside it
OWN_MACHINERY = ("runtime/", "structure/intent_registry/")   # in esoi's own repository: what runs every example, whose remembered answers are not traced


def digest(value: Any) -> str:
    return hashlib.sha1(value.encode("utf-8", errors="surrogatepass") if isinstance(value, str) else json.dumps(value, sort_keys=True).encode()).hexdigest()[:16]


def without_body(node: ast.AST) -> str:
    """A function as those see it who don't call it: its name, parameters, decorators and types."""
    held, node.body = node.body, []
    try:
        return ast.dump(node)
    finally:
        node.body = held


def class_outline(node: ast.ClassDef, prefix: str, bodies: Dict[str, List[str]]) -> List[str]:
    """What a class says outside the bodies of its methods, which are collected in ``bodies`` by qualified name."""
    out = [ast.dump(ast.ClassDef(node.name, node.bases, node.keywords, [], node.decorator_list))]
    for part in node.body:
        if isinstance(part, FUNCTIONS):
            bodies[f"{prefix}{node.name}.{part.name}"].append(ast.dump(part))
            out.append(without_body(part))
        elif isinstance(part, ast.ClassDef):
            out += class_outline(part, f"{prefix}{node.name}.", bodies)
        else:
            out.append(ast.dump(part))
    return out


def decorator_name(node: ast.AST) -> str:
    node = node.func if isinstance(node, ast.Call) else node
    return node.attr if isinstance(node, ast.Attribute) else node.id if isinstance(node, ast.Name) else ""


def is_main_or_types(node: ast.AST) -> bool:
    """``if __name__ == "__main__":`` and ``if TYPE_CHECKING:``, whose body doesn't run when the module loads."""
    text = ast.dump(node.test) if isinstance(node, ast.If) else ""
    return "'__main__'" in text or "TYPE_CHECKING" in text


def load_effects(tree: ast.Module) -> List[str]:
    """What loading the module may do to others: its decorators and its statements that are not plain definitions, imports or values."""
    out: List[str] = []
    for node in tree.body:
        if isinstance(node, DEFINITIONS):
            for one in [node, *(part for part in node.body if isinstance(node, ast.ClassDef) and isinstance(part, DEFINITIONS))]:
                out += [f"{one.name} {ast.dump(deco)}" for deco in one.decorator_list if decorator_name(deco) not in INERT_DECORATORS]
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(not isinstance(one, (ast.Name, ast.Tuple, ast.List)) for one in targets):
                out.append(ast.dump(node))
        elif not isinstance(node, PLAIN_STATEMENTS) and not is_main_or_types(node) and not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)):
            out.append(ast.dump(node))
    return out


def loads_untraced(node: ast.AST) -> bool:
    """Whether a call loads code by a name or path it works out, in a way the trace doesn't see (it sees ``importlib.import_module``)."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import import_scan
    return isinstance(node, ast.Call) and decorator_name(node) != "import_module" and not import_scan.dynamic_import(node)[1]


def said_by(path: Path) -> Dict[str, Any]:
    """What a source file says, in the parts a change is judged by: ``outline`` (all but functions' bodies and the plain functions at the top), ``plain`` (those functions, by name, without
    their bodies), ``bodies`` (each function and method whole, by qualified name), ``effects`` and whether it loads code nobody can see from outside (``unclear``). A file that doesn't parse says only its content."""
    def work_out() -> Dict[str, Any]:
        tree = tree_of(path)
        if tree is None:
            broken = digest(path.read_text(encoding="utf-8", errors="replace")) if path.is_file() else ""
            return {"outline": broken, "plain": {}, "bodies": {}, "effects": broken, "unclear": False}
        bodies: Dict[str, List[str]] = defaultdict(list)
        plain: Dict[str, List[str]] = defaultdict(list)
        outline: List[str] = []
        for node in tree.body:
            if isinstance(node, FUNCTIONS):
                bodies[node.name].append(ast.dump(node))
                (plain[node.name] if not node.decorator_list else outline).append(without_body(node))
            elif isinstance(node, ast.ClassDef):
                outline += class_outline(node, "", bodies)
            else:
                outline.append(ast.dump(node))
                for inner in ast.walk(node):   # a function defined under an ``if`` or ``try``
                    if isinstance(inner, FUNCTIONS):
                        bodies[inner.name].append(ast.dump(inner))
        return {"outline": digest(outline), "plain": {name: digest(one) for name, one in plain.items()}, "bodies": {name: digest(one) for name, one in bodies.items()},
                "effects": digest(load_effects(tree)), "unclear": any(loads_untraced(node) for node in nodes_of(tree))}
    return kept_facts.of_file("what a source file says", path, work_out, [__file__])


def outline_moved(before: Optional[Dict[str, Any]], now: Optional[Dict[str, Any]]) -> bool:
    """Whether a file says something else to those who import it. A plain function that is new is no change to them."""
    if before is None or now is None or before["outline"] != now["outline"]:
        return True
    return any(now["plain"].get(name) != one for name, one in before["plain"].items()) or any(name in before["bodies"] for name in set(now["plain"]) - set(before["plain"]))


def body_moved(before: Optional[Dict[str, Any]], now: Optional[Dict[str, Any]], name: str) -> bool:
    """Whether a function or method says something else. A class stands for all its methods, and a name the file didn't hold (a lambda, made while running) for the whole file."""
    if before is None or now is None:
        return True
    if name in before["bodies"]:
        return before["bodies"][name] != now["bodies"].get(name)
    mine = {key: value for key, value in before["bodies"].items() if key.startswith(name + ".")}
    return mine != {key: value for key, value in now["bodies"].items() if key.startswith(name + ".")} if mine else (before["outline"], before["bodies"]) != (now["outline"], now["bodies"])


def installed_packages() -> str:
    """The digest of what lies in the folders packages are installed in: one that was installed, removed or updated shows there."""
    folders = sorted({os.path.abspath(one) for one in sys.path if os.path.basename(one.rstrip(os.sep)) in ("site-packages", "dist-packages") and os.path.isdir(one)})
    return digest([[one, sorted(name for name in os.listdir(one) if name != "__pycache__")] for one in folders])


class State(NamedTuple):
    """The project as this check finds it."""
    shared: Dict[str, str]              # what counts for every id, by what it is
    said: Dict[str, Dict[str, Any]]     # source file -> ``said_by``
    documents: Dict[str, str]           # document -> digest of its content


def state_of(ctx: Context, globs: List[str], chain: str) -> State:
    """What the files the entry check reads say now (the files ``globs`` name)."""
    matchers = [glob_re(one) for one in globs]
    files = [f for f in ctx.files if any(rx.match(f) for rx in matchers)]
    said = {f: said_by(ctx.root / f) for f in files if f.endswith(".py")}
    documents = {f: ctx.content_digest(f)[1] for f in files if f.endswith(".md")}
    other = {f: ctx.content_digest(f)[1] for f in files if not f.endswith((".py", ".md"))}
    own = {}
    if ctx.config.package == "esoi":
        package = (ctx.config.package_dir or "").rstrip("/") + "/"
        own = {f: ctx.content_digest(f)[1] for f in said if f.startswith(package) and f[len(package):].startswith(OWN_MACHINERY)}
    settings = {f: ctx.content_digest(f)[1] for f in ctx.files if f == "esoi.toml"}
    return State({"names": digest(files), "other files": digest(other), "machinery": digest(own), "configuration": digest(settings), "libraries": chain, "packages": installed_packages(),
                  "python": sys.version, "decided by": kept_facts.source_digest([__file__])}, said, documents)


def files_of_solutions(ctx: Context) -> Dict[str, Set[str]]:
    """``{solution id: the files of all its implementations and of its interface}``."""
    from esoi.structure.structure_check.rules.entry_rules import declarations
    from esoi.structure.intent_registry.specify_from_code import declarations as declared_module
    out: Dict[str, Set[str]] = defaultdict(set)
    for row in ctx.registry.implementations:
        file = artifacts.code_of(row).partition("::")[0].strip()
        if file.endswith(".py"):
            out[row.get("solution_id", "")].add(file)
    for sid, one in declarations(ctx).items():
        out[sid].add(str(one["file"]))
    for (sid, _), one in declared_module.scan(ctx.config).implementations.items():
        out[sid].add(one.file)
    return out


def moved_everywhere(held: Dict[str, Any], state: State) -> bool:
    """Whether something changed that counts for every id."""
    loading, before = held["loading"], held["said"]
    if held["shared"] != state.shared:
        return True
    if any(before.get(file, {}).get("effects") != state.said.get(file, {}).get("effects") for file in loading["files"]):
        return True
    return any(body_moved(before.get(file), state.said.get(file), name) for file, names in loading["ran"].items() for name in names)


def ids_to_run(ctx: Context, held: Dict[str, Any], state: State) -> Set[str]:
    """The ids of the last check whose example the changes since then can reach."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import import_scan
    before = held["said"]
    changed = {file for file in set(before) | set(state.said) if before.get(file) != state.said.get(file)}
    documents = {file for file in set(held["documents"]) | set(state.documents) if held["documents"].get(file) != state.documents.get(file)}
    moved = {file for file in changed if outline_moved(before.get(file), state.said.get(file))}
    reached = import_scan.reaching(moved, import_scan.import_edges(ctx.config, sorted(state.said), held["loading"]["imports"]), {file for file, one in state.said.items() if one["unclear"]}) if moved else set()
    owned = files_of_solutions(ctx) if moved else {}
    owners: Dict[str, Set[str]] = defaultdict(set)
    for sid, files in owned.items():
        for file in files:
            owners[file].add(sid)
    out: Set[str] = set()
    for row in held["rows"]:
        used = row.get("used")
        if row["outcome"] == "no-entry" and not used:   # nothing ran: its declaration lacks something, and declarations count for every id
            continue
        settled = row["outcome"] in ANSWERING or (row.get("repeated") and not (moved and row["outcome"] == "load-error"))
        if not settled or not used:
            out.add(row["id"])
            continue
        ran, read = used["ran"], set(used["read"])
        built = set(used["solutions"]).union(*(owners.get(file, set()) for file in ran)) if moved else set()
        rests = set(ran).union(*(owned.get(sid, set()) for sid in built)) if moved else set()
        if (read & (changed | documents)) or ("*" in read and (changed or documents)) or (rests & reached) \
                or any(body_moved(before.get(file), state.said.get(file), name) for file in set(ran) & changed for name in ran[file]):
            out.add(row["id"])
    if not out and held["rows"] and moved & set(held["loading"]["files"]):   # nothing runs them, but every id loads them: one id shows whether they still load
        out.add(min(held["rows"], key=lambda row: row.get("seconds", 0.0))["id"])
    return out


def store_path(ctx: Context, name: str) -> Path:
    return ctx.root / ".esoi_cache" / f"entry-{name}.json"


def read_held(path: Path) -> Optional[Dict[str, Any]]:
    try:
        held = json.loads(path.read_text(encoding="utf-8"))
        return held if held.get("version") == VERSION else None
    except (OSError, ValueError, AttributeError):
        return None


def write_held(path: Path, held: Dict[str, Any]) -> None:
    try:
        path.parent.mkdir(exist_ok=True)
        handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=".entry-", suffix=".tmp")
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            json.dump(held, out)
        os.replace(temporary, path)
    except OSError:
        pass


def merged_loading(held: Dict[str, Any], new: Dict[str, Any]) -> Dict[str, Any]:
    ran = {file: sorted({*held["ran"].get(file, []), *new["ran"].get(file, [])}) for file in {*held["ran"], *new["ran"]}}
    imports = {file: sorted({*held["imports"].get(file, []), *new["imports"].get(file, [])}) for file in {*held["imports"], *new["imports"]}}
    return {"ran": ran, "imports": imports, "files": sorted({*held["files"], *new["files"]})}


class Plan(NamedTuple):
    """An entry check decided: what is known of the ids, and which are to be run."""
    path: Path
    state: Optional[State]              # None when nothing is kept
    held: Optional[Dict[str, Any]]      # the last check, when some of its rows still hold
    wanted: Optional[Dict[str, float]]  # the ids to run, in their order, with the seconds each took the last time; None for all of them


def planned(ctx: Context, name: str, globs: List[str], chain: str) -> Plan:
    """Which ids of the entry check ``name`` a change since its last run can reach. ``esoi check --full`` runs them all."""
    path = store_path(ctx, name)
    if not (ctx.config.cache and kept_facts.OPEN):
        return Plan(path, None, None, None)
    state = state_of(ctx, globs, chain)
    held = read_held(path) if kept_facts.OPEN[-1].read else None
    if held is None or moved_everywhere(held, state):
        return Plan(path, state, None, None)
    unchanged = (held["said"], held["documents"]) == (state.said, state.documents)
    if "error" in held:    # the check did not run: it is tried again as soon as anything changed
        return Plan(path, state, held if unchanged else None, {} if unchanged else None)
    reached = set() if unchanged else ids_to_run(ctx, held, state)
    wanted = {row["id"]: row.get("seconds", 0.0) for row in held["rows"] if row["id"] in reached}
    return Plan(path, state, held, wanted) if len(wanted) < len(held["rows"]) else Plan(path, state, None, None)


def said_of(row: Dict[str, Any]) -> Dict[str, Any]:
    """What a row reports: all but the time it took and what this module keeps in it."""
    return {name: value for name, value in row.items() if name not in ("seconds", "used", "repeated")}


def keep(plan: Plan, loading: Dict[str, Any], rows: List[Dict[str, Any]], error: Any = None) -> None:
    if plan.state is not None:
        held = {"version": VERSION, "shared": plan.state.shared, "said": plan.state.said, "documents": plan.state.documents, "loading": loading, "rows": rows}
        write_held(plan.path, held if error is None else {**held, "error": error})


def finished(plan: Plan, found: Any) -> Any:
    """Every row, those just run (``found``: ``{"rows": [...], "loading": {...}}``) in the place of their older ones, kept for the next check. A dict with ``error`` is returned as it is and
    kept only until something changes."""
    if plan.held is not None and "error" in plan.held:
        return plan.held["error"]
    if isinstance(found, list):    # a check that keeps nothing asks for the rows alone
        return found
    loading = {"ran": {}, "files": [], "imports": {}, **(found.get("loading") or {})}
    if "rows" not in found:
        keep(plan, loading, [], found)
        return found
    out = found["rows"]
    if plan.held is not None:
        before = {row["id"]: row for row in plan.held["rows"]}
        fresh = {row["id"]: {**row, "repeated": said_of(row) == said_of(before[row["id"]])} for row in out if row["id"] in before}
        out = [fresh.get(row["id"], row) for row in plan.held["rows"]]
        loading = merged_loading(plan.held["loading"], loading)
    keep(plan, loading, out)
    return out
