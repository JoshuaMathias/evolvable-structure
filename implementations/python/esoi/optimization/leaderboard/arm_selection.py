"""Which arm of a component a solution's selection means, from its specifications and the results log."""
from __future__ import annotations

import re
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry, harness_arms
from esoi.optimization.leaderboard import noted_by_hand
from esoi.optimization.leaderboard.results_log import Row, held_results


def chosen_name(row: Row, registry: Optional[Registry]) -> str:
    """The arm name the solution's ``selected`` cell stands for: the name of the implementation specification whose file it is, else the cell's name."""
    cell = (row.get("selected") or "").strip()
    if not cell:
        return ""
    sid = row.get("solution_id", "")
    if "::" in cell:   # ``file.py::name``
        return cell.split("::", 1)[1].strip()
    records = {i: r for r in (registry.implementations if registry is not None else []) if (i := r.get("implementation_id", "")).startswith(f"{sid}:")}
    by_path = next((i.split(":", 1)[-1] for i, r in records.items() if artifacts.code_of(r).strip() == cell), "")
    return by_path or cell.split(":", 1)[-1]


def selected_arm(config: Config, row: Row, component: str = "", registry: Optional[Registry] = None) -> Tuple[str, str]:
    """``(component, arm)`` the solution's selection means on ``component`` (default: the first component of its metric command).
    The command lists the arms to measure; the choice is the solution's ``selected`` in the specifications: a name, ``solution:name`` or
    the path of the implementation's file, read as an arm when the command lists it or the results log holds a run of it on the component. The
    registry maps a file path to its arm name. With no such ``selected`` it is the first arm the command lists for the component. Promotion therefore changes
    ``selected`` and never the command."""
    arms = harness_arms(config, row.get("metric_command", ""))
    if not arms:   # no program measures it: what people noted by hand is its measurement
        noted = noted_by_hand.component_of(row.get("solution_id", ""))
        return (noted, chosen_name(row, registry)) if noted_by_hand.joined(config, row.get("solution_id", "")) else ("", "")
    component = component or arms[0][0]
    listed = [impl for comp, impl in arms if comp == component]
    chosen = chosen_name(row, registry)
    known = chosen in listed or chosen in held_results(config.results_path).get(component, {})
    return component, chosen if chosen and known else (listed[0] if listed else "")


def measures_the_package(config: Config, component: str, arm: str) -> bool:
    """Whether an arm is a wrapper that calls the package's own code, so that it measures whatever a call runs at the time."""
    path = config.evaluation / component / "impls" / f"{arm}.py"
    return bool(config.package) and path.is_file() and bool(re.search(rf"^\s*(from|import) {re.escape(config.package)}\b", path.read_text(encoding="utf-8"), re.MULTILINE))


def selected_implementation(config: Config, row: Row, registry: Registry) -> str:
    """The id of the implementation record the solution's selection means (``<solution id>:<name>``, a variant counting as its implementation), or ``""`` when nothing is selected or no record names it."""
    if not (row.get("selected") or "").strip():
        return ""
    known = {(r.get("implementation_id") or "").strip() for r in registry.implementations}
    for name in (chosen_name(row, registry), selected_arm(config, row, "", registry)[1]):
        found = f"{row.get('solution_id', '')}:{name.split('@')[0]}"
        if name and found in known:
            return found
    return ""


def selected_impls(config: Config, solutions: List[Row], registry: Optional[Registry] = None) -> Dict[str, str]:
    """{component: selected impl name} for solutions whose metric is one or more harness commands (see ``selected_arm``)."""
    out: Dict[str, str] = {}
    for row in solutions:
        for comp, _ in harness_arms(config, row.get("metric_command", "")):
            out.setdefault(comp, selected_arm(config, row, comp, registry)[1])
    return out


def implementation_of_arm(implementations: List[dict], sid: str, component: str, arm: str) -> str:
    """The key of the implementation of ``sid`` that the measured arm ``arm`` of ``component`` is, or empty when it is none: the key equals
    the arm's name (dashes and underscores alike), or the implementation lists the arm's run command in its artifacts."""
    def same(text: str) -> str:
        return text.strip().lower().replace("-", "_")
    command = re.compile(rf"esoi run {re.escape(component)} --impl {re.escape(arm)}(?![\w-])")
    own = [(i.get("implementation_id", "").partition(":")[2], i) for i in implementations if i.get("solution_id") == sid]
    for key, row in own:
        if same(key) == same(arm):
            return key
    return next((key for key, row in own if command.search(row.get("artifacts", ""))), "")
