"""From one change to a kept structure fit rating (``esoi structure-fit``): the brief is filled from the specifications, the places the project states once and the project's own search, then the
prompt is printed for whoever answers it (no model is called), or their answer is read and kept."""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import asdict
from typing import List

from esoi.terminal_text import failure
from esoi.optimization.leaderboard import tier_one
from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface
from esoi.structure.intent_registry.tables import read_csv

FOUND = 5   # how many of the search's candidates the brief names


def places_of(config, given: str = "") -> str:
    """The places a change can go, read from the one file the project states them in: ``[consider] places = "file"`` or ``"file#Heading"`` (that section alone); when none is named, the
    parts the project lists (``components.csv``), else its package."""
    named = given or (getattr(config, "consider", {}) or {}).get("places", "")
    if not named:
        parts = config.structure / "components.csv"
        listed = [f"{row.get('path', '')}: {row.get('role', '')}" for row in (read_csv(parts) if parts.is_file() else []) if (row.get("role") or "").strip()]
        return "\n".join(listed) or (f"{config.package_dir}: the code of the project" if config.package_dir else "")
    name, _, heading = named.partition("#")
    path = config.root / name
    if not path.is_file():
        raise ValueError(f"the places file {name!r} does not exist")
    text = path.read_text(encoding="utf-8")
    if not heading:
        return text.strip()
    start = re.search(rf"^(#+)[ \t]+{re.escape(heading)}[ \t]*$", text, re.MULTILINE)
    if start is None:
        raise ValueError(f"{name} has no heading {heading!r}")
    after = text[start.end():]
    end = re.search(rf"^#{{1,{len(start.group(1))}}}[ \t]", after, re.MULTILINE)
    return (after[:end.start()] if end else after).strip()


def exists_of(config, text: str, *itself: str) -> str:
    """What the project's own search finds that does the same or part of it. Left out: ``itself`` (the solution served and, for an implementation, its own id and name) and every implementation of a
    solution named in ``itself``: those are alternatives its metric chooses between, so none is a second copy of another. Implementations of other solutions stay."""
    from esoi.understanding.find_applicable_solution import find_applicable
    from esoi.understanding.find_applicable_solution.lexical_finder import NO_CANDIDATE_BELOW, lexical_finder
    from esoi.understanding.spec_search import spec_index
    entries = [e for e in spec_index.build(config)["entries"] if e["id"] not in itself and e["id"].partition(":")[0] not in itself]
    try:
        finder = find_applicable.adopted()
    except find_applicable.FinderNotAdopted:
        finder = lexical_finder
    by_id = {e["id"]: e for e in entries}
    found: List[str] = [f"{c['id']}: {by_id[c['id']].get('title', '')}" for c in find_applicable.find(entries, text, count=FOUND, finder=finder)
                        if c["likelihood"] >= NO_CANDIDATE_BELOW and c["id"] in by_id]
    return "\n".join(found) or f"nothing found for: {text}"


def brief_for(config, loaded, implementation_id: str, change: str = "", next_priority: str = "", places: str = "") -> interface.Brief:
    row = tier_one.implementation_row(loaded, implementation_id)
    if row is None:
        raise ValueError(f"{implementation_id!r} is not an implementation of the specifications (an id is <solution id>:<name>)")
    solution = next((s for s in loaded.solutions + loaded.specifications if s.get("solution_id") == row.get("solution_id")), {})
    change = change or (row.get("description") or "").strip()
    scope = "; ".join(f"{label}: {solution[key].strip()}" for label, key in (("purpose", "purpose"), ("out of scope", "out_of_scope")) if (solution.get(key) or "").strip())
    next_priority = next_priority or (solution.get("milestones_sentence") or solution.get("milestones") or "").strip()
    return interface.Brief(change, places_of(config, places), scope, next_priority, exists_of(config, change, row.get("solution_id", ""), implementation_id, implementation_id.split(":", 1)[-1]) if change else "")


def brief_for_change(config, solution, change: str, places: str = "") -> interface.Brief:
    """The brief of a change that is no recorded implementation, such as code just written: ``solution`` is the specification it changes (a mapping of its fields, empty when no record names one)."""
    scope = "; ".join(f"{label}: {solution[key].strip()}" for label, key in (("purpose", "purpose"), ("out of scope", "out_of_scope")) if (solution.get(key) or "").strip())
    next_priority = (solution.get("milestones_sentence") or solution.get("milestones") or "").strip()
    return interface.Brief(change, places_of(config, places), scope, next_priority, exists_of(config, change, solution.get("solution_id", "")))


def run_cli(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import registry as registry_module
    try:
        loaded = registry_module.load(config)
        brief = brief_for(config, loaded, args.implementation, args.change, args.next_priority, args.places)
        if missing := brief.lacks():
            raise ValueError(f"the brief does not state: {', '.join(missing)} (--change, --next, --places or [consider] places in esoi.toml)")
        if args.answer is None:
            print(interface.prompt(brief))
            return 0
        found = interface.read(sys.stdin.read() if args.answer == "-" else args.answer)
        tier_one.record_structure(config, args.implementation, [(a.level, a.reason) for a in found.answers], asdict(brief), args.judge, args.by, args.evidence, loaded=loaded)
    except ValueError as error:
        print(failure(f"Could not judge the structure: {error}"), file=sys.stderr)
        return 2
    print(f"{args.implementation}: {'passes' if found.passed else 'does not pass'} structure fit" + (f" ({found.why})" if found.why else "") + "; kept")
    return 0
