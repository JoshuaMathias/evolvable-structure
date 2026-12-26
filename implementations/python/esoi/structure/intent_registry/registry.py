"""Load a repository's registry: the CSV specifications in its structure folder, with each solution joined to its metrics.

A solution links its metrics through ``metric_ids``; a metric's name and command live on the metric record
(``metrics.csv``), so every rule and report that reads a solution's ``metric_command`` sees that one source.
A registry with no ``metrics.csv`` keeps the columns it has.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry.config import Config, load as load_config
from esoi.structure.intent_registry.intents import read_rows
from esoi.structure.intent_registry.tables import SEP, ids, is_command


def adopts(row: Dict[str, str]) -> bool:
    """Whether a solution row is an adopted one: its ``adopts`` cell references a library's solution."""
    return bool((row.get("adopts") or "").strip())


@dataclass
class Registry:
    """The CSV specifications of one repository, as lists of row dicts."""
    components: List[Dict[str, str]] = field(default_factory=list)
    solutions: List[Dict[str, str]] = field(default_factory=list)
    metrics: List[Dict[str, str]] = field(default_factory=list)
    problems: List[Dict[str, str]] = field(default_factory=list)
    ideals: List[Dict[str, str]] = field(default_factory=list)
    implementations: List[Dict[str, str]] = field(default_factory=list)
    waivers: List[Dict[str, str]] = field(default_factory=list)
    principles: List[Dict[str, str]] = field(default_factory=list)
    missing: List[Tuple[str, str]] = field(default_factory=list)   # (file, column) the rules read that a file lacks
    specifications: List[Dict[str, str]] = field(default_factory=list)   # solutions with no metric command (derived), and retired ones
    retired: frozenset = frozenset()   # ids of the solutions that were set aside (`esoi retire`): still read, and nothing measures, ranks or selects them
    solution_order: List[str] = field(default_factory=list)   # every solution id in tree order
    legacy_metric_text: List[str] = field(default_factory=list)   # ids of metrics whose own row still holds name/purpose/limitations (``measuring``)
    applied: List[Dict[str, str]] = field(default_factory=list)   # the applied solutions of every intent (``applied_solutions.csv``, ``esoi.structure.library_adoption.applied``)
    adopted: List[Dict[str, str]] = field(default_factory=list)   # rows whose `adopts` cell references a library's solution (the same row objects as in ``solutions`` or ``specifications``)

    def every_solution(self) -> List[Dict[str, str]]:
        """Measured solutions and specification solutions together, in the order the specifications list them."""
        by_id = {r.get("solution_id", ""): r for r in self.solutions + self.specifications}
        return [by_id[i] for i in self.solution_order if i in by_id]

    def authored(self) -> List[Dict[str, str]]:
        """The solutions whose words this repository writes: every solution but the adopted ones. A rule or page that reads a solution's
        own text (description, purpose, problems, ideals, role) takes these; a rule that resolves an id or reads arms, metrics and ports takes ``every_solution()``."""
        return [r for r in self.every_solution() if not adopts(r)]


