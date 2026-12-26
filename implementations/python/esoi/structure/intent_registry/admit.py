"""``esoi admit``: take a newly found technology into the structure, or record a justified change to the structure.

Two moves, both written to the specifications and never to the code:

* ``esoi admit <solution> <name> --why TEXT [--uses <solution>]... [--artifact REFERENCE]`` registers the technology as an
  implementation of a solution that already exists. An alternative that is something people do stays in words, and
  ``esoi attest <solution> <name> --result RESULT`` notes how a try of it went. With no code yet it is a rival with no arm: the row has no artifacts,
  nothing runs, and the leaderboard lists it as not measured so the gap stays visible. When its code is declared
  (``@implementation``), ``esoi specs sync`` adds the code to its artifacts and the row becomes an arm. ``--uses`` names the solutions a
  composite arm is built over (a reranker as a stage of a search arm).
* ``esoi admit <solution> --changed WHAT --why TEXT`` records a change to the specification itself (an interface widened, two
  solutions merged, one split, the hierarchy reorganized) as a dated line in the solution's ``knowledge``, so the reason outlives the
  commit that made the change.

The decision steps and three worked examples are in docs/how-to/admit-a-technology-that-does-not-fit.md.
"""
from __future__ import annotations

import datetime
import re
from pathlib import Path
from typing import List, Optional, Sequence

from esoi.terminal_text import failure, quoted
from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import TEMPLATE_DATA, load_template
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.rowedit import add_row, edit_row
from esoi.structure.intent_registry.tables import id_of, ids, write_csv


def slug(text: str) -> str:
    return id_of(text)


def alternative_key(registry: Registry, solution_id: str, name: str) -> str:
    """The key of the solution's recorded alternative that ``name`` says, by its id (``find-buyers:tuesday-market``), its key or its words (``Tuesday market``), or ``""``."""
    wanted = slug(name.strip().removeprefix(f"{solution_id}:"))
    for row in registry.implementations:
        key = (row.get("implementation_id") or "").split(":", 1)[-1]
        if wanted and row.get("solution_id") == solution_id and wanted in (slug(key), slug(row.get("name") or "")):
            return key
    return ""


def way_named(registry: Registry, solution_id: str, name: str) -> str:
    """``alternative_key`` for every command that somebody names an alternative to: one that isn't there is a ``ValueError`` that says what is, and nothing is made of it."""
    row = next((r for r in registry.every_solution() if r.get("solution_id") == solution_id), None)
    if row is None:
        raise ValueError(f"{solution_id!r} is not a solution here; the solutions are: {', '.join(r['solution_id'] for r in registry.every_solution()[:12]) or 'none yet'}")
    held = [(r.get("implementation_id") or "").split(":", 1)[-1] for r in registry.implementations if r.get("solution_id") == solution_id] or ids(row.get("implementations", ""))
    if found := alternative_key(registry, solution_id, name) or (name if name in held else ""):
        return found
    raise ValueError(f"{name!r} is not an alternative of {solution_id} (there: {', '.join(held) or 'none'}). Name one of them, or, where it is another one, add it first: "
                     f"`esoi new implementation {solution_id} {quoted(name)} --apply`, then give the same command again")


def solution_folder(config: Config, registry: Registry, solution_id: str) -> Path:
    if solution_id not in {r.get("solution_id", "") for r in registry.every_solution()}:
        raise ValueError(f"no solution {solution_id!r} in the specifications; a technology that fits no solution needs a new one "
                         f"(`esoi new solution <id>`), recorded with `esoi admit <id> --changed ... --why ...`")
    return declarations.holder(config, config.structure, "solutions.csv", "solution_id", solution_id)


def checked_request(registry: Registry, name: str, why: str, uses: Sequence[str]) -> str:
    """The slug of the technology, after checking the reason is given, the name is not empty and the used solutions exist."""
    if not why.strip():
        raise ValueError("--why is required: the description of a new alternative says what it is and why it is worth measuring")
    key = slug(name)
    if not key:
        raise ValueError("name the technology")
    known = {r.get("solution_id", "") for r in registry.every_solution()}
    missing = [u for u in uses if u not in known]
    if missing:
        raise ValueError(f"the solutions it would use do not exist: {', '.join(missing)}")
    return key


