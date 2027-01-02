"""Run a component's cases one by one through its scorer, metering each, reusing rows already run for this implementation version."""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple

from esoi.optimization.measurement_harness import balance, kept_answers
from esoi.optimization.measurement_harness.resource_metering.interface import access
from esoi.optimization.measurement_harness.resource_metering.interface import CallMeter
from esoi.optimization.measurement_harness.run_errors import RunError, SetupError
from esoi.optimization.measurement_harness.seen_inputs import Inputs, watching
from esoi.optimization.when_metrics_are_run.interface import BudgetExceeded, run_log


def new_reused() -> Dict[str, Any]:
    """An empty tally of the spend carried over from reused rows."""
    return dict(calls=0, tokens_in=0, tokens_out=0, cost=0.0, seconds=0.0, cases=0, kept=0, rescored=0)


def take_reused(row: Dict[str, Any], reused: Dict[str, Any]) -> float:
    """Add a reused row's spend to the tally and return its cost (removed from the row)."""
    spent = float(row.pop("cost", 0) or 0)
    for key in ("calls", "tokens_in", "tokens_out", "seconds"):
        reused[key] += row.get(key) or 0
    reused["cost"] += spent
    row.pop("run_id", None), row.pop("noted", None)
    return spent


def score_one(scorer: Callable, fn: Callable, case: Dict[str, Any], meter: CallMeter) -> Tuple[Dict[str, Any], float]:
    """Score one case, metered: the row and the cost it spent."""
    before, t0, in0, out0, cost0 = meter.calls, time.perf_counter(), meter.tokens_in, meter.tokens_out, meter.cost_usd
    replayed0, reads0, waited0 = meter.calls_replayed, meter.reads.copy(), meter.waited
    try:
        row = scorer(fn, case)
    except BudgetExceeded:
        raise
    except Exception as exc:
        row = dict(ok=False, note=f"raised {type(exc).__name__}: {exc}")   # the words by which `run_log.raised` tells an error from a wrong answer
    row.update(id=case["id"], area=case.get("area"), calls=meter.calls - before, seconds=round(time.perf_counter() - t0 + meter.waited - waited0, 7),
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
    again: Dict[str, kept_answers.Again] = field(default_factory=dict)   # the cases whose kept answers a changed scorer scores again
    keep: Callable[[str, kept_answers.Answers], None] = lambda case_id, heard: None
    less: str = ""      # what to say of scores, of which more is better, when the metric says that less of it is


def run_one(case: Dict[str, Any], tools: Tools) -> Tuple[Dict[str, Any], float, Optional[Dict[str, Any]]]:
    """Run and score one case, and keep what the implementation answered: ``(row, cost, what it read)``."""
    fn, heard, calls = kept_answers.listening(tools.fn, tools.meter)
    before = tools.meter.calls
    with watching() as seen:
        row, spent = score_one(tools.scorer, fn, case, tools.meter)
    heard.spends = "a model call" if tools.meter.calls - before > calls[0] else seen.varies   # by the scorer itself: what the implementation did was noted apart
    heard.whole = heard.whole and not run_log.raised(row)
    tools.keep(str(case["id"]), heard)
    for inner in seen.inside:
        seen.take(inner)
    return row, spent, tools.inputs.noted(seen) if tools.inputs else None


def rescore_one(case: Dict[str, Any], tools: Tools, reused: Dict[str, Any]) -> Optional[Tuple[Dict[str, Any], float, Dict[str, Any]]]:
    """The case scored again from its kept answers, once; None when it has none or the changed scorer asks for more, so that it is run."""
    again = tools.again.pop(str(case["id"]), None)
    if again is None:
        return None
    try:
        row = kept_answers.scored_again(tools.scorer, case, again)
    except kept_answers.NotKept as why:
        if again.costly:
            raise RunError(f"{case['id']} needs a fresh run, which may cost money, because {why}: add --rescore to run it") from why
        return None
    except BudgetExceeded:
        raise
    except Exception as exc:
        row = {**{k: v for k, v in again.row.items() if k in ("calls", "tokens_in", "tokens_out", "seconds", "cost")}, "ok": False, "note": f"raised {type(exc).__name__}: {exc}", "id": case["id"], "area": case.get("area")}
    spent = take_reused(row, reused)
    reused["rescored"] += 1
    tools.keep(str(case["id"]), kept_answers.Answers(again.said, spends=again.spends))
    return row, spent, again.noted


def run_cases(cases: Iterable[Dict[str, Any]], tools: Tools, say: Callable[[str], None], stop_at_fail) -> Tuple[List[Dict[str, Any]], Dict[str, Any], str]:
    """Run the cases in order. ``stop_at_fail`` is ``False`` (run every case), ``True`` (stop at the first failing case) or a number of failing
    cases to stop after (a stage's ``stop=failures:N``). A failing row whose scorer says ``halts=False`` stays a failure and does not count towards the stop. Returns (rows, the spend carried over from reused rows, the reason it stopped early or '')."""
    limit = 0 if stop_at_fail is False else (1 if stop_at_fail is True else int(stop_at_fail))
    failed = 0
    reuse, log = tools.reuse, tools.log
    rows: List[Dict[str, Any]] = []
    reused = new_reused()
    for case in cases:
        if str(case["id"]) in reuse:
            row = dict(reuse[str(case["id"])])
            spent = take_reused(row, reused)
            reused["cases"] += 1
            reused["kept"] += bool(row.pop("kept", False))
            rows.append(row)
            log.case(row, spent, reused=True)
            if balance.grades([rows[0], row]) and tools.less:
                raise SetupError(tools.less)
            row["cost_usd"] = round(spent, 12)
            say(f"[{row['id']:9}] {'PASS' if row['ok'] else 'FAIL'} reused from an earlier run of this implementation version, which read the same")
            continue
        if (found := rescore_one(case, tools, reused)) is not None:
            row, spent, noted = found
        else:
            row, spent, noted = run_one(case, tools)
        rows.append(row)
        if balance.grades([rows[0], row]) and tools.less:      # stops the run at its case, before the next one is paid for
            raise SetupError(tools.less)
        log.case(row, spent, inputs=noted)
        row["cost_usd"] = round(spent, 12)
        say(f"[{row['id']:9}] {'PASS' if row['ok'] else 'ERROR' if run_log.raised(row) else 'FAIL'} calls={row['calls']} {row.get('got', '')} | {row.get('note', '')}")
        tools.heard(row)
        failed += not row["ok"] and row.get("halts", True)
        if limit and failed >= limit:
            return rows, reused, (f"stopped at the first failing case, {row['id']}" if limit == 1 else
                                  f"stopped after {failed} failing cases, at {row['id']}")
    return rows, reused, ""
