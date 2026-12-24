"""Run a component's cases one by one through its scorer, metering each, reusing rows already run for this implementation version."""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple

from esoi.optimization.measurement_harness.resource_metering.interface import access
from esoi.optimization.measurement_harness.resource_metering.interface import CallMeter
from esoi.optimization.measurement_harness.seen_inputs import Inputs, watching
from esoi.optimization.when_metrics_are_run.interface import BudgetExceeded, run_log


def new_reused() -> Dict[str, Any]:
    """An empty tally of the spend carried over from reused rows."""
    return dict(calls=0, tokens_in=0, tokens_out=0, cost=0.0, seconds=0.0, cases=0)


def take_reused(row: Dict[str, Any], reused: Dict[str, Any]) -> float:
    """Add a reused row's spend to the tally and return its cost (removed from the row)."""
    spent = float(row.pop("cost", 0) or 0)
    for key in ("calls", "tokens_in", "tokens_out", "seconds"):
        reused[key] += row.get(key) or 0
    reused["cost"] += spent
    reused["cases"] += 1
    return spent


def score_one(scorer: Callable, fn: Callable, case: Dict[str, Any], meter: CallMeter) -> Tuple[Dict[str, Any], float]:
    """Score one case, metered: the row and the cost it spent."""
    before, t0, in0, out0, cost0 = meter.calls, time.time(), meter.tokens_in, meter.tokens_out, meter.cost_usd
    replayed0, reads0 = meter.calls_replayed, meter.reads.copy()
    try:
        row = scorer(fn, case)
    except BudgetExceeded:
        raise
    except Exception as exc:
        row = dict(ok=False, note=f"raised {type(exc).__name__}: {exc}")   # the words by which `run_log.raised` tells an error from a wrong answer
    row.update(id=case["id"], area=case.get("area"), calls=meter.calls - before, seconds=round(time.time() - t0, 1),
               tokens_in=meter.tokens_in - in0, tokens_out=meter.tokens_out - out0)
    if meter.access and (bad := access.violation(meter.reads.minus(reads0), meter.access)):   # a read gate: the request fails
        row.update(ok=False, note=f"{bad}; {row.get('note', '')}".strip("; "))
    if meter.calls_replayed > replayed0:
        row["calls_replayed"] = meter.calls_replayed - replayed0
    return row, meter.cost_usd - cost0


@dataclass(frozen=True)
class Tools:
    """What scores the cases: the scorer and its module, the arm's function, the call meter and its offline guard, the run log, the rows to reuse, and who is
    told of each result as it comes (a plan that decides the next case from it)."""
    scorer: Callable
    fn: Callable
    score: Any
    meter: CallMeter
    guard: Any
    log: Any
    reuse: Dict[str, Any]
    heard: Callable[[Dict[str, Any]], None] = lambda row: None
    inputs: Optional[Inputs] = None


def run_cases(cases: Iterable[Dict[str, Any]], tools: Tools, say: Callable[[str], None], stop_at_fail) -> Tuple[List[Dict[str, Any]], Dict[str, Any], str]:
    """Run the cases in order. ``stop_at_fail`` is ``False`` (run every case), ``True`` (stop at the first failing case) or a number of failing
    cases to stop after (a stage's ``stop=failures:N``). Returns (rows, the spend carried over from reused rows, the reason it stopped early or '')."""
    limit = 0 if stop_at_fail is False else (1 if stop_at_fail is True else int(stop_at_fail))
    failed = 0
    reuse, log = tools.reuse, tools.log
    rows: List[Dict[str, Any]] = []
    reused = new_reused()
    for case in cases:
        if str(case["id"]) in reuse:
            row = dict(reuse[str(case["id"])])
            spent = take_reused(row, reused)
            rows.append(row)
            log.case(row, spent, reused=True)
            say(f"[{row['id']:9}] {'PASS' if row['ok'] else 'FAIL'} reused from an earlier run of this implementation version, which read the same")
            continue
        with watching() as seen:
            row, spent = score_one(tools.scorer, tools.fn, case, tools.meter)
        rows.append(row)
        log.case(row, spent, inputs=tools.inputs.noted(seen) if tools.inputs else None)
        say(f"[{row['id']:9}] {'PASS' if row['ok'] else 'ERROR' if run_log.raised(row) else 'FAIL'} calls={row['calls']} {row.get('got', '')} | {row.get('note', '')}")
        tools.heard(row)
        failed += not row["ok"]
        if limit and failed >= limit:
            return rows, reused, (f"stopped at the first failing case, {row['id']}" if limit == 1 else
                                  f"stopped after {failed} failing cases, at {row['id']}")
    return rows, reused, ""
