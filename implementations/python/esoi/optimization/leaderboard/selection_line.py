"""One line that every command about selection prints the same way: the implementation selected for a solution and which layer decided it.

``esoi select``, ``esoi leaderboard`` and ``esoi cascade`` each look at selection from a different side (the code's layers, the results log, the cascade's stages), so each prints this line
and a reader sees one answer: the selected implementation, the specifications' own ``selected`` value, and the layer of the selection cascade that decides what the code runs."""
from __future__ import annotations

import os
from typing import Any, Dict, Optional


def line(config, solution_id: str, loaded: Optional[Any] = None) -> str:
    """The one line every command prints for a solution's selection, from ``selected_implementation``; empty when the solution is not known here."""
    from esoi.optimization.leaderboard.selected_implementation import describe, selected_implementation
    found = selected_implementation(config, solution_id, loaded)
    return describe(found, solution_id) if found else ""
