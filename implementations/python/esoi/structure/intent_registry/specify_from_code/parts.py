"""The specification of every function and class, read from what is already written: ``esoi parts [FILE|SOLUTION|NAME]``.

A small part needs one line, what it is for, and that is the first sentence of its docstring. The rest is read from the code: what it takes and returns, what it uses, how many other parts
depend on it, and the solution whose implementation it belongs to. Nothing is kept in a second place, so nothing can disagree, and a part that is only read costs nothing when it runs.

What is worth doing next is read from the same facts. Work on a part is worth more the more depends on it and the more often it changes, so the list names the few parts high in both that lack
something: a purpose, when there is none, or a solution of its own, when it is used across solutions and keeps changing. The two counts only stand for value: a list is a place to look, never a
finding, and whether a part becomes a solution is a judgement (it has a purpose no other solution holds, alternatives that could compete, and lasting use).

What was learned about a part goes in the ``knowledge`` of the solution it belongs to, or in its docstring when whoever calls it has to know."""
from __future__ import annotations

import ast
import json
import subprocess
from dataclasses import asdict, dataclass, field
from fnmatch import fnmatch
from pathlib import Path
from typing import Callable, Dict, List, Optional, Set, Tuple

from esoi.terminal_text import failure
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.parsed_source import decorator_calls, first_string, nodes_of, tree_of
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.tables import ids

SKIP = {"vendor", "__pycache__", "build", "dist", ".venv", "tests"}
SHOWN = 5
Place = Tuple[str, str]     # (module, name)


@dataclass
class Part:
    """One function or class: what it is for as its author wrote it, and what the code says of it."""
    name: str
    file: str
    line: int
    purpose: str
    takes: str
    gives: str
    solution: str
    raised: bool = False                    # it is the interface or an implementation of a solution, which has a specification of its own
    uses: List[str] = field(default_factory=list)
    used_by: int = 0
    solutions_using: int = 0
    changes: int = 0

    @property
    def weight(self) -> int:
        return (1 + self.used_by) * (1 + self.changes)

    @property
    def lacks(self) -> str:
        if not self.purpose:
            return "a purpose: write the first sentence of its docstring"
        if not self.raised and self.solutions_using >= 3 and self.changes >= 3:
            return f"perhaps a solution of its own: {self.solutions_using} solutions use it and its file changed {self.changes} times"
        return ""


def first_sentence(text: Optional[str]) -> str:
    """What a docstring says the part is for: its first paragraph, up to the end of the first sentence."""
    paragraph = " ".join((text or "").strip().split("\n\n")[0].split())
    for at, letter in enumerate(paragraph):
        if letter in ".?!" and paragraph[at + 1:at + 2] in ("", " ") and not paragraph[:at].endswith(("e.g", "i.e", "etc")):
            return paragraph[:at + 1]
    return paragraph


def signature(node: ast.AST) -> Tuple[str, str]:
    if isinstance(node, ast.ClassDef):
        return ", ".join(ast.unparse(b) for b in node.bases), ""
    return ast.unparse(node.args), ast.unparse(node.returns) if node.returns else ""


def names_used(node: ast.AST, known: Dict[str, Place], modules: Dict[str, str]) -> Set[Place]:
    """The parts a piece of code refers to by name, or through the module it imported."""
    out: Set[Place] = set()
    for one in ast.walk(node):
        if isinstance(one, ast.Name) and one.id in known:
            out.add(known[one.id])
        elif isinstance(one, ast.Attribute) and isinstance(one.value, ast.Name) and one.value.id in modules:
            out.add((modules[one.value.id], one.attr))
    return out


def imports(tree: ast.AST, module: str) -> Tuple[Dict[str, Place], Dict[str, str]]:
    """What the names a file imports stand for: a part of another module, or a module."""
    known: Dict[str, Place] = {}
    modules: Dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            base = ".".join(module.split(".")[:-node.level] + ([node.module] if node.module else [])) if node.level else node.module or ""
            for alias in node.names:
                known[alias.asname or alias.name] = (base, alias.name)
                modules[alias.asname or alias.name] = f"{base}.{alias.name}"
        elif isinstance(node, ast.Import):
            modules.update({alias.asname: alias.name for alias in node.names if alias.asname})
    return known, modules


def owners_of(relative: str, tree: ast.AST, registry: Registry) -> List[str]:
    """The solutions a file belongs to, from the plainest sign to the weakest: those its own ``@solution`` and ``@implementation`` name, those with an implementation whose artifacts list the
    file, and those of the most specific component that holds it."""
    declared = [first_string(call) for node in nodes_of(tree) for call in decorator_calls(node, "solution", "implementation")]
    if found := list(dict.fromkeys(sid for sid in declared if sid)):
        return found
    if found := list(dict.fromkeys(row.get("solution_id", "") for row in registry.implementations if relative in ids(row.get("artifacts", "")))):
        return found
    held = [(len(pattern), ids(row.get("solutions", ""))) for row in registry.components for pattern in ids(row.get("path", "")) if fnmatch(relative, pattern)]
    return max(held)[1] if held else []


