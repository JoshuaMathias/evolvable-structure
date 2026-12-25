"""Rules S60, S61 and S69. S60: a finding or candidate rated against a solution that has recorded results cites those results, and is about
one solution. S61: a knowledge item has a source and stays current (``esoi.understanding.solution_consideration.knowledge.problems``).

The files are the ones ``[[consider.records]]`` in the configuration declares with ``kind = "finding"`` or ``"candidate"``
(``esoi.understanding.solution_consideration.network_specs``). A row reaches a solution through its solution column, or through a
candidate that is one of the solution's implementations. Two failures:

* the row reaches a solution whose metric has recorded results, and it neither fills the declared ``results`` column nor names the
  results log (``esoi/results.csv`` or whatever ``results`` is set to): a rating made without the measurements already held;
* the row reaches more than one solution: each solution gets its own consideration, so a candidate is one row per solution;
* the file has no column that names the solution: a row can then be tied to a solution only through its candidate.

A waiver excuses one key: the row's id (or the file's path for the missing column).

S69: when ``[consider] solutions`` names a file (this repository: ``esoi/considerations.csv``), every solution, a measuring solution included, has a row there
recording how it was considered when it was new: the existing solutions and the more foundational ones that could exist, as Find an applicable solution, in
the implementation the repository adopted, returned them (ESOI specifies its interface and measure, not how candidates are ordered), and what was decided. A solution with no row is a new one
written without that consideration. A row with ``status`` ``predates`` records only that the solution existed before the file did.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from esoi.terminal_text import amount
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S60": "A finding or candidate in a file `[[consider.records]]` declares is about one solution, and when that solution has recorded "
           "results it cites them (its `results` column, or the results log named in its text); the file has a column naming the solution; "
           "and a number in its rating, score, confidence or probability column is a value the file's declared `scale` defines, never a "
           "number whose meaning nothing defines (waive as the row id, or the file path).",
    "S61": "A knowledge item (knowledge.csv) has a source, a known kind, status and solution; an active item is not past its expiration, and "
           "one sourced on a result is re-confirmed when a newer result of that arm departs from it (waive as the knowledge id).",
    "S69": "Every solution, a measuring solution included, has a consideration record in the file `[consider] solutions` names: the existing solutions and the more "
           "foundational ones that could exist, found by Find an applicable solution (in the implementation the repository adopted; ESOI specifies only its interface and measure), and the decision: a new solution (with why none fits), a measuring solution applied with parameters, or a solution placed beneath "
           "an existing one (waive as the solution id). Off when no file is named.",
}

CONSIDERATION_COLUMNS = ("solution_id", "status", "considered_on", "candidates", "more_foundational", "decision", "reason")
DECISIONS = ("new", "applies:", "beneath:")


def measured_solutions(ctx: Context) -> Dict[str, str]:
    """``{solution id: a short account of its recorded results}`` for every solution whose metric's component has rows in the log."""
    from esoi.structure.intent_registry.registry import harness_arms
    from esoi.structure.intent_registry.tables import ids
    out: Dict[str, str] = {}
    for metric in ctx.registry.metrics:
        for component, _ in harness_arms(ctx.config, metric.get("command", "")):
            arms = ctx.history.get(component, {})
            if not arms:
                continue
            account = f"{amount(sum(len(r) for r in arms.values()), 'row')} of {component}"
            for sid in ids(metric.get("solution_ids", "")):
                out.setdefault(sid, account)
    return out


def knowledge_lines(ctx: Context) -> List[str]:
    from esoi.understanding.solution_consideration import knowledge
    return [f"S61 {key}: {problem}" for key, problem in knowledge.problems(ctx.config, ctx.registry, ctx.history) if not ctx.waived("S61", key)]


def run(ctx: Context) -> List[str]:
    return finding_lines(ctx) + knowledge_lines(ctx) + record_lines(ctx)


