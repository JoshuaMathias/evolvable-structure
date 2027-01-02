"""One line that every command about selection prints the same way: the implementation selected for a solution and which layer decided it.

``esoi select``, ``esoi leaderboard`` and ``esoi cascade`` each look at selection from a different side (the code's layers, the results log, the cascade's stages), so each prints this line
and a reader sees one answer: the selected implementation, the specifications' own ``selected`` value, and the layer of the selection cascade that decides what the code runs."""
from __future__ import annotations

from typing import Any, Dict, Optional


def line(config, solution_id: str, loaded: Optional[Any] = None) -> str:
    """The one line every command prints for a solution's selection, from ``selected_implementation``; empty when the solution is not known here."""
    from esoi.optimization.leaderboard.selected_implementation import describe, selected_implementation
    found = selected_implementation(config, solution_id, loaded)
    return describe(found, solution_id) if found else ""


def proposals(config, loaded: Optional[Any] = None, solution_id: str = "") -> Dict[str, Any]:
    """What ``esoi select --promote`` would say of each solution (or only of ``solution_id``): the one answer to which way to use and whether it may be adopted, for every command and page."""
    from esoi.optimization.promote_the_winner.interface import propose
    from esoi.structure.intent_registry import registry
    return {p.solution_id: p for p in propose(config, loaded or registry.load(config), explain=True, solution=solution_id)}


def preference(p) -> str:
    """A proposal in one line: which way, with the command that takes it or why it is not taken. Blank when nothing speaks against the one in use."""
    if p.shown and p.decide and p.winner:   # noted by hand, and the numbers can't choose: nothing is preferred until a person decides
        return f"{p.winner} is proposed, not selected: {p.reason}; a person decides: `{p.decide}`"
    if p.failing:
        return p.reason
    if not p.winner or p.winner == p.current:
        return ""
    if p.status not in ("promote", "propose"):
        return f"{p.winner} is ahead, and is not promoted: {p.reason}"
    return f"the metric prefers {p.winner}{p.level}{', by a lead that may be chance' if p.unsure else ''}: " + (f"{p.reason}; a person decides: `{p.decide}`" if p.decide else f"`esoi select --promote {p.solution_id}{' --apply' if p.status == 'propose' else ''}` selects {p.winner if p.level else 'it'}")


def preferences(config, loaded: Optional[Any] = None, solution_id: str = "") -> Dict[str, str]:
    """``preference`` of each solution (or only of ``solution_id``) that has one."""
    return {sid: said for sid, p in proposals(config, loaded, solution_id).items() if (said := preference(p))}
