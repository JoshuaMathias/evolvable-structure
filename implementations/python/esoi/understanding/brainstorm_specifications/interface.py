"""The interface of BrainstormSpecifications: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
import csv
from pathlib import Path
from typing import Dict, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["BrainstormSpecifications"]
MARK = "Exists to answer:"
TYPES = ("problem", "ideal", "solution", "implementation")


@solution("brainstorm-specifications", kind="evaluate", entry="questions", example=".")
@runtime_checkable
class BrainstormSpecifications(Protocol):
    """The question each specification type exists to answer, read from the template data by the type, which the brainstorm of that type's candidates answers."""

    def questions(self, project: str) -> Dict[str, str]: ...


@implementation("brainstorm-specifications", "propose-from-context")
class TemplateQuestion:
    """Reads each type's question from the template data (``esoi_template.csv``), so it is never restated here."""

    def questions(self, project: str) -> Dict[str, str]:
        path = Path(__file__).resolve().parents[2] / "data" / "esoi_template.csv"
        with open(path, newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        found: Dict[str, str] = {}
        for row in rows:
            if row.get("entity") in TYPES and row.get("field_key") == "definition" and MARK in (row.get("question") or ""):
                found[row["entity"]] = row["question"].split(MARK, 1)[1].strip()
        return found
