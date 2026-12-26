"""What a person at a terminal reads after they wrote something down in a project without code: what was written, in their own words, and the one next command.

An AI agent, a pipe and a project with code get the full lines with files and ids, which each command prints itself. Nothing is written or decided here."""
from __future__ import annotations

from pathlib import Path
from typing import Any, List

from esoi.structure.library_adoption import screen


def reads(config: Any) -> bool:
    """Whether a person reads this, about something that no program does."""
    return screen.styled() and not config.has_code


def new_folder(folder: Path) -> bool:
    """Whether a person has just started in a folder that holds nothing else, so that neither code nor AI sessions are there to speak of."""
    return screen.styled() and not any(not p.name.startswith(".") and p.name not in ("esoi", "esoi.toml") for p in folder.iterdir())


def ways_of(loaded: Any, solution_id: str) -> List[str]:
    return [i["implementation_id"].partition(":")[2] for i in loaded.implementations if i.get("solution_id") == solution_id and not (i.get("archived") or "").strip()]


def what_next(config: Any, solution_id: str) -> List[str]:
    """What is still missing before a solution can be tried, one thing at a time: a way, a second one, how they will tell; then `esoi next`."""
    from esoi.structure.intent_registry import registry
    loaded = registry.load(config)
    ways = ways_of(loaded, solution_id)
    if len(ways) < 2:
        return [f"Next, {'a second way, to compare it with' if ways else 'a way to do it'}:", f'  esoi new implementation {solution_id} "HOW YOU COULD DO IT" --apply']
    if not any((r.get("metric_ids") or "").strip() for r in loaded.every_solution() if r.get("solution_id") == solution_id):
        return ["Next, how you will tell that it works:", f'  esoi new metric {solution_id} "WHAT TELLS YOU THAT IT WORKS" --apply']
    return ["Next, what to do now:", "  esoi next"]


def wrote(config: Any, what: str, text: str, solution_id: str) -> List[str]:
    return [f"Wrote {what}: {text}", *what_next(config, solution_id)]


def chosen(solution_id: str, title: str, why: str, known: str = "") -> List[str]:
    """A choice as it was written down, and how to take it back."""
    return [f"Wrote your choice: {title}. Why: {why.strip()}", *([f"Chosen although it is known: {known}"] if known else []), "Later results don't change it. To take it back:", f'  esoi override {solution_id} --lift --why "YOUR REASON" --apply']
