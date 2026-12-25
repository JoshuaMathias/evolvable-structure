"""Which test files a change of the code can reach (``esoi affects --tests``), so that somebody who is developing runs those and leaves the whole suite for before a push.

A test file is listed when it changed, or when it imports a changed file, directly or not, also inside a function. So is one that names a solution, in a string, whose implementation changed
or imports what changed, because that is how a solution is run and assembled; the module that declares a solution names it too, so a test of what needs a solution reaches its
implementations. ``"package.module"`` in a string counts as an import, as in ``python -m package.module``, and a ``conftest.py`` counts for every test below its folder. A file that is not Python
counts as changed code in whatever names it, its folder or its kind (``*.csv``). What sets up every test (``pyproject.toml``, ``pytest.ini``, ``esoi.toml``) reaches all of them, and a
test that imports by a name it works out is always listed.

It reads what the files say and runs nothing, so it can't see everything: a module that loads others by a name it works out, or a path put together from parts. That is why the whole suite
still runs before a push."""
from __future__ import annotations

import ast
import subprocess
import sys
from collections import defaultdict
from pathlib import PurePosixPath
from typing import Dict, List, Optional, Set, Tuple

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry import intents, kept_facts
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.parsed_source import nodes_of, tree_of
from esoi.structure.intent_registry.tables import repo_files

FOR_ALL = {"pyproject.toml", "pytest.ini", "setup.cfg", "tox.ini", "esoi.toml"}
LONGEST = 200   # a longer string is a text, not a name


def names_held(config: Config, file: str) -> Set[str]:
    """The strings of a Python file that could name a module, a file, a folder or a kind of file."""
    def work_out() -> List[str]:
        tree = tree_of(config.root / file)
        texts = {node.value for node in nodes_of(tree) if isinstance(node, ast.Constant) and isinstance(node.value, str)} if tree is not None else set()
        return sorted(one for one in texts if 0 < len(one) <= LONGEST and not any(c.isspace() for c in one))
    return set(kept_facts.of_file("names a file holds", config.root / file, work_out, [__file__]))


def is_test(file: str) -> bool:
    name = PurePosixPath(file).name
    return name.endswith(".py") and (name.startswith("test_") or name.endswith("_test.py"))


def named_by(changed: str, held: Set[str]) -> bool:
    """Whether one of a file's strings names the changed file, the folder it is in, or its kind."""
    path = PurePosixPath(changed)
    folder = path.parent.name
    for one in held:
        last = one.rstrip("/").rsplit("/", 1)[-1]
        if last == path.name or (folder and last == folder) or (path.suffix and (last == path.suffix or (last.startswith("*") and last.endswith(path.suffix)))):
            return True
    return False


def dotted_names(config: Config, file: str) -> Set[str]:
    """The names a Python file can be imported by, from each folder imports are looked up in."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import import_scan
    here, out = config.root.resolve() / file, set()
    for root in import_scan.search_roots(config):
        if root in here.parents:
            parts = here.relative_to(root).with_suffix("").parts
            out.add(".".join(parts[:-1] if parts[-1] == "__init__" else parts))
    return out - {""}


def files_of_solutions(config: Config) -> Dict[str, Set[str]]:
    """``{solution id: the files of all its implementations}``, from the specifications and the declarations in the code."""
    from esoi.structure.intent_registry import artifacts, registry
    from esoi.structure.intent_registry.specify_from_code import declarations
    out: Dict[str, Set[str]] = defaultdict(set)
    for row in registry.load_shared(config).implementations:
        file = artifacts.code_of(row).partition("::")[0].strip()
        if file.endswith(".py"):
            out[row.get("solution_id", "")].add(file)
    for (sid, _), one in declarations.scan(config).implementations.items():
        out[sid].add(one.file)
    return out


def reached(config: Config, changed: List[str]) -> Tuple[List[str], int]:
    """``(the test files the changed files can reach, how many test files there are)``, files from the root."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import import_scan
    code = [file for file in repo_files(config.root) if file.endswith(".py")]
    tests = [file for file in code if is_test(file)]
    if any(PurePosixPath(one).name in FOR_ALL for one in changed):
        return tests, len(tests)
    roots, base = import_scan.search_roots(config), config.root.resolve()
    held = {file: names_held(config, file) for file in code}
    edges: Dict[str, Set[str]] = import_scan.import_edges(config, code, {})
    imported = {file: import_scan.names_of(base / file, roots) for file in code}
    for file, names in held.items():
        if imported[file] is None or not imported[file][1]:    # it imports by a name it works out: its strings are a table of all it could load, not what it does load
            continue
        for one in names:
            if "." in one and all(part.isidentifier() for part in one.split(".")):
                edges[file] |= {rel for found in import_scan.module_files(roots, one) if (rel := import_scan.relative_in(base, found)) is not None}
    built = files_of_solutions(config)
    for file, names in held.items():
        for sid in names & set(built):    # it names a solution, which is how one is run, assembled or declared: any of its implementations may be the one that runs
            edges[file] |= built[sid]
    moved: Set[str] = set()
    for one in changed:
        if one in edges:
            moved.add(one)
        elif one.endswith(".py"):    # it is gone: whoever imports it by name still does
            gone = dotted_names(config, one)
            moved |= {file for file, found in imported.items() if found is not None and gone & found[0]}
        else:
            moved |= {file for file, names in held.items() if named_by(one, names)}
    unclear = {file for file in tests if imported[file] is None or not imported[file][1]}
    files = import_scan.reaching(moved, edges, unclear)
    folders = [str(PurePosixPath(file).parent) for file in files if PurePosixPath(file).name == "conftest.py"]
    return [one for one in tests if one in files or any(folder == "." or one.startswith(folder + "/") for folder in folders)], len(tests)


def changed_files(config: Config, since: str) -> Optional[List[str]]:
    """The files git finds changed since a commit, with those it doesn't hold yet, from the project's root; None when it can't say."""
    out: Set[str] = set()
    for words in (["diff", "--name-only", "--no-renames", "--relative", "-z", since, "--"], ["ls-files", "--others", "--exclude-standard", "-z"]):
        done = subprocess.run(["git", *words], cwd=config.root, capture_output=True, text=True)
        if done.returncode:
            return None
        out |= {one for one in done.stdout.split("\0") if one}
    return sorted(out)


def run_cli(config: Config, file: str = "", since: str = "HEAD") -> int:
    """``esoi affects --tests [FILE] [--since COMMIT]``: the files on standard output, the count beside it."""
    changed = [file] if file else changed_files(config, since)
    if changed is None:
        print(failure(f"Git can't say what changed since {since!r}. Name one changed file: `esoi affects --tests FILE`"), file=sys.stderr)
        return 2
    with intents.one_state(config):
        found, count = reached(config, changed)
    print("\n".join(found), end="\n" if found else "")
    print(f"{len(found)} of {amount(count, 'test file')} can be reached by {amount(len(changed), 'changed file')}; run the whole suite before a push", file=sys.stderr)
    return 0
