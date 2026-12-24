"""The roots page: what a root is, how it is determined, and for each type of specification the creating and the applying root.

A root is a property, never part of a solution's name or id. The root of a type is the solution that every instance of that type is
created or applied through. A type can have a creating root, used to build the initial structure, and an applying root, used as the
system runs; a root is the first of its type (the first specification, the first metric).

What differs between projects is data, not prose: ``roots.csv`` in the structure folder holds one row per type, in order of first
dependencies, with the rule that makes a solution that type's root and the id of the creating and of the applying root. This module
reads that file and the specifications, and writes ``ROOTS.md`` beside it (``esoi check --write-docs``; rule S8 reports it out of date).
A type with no root, a root that is no solution, or more than one solution in one role is shown on the page as a gap to fix. A project with
no ``roots.csv`` has no page.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.tables import ids, read_csv
from esoi.structure.library_adoption import inheritance

FILE = "ROOTS.md"
DATA = "roots.csv"
ROLES = (("creating", "Creating root"), ("applying", "Applying root"))
HEADER = ("This page is generated from `{data}` and the specifications by `esoi check --write-docs`. Edit `{data}` and the specifications, "
          "not this page.")
WHAT = ("A root is the first of a type: the first specification, the first metric, the first philosophy, the one every later instance of that type builds from (the author, 2026-12-18: root is the first of it). Root applies both to what builds the initial structure and to what is used as the system runs, so a type can have a creating root and an applying root. Every root is a solution specification. Root is a property shown here, never part of a solution's name or id.")
HOW = ("From dependencies. Each type below says what makes a solution its root. The page names the solution that meets it, for creating and for "
       "applying, and shows each one's purpose beside it. Where no solution or more than one qualifies, the page says so, and that is a gap to fix.")


def rows_of(config: Config) -> List[Dict[str, str]]:
    """The rows of the roots file, in order (none when the project has no file)."""
    path = config.structure / DATA
    return read_csv(path) if path.is_file() else []


def gap(role: str, why: str) -> str:
    return f"- **{role}**: gap, {why}."


def role_lines(role: str, cell: str, solutions: Dict[str, Dict[str, str]], target: Callable[[str], str]) -> Tuple[List[str], List[str]]:
    """The page lines for one role of one type, and the gap (if any) as a short phrase."""
    listed = ids(cell)
    if not listed:
        return [gap(role, "no solution qualifies yet")], ["none yet"]
    if len(listed) > 1:
        return [gap(role, f"more than one solution qualifies ({', '.join(f'`{i}`' for i in listed)}), and one must be the root")], ["more than one"]
    sid = listed[0]
    row = solutions.get(sid)
    if row is None:
        return [gap(role, f"`{sid}` is no solution of this project")], ["not a solution"]
    link = target(sid)
    name = " ".join(row.get("name", "").split()) or sid
    shown = f"[{name}]({link})" if link else name
    purpose = inheritance.with_source(row, " ".join(row.get("purpose", "").split()), "purpose")
    return [f"- **{role}**: {shown} (`{sid}`)" + (f": {purpose}" if purpose else "")], []


def render(config: Config, registry: Registry) -> Optional[str]:
    """The text of the roots page, or None when the project keeps no roots file."""
    types = rows_of(config)
    if not types:
        return None
    from esoi.understanding.specification_correction import spec_page
    index = spec_page.Index(config, spec_page.collect(config))
    solutions = {r.get("solution_id", ""): r for r in registry.every_solution()}

    def target(sid: str) -> str:
        found = index.where.get(sid)
        return f"{os.path.relpath(found[0] / spec_page.PAGE, config.structure).replace(os.sep, '/')}#{found[1]}" if found else ""

    lines = ["# Roots", "", HEADER.format(data=f"{config.structure_dir}/{DATA}"), "", "## What a root is", "", WHAT, "", "## How it is determined", "", HOW, "",
             "## Types, in order of first dependencies", "",
             "Each type applies the one before it, and every one is measured.", ""]
    gaps: List[str] = []
    for n, row in enumerate(types, 1):
        name = (row.get("name") or row.get("type", "")).strip()
        applies = (row.get("applies") or "").strip()
        lines += [f"### {n}. {name}", "", f"Applies: {applies}." if applies else "Applies: nothing before it.",
                  f"What makes a solution its root: {(row.get('rule') or '').strip()}.".replace("..", "."), ""]
        for key, role in ROLES:
            found, missing = role_lines(role, row.get(key, ""), solutions, target)
            lines += found
            gaps += [f"{name}, {role.lower()}: {why}" for why in missing]
        note = (row.get("note") or "").strip()
        lines += ([f"- {note}"] if note else []) + [""]
    lines += ["## Gaps", ""] + ([f"- {g}" for g in gaps] if gaps else ["None: every type has one creating and one applying root."]) + [""]
    return "\n".join(lines)


def page(config: Config, registry: Registry) -> Optional[Tuple[Path, str]]:
    """The path and text of the roots page, or None when the project keeps no roots file."""
    text = render(config, registry)
    return None if text is None else (config.structure / FILE, text)


def stale(config: Config, registry: Registry) -> List[Path]:
    """The roots page when it is missing or differs from what the specifications generate (empty when the project keeps no roots file)."""
    made = page(config, registry)
    return [made[0]] if made and (not made[0].exists() or made[0].read_text(encoding="utf-8") != made[1]) else []


def write(config: Config, registry: Registry, say: Callable[[str], None] = print) -> None:
    made = page(config, registry)
    if made and (not made[0].exists() or made[0].read_text(encoding="utf-8") != made[1]):
        made[0].write_text(made[1], encoding="utf-8")
        say(f"wrote {made[0].relative_to(config.root)}")
