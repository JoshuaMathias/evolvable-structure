"""The interface of Ground problems in context: a Protocol declared with ``@solution``, and the arm that reads the signals. Importing this module runs nothing."""
from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Any, Dict, Optional, Protocol, runtime_checkable

from esoi.terminal_text import failure
from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.understanding.problem_context.grounding import Gathered, ground_problem, ground_set, lines, rank, read_gathered
from esoi.understanding.problem_context.signals import Signal, parse, render

__all__ = ["Gathered", "ProblemContext", "Signal", "ground_problem", "ground_set", "grounded", "lines", "parse", "rank", "read_gathered", "render", "run_cli"]


@solution("ground-problems-in-context", kind="evaluate", entry="ground", example=".")
@runtime_checkable
class ProblemContext(Protocol):
    """How the set of problems of each intent stands against the real signals gathered for it: what each rests on, their order, and the signals no problem explains."""

    def ground(self, project: str) -> Dict[str, Any]: ...


def grounded(config, intent_id: str = "", signals_file: Optional[str] = None, today: Optional[date] = None) -> Dict[str, Dict[str, Any]]:
    """``{intent id: report}`` for every intent with problems, or the one named. Gathered signals belong to one intent, so they need its name when there are several."""
    from esoi.structure.intent_registry import intents
    from esoi.structure.intent_registry.tables import read_csv
    problems: Dict[str, list] = {}
    for owner, folder in intents.folders(config):
        if not intent_id or owner == intent_id:
            problems.setdefault(owner, []).extend(read_csv(folder / "problems.csv"))
    background = {i.intent_id: i.row.get("background", "") for i in intents.discover(config)}
    if intent_id and intent_id not in problems:
        raise ValueError(f"no intent {intent_id!r}; the intents are: {', '.join(sorted(background))}")
    problems = {owner: rows for owner, rows in problems.items() if rows or intent_id}
    if signals_file and len(problems) != 1:
        raise ValueError("name the intent the gathered signals are for: esoi problem-context INTENT_ID --signals FILE")
    gathered = read_gathered(Path(signals_file)) if signals_file else []
    limit = int((config.rules.get("S74") or {}).get("stale_after_days", 0)) or None
    options = {"stale_after_days": limit} if limit else {}
    return {owner: ground_set(rows, gathered, today=today, background=background.get(owner, ""), **options) for owner, rows in problems.items()}


@implementation("ground-problems-in-context", "read-recorded-signals")
class RecordedSignals:
    """Reads the ``context`` of every problem where it is recorded; counts separate occasions and never asks a model."""

    def ground(self, project: str) -> Dict[str, Any]:
        from esoi.structure.intent_registry.registry import load_project
        config, _ = load_project(project)
        return {"intents": grounded(config)}


def run_cli(config, args) -> int:
    """``esoi problem-context``."""
    import json
    import sys
    try:
        found = grounded(config, args.intent or "", args.signals or None)
    except (ValueError, OSError) as error:
        print(failure(f"{error}"), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(found, indent=1))
        return 0
    for owner, report in found.items():
        print("\n".join(lines(owner, report)))
    print("Next: gather what happened before deciding the set (principles/problem_context.md of the skill); a problem foreseen and not yet seen keeps its context empty")
    return 0
