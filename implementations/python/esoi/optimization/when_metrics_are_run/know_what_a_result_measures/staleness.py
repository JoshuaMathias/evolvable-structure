"""What a recorded result measures, so that it goes stale only when that changed.

A row of the results log is pinned to a commit. The rule that says whether the code changed since then is a choice between
alternatives, measured like any other (the ``staleness_precision`` component):

* ``repo_wide``: any file of ``code_paths`` or of the evaluation folder changed. The baseline: safe, and every component's rows
  go stale on every commit.
* ``component_paths``: only the files the arm's solution and implementation own in the ownership map (``components.csv`` path
  globs mapped to solutions, the implementation specifications' files, the beside-code folder of a solution whose code is alone in it,
  the component's evaluation folder and the fixtures shared by all of them). A file of ``code_paths`` that no component owns
  counts for every arm (never silently fresh). A data file outside ``code_paths`` counts for the solutions of the components that list it (``data_of``). A component with no ownership entry falls back to ``repo_wide``.
* ``import_closure``: a result goes stale only when the arm's OWN code changes. For a Python arm that is its implementation
  module (the wrapper in ``impls/`` or the file its specification names) and the helper code it imports, transitively, found by reading
  the source (no execution), that belongs to no implementation of any solution and that no other implementation's closure imports
  (code shared by two or more arms is nobody's own code). Not in it, whatever the arm imports: test files
  and shared fixtures (``tests/``, ``test_*.py``, ``conftest.py``, everything else in the evaluation folder), the scorer and its
  datasets, and any file another implementation owns (another arm of the component, or another
  solution's code: that solution's own recorded selection answers for it). Of a package's ``__init__`` only the functions, classes and values
  count that the arm's code uses, and a name it only hands on leads to the module that defines it (``package_init``). A changed file that is not Python is judged by
  ``component_paths``, except that anything in the evaluation folder that is not the arm's file is not its code. When the arm
  is not Python, or the scan meets a dynamic import it cannot read, it falls back to ``component_paths`` plus the files the
  scan did find, still without tests, fixtures, scorers and datasets (a module that is loaded only by a computed name and that
  another component owns is not seen: see ``docs/how-to/choose-when-a-result-is-stale.md``).

A result whose commit this clone doesn't hold (a shallow clone, a squash, a rebase) is judged by the fingerprint of the code in its row; without one it can't be
compared, which counts as stale and is said (``code_fingerprint``).

Under every rule a file that the arm's cases read when they ran counts too, wherever it is kept and whether or not a component lists it (``what_it_read``).

``rule_for`` picks the rule: ``staleness_rule`` in ``esoi.toml``, else the arm the repository's specifications select for the
solution ``know-what-a-result-measures``, else ``DEFAULT_RULE`` (the arm the staleness precision metric selected). Standard library only; nothing is run or imported from the
measured code."""
from __future__ import annotations

import ast
import hashlib
import subprocess
from pathlib import Path
from typing import Any, Dict, FrozenSet, List, Optional

from esoi.structure.intent_registry import kept_facts
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import once_per_snapshot
from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.stale_scope import judge, scope_for
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import code_fingerprint, git_changes, ownership_index, package_init, what_it_read
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.source_digest import without_prose


def measured_paths(config: Config) -> List[str]:
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import own_code_paths
    return [*own_code_paths(config), config.evaluation_dir, *(f":(exclude){path}" for path in config.written_by_runs)]


def changed_files(config: Config, sha: str, until: str = "") -> Optional[List[str]]:
    """Tracked files of the measured code folders and the evaluation folder that differ from the working tree since ``sha``, a
    rename listed under both names; ``None`` when the commit is not known here."""
    found = once_per_snapshot(("changed files", str(config.root), sha, until), lambda: changed_files_of(config, sha, until))
    return None if found is None else [path for path in found if not path.endswith(".pyc")]      # what Python writes by itself is nobody's change


def changed_files_of(config: Config, sha: str, until: str) -> Optional[List[str]]:
    base = sha.removesuffix("-dirty")

    def changed(*paths: str) -> Optional[List[str]]:
        if not until:
            return git_changes.changed_since(config.root, base, paths)
        found = git_changes.compared(config.root, [base, until, "--", *paths])
        return None if found is None else list(found)
    found = changed(*measured_paths(config))
    if found is not None and ownership_index.data_patterns(config):   # a file a component lists for its solutions counts wherever it is kept
        seen = set(found)
        found += [p for p in changed() or [] if p not in seen and ownership_index.data_of(config, p)]
    return found


