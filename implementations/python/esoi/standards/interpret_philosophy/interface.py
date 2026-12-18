"""The interface of Interpret philosophy: a Protocol declared with ``@solution`` and the two arms this solution ships. Importing this module runs nothing."""
from typing import Any, Dict, Mapping, Optional, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.runtime.reuse_outputs import reuse
from esoi.standards.interpret_philosophy import framework, model_call

__all__ = ["InterpretPhilosophy", "framework", "model_call"]

JUDGE = (
    "You decide whether a person's stated assumptions contradict the author's assumptions. Two assumptions contradict only when both cannot "
    "hold in the same judgement. A person's assumption that adds something, narrows something or says nothing about an author's assumption "
    "contradicts nothing. Weigh only what is written. Do not use em dashes in any text you write.\n"
    'Reply with one JSON object: {"contradictions": [{"person": "<person assumption id>", "author": ["<author assumption id>"], "reason": "<one sentence>"}]}. '
    'Reply {"contradictions": []} when nothing contradicts.')


@solution("interpret-philosophy", kind="event", entry="interpret", example={"person_layer": None})
@runtime_checkable
class InterpretPhilosophy(Protocol):
    """One interpretive framework from a philosophy and its assumptions: the author's layer, and a person's layer where there is one."""

    def interpret(self, person_layer: Optional[Mapping[str, Any]] = None, philosophy: Optional[Mapping[str, Any]] = None,
                  assumptions: Optional[Any] = None) -> Dict[str, Any]: ...


def author_layer(philosophy: Optional[Mapping[str, Any]], assumptions: Optional[Any]) -> Dict[str, Any]:
    """The base layer: the author's framework, with a philosophy and assumptions the caller passes in place of the author's own."""
    base = framework.author_framework()
    if philosophy:
        base["philosophy"] = dict(philosophy)
    if assumptions is not None:
        base["assumptions"] = [dict(a) for a in assumptions]
    base["fingerprint"] = framework.fingerprint(base)
    return base


@implementation("interpret-philosophy", "author-layer")
class AuthorLayer:
    """The author's framework as it is: no person's layer, so nothing can contradict it and no model is called."""

    def interpret(self, person_layer: Optional[Mapping[str, Any]] = None, philosophy: Optional[Mapping[str, Any]] = None,
                  assumptions: Optional[Any] = None) -> Dict[str, Any]:
        if person_layer:
            raise ValueError("author-layer merges no person's layer: deciding which assumptions contradict is a judgement, use judged-merge")
        return author_layer(philosophy, assumptions)


@implementation("interpret-philosophy", "judged-merge")
class JudgedMerge:
    """A person's layer merged over the author's: a cheap pinned model decides which of the author's assumptions the person's contradict, and only those are replaced."""

    ENVIRON = {"command": "ESOI_MODEL_COMMAND", "model": "ESOI_MODEL"}
    # the command is needed only when a layer is merged; with none this arm calls no model, so it is not required to build it

    def __init__(self, command: str = "", model: str = "", directory: str = ""):
        self.command, self.model, self.directory = command, model, directory

    def interpret(self, person_layer: Optional[Mapping[str, Any]] = None, philosophy: Optional[Mapping[str, Any]] = None,
                  assumptions: Optional[Any] = None) -> Dict[str, Any]:
        base = author_layer(philosophy, assumptions)
        if not person_layer:
            return base
        layer = framework.normalize_layer(person_layer)
        if layer.get("fingerprint"):
            return layer
        model = model_call.model_of(self.model or model_call.FOUNDATIONAL_MODEL)
        inputs = {"base": base["fingerprint"], "layer": layer}
        kept = reuse.call("interpret-philosophy", inputs, {"model": model}, reuse.version_of(JudgedMerge, framework),
                          lambda: self.decide(base, layer, model), directory=self.directory)
        return framework.merge(base, layer, kept["outputs"])

    def decide(self, base: Mapping[str, Any], layer: Mapping[str, Any], model: str) -> Dict[str, Any]:
        """``{person assumption id: [author assumption ids it contradicts]}`` as the model judges."""
        user = ("Author's assumptions:\n" + "\n".join(f"[{a['id']}] ({a['kind']}) {a['text']}" for a in base["assumptions"]) +
                "\n\nPerson's assumptions:\n" + "\n".join(f"[{a['id']}] ({a['kind']}) {a['text']}" for a in layer["assumptions"]))
        found = model_call.ask_json(model_call.provider_from(self.command), model, JUDGE, user)
        mine = {a["id"] for a in layer["assumptions"]}
        ours = {a["id"] for a in base["assumptions"]}
        return {c["person"]: [x for x in c.get("author", []) if x in ours] for c in found.get("contradictions", []) if c.get("person") in mine}
