"""Which files each component, solution and implementation owns, read once per state of the specifications, and the staleness rule in force."""
from __future__ import annotations

import os
import re
import stat
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.config import Config, STALENESS_RULES
from esoi.structure.intent_registry.tables import glob_source, ids as cells, once_per_snapshot


RULES = STALENESS_RULES
DEFAULT_RULE = "import_closure"   # the arm the staleness precision metric selects (esoi select --promote); falls back per arm to component_paths and repo_wide
SOLUTION_ID = "know-what-a-result-measures"

INDEXES: Dict[str, Tuple[tuple, "Index"]] = {}


@dataclass
class Index:
    """The ownership map of one repository as the stale rules read it."""
    components: List[Tuple[str, List[re.Pattern], Set[str]]] = field(default_factory=list)   # (id, path patterns, solution ids)
    data: List[Tuple[re.Pattern, str]] = field(default_factory=list)   # (path pattern, component id) of what components with a solution list outside the measured code
    solutions: List[Dict[str, str]] = field(default_factory=list)
    implementations: List[Dict[str, str]] = field(default_factory=list)
    selected: str = ""
    hosts: Optional[Set[Path]] = None                  # the folders that may hold specifications beside code, found once
    code_folders: Dict[int, Optional[Path]] = field(default_factory=dict)   # id of an implementation row -> the folder of its code


def glob_pattern(text: str) -> re.Pattern:
    """A path glob as a regular expression: ``**`` crosses folders, ``*`` and ``?`` stay in one; a plain folder owns what is in it."""
    return re.compile(glob_source(text) + r"(?:/.*)?$")


def normal(name: str) -> str:
    return name.split(":")[-1].split("::")[0].strip().lower().replace("-", "_")


def spec_folders(config: Config) -> list:
    from esoi.structure.intent_registry import intents
    return intents.folders(config)


SIGNED_FILES = ("components.csv", "implementations.csv", "solutions.csv", "metrics.csv")


def signature(config: Config) -> tuple:
    """``signature_now``, asked once per snapshot, in which no specification changes."""
    return once_per_snapshot(("specification signature", str(getattr(config, "root", ""))), lambda: signature_now(config))


def signature_now(config: Config) -> tuple:
    """Each specification file the index reads, with its modification time and size. Asked many times per command, so it stats plain path strings
    (one ``os.stat`` per file, no ``Path`` objects) and a file that is not there is one failed stat."""
    found = []
    for _, folder in spec_folders(config):
        base = os.fspath(folder)
        for name in SIGNED_FILES:
            path = f"{base}/{name}"
            try:
                info = os.stat(path)
            except OSError:
                continue
            if stat.S_ISREG(info.st_mode):
                found.append((path, info.st_mtime_ns, info.st_size))
    return tuple(found)


NOT_DATA = ("docs", "tests", "evaluation", "examples", "project")   # layers whose files an implementation doesn't read to answer


def inside_measured(config: Config, path: str) -> bool:
    """Whether a path or glob lies in a folder of ``code_paths``, in the evaluation folder or in the specifications' own folder, all of which are judged elsewhere."""
    held = [p.rstrip("/") for p in [*config.code_paths, config.evaluation_dir, config.structure_dir] if p and not p.startswith(":(")]
    return any(p == "." or path == p or path.startswith(p + "/") for p in held)


def data_patterns(config: Config) -> List[Tuple[re.Pattern, str]]:
    return index_of(config).data


def data_of(config: Config, path: str) -> List[str]:
    """The components that list a data file kept outside the measured code for one of their solutions; empty for a page, a test and any other file."""
    def listed_by() -> List[str]:
        if not path.strip() or inside_measured(config, path) or path.endswith(".md"):
            return []
        return [cid for pattern, cid in data_patterns(config) if pattern.match(path)]
    return once_per_snapshot(("data of", str(config.root), path), listed_by)   # every arm asks about the same changed files


def index_of(config: Config) -> Index:
    """The ownership map, read once per state of the specifications."""
    from esoi.structure.intent_registry.registry import load
    key = signature(config)
    cached = INDEXES.get(str(config.root))
    if cached and cached[0] == key:
        return cached[1]
    registry = load(config)
    found = Index(solutions=list(registry.solutions), implementations=list(registry.implementations))
    for row in registry.components:
        patterns = [glob_pattern(p) for p in cells(row.get("path", ""))]
        found.components.append((row.get("component_id", ""), patterns, set(cells(row.get("solutions", "")))))
        if cells(row.get("solutions", "")) and (row.get("layer") or "").strip() not in NOT_DATA:
            found.data += [(glob_pattern(p), row.get("component_id", "")) for p in cells(row.get("path", "")) if not inside_measured(config, p)]
    for row in found.solutions:
        if row.get("solution_id") == SOLUTION_ID:
            found.selected = normal(row.get("selected", ""))
    INDEXES[str(config.root)] = (key, found)
    return found


def rule_for(config: Config) -> str:
    """The rule in force: the configuration, else the specifications' selected arm, else the library default."""
    if config.staleness_rule:
        return config.staleness_rule
    chosen = index_of(config).selected
    return chosen if chosen in RULES else DEFAULT_RULE


def arm_solutions(config: Config, index: Index, component: str, impl: str) -> List[str]:
    """The solutions whose metric runs this arm (or, when no command names the arm, any arm of the component)."""
    from esoi.structure.intent_registry.registry import harness_arms
    exact, loose = [], []
    for row in index.solutions:
        arms = harness_arms(config, row.get("metric_command", ""))
        if (component, impl) in arms:
            exact.append(row["solution_id"])
        elif any(comp == component for comp, _ in arms):
            loose.append(row["solution_id"])
    return exact or loose


def implementation_files(index: Index, solutions: List[str]) -> List[str]:
    files = []
    for row in index.implementations:
        if row.get("solution_id") in solutions:
            path = (artifacts.code_of(row)).partition("::")[0].strip()
            if path and not path.startswith("@") and path not in files:
                files.append(path)
    return files


def shared_with_others(index: Index, code_folder, solutions: List[str], host: Path) -> bool:
    """Whether code of a solution outside ``solutions`` lies inside the host folder."""
    for r in index.implementations:
        where = code_folder(r)
        if r.get("solution_id") not in solutions and where is not None and host in [where, *where.parents]:
            return True
    return False


def beside_folders(config: Config, index: Index, solutions: List[str]) -> List[str]:
    """The beside-code folder of a solution, when the specifications live beside the code and its code is alone in that folder."""
    from esoi.structure.intent_registry import besidecode
    if index.hosts is None:
        index.hosts = set(besidecode.hosts(config))
    allowed = index.hosts
    if not allowed:
        return []
    root = config.root.resolve()

    def code_folder(row: Dict[str, str]) -> Optional[Path]:
        if id(row) not in index.code_folders:
            index.code_folders[id(row)] = besidecode.code_folder(config, artifacts.code_of(row))
        return index.code_folders[id(row)]
    found = []
    for sid in solutions:
        folders = [f for f in (code_folder(r) for r in index.implementations if r.get("solution_id") == sid) if f is not None]
        host = besidecode.host_for(allowed, besidecode.common(folders), root) if folders else None
        if host is not None and host != root and not shared_with_others(index, code_folder, solutions, host):
            found.append(host.relative_to(root).as_posix())
    return found
