"""Forcing a run past a guard answers that guard's own question. Each guard is a solution here and its ``application_question`` is what is asked,
so that whoever overrides it sees first whether something else should be done. ``--force "GUARD: answer"`` is given once for each guard passed."""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Any, Dict

GUARDS = ('skip-a-tier', 'run-past-the-ceiling', 'run-despite-a-public-result', 'run-past-unsolved-failures', 'repeat-settled-cases')


def question(guard: str) -> str:
    with open(Path(__file__).with_name("solutions.csv"), newline="", encoding="utf-8") as found:
        return next(row["application_question"] for row in csv.DictReader(found) if row["solution_id"] == guard)


def answers(force: Any) -> Dict[str, str]:
    """``{guard: answer}`` from the ``--force`` values; one that names no guard or gives no answer raises."""
    found: Dict[str, str] = {}
    for text in [force] if isinstance(force, str) else force or []:
        guard, _, answer = " ".join(str(text).split()).partition(":")
        if guard not in GUARDS or not answer.strip():
            raise ValueError(f'--force needs a reason, as "GUARD: your answer to its question", where GUARD is one of {", ".join(GUARDS)}; not "{text}"')
        found[guard] = answer.strip()
    return found


def ask(guard: str) -> str:
    return (f'To run anyway, answer: "{question(guard)}" with --force "{guard}: your answer". '
            "If the answer points to something else to do, do that instead")
