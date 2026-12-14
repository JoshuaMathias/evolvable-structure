"""S64, advisory: a selected implementation says where it exists.

The template's ``artifacts`` field is optional because an implementation may be only an idea, or a specification a person writes by hand. An implementation
that a solution has selected is in use, so it is expected to say where it exists (a code file, a document, a service, a URL, or in words where it is
applied). An empty field is information, never a failure: the finding says "no artifacts yet" and asks for the places, and it is waived by the implementation id.
"""
from __future__ import annotations

from typing import List

from esoi.structure.intent_registry import artifacts
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S64": "Advisory: a selected implementation lists its artifacts. An implementation a solution has selected that has no `artifacts` yet (no code, "
           "document, service, URL or description of where it is applied) is informed; an unselected idea may leave it empty (waive as the implementation id).",
}


def run(ctx: Context) -> List[str]:
    if ctx.config.is_disabled("S64"):
        return []
    for solution in ctx.registry.every_solution():
        chosen = (solution.get("selected") or "").strip()
        sid = solution.get("solution_id", "")
        if not chosen:
            continue
        row = next((r for r in ctx.registry.implementations if r.get("solution_id") == sid
                    and r.get("implementation_id") in (chosen, f"{sid}:{chosen}")), None)
        if row is None or "artifacts" not in row or artifacts.parse(row["artifacts"]) or ctx.waived("S64", row["implementation_id"]):
            continue
        ctx.advisory.append(f"S64 {row['implementation_id']}: no artifacts yet, and it is the selected implementation of {sid}; next: list where it exists "
                            "(a code file or `file::Symbol`, a document, a URL, a command, or in words where it is applied)")
    return []


READS = frozenset({"records", "config"})   # artifacts: implementation specifications only
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
