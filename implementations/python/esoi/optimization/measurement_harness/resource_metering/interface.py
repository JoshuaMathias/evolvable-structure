"""The interface of ResourceMetering: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from types import SimpleNamespace
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.optimization.measurement_harness.call_meter import read_counters
from esoi.runtime.implementation_selection.declare import implementation, solution


@solution("resource-metering", kind="event", entry="counters", example={"tokens_in": 10, "tokens_out": 5, "cost_usd": 0.01})
@runtime_checkable
class ResourceMetering(Protocol):
    """The tokens and money a provider reports for a run, as numbers."""

    def counters(self, provider: Dict[str, Any]) -> Dict[str, float]: ...


@implementation("resource-metering", "call-meter-and-run-cost")
class CallMeterAndRunCost:
    """Reads the counters a provider reports; ``CallMeter`` counts a run's calls and ``run_cost`` prices it."""

    def counters(self, provider: Dict[str, Any]) -> Dict[str, float]:
        tokens_in, tokens_out, cost_usd = read_counters(SimpleNamespace(**provider))
        return {"tokens_in": tokens_in, "tokens_out": tokens_out, "cost_usd": cost_usd}
