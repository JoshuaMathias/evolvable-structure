"""Name the version of an implementation a case ran on, and say whether an earlier one is still the same for what the case measures."""
from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Dict, List, Tuple

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import staleness
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_changed import code_changed_reason
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import external_code_paths, git_at
from esoi.structure.intent_registry.config import Config

DIRTY = "-dirty"
EXCLUDED = ":(exclude"


def also_runs(config: Config, component: str, impl: str) -> List[str]:
    """The entries of ``[harness.also_runs]`` for this arm: paths, and ``:(exclude...)`` patterns for what in those repositories is no code (its pages)."""
    listed = config.harness.get("also_runs", {}) if isinstance(config.harness, dict) else {}
    return list(listed.get(f"{component}/{impl.split('@')[0]}", listed.get(component, [])))


def other_code(config: Config, component: str, impl: str) -> List[Tuple[str, Path, str]]:
    """``(entry, repository folder, path inside it)`` of the code in other repositories the arm runs: the external ``code_paths``, and what
    ``[harness.also_runs]`` lists for ``component/impl`` or ``component`` (an arm that drives an application kept beside this repository)."""
    found = external_code_paths(config)
    for entry in (e for e in also_runs(config, component, impl) if not e.startswith(EXCLUDED)):
        full = (config.root / entry).resolve()
        folder = full if full.is_dir() else full.parent
        top = git_at(folder, "rev-parse", "--show-toplevel") if folder.is_dir() else ""
        if top:
            found.append((entry, Path(top), str(full.relative_to(Path(top).resolve())) or "."))
    return found


class VersionCheck:
    """The version of one arm now (``current``), and whether a recorded version still describes it (``is_current``). ``own`` is this repository's
    commit as the harness records it. Uncommitted code has no name another run could recognise, so ``run_id`` makes it equal only to itself."""

    def __init__(self, config: Config, component: str, impl: str, own: str, run_id: str):
        self.config, self.component, self.impl = config, component, impl
        self.others = other_code(config, component, impl)
        self.no_code = [e for e in also_runs(config, component, impl) if e.startswith(EXCLUDED)]
        parts = [own]
        for entry, repo, inside in self.others:
            sha = git_at(repo, "rev-parse", "--short", "HEAD")
            parts.append(f"{entry}@{sha}{DIRTY if git_at(repo, 'status', '--porcelain', '--untracked-files=no', '--', inside, *self.no_code) else ''}")
        named = ";".join(parts)
        self.committed = DIRTY not in named and bool(own)
        self.current = named if self.committed else f"{named}#{run_id}"
        self.known: Dict[str, bool] = {self.current: True}

    def is_current(self, version: str) -> bool:
        if version not in self.known:
            self.known[version] = self.unchanged_since(version)
        return self.known[version]

    def unchanged_since(self, version: str) -> bool:
        """Whether nothing the arm runs changed between ``version`` and the code as it is now, in this repository and in the others."""
        own, *rest = version.split(";")
        recorded = dict(part.rpartition("@")[::2] for part in rest)
        if DIRTY in version or not own or set(recorded) != {entry for entry, _, _ in self.others}:
            return False
        for entry, repo, inside in self.others:
            done = subprocess.run(["git", "diff", "--quiet", recorded[entry], "--", inside, *self.no_code], cwd=repo, capture_output=True)
            if done.returncode:
                return False
        if own == self.current.split(";")[0]:
            return True
        if own.startswith("unversioned:") or staleness.changed_files(self.config, own) is None:   # another digest, or a commit not known here
            return False
        return not code_changed_reason(self.config, self.component, dict(git_sha=own, impl=self.impl))
