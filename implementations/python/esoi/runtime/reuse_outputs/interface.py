"""The interface of Reuse unchanged outputs: a Protocol declared with ``@solution`` and the arm this solution ships. Importing this module runs nothing."""
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.runtime.reuse_outputs import reuse

__all__ = ["ReuseOutputs", "reuse"]


@solution("reuse-outputs", kind="event", entry="lookup",
          example={"solution_name": "demo", "call_inputs": {"x": 1}, "call_parameters": {}, "implementation_version": "v1"})
@runtime_checkable
class ReuseOutputs(Protocol):
    """The output kept for a solution's inputs, parameters and implementation version, and whether it was reused."""

    def lookup(self, solution_name: str, call_inputs: Any, call_parameters: Any, implementation_version: str, keep: str = "always") -> Dict[str, Any]: ...


@implementation("reuse-outputs", "json-file-store")
class JsonFileStore:
    """Outputs kept in one JSON file under the project, keyed by solution, inputs and parameters, each with its implementation version."""

    def __init__(self, directory: str = ""):
        self.directory = directory

    def lookup(self, solution_name: str, call_inputs: Any, call_parameters: Any, implementation_version: str, keep: str = "always") -> Dict[str, Any]:
        return reuse.lookup(solution_name, call_inputs, call_parameters, implementation_version, keep, self.directory)
