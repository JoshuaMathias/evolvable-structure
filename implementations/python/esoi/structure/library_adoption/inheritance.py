"""What a solution takes from the one it specializes, worked out in this one place while the specifications are read, so every page, check, selection and search sees the same.

The rule is the template's (``Specializes`` in ``SKILL.md``): a solution inherits all fields, metrics and the current best implementation of the one solution it specializes, except where it states
something itself. It does not inherit the other connections: problems, ideals, the intent, what is built on it, what it governs. So for a solution that names a parent:

* **a field** (``FIELDS``) it leaves empty is the parent's. Its name is always its own.
* **the metrics** are the parent's when it names none: ``metric_ids`` with the authoritative one. They are not measured again for it: running the parent's metric is the parent's.
* **the current best implementation** is the parent's until it selects its own, also when it states a metric of its own: another metric is not another implementation. It is given by its full
  id (``parent:implementation``) under ``BEST``, because it stays the parent's. The parent's results never count as its own, so by a metric of its own it is not measured yet.
* **tags** add up along the chain, as they did before (``runtime.implementation_selection.settings``): the parent's hold beside its own.

A parent may specialize another; what it inherited is passed on. A loaded row says under ``inherited`` where each value came from (``tables.inherited``); ``tables.stated`` gives the row as its file
holds it. Nothing inherited is ever written to a file. A cycle, a parent that isn't there and a second parent inherit nothing, and ``findings`` says so with the step that corrects it.

Building with a solution is applying it, not specializing it. The approaches to staying changeable are what every implementation is built with, so readers have to tell them from the solutions it
calls. **A solution is an approach when what it specializes leads to** ``ROOT``, in this repository or through ``@esoi/`` and ``@library/``; its id says nothing. ``note_approaches`` works that out
once, where the rows are loaded, and marks the rows.

Projects written before version 16 of the template (``APPLIED_SINCE``) name an approach as the parent of a solution that is built with it, which reads exactly as a narrower approach does now. The
version a project records says which of the two it means: up to 15, or with none recorded, a solution that names an approach as its parent applies it. It inherits nothing (``applies_as_parent``) and
keeps working, until ``esoi migrate approaches`` moves the approach to the dependencies of the implementation that applies it."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from esoi.structure.intent_registry.tables import APPLIES, INHERITED_KEY, IS_APPROACH, SEP, ids, inherited, is_approach

Row = Dict[str, str]
BEST = "inherited_selected"   # on a loaded row only: the id of the implementation that is best for it, when that is the parent's
ROOT = "evolve-without-breaking-dependents"   # the approach every approach to staying changeable is a narrower kind of
APPLIED_SINCE = 16            # the template version from which an approach is named where it is applied, and a parent is always the general kind
MILESTONES = ("milestones", "milestones_sentence", "milestones_end_condition")
FIELDS = ("description", "purpose", "approach", "out_of_scope", "measures_of_success", *MILESTONES, "limitations", "knowledge", "tags", "parameters", "inputs", "outputs", "effects",
          "usage_notes", "application_question", "operator")
METRICS = ("metric_ids", "authoritative_metric_id", "metric_ids_limitations")
CORRECT = "set `specializes` to the one solution it is a narrower kind of"


def applies_as_parent(row: Mapping[str, str]) -> List[str]:
    """The approaches a loaded row still names as its parent although it is built with them. An approach that names one is a narrower kind of it."""
    applied = ids(row.get(APPLIES) or "")
    return [] if is_approach(row) else [one for one in ids(row.get("specializes", "")) if one in applied]


class Approaches:
    """Which solutions of one repository, and of the libraries it names, are approaches to staying changeable. Files are read, not loaded, and only those of a library a cell names; each answer is kept.
    ``own`` are solutions known to be approaches (``esoi migrate approaches --keep``), and ``unread`` says why a library could not be asked."""

    def __init__(self, rows: Iterable[Mapping[str, str]], config: Any = None, own: Iterable[str] = (), met: Optional[Dict[str, "Approaches"]] = None) -> None:
        self.rows = {r.get("solution_id", ""): r for r in reversed(list(rows))}
        self.config = config
        self.older = config is not None and applies_by_specializing(config)
        self.known: Dict[str, bool] = {ROOT: True, **{one: True for one in own}}
        self.met = met if met is not None else {}    # by root folder, shared by all that one walk meets, so libraries that name each other end
        self.unread: Dict[str, str] = {}
        if config is not None:
            self.met.setdefault(str(config.root), self)

    def __contains__(self, cell: str) -> bool:
        if cell not in self.known:
            self.known[cell] = False     # what a cycle finds
            self.known[cell] = self.elsewhere(cell) if cell.startswith("@") else self.here(self.rows.get(cell, {}))
        return self.known[cell]

    def here(self, row: Mapping[str, str]) -> bool:
        if (row.get("adopts") or "").strip():
            return row["adopts"].strip() in self
        named = ids(row.get("specializes") or "")
        return not self.older and len(named) == 1 and named[0] in self

    def elsewhere(self, cell: str) -> bool:
        name, _, solution_id = cell[1:].partition("/")
        entry = (self.config.adopts or {}).get(name) if self.config is not None else None
        if entry is None and name == "esoi":
            from esoi.structure.library_adoption.applied import package_solutions   # read here: it completes its rows with this module
            return is_approach(package_solutions().get(solution_id, {}))
        if not isinstance(entry, dict) or not str(entry.get("repo", "")).strip():
            self.unread[cell] = f"no configuration says where the library {name} is"
            return False
        from esoi.structure.intent_registry import config as config_module
        from esoi.structure.intent_registry.intents import read_rows
        root = (Path(self.config.root) / str(entry["repo"])).resolve()
        if str(root) not in self.met:
            try:
                conf = config_module.load(root)
                self.met[str(root)] = Approaches(read_rows(conf, "solutions.csv"), conf, met=self.met)
            except (config_module.ConfigError, OSError, ValueError) as error:
                self.unread[cell] = f"the library {name} cannot be read ({error})"
                return False
        return solution_id in self.met[str(root)]


def applies_by_specializing(config: Any) -> bool:
    """Whether a repository's specifications follow a template before ``APPLIED_SINCE``, where the parent of a solution may be the approach it is built with."""
    from esoi.structure.intent_registry.template_sync.interface import recorded_version   # read here: that unit reads registries
    return (recorded_version(config)[0] or 0) < APPLIED_SINCE


