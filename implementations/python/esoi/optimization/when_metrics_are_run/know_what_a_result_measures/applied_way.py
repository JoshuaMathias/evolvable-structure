"""Which implementation of a measuring solution a result was made with, and whether another one is in use now.

A stage that says ``applies=ask-the-audience`` is measured the way the implementation in use of that solution measures: who the audience is, for instance. A result notes it
(``COLUMN``), so that when another implementation is chosen, in this project or in the one the solution is adopted from, what passed with the old one counts as not run. A result
that notes nothing (made before, or by a stage that applies no solution of the project's) is judged as it always was."""
from __future__ import annotations

from typing import Dict

from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import ids, once_per_snapshot

COLUMN = "applied"      # "<solution id>=<implementation>"


def in_use(config: Config, solution_id: str) -> str:
    """The implementation that is selected for a solution of the project, followed into the library it is adopted from; '' when the project has no such solution or none is selected."""
    def work_out() -> str:
        from esoi.optimization.leaderboard.selected_implementation import recorded_override
        from esoi.structure.intent_registry.registry import load_shared
        from esoi.structure.library_adoption import inheritance, resolve
        row = next((r for r in load_shared(config).every_solution() if r.get("solution_id") == solution_id), None)
        if row is None:
            return ""
        override = recorded_override(config, solution_id)
        found = resolve.follow(resolve.Libraries(config), row).row or {}
        cell = (override or {}).get("id") or row.get("selected") or found.get("selected") or found.get(inheritance.BEST) or ""
        return cell.strip().rsplit(":", 1)[-1]
    return once_per_snapshot(("way in use", str(config.root), solution_id), work_out)


def noted(config: Config, component: str, row: Dict[str, str]) -> str:
    """What a new result of a component notes: the solution its stage applies and the implementation in use; '' when its stage applies none of the project's."""
    from esoi.optimization.leaderboard import cascade_stages, stage_standings
    from esoi.structure.intent_registry.registry import harness_arms, load_shared
    out = []
    for metric in load_shared(config).metrics:
        if any(comp == component for comp, _ in harness_arms(config, metric.get("command", ""))):
            stages, _ = cascade_stages.load_stages(config, metric)
            at = stage_standings.stage_index(stages, row)
            if at is not None and stages[at].applies and (way := in_use(config, stages[at].applies)):
                out.append(f"{stages[at].applies}={way}")
    return ";".join(dict.fromkeys(out))


def stale_reason(config: Config, row: Dict[str, str]) -> str:
    """Why a result no longer counts because its way of measuring was replaced, or an empty string."""
    for one in ids(row.get(COLUMN) or ""):
        solution_id, _, way = one.partition("=")
        now = in_use(config, solution_id)
        if now and now != way:
            return f"it was measured with {way}, and {solution_id} now uses {now}"
    return ""
