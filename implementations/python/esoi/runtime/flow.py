"""The flow of Runtime: how a better measurement changes what runs inside other people's programs. Each line is a call of a solution, in the order the work happens."""
from typing import Any, Dict

from esoi.runtime.assemble_by_name.interface import implementation_names
from esoi.runtime.consumer_check.interface import known_ids
from esoi.runtime.implementation_selection.declare import implementation
from esoi.runtime.implementation_selection.interface import choose_implementation
from esoi.structure.intent_registry import intents


@implementation("operate-esoi", "runtime")
def runtime_flow(solution_id: str = "structure-check") -> Dict[str, Any]:
    with intents.session():    # the specification folders are found once for the whole review
        return {
            "implementation-selection": choose_implementation(solution_id),
            "assemble-by-name": implementation_names(solution_id),
            "consumer-check": known_ids("esoi"),
        }