def note_approaches(rows: Iterable[Row], implementations: Iterable[Row], config: Any = None, own: Iterable[str] = ()) -> Approaches:
    """Mark which solutions are approaches (``IS_APPROACH``), which each implementation applies, and on each solution which its implementation in use applies (``APPLIES``): those of the selected one,
    or of all when none is selected, after any it still names as its parent. ``rows`` are all solutions of the repository."""
    from esoi.runtime.implementation_selection.select import default_name
    rows = list(rows)
    found = Approaches(rows, config, own)
    held: Dict[str, List[Row]] = {}
    for one in implementations:
        held.setdefault(one.get("solution_id", ""), []).append(one)
        applied = [a for a in ids(one.get("uses_solution_ids", "")) if a in found]
        if applied:
            one[APPLIES] = SEP.join(applied)
    for row in rows:
        solution_id = row.get("solution_id", "")
        if solution_id in found:
            row[IS_APPROACH] = "yes"
        mine = held.get(solution_id, [])
        chosen = default_name(row, mine)
        mine = [i for i in mine if chosen and i.get("implementation_id", "").partition(":")[2].lower() == chosen] or mine
        parents = [] if solution_id in found else [one for one in ids(row.get("specializes") or "") if one in found]
        applied = list(dict.fromkeys(parents + [a for i in mine for a in ids(i.get(APPLIES, ""))]))
        if applied:
            row[APPLIES] = SEP.join(applied)
    return found


