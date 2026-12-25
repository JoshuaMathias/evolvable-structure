"""Leave ESOI without rewriting the code: ``esoi select --standalone FILE.py`` writes one small file that stands in for the package.

The file holds today's choice for each solution, and the names a program imports: ``solution``, ``implementation``, ``register``, ``resolve`` and ``override``. Import them from
it instead of from ``esoi`` and every call runs what it ran before, with no package, no specifications and no ``esoi.toml``. It leaves out what
only ESOI does: the environment and context layers, assembling by name, and measuring."""
from __future__ import annotations

import ast
from pathlib import Path
from esoi.terminal_text import failure

NAMES = ("solution", "implementation", "register", "resolve", "override")

FORM = '''"""Written by `esoi select --standalone`: runs the implementation chosen for each solution, without ESOI. Yours to edit."""
import contextlib
import functools
import importlib

# solution: (the implementation it runs, {{implementation: the module it is in}})
CHOSEN = {{
{chosen}
}}
DECLARED = {{}}   # (solution, implementation) -> its code, filled as the modules are imported


def implementation(solution_id, name=None, *ignored, **also_ignored):
    def declare(code):
        DECLARED[(solution_id, (name or code.__name__).lower())] = code
        return code
    return declare


def register(solution_id, name, target, *ignored, **also_ignored):
    DECLARED[(solution_id, name.lower())] = target


def resolve(solution_id, using=None):
    default, modules = CHOSEN.get(solution_id, ("", {{}}))
    declared = [name for sid, name in DECLARED if sid == solution_id]
    name = (using or default or (declared[0] if len(declared) == 1 else "")).lower()
    if (solution_id, name) not in DECLARED and name in modules:
        importlib.import_module(modules[name])
    if (solution_id, name) not in DECLARED:
        raise LookupError(f"no implementation {{name!r}} of {{solution_id!r}}: name one in CHOSEN of {{__file__}}")
    return DECLARED[(solution_id, name)]


@contextlib.contextmanager
def override(solution_id, name):
    before = CHOSEN.get(solution_id, ("", {{}}))
    CHOSEN[solution_id] = (name, before[1])
    try:
        yield
    finally:
        CHOSEN[solution_id] = before


def solution(solution_id, *ignored, **also_ignored):
    def declare(interface):
        if isinstance(interface, type):
            return interface

        @functools.wraps(interface)
        def call(*args, using=None, **kwargs):
            return resolve(solution_id, using)(*args, **kwargs)
        return call
    return declare
'''


def text_of(config) -> str:
    """The stand-in's source for the project of ``config``."""
    from esoi.runtime.implementation_selection.selection_cascade import snapshot
    lines = [f"    {sid!r}: ({entry.get('default', '')!r}, {dict(sorted(entry['modules'].items()))!r})," for sid, entry in sorted(snapshot(config).items()) if entry.get("modules")]
    return FORM.format(chosen="\n".join(lines))


def importers(config) -> dict:
    """``{file: the names it imports from esoi that the stand-in lacks}`` for each file of the project's code that imports esoi."""
    from esoi.structure.intent_registry.parsed_source import nodes_of, tree_of
    from esoi.structure.intent_registry.specify_from_code.declarations import code_files, imports_esoi_node
    found = {}
    for rel in code_files(config):
        tree = tree_of(config.root / rel)
        nodes = [n for n in nodes_of(tree) if imports_esoi_node(n)] if tree is not None else []
        if nodes:
            found[rel] = sorted({a.name for n in nodes for a in n.names if not (isinstance(n, ast.ImportFrom) and n.module == "esoi" and a.name in NAMES)})
    return found


def write(config, path: Path, say=print) -> int:
    """Write the stand-in and say what is left to do; 2 when the file exists."""
    if path.exists():
        say(failure(f"{path} exists; nothing is overwritten"))
        return 2
    path.write_text(text_of(config), encoding="utf-8")
    files = importers(config)
    more = "; ".join(f"{rel} uses {', '.join(names)}" for rel, names in files.items() if names)
    say(f"Wrote {path}. To leave ESOI: 1. import from this file instead of esoi in: {', '.join(files) or 'no file of yours imports esoi'}"
        + (f". This file has no replacement for what assembles or measures, so take these lines out: {more}" if more else "") + f"; 2. delete {config.structure_dir}/, "
        f"{config.evaluation_dir}/ (its cases and results), .esoi_cache/ and the esoi settings (esoi.toml, or [tool.esoi] in pyproject.toml); 3. `pip uninstall esoi`. "
        "The implementations themselves are plain functions and classes, unchanged by their decorator.")
    return 0