def record_lines(ctx: Context) -> List[str]:
    """S69: each solution has a consideration record, and a record of a new solution names its candidates and a decision."""
    named = (getattr(ctx.config, "consider", {}) or {}).get("solutions", "")
    if not named:
        return []
    from esoi.structure.intent_registry.tables import ids, read_csv
    from esoi.structure.intent_registry.measuring import measuring_set
    path = ctx.root / named
    if not path.is_file():
        return [f"S69 {named}: the file `[consider] solutions` names does not exist; every new solution needs a consideration record in it "
                f"(columns {', '.join(CONSIDERATION_COLUMNS)})"]
    rows = {r.get("solution_id", ""): r for r in read_csv(path)}
    solutions = {r.get("solution_id", "") for r in ctx.registry.every_solution()} | measuring_set(ctx.registry.metrics)
    bad: List[str] = []
    for sid in sorted(s for s in solutions if s):
        row = rows.get(sid)
        if ctx.waived("S69", sid):
            continue
        if row is None:
            bad.append(f"S69 {sid}: a solution with no consideration record in {named}; consider the existing solutions and the more foundational ones that could "
                       "exist (ranked by the similarity of problems, then ideals) and record the decision before writing it")
        elif (row.get("status") or "").strip() != "predates":
            missing = [c for c in ("considered_on", "candidates", "decision", "reason") if not (row.get(c) or "").strip()]
            decision = (row.get("decision") or "").strip()
            if missing:
                bad.append(f"S69 {sid}: its consideration record leaves {', '.join(missing)} empty")
            elif not decision.startswith(DECISIONS):
                bad.append(f"S69 {sid}: its decision is {decision!r}; write `new`, `applies:<solution id>` or `beneath:<solution id>`")
            elif decision.startswith(("applies:", "beneath:")) and decision.split(":", 1)[1].strip() not in solutions:
                bad.append(f"S69 {sid}: its decision names {decision.split(':', 1)[1].strip()!r}, which is not a solution")
    return bad


def finding_lines(ctx: Context) -> List[str]:
    from esoi.optimization.when_metrics_are_run.public_evidence.evidence_records import aliases
    from esoi.understanding.solution_consideration import network_specs
    files = [f for f in network_specs.declared(ctx.config) if f.checked]
    if not files:
        return []
    measured = measured_solutions(ctx)
    known = {r.get("solution_id", "") for r in ctx.registry.every_solution()}
    alias = aliases(ctx.config)
    results_name = Path(ctx.config.results).name
    bad: List[str] = []
    for spec in files:
        where = spec.path.relative_to(ctx.root) if spec.path.is_relative_to(ctx.root) else spec.path
        if not spec.solution_column and not ctx.waived("S60", str(where)):
            bad.append(f"S60 {where}: no column names the solution a row is rated against; add solution_id (one row per solution) "
                       "or name the column with `solution =` in [[consider.records]]")
        bad += rating_lines(ctx, spec, where)
        for position, row in enumerate(spec.rows, 2):
            key = network_specs.row_id(spec, row, position)
            reached = network_specs.row_solutions(spec, row, ctx.registry.implementations, alias, known)
            if not reached or ctx.waived("S60", key):
                continue
            if len(reached) > 1:
                bad.append(f"S60 {where} {key}: one row rates {len(reached)} solutions ({', '.join(sorted(reached))}); "
                           "write one row per solution, each judged against that solution's own specifications")
            uncited = [sid for sid in sorted(reached) if sid in measured]
            if uncited and not network_specs.cites_results(spec, row, results_name):
                bad.append(f"S60 {where} {key}: rated against {', '.join(uncited)}, which has recorded results "
                           f"({'; '.join(measured[s] for s in uncited)} in {ctx.config.results}); cite them "
                           f"(`esoi spec prompt {uncited[0]}` shows them)")
    return bad


def rating_lines(ctx: Context, spec, where) -> List[str]:
    """S60 for numbers in a rating column that no declared scale defines (a letter grade is not a number and is left to its own grading)."""
    from esoi.optimization.leaderboard import rating_scale
    from esoi.understanding.solution_consideration import network_specs
    out: List[str] = []
    scale = None
    if spec.scale:
        if (why := rating_scale.problem(spec.scale, ctx.root)):
            return [f"S60 {where}: its declared scale does not define what it must: {why}"]
        scale = rating_scale.parse(spec.scale, ctx.root)
    for position, row in enumerate(spec.rows, 2):
        key = network_specs.row_id(spec, row, position)
        for column in spec.rating_columns:
            cell = (row.get(column) or "").strip()
            try:
                value = float(cell)
            except ValueError:
                continue
            if ctx.waived("S60", key):
                continue
            if scale is None:
                out.append(f"S60 {where} {key}: {column} {cell} is a number whose meaning nothing defines; declare `scale` for this file in "
                           "[[consider.records]] (a scope and every value it may take), or write the judgement as words")
            elif value not in scale.values:
                out.append(f"S60 {where} {key}: {column} {cell} is not a value the declared scale defines ({', '.join(f'{v:g}' for v in scale.values)})")
    return out


READS = frozenset({"tree", "records", "code", "docs", "results", "config", "git", "env"})   # consideration: knowledge specifications, ratings and expirations
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