def code_without_prose(text: str) -> Optional[str]:
    """The Python source as its syntax tree with docstrings dropped (comments never reach the tree); ``None`` when it does not parse."""
    try:
        return ast.dump(without_prose(ast.parse(text)))
    except (SyntaxError, ValueError):
        return None


def code_changed(config: Config, path: str, base: str, until: str = "", names: FrozenSet[str] = frozenset()) -> bool:
    """Whether a changed file's code changed. A Python file that differs only in docstrings and comments did not change (staleness comes only from an
    implementation's own code); a file that does not parse in either version, and any file that is not Python, is compared as text. Of a package's
    ``__init__`` only what the ``names`` used of it stand for is compared, when they are given."""
    if not path.endswith(".py"):
        return True
    if names:
        return package_init.names_changed(config, path, base, until, names)
    return once_per_snapshot(("code changed", str(config.root), path, base, until), lambda: code_differs(config, path, base, until))


def code_digest(content: bytes) -> str:
    """The digest of what a version of a Python file says apart from docstrings and comments ('' when it does not parse), worked out once per content."""
    def work_out() -> str:
        try:
            code = code_without_prose(content.decode("utf-8"))
        except UnicodeDecodeError:
            code = None
        return "" if code is None else hashlib.sha1(code.encode("utf-8", errors="surrogatepass")).hexdigest()
    return kept_facts.kept("code without prose", hashlib.sha1(content).hexdigest(), work_out, [__file__])


def code_differs(config: Config, path: str, base: str, until: str) -> bool:
    before_code = committed_digest(config.root, base, path)
    if until:
        after_code = committed_digest(config.root, until, path)
    else:
        try:
            after_code = code_digest((Path(config.root) / path).read_bytes())
        except OSError:
            after_code = ""
    return not before_code or not after_code or before_code != after_code


def committed_digest(root: Path, commit: str, path: str) -> str:
    """``code_digest`` of a file as a commit holds it ('' when it holds none), kept under the commit's full id because that never changes."""
    held = git_changes.object_of(root, f"{commit}^{{commit}}")
    if held is None:
        return ""

    def work_out() -> str:
        found = git_changes.object_of(root, f"{held[0]}:{path}")
        return code_digest(found[1]) if found else ""
    return kept_facts.kept("committed code without prose", f"{held[0]}:{path}", work_out, [__file__])


def explain(config: Config, component: str, impl: str, sha: str, rule: Optional[str] = None,
            until: str = "", sample: str = "") -> Optional[Dict[str, List[str]]]:
    """``{"counts": [...], "ignored": [...], "rule": [rule in force, fallback note]}``, each file as ``path (why)``, for the files
    changed since ``sha``; ``None`` when the commit is unknown."""
    changed = changed_files(config, sha, until)
    if changed is None:
        return None
    scope = scope_for(config, component, impl, rule)
    base, read = sha.removesuffix("-dirty"), what_it_read.changed(config, component, impl, sha, until, sample)
    out: Dict[str, List[str]] = {"counts": [], "ignored": [], "rule": [scope.rule, scope.note]}
    for path in [*changed, *(p for p in read if p not in changed)]:
        counts, why = judge(config, scope, path)
        names = scope.names_of(path)
        if counts and not code_changed(config, path, base, until, names):   # read the file's two versions only for a file that would count
            counts, why = False, "what the arm uses of it did not change" if names else "only its docstrings or comments changed"
        if path in read and not counts:
            counts, why = True, what_it_read.WHY
        out["counts" if counts else "ignored"].append(f"{path}, {why}")
    return out


def dirty_counts(config: Config, component: str, impl: str) -> bool:
    """Whether uncommitted changes touch what the arm measures (the ``-dirty`` mark of a recorded row). A new file git does not hold yet counts: no commit has its code."""
    asked = (["diff", "--name-only", "--no-renames", "HEAD"], ["ls-files", "--others", "--exclude-standard"])
    paths = [p for words in asked for p in subprocess.run(["git", *words, "--", *measured_paths(config)], cwd=config.root, capture_output=True, text=True).stdout.split("\n")
             if p and not p.endswith(".pyc")]      # what Python writes by itself is nobody's change
    if ownership_index.data_patterns(config):
        paths += [p for words in asked for p in subprocess.run(["git", *words], cwd=config.root, capture_output=True, text=True).stdout.split("\n") if p and ownership_index.data_of(config, p)]
    if not paths:
        return False
    scope = scope_for(config, component, impl)
    return any(judge(config, scope, path)[0] and code_changed(config, path, "HEAD", names=scope.names_of(path)) for path in paths)


