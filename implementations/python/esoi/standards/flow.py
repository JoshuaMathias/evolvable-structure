"""The flow of Standards: how the author's design decisions reach the framework. It calls the one-line entry of each part."""
from dataclasses import dataclass
from typing import Any, Dict

from esoi.runtime.assemble_by_name.lazy_need import Lazy
from esoi.runtime.implementation_selection.declare import implementation
from esoi.standards.interface import Standards  # noqa: F401  (the interface this flow implements)
from esoi.standards.the_standard.interface import TheStandard


@implementation("design-framework", "standards")
@dataclass
class StandardsFlow:
    """Hands the call to each part of Standards in turn and gathers what each reports; the parts are typed needs, so each one can be replaced
    without changing this flow."""

    the_standard: Lazy[TheStandard]

    def review(self, project: str) -> Dict[str, Any]:
        return {"the-standard": self.the_standard.describe(project)}