def parent_of(row: Mapping[str, str]) -> str:
    """The one solution a row specializes: empty when it names none, several, or only an approach it applies."""
    named = [one for one in ids(row.get("specializes", "")) if one not in applies_as_parent(row)]
    return named[0] if len(named) == 1 and len(ids(row.get("specializes", ""))) == 1 else ""


class Family:
    """The rows of one repository, completed by what they inherit. ``libraries`` is made only when a parent in another library is met."""

    def __init__(self, rows: Iterable[Row], config: Any = None, implementations: Iterable[Mapping[str, str]] = ()) -> None:
        self.implementations = list(implementations)
        self.rows = {r.get("solution_id", ""): r for r in reversed(list(rows))}
        self.config = config
        self.libraries: Any = None
        self.broken: Dict[str, str] = {}     # solution -> why it inherits nothing
        self.done: set = set()

    def outside(self, name: str, solution_id: str) -> Tuple[Optional[Row], str]:
        """``(the completed row, why it can't be read)`` of a parent in another library."""
        from esoi.structure.library_adoption.resolve import Libraries   # read here: that module loads registries, which are completed by this one
        if self.config is None:
            return None, "no configuration says where its library is"
        self.libraries = self.libraries or Libraries(self.config)
        library = self.libraries.get(name)
        if library.error:
            return None, library.error
        row = library.solution(solution_id)
        return row, "" if row is not None else f"the library {name} has no solution {solution_id}"

    def above(self, row: Row, below: Tuple[str, ...]) -> Tuple[Optional[Row], str, str]:
        """``(the completed parent, how it is named from here, why there is none)`` of a row."""
        parent = parent_of(row)
        if parent.startswith("@"):
            library, _, solution_id = parent[1:].partition("/")
            found, why = self.outside(library, solution_id)
            return found, f"@{library}/", why
        if parent in below:
            return None, "", f"a cycle: {' -> '.join((*below, parent))}"
        if parent not in self.rows:
            return None, "", f"{parent} is no solution here"
        if (self.rows[parent].get("adopts") or "").strip():    # an adopted solution's words are the library's; what the project added to it is here
            from esoi.structure.library_adoption.resolve import Libraries, follow
            self.libraries = self.libraries or Libraries(self.config)
            words = follow(self.libraries, self.rows[parent]).row or {}
            return {**{c: words.get(c, "") for c in FIELDS}, **{k: v for k, v in self.rows[parent].items() if v}}, "", ""
        self.complete(parent, below)
        why = self.broken.get(parent, "")
        return self.rows[parent], "", why if why.startswith("a cycle") and row["solution_id"] in why else ""

    def complete(self, solution_id: str, below: Tuple[str, ...] = ()) -> None:
        row = self.rows[solution_id]
        if solution_id in self.done or (row.get("adopts") or "").strip():
            return
        if parent_of(row):
            parent, place, why = self.above(row, (*below, solution_id))
            if why:
                self.broken[solution_id] = why
            elif parent is not None:
                theirs = self.libraries.get(place[1:-1]).registry if place else None    # none for the installed package, whose solutions select by name
                held = self.implementations if not place else theirs.implementations if theirs is not None else ()
                take(row, parent, place, held)
        elif len(ids(row.get("specializes", ""))) > 1:
            self.broken[solution_id] = f"it names {len(ids(row['specializes']))} solutions, and a solution specializes one"
        self.done.add(solution_id)


def metric_from(row: Row, parent: Row, place: str = "") -> Row:
    """The metric columns a row takes from its parent: all of them when it states no metric, none when it does. This is the one place where that is decided."""
    if (row.get("metric_ids") or "").strip():
        return {}
    return {c: parent[c] if c == METRICS[2] else SEP.join(one if one.startswith("@") else place + one for one in ids(parent[c])) for c in METRICS if (parent.get(c) or "").strip()}


