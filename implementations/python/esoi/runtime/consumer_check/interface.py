"""The interface of Verify dependent systems: a function declared with ``@solution``, and its implementation beside it. Importing this module runs nothing."""
from typing import Any, Dict

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.runtime.consumer_check import consumer
from esoi.runtime.consumer_check.consumer import Options  # noqa: F401  (re-exported: other units call this unit through its interface)
from esoi.runtime.consumer_check.consumer import cases_hash, check_consumer
from esoi.runtime.consumer_check.follow import run_cli

__all__ = ["known_ids", "Options", "cases_hash", "check_consumer", "run_cli"]


@solution("consumer-check", kind="event", example="esoi")
def known_ids(library: str) -> Dict[str, Any]:
    """The solution ids a consumer's registry may name for a library: how many the library defines."""


@implementation("consumer-check", "consumer-command")
def ids_from_specifications(library: str) -> Dict[str, Any]:
    """Read from the library's own specifications, or from its selection snapshot."""
    from esoi.runtime.consumer_check import consumer
    ids, full = consumer.known_solution_ids(consumer.Options(library=library))
    return {"solutions": len(ids), "from_records": full}
