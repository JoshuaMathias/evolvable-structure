"""Read an adoption: the rows of a repository that reference a solution of another library's specifications, and the library they point at.

A row of ``solutions.csv`` whose ``adopts`` cell reads ``@<library>/<solution id>`` is an ADOPTED solution: the library defines it and
the row holds only the reference, the repository's binding and the arms it adds. A row whose ``specializes`` cell reads the same way is a
SPECIALIZED solution: a full specification of its own for the part of a library solution that needs this repository's data. Which repository
``<library>`` means is configuration: ``[adopts.<library>] repo = "../hub"`` (and optionally ``url``, where generated pages link). The
library's specifications are read with the same loader as this repository's; nothing of them is copied. Standard library only.

A library's row may itself adopt (library B adopts from library C, this repository adopts B's row): ``follow`` walks such a chain, each hop read in
the library the row lives in (``[adopts.<name>]`` of THAT library's configuration), to the ROOT row, the first row with no ``adopts`` cell, which owns
the words. It is the one chain-following function: every reader of an adopted row's words goes through it. A cycle, a missing library or solution, and
a chain longer than ``MAX_CHAIN_DEPTH`` hops end it with an error that names the chain, never a crash or an empty text.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry, load as load_registry
from esoi.structure.intent_registry.tables import HOLDING_SNAPSHOT, SNAPSHOT, ids, nearest_first

REFERENCE = re.compile(r"^@([\w.-]+)/([\w.-]+)$")
KINDS = ("adopts", "specializes")
#: The most hops (``adopts`` references) one chain may follow before it is a finding. Real chains are one to three hops (project, framework, library);
#: eight leaves room and still stops a runaway or generated chain before it reads a library per hop without end.
MAX_CHAIN_DEPTH = 8
#: Library roots being read now, so libraries that adopt from each other cannot read each other without end (the cycle is reported by ``follow``).
READING: set = set()


@dataclass(frozen=True)
class Reference:
    """One row's reference to a library solution."""
    kind: str          # "adopts" or "specializes"
    local_id: str      # the row's own solution id
    library: str       # the name in [adopts.<library>]
    solution_id: str   # the library's solution id


@dataclass
class Library:
    """A library's loaded specifications, or the reason they could not be read."""
    name: str
    root: Optional[Path] = None
    config: Optional[Config] = None
    registry: Optional[Registry] = None
    url: str = ""
    error: str = ""
    indexed: Optional[Dict[str, Dict[str, str]]] = field(default=None, repr=False, compare=False)   # the solutions by id, built when first asked

    def solution(self, solution_id: str) -> Optional[Dict[str, str]]:
        if self.indexed is None:
            self.indexed = {}
            for r in (self.registry.every_solution() if self.registry is not None else []):
                self.indexed.setdefault(r.get("solution_id"), r)   # the first row of an id, as a scan of the rows would find
        return self.indexed.get(solution_id)

    def page(self, solution_id: str) -> Optional[Path]:
        """The generated README of the intent folder that holds the library's solution, when there is one."""
        row = self.solution(solution_id)
        if row is None or self.config is None:
            return None
        folder = next((f for i, f in intents.folders(self.config) if i == row.get("intent_id", i)), None)
        page = folder / "README.md" if folder else None
        return page if page is not None and page.is_file() else None


def parse(cell: str) -> Optional[Tuple[str, str]]:
    """``(library, solution id)`` of an ``@library/solution`` cell, or None when the cell is empty or malformed."""
    found = REFERENCE.match((cell or "").strip())
    return (found.group(1), found.group(2)) if found else None


def references(config: Config, registry: Registry) -> Tuple[List[Reference], List[str]]:
    """Every adoption and specialization the specifications make, and the cells that are not an ``@library/solution`` reference."""
    out: List[Reference] = []
    malformed: List[str] = []
    rows = [r for r in registry.every_solution() if any((r.get(kind) or "").strip() for kind in KINDS)]
    for row in rows:
        for kind in KINDS:
            for cell in ids(row.get(kind) or ""):
                if kind == "specializes" and not cell.startswith("@"):   # a plain id names a class in this repository (see ``perspective_of``)
                    continue
                parsed = parse(cell)
                if parsed is None:
                    malformed.append(f"{row.get('solution_id', '')}: {kind} {cell!r}")
                else:
                    out.append(Reference(kind, row.get("solution_id", ""), parsed[0], parsed[1]))
    return out, malformed


