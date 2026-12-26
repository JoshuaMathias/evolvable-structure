"""Reuse a rule group's findings while nothing it reads has changed.

Every ``RuleGroup`` declares ``reads``: the kinds of input its findings depend on. One digest per kind is built from the content of
the files of that kind (and, for ``git``, ``env`` and ``chain``, from the repository's history, the day and the installed libraries
a check reads). A group's key is its id, the digests of its kinds, the configuration and the arguments of the check. When the key is
the one stored by the last check, the group is not run: the problem lines it returned and everything it added to the check
(``advisory``, ``stale_info``, the waivers it used) are replayed, so the check ends exactly as a full run would.

The kinds, and what files each one holds (every repository file belongs to exactly one of the file kinds):

* ``tree``: the list of the repository's files (names only), which a rule reads when it asks what exists or which component owns a file.
* ``records``: the specification tables (``intent.csv``, ``problems.csv``, ``solutions.csv``, ``components.csv``, ``waivers.csv`` and the other
  tables of an intent folder) and every CSV inside the structure folder or the package.
* ``code``: every Python file.
* ``results``: every other table or data file (CSV, JSON, YAML, logs): the results log, ratings, cases, corrections and evidence.
* ``docs``: every other file: documents, generated pages, diagrams, skill copies, templates.
* ``config``: ``esoi.toml``, ``pyproject.toml``, the configuration the check was given, the esoi version and the source of the check
  itself (this package and the specification reader). Every group has it, declared or not.
* ``git``: the commit, the refs, how far a shallow clone's history goes and the working tree's status, for rules that read history or staleness.
* ``env``: the day (expirations), the Python version and the esoi version.
* ``chain``: the libraries an entry check imports beyond the repository (parent hubs), by file, size and time.

A group declared with ``reads=None`` always runs. The store is ``.esoi_cache/groups.json``: written atomically, one entry per group,
and a missing, corrupt or unwritable store only means the check runs in full. ``esoi check --full`` ignores it and refreshes it.
"""
from __future__ import annotations

import datetime
import hashlib
import json
from importlib import metadata
import os
import subprocess
import sys
import tempfile
from dataclasses import asdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry.tables import kept_here
from esoi.structure.structure_check.rules.base import Context, RuleGroup

FILE_KINDS = ("records", "code", "results", "docs", "config")
KINDS = ("tree", *FILE_KINDS, "git", "env", "chain")
STORE = "groups.json"
VERSION = 1
SPEC_NAMES = {"intent.csv", "problems.csv", "ideals.csv", "solutions.csv", "implementations.csv", "metrics.csv", "components.csv",
                "waivers.csv", "principles.csv", "knowledge.csv", "circumstances.csv", "milestone_work.csv"}
DATA_SUFFIXES = {".csv", ".json", ".jsonl", ".tsv", ".log", ".yaml", ".yml", ".lock"}
CONFIG_NAMES = {"esoi.toml", "pyproject.toml"}
LIBRARY_FOLDERS = ("structure/structure_check", "structure/intent_registry")   # the check's own source, under the esoi package


def kind_of(rel: str, config) -> str:
    """The file kind of one repository file."""
    name = rel.rsplit("/", 1)[-1]
    suffix = Path(name).suffix
    if name in CONFIG_NAMES:
        return "config"
    if suffix == ".py":
        return "code"
    if suffix == ".csv":
        structure = config.structure_dir.rstrip("/") + "/"
        package = (config.package_dir or "").rstrip("/") + "/"
        if name in SPEC_NAMES or rel.startswith(structure) or (package != "/" and rel.startswith(package)):
            return "records"
    return "results" if suffix in DATA_SUFFIXES else "docs"


def library_version() -> str:
    """The installed esoi version ('' when it is not installed as a package), read from the package metadata so the check does not import the package front door."""
    try:
        return metadata.version("esoi")
    except metadata.PackageNotFoundError:
        return ""


def library_digest() -> str:
    """The text of the check's own source (the rules and the specification reader): a changed rule never reuses an old result."""
    root = Path(__file__).resolve().parents[3]   # the esoi package folder: this file is structure/structure_check/rules/group_cache.py
    digest = hashlib.sha1(library_version().encode())
    for folder in LIBRARY_FOLDERS:
        for path in sorted((root / folder).rglob("*.py")):
            digest.update(f"{path.relative_to(root)}:".encode() + path.read_bytes())
    return digest.hexdigest()


def git_digest(root: Path) -> str:
    """The commit, every ref, where a shallow clone's history ends and the working tree's status: what a rule that reads history or staleness depends on."""
    parts = []
    for args in (["rev-parse", "HEAD", "--git-path", "shallow"], ["for-each-ref", "--format=%(objectname) %(refname)"], ["status", "--porcelain", "-z", "--untracked-files=all"]):
        try:
            done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, timeout=60)
            parts.append(f"{done.returncode}:{done.stdout}")
            if "--git-path" in args and done.stdout.strip() and (ends := root / done.stdout.split("\n")[-2]).is_file():   # `git fetch --unshallow` may change this file alone
                parts.append(ends.read_text(encoding="utf-8"))
        except (OSError, subprocess.SubprocessError):
            parts.append("no git")
    return hashlib.sha1("\n".join(parts).encode()).hexdigest()


