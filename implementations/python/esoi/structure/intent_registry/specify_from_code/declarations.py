"""Declarations in code, read without importing it, and kept in step with the specifications.

``esoi.runtime.implementation_selection.declare`` lets code declare a solution (``@solution("id")``) and its alternatives (``@implementation("id",
"name")``, or ``register("id", "name", target)`` for another package's class). The specifications still hold the rest of the
intent (problem, ideal, metric, the human text), so the two must agree. This module is the bridge, and it derives
instead of asking for a second copy:

* ``scan`` reads the declarations from the source files of the measured code (``code_paths``) with ``ast``;
* ``drift`` reports what the code declares and the specifications lack (rule S30), so a new alternative cannot ship unrecorded;
* ``sync`` writes the missing rows, filling only what the code knows (the id, the file, the signature as the solution's
  parameters and outputs, the docstring as its purpose) and never overwriting a cell a person wrote. The text only a
  person can write stays empty, and ``esoi check`` names it. Where several implementations are declared and nothing is
  selected, it selects the one that ran before (``ran_before``), so adding an alternative never breaks the callers;
  ``drift`` fails while nothing is.
"""
from __future__ import annotations

import ast
import subprocess
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import artifacts, intents, kept_facts, lost_files
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.parsed_source import nodes_of, tree_of
from esoi.structure.intent_registry.specs import TEMPLATE_DATA, fields, load_template
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.tables import ids, once_per_snapshot, read_csv, read_header, write_csv

DECORATORS = {"solution", "implementation"}
SKIP_PARTS = {"vendor", "__pycache__", "build", "dist", ".venv"}


@dataclass
class SolutionDecl:
    solution_id: str
    file: str
    line: int
    name: str = ""
    purpose: str = ""
    parameters: str = ""
    outputs: str = ""
    port: str = ""
    kind: str = ""      # the ``kind`` keyword of ``@solution`` (event, evaluate or store), empty when the code gives none
    entry: str = ""     # the ``entry`` keyword: the method the one-line call runs
    example: object = None   # the ``example`` keyword when it is a literal the call accepts offline (shown in the README)
    has_example: bool = False
    example_text: str = ""   # the example as the code writes it, which gives the same value again


@dataclass
class ImplementationDecl:
    solution_id: str
    name: str
    file: str
    line: int
    purpose: str = ""

    @property
    def implementation_id(self) -> str:
        return f"{self.solution_id}:{self.name}"


@dataclass
class Declared:
    solutions: Dict[str, SolutionDecl] = field(default_factory=dict)
    implementations: Dict[Tuple[str, str], ImplementationDecl] = field(default_factory=dict)


def title(text: str) -> str:
    words = text.replace("_", " ").replace("-", " ").strip()
    return words[:1].upper() + words[1:]


def string_arg(node: ast.AST) -> Optional[str]:
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def imports_esoi_node(node: ast.AST) -> bool:
    """Whether one node imports esoi, or (inside esoi itself) the decorators from the sibling ``runtime`` module."""
    if isinstance(node, ast.ImportFrom):
        return (node.module or "").split(".")[0] == "esoi" or bool(node.level and (node.module or "") == "runtime")
    return isinstance(node, ast.Import) and any(a.name.split(".")[0] == "esoi" for a in node.names)


def imports_esoi(tree: ast.AST) -> bool:
    return any(imports_esoi_node(node) for node in nodes_of(tree))


def decorator_call(node: ast.AST) -> Optional[Tuple[str, ast.Call]]:
    if not isinstance(node, ast.Call):
        return None
    func = node.func
    word = func.id if isinstance(func, ast.Name) else func.attr if isinstance(func, ast.Attribute) else ""
    return (word, node) if word in DECORATORS else None


def first_paragraph(doc: Optional[str]) -> str:
    return " ".join((doc or "").strip().split("\n\n")[0].split())


def signature(node: ast.AST) -> Tuple[str, str]:
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return "", ""
    args = ast.unparse(node.args)
    return args, ast.unparse(node.returns) if node.returns else ""


def literal(node: Optional[ast.AST]) -> Tuple[object, bool]:
    """``(value, True)`` when the node is a Python literal, else ``(None, False)``."""
    if node is None:
        return None, False
    try:
        return ast.literal_eval(node), True
    except (ValueError, SyntaxError):
        return None, False


def scan_file(rel: str, text: str, out: Declared) -> None:
    """``scan_tree`` for source text."""
    try:
        scan_tree(rel, ast.parse(text), out)
    except SyntaxError:
        return


