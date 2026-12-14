"""A sub-intent is an implementation by type: an intent whose ``implements`` cell names a solution of its parent intent.

It therefore carries every field of the Implementation template on its own intent specification, stored once (``name`` is the intent's own
name; ``description``, ``advantages``, ``disadvantages`` and any field the template adds later are columns of ``intent.csv``; the
where it exists is ``artifacts``, its dependencies on solutions of other intents are ``uses_solution_ids``). Nothing is listed
for it in SKILL.md: the hierarchy rule (a sub-intent arises as an implementation of a solution in the parent intent) is enough, and
the Implementation template's own required and optional marks apply, to sub-intents only.

``implementation_rows`` derives, for every such sub-intent, the implementation specification the rest of the library reads (selection, the
leaderboard, the network, dependency checks, the generated pages): id ``<solution_id>:<intent_id>``, those fields, and
``uses_solution_ids`` made of its own declared dependencies and the solutions of the intent. Nothing is written for it;
``derived_implementations`` is the one entry point a program uses to read them.

The older form (``implements`` names an implementation specification of the parent, and that specification names the intent in ``sub_intent``)
is still read. ``fold_tree`` migrates it: it moves the specification's fields onto the intent, points ``implements`` at the solution and
removes the specification (``esoi fields sub-intents [--apply]``).
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.tables import SEP, read_csv, read_header, write_csv

Row = Dict[str, str]
SHARED = ("name",)                      # the intent's own name is the implementation's name
CARRIED_ELSEWHERE = ("dependencies",)   # the template's dependencies are the ``uses_solution_ids`` column
EXTRA = ("uses_solution_ids",)   # technical columns an implementation carries beside the template fields


def field_keys(template: Dict[str, List[Row]]) -> List[str]:
    """The columns a sub-intent carries because it is an implementation: every Implementation template field except the shared name and
    the dependencies (carried as ``uses_solution_ids``), then ``uses_solution_ids``."""
    keys = [r["field_key"] for r in template.get("implementation", []) if r["group"] in ("specify", "interface")
            and r["field_key"] not in SHARED + CARRIED_ELSEWHERE]
    return keys + [k for k in EXTRA if k not in keys]


def required_keys(template: Dict[str, List[Row]]) -> List[str]:
    """The fields of ``field_keys`` the Implementation template marks required."""
    return [r["field_key"] for r in template.get("implementation", []) if r["group"] == "specify" and r["required"] == "yes"
            and r["field_key"] not in SHARED + CARRIED_ELSEWHERE]


def solution_of(implements: str) -> str:
    """The parent solution id an ``implements`` cell names directly, or empty for an implementation reference or a cross-project one."""
    text = (implements or "").strip()
    return text if text and ":" not in text and not text.startswith("@") else ""


def implementation_rows(found: list, solutions: List[Row], template: Dict[str, List[Row]]) -> List[Row]:
    """The implementation specifications derived from ``found`` (the discovered intents) whose ``implements`` is a solution id."""
    keys = field_keys(template)
    mine: Dict[str, List[str]] = {}
    for solution in solutions:
        mine.setdefault(solution.get("intent_id", ""), []).append(solution.get("solution_id", ""))
    out: List[Row] = []
    for intent in found:
        solution_id = solution_of(intent.row.get("implements", "")) if not intent.is_top else ""
        if not solution_id:
            continue
        own = mine.get(intent.intent_id, [])
        declared = [x for x in intent.row.get("uses_solution_ids", "").split(SEP) if x.strip()]
        row = {"implementation_id": f"{solution_id}:{intent.intent_id}", "solution_id": solution_id, "intent_id": intent.parent,
               "name": intent.row.get("name", ""), "sub_intent": intent.intent_id}
        row.update({key: intent.row.get(key, "") for key in keys})
        row["filepath"] = artifacts.code_reference(row.get("artifacts", ""))   # the read-only view the readers that pair on one code reference use
        row["uses_solution_ids"] = SEP.join(dict.fromkeys(declared + own))
        out.append(row)
    return out


def derived_implementations(config) -> List[Row]:
    """The implementation specifications of ``config``'s repository that sub-intents are, derived and not stored (the one entry point for a
    program that must read the implementations of a repository beside its stored rows)."""
    from esoi.structure.intent_registry import intents
    from esoi.structure.intent_registry.template_sync.template import load_for
    return implementation_rows(intents.discover(config), intents.read_rows(config, "solutions.csv"), load_for(config))


def fold_tree(config, apply: bool = True) -> List[str]:
    """Migrate every sub-intent that implements an implementation specification of its parent: the specification's description, advantages,
    disadvantages and filepath move to the intent, ``implements`` names the solution, the specification is removed, and the solution's
    ``implementations`` and ``selected`` cells name the intent where they named the specification's arm. Returns one line per change."""
    from esoi.structure.intent_registry import intents
    found = intents.discover(config)
    folders = [folder for _, folder in intents.folders(config)]
    out: List[str] = []
    for intent in found:
        reference = (intent.row.get("implements") or "").strip()
        if not intent.is_top and solution_of(reference):
            out += remove_leftovers(config, intent, folders, apply)
        if intent.is_top or ":" not in reference or reference.startswith("@"):
            continue
        solution_id, _, arm = reference.partition(":")
        holder = next((f for f in folders if any(r.get("implementation_id") == reference for r in read_csv(f / "implementations.csv"))), None)
        if holder is None:
            out.append(f"{intent.intent_id}: implements {reference!r}, which is not an implementation specification; left as it is")
            continue
        rows = read_csv(holder / "implementations.csv")
        original = next(r for r in rows if r.get("implementation_id") == reference)
        spec = original
        path = intent.folder / "intent.csv"
        header = read_header(path)
        from esoi.structure.intent_registry.template_sync.template import load_for
        own = [r.get("solution_id", "") for r in intents.read_rows(config, "solutions.csv") if r.get("intent_id") == intent.intent_id]
        spec = dict(spec, uses_solution_ids=SEP.join(x for x in spec.get("uses_solution_ids", "").split(SEP) if x and x not in own))
        for key in field_keys(load_for(config)):
            if key not in header and spec.get(key, "").strip():
                header.insert(header.index("opportunities") + 1 if "opportunities" in header else len(header), key)
        row = read_csv(path)[0]
        for key in field_keys(load_for(config)):
            if key in header and not row.get(key, "").strip():
                row[key] = spec.get(key, "")
        row["implements"] = solution_id
        out.append(f"{path}: implements {reference} becomes {solution_id}; {holder / 'implementations.csv'} loses {reference}")
        if apply:
            write_csv(path, header, [row])
            write_csv(holder / "implementations.csv", read_header(holder / "implementations.csv"), [r for r in rows if r is not original])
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


