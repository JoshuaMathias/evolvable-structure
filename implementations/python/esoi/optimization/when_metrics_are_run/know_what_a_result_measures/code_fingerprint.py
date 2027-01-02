"""The fingerprint of the code a result measured, stored in its row, so that a clone without the result's commit can still tell whether that code is the same.

Whether code changed is asked of git's history first. A shallow clone, or a commit that a squash or a rebase replaced, has none to ask. Then the fingerprint decides: the digest of
exactly the files that count for the arm under the staleness rule, as they are now, against the one in the row. Without one, or with one made in another way, nobody can tell, and that is said
(``cannot_compare``) and never read as "unchanged"."""
from __future__ import annotations

import ast
import hashlib
import subprocess
from pathlib import Path
from typing import Callable, List

from esoi.structure.intent_registry import kept_facts
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import once_per_snapshot
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import git_changes, ownership_index, package_init, source_digest
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.stale_scope import judge, scope_for

COLUMN = "code_fingerprint"
NOTED_FOR = "noted:"   # begins the entry of a result noted by hand: the file that the way names, and the digest of what it held
SHARED = "shared"   # the entry of the code that other implementations use too, which makes nothing stale (``shared_code``)
MADE_AS = "v1"   # raise it when the same code would give another fingerprint: one of another version says nothing


def git_lines(folder: Path, *args: str) -> List[str]:
    done = subprocess.run(["git", *args], cwd=folder, capture_output=True, text=True)
    return [p for p in done.stdout.split("\0") if p] if done.returncode == 0 else []


def tracked(config: Config) -> List[str]:
    """The files of the measured code that git holds, and the data files kept elsewhere that a component lists, from the project's root."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.staleness import measured_paths

    def listed() -> List[str]:
        found = git_lines(config.root, "ls-files", "-z", "--", *measured_paths(config))
        if ownership_index.data_patterns(config):
            found += [p for p in git_lines(config.root, "ls-files", "-z") if ownership_index.data_of(config, p)]
        return sorted({p for p in found if not p.endswith(".pyc")})      # what Python keeps of a file it imported is no code, also where somebody committed it
    return once_per_snapshot(("tracked files", str(config.root)), listed)


def code_text(content: bytes) -> str:
    """The digest of a Python file without its docstrings and comments, or of its text when it doesn't parse."""
    def work_out() -> str:
        try:
            said = source_digest.plain(source_digest.without_prose(ast.parse(content.decode("utf-8"))))
        except (SyntaxError, ValueError):
            return hashlib.sha1(content).hexdigest()
        return hashlib.sha1(said.encode("utf-8", errors="surrogatepass")).hexdigest()
    return kept_facts.kept("portable code digest", hashlib.sha1(content).hexdigest(), work_out, [__file__, source_digest.__file__])


def content_of(config: Config, path: str, prose: bool) -> str:
    """The digest of what a file holds now, with line ends made the same on every system; for a Python file without ``prose``, of its code alone."""
    def work_out() -> str:
        try:
            content = (config.root / path).read_bytes().replace(b"\r\n", b"\n")
        except OSError:
            return "gone"
        return hashlib.sha1(content).hexdigest() if prose or not path.endswith(".py") else code_text(content)
    return once_per_snapshot(("content digest", str(config.root), path, prose), work_out)


def fingerprint(config: Config, component: str, impl: str) -> str:
    """``v1:<rule>:<digest>`` of the code the arm measures as it is now; blank for a project that isn't under git, whose rows name a digest already."""
    from esoi.structure.intent_registry.intents import one_state
    with one_state(config):
        return once_per_snapshot(("code fingerprint", str(config.root), component, impl, ownership_index.rule_for(config)), lambda: made(config, component, impl))


def made(config: Config, component: str, impl: str) -> str:
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import code_changed
    files = tracked(config)
    if not files:
        return ""
    rule, scope = ownership_index.rule_for(config), scope_for(config, component, impl)
    ignores = code_changed.rescore_ignores(config, component)
    own: Callable[[str], bool] = code_changed.measured(config, component, impl) if ignores else (lambda path: False)
    said = hashlib.sha256()
    for path in files:
        if not judge(config, scope, path)[0] or code_changed.ignored(path, ignores, own):
            continue
        names = scope.names_of(path)
        held = package_init.digest_now(config, path, names) if names else content_of(config, path, rule == "repo_wide")
        said.update(f"{path}\0{held}\n".encode("utf-8", errors="surrogateescape"))
    return f"{MADE_AS}:{rule}:{said.hexdigest()[:16]}"


def judged_without_history(config: Config, component: str, impl: str, sha: str, stored: str) -> str:
    """Why a result whose commit isn't known here doesn't count, or '' when its stored fingerprint shows that the code is the same."""
    own = (stored or "").partition(";")[0]
    now = fingerprint(config, component, impl) if own else ""
    if own and own == now:
        return ""
    if own and own.rpartition(":")[0] == now.rpartition(":")[0]:   # made in the same way under the same rule: the code differs
        return f"the measured code isn't what it was when it was recorded (its commit {sha} is not known here, so the stored fingerprint of the code was compared)"
    return git_changes.cannot_compare(config.root, sha)


def recorded_fingerprint(config: Config, component: str, impl: str, git_sha: str) -> str:
    """What a new row stores: the arm's ``fingerprint``, ``;shared=digest`` for the code it shares with others, and ``;entry=tree`` for each folder of code in another repository, by git's own id of what it holds. Blank for uncommitted code, which
    counts for nothing later."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import external_code_paths
    if git_sha.endswith("-dirty") or git_sha.startswith("unversioned:"):
        return ""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.shared_code import shared_digest
    own = fingerprint(config, component, impl)
    shared = f";{SHARED}={digest}" if own and (digest := shared_digest(config, component, impl)) else ""
    return own + shared + "".join(f";{entry}={tree}" for entry, repo, inside in external_code_paths(config) if (tree := tree_now(repo, inside))) if own else ""


def tree_now(repo: Path, inside: str) -> str:
    """The id git gives to what a folder of a repository holds now, blank when it has uncommitted changes."""
    if git_lines(repo, "status", "--porcelain", "-z", "--untracked-files=no", "--", inside):
        return ""
    done = subprocess.run(["git", "rev-parse", "--short=16", "HEAD^{tree}" if inside == "." else f"HEAD:{inside}"], cwd=repo, capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 else ""


def stored_tree(stored: str, entry: str) -> str:
    """The id of the folder ``entry`` in a stored fingerprint, or ''."""
    return next((tree for part in (stored or "").split(";")[1:] for name, _, tree in [part.rpartition("=")] if name == entry), "")
