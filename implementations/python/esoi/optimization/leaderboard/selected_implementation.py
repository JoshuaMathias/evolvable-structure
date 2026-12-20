"""The one answer to "which implementation is selected for this solution, and which one actually runs": ``selected_implementation(config, solution_id)``.

Precedence, in this order: a recorded override of an owner (any implementation the specifications or the leaderboard list, with who and why), else the metric's leader (the recorded results), else the
implementation the code declares (or the one the specifications record). ``runs`` is the implementation that executes when the solution is called: the selected one when the code declares it, else the
first one the code declares, and ``note`` says so plainly. ``esoi select``, ``cascade``, ``leaderboard``, ``spec show``, ``next``, ``override`` and ``run`` all print what this returns and nothing else,
so no two commands can name different selections."""
from __future__ import annotations

import os
import re
from typing import Any, Dict, List, Optional


def code_names(config, solution_id: str) -> List[str]:
    """The implementations the code declares for the solution, in the order the selection cascade lists them."""
    try:
        from esoi.runtime.implementation_selection import selection_cascade, selection_registry
        return list(selection_cascade.names(solution_id, dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)})))
    except Exception:
        return []


def recorded_override(config, solution_id: str) -> Optional[Dict[str, str]]:
    """The newest recorded override of the solution's selection: ``{id, by, why}``, or None."""
    from esoi.understanding.solution_consideration import knowledge
    found = None
    for item in sorted(knowledge.all_items(config), key=lambda i: str(i.get("claim", "")).rpartition(" @ ")[2]):
        kind, body = knowledge.event_of(item)
        if kind == "override" and body.startswith(f"owner override on {solution_id}:"):
            named = re.search(r"selected (\S+) over", body)
            if named:
                found = {"id": named.group(1), "by": str(item.get("perspective", "")), "why": body.rpartition(": ")[2].strip()}
    return found


def leader(config, row: Dict[str, str], loaded) -> Optional[str]:
    """The arm with the best share of cases passed in the latest recorded results of the solution's component, when there is one clear leader."""
    try:
        from esoi.optimization.leaderboard import results_log
        from esoi.structure.intent_registry.registry import harness_arms
        arms = harness_arms(config, row.get("metric_command", ""))
        if not arms:
            return None
        component = arms[0][0]
        latest = {i: rows[-1] for i, rows in results_log.all_results(config.results_path).get(component, {}).items()}
        share = {i: int(r.get("passed") or 0) / max(int(r.get("cases") or 1), 1) for i, r in latest.items()}
        if not share:
            return None
        best = max(share.values())
        tops = [i for i, v in share.items() if v == best]
        return tops[0] if len(tops) == 1 else None
    except Exception:
        return None


def selected_implementation(config, solution_id: str, loaded: Optional[Any] = None) -> Optional[Dict[str, str]]:
    """``{id, source, runs, note, by, why}`` for the solution, or None when it is not a solution here."""
    from esoi.structure.intent_registry import intents, registry
    from esoi.optimization.leaderboard import arm_selection
    if loaded is None:
        with intents.session():
            loaded = registry.load(config)
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), None)
    if row is None:
        return None
    declared = code_names(config, solution_id)
    recorded = arm_selection.chosen_name(row, loaded)   # the name the specifications' `selected` cell stands for
    override = recorded_override(config, solution_id)
    lead = leader(config, row, loaded)
    by = why = ""
    if override:
        chosen, source, by, why = override["id"], "override", override["by"], override["why"]
    elif lead:
        chosen, source = lead, "metric"
    elif len(declared) == 1:
        chosen, source = declared[0], "code"
    else:
        chosen, source = recorded or (declared[0] if declared else ""), "specifications" if recorded else "code"
    runs = chosen if chosen in declared else (declared[0] if declared else "")
    note, arm_file, stub = "", "", ""
    if chosen and chosen != runs:
        from esoi.structure.intent_registry.registry import harness_arms
        arms = harness_arms(config, row.get("metric_command", ""))
        if arms:   # the code of a measured arm exists as a file even when the code does not declare it: never say there is no code for that
            candidate = config.evaluation / arms[0][0] / "impls" / f"{chosen}.py"
            arm_file = str(candidate.relative_to(config.root)) if candidate.is_file() else ""
            if arm_file and 'NotImplementedError("write the ' in candidate.read_text(encoding="utf-8"):   # the stub `esoi new implementation` wrote is not code yet
                stub, arm_file = arm_file, ""
        if stub:
            note = f"{chosen} has only a stub ({stub}), so the code runs {runs or 'nothing'} instead; write the stub's code"
        elif arm_file:
            note = (f"{chosen} is code in {arm_file} (measured, not declared with `@implementation`), so a call to the solution runs {runs or 'nothing'} instead; declare it to make it run")
        else:
            note = (f"{chosen} has no code declared, so the code runs {runs} instead" if runs else f"{chosen} has no code declared, so nothing runs; declare it with `@implementation` in the code")
    return {"id": chosen, "source": source, "runs": runs, "note": note, "by": by, "why": why, "arm_file": arm_file, "stub": stub}


def describe(found: Dict[str, str], solution_id: str) -> str:
    """The one line every command prints."""
    where = {"override": f"the owner's override ({found['by'] or 'a person'}: {found['why'] or 'reason not given'})", "metric": "the metric's leader", "code": "the code declares it", "specifications": "the specifications record it"}[found["source"]]
    return (f"selected implementation of {solution_id}: {found['id'] or 'none'} (source: {where}; runs: {found['runs'] or 'nothing'}" + (f"; {found['note']}" if found["note"] else "") + ")")


def for_component(config, component: str, loaded: Optional[Any] = None) -> Optional[Dict[str, str]]:
    """The selection of the first solution whose metric measures the component (what a leaderboard header says it is)."""
    from esoi.structure.intent_registry import intents, registry
    from esoi.structure.intent_registry.registry import harness_arms
    if loaded is None:
        with intents.session():
            loaded = registry.load(config)
    for row in loaded.every_solution():
        if any(comp == component for comp, _ in harness_arms(config, row.get("metric_command", ""))):
            found = selected_implementation(config, row["solution_id"], loaded)
            if found:
                return {**found, "solution": row["solution_id"]}
    return None