class Libraries:
    """The libraries a repository names under ``[adopts]``, each read once."""

    def __init__(self, config: Config, shared: Optional[Dict[str, "Libraries"]] = None) -> None:
        self.config = config
        self.loaded: Dict[str, Library] = {}
        self.shared: Dict[str, Libraries] = shared if shared is not None else {}   # every repository's Libraries met in one walk, by root
        self.shared[str(config.root)] = self

    def of(self, library: Library) -> "Libraries":
        """The libraries a library itself names under ``[adopts]``, resolved from the library's own root (a chain's next hop)."""
        if library.config is None:   # the installed package: its solutions adopt from no library
            return self
        key = str(library.root)
        if key not in self.shared:
            self.shared[key] = Libraries(library.config, self.shared)
        return self.shared[key]

    def get(self, name: str) -> Library:
        if name not in self.loaded:   # within a snapshot (``tables.snapshot``) every reader of this repository shares the one read of a library
            key = ("library", str(self.config.root), name)
            if key in SNAPSHOT:
                self.loaded[name] = SNAPSHOT[key]   # type: ignore[assignment]
            else:
                self.loaded[name] = self.read(name)
                if HOLDING_SNAPSHOT[0] and not self.loaded[name].error:   # an error may come of where the walk stood (a cycle), so it is not shared
                    SNAPSHOT[key] = self.loaded[name]
        return self.loaded[name]

    def read(self, name: str) -> Library:
        entry = (self.config.adopts or {}).get(name)
        if entry is None and name == "esoi":   # ``@esoi/<id>`` needs no configuration: the installed package carries its own specifications
            from esoi.structure.library_adoption import applied   # read here: that module reads this one
            return Library(name, Path(applied.__file__).resolve().parents[2], indexed=applied.package_solutions())
        if not isinstance(entry, dict) or not str(entry.get("repo", "")).strip():
            return Library(name, error=f"no `[adopts.{name}] repo = ...` in the configuration says where the library {name} is")
        root = (self.config.root / str(entry["repo"])).resolve()
        if root in READING:
            return Library(name, root, error=f"the library {name} is being read already: libraries that adopt from each other in a cycle")
        READING.add(root)
        try:
            conf = config_module.load(root)
            return Library(name, root, conf, load_registry(conf), str(entry.get("url", "")))
        except (config_module.ConfigError, OSError, ValueError) as exc:
            return Library(name, root, error=f"the library {name} cannot be read ({exc})")
        finally:
            READING.discard(root)

    def every(self) -> List[Library]:
        return [self.get(name) for name in sorted(self.config.adopts or {})]


@dataclass(frozen=True)
class Resolved:
    """Where an adoption chain ends: the ROOT row that owns the words (None when the chain broke), the references followed, and why it broke."""
    row: Optional[Dict[str, str]]
    links: Tuple[str, ...] = ()   # each ``@library/solution`` followed, in order
    error: str = ""               # empty when the chain reached a root row; otherwise the reason, naming the chain
    library: str = ""             # the library the root row lives in ('' when the start row is its own root)


