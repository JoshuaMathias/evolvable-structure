"""Move each approach to staying changeable from ``specializes`` to where it is applied (``esoi migrate approaches``).

A solution that is built with an approach (``evolve-python-code``) is no narrower kind of it: its implementation applies it. Projects written before version 16 of the template name it as the parent.
For each such solution the approach is added to the dependencies (``uses_solution_ids``) of its selected implementation, or of every implementation under consideration while none is selected, and
taken out of ``specializes``. An implementation that is an intent has its dependencies in its ``intent.csv``. A solution with no implementation has nothing that applies the approach yet: then the
implementations of the solutions that specialize it carry it, since it held for them too, and the plan names what is left without. An approach of the project's
own that is a narrower kind of another reads the same in those projects, and only its owner can tell: ``--keep ID`` leaves it as it is, and what is built with it is moved like the rest. From
version 16 on nothing is left to move, because a parent then always is the general kind. Running it again changes nothing."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Sequence, Tuple

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.registry import Registry, load
from esoi.structure.intent_registry.rowedit import edit_row
from esoi.structure.intent_registry.specs import is_archived, is_baseline
from esoi.structure.intent_registry.sub_intents import solution_of
from esoi.structure.intent_registry.tables import SEP, ids, read_csv
from esoi.structure.library_adoption.inheritance import applies_as_parent, note_approaches


@dataclass
class Plan:
    """What moves: ``dependencies`` ``{(folder, file, key column, id): [approaches]}`` and ``parents`` ``{(folder, solution id): the cell that stays}``."""
    dependencies: Dict[Tuple[Path, str, str, str], List[str]] = field(default_factory=dict)
    parents: Dict[Tuple[Path, str], str] = field(default_factory=dict)
    carried: Dict[str, List[str]] = field(default_factory=dict)       # solution -> the implementations that now name what it applies
    without: Dict[str, List[str]] = field(default_factory=dict)       # solution with no implementation anywhere -> the approaches it named


def places(config: Any) -> Dict[str, List[Tuple[Path, str, str, str, Dict[str, str]]]]:
    """``{solution id: [(folder, file, key column, id in the file, the implementation as the registry names it)]}`` for every implementation, one that is an intent included."""
    out: Dict[str, List[Tuple[Path, str, str, str, Dict[str, str]]]] = {}
    for _, folder in intents.folders(config):
        for row in read_csv(Path(folder) / "implementations.csv"):
            out.setdefault(row.get("solution_id", ""), []).append((Path(folder), "implementations.csv", "implementation_id", row.get("implementation_id", ""), row))
    for intent in intents.discover(config):
        implements = "" if intent.is_top else solution_of(intent.row.get("implements", ""))
        if implements:
            out.setdefault(implements, []).append((intent.folder, "intent.csv", "intent_id", intent.intent_id, {**intent.row, "implementation_id": f"{implements}:{intent.intent_id}"}))
    return out


def plan(config: Any, registry: Registry, keep: Sequence[str] = ()) -> Plan:
    from esoi.runtime.implementation_selection.select import default_name
    if keep:
        note_approaches(registry.every_solution(), registry.implementations, config, keep)
    found, held = Plan(), places(config)
    rows = {r.get("solution_id", ""): r for r in registry.every_solution()}
    below: Dict[str, List[str]] = {}
    for sid, row in rows.items():
        for parent in ids(row.get("specializes", "")):
            below.setdefault(parent, []).append(sid)

    def carriers(sid: str) -> List[Tuple[Path, str, str, str, Dict[str, str]]]:
        mine = [p for p in held.get(sid, []) if not is_archived(p[4]) and not is_baseline(p[4])]
        chosen = default_name(rows.get(sid, {}), registry.implementations)
        return [p for p in mine if p[4]["implementation_id"].partition(":")[2].lower() == chosen] or mine

    def reached(sid: str, seen: Tuple[str, ...] = ()) -> List[Tuple[Path, str, str, str, Dict[str, str]]]:
        return carriers(sid) or [p for one in below.get(sid, []) if one not in seen for p in reached(one, (*seen, sid))]

    for _, folder in intents.folders(config):
        for row in read_csv(Path(folder) / "solutions.csv"):
            sid, moved = row.get("solution_id", ""), applies_as_parent(rows.get(row.get("solution_id", ""), row))
            if not moved:
                continue
            found.parents[(Path(folder), sid)] = SEP.join(one for one in ids(row["specializes"]) if one not in moved)
            to = reached(sid)
            for place in to:
                listed = found.dependencies.setdefault(place[:4], ids(place[4].get("uses_solution_ids", "")))
                listed += [one for one in moved if one not in listed]
            found.carried[sid] = [p[4]["implementation_id"] for p in to]
            if not to:
                found.without[sid] = moved
    return found


def carry_out(found: Plan) -> None:
    for (folder, name, key, ident), cell in found.dependencies.items():
        edit_row(folder, name, key, ident, {"uses_solution_ids": SEP.join(cell)})
    for (folder, sid), cell in found.parents.items():
        edit_row(folder, "solutions.csv", "solution_id", sid, {"specializes": cell})


def run_cli(config: Any, apply: bool, say: Callable[[str], None] = print, keep: Sequence[str] = ()) -> int:
    registry = load(config)
    unknown = [one for one in keep if one not in {r.get("solution_id", "") for r in registry.every_solution()}]
    if unknown:
        say(failure(f"No solution {', '.join(unknown)} here to keep"))
        return 2
    found = plan(config, registry, keep)
    if not found.parents:
        say("No solution names an approach it applies as the one it specializes")
        return 0
    for (_, sid), left in found.parents.items():
        where = ", ".join(found.carried[sid])
        say(f"{sid}: {'applied by ' + where if where else 'no implementation applies ' + ', '.join(found.without[sid]) + ' yet; name it in the dependencies of the first one'}"
            + (f"; still specializes {left}" if left else ""))
    if apply:
        carry_out(found)
    say(f"{amount(len(found.parents), 'solution')} {'changed' if apply else 'would change'}, {amount(len(found.dependencies), 'implementation')} "
        f"{'name' if apply else 'would name'} the approach they apply" + ("" if apply else " (dry run; `--keep ID` leaves one that is itself an approach, a narrower kind of the one it names)"))
    return 0