def remove_leftovers(config, intent, folders: List[Path], apply: bool) -> List[str]:
    """Remove the implementation specification a sub-intent that already implements its solution directly is still named by (a migration that
    stopped half way), and rename its arm in the solution's cells."""
    from esoi.structure.intent_registry import intents
    out: List[str] = []
    solution_id = solution_of(intent.row.get("implements", ""))
    for folder in folders:
        path = folder / "implementations.csv"
        rows = read_csv(path)
        stale = [r for r in rows if r.get("sub_intent", "").strip() == intent.intent_id and r.get("solution_id") == solution_id]
        for spec in stale:
            out.append(f"{path}: loses {spec.get('implementation_id', '')}, which {intent.intent_id} now is")
            if apply:
                write_csv(path, read_header(path), [r for r in rows if r is not spec])
                rows = [r for r in rows if r is not spec]
                for each in folders:
                    out += rename_arm(each / "solutions.csv", solution_id, spec.get("implementation_id", "").partition(":")[2], intent.intent_id)
    return out


def read_implementations(folder: Path) -> List[Row]:
    """Every implementation of the specifications tree at ``folder`` (a repository's structure folder): the stored rows and the ones its
    sub-intents are (see ``derived_implementations``), for a program handed a specification folder instead of a Config."""
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry import intents
    folder = Path(folder).resolve()
    stored = intents.read_tree(folder, "implementations.csv")
    for candidate in (folder, folder.parent):
        if (candidate / config_module.CONFIG_NAME).is_file():
            cfg = config_module.load(candidate / config_module.CONFIG_NAME)
            if cfg.structure.resolve() == folder or candidate == folder:
                return stored + derived_implementations(cfg)
    return stored