def follow(libraries: Libraries, row: Dict[str, str]) -> Resolved:
    """Follow ``row``'s ``adopts`` through libraries to the root row, the first one with no ``adopts`` cell (``row`` itself when it has none).

    ``libraries`` is the home of ``row``: the repository's, or, for a row of a library, ``libraries.of(library)``, because each hop's ``@library`` name is
    read in the configuration of the repository the row lives in. A malformed cell, a library that is not configured or cannot be read, a library
    without the solution, a cycle and a chain of more than ``MAX_CHAIN_DEPTH`` hops return ``row=None`` and an ``error`` that names the chain."""
    start = row.get("solution_id", "")
    home, current, links = libraries, row, []
    seen = {(str(libraries.config.root), start)}
    library = ""
    while (current.get("adopts") or "").strip():
        cell = current["adopts"].strip()
        parsed = parse(cell)
        named = " -> ".join([start] + links)
        if parsed is None:
            return Resolved(None, tuple(links), f"adoption chain {named}: {cell!r} is not written @library/solution_id")
        reference = f"@{parsed[0]}/{parsed[1]}"
        if len(links) >= MAX_CHAIN_DEPTH:
            return Resolved(None, tuple(links), f"adoption chain {named} -> {reference}: more than {MAX_CHAIN_DEPTH} hops (MAX_CHAIN_DEPTH); next: adopt nearer the root")
        lib = home.get(parsed[0])
        if lib.error:
            return Resolved(None, tuple(links), f"adoption chain {named} -> {reference}: {lib.error}" if links else lib.error)
        key = (str(lib.root), parsed[1])
        if key in seen:
            return Resolved(None, tuple(links) + (reference,), f"adoption chain {' -> '.join([start] + links + [reference])}: a cycle, {reference} is reached twice")
        target = lib.solution(parsed[1])
        if target is None:
            return Resolved(None, tuple(links), f"adoption chain {named} -> {reference}: the library {parsed[0]} has no solution {parsed[1]}" if links
                            else f"the library {parsed[0]} has no solution {parsed[1]}")
        seen.add(key)
        links.append(reference)
        home, current, library = home.of(lib), target, parsed[0]
    return Resolved(current, tuple(links), "", library)


def unresolved(config: Config, registry: Registry) -> List[str]:
    """One line per reference that does not resolve to a solution of a readable library, and per adoption chain that does not reach a root row
    (a cycle, a missing link, more than ``MAX_CHAIN_DEPTH`` hops): empty when every one does."""
    libraries = Libraries(config)
    refs, malformed = references(config, registry)
    out = [f"{item} is not written @library/solution_id" for item in malformed]
    rows = {r.get("solution_id", ""): r for r in registry.every_solution()}
    for sid, row in rows.items():
        out += [f"{sid}: it specializes {base}, which is no solution here" for base in ids(row.get("specializes") or "") if not base.startswith("@") and base not in rows]
    for ref in refs:
        if ref.kind == "adopts" and ref.local_id in rows:
            found = follow(libraries, rows[ref.local_id])
            if found.error:
                out.append(f"{ref.local_id}: {found.error}")
            continue
        lib = libraries.get(ref.library)
        if lib.error:
            out.append(f"{ref.local_id}: {lib.error}")
        elif lib.solution(ref.solution_id) is None:
            out.append(f"{ref.local_id}: the library {ref.library} has no solution {ref.solution_id}")
    return out


BASE_CLASS = "measure-by-perspective"   # the class every measuring solution specializes; its ``perspective`` is the default of the ``perspective`` parameter


def class_value(registry: Registry, solution_id: str, column: str) -> str:
    """The default of a base-class parameter (``perspective`` or ``holder``) for a measuring solution: the first solution on its ``specializes`` chain (plain solution
    ids in this repository) that states one in ``column``, the nearest first, then the base class ``measure-by-perspective``; an empty string when none does."""
    rows = {r.get("solution_id"): r for r in registry.every_solution()}
    for sid in nearest_first(solution_id, lambda one: ids(rows.get(one, {}).get("specializes") or "")):
        if (rows.get(sid, {}).get(column) or "").strip():
            return rows[sid][column].strip()
    return (rows.get(BASE_CLASS, {}).get(column) or "").strip()


def perspective_of(registry: Registry, solution_id: str) -> str:
    """The default perspective (``kind`` or ``kind:name``) a measuring solution is applied from."""
    return class_value(registry, solution_id, "perspective")


def holder_of(registry: Registry, solution_id: str) -> str:
    """The default holder (``ai``, ``human`` or ``code``, each optionally ``:name``) that applies a measuring solution."""
    return class_value(registry, solution_id, "holder")
