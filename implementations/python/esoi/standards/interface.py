"""The interface of Standards: a Protocol declared with ``@solution``. Importing this module runs nothing."""
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import solution


@solution("design-framework", kind="evaluate", entry="review", example=".")
@runtime_checkable
class Standards(Protocol):
    """What the framework's design decisions are: one read-only report from each of its parts, in the order the work happens."""

    def review(self, project: str) -> Dict[str, Any]: ...
