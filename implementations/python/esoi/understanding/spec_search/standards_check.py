"""Run a standard's Check lines over the lines a commit adds, and install the pre-commit hook that does it.

A standard whose header carries ``**Check:**`` lines (see ``esoi.understanding.spec_search.standards_nav`` for the format and
for selecting standards by tag and path) is a rule that can be run: ``check_staged`` applies each check to the lines the
staged change ADDS, never the old code, so a repository with years of legacy adopts a standard without a waiver for every
old violation. A finding is waived at the line that causes it with ``standards-waive: <standard id> <reason>``. The
command line for this module is ``python -m esoi.understanding.spec_search.standards_nav check-staged`` and
``install-hook``. The module reads no environment; ``install_hook`` writes only the hook file.
"""
from __future__ import annotations

import ast
import re
import shlex
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

from esoi.terminal_text import amount
from esoi.understanding.spec_search.standards_nav import (WAIVER, Check, Standard, find_root, glob_to_regex, lint, load, matches,
                                                           standards_dir)


@dataclass(frozen=True)
class Finding:
    standard: str
    file: str
    line: int
    message: str
    blocks: bool = True          # False: said and tracked, and the commit goes on

    def __str__(self) -> str:
        where = f"{self.file}:{self.line}" if self.line else self.file
        return f"[{self.standard}] {where}: {self.message}"



def git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ""


def added_lines(diff: str) -> Dict[str, Dict[int, str]]:
    """File -> {line number: text} for the lines a ``-U0`` diff adds."""
    out: Dict[str, Dict[int, str]] = {}
    current, number = "", 0
    for raw in diff.splitlines():
        if raw.startswith("+++ b/"):
            current, number = raw[6:], 0
            out.setdefault(current, {})
        elif raw.startswith("@@"):
            m = re.search(r"\+(\d+)", raw)
            number = int(m.group(1)) if m else 0
        elif current and raw.startswith("+") and not raw.startswith("+++"):
            out[current][number] = raw[1:]
            number += 1
    return out


def waived(standard: str, line: str) -> bool:
    """A waiver names the standard and gives a reason of at least three words."""
    m = re.search(rf"{re.escape(WAIVER)}\s*{re.escape(standard)}\s+(.+)", line)
    return bool(m and len(m.group(1).split()) >= 3)


def waived_no_test(standard: str, line: str) -> bool:
    """A missing test is waived only by ``standards-waive: <id> no-test <reason>``, so a waiver of another check cannot cover it."""
    m = re.search(rf"{re.escape(WAIVER)}\s*{re.escape(standard)}\s+no-test\s+(.+)", line)
    return bool(m and len(m.group(1).split()) >= 3)


def undecorated_defs(source: str, added: Dict[int, str]) -> List[int]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    return [n.lineno for n in tree.body
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.decorator_list and n.lineno in added]


FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)


def own_names(tree: ast.Module, packages: List[str]) -> set:
    """The names a module binds by importing one of ``packages`` (the project's own), at the top or inside a function."""
    def own(module: str) -> bool:
        return any(module == p or module.startswith(p + ".") for p in packages)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and (node.level or own(node.module or "")):
            names |= {a.asname or a.name for a in node.names}
        elif isinstance(node, ast.Import):
            names |= {a.asname or a.name.split(".")[0] for a in node.names if own(a.name)}
    return names


def puts_in_order(function: ast.AST) -> bool:
    """Whether a function ranks: it sorts or picks by a key, or weighs with ``math``."""
    for node in ast.walk(function):
        if isinstance(node, ast.Call) and any(k.arg == "key" for k in node.keywords):
            if (getattr(node.func, "id", "") or getattr(node.func, "attr", "")) in ("sorted", "sort", "min", "max"):
                return True
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "math":
            return True
    return False