def solution_decl(sid: str, rel: str, node: ast.AST, call: ast.Call, purpose: str) -> SolutionDecl:
    """The solution a ``@solution("id", kind=, entry=, example=)`` decorator declares on ``node``."""
    params, returns = signature(node)
    keywords = {k.arg: k.value for k in call.keywords if k.arg}
    example, has_example = literal(keywords.get("example"))
    return SolutionDecl(sid, rel, node.lineno, node.name, purpose, params, returns,
                        node.name if isinstance(node, ast.ClassDef) else "",
                        string_arg(keywords["kind"]) or "" if "kind" in keywords else "",
                        string_arg(keywords["entry"]) or "" if "entry" in keywords else "",
                        example, has_example, ast.unparse(keywords["example"]) if has_example else "")


def implementation_decl(sid: str, rel: str, node: ast.AST, call: ast.Call, purpose: str) -> ImplementationDecl:
    """The implementation an ``@implementation("id", "name")`` decorator declares on ``node``; its name defaults to the node's."""
    given = string_arg(call.args[1]) if len(call.args) > 1 else None
    given = given or next((string_arg(k.value) for k in call.keywords if k.arg == "name"), None)
    name = (given or node.name).strip().lower()
    return ImplementationDecl(sid, name, rel, node.lineno, purpose)


def declare_decorated(rel: str, node: ast.AST, out: Declared) -> None:
    """Record the solution or implementation each ``@solution`` / ``@implementation`` decorator of a function or class declares."""
    for decorator in node.decorator_list:
        found = decorator_call(decorator)
        if not found or not found[1].args or string_arg(found[1].args[0]) is None:
            continue
        kind, call = found
        sid = string_arg(call.args[0]) or ""
        purpose = first_paragraph(ast.get_docstring(node))
        if kind == "solution":
            out.solutions[sid] = solution_decl(sid, rel, node, call, purpose)
        else:
            decl = implementation_decl(sid, rel, node, call, purpose)
            out.implementations[(sid, decl.name)] = decl


def declare_registered(rel: str, node: ast.Call, out: Declared) -> None:
    """Record the implementation a ``register("solution", "name", ...)`` call declares."""
    word = node.func.id if isinstance(node.func, ast.Name) else node.func.attr
    strings = [string_arg(a) for a in node.args[:2]]
    if word == "register" and len(strings) == 2 and all(strings):
        name = (strings[1] or "").strip().lower()
        out.implementations[(strings[0] or "", name)] = ImplementationDecl(strings[0] or "", name, rel, node.lineno)


