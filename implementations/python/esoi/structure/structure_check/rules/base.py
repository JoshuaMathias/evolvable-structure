"""The rule interface: what a rule group is, and what a rule sees.

A rule group is a function ``run(ctx) -> list[str]`` that returns problem lines, each starting with the id of the
rule it breaks (``S4 path/to/file.py: 1600 lines (max 1500); ...``). It declares the ids it can report with a
one-line summary each, so ``esoi rules`` can list them and ``disable = [...]`` in the configuration can turn
them off. A group whose ids are all disabled is not run; a line of a disabled id is dropped.

To add rules to one repository, write a module with a ``RULES`` list (and optionally ``write_docs(ctx)``), and
name it in the configuration's ``plugins``::

    from esoi.structure.structure_check.rules.base import Context, RuleGroup

    def no_todo(ctx: Context) -> list[str]:
        return [f"X1 {f}: contains TODO" for f in ctx.files
                if f.endswith(".py") and "TODO" in (ctx.root / f).read_text()]

    RULES = [RuleGroup({"X1": "No TODO left in a Python file."}, no_todo)]

A rule that accepts exceptions asks ``ctx.waived("X1", key)``; the waiver is then recorded as used, so rule S9
can tell the author when a waiver stops applying.
"""
from __future__ import annotations

import ast
import hashlib
import threading
import json
import time
from concurrent.futures import Future
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from functools import cached_property
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Set, Tuple

from esoi.structure.intent_registry.config import Config
from esoi.optimization.leaderboard.results_log import Rows
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.tables import glob_re, ids
from esoi.structure.structure_check.rules.modulefacts import RECENT_NS, Cache, Facts


@dataclass(frozen=True)
class RuleGroup:
    """Rules that share one pass over the data: ``summaries`` maps each rule id to its one-line statement.

    ``reads`` names the kinds of input the group's findings depend on (``esoi.structure.structure_check.rules.group_cache.KINDS``:
    ``tree``, ``records``, ``code``, ``docs``, ``results``, ``config``, ``git``, ``env``, ``chain``). While none of those has changed since
    the last check, the group is not run again: its findings and everything it added to the check are replayed. A group that reads
    something no kind covers (another repository, an installed package) leaves ``reads`` as ``None`` and always runs; a plugin that
    does not say what it reads is such a group. Declare more kinds when unsure, never fewer."""
    summaries: Dict[str, str]
    run: Callable[["Context"], List[str]]
    reads: Optional[frozenset] = None