def general_logic(source: str, added: Dict[int, str], packages: List[str], new_module: bool) -> List[int]:
    """The lines where logic starts that uses nothing of the project's own ``packages``, so it would serve any project: a new module of functions that imports none of them (its first
    function), and an added top-level function that ranks with none of their names. It reads structure only: a general rule that takes the project's own types is not seen."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    functions = [n for n in tree.body if isinstance(n, FUNCTIONS)]
    own = own_names(tree, packages)
    if new_module and functions and not own:
        return [functions[0].lineno]
    return [f.lineno for f in functions if f.lineno in added and puts_in_order(f)
            and not own & {n.id for n in ast.walk(f) if isinstance(n, ast.Name)}]


def is_new(root: Path, file: str) -> bool:
    return bool(git(root, "diff", "--cached", "--name-only", "--diff-filter=A", "--", file).strip())


def check_one(std: Standard, check: Check, root: Path, file: str, added: Dict[int, str], staged: List[str]) -> List[Finding]:
    if check.kind == "regex":
        pattern = re.compile(check.argument)
        return [Finding(std.id, file, n, check.message) for n, text in added.items()
                if pattern.search(text) and not waived(std.id, text)]
    if check.kind == "undecorated-def":
        source = git(root, "show", f":{file}")
        return [Finding(std.id, file, n, check.message) for n in undecorated_defs(source, added)
                if not waived(std.id, added.get(n, ""))]
    if check.kind == "general-logic":
        found = general_logic(git(root, "show", f":{file}"), added, packages_of(check), is_new(root, file))
        return [Finding(std.id, file, n, check.message) for n in found if not waived(std.id, added.get(n, ""))]
    return []


def packages_of(check: Check) -> List[str]:
    return [p.strip() for p in check.argument.split(",") if p.strip()]


def check_tree(root: Path, standard: str) -> str:
    """One standard's line and general-logic checks over every tracked file in its scope, old code included: each finding, then the share of files with none. A reading of how far a repository is
    from the standard, never a gate."""
    std = next((s for s in load(root) if s.id == standard), None)
    if std is None:
        return f"no standard named {standard}"
    files = [f for f in git(root, "ls-files").splitlines() if matches(f, std.paths) and (root / f).is_file()]
    findings: List[Finding] = []
    for file in files:
        source = (root / file).read_text(encoding="utf-8")
        lines = dict(enumerate(source.splitlines(), 1))
        for check in std.checks:
            if check.kind == "regex":
                pattern = re.compile(check.argument)
                found = [n for n, text in lines.items() if pattern.search(text)]
            else:
                found = general_logic(source, lines, packages_of(check), True) if check.kind == "general-logic" else []
            findings += [Finding(std.id, file, n, check.message.split(".")[0]) for n in found if not waived(std.id, lines[n])]
    broken = {f.file for f in findings}
    share = 1 - len(broken) / len(files) if files else 1.0
    return "\n".join([*map(str, findings), f"{amount(len(findings), 'finding')} in {len(broken)} of {len(files)} files; share of files with none: {share:.3f}"])


def untested(std, check, in_scope: List[str], staged: List[str], diff: dict) -> bool:
    """Whether files in a standard's scope are staged with no test beside them and no waiver in what was added."""
    tests = glob_to_regex(check.argument or "tests/**")
    if not in_scope or any(tests.match(f) for f in staged):
        return False
    return not any(waived_no_test(std.id, t) for f in in_scope for t in diff[f].values())


def unrated(std, check, root: Path, in_scope: List[str], diff: dict) -> List[Finding]:
    """The staged screens with no current passing rating (``screen_quality.records``), except in a file whose added lines waive it."""
    from esoi.optimization.provide_measuring_solutions.measuring.screen_quality import records
    asked = [f for f in in_scope if not any(waived(std.id, text) for text in diff[f].values())]
    found = records.between(root, check.argument, asked, "HEAD") if asked else []
    return [Finding(std.id, file, 0, f"{why}. {check.message}", blocks=False) for file, why in found]


def unrated_on_disk(files: List[Path]) -> List[str]:
    """Before any commit: the screens among ``files``, as they are on disk, that would be refused for want of a current passing rating. For whoever is about to report that work is done. The files may
    be in several repositories; one with no such standard adds nothing."""
    from esoi.optimization.provide_measuring_solutions.measuring.screen_quality import records
    out: List[str] = []
    by_root: Dict[Path, List[str]] = {}
    for file in files:
        root = find_root(file.resolve()) if file.exists() else None
        if root is not None:
            by_root.setdefault(root, []).append(file.resolve().relative_to(root).as_posix())
    for root, names in by_root.items():
        for std in load(root):
            for check in (c for c in std.checks if c.kind == "rated"):
                diff = {n: added_lines(git(root, "diff", "HEAD", "-U0", "--no-color", "--", n)).get(n) or dict(enumerate((root / n).read_text(encoding="utf-8", errors="replace").splitlines(), 1))
                        for n in names if matches(n, std.paths)}
                asked = [n for n, added in diff.items() if not any(waived(std.id, text) for text in added.values())]
                found = records.between(root, check.argument, asked, "HEAD", None) if asked else []
                out += [f"{root.name}/{file}: {why}. {check.message}" for file, why in found]
    return out


def standard_findings(std, root: Path, staged: List[str], diff: dict) -> List[Finding]:
    """The findings of one standard's checks over the staged files in its scope."""
    findings: List[Finding] = []
    in_scope = [f for f in staged if matches(f, std.paths)]
    for check in std.checks:
        if check.kind == "needs-test":
            if untested(std, check, in_scope, staged, diff):
                findings.append(Finding(std.id, in_scope[0], 0, check.message))
            continue
        if check.kind == "rated":
            findings += unrated(std, check, root, in_scope, diff)
            continue
        for f in in_scope:
            findings += check_one(std, check, root, f, diff[f], staged)
    return findings