def count_stale(config: Config, rule: str) -> Dict[str, str]:
    """``{component/impl: reason}`` for every latest whole-run row that the rule calls stale because measured code changed or can't be compared (a row
    stale for another reason is left out); how a rule would judge the rows now, whatever the repository configured."""
    from esoi.optimization.leaderboard import results_log
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.stale_reasons import stale_reason
    saved = config.staleness_rule
    config.staleness_rule = rule
    try:
        found: Dict[str, str] = {}
        for comp, arms in results_log.latest_results(config.results_path, whole=True).items():
            for impl, row in arms.items():
                if not stale_reason(config, comp, row, False) and (why := stale_reason(config, comp, row, True)):
                    found[f"{comp}/{impl}"] = why
        return found
    finally:
        config.staleness_rule = saved


@solution("know-what-a-result-measures", kind="evaluate", example=".")
def stale_results(project: str) -> Dict[str, str]:
    """The latest whole-run results of the project at ``project`` that no longer describe the code they measure, as ``{component/impl:
    the changed file and the component that owns it}``; empty when every result is current."""


def stale_by(rule: str, project: str) -> Dict[str, str]:
    from esoi.structure.intent_registry import config as config_module, intents
    config = config_module.load(Path(project))
    with intents.one_state(config):
        return count_stale(config, rule)


@implementation("know-what-a-result-measures", "repo_wide")
def repo_wide(project: str) -> Dict[str, str]:
    """Stale when any measured file of the repository changed since the result's commit."""
    return stale_by("repo_wide", project)


@implementation("know-what-a-result-measures", "component_paths")
def component_paths(project: str) -> Dict[str, str]:
    """Stale when a file the ownership map assigns to the arm's solutions and implementation changed."""
    return stale_by("component_paths", project)


@implementation("know-what-a-result-measures", "import_closure")
def import_closure(project: str) -> Dict[str, str]:
    """Stale when a file the arm's own module imports changed (its own code: never test files, shared fixtures or another arm's code)."""
    return stale_by("import_closure", project)


def say_changes(found: Dict[str, Any], say) -> None:
    """The files that count and the ones that are ignored, or the note that nothing it measures changed."""
    for line in found["counts"]:
        say(f"  Counts: {line}")
    for line in found["ignored"]:
        say(f"  Ignored: {line}")
    if not found["counts"]:
        say("  Nothing it measures changed")


def explain_cli(config: Config, component: str, say=print, rule: str = "") -> int:
    """``esoi stale --explain COMPONENT [--rule RULE]``: for each recorded arm of the component, the rule in force, the files changed
    since its row's commit that count and who owns them, and the ones that are ignored and who owns those."""
    from esoi.optimization.leaderboard import noted_by_hand, results_log
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.shared_code import shared_note
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.stale_reasons import stale_reason
    arms = results_log.latest_results(config.results_path, whole=True).get(component)
    if not arms:
        say(f"{component}: no recorded result, so nothing can be stale (a selected arm with no row is advice from esoi check)")
        return 0
    for impl, row in sorted(arms.items()):
        if noted_by_hand.is_noted(row):
            say(f"{component}/{impl}: {stale_reason(config, component, row) or 'noted by hand, and ' + ('no file that it was noted for changed' if row.get(code_fingerprint.COLUMN) else 'the notes name no file, so nobody can tell whether one changed')}")
            continue
        sha = row.get("git_sha", "")
        found = explain(config, component, impl, sha, rule or None) if sha else None
        shared = shared_note(config, component, row) if not rule else ""
        if found is None:
            why = code_fingerprint.judged_without_history(config, component, impl, sha, row.get(code_fingerprint.COLUMN, "")) if sha else "it names no commit, so no file can be compared"
            say(f"{component}/{impl}: {why or f'recorded at {sha}, which is not known here; the stored fingerprint of the code shows that nothing it measures changed'}")
            if shared and not why:
                say(f"  Shared: {shared}")
            continue
        say(f"{component}/{impl}: recorded at {sha}; rule {found['rule'][0]}" + (f" ({found['rule'][1]})" if found["rule"][1] else ""))
        say_changes(found, say)
        if shared:
            say(f"  Shared: {shared}")
    return 0