def admit(config: Config, registry: Registry, solution_id: str, name: str, why: str, uses: Sequence[str] = (),
          artifact: str = "") -> List[str]:
    """Add the implementation row ``<solution_id>:<slug of name>`` and list it in the solution's ``implementations``. Returns the
    changes, one line each. Raises ``ValueError`` when the solution is unknown, the technology is already there, the reason is empty,
    or a used solution does not exist."""
    key = checked_request(registry, name, why, uses)
    folder = solution_folder(config, registry, solution_id)
    impl_id = f"{solution_id}:{key}"
    if impl_id in {r.get("implementation_id", "") for r in registry.implementations}:
        raise ValueError(f"{impl_id} is already recorded")
    impl_folder = folder
    template = load_template(TEMPLATE_DATA)
    columns, held = declarations.table_rows(impl_folder, "implementations.csv", "implementation_id", template, "implementation")
    write_csv(impl_folder / "implementations.csv", columns, held)
    add_row(impl_folder, "implementations.csv", columns, declarations.blank(
        columns, implementation_id=impl_id, solution_id=solution_id, artifacts=artifact, name=name.strip(),
        description=why.strip(), uses_solution_ids=";".join(uses)))
    done = [f"implementations.csv: add {impl_id}" + ("" if artifact else " (no result yet)")]
    _, sol_rows = declarations.table_rows(folder, "solutions.csv", "solution_id", template, "solution")
    row = next(r for r in sol_rows if r.get("solution_id") == solution_id)
    if "implementations" in row and key not in ids(row["implementations"]):
        edit_row(folder, "solutions.csv", "solution_id", solution_id, {"implementations": ";".join(ids(row["implementations"]) + [key])})
        done.append(f"solutions.csv: list {key} in the implementations of {solution_id}")
    return done


def record_change(config: Config, registry: Registry, solution_id: str, what: str, why: str,
                  today: Optional[datetime.date] = None) -> List[str]:
    """Append ``<date>: <what>. Because <why>`` to the solution's ``knowledge``: the justification of a change to the specification."""
    if not what.strip() or not why.strip():
        raise ValueError("a change to the specification is recorded with what changed (--changed) and why (--why)")
    folder = solution_folder(config, registry, solution_id)
    _, rows = declarations.table_rows(folder, "solutions.csv", "solution_id", load_template(TEMPLATE_DATA), "solution")
    row = next(r for r in rows if r.get("solution_id") == solution_id)
    if "knowledge" not in row:
        raise ValueError("this solutions.csv has no `knowledge` column")
    line = f"{(today or datetime.date.today()).isoformat()}: {what.strip().rstrip('.')}. Because {why.strip().rstrip('.')}."
    edit_row(folder, "solutions.csv", "solution_id", solution_id,
             {"knowledge": (row["knowledge"].rstrip() + "\n" if row["knowledge"].strip() else "") + line})
    return [f"solutions.csv: record the change in the knowledge of {solution_id}"]


def run_cli(config: Config, registry: Registry, solution_id: str, name: str, why: Optional[str], uses: Sequence[str], artifact: str,
            changed: str, say=print) -> int:
    try:
        if changed:
            done = record_change(config, registry, solution_id, changed, why or "")
        else:
            done = admit(config, registry, solution_id, name, name if why is None else why, uses, artifact)   # the words that name it are enough to start
    except ValueError as exc:
        say(failure(f"{exc}"))
        return 2
    for line in done:
        say(line)
    if not changed:
        say(f"Next: try it, and note how it went: `esoi attest {solution_id} {slug(name)} --result RESULT --reason \"WHAT HAPPENED\"`. If it is code, declare it with "
            "`@implementation`, then `esoi specs sync`, `esoi run`, `esoi leaderboard`")
    return 0