@dataclass
class Context:
    """Everything a rule may look at, loaded once per check."""
    config: Config
    registry: Registry
    files: List[str]
    template: Dict[str, List[Dict[str, str]]]
    results: Dict[str, Rows]
    table: Optional[Dict] = None
    history: Dict[str, Dict[str, List[Dict[str, str]]]] = field(default_factory=dict)   # every results row, oldest first
    table_error: str = ""
    strict: bool = False
    for_decision: bool = False   # a decision or release depends on the selected results now: a stale one is a to-do (``esoi check --for-decision``)
    stale_info: List[str] = field(default_factory=list)   # S20 stale results nothing depends on: information (a count), not to do
    used_waivers: Set[Tuple[str, str]] = field(default_factory=set)
    modules: Optional[Cache] = None
    advisory: List[str] = field(default_factory=list)   # findings of opt-in rules that are not strict: to do, never a failure
    digests: Dict[str, Tuple[Tuple[int, int], str]] = field(default_factory=dict)   # (size, mtime) and content sha1 of each file asked about
    local: Any = field(default_factory=threading.local, repr=False)   # the waivers the running thread's group has used (``recording``)
    shared: Dict[str, Any] = field(default_factory=dict)   # results one rule worked out for the others of this check (``once``)
    chain: str = ""   # the digest of what an entry check reads beyond the project's files, worked out once per check
    background: Dict[str, Tuple[Any, Future]] = field(default_factory=dict)   # checks started before the rules run, by name (``entry_rules.start_background``)

    @property
    def root(self) -> Path:
        return self.config.root

    @property
    def solutions(self) -> List[Dict[str, str]]:
        return self.registry.solutions

    @property
    def components(self) -> List[Dict[str, str]]:
        return self.registry.components

    def every_solution(self) -> List[Dict[str, str]]:
        """Measured and specification solutions together, in specification order."""
        return self.registry.every_solution()

    def cache(self) -> Cache:
        if self.modules is None:
            self.modules = Cache(self.root, self.config.cache, None)   # its digests make the fingerprint, which then binds it
            self.modules.bind(self.fingerprint())
        return self.modules

    def once(self, name: str, compute: Callable[[], Any]) -> Any:
        """The result of ``compute()``, worked out the first time ``name`` is asked in this check and shared after. The context is
        built once per check, after any generated file is written, so a shared result never describes files older than the run."""
        if name not in self.shared:
            self.shared[name] = compute()
        return self.shared[name]

    def content_digest(self, rel: str) -> Tuple[int, str]:
        """``(size, sha1 of the bytes)`` of a repository file. A remembered result is keyed by what the files say, not by their
        modification times, so a generated file rewritten with the same text does not drop it. The bytes are read again only when
        the size or modification time moved since they were last read (remembered on disk beside the module facts)."""
        found = self.digests.get(rel)
        stat = (self.root / rel).stat()
        if found is None or found[0] != (stat.st_size, stat.st_mtime_ns) or time.time_ns() - stat.st_mtime_ns <= RECENT_NS:
            found = self.digests[rel] = ((stat.st_size, stat.st_mtime_ns), self.cache().digest(rel)[1])
        return stat.st_size, found[1]

    def fingerprint(self) -> str:
        """What every remembered plugin result depends on besides its own files: the configuration and the structure
        folder (the specifications and their headers)."""
        from esoi.structure.intent_registry.intents import INTENT_FILE, SPEC_FILES
        base = self.config.structure_dir.rstrip("/") + "/"
        spec_names = {INTENT_FILE, *SPEC_FILES}   # specifications kept beside the code change what a remembered result depends on
        stats = [[f, *self.content_digest(f)]
                 for f in self.files if (f.startswith(base) or f.rsplit("/", 1)[-1] in spec_names) and (self.root / f).is_file()]
        settings = json.dumps(asdict(self.config), sort_keys=True, default=str)
        return hashlib.sha1((settings + json.dumps(stats)).encode()).hexdigest()

    def facts(self, rel: str) -> Facts:
        """Docstring, imports, environment reads and line count of a Python module, from one cached parse."""
        return self.cache().get(rel)

    def memo(self, name: str, globs: List[str], compute: Callable[[], Any], extra: str = "") -> Any:
        """Remember a plugin's expensive, JSON-serializable result until any file matching ``globs`` changes.

        ``compute`` must read nothing outside the files the globs name (and must not call ``waived``: record the keys
        it consulted in its result and ask afterwards), or a stale answer can be reused. When it does read more (another package,
        the esoi library), ``extra`` is a digest of that, added to the key."""
        matchers = [glob_re(g) for g in globs]
        stats = []
        for f in self.files:
            if any(rx.match(f) for rx in matchers):
                stats.append([f, *self.content_digest(f)])
        key = hashlib.sha1((json.dumps(stats) + extra).encode()).hexdigest()
        return self.cache().memo(name, key, compute)

    def waived(self, rule: str, key: str) -> bool:
        """Whether ``waivers.csv`` excuses ``rule`` at ``key``; a waiver that excuses something is marked used."""
        for w in self.registry.waivers:
            if w["rule"] == rule and w["path"] == key:
                self.mark_used([(rule, key)])
                return True
        return False

    def mark_used(self, pairs) -> None:
        """Count waivers as used (S9 reports the others), and note them for the group being recorded on this thread."""
        pairs = list(pairs)
        self.used_waivers.update(pairs)
        recorded = getattr(self.local, "used", None)
        if recorded is not None:
            recorded.update(pairs)

    @contextmanager
    def recording(self):
        """Inside the block, the waivers used on this thread are collected in the yielded set (so a group's effect can be replayed)."""
        before, self.local.used = getattr(self.local, "used", None), set()
        try:
            yield self.local.used
        finally:
            self.local.used = before

    @cached_property
    def owners(self) -> Dict[str, List[str]]:
        """{file: [component ids whose path globs match it]}."""
        owners: Dict[str, List[str]] = {f: [] for f in self.files}
        for row in self.components:
            for pattern in ids(row["path"]):
                rx = glob_re(pattern)
                for f in self.files:
                    if rx.match(f) and row["component_id"] not in owners[f]:
                        owners[f].append(row["component_id"])
        return owners

    @cached_property
    def file_layer(self) -> Dict[str, str]:
        """The layer of each file: its package folder when that is a layer name (so a file placed in the wrong
        component cannot hide a violation), else the layer of the component that owns it."""
        config, layer_of = self.config, {r["component_id"]: r["layer"] for r in self.components}
        out: Dict[str, str] = {}
        base = config.package_dir + "/"
        for f, owning in self.owners.items():
            rest = f[len(base):] if config.package_dir and f.startswith(base) else ""
            pkg = rest.split("/")[0] if "/" in rest else ""
            if pkg in config.layer_rank:
                out[f] = pkg
            elif owning:
                out[f] = layer_of[owning[0]]
        return out

    def top_layer(self, top: str) -> str:
        """Layer of ``<package>/<top>`` (a module or a subpackage), from its owning component."""
        base = self.config.package_dir
        for cand in (f"{base}/{top}.py", f"{base}/{top}/__init__.py"):
            if cand in self.file_layer:
                return self.file_layer[cand]
        return next((v for f, v in self.file_layer.items() if f.startswith(f"{base}/{top}/")), "")

    def harness_arms(self, command: str) -> List[Tuple[str, str]]:
        from esoi.structure.intent_registry.registry import harness_arms
        return harness_arms(self.config, command)
