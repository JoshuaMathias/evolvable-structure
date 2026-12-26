"""Say when code that several implementations share changed since a result was recorded.

Such a change makes no result stale: it reaches all of them alike, so the comparison between them may still stand, and one shared edit would otherwise ask for every measurement again. But the numbers may
not be what they were. So it is said where freshness is shown, with the command that measures again, and it never fails anything."""
from __future__ import annotations

import hashlib
from typing import Dict, List, Optional, Set

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import attest, git_changes, package_init, staleness
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_fingerprint import SHARED, content_of, stored_tree
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.stale_scope import scope_for
from esoi.structure.intent_registry.config import Config

Parts = Dict[str, Set[str]]   # each shared file the implementation uses, with the names it uses of a package's ``__init__`` (none: the whole file)


def shared_parts(config: Config, component: str, impl: str) -> Parts:
    scope = scope_for(config, component, impl)
    return {} if scope.rule == "repo_wide" else {**{path: set() for path in scope.shared}, **scope.shared_names}   # under repo_wide every file counts already


def shared_digest(config: Config, component: str, impl: str) -> str:
    """The digest of the shared code the implementation uses, as it is now; blank when it uses none."""
    parts = shared_parts(config, component, impl)
    said = "".join(f"{path}\0{package_init.digest_now(config, path, names) if names else content_of(config, path, False)}\n" for path, names in sorted(parts.items()))
    return hashlib.sha256(said.encode("utf-8", errors="surrogateescape")).hexdigest()[:16] if parts else ""


def shared_changes(config: Config, component: str, row: Optional[Dict[str, str]]) -> List[str]:
    """The shared files whose code changed since the result; all of them when only the stored digest can tell, for a commit that this clone lacks."""
    sha = (row or {}).get("git_sha") or ""
    if not row or not sha or sha.startswith("unversioned:"):
        return []
    impl = row.get("impl", "")
    parts = shared_parts(config, component, impl)
    stored = stored_tree(attest.covered_fingerprint(config, component, row), SHARED)
    if not parts or (stored and stored == shared_digest(config, component, impl)):
        return []
    base = attest.covered_base(config, component, impl, sha).removesuffix("-dirty")
    if git_changes.object_of(config.root, f"{base}^{{commit}}") is None:
        return sorted(parts) if stored else []
    changed = staleness.changed_files(config, base) or []
    return sorted(path for path in changed if path in parts and staleness.code_changed(config, path, base, "", frozenset(parts[path])))


def files_named(files: List[str]) -> str:
    return files[0] + (f" and {len(files) - 1} more" if len(files) > 1 else "")


def measure_again(component: str, impl: str) -> str:
    """The command that measures again; without ``--fresh`` the kept outcomes would be used."""
    return f"`esoi run {component} --impl {impl} --fresh --record`"


def shared_note(config: Config, component: str, row: Optional[Dict[str, str]]) -> str:
    """One line for a result that is current although shared code changed, or ''."""
    files = shared_changes(config, component, row)
    return f"{files_named(files)}, which other implementations use too, changed since; {measure_again(component, (row or {}).get('impl', ''))} measures again" if files else ""
