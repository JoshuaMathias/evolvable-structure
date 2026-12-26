"""The interface of ResourceMetering: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from types import SimpleNamespace
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.optimization.measurement_harness.resource_metering import access, cassette
from esoi.optimization.measurement_harness.resource_metering.access import loosening
from esoi.optimization.measurement_harness.resource_metering.call_meter import CallMeter, OfflineViolation, read_counters
from esoi.optimization.measurement_harness.resource_metering.cassette import run_cli as cassette_run_cli
from esoi.optimization.measurement_harness.resource_metering.run_cost import case_costs, run_cost
from esoi.runtime.implementation_selection.declare import implementation, solution


__all__ = ["CallMeter", "OfflineViolation", "access", "cassette", "case_costs", "cassette_run_cli", "loosening", "run_cost"]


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
