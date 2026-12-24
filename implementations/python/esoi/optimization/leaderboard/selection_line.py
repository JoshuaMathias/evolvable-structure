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


def preferences(config, loaded: Optional[Any] = None, solution_id: str = "") -> Dict[str, str]:
    """The second line of each solution (or only of ``solution_id``) whose metric prefers another implementation than the selected one: which, with the command or with why it is held
    back. It asks what ``esoi select --promote`` asks, so it never announces a promotion that command refuses."""
    from esoi.optimization.promote_the_winner.interface import propose
    from esoi.structure.intent_registry import registry
    out: Dict[str, str] = {}
    for p in propose(config, loaded or registry.load(config), explain=True, solution=solution_id):
        if p.shown and p.decide and p.winner:   # noted by hand, and the numbers can't choose: nothing is preferred until a person decides
            out[p.solution_id] = f"{p.winner} is proposed, not selected: {p.reason}; a person decides: `{p.decide}`"
        elif p.winner and p.winner != p.current:
            out[p.solution_id] = f"the metric prefers {p.winner}: " + (
                f"{p.reason}; a person decides: `{p.decide}`" if p.decide else f"`esoi select --promote {p.solution_id}{' --apply' if p.status == 'propose' else ''}` selects it" if p.status in ("promote", "propose") else f"not promoted yet, {p.reason}")
    return out
