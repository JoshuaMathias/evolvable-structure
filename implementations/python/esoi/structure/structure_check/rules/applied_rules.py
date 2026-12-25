"""S70: an applied solution (a row of ``applied_solutions.csv``) applies a solution that exists, and holds only the applying intent's own words.

The record and the reasons are in ``esoi.structure.library_adoption.applied`` and ``docs/how-to/apply-a-solution-to-an-intent.md``. S70 reports, for each row,
that it has an id, an intent of this repository, a kind (``solution`` or ``measure``), and an origin (``@library/solution``, ``@esoi/solution`` or
``@intent:intent/solution``) whose chain resolves; that a pinned version is well formed; that each binding names a real parameter of the origin's interface, a
pass-down names a parameter of the containing solution, and every required parameter is bound; that ``serves_*`` ids exist in the applying intent; that an
answer exists only where the origin has an application question; and that the row copies no field the origin says (name, purpose, approach, problems, ideals ...).
It reports too an id used twice, a column the file does not define, and a metric that names a measure row serving another solution than the one it measures.
A required parameter without a value waits for its owner's answer (``esoi next`` asks), so it is to write and not wrong.
It informs of a solution that asks an application question and has no parameters: the question chooses the values of parameters, once, and never asks for an input.
An origin that cannot be read (a library not configured or not checked out) is informed, never failed, as S53 does. A waiver excuses one applied id.
"""
from __future__ import annotations

from typing import Dict, List

from esoi.terminal_text import plural
from esoi.structure.intent_registry import intents, interface_items
from esoi.structure.intent_registry.tables import read_header, stated
from esoi.structure.library_adoption import applied, stated_values
from esoi.structure.library_adoption.applied_repo import resolve_all
from esoi.structure.library_adoption.resolve import Libraries
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S70": "An applied solution (a row of `applied_solutions.csv`) names an intent of this repository, a kind (`solution` or `measure`) and an origin "
           "(`@library/solution`, `@esoi/solution`, `@intent:intent/solution`) that resolves; each binding names a real parameter of the origin, a pass-down names a "
           "parameter of the containing solution and every required parameter is bound; its `serves_*` ids exist in the applying intent; it has an answer only if the origin has "
           "an application question; it copies no field the origin says; ids are unique, columns are the file's own, and a metric names only measure rows that serve "
           "the solution it measures (waive as the applied id). An origin that cannot be read is informed, not failed. "
           "Advisory: a solution that asks an application question has parameters for the answer to choose (waive as the solution id).",
}


def header_lines(ctx: Context) -> List[str]:
    out: List[str] = []
    allowed = set(applied.COLUMNS) | set(applied.MARKS)
    for _, folder in intents.folders(ctx.config):
        path = folder / applied.FILE
        if not path.is_file():
            continue
        header = read_header(path)
        where = path.relative_to(ctx.config.root).as_posix()
        missing = [c for c in ("applied_id", "intent_id", "kind", "origin") if c not in header]
        extra = [c for c in header if c not in allowed]
        if missing:
            out.append(f"S70 {where}: missing {plural('column', missing)} {', '.join(missing)}")
        if extra:
            out.append(f"S70 {where}: {plural('column', extra)} not defined for an applied solution ({', '.join(applied.COLUMNS)}): {', '.join(extra)}; what the origin says is read from it, never stored")
    return out


def questions_without_parameters(ctx: Context) -> List[str]:
    """A question a solution states itself although there is nothing for the answer to choose. One it inherits is its parent's to correct."""
    out: List[str] = []
    for row in ctx.registry.every_solution():
        sid, asked = row.get("solution_id", ""), (stated(row).get("application_question") or "").strip()
        if asked and asked.lower().rstrip(".") not in ("none", "n/a") and interface_items.parse(row.get("parameters", "")) == [] and not (row.get("adopts") or "").strip() and not ctx.waived("S70", sid):
            out.append(f"S70 {sid}: it asks \"{' '.join(asked.split())}\" when it is applied, but it has no parameters for the answer to choose. Next: add the parameter the question chooses, or, if it asks for "
                       "something given at each use, explain that among the inputs and empty the question")
    return out


def run(ctx: Context) -> List[str]:
    ctx.advisory.extend(questions_without_parameters(ctx))
    if not ctx.registry.applied:
        return header_lines(ctx)
    found = header_lines(ctx)
    intents_by_id = {i.intent_id: i for i in intents.discover(ctx.config)}
    seen: Dict[str, int] = {}
    for row in ctx.registry.applied:
        seen[row.get("applied_id", "")] = seen.get(row.get("applied_id", ""), 0) + 1
    for each in resolve_all(Libraries(ctx.config), ctx.registry, intents_by_id):
        key = each.applied_id
        if ctx.waived("S70", key):
            continue
        intent_id = str(each.row.get("intent_id") or "")
        stated_there = stated_values.of_row(ctx.config.root, ctx.registry, each.row)      # a value the project states elsewhere is not missing here
        problems = [p for p in each.problems if p not in {f"{applied.UNBOUND}{name!r}" for name in stated_there}]
        if intent_id and intent_id not in intents_by_id:
            problems.append(f"its intent {intent_id!r} is not an intent of this repository")
        if key and seen.get(key, 0) > 1:
            problems.append("its id is used by more than one applied row")
        for line in problems:
            soft = line.startswith("its origin does not resolve") and each.unresolved
            (ctx.advisory if soft else found).append(f"S70 {key or '?'}: {line}")
    rows = ctx.registry.applied
    for metric in ctx.registry.metrics:
        found += [f"S70 {metric.get('metric_id', '')}: {line}" for line in applied.metric_measure_problems(metric, rows) if not ctx.waived("S70", metric.get("metric_id", ""))]
    return found


READS = None   # reads other repositories (the libraries an origin names) and the installed package: always runs
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
