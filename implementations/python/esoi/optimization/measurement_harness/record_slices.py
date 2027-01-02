"""Derive and record the per-circumstance rows and the per-case log of a recorded run."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List

from esoi.structure.intent_registry.interface import check_name, Circumstance, case_circumstances, digest, run_context, slices
from esoi.optimization.leaderboard import gate_cases, results_log
from esoi.optimization.leaderboard.case_identity import cases_now
from esoi.optimization.measurement_harness import balance
from esoi.optimization.measurement_harness.per_case_log import write_per_case
from esoi.optimization.measurement_harness.record_result import record_result
from esoi.optimization.measurement_harness.resource_metering.interface import case_costs
from esoi.structure.intent_registry.config import Config


def record_slices(config: Config, component: str, circs: List[Circumstance], summary: Dict[str, Any],
                  cases: List[dict], rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """The derived rows of a recorded run, one per circumstance it satisfies and has cases in (``slice:<id>``, or
    ``sample:N/slice:<id>``), appended to the results log, and the run's per-case log (written for every recorded run, because
    the leaderboard's paired test needs each case's outcome; a component with no circumstances gets no derived rows). A slice costs no model call: it is a sum over the cases the run already scored."""
    key = dict(component=component, impl=summary["impl"], cases_sha=cases_now(config, component),
               circumstances_sha=digest(circs) if circs else "", sample=summary["sample"])
    costs = case_costs(config, summary, rows)
    scores = balance.case_scores(balance.credits_of(rows), costs, [r["seconds"] for r in rows], config.balance.get(component)) or ([] if component in config.balance else balance.grades(rows))      # with no balance they decide nothing, and the leaderboard says so
    write_per_case(config, [dict(key, case_id=str(c["id"]), heldout="yes" if c.get("heldout") else "", ok="1" if r["ok"] else "0",
                                 calls=r["calls"], tokens_in=r["tokens_in"], tokens_out=r["tokens_out"], seconds=r["seconds"], cost_usd="" if costs[i] is None else costs[i],
                                 circumstances=";".join(case_circumstances(circs, c)),
                                 score=scores[i] if scores else "", gate="yes" if gate_cases.is_gate(c) else "", together=str(c.get("together") or "")) for i, (c, r) in enumerate(zip(cases, rows))])
    if not circs:
        return []   # no circumstances: no derived slice rows, but the per-case outcomes still support the paired test
    written = []
    for cid, found in slices(circs, cases, run_context(summary.get("model"), summary["impl"])).items():
        check_name(cid, "slice id")   # a '/' or ';' would make the row read as a whole run
        piece = slice_row(config, component, Scored(summary, cases, rows, costs), cid, found)
        record_result(piece, config)
        written.append(piece)
    return written


def dev_and_held(cases: List[dict], rows: List[Dict[str, Any]], found: List[int]) -> Dict[str, str]:
    """The ``passed/total`` of the development cases and of the held-out cases among a slice."""
    dev = [i for i in found if not cases[i].get("heldout")]
    held = [i for i in found if cases[i].get("heldout")]
    return dict(dev=f"{sum(bool(rows[i]['ok']) for i in dev)}/{len(dev)}", heldout=f"{sum(bool(rows[i]['ok']) for i in held)}/{len(held)}")


@dataclass(frozen=True)
class Scored:
    """A scored run: its summary row, its cases, the row of each case and what each cost."""
    summary: Dict[str, Any]
    cases: List[dict]
    rows: List[Dict[str, Any]]
    costs: List[Any]


def slice_row(config: Config, component: str, scored: Scored, cid: str, found: List[int]) -> Dict[str, Any]:
    """The derived result row of one slice: sums over the cases it holds, and the mean of their scores. Where only the cost of the whole run is known, the cost of the slice isn't."""
    summary, cases, rows = scored.summary, scored.cases, scored.rows
    part, costs = [rows[i] for i in found], [scored.costs[i] for i in found]
    piece = dict(summary, cases=len(found), passed=sum(bool(r["ok"]) for r in part), **dev_and_held(cases, rows, found),
                 model_calls=sum(r["calls"] for r in part), tokens_in=sum(r["tokens_in"] for r in part),
                 tokens_out=sum(r["tokens_out"] for r in part), seconds=round(sum(r["seconds"] for r in part), 7), cost_of_part="" if None in costs else round(sum(costs), 12),
                 sample=(summary["sample"] + "/" if summary["sample"] else "") + f"slice:{cid}", details=results_log.DERIVED)
    for stale_key in ("balanced", "accuracy", "cost_per_case", "seconds_per_case", "score_basis", "slowest_case", "shares") + gate_cases.COLUMNS:
        piece.pop(stale_key, None)
    piece.update(gate_cases.fields([cases[i] for i in found], [cases[i] for i in found], part))   # a slice fails a gate case it holds
    piece.update(balance.balanced([balance.credits_of(rows)[i] for i in found], costs, [r["seconds"] for r in part], config.balance.get(component)))
    if "balanced" in piece:
        piece.update(score_basis=balance.BY_CASE, slowest_case=max(r["seconds"] for r in part))
    elif component in config.balance:
        piece["score_basis"] = balance.TOTAL_ONLY
    return piece
