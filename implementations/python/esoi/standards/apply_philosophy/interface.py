"""The interface of Apply philosophy: a Protocol declared with ``@solution`` and the arm this solution ships. Importing this module runs nothing."""
import json
from typing import Any, Dict, Mapping, Optional, Protocol, runtime_checkable

from esoi.runtime.implementation_selection import call_context
from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.runtime.reuse_outputs import reuse
from esoi.standards.apply_philosophy import upstream
from esoi.standards.interpret_philosophy import framework as shape, model_call

__all__ = ["ApplyPhilosophy", "SYSTEM"]

SYSTEM = (
    "You judge one decision as the interpretive framework below would, and you name the assumptions the judgement rests on. Follow the "
    "framework's own words: a judgement follows from the assumptions it applies and from nothing the framework does not say. Where the framework "
    "states nothing that bears on the decision, say so in the judgement. Name only assumptions that change the judgement. Do not use em dashes "
    "in any text you write.\n"
    'Reply with one JSON object: {"judgement": "<the judgement, in the form the decision asks for>", "assumptions_applied": '
    '[{"id": "<assumption id from the framework>", "how": "<one sentence on how it decides the judgement>"}]}.')


@solution("apply-philosophy", kind="event", entry="apply",
          example={"decision": "How should options with no known difference share weight?", "solution": "weighing-metric-parts"})
@runtime_checkable
class ApplyPhilosophy(Protocol):
    """A judgement for a decision, traced to the framework's assumptions it rests on."""

    def apply(self, decision: str, solution: str = "", framework: Optional[Mapping[str, Any]] = None, model: str = "") -> Dict[str, Any]: ...

    def upstream(self, record: Mapping[str, Any], decision: str = "", solution: str = "", framework: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]: ...


@implementation("apply-philosophy", "model-judge")
class ModelJudge:
    """A cheap pinned model reads the framework (the call's, unless one is passed) and the decision, and answers with a judgement and the assumptions it applies. A judgement is kept under the framework's fingerprint, so changing an assumption recomputes it."""

    ENVIRON = {"command": "ESOI_MODEL_COMMAND", "model": "ESOI_MODEL"}
    ENVIRON_REQUIRED = ("command",)   # a caller with its own model call builds the arm directly: esoi.resolve("apply-philosophy")(provider=...)

    def __init__(self, command: str = "", model: str = "", directory: str = "", provider: Any = None):
        """``provider`` is any object with ``answer(messages, model, system)`` (a caller's own model call, such as an application's cheap tier, built as ``esoi.resolve("apply-philosophy")(provider=...)``); without one the ``ESOI_MODEL_COMMAND`` provider is used."""
        self.command, self.model, self.directory, self.provider = command, model, directory, provider

    def apply(self, decision: str, solution: str = "", framework: Optional[Mapping[str, Any]] = None, model: str = "") -> Dict[str, Any]:
        """``model`` names a stronger model for a root judgement that is kept and read by everything after it; ordinary served calls use the pinned cheap one."""
        held = dict(framework) if framework else call_context.framework()
        model = model_call.model_of(model or self.model)
        kept = reuse.call("apply-philosophy", {"decision": decision, "solution": solution},
                          {"framework": held["fingerprint"], "model": model}, reuse.version_of(ModelJudge, SYSTEM),
                          lambda: self.judge(held, decision, solution, model), directory=self.directory)
        return {**kept["outputs"], "reused": kept["reused"], "framework": held["fingerprint"], "model": model}

    def upstream(self, record: Mapping[str, Any], decision: str = "", solution: str = "", framework: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
        """The chain upstream of a recorded judgement (application, judgement, assumptions applied, framework) and a question naming what the owner could change; no model call."""
        return upstream.review(record, dict(framework) if framework else call_context.framework(), decision, solution)

    def judge(self, held: Mapping[str, Any], decision: str, solution: str, model: str) -> Dict[str, Any]:
        user = f"{shape.render(held)}\n\nSolution the decision is for: {solution or '(none named)'}\nDecision: {decision}"
        found = model_call.ask_json(self.provider or model_call.provider_from(self.command), model, SYSTEM, user)
        known = {a["id"] for a in held["assumptions"]}
        applied = [a for a in found.get("assumptions_applied", []) if a.get("id") in known]
        said = found.get("judgement", "")
        return {"judgement": (said if isinstance(said, str) else json.dumps(said, ensure_ascii=False)).strip(), "assumptions_applied": applied}
