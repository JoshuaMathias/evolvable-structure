"""The dollar cost to record for a run: what the provider reported, else tokens times the configured price."""
from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence

from esoi.optimization.when_metrics_are_run.interface import SIMULATED_MODEL, price_for
from esoi.structure.intent_registry.config import Config


def run_cost(config: Config, summary: Dict[str, Any], model: Optional[str]) -> Any:
    """The dollar cost to record for a run: what the provider reported when that is more than zero, else tokens times
    the configured price of the model, else 0.0 for a run that called no model, else ``""`` (unknown, never a
    zero that reads as free). Prices are USD per million tokens, ``prices = { "model" = { input = 3.0, output = 15.0 } }``."""
    reported = float(summary.get("cli_reported_cost_usd", summary.get("cost_usd", 0.0)) or 0.0)
    if model == SIMULATED_MODEL:
        return 0.0   # a deterministic stand-in: its calls are counted, but nothing is spent
    if reported > 0:
        return reported
    if not summary.get("model_calls"):
        return 0.0
    price = price_for(config, model)
    if price is None or not (summary.get("tokens_in") or summary.get("tokens_out")):
        return ""
    return round((float(summary.get("tokens_in") or 0) * float(price.get("input", 0))
                  + float(summary.get("tokens_out") or 0) * float(price.get("output", 0))) / 1_000_000, 12)


def case_costs(config: Config, summary: Dict[str, Any], rows: Sequence[Dict[str, Any]]) -> List[Optional[float]]:
    """What each case of a run cost: what was reported for it (``cost_usd``), else its own tokens at the model's price. ``None`` for each where that doesn't add up to what the run cost, or no price
    is known: only the total is known then, and it is not shared out."""
    total = run_cost(config, summary, summary.get("model"))
    if total in ("", None):
        return [None] * len(rows)
    costs = [float(r.get("cost_usd") or 0) for r in rows]
    if total and not any(costs):
        costs = [float(run_cost(config, {"model_calls": r.get("calls"), "tokens_in": r.get("tokens_in"), "tokens_out": r.get("tokens_out")}, summary.get("model")) or 0) for r in rows]
    return list(costs) if abs(math.fsum(costs) - float(total)) <= 1e-6 * max(float(total), 1e-3) else [None] * len(rows)