def owner_of(node: ast.AST, owners: List[str]) -> str:
    """The solution a function or class belongs to: the one its own decorator names, else the only one its file belongs to; empty when it could be any of several."""
    own = [sid for call in decorator_calls(node, "solution", "implementation") if (sid := first_string(call))]
    return own[0] if own else owners[0] if len(owners) == 1 else ""


def change_counts(root: Path) -> Dict[str, int]:
    """How many commits changed each file; empty without git."""
    try:
        done = subprocess.run(["git", "-C", str(root), "log", "--no-merges", "--name-only", "--format=", "--relative"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return {}
    out: Dict[str, int] = {}
    for line in done.stdout.splitlines() if done.returncode == 0 else []:
        if line.endswith(".py"):
            out[line] = out.get(line, 0) + 1
    return out


def read(config: Config, registry: Registry) -> List[Part]:
    """Every function and class of the project's code (a class counts as one part, with its methods)."""
    changes = change_counts(config.root)
    parts: Dict[Place, Part] = {}
    users: Dict[Place, Set[Tuple[str, str, str]]] = {}
    for base in [config.root / p for p in config.python_path or ["."]]:
        for path in sorted(p for p in base.rglob("*.py") if not SKIP & set(p.relative_to(base).parts) and not any(x.startswith(".") for x in p.relative_to(base).parts)):
            relative = path.relative_to(config.root).as_posix()
            tree = tree_of(path)
            if tree is None or (config.evaluation_dir and relative.startswith(config.evaluation_dir + "/")):
                continue
            pieces = path.relative_to(base).with_suffix("").parts
            module = ".".join(pieces[:-1] if pieces[-1] == "__init__" else pieces)
            owners = owners_of(relative, tree, registry)
            known, modules = imports(tree, module)
            nodes = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
            known = {**known, **{n.name: (module, n.name) for n in nodes}}
            for node in nodes:
                solution = owner_of(node, owners)
                takes, gives = signature(node)
                used = names_used(node, known, modules) - {(module, node.name)}
                parts[(module, node.name)] = Part(node.name, relative, node.lineno, first_sentence(ast.get_docstring(node)), takes, gives, solution,
                                                  bool(decorator_calls(node, "solution", "implementation")), sorted(f"{m}.{n}" for m, n in used), changes=changes.get(relative, 0))
                for place in used:
                    users.setdefault(place, set()).add((module, node.name, solution))
            for node in tree.body:
                if node not in nodes and not isinstance(node, (ast.Import, ast.ImportFrom)):
                    for place in names_used(node, known, modules):
                        users.setdefault(place, set()).add((module, "", owner_of(node, owners)))
    names = {f"{m}.{n}" for m, n in parts}
    for place, part in parts.items():
        part.uses = [one for one in part.uses if one in names]
        part.used_by = len(users.get(place, ()))
        part.solutions_using = len({s for _, _, s in users.get(place, ()) if s and s != part.solution})
    return list(parts.values())


def worth_next(parts: List[Part]) -> List[Part]:
    """The parts that lack something, those where it is worth most first."""
    return sorted((p for p in parts if p.lacks), key=lambda p: (-p.weight, p.file, p.line))


def run_cli(config: Config, registry: Registry, about: str = "", as_json: bool = False, say: Callable[[str], None] = print) -> int:
    parts = read(config, registry)
    chosen = [p for p in parts if not about or about in (p.name, p.solution) or p.file == about or p.file.endswith("/" + about.lstrip("./"))]
    if not chosen:
        say(failure(f"No function or class here is in a file, belongs to a solution or has the name {about!r}"))
        return 2
    if as_json:
        say(json.dumps([asdict(p) for p in chosen], indent=1))
        return 0
    if about:
        for p in chosen:
            say(f"{p.name}: {p.purpose or '(no purpose written)'}")
            say(f"  {p.file}:{p.line}  takes ({p.takes}){' and gives ' + p.gives if p.gives else ''}; used by {p.used_by}; part of {p.solution or 'no solution'}{' (its own specification)' if p.raised else ''}")
    said = sum(bool(p.purpose) for p in chosen)
    say(f"{said} of {len(chosen)} functions and classes say what they are for.")
    top = worth_next(chosen)
    if top:
        say(f"Worth most next ({min(SHOWN, len(top))} of {len(top)}):")
        for p in top[:SHOWN]:
            say(f"  {p.name} ({p.file}:{p.line}), used by {p.used_by}, changed {p.changes} times, lacks {p.lacks}")
    return 0
