"""The interface of Weighing: a Protocol declared with ``@solution`` and the three arms this solution ships. Importing this module runs nothing."""
import json
from pathlib import Path
from typing import Any, Dict, Mapping, Protocol, Sequence, runtime_checkable

from esoi.optimization.measurement_harness.weighing import framework_judged, priorities_to_weights, outcome_fitted, stated_priorities
from esoi.runtime.implementation_selection.declare import implementation, solution

ROOT_MODEL = "claude-sonnet-5-5"   # root judgements are kept and read by everything after them, so they are not left to the cheapest model

__all__ = ["priorities_to_weights", "outcome_fitted", "stated_priorities"]


@solution("weighing-metric-parts", kind="event", entry="weigh",
          example={"parts": ["accuracy", "cost", "time"],
                  "evidence": {"ideal_ids": ["i1", "i2"], "serves": {"accuracy": ["i1", "i2"], "cost": ["i2"], "time": ["i1"]}}})
@runtime_checkable
class Weighing(Protocol):
    """The weights, summing to 1, with the source that says how they were decided, for the named parts of a solution's metric."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]: ...


@implementation("weighing-metric-parts", "stated-priorities")
class StatedPriorities:
    """The owner's pairwise comparisons (or rank) of the parts, turned into weights with a consistency check."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
        return stated_priorities.weigh(parts, evidence)


@implementation("weighing-metric-parts", "priorities-to-weights")
class PrioritiesToWeights:
    """Weights from how many of the solution's ideals each part serves."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
        return priorities_to_weights.weigh(parts, evidence)


@implementation("weighing-metric-parts", "outcome-fitted")
class OutcomeFitted:
    """Weights fitted from recorded results against a real outcome."""

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
        return outcome_fitted.weigh(parts, evidence)


@implementation("weighing-metric-parts", "framework-judged")
class FrameworkJudged:
    """The interpretive framework of the call judges the structure of the parts (which stand alone, which are grouped, which differences are known and on what basis), through Apply philosophy; code shares weight equally among siblings at each node."""

    ENVIRON = {"command": "ESOI_MODEL_COMMAND", "model": "ESOI_MODEL"}
    ENVIRON_REQUIRED = ("command",)

    def __init__(self, command: str = "", model: str = ""):
        self.command, self.model = command, model

    def weigh(self, parts: Sequence[str], evidence: Mapping[str, Any]) -> Dict[str, Any]:
        import importlib
        from esoi.runtime.implementation_selection import declare
        importlib.import_module("esoi.standards.apply_philosophy.interface")
        judge = declare.resolve("apply-philosophy", scope="esoi")(command=self.command, model=self.model)
        return framework_judged.weigh(parts, evidence, judge.apply, self.roots(judge))

    def roots(self, judge: Any) -> list:
        """The root judgements the structure follows, under the call's framework: the recorded ones when it is the framework they were recorded under,
        otherwise Apply philosophy's judgements of the same decisions on the stronger model, kept under the new framework's fingerprint."""
        from esoi.runtime.implementation_selection import call_context
        recorded = json.loads(Path(__file__).with_name("derived_judgements.json").read_text(encoding="utf-8"))
        held = call_context.framework()
        if held["fingerprint"] == recorded["framework"]:
            return [recorded["judgements"][key]["judgement"] for key in framework_judged.ROOTS]
        found = framework_judged.derive(judge, recorded["judgements"], framework_judged.ROOTS, ROOT_MODEL, replaced=[r["id"] for r in held.get("replaced", [])])
        return [found[key]["judgement"] for key in framework_judged.ROOTS]
