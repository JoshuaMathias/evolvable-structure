"""The interface of SpecificationCorrecting: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.registry import load_project
from esoi.understanding.specification_correction import record_page_commands as record_commands
from esoi.understanding.specification_correction import record_page_sync as record_sync

__all__ = ["SpecificationCorrecting", "record_commands", "record_sync"]


@solution("specification-correction", kind="evaluate", entry="pending", example=".")
@runtime_checkable
class SpecificationCorrecting(Protocol):
    """The corrections a person made that are not yet in the specifications, and the pages that no longer show them as they are."""

    def pending(self, project: str) -> List[str]: ...


@implementation("specification-correction", "records_page")
class EditablePage:
    """One page per folder that shows every specification as a document; a field edited on it is written into that field alone, merged with any change made elsewhere."""

    def pending(self, project: str) -> List[str]:
        config, registry = load_project(project)
        return record_sync.problems_of(record_sync.plans(config, registry), config)
