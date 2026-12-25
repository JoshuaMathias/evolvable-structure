"""The interface of StructureChecking: a Protocol declared with ``@solution``, and the arms this solution ships beside it. Importing this module runs nothing."""
from pathlib import Path
from typing import List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.registry import load_project
from esoi.structure.structure_check.rules.beside_rules import distance  # noqa: F401  (re-exported: other units call this unit through its interface)
from esoi.structure.structure_check.check import check as check_check, check_all, check_report, run_cli as check_run_cli, run_cli_without_code as check_run_cli_without_code, write_docs
from esoi.structure.structure_check.hygiene import HygieneError, allowances_from, run_cli as hygiene_run_cli, say_shapes as hygiene_say_shapes
from esoi.structure.structure_check.check import build_context
from esoi.structure.structure_check.rules.structure_quality_rules import assess_path, compare_refs

__all__ = ["HygieneError", "StructureChecking", "allowances_from", "assess_path", "build_context", "check_all", "check_check", "check_report", "check_run_cli", "check_run_cli_without_code", "coherence_check", "compare_refs", "distance", "hygiene_run_cli", "hygiene_say_shapes", "write_docs"]


@solution("structure-check", kind="evaluate", entry="check", example=".")
@runtime_checkable
class StructureChecking(Protocol):
    """What fails in a project's specifications and code against the rules, one line each: empty when ``esoi check`` says ok, which also lists what is only not written yet."""

    def check(self, project: str) -> List[str]: ...


@implementation("structure-check", "rule-script")
class RuleScript:
    """Every built-in and plugin rule over the project's specifications and files (``esoi check``)."""

    def check(self, project: str) -> List[str]:
        from esoi.structure.structure_check import check as check_module, to_write
        from esoi.structure.intent_registry import config as config_module
        config = config_module.load(Path(project))
        return to_write.divided(check_module.check(config), to_write.is_complete(config))[0]