def scan_tree(rel: str, tree: Optional[ast.Module], out: Declared) -> None:
    if tree is None or not imports_esoi(tree):
        return
    for node in nodes_of(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            declare_decorated(rel, node, out)
        elif isinstance(node, ast.Call) and isinstance(node.func, (ast.Name, ast.Attribute)):
            declare_registered(rel, node, out)


def code_files(config: Config) -> List[str]:
    """The Python files of the measured code that lie inside the repository, repository-relative."""
    return list(once_per_snapshot(("code files", str(config.root), tuple(config.code_paths)), lambda: found_code_files(config)))


def found_code_files(config: Config) -> List[str]:
    found: List[str] = []
    for entry in config.code_paths:
        base = (config.root / entry).resolve()
        if not base.is_relative_to(config.root):
            continue
        paths = [base] if base.is_file() else sorted(base.rglob("*.py")) if base.is_dir() else []
        for path in paths:
            rel = path.relative_to(config.root)
            if path.suffix == ".py" and not (set(rel.parts) & SKIP_PARTS):
                found.append(rel.as_posix())
    return sorted(set(found))


def kept_comparisons(config: Config) -> List[str]:
    """The ``score.py`` of each comparison that ``esoi compare --keep`` wrote: its ``register`` lines name the ways there are, although it is no code that is measured."""
    def found() -> List[str]:
        files = sorted(config.evaluation.glob("*/score.py")) if config.evaluation.is_dir() else []
        said = {path: path.read_text(encoding="utf-8", errors="replace") for path in files}
        return [path.relative_to(config.root).as_posix() for path, text in said.items() if "labelled(" in text and "register(" in text]
    return list(once_per_snapshot(("kept comparisons", str(config.root)), found))


def kept_ways(config: Config) -> Dict[Tuple[str, str], str]:
    """``{(component, name): solution}`` of every way that a kept comparison registers."""
    return {(Path(one.file).parent.name, name): sid for (sid, name), one in scan(config, kept_comparisons(config)).implementations.items()}


def kept_targets(config: Config) -> Dict[Tuple[str, str], str]:
    """``{(solution, name): "wards.py:by_rules"}`` of every way that a kept comparison registers by where its function is, read without running anything."""
    out: Dict[Tuple[str, str], str] = {}
    for rel in kept_comparisons(config):
        tree = tree_of(config.root / rel)
        for node in ast.walk(tree) if tree is not None else ():
            if isinstance(node, ast.Call) and getattr(node.func, "id", getattr(node.func, "attr", "")) == "register" and len(node.args) == 3 and all(map(string_arg, node.args)):
                sid, name, target = map(string_arg, node.args)
                out[(str(sid), str(name).strip().lower())] = str(target)
    return out


def take_new_ways(config: Config) -> List[str]:
    """Write the specification of each way that somebody added to a kept comparison with a ``register`` line, so that it is measured, compared and adopted like the others; one line for each."""
    found, loaded = scan(config, kept_comparisons(config)), registry_of(config)
    there, solutions = {r.get("implementation_id", "") for r in loaded.implementations}, {r.get("solution_id", "") for r in loaded.every_solution()}
    new = {key: one for key, one in found.implementations.items() if key[0] in solutions and one.implementation_id not in there}
    if not new or lost_files.lost(config):
        return []
    sync(config, loaded, Declared({}, new))
    return [f"{sid}: {name} is new in {one.file}, and is now compared with the others. If you wrote it after looking at these examples, it may do better on them than on others: test it on some that you hadn't looked at" for (sid, name), one in new.items()]


def registry_of(config: Config) -> Registry:
    from esoi.structure.intent_registry import registry
    return registry.load(config)


def scan(config: Config, files: Optional[List[str]] = None) -> Declared:
    """Every solution and implementation the code declares, found by reading the source (nothing is imported)."""
    out = Declared()
    for rel in files if files is not None else sorted({*code_files(config), *kept_comparisons(config)}):
        path = config.root / rel
        if path.is_file():
            found = declared_in(path, rel)
            out.solutions.update(found.solutions)
            out.implementations.update(found.implementations)
    return out


def declared_in(path: Path, rel: str) -> Declared:
    """What one file declares, worked out once per content. An example comes back from its source text, because JSON would turn a tuple into a list."""
    def work_out() -> Dict[str, List[Dict[str, Any]]]:
        found = Declared()
        scan_tree(rel, tree_of(path), found)
        return {"solutions": [{**asdict(d), "example": None} for d in found.solutions.values()],
                "implementations": [asdict(d) for d in found.implementations.values()]}
    rows = kept_facts.of_file("declarations", path, work_out, [__file__], rel)
    return Declared({row["solution_id"]: SolutionDecl(**{**row, "example": ast.literal_eval(row["example_text"]) if row["has_example"] else None}) for row in rows["solutions"]},
                    {(row["solution_id"], row["name"]): ImplementationDecl(**row) for row in rows["implementations"]})


def spec_of(decl: ImplementationDecl, sid: str, spec_rows, declared: Declared):
    """The implementation specification of a declared implementation: the one with its id, else (a specification whose id follows no pattern) the only one
    whose path is the declaring file when it is also the only declaration there. None when there is none."""
    spec_row = spec_rows.get(decl.implementation_id)
    if spec_row is None:
        alone = [r for r in spec_rows.values() if r.get("solution_id") == sid and (artifacts.code_of(r)).strip() == decl.file]
        siblings = [d for (s, _), d in declared.implementations.items() if s == sid and d.file == decl.file]
        spec_row = alone[0] if len(alone) == 1 and len(siblings) == 1 else None
    return spec_row


def implementation_drift(decl: ImplementationDecl, sid: str, name: str, spec_rows, solutions, declared: Declared) -> List[str]:
    """S30 lines for one declared implementation: its solution is known, its specification exists, and the specification points at the declaring file."""
    if sid not in solutions and sid not in declared.solutions and not sid.startswith("@"):
        return [f"S30 {sid}:{name}: declared at {decl.file}:{decl.line} for a solution that is neither declared "
                "nor in solutions.csv"]
    spec_row = spec_of(decl, sid, spec_rows, declared)
    if spec_row is None:
        return [f"S30 {decl.implementation_id}: declared at {decl.file}:{decl.line} but implementations.csv has no "
                "such specification (`esoi specs sync` writes it)"]
    if (artifacts.code_of(spec_row)).strip().split("::")[0] != decl.file and decl.line:
        return [f"S30 {decl.implementation_id}: declared in {decl.file} but its specification's `artifacts` says "
                f"{(spec_row.get('filepath') or '').strip() or 'nothing'} (`esoi specs sync` adds the code to the artifacts; "
                "a wrong one is yours to correct)"]
    return []


def drift(config: Config, registry: Registry, declared: Declared) -> List[str]:
    """What the code declares and the specifications do not say, as S30 lines."""
    solutions = {r.get("solution_id", "") for r in registry.every_solution()}
    spec_rows = {r.get("implementation_id", ""): r for r in registry.implementations}
    bad: List[str] = []
    for sid, decl in sorted(declared.solutions.items()):
        if sid not in solutions:
            bad.append(f"S30 {sid}: declared at {decl.file}:{decl.line} but no solutions.csv row has that solution_id "
                       "(`esoi specs sync` writes it)")
    for (sid, name), decl in sorted(declared.implementations.items()):
        bad += implementation_drift(decl, sid, name, spec_rows, solutions, declared)
    for sid, names in unselected(config, registry, declared).items():
        bad.append(f"S30 {sid}: nothing is selected and the code declares {len(names)} implementations ({', '.join(names)}), so a call of it can't know which to run and fails; "
                   f"`esoi specs sync` selects the one that ran before, and `esoi specs set {sid} selected NAME --by person` the one you name")
    return bad


def unselected(config: Config, registry: Registry, declared: Declared) -> Dict[str, List[str]]:
    """``{solution: its declared implementations}`` for each solution the code declares with several implementations while nothing says which one a call runs."""
    if config.selection_table:   # an older table in the code chooses
        return {}
    out: Dict[str, List[str]] = {}
    for row in registry.every_solution():
        sid = row.get("solution_id", "")
        names = [name for solution, name in declared.implementations if solution == sid]
        if sid in declared.solutions and len(names) > 1 and not (row.get("selected") or "").strip() and not config.selection_choices.get(sid):
            out[sid] = sorted(names)
    return out


def declared_at_last_commit(config: Config, sid: str, declared: Declared) -> List[str]:
    """The implementations of a solution that its files declared at the last commit; none without version control."""
    then = Declared()
    for rel in sorted({d.file for (s, _), d in declared.implementations.items() if s == sid}):
        try:
            done = subprocess.run(["git", "show", f"HEAD:./{rel}"], cwd=config.root, capture_output=True)
        except OSError:
            return []
        if done.returncode == 0:
            scan_file(rel, done.stdout.decode("utf-8", errors="replace"), then)
    return [name for s, name in then.implementations if s == sid]


def ran_before(config: Config, sid: str, names: List[str], registry: Registry, declared: Declared) -> Tuple[str, str]:
    """``(the implementation to keep running, how that is known)`` when several are declared and none is selected: a call runs the only one there is, so it is the only one the
    specifications had, else the only one the last commit had. When neither tells, it is the one the code declares first."""
    recorded = [r.get("implementation_id", "").split(":", 1)[-1] for r in registry.implementations if r.get("solution_id") == sid]
    for found, how in ((recorded, "the only one recorded before"), (declared_at_last_commit(config, sid, declared), "the only one at the last commit")):
        kept = [name for name in names if name in found]
        if len(kept) == 1:
            return kept[0], how
    home = declared.solutions[sid].file if sid in declared.solutions else ""
    first = min(names, key=lambda name: ((d := declared.implementations[(sid, name)]).file != home, d.file, d.line))
    return first, "the one the code declares first, because nothing says which ran before"


def intent_folder(config: Config, intent_id: Optional[str]) -> Path:
    if not intent_id:
        return config.structure
    for found in intents.discover(config):
        if found.intent_id == intent_id:
            return found.folder
    raise ValueError(f"no intent {intent_id!r} in {config.structure_dir}")


def table_rows(folder: Path, name: str, key: str, template: Dict[str, List[Dict[str, str]]], entity: str):
    path = folder / name
    needed = ["solution_id"] if entity == "implementation" else []   # an implementation always says whose it is, also in a file that began as only a header
    if path.is_file() and (header := read_header(path)):
        return header + [c for c in needed if c not in header], read_csv(path)
    from esoi.structure.intent_registry.specs_edit import LINK_COLUMNS
    extra = ["sub_intent", "uses_solution_ids"] if entity == "implementation" else LINK_COLUMNS.get(entity, [])
    columns = [key] + fields(template, entity, True)
    columns += [c for c in extra if c not in columns]   # without its links a specification would name what does not name it back
    return columns + [c for c in needed if c not in columns], []


def blank(columns: List[str], **given: str) -> Dict[str, str]:
    row = {c: "" for c in columns}
    row.update({k: v for k, v in given.items() if k in columns})
    return row


def code_home(config: Config, default: Path, file: str) -> Path:
    """The folder a new specification about the code in ``file`` is written to: the nearest folder beside the code that holds it
    (specifications kept beside the code), else ``default`` (the intent folder)."""
    path = (config.root / file).resolve()
    near = [f for f in intents.beside_folders(config) if f.resolve() == path.parent or f.resolve() in path.parents]
    return max(near, key=lambda f: len(f.parts)) if near else default


def holder(config: Config, default: Path, name: str, key: str, ident: str) -> Path:
    """The folder whose ``name`` file holds the specification ``ident`` (``default`` when none does)."""
    for _, folder in intents.folders(config):
        if any(r.get(key, "") == ident for r in read_csv(folder / name)):
            return folder
    return default


class HeldTables:
    """The solutions and implementations tables of each folder a sync touches, read once and written back when changed."""

    def __init__(self, template: Dict[str, List[Dict[str, str]]]) -> None:
        self.template = template
        self.held: Dict[Path, Dict[str, Any]] = {}

    def of(self, folder: Path) -> Dict[str, Any]:
        if folder not in self.held:
            sol_cols, sol_rows = table_rows(folder, "solutions.csv", "solution_id", self.template, "solution")
            imp_cols, imp_rows = table_rows(folder, "implementations.csv", "implementation_id", self.template, "implementation")
            self.held[folder] = {"sc": sol_cols, "sr": sol_rows, "ic": imp_cols, "ir": imp_rows, "changed": False}
        return self.held[folder]

    def write(self) -> None:
        for folder, t in self.held.items():
            if t["changed"]:
                write_csv(folder / "solutions.csv", t["sc"], t["sr"])
                write_csv(folder / "implementations.csv", t["ic"], t["ir"])


def add_solution(config: Config, default: Path, tables: HeldTables, sid: str, decl: SolutionDecl, declared: Declared) -> str:
    """Add the row of a declared solution the specifications lack; returns the line describing it."""
    names = sorted(n for s, n in declared.implementations if s == sid)
    t = tables.of(code_home(config, default, decl.file))
    row = blank(t["sc"], solution_id=sid, name=title(decl.name or sid), purpose=decl.purpose,
                parameters=decl.parameters, outputs=decl.outputs, interface_name=decl.port, implementations=";".join(names),
                selected=names[0] if len(names) == 1 else "")   # with several, `keep_running` selects
    t["sr"].append(row)
    t["changed"] = True
    return f"solutions.csv: add {sid} (from {decl.file}:{decl.line})"


def sync_implementation(config: Config, default: Path, tables: HeldTables, sid: str, decl: ImplementationDecl, known_specs: set) -> List[str]:
    """Add the specification of a declared implementation the specifications lack, or add the code to the artifacts of the one they have."""
    if decl.implementation_id not in known_specs:
        t = tables.of(code_home(config, default, decl.file))
        t["ir"].append(blank(t["ic"], implementation_id=decl.implementation_id, solution_id=sid, artifacts=decl.file,
                             name=title(decl.name), description=decl.purpose))
        t["changed"] = True
        return [f"implementations.csv: add {decl.implementation_id} (from {decl.file}:{decl.line})"]
    t = tables.of(holder(config, default, "implementations.csv", "implementation_id", decl.implementation_id))
    spec_row = next((r for r in t["ir"] if r.get("implementation_id") == decl.implementation_id), None)
    if spec_row is not None and "artifacts" in spec_row and not artifacts.code_reference(spec_row["artifacts"]):
        spec_row["artifacts"] = artifacts.add(spec_row["artifacts"], decl.file)
        t["changed"] = True
        return [f"implementations.csv: add the code of {decl.implementation_id} to its artifacts"]
    return []


def list_in_solution(config: Config, default: Path, tables: HeldTables, sid: str, name: str, decl: ImplementationDecl) -> List[str]:
    """List a declared implementation in the `implementations` cell of its solution when neither its name nor its file is there."""
    st = tables.of(holder(config, default, "solutions.csv", "solution_id", sid))
    row = next((r for r in st["sr"] if r.get("solution_id") == sid), None)
    listed = ids(row["implementations"]) if row is not None and "implementations" in row else []
    if row is not None and "implementations" in row and name not in listed \
            and decl.file not in [e.split("::")[0] for e in listed]:
        row["implementations"] = ";".join(listed + [name])
        st["changed"] = True
        return [f"solutions.csv: list {name} in the implementations of {sid}"]
    return []


def keep_running(config: Config, default: Path, tables: HeldTables, sid: str, registry: Registry, declared: Declared) -> List[str]:
    """Select what a call ran before, when several implementations are declared and nothing is selected."""
    names = sorted(name for solution, name in declared.implementations if solution == sid)
    tables.of(holder(config, default, "solutions.csv", "solution_id", sid))   # read, unless it was added just now
    t, row = next(((held, r) for held in tables.held.values() for r in held["sr"] if r.get("solution_id") == sid), (None, None))
    if row is None or (row.get("selected") or "").strip():
        return []
    t["sc"] += [] if "selected" in t["sc"] else ["selected"]
    row["selected"], how = ran_before(config, sid, names, registry, declared)
    t["changed"] = True
    others = [name for name in names if name != row["selected"]]
    return [f"solutions.csv: select {row['selected']} for {sid} ({how}), so its callers go on as before; to use another: `esoi specs set {sid} selected {others[0]} --by person`"]


def selected_but_gone(registry: Registry, declared: Declared) -> List[str]:
    """A line for each solution whose selected implementation its code no longer declares, such as after a rename, with the command that selects another."""
    out: List[str] = []
    for row in registry.every_solution():
        sid, selected = row.get("solution_id", ""), (row.get("selected") or "").strip()
        there = {name: decl.file for (solution, name), decl in declared.implementations.items() if solution == sid}
        spec = next((r for r in registry.implementations if r.get("implementation_id") == f"{sid}:{selected}"), {})
        if selected and there and selected not in there and set(ids(spec.get("artifacts", ""))) & set(there.values()):
            out.append(f"{sid}: {selected!r} is selected but the code no longer declares it, so a call fails; select another with `esoi specs set {sid} selected {sorted(there)[0]} --by person`"
                       + (f" (declared: {', '.join(sorted(there))})" if len(there) > 1 else ""))
    return out


def sync(config: Config, registry: Registry, declared: Declared, intent_id: Optional[str] = None,
         apply: bool = True, start_over: bool = False) -> List[str]:
    """Write the solution rows and implementation specifications the code declares and the specifications lack, into the folder of
    ``intent_id`` (default the top intent), or beside the code when the specifications are kept there (each new row goes to the nearest
    folder beside the declaring file). Only cells the code knows are filled; a cell with text is never touched. A row that
    already exists is completed in the folder that holds it. Returns what changed, one line each (and writes nothing when
    ``apply`` is false). Raises ``ValueError`` when a specification file is gone while others still name its rows, unless ``start_over``."""
    if not start_over and (gone := lost_files.lost(config)):
        raise ValueError("nothing is written, because rows taken from the code would lose what the file said: "
                         + "; ".join(found.line for found in gone)
                         + ". Then run this again. If it cannot be restored, `esoi specs sync --start-over` writes only what the code knows (ids, files, signatures); "
                           "the problems, metrics and selection are then yours to write again")
    default = intent_folder(config, intent_id)
    tables = HeldTables(load_template(TEMPLATE_DATA))
    known_solutions = {r.get("solution_id", "") for r in registry.every_solution()}
    known_specs = {r.get("implementation_id", "") for r in registry.implementations}
    done: List[str] = []
    for sid, decl in sorted(declared.solutions.items()):
        if sid not in known_solutions:
            done.append(add_solution(config, default, tables, sid, decl, declared))
    for (sid, name), decl in sorted(declared.implementations.items()):
        done += sync_implementation(config, default, tables, sid, decl, known_specs)
        done += list_in_solution(config, default, tables, sid, name, decl)
    for sid in sorted(declared.solutions):
        if sum(solution == sid for solution, _ in declared.implementations) > 1 and not config.selection_table and not config.selection_choices.get(sid):
            done += keep_running(config, default, tables, sid, registry, declared)
    if apply:
        tables.write()
    return done
