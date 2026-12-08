"""A sub-intent is the implementation of its parent's solution: its ``implements`` cell names that solution, and the
implementation's Description, Advantages and Disadvantages are stored once, on the intent's own record.

``implementation_rows`` derives, for every sub-intent that implements a solution by id, the implementation record the rest of the
library reads (selection, the leaderboard, the network, dependency checks, the generated pages): id ``<solution_id>:<intent_id>``,
the intent's name, description, advantages and disadvantages, the intent's optional ``filepath`` (the code that runs it), and the
solutions of the intent as ``uses_solution_ids``. Nothing is written for it.

The older form (``implements`` names an implementation record of the parent, and that record names the intent in ``sub_intent``)
is still read. ``fold_tree`` migrates it: it moves the record's fields onto the intent, points ``implements`` at the solution
and removes the record (``esoi fields sub-intents [--apply]``).
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from esoi.structure.intent_registry.tables import SEP, read_csv, read_header, write_csv

Row = Dict[str, str]
CARRIED = ("description", "advantages", "disadvantages")


def solution_of(implements: str) -> str:
    """The parent solution id an ``implements`` cell names directly, or empty for an implementation reference or a cross-project one."""
    text = (implements or "").strip()
    return text if text and ":" not in text and not text.startswith("@") else ""


def implementation_rows(found: list, solutions: List[Row]) -> List[Row]:
    """The implementation records derived from ``found`` (the discovered intents) whose ``implements`` is a solution id."""
    mine: Dict[str, List[str]] = {}
    for solution in solutions:
        mine.setdefault(solution.get("intent_id", ""), []).append(solution.get("solution_id", ""))
    out: List[Row] = []
    for intent in found:
        solution_id = solution_of(intent.row.get("implements", "")) if not intent.is_top else ""
        if not solution_id:
            continue
        row = {"implementation_id": f"{solution_id}:{intent.intent_id}", "solution_id": solution_id,
               "intent_id": intent.parent,
               "filepath": intent.row.get("filepath", ""), "name": intent.row.get("name", ""), "sub_intent": intent.intent_id,
               "uses_solution_ids": SEP.join(mine.get(intent.intent_id, []))}
        row.update({key: intent.row.get(key, "") for key in CARRIED})
        out.append(row)
    return out


def fold_tree(config, apply: bool = True) -> List[str]:
    """Migrate every sub-intent that implements an implementation record of its parent: the record's description, advantages,
    disadvantages and filepath move to the intent, ``implements`` names the solution, the record is removed, and the solution's
    ``implementations`` and ``selected`` cells name the intent where they named the record's arm. Returns one line per change."""
    from esoi.structure.intent_registry import intents
    found = intents.discover(config)
    folders = [folder for _, folder in intents.folders(config)]
    out: List[str] = []
    for intent in found:
        reference = (intent.row.get("implements") or "").strip()
        if intent.is_top or ":" not in reference or reference.startswith("@"):
            continue
        solution_id, _, arm = reference.partition(":")
        holder = next((f for f in folders if any(r.get("implementation_id") == reference for r in read_csv(f / "implementations.csv"))), None)
        if holder is None:
            out.append(f"{intent.intent_id}: implements {reference!r}, which is not an implementation record; left as it is")
            continue
        rows = read_csv(holder / "implementations.csv")
        record = next(r for r in rows if r.get("implementation_id") == reference)
        path = intent.folder / "intent.csv"
        header = read_header(path)
        for key in (*CARRIED, "filepath"):
            if key not in header and (key in CARRIED or record.get(key, "").strip()):
                header.insert(header.index("opportunities") + 1 if "opportunities" in header else len(header), key)
        row = read_csv(path)[0]
        for key in (*CARRIED, "filepath"):
            if key in header:
                row[key] = record.get(key, "") if not row.get(key, "").strip() else row[key]
        row["implements"] = solution_id
        out.append(f"{path}: implements {reference} becomes {solution_id}; {holder / 'implementations.csv'} loses {reference}")
        if apply:
            write_csv(path, header, [row])
            write_csv(holder / "implementations.csv", read_header(holder / "implementations.csv"), [r for r in rows if r is not record])
            for folder in folders:
                out += rename_arm(folder / "solutions.csv", solution_id, arm, intent.intent_id)
    return out


def rename_arm(path: Path, solution_id: str, arm: str, name: str) -> List[str]:
    """Name ``name`` where a solution's ``implementations`` or ``selected`` cell named ``arm``; one line when the file changed."""
    if not path.is_file():
        return []
    rows, changed = read_csv(path), False
    for row in rows:
        if row.get("solution_id") != solution_id:
            continue
        for key in ("implementations", "selected"):
            cell = row.get(key, "")
            parts = [name if p.strip() == arm else p for p in cell.split(SEP)] if cell else []
            if parts and SEP.join(parts) != cell:
                row[key], changed = SEP.join(parts), True
    if changed:
        write_csv(path, read_header(path), rows)
    return [f"{path}: {solution_id} names {name} where it named {arm}"] if changed else []
