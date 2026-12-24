"""Read the needs the code declares for each recorded arm, compare them with the specifications, and write ``uses_solution_ids`` from them."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence, Set, Tuple

from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.interface import AssemblyError
from esoi.runtime.assemble_by_name.dependency_graph import problems
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.tables import APPLIES, ids, read_csv, read_header, write_csv


def declared_needs(assembler: Any, implementations: Sequence[Mapping[str, str]]) -> Tuple[Dict[str, Set[str]], List[str]]:
    """``({implementation_id: {solution ids it needs}}, findings)`` read from the constructor parameters of each recorded
    implementation and from the solutions its code calls. An arm that cannot be loaded (an optional dependency missing) is a finding, not an exception, and is
    left out of the first. A recorded alternative that names no code (an empty ``filepath``) and has no declaration is a described
    alternative ("no arm yet"): it has no needs, is left out of the first and is not a finding; its recorded
    ``uses_solution_ids`` is kept as written."""
    found: Dict[str, Set[str]] = {}
    findings: List[str] = []
    for row in implementations:
        iid = row["implementation_id"]
        sid, name = iid.split(":", 1) if ":" in iid else (iid, "")
        try:
            found[iid] = set(assembler.needed(assembler.load(sid, name), lazy=True))
        except AssemblyError as error:
            if not (artifacts.code_of(row)).strip():
                continue    # a described alternative names no code and no declaration: it has no needs and nothing to load
            findings.append(f"{iid}: cannot be loaded to read its needs ({error})")
    return found, findings


def uses_problems(assembler: Any, folder: Path) -> List[str]:
    """Every disagreement between the specifications in ``folder`` and the needs the code declares. Empty means sound."""
    rows = intents.read_tree(Path(folder), "implementations.csv")
    solutions = intents.read_tree(Path(folder), "solutions.csv")
    unread = noted(folder, solutions, rows)
    needs, findings = declared_needs(assembler, rows)
    return findings + unknown(unread) + problems(solutions, rows, needs)


def unknown(unread: Mapping[str, str]) -> List[str]:
    return [f"{cell}: whether it is an approach is not known, because {why}" for cell, why in unread.items()]


def noted(folder: Path, solutions: List[Any], rows: List[Any]) -> Dict[str, str]:
    """Mark in rows read from files which dependencies are approaches, as loading a registry does. Returns ``{dependency: why its library can't be asked}``."""
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.library_adoption.inheritance import note_approaches
    try:
        config = config_module.load(start=Path(folder).resolve())
    except config_module.ConfigError:   # a folder of specifications alone: a plain id and ``@esoi/`` are followed without one
        config = None
    return note_approaches(solutions, rows, config).unread


def sync_uses(assembler: Any, folder: Path) -> List[str]:
    """Write the ``uses_solution_ids`` column of ``implementations.csv`` in ``folder`` from the constructor parameters.
    Specifications beside the code are read and written where they live. A row whose arm cannot be loaded keeps its cell and is returned as a finding."""
    held = {each: read_csv(each / "implementations.csv") for each in intents.tree_folders(Path(folder))}
    every = [row for rows in held.values() for row in rows]
    unread = noted(folder, intents.read_tree(Path(folder), "solutions.csv"), every)
    needs, findings = declared_needs(assembler, every)
    findings += unknown(unread)
    for each, rows in held.items():
        for row in rows:
            if row["implementation_id"] in needs:
                row["uses_solution_ids"] = ";".join(sorted(needs[row["implementation_id"]] | set(ids(row.get(APPLIES, ""))) | {a for a in ids(row.get("uses_solution_ids", "")) if a in unread}))
        if (each / "implementations.csv").is_file():
            write_csv(each / "implementations.csv", read_header(each / "implementations.csv"), rows)
    return findings