def take(row: Row, parent: Row, place: str = "", implementations: Iterable[Mapping[str, str]] = ()) -> None:
    """Complete ``row`` with what it doesn't state itself. ``place`` (``@library/``) is put before the ids of a parent in another library, and ``implementations`` are those beside the parent."""
    before = inherited(parent)
    came = inherited(row)
    name = parent.get("solution_id", "")

    def source(column: str) -> str:
        found = before.get(column, name)
        return found if found.startswith("@") else place + found

    for column in FIELDS:
        if column in MILESTONES[1:] and "milestones" not in came:
            continue
        if not (row.get(column) or "").strip() and (parent.get(column) or "").strip():
            row[column], came[column] = parent[column], source(column)
    for column, value in metric_from(row, parent, place).items():
        row[column], came[column] = value, source(column)
    if not (row.get("selected") or "").strip():
        from esoi.runtime.implementation_selection.select import default_name
        chosen = default_name(parent, list(implementations))
        best = parent.get(BEST) or (f"{name}:{chosen}" if chosen else "")
        if best:
            row[BEST] = best if best.startswith("@") else place + best
    if came:
        row[INHERITED_KEY] = json.dumps(came, sort_keys=True)


def complete(rows: List[Row], config: Any = None, implementations: Iterable[Mapping[str, str]] = ()) -> Dict[str, str]:
    """Complete every row in place. Returns ``{solution: why it inherits nothing}`` for each parent that can't be followed."""
    if not any((r.get("specializes") or "").strip() for r in rows):
        return {}
    family = Family(rows, config, implementations)
    for solution_id in list(family.rows):
        family.complete(solution_id)
    return family.broken


def findings(rows: List[Row], config: Any = None) -> List[str]:
    """One line for each solution whose parent can't be followed, with the step that corrects it. Whether a parent in another library is there is ``resolve.unresolved``'s to say."""
    held = [{k: v for k, v in r.items() if k not in (BEST, INHERITED_KEY)} for r in rows]
    away = {r.get("solution_id", "") for r in held if parent_of(r).startswith("@")}
    broken = {sid: why for sid, why in complete(held, config).items() if sid not in away}
    return [f"{sid}: it inherits nothing from the solution it specializes, because of {why}; next: {CORRECT}" if why.startswith("a cycle")
            else f"{sid}: it inherits nothing, because {why}; next: {CORRECT}" for sid, why in broken.items()]


def came_from(row: Mapping[str, str], *columns: str) -> str:
    """How a value a loaded row inherits is marked wherever it is shown: ``(inherited from evolve-code)``, for the first of ``columns`` that holds anything. Empty for one it states itself."""
    column = next((c for c in columns if (row.get(c) or "").strip()), "")
    source = row[BEST].partition(":")[0] if column == BEST else inherited(dict(row)).get(column, "")
    return f"(inherited from {source})" if source else ""


def with_source(row: Mapping[str, str], said: str, *columns: str) -> str:
    """The text shown for a value, after where it comes from when the row inherits it: ``(inherited from evolve-code) VALUE``. The text alone when the row states it, and nothing when there is none."""
    return " ".join(part for part in (came_from(row, *columns), said) if part) if said else ""


def told(row: Mapping[str, str]) -> List[str]:
    """What a loaded row inherits, in words, one entry per solution it comes from: ``Purpose, inputs from evolve-code``."""
    by_source: Dict[str, List[str]] = {}
    for column, source in inherited(dict(row)).items():
        if column not in MILESTONES[1:] and column not in METRICS[1:]:
            by_source.setdefault(source, []).append("metrics" if column == "metric_ids" else column.replace("_", " "))
    if row.get(BEST):
        unmeasured = ", not yet measured by this solution's own metric" if (row.get("metric_ids") or "").strip() and "metric_ids" not in inherited(dict(row)) else ""
        by_source.setdefault(row[BEST].partition(":")[0], []).append(f"the current best implementation ({row[BEST].partition(':')[2]}{unmeasured})")
    return [f"{', '.join(what)} from {source}" for source, what in by_source.items()]