def check_staged(root: Path) -> List[Finding]:
    """Run every standard's checks over the lines the staged change adds."""
    standards = [s for s in load(root) if s.checks]
    diff = added_lines(git(root, "diff", "--cached", "-U0", "--no-color", "--diff-filter=ACMR"))
    staged = sorted(diff)
    findings: List[Finding] = []
    folder = standards_dir(root)
    if folder and any(f.startswith(str(folder.relative_to(root))) for f in staged):
        findings += [Finding("standards-lint", str(folder.relative_to(root)), 0, p) for p in lint(root)]
    for std in standards:
        findings += standard_findings(std, root, staged, diff)
    return findings


def unchecked(root: Path) -> List[Standard]:
    """Standards that apply to the staged files but have no automatic check, so the author confirms them by hand."""
    staged = sorted(added_lines(git(root, "diff", "--cached", "-U0", "--no-color", "--diff-filter=ACMR")))
    return [s for s in load(root) if not s.checks and any(matches(f, s.paths) for f in staged)]


def advisory(root: Path) -> str:
    """The rules that apply to the staged lines and that no check runs, each named: a standard that routes to many rules lists those it routes here."""
    from esoi.understanding.spec_search import change_selection
    files = {s.file for s in unchecked(root)}
    if not files:
        return ""
    staged = sorted(added_lines(git(root, "diff", "--cached", "-U0", "--no-color", "--diff-filter=ACMR")))
    rules = [r for r in change_selection.select(root, staged, change_selection.written(root, staged=True)).rules if r.file in files]
    return "\n".join(["Rules for this change with no automatic check (confirm each by hand before committing):", *[f"  - {r.id}: {r.rule} ({r.file})" for r in rules]]) if rules else ""


def blocking(findings: List[Finding]) -> List[Finding]:
    return [f for f in findings if f.blocks]


def report(findings: List[Finding]) -> str:
    """What the commit is told: the findings that stop it, then the warnings that stop nothing."""
    stops, warns = blocking(findings), [f for f in findings if not f.blocks]
    lines: List[str] = []
    if stops:
        lines += [f"{amount(len(stops), 'standards finding')} in the lines this commit adds:", *[f"  {f}" for f in stops],
                  f"Fix them, or waive one at its line with `{WAIVER} <standard id> <reason in three or more words>` "
                  "(a missing test is waived on any changed line of the module with `standards-waive: <standard id> no-test <reason>`)."]
    if warns:
        lines += [f"WARNING: {amount(len(warns), 'screen')} with no current passing rating. Nothing is blocked: the project's records keep them listed until they pass.", *[f"  {f}" for f in warns]]
    return "\n".join(lines)


HOOK_MARK = "# Installed by `python -m esoi.understanding.spec_search.standards_nav install-hook`."
HOOK = """#!/bin/sh
""" + HOOK_MARK + """ Checks the staged change against the repository's standards
# (docs/standards or esoi/standards): a finding blocks the commit, except a screen rating, which warns; rules with no automatic check are listed.
# Tries the interpreter that installed the hook first, then the repository's own environments.
# Fails open when esoi is not importable, so a checkout without it (a server) still commits.
root=$(git rev-parse --show-toplevel)
for py in {python} "$root/venv/bin/python3" "$root/.venv/bin/python3" python3; do
  "$py" -c "import esoi.understanding.spec_search.standards_nav" 2>/dev/null && exec "$py" -m esoi.understanding.spec_search.standards_nav check-staged "$root"
done
echo "standards check skipped: esoi is not installed here" >&2
exit 0
"""


def hook_text(python: str) -> str:
    """The hook, trying ``python`` (the interpreter that installs it) before the repository's environments."""
    return HOOK.replace("{python}", shlex.quote(python))


def install_hook(root: Path, python: str = sys.executable) -> Path:
    """Write the pre-commit hook where git looks for hooks (``core.hooksPath`` is honoured). Rewrites an earlier copy of this
    hook, so reinstalling with a working interpreter repairs it; never overwrites another hook."""
    folder = Path(git(root, "rev-parse", "--path-format=absolute", "--git-path", "hooks").strip())
    target = folder / "pre-commit"
    if target.exists() and HOOK_MARK not in target.read_text():
        raise FileExistsError(f"{target} exists and is not this hook; add `python -m esoi.understanding.spec_search.standards_nav check-staged` to it")
    folder.mkdir(parents=True, exist_ok=True)
    target.write_text(hook_text(python))
    if target.stat().st_mode & 0o111 != 0o111:   # a shared checkout's hook may belong to another user; chmod only when needed
        target.chmod(0o755)
    return target
