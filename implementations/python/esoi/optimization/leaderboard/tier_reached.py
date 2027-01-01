"""``esoi cascade NAME --tier N``: whether a tier is passed, and when it isn't, what is missing. It ends with 0 only when the tier and every one before it are
passed, so "pass tier 5 of this metric" is a goal that a program, or an AI told to go on until it holds, can check."""
from __future__ import annotations

import datetime
from typing import Callable, Dict, List, Optional, Tuple

from esoi.optimization.leaderboard import tiers
from esoi.optimization.leaderboard.cascade_report import run_command
from esoi.optimization.leaderboard.cascade_stages import load_stages
from esoi.structure.intent_registry.tables import ids
from esoi.terminal_text import failure


def measured_with(loaded, config, solution_id: str) -> List[str]:
    """The metrics that measure other solutions with this measuring solution, as a whole or at one of their stages."""
    return [m["metric_id"] for m in loaded.metrics if solution_id not in ids(m.get("solution_ids", "")) and
            (solution_id in ids(m.get("measuring_solution_ids", "")) or any(s.applies == solution_id for s in load_stages(config, m)[0]))]


def cascade_named(config, loaded, name: str, today: Optional[datetime.date]) -> Tuple[Optional[tiers.Cascade], str]:
    """The cascade of a solution, or of a metric named by its own id, or why there is none."""
    metric = next((m for m in loaded.metrics if m.get("metric_id") == name), None)
    if metric is None:
        return tiers.load_cascade(config, name, today, loaded)
    stages, errors = load_stages(config, metric)
    owners = ids(metric.get("solution_ids", ""))
    if not stages or errors or not owners:
        return None, f"{name} has no readable cascading conditionals" if owners else f"{name} names no solution that it measures"
    return tiers.cascade_of(config, loaded, owners[0], metric, stages, today), ""


def standings(c: tiers.Cascade, impl: str) -> Tuple[Dict[str, tiers.TierStatus], str]:
    """Where the named implementation stands, or each one that is recorded and not archived."""
    if impl:
        arm, refused = tiers.resolve(c.loaded, c.solution_id, impl)
        return ({}, refused) if refused else ({arm: tiers.status_of(c, arm)}, "")
    arms = sorted({(r.get("implementation_id") or "").rsplit(":", 1)[-1].strip() for r in c.loaded.implementations if r.get("solution_id") == c.solution_id} - {""})
    found = {arm: tiers.status_of(c, arm) for arm in arms if not tiers.resolve(c.loaded, c.solution_id, arm)[1]}
    return found, "" if found else f"{c.solution_id} has no implementation yet, so there is nothing that could pass"


def run_cli(config, name: str, tier: str, impl: str = "", say: Callable[[str], None] = print, today: Optional[datetime.date] = None) -> int:
    """0: passed. 1: not passed, with why and the next command. 2: the question can't be answered as it was asked."""
    from esoi.structure.intent_registry import registry
    loaded = registry.load(config)
    try:
        wanted = tiers.number(tier)
    except ValueError:
        say(failure(f"{tier!r} is not a tier (a whole number or final)"))
        return 2
    try:
        tiers.provenance_ready(config)
    except ValueError as error:
        say(failure(str(error)))
        return 2
    c, why = cascade_named(config, loaded, name, today)
    what = f"tier {tiers.label(wanted)}"
    if c is None or wanted not in c.tiers:
        has = ", ".join(dict.fromkeys(tiers.label(t) for t in c.tiers if t is not None)) if c else ""
        say(failure(why or f"{c.metric['metric_id']} has no stage of {what} (its tiers: {has or 'none'})"))
        if others := measured_with(loaded, config, name):
            say(f"  {name} is a way to measure. A tier belongs to the metric of what is measured with it: " + "; ".join(f"`esoi cascade {m} --tier {tier}`" for m in others))
        elif c:
            say(f"  If {name} is your way to measure something else, the tier belongs to that other metric: put a stage `[applies={name} | tier={tier}]` on it, and ask about it.")
        return 2
    found, refused = standings(c, impl)
    if refused:
        say(failure(refused))
        return 2
    passed = [arm for arm, status in found.items() if status.reached > max(i for i, t in enumerate(c.tiers) if t == wanted)]
    guide, asks = tiers.solution_of(wanted)
    say(f"{c.metric['metric_id']}, {what}: {asks} ({guide})")
    if passed:
        say(f"  Passed by {', '.join(passed)}, with every tier before it.")
        return 0
    say("  Not passed yet.")
    for arm, status in found.items():
        stage = c.stages[status.reached]
        runs = c.component and not stage.idea and not stage.public
        say(f"  {arm}: {status.why}" + (f"\n    Next: {run_command(c.component, arm, stage)}" if runs else ""))
    return 1
