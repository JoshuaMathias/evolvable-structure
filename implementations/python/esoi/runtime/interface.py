"""The interface of Runtime: a function declared with ``@solution``. Importing this module runs nothing."""
from typing import Any, Dict

from esoi.runtime.implementation_selection.declare import solution


@solution("operate-esoi", kind="evaluate", example="structure-check")
def review_runtime(solution_id: str = "structure-check") -> Dict[str, Any]:
    """How a better measurement changes what runs inside other people's programs: one read-only report from each of its parts, in the order the work happens."""
