"""The interface of LabelledAnswerChecking: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import judge
from esoi.runtime.implementation_selection.declare import implementation, solution


@solution("labelled-answer-check", kind="event", entry="outcome", example={"answer": "CARD", "label": "CARD"})
@runtime_checkable
class LabelledAnswerChecking(Protocol):
    """Whether an answer is ``right``, ``wrong`` or ``empty``, beside the label of its case."""

    def outcome(self, case: Dict[str, Any]) -> str: ...


@implementation("labelled-answer-check", "labelled-cases")
class LabelledCases:
    """An answer that says what the label says is right, a missing one is empty (right where the label is empty too), and any other is wrong."""

    def outcome(self, case: Dict[str, Any]) -> str:
        return judge(case["answer"], case["label"])
