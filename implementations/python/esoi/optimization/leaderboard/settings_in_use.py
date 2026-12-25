"""Name every table of ``esoi.toml`` that changes nothing: ``[switching.X]`` or ``[selection] X`` where X is no solution here, ``[balance.X]`` where X is nothing that is measured here, and a balance that no
result was recorded with. Such a table looks like a decision and has no effect, so `esoi check` says it, and the leaderboard says it beside the results it was meant for."""
from __future__ import annotations

from typing import Any, Dict, List

from esoi.optimization.leaderboard.results_log import all_results, latest_by_impl
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import harness_arms
from esoi.structure.intent_registry.setting_names import nearest


def balance_unused(config: Config, component: str, rows: Dict[str, Dict[str, str]]) -> str:
    """Why ``[balance.<component>]`` decides nothing about these results, or blank when it does or isn't there."""
    without = sorted(impl for impl, row in rows.items() if not (row.get("balanced") or "").strip())
    if component not in config.balance or not without:
        return ""
    by_people = not (config.evaluation / component / "score.py").exists()
    return (f"[balance.{component}] is not used: {', '.join(without)} {'has' if len(without) == 1 else 'have'} no balanced score, so only the results decide, and neither cost nor time counts. "
            + ("ESOI computes it when a program runs the cases; where people write results down, work it out by the same weights for every way and write it in the `balanced` column"
               if by_people else f"Record again with `esoi run {component} --impl {without[0]} --record`"))


def unused(config: Config, loaded: Any) -> List[str]:
    """One sentence for each table that has no effect."""
    solutions = [r.get("solution_id", "") for r in loaded.every_solution()]
    results = latest_by_impl(all_results(config.results_path))
    measured = {c for m in loaded.metrics for c, _ in harness_arms(config, m.get("command", ""))} | set(results)
    out = [f"[switching.{name}] changes nothing: {name} is no solution here. {nearest(name, solutions)}" for name, value in config.switching.items() if isinstance(value, dict) and name not in solutions]
    out += [f"[selection] {name} changes nothing: {name} is no solution here. {nearest(name, solutions)}" for name in config.selection_choices if name not in solutions]
    for component in config.balance:
        if component in results:
            out += [line] if (line := balance_unused(config, component, results[component])) else []
        elif component not in measured:
            out.append(f"[balance.{component}] changes nothing: nothing named {component} is measured here. {nearest(component, sorted(measured))}")
    return out