class Inputs:
    """The digest of each kind of input for one check, worked out when first asked."""

    def __init__(self, config, files: List[str], digest: Callable[[str], Tuple[int, str]], chain: Optional[Callable[[], str]] = None):
        self.config, self.files, self.digest, self.chain = config, files, digest, chain
        self.found: Dict[str, str] = {}

    def of(self, kind: str) -> str:
        if kind not in self.found:
            self.found[kind] = self.work_out(kind)
        return self.found[kind]

    def work_out(self, kind: str) -> str:
        if kind == "tree":
            return hashlib.sha1(json.dumps(self.files).encode()).hexdigest()
        if kind in FILE_KINDS:
            mine = [[f, *self.digest(f)] for f in self.files if kind_of(f, self.config) == kind and (self.config.root / f).is_file()]
            extra = json.dumps(asdict(self.config), sort_keys=True, default=str) + library_digest() if kind == "config" else ""
            return hashlib.sha1((json.dumps(mine) + extra).encode()).hexdigest()
        if kind == "git":
            return git_digest(self.config.root)
        if kind == "env":
            return f"{datetime.date.today().isoformat()} {sys.version} {library_version()}"
        return self.chain() if self.chain else ""

    def key(self, name: str, kinds, arguments: Dict[str, Any]) -> str:
        wanted = sorted(set(kinds) | {"config"})
        text = json.dumps([name, [[k, self.of(k)] for k in wanted], arguments], sort_keys=True, default=str)
        return hashlib.sha1(text.encode()).hexdigest()


class Store:
    """``.esoi_cache/groups.json``: the last effect of each group, by id."""

    def __init__(self, config):
        self.path = config.root / ".esoi_cache" / STORE
        self.enabled = bool(config.cache)
        self.entries: Dict[str, dict] = {}
        self.dirty = False
        if self.enabled:
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
                if data.get("version") == VERSION and isinstance(data.get("groups"), dict):
                    self.entries = data["groups"]
            except (OSError, ValueError, AttributeError):
                self.entries = {}

    def hit(self, name: str, key: str) -> Optional[dict]:
        found = self.entries.get(name)
        return found["effect"] if isinstance(found, dict) and found.get("key") == key and "effect" in found else None

    def put(self, name: str, key: str, effect: dict) -> None:
        self.entries[name] = {"key": key, "effect": effect}
        self.dirty = True

    def save(self, keep: set) -> None:
        """Write the entries of the groups of this check, atomically; a store that cannot be written is skipped."""
        kept = {k: v for k, v in self.entries.items() if k in keep}
        if not self.enabled or not (self.dirty or len(kept) != len(self.entries)):
            return
        try:
            kept_here(self.path)
            handle, temp = tempfile.mkstemp(dir=self.path.parent, prefix=".groups-", suffix=".tmp")
            with os.fdopen(handle, "w", encoding="utf-8") as out:
                json.dump({"version": VERSION, "groups": kept}, out)
            os.replace(temp, self.path)
        except OSError:
            pass


def group_name(group: RuleGroup) -> str:
    return "+".join(sorted(group.summaries))


def reads_of(group: RuleGroup) -> Optional[frozenset]:
    """The declared kinds of a group, or ``None`` when it always runs (undeclared, or a kind that does not exist)."""
    return group.reads if group.reads is not None and set(group.reads) <= set(KINDS) else None


def effect_of(ctx: Context, group: RuleGroup, run: Callable[[], List[str]]) -> dict:
    """Run a group and capture what it did: the lines it returned and what it added to the check."""
    advisory, stale = len(ctx.advisory), len(ctx.stale_info)
    with ctx.recording() as used:
        lines = list(run())
    return {"problems": lines, "advisory": ctx.advisory[advisory:], "stale_info": ctx.stale_info[stale:], "used": sorted([list(p) for p in used])}


def replay(ctx: Context, effect: dict) -> List[str]:
    """Do again what a group did: add its advisory and information lines and its used waivers, and return its problem lines."""
    ctx.advisory.extend(effect["advisory"])
    ctx.stale_info.extend(effect["stale_info"])
    ctx.mark_used(tuple(p) for p in effect["used"])
    return list(effect["problems"])


def cached_lines(name: str, config, files: List[str], digest, kinds, arguments: Dict[str, Any], compute: Callable[[], List[str]],
                 full: bool = False) -> Tuple[List[str], bool]:
    """``(lines, reused)`` for a piece of work that returns lines and changes nothing else (the notes of a check)."""
    store, inputs = Store(config), Inputs(config, files, digest)
    key = inputs.key(name, kinds, arguments)
    found = None if full else store.hit(name, key)
    if found is not None:
        return list(found["problems"]), True
    lines = list(compute())
    store.put(name, key, {"problems": lines, "advisory": [], "stale_info": [], "used": []})
    store.save({name} | {k for k in store.entries if k != name})
    return lines, False
