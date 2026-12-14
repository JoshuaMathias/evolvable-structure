"""The interface of StructureBudgeting: a Protocol declared with ``@solution``, and the arms this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.registry import load_project
from esoi.structure.intent_registry.interface import counted

__all__ = ["StructureBudgeting"]


@solution("structure-budget", kind="event", entry="describe", example=".")
@runtime_checkable
class StructureBudgeting(Protocol):
    """What the structure costs the project now: its rules and its waivers."""

    def describe(self, project: str) -> Dict[str, Any]: ...


def elements_of(rules: Dict[str, str], waivers: List[Dict[str, str]]) -> List[Dict[str, Any]]:
    """One entry per element of the structure that is a rule: its id, its statement, and the exceptions made to it, each with the reason
    given (``reasonless`` counts those that give none). A rule is one element, a waiver an exception to it."""
    out: List[Dict[str, Any]] = []
    for rule, statement in rules.items():
        held = [w for w in waivers if (w.get("rule") or "").strip() == rule]
        out.append({"element": f"rule {rule}", "statement": statement, "exceptions": len(held),
                    "reasonless": sum(not (w.get("reason") or "").strip() for w in held)})
    return out


@implementation("structure-budget", "written-weighing-rule")
class WrittenWeighingRule:
    """The rules and waivers counted, and each rule listed with the exceptions made to it, so each can be weighed against what it catches.

    Whether an element returns its cost is the owner's estimate under this arm (its disadvantage), so the report does not state it:
    it lists what is observable, an exception that gives no reason being the one fact that already says an element is not weighed."""

    def describe(self, project: str) -> Dict[str, Any]:
        from esoi.structure.structure_check import rules as rule_modules
        cfg, found = load_project(project)
        rules = rule_modules.summaries(cfg)
        elements = elements_of(rules, found.waivers)
        return {"rules": len(rules), "waivers": len(found.waivers), "elements": elements,
                "reasonless_waivers": sum(e["reasonless"] for e in elements) + sum(
                    not (w.get("reason") or "").strip() for w in found.waivers if (w.get("rule") or "").strip() not in rules)}
