"""The fingerprint of what scores a component's cases, stored with each result, so that a score of one scorer is never read as a score of another.

A changed scorer doesn't make the measured code stale: the implementation answers as before, and running it again can cost much. But the old number and a new one are no longer alike. So the
scorer has a fingerprint of its own: the code of ``score.py`` and of the modules in the evaluation folder that it imports, and the functions, classes and values that these take from the project's other
modules (one step, and never an implementation's own file, which is what is measured). Docstrings, comments and layout are left out."""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Callable, Dict, List, Optional, Set

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import git_changes, ownership_index, package_init
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_changed import ignored, rescore_ignores
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_fingerprint import code_text
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.import_scan import reachable, relative_in, names_of, search_roots
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.import_world import all_implementation_files, evaluation_prefix
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import once_per_snapshot

COLUMN = "scorer_fingerprint"
MADE_AS = "v1"
SCORER_CHANGED = "its scorer (score.py, or code that it uses) changed since"
ARMS = ("impls", "broken")   # the folders of a component that hold what is measured
Parts = Dict[str, Set[str]]  # each file of the scorer, with the names used of it (none: the whole file)


def scorer_parts(config: Config, component: str) -> Parts:
    """The files that score the component's cases."""
    return once_per_snapshot(("scorer files", str(config.root), component), lambda: found_parts(config, component))


def found_parts(config: Config, component: str) -> Parts:
    roots, root, prefix = search_roots(config), config.root.resolve(), evaluation_prefix(config)
    measured = all_implementation_files(config, ownership_index.index_of(config))
    whole: List[Path] = []
    parts: Parts = {}
    ignores = rescore_ignores(config, component)   # the files whose changes the metric says need no rescoring
    todo = [(config.evaluation / component / "score.py").resolve()]
    while todo:
        here = todo.pop()
        if here in whole or not here.is_file():
            continue
        whole.append(here)
        inside = relative_in(root, here) or str(here)
        if not ignored(inside, ignores):
            parts[inside] = set()
        imported = names_of(here, roots)
        for one in reachable(here, roots, imported[0]) if imported else []:
            inside = relative_in(root, one.resolve())
            if inside and inside.startswith(prefix) and not set(inside[len(prefix):].split("/")[1:-1]) & set(ARMS):
                todo.append(one.resolve())
        for file, name in package_init.taken(roots, package_init.used_by(here, roots)):
            inside = relative_in(root, file)
            if inside and not inside.startswith(prefix) and inside not in measured and not ignored(inside, ignores):
                parts.setdefault(inside, set()).add(name)
    return parts


def digest_with(parts: Parts, content: Callable[[str], Optional[bytes]]) -> str:
    """The fingerprint of the scorer's parts, whose contents ``content`` gives; blank when ``score.py`` itself is not there."""
    said = hashlib.sha256()
    for path, names in sorted(parts.items()):
        held = content(path)
        if held is None and not names and path.endswith("/score.py"):
            return ""
        text = "" if held is None else package_init.digest_of(package_init.parts_of(held, None), names) if names else code_text(held)
        said.update(f"{path}\0{text}\n".encode())
    return f"{MADE_AS}:{said.hexdigest()[:16]}" if parts else ""


def scorer_now(config: Config, component: str) -> str:
    """The fingerprint of the component's scorer as it is now; blank for a component without a ``score.py``."""
    def content(path: str) -> Optional[bytes]:
        try:
            return (config.root / path).read_bytes()
        except OSError:
            return None
    return once_per_snapshot(("scorer", str(config.root), component), lambda: digest_with(scorer_parts(config, component), content))


def scorer_at(config: Config, component: str, commit: str) -> str:
    """The fingerprint the scorer had at a commit, from git's history; blank when that can't be told here. The files are the scorer's own as it is now: a scorer that imported others then was itself another."""
    commit = commit.removesuffix("-dirty")
    if not commit or git_changes.object_of(config.root, f"{commit}^{{commit}}") is None:
        return ""

    def content(path: str) -> Optional[bytes]:
        held = git_changes.object_of(config.root, f"{commit}:{path}")
        return held[1] if held else None
    return once_per_snapshot(("scorer at", str(config.root), component, commit), lambda: digest_with(scorer_parts(config, component), content))


def other_scorer(config: Config, component: str, row: Dict[str, str], look_back: bool = True) -> str:
    """Why a result isn't one of the scorer as it is now, or ''. Of a result that notes no scorer the history is asked (``look_back``); what can't be told is not said."""
    now = scorer_now(config, component)
    stored = row.get(COLUMN) or ""
    sha = row.get("git_sha") or ""
    then = stored or (scorer_at(config, component, sha) if look_back and not sha.endswith("-dirty") else "")
    if not now or not then or then == now or then.partition(":")[0] != now.partition(":")[0]:
        return ""
    return SCORER_CHANGED