def join_metrics(solutions: List[Dict[str, str]], metrics: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Give each solution row the ``metric`` (names) and ``metric_command`` (commands) of its metric records."""
    if not metrics:
        return solutions
    by_id = {m.get("metric_id", ""): m for m in metrics}
    for row in solutions:
        linked = [by_id[i] for i in ids(row.get("metric_ids", "")) if i in by_id]
        row["metric"] = SEP.join(m.get("name", "") for m in linked if m.get("name"))
        row["metric_command"] = SEP.join(m.get("command", "") for m in linked if m.get("command"))
    return solutions


# Columns the rules read. A file that lacks one is reported (rules S2, S7, S9) and the rules see it as empty, so a
# header that was edited or never had the column cannot crash a check. An optional column (``interface_name``) is only a finding
# when something needs it (see rules.registry_rules).
RULE_COLUMNS = {
    "components.csv": ["component_id", "layer", "path", "role", "solutions"],
    "solutions.csv": ["solution_id", "implementations", "selected"],
    "waivers.csv": ["rule", "path", "reason"],
}
# ``by`` (who made an override) is written by `esoi override-finding` when one is recorded, so a waivers file without it is complete.
OPTIONAL_COLUMNS = {"solutions.csv": ["interface_name"], "waivers.csv": ["by"]}


def fill_columns(name: str, rows: List[Dict[str, str]], missing: List[Tuple[str, str]]) -> List[Dict[str, str]]:
    """Give every row an empty value for each column the rules read and the file lacks; record the lacking ones
    (the optional ones too, so a rule that needs one can say so)."""
    if rows:
        for column in RULE_COLUMNS.get(name, []) + OPTIONAL_COLUMNS.get(name, []):
            if column not in rows[0]:
                missing.append((name, column))
                for row in rows:
                    row[column] = ""
    return rows


def adopted_row(config: Config) -> Callable[[Dict[str, str]], Optional[Dict[str, str]]]:
    """The ROOT library row an adopting row's ``adopts`` chain ends at (``@library/solution``, followed through libraries that adopt in turn), read the
    first time one is needed, so a project that adopts a library's measuring solution specifies only its own part and its metrics still read the root's
    name, purpose and limitations. None when the row adopts nothing or its chain breaks (rule S53 names why)."""
    libraries: List[object] = []

    def library_row(row: Dict[str, str]) -> Optional[Dict[str, str]]:
        from esoi.structure.library_adoption.resolve import Libraries, follow   # read here: the resolver loads registries with this module
        if not (row.get("adopts") or "").strip():
            return None
        if not libraries:
            libraries.append(Libraries(config))
        return follow(libraries[0], row).row
    return library_row


def select_only_implementations(solutions: List[Dict[str, str]], implementations: List[Dict[str, str]]) -> None:
    """A solution with exactly one implementation and no ``selected`` cell has that one selected: with one alternative it is the one in use, whether or
    not anything measured it. Done where the specifications load, so every reader (the selector, the checks, the pages) sees the same selection."""
    held: Dict[str, List[str]] = {}
    for impl in implementations:
        held.setdefault(impl.get("solution_id", ""), []).append("" if (impl.get("archived") or "").strip() else impl.get("implementation_id", ""))
    for row in solutions:
        only = held.get(row.get("solution_id", ""), [])
        if not (row.get("selected") or "").strip() and len(only) == 1 and ":" in only[0]:
            row["selected"] = only[0].partition(":")[2]


def load(config: Config) -> Registry:
    """The specifications of every intent folder as one registry (the one structure folder in the legacy layout).

    A solution none of whose metrics has a command that records a run is a specification: it is defined and has alternatives, but no
    run measures it yet (its selected implementation builds on other solutions through ``uses_solution_ids`` or is a
    document). That is derived from the missing command, never declared. It is kept in ``specifications`` and out of
    ``solutions``, so the rules that demand a metric command, a component and a recorded run apply to the solutions
    that have them. A retired solution is kept there too, so what was set aside is no longer ranked, promoted or asked for a result."""
    from esoi.understanding.solution_consideration.knowledge import archived_ids, rows as knowledge_rows   # read here: it reads specifications with this package
    metrics = read_rows(config, "metrics.csv")
    missing: List[Tuple[str, str]] = []
    rows = join_metrics(fill_columns("solutions.csv", read_rows(config, "solutions.csv"), missing), metrics)
    implementations = read_rows(config, "implementations.csv")
    select_only_implementations(rows, implementations)
    from esoi.structure.library_adoption import inheritance   # read here: it reads libraries with this module
    inheritance.note_approaches(rows, implementations, config)
    inheritance.complete(rows, config, implementations)
    adopted = [r for r in rows if adopts(r)]
    every = rows
    from esoi.structure.intent_registry import measuring
    legacy = measuring.resolve(metrics, every, adopted_row(config))   # name, purpose and limitations come from the measuring solution when one is named
    retired = frozenset(archived_ids(config, knowledge_rows(config))) & {r.get("solution_id", "") for r in every}
    measured = [r for r in every if is_command(r.get("metric_command", ""), config.metric_command) and r.get("solution_id") not in retired]
    return Registry(
        components=fill_columns("components.csv", read_rows(config, "components.csv"), missing),
        solutions=measured,
        specifications=[r for r in every if r.get("solution_id") in retired or not is_command(r.get("metric_command", ""), config.metric_command)],
        retired=retired,
        solution_order=[r.get("solution_id", "") for r in every],
        adopted=adopted,
        legacy_metric_text=legacy,
        metrics=metrics,
        problems=read_rows(config, "problems.csv"),
        ideals=read_rows(config, "ideals.csv"),
        implementations=implementations,
        applied=read_rows(config, "applied_solutions.csv"),
        waivers=fill_columns("waivers.csv", read_rows(config, "waivers.csv"), missing),
        principles=read_rows(config, "principles.csv"),
        missing=missing)


def load_shared(config: Config) -> Registry:
    """``load(config)`` for a reader that only reads: within a snapshot (``tables.snapshot``) the registry is loaded once and every such
    reader gets the same object, so a rule asked about each of a hundred rows does not load the specifications a hundred times. A caller
    that changes what it gets uses ``load``."""
    from esoi.structure.intent_registry.tables import once_per_snapshot
    return once_per_snapshot(("registry", str(config.root)), lambda: load(config))


def harness_arms(config: Config, command: str) -> List[Tuple[str, str]]:
    """Every ``(component, implementation)`` a metric command runs, in order; the first is the primary metric."""
    return [(m.group(1), m.group(2)) for m in re.finditer(config.metric_command, command or "")]


def first_arm(config: Config, command: str) -> Tuple[str, str]:
    arms = harness_arms(config, command)
    return arms[0] if arms else ("", "")


def load_project(project: str) -> Tuple[Config, Registry]:
    """``(configuration, registry)`` of the project at the path ``project``: the two things every read-only entry of esoi starts from."""
    config = load_config(Path(project))
    return config, load(config)
