"""Derive and record the per-circumstance rows and the per-case log of a recorded run."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List

from esoi.structure.intent_registry.interface import check_name, Circumstance, case_circumstances, digest, run_context, slices
from esoi.optimization.leaderboard import gate_cases
from esoi.optimization.leaderboard.case_identity import cases_digest
from esoi.optimization.measurement_harness import balance
from esoi.optimization.measurement_harness.per_case_log import write_per_case
from esoi.optimization.measurement_harness.record_result import record_result
from esoi.optimization.measurement_harness.resource_metering.interface import run_cost
from esoi.structure.intent_registry.config import Config


def cost_weights(rows: List[Dict[str, Any]]) -> List[float]:
    """How a run's cost is shared among its cases: by tokens, else by model calls, else equally."""
    for field_name in ("tokens_in", "calls"):
        weights = [float(r.get(field_name) or 0) + (float(r.get("tokens_out") or 0) if field_name == "tokens_in" else 0) for r in rows]
        if sum(weights) > 0:
            return weights
    return [1.0] * len(rows)


def case_balanced_scores(config: Config, component: str, summary: Dict[str, Any], rows: List[Dict[str, Any]]) -> List[float]:
    """The balanced score of each case of a run (``balance.case_scores``): the run's cost shared out by tokens (by model calls, else
    equally, when no tokens were counted). Where the scorer grades every case, a case's graded score is its accuracy, as in the run's own balanced score. Empty when the component
    sets no balance or a price that counts is unknown, as for the run's own."""
    cost = run_cost(config, summary, summary.get("model"))
    table = config.balance.get(component)
    if table is None or not rows or (cost in ("", None) and balance.weights_of(table)["cost"]):
        return []
    weights = cost_weights(rows)
    share = [float(cost or 0) * w / sum(weights) for w in weights]
    return balance.case_scores(balance.grades(rows) or [1.0 if r["ok"] else 0.0 for r in rows], share, [float(r["seconds"]) for r in rows], table)


def record_slices(config: Config, component: str, circs: List[Circumstance], summary: Dict[str, Any],
                  cases: List[dict], rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """The derived rows of a recorded run, one per circumstance it satisfies and has cases in (``slice:<id>``, or
    ``sample:N/slice:<id>``), appended to the results log, and the run's per-case log (written for every recorded run, because
    the leaderboard's paired test needs each case's outcome; a component with no circumstances gets no derived rows). A slice costs no model call: it is a sum over the cases the run already scored."""
    key = dict(component=component, impl=summary["impl"], cases_sha=cases_digest(component, config.evaluation),
               circumstances_sha=digest(circs) if circs else "", sample=summary["sample"])
    scores = case_balanced_scores(config, component, summary, rows) or ([] if component in config.balance else balance.grades(rows))      # with no balance they decide nothing, and the leaderboard says so
    write_per_case(config, [dict(key, case_id=str(c["id"]), heldout="yes" if c.get("heldout") else "", ok="1" if r["ok"] else "0",
                                 calls=r["calls"], tokens_in=r["tokens_in"], tokens_out=r["tokens_out"], seconds=r["seconds"],
                                 circumstances=";".join(case_circumstances(circs, c)),
                                 score=scores[i] if scores else "", gate="yes" if gate_cases.is_gate(c) else "") for i, (c, r) in enumerate(zip(cases, rows))])
    if not circs:
        return []   # no circumstances: no derived slice rows, but the per-case outcomes still support the paired test
    written = []
    for cid, found in slices(circs, cases, run_context(summary.get("model"), summary["impl"])).items():
        check_name(cid, "slice id")   # a '/' or ';' would make the row read as a whole run
        piece = slice_row(config, component, Scored(summary, cases, rows), cid, found)
        record_result(piece, config)
        written.append(piece)
    return written


def dev_and_held(cases: List[dict], rows: List[Dict[str, Any]], found: List[int]) -> Dict[str, str]:
    """The ``passed/total`` of the development cases and of the held-out cases among a slice."""
    dev = [i for i in found if not cases[i].get("heldout")]
    held = [i for i in found if cases[i].get("heldout")]
    return dict(dev=f"{sum(bool(rows[i]['ok']) for i in dev)}/{len(dev)}", heldout=f"{sum(bool(rows[i]['ok']) for i in held)}/{len(held)}")


def token_share(part: List[Dict[str, Any]], total: int, in_slice: int, in_run: int) -> float:
    """The part of a run's cost a slice carries: its share of the tokens, or of the cases when no tokens were counted."""
    return sum(r["tokens_in"] + r["tokens_out"] for r in part) / total if total else in_slice / in_run


@dataclass(frozen=True)
class Scored:
    """A scored run: its summary row, its cases and the row of each case."""
    summary: Dict[str, Any]
    cases: List[dict]
    rows: List[Dict[str, Any]]


def slice_row(config: Config, component: str, scored: Scored, cid: str, found: List[int]) -> Dict[str, Any]:
    """The derived result row of one slice: sums over the cases it holds, cost shared by token use, scored again."""
    summary, cases, rows = scored.summary, scored.cases, scored.rows
    total = (summary["tokens_in"] + summary["tokens_out"]) or 0
    part = [rows[i] for i in found]
    share = token_share(part, total, len(found), len(rows))
    piece = dict(summary, cases=len(found), passed=sum(bool(r["ok"]) for r in part), **dev_and_held(cases, rows, found),
                 model_calls=sum(r["calls"] for r in part), tokens_in=sum(r["tokens_in"] for r in part),
                 tokens_out=sum(r["tokens_out"] for r in part), seconds=round(sum(r["seconds"] for r in part), 7),
                 cli_reported_cost_usd=round(summary["cli_reported_cost_usd"] * share, 12),
                 sample=(summary["sample"] + "/" if summary["sample"] else "") + f"slice:{cid}", details="derived from the run of the same date")
    for stale_key in ("balanced", "accuracy", "cost_per_case", "seconds_per_case") + gate_cases.COLUMNS:
        piece.pop(stale_key, None)
    piece.update(gate_cases.fields([cases[i] for i in found], [cases[i] for i in found], part))   # a slice fails a gate case it holds
    credit = balance.graded_credit(part)
    piece.update(balance.balanced(piece["passed"] if credit is None else credit, piece["cases"], run_cost(config, piece, piece["model"]), piece["seconds"],
                                  config.balance.get(component)))
    return piece
