"""ALTERNATIVE labelled-cases: each answer of a function is held against the label of its case, and is right, wrong or empty.

The cases are a CSV file, one column of which holds the label. ``esoi compare`` uses this for two functions without any setup, and ``labelled`` gives the ``score.py`` of a component the same check, so
that what was compared once is measured the same way when it is kept."""
from __future__ import annotations

import inspect
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

RIGHT, WRONG, EMPTY = "right", "wrong", "empty"
NOT_INPUT = ("id", "gate", "heldout", "stratum")      # columns that say something about the case, unless a function asks for one by name


@dataclass(frozen=True)
class Labels:
    """How a file of cases is read and its answers judged: the column with the label, the columns that go to the function (default: found by its parameters), and what an empty answer is worth
    beside a wrong one (0) and a right one (1); without it an empty answer counts as wrong does."""
    path: Path
    expected: str
    given: Tuple[str, ...] = ()
    empty: Optional[float] = None

    def cases(self) -> List[Dict[str, Any]]:
        """The cases of the file; ``SetupError`` names the line or the column that can't be used."""
        from esoi.optimization.leaderboard import gate_cases
        from esoi.optimization.measurement_harness.case_loading import case_rows
        from esoi.optimization.measurement_harness.run_errors import SetupError
        rows = case_rows(self.path, self.path.name, needs_id=False)
        if not rows:
            raise SetupError(f"{self.path.name} has no cases")
        columns = [c for c in rows[0] if c]
        for column in (self.expected, *self.given):
            if column not in columns:
                raise SetupError(f"{self.path.name} has no column {column!r}; it has {', '.join(columns)}")
        out, seen = [], {}
        for row in rows:
            inputs = {c: row[c] or "" for c in columns if c != self.expected}
            name = row.get("id") or " | ".join(inputs[c] for c in self.shown(columns)) or "(nothing)"
            seen[name] = seen.get(name, 0) + 1
            out.append({"id": name if seen[name] == 1 else f"{name} ({seen[name]})", "args": inputs, "expect": (row[self.expected] or "").strip(), "gate": gate_cases.is_gate(row),
                        "heldout": (row.get("heldout") or "").strip().lower() == "yes"})
        return out

    def shown(self, columns: List[str]) -> List[str]:
        """The columns that are the input of a case, for a person."""
        return list(self.given) or [c for c in columns if c != self.expected and c not in NOT_INPUT]

    def call(self, fn: Callable, inputs: Dict[str, str]) -> Any:
        """What the function answers for one case."""
        positional, named = self.arguments(fn, inputs)
        return fn(*positional, **named)

    def arguments(self, fn: Callable, inputs: Dict[str, str]) -> Tuple[List[str], Dict[str, str]]:
        """How a case is handed over: the columns named with ``given`` in their order, else the columns called as the parameters are, else the only column there is."""
        from esoi.optimization.measurement_harness.run_errors import SetupError
        if self.given:
            return [inputs[c] for c in self.given], {}
        taken = [p for p in inspect.signature(fn).parameters.values() if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD, p.KEYWORD_ONLY)]
        needed = [p.name for p in taken if p.default is p.empty]
        left = self.shown(list(inputs))
        if needed and all(name in inputs for name in needed):
            return [], {p.name: inputs[p.name] for p in taken if p.name in inputs}
        if len(needed or taken[:1]) == 1 and len(left) == 1:
            return [inputs[left[0]]], {}
        raise SetupError(f"{fn.__name__} takes {', '.join(needed) or 'nothing'}, and {self.path.name} has {', '.join(left) or 'no other column'}: say which columns to give it, in order, with --input {','.join(left) or 'COLUMN'}")

    def worth(self, outcome: str) -> float:
        return 1.0 if outcome == RIGHT else (self.empty or 0.0) if outcome == EMPTY else 0.0


def judge(answer: Any, expect: str) -> str:
    """Whether an answer is right, wrong or empty. Where no answer is expected, an empty one is right."""
    said = as_text(answer)
    if said == expect or is_number(answer) and same_number(answer, expect):
        return RIGHT
    return WRONG if said else EMPTY


def as_text(answer: Any) -> str:
    return "" if answer is None else str(answer).strip()


def is_number(answer: Any) -> bool:
    return isinstance(answer, (int, float)) and not isinstance(answer, bool)


def same_number(answer: Any, expect: str) -> bool:
    try:
        return float(answer) == float(expect)
    except ValueError:
        return False


def labelled(score_file: str, cases: str, expected: str, empty: Optional[float] = None, given: Tuple[str, ...] = ()) -> Tuple[Callable, Callable, Callable, Callable]:
    """``load_cases, score_case, adapt, aggregate`` for the ``score.py`` of a component, whose ``__file__`` is ``score_file`` and from whose folder ``cases`` is found."""
    labels = Labels(Path(score_file).parent / cases, expected, given, empty)

    def score_case(fn: Callable, case: Dict[str, Any]) -> Dict[str, Any]:
        answer = fn("label", case["args"])
        outcome = judge(answer, case["expect"])
        return {"ok": outcome == RIGHT, "got": as_text(answer), "note": f"{outcome}: expected {case['expect'] or 'nothing'}, got {as_text(answer) or 'nothing'}", **({} if empty is None else {"score": labels.worth(outcome)})}

    def adapt(target: Callable, meter: Any) -> Callable:
        return lambda kind, inputs: labels.call(target, inputs)

    def aggregate(rows: List[Dict[str, Any]]) -> Dict[str, int]:
        said = [str(row.get("note") or "").partition(":")[0] for row in rows]
        return {outcome: said.count(outcome) for outcome in (RIGHT, WRONG, EMPTY)}

    return labels.cases, score_case, adapt, aggregate
