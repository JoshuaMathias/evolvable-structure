"""The acts for a specification that still has something missing: the first empty field of the first incomplete problem, ideal or solution of an intent (``specify-field``), and the
first empty field of a solution that has no milestone (``specify-solution-field``). Each names the question the template asks for the field and the exact ``esoi specs set`` command;
nothing is written by the act. The fields and questions are read from the template, so no wording is held here."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.specs import checked_fields, load_template
from esoi.structure.intent_registry.tables import ids, read_csv

LINKS = {"problem": ("ideal_ids", "solution_ids"), "ideal": ("problem_ids", "solution_ids"), "solution": ("problem_ids", "ideal_ids", "metric_ids"), "metric": ("measuring_solution_ids",)}
TYPES = (("problem", "problems.csv", "problem_id"), ("ideal", "ideals.csv", "ideal_id"), ("solution", "solutions.csv", "solution_id"), ("metric", "metrics.csv", "metric_id"))
SOLUTION_ORDER = ("purpose", "approach", "measures_of_success", "milestones")   # the order a solution is filled in


def question_of(template, entity: str, field: str) -> str:
    return next((r["question"] for r in template.get(entity, []) if r["field_key"] == field), "")


def command(ident: str, field: str) -> str:
    return f'esoi specs set {ident} {field} "YOUR TEXT" --by person'


def candidates(rows_by_kind: Dict[str, List[Dict[str, str]]], field: str) -> List[str]:
    kind = {"ideal_ids": "ideal", "problem_ids": "problem", "solution_ids": "solution"}.get(field, "")
    key = {"ideal": "ideal_id", "problem": "problem_id", "solution": "solution_id"}.get(kind, "")
    return [r.get(key, "") for r in rows_by_kind.get(kind, [])]


def specify_field_act(config, intent) -> Optional[Dict[str, Any]]:
    """The first open step of the intent's first incomplete specification: its missing fields first, then its links to the other kinds."""
    template = load_template()
    rows = {kind: read_csv(intent.folder / file) for kind, file, _ in TYPES}
    for kind, file, key in TYPES:
        for row in rows[kind]:
            # only the fields the file has are asked for: an ideal's links to solutions are the solutions' `ideal_ids`, so `ideals.csv` holds no `solution_ids` to write
            missing = [f for f in checked_fields(template, kind, True) if f != key and not (row.get(f) or "").strip() and not (kind == "ideal" and f == "solution_ids")]
            links = [f for f in LINKS[kind] if f in row and not ids(row.get(f, "")) and (candidates(rows, f) or kind == "metric")]
            for field in missing + [f for f in links if f not in missing]:
                ident = row.get(key, "")
                act: Dict[str, Any] = {"kind": "specify-field", "spec_id": ident, "spec_kind": kind, "field": field, "question": question_of(template, kind, field),
                                       "command": command(ident, field), "holder": {"type": "", "name": ""}, "remaining": len(missing) + len(links)}
                if kind == "metric" and field == "measuring_solution_ids":
                    act["question"] = "which measuring solutions does this metric apply, and with what weights (the formula, written [(measuring-solution-id, weight), ...])? `esoi find \"WHAT IT MEASURES\"` finds candidates in this project; the measuring solutions of a library are named in its specifications"
                    act["command"] = f"esoi specs set {ident} measuring_solution_ids ID --by person"
                elif field in LINKS[kind]:
                    act["candidates"] = candidates(rows, field)
                    act["command"] = f"esoi specs set {ident} {field} ID --by person"
                    act["question"] = f"which {field.replace('_ids', '').replace('_', ' ')} of {intent.intent_id} does this {kind} connect to? ({', '.join(act['candidates'])})"
                act["text"] = (f"the {kind} {ident} is not complete ({act['remaining']} step(s) left). Next: {field}. {act['question']} "
                               f"Write it with `{act['command']}`, then ask `esoi next {intent.intent_id}` again.")
                return act
    return None


def solution_gap_act(row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution with no milestone: its first empty field in the order purpose, approach, measures of success, milestones."""
    if (row.get("milestones") or "").strip():
        return None
    template = load_template()
    ident = row.get("solution_id", "")
    field = next((f for f in SOLUTION_ORDER if not (row.get(f) or "").strip()), "")
    if not field:
        return None
    question = question_of(template, "solution", field)
    act = {"kind": "specify-solution-field", "spec_id": ident, "field": field, "question": question, "command": command(ident, field), "holder": {"type": "", "name": ""}}
    act["text"] = (f"{ident} has no milestone yet, so there is nothing to work toward. First empty field: {field}. {question} "
                   f"Write it with `{act['command']}` (`esoi specs set` writes at once; `esoi specs show {ident}` shows the result), then ask `esoi next {ident}` again.")
    return act


def form_metric_act(config, loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution with no metric: create its metric (a dry run first), with the cases file scaffold; the person then fills the formula (the weights), the measuring solutions it
    applies and the cascading conditionals, and writes the cases. Nothing here guesses a case or a weight."""
    if ids(row.get("metric_ids", "")):
        return None
    sid, intent = row.get("solution_id", ""), row.get("intent_id", "")
    from esoi.structure.intent_registry.specs_edit import cases_scaffold
    cases = cases_scaffold(config, sid).relative_to(config.root)
    dry = f'esoi specs add {intent} metric "WHAT THE METRIC MEASURES, as a share or a count" --solution {sid}'
    act = {"kind": "form-metric", "solution": sid, "intent": intent, "dry_run": dry, "command": dry + " --apply", "cases_file": str(cases), "or": f"esoi new metric {sid} 'WHAT THE METRIC MEASURES' --apply", "then": f"esoi metric compose {sid} --use METRIC_A:0.6,METRIC_B:0.4 --apply",
           "fills_next": ["measuring_solution_ids", "formula", "cascading_conditionals", "cases"], "holder": {"type": "", "name": ""},
           "text": (f"{sid} has no metric, so nothing can say whether an implementation of it is better. Create one: `{dry}` shows what would be written (add --apply to write it; `esoi new metric {sid} \'WHAT THE METRIC MEASURES\' --apply` does the same in one command (and `esoi metric compose {sid} --use METRIC_A:0.6,METRIC_B:0.4 --apply` later weighs other metrics into its formula), with the cases file "
                    f"{cases}, header only). Then fill what only the person knows: the `formula` ({FORMULA_WORDS}), the cascading conditionals, and the cases themselves; "
                    f"`esoi next {sid}` then names each empty field with its command. Who writes the cases: the owner of the intent {intent} (or whoever ran `esoi new solution {sid}`); the file is {cases}, "
                    f"a case is {{\"id\": \"C-1\", \"kind\": \"run\", \"args\": {{}}, \"expect\": {{}}}} (the stub `esoi new solution` wrote shows the shape), and `esoi labels COMPONENT` lets a person review them.")}
    return act


def loop_complete_act(config, intent) -> Dict[str, Any]:
    """The act when every specification of the intent is complete: what remains of the loop (a solution with no milestone or no metric, an unplaced child intent), or that nothing does."""
    from esoi.structure.intent_registry import registry
    remaining = []
    for row in registry.load(config).every_solution():
        if row.get("intent_id") != intent.intent_id:
            continue
        if not (row.get("milestones") or "").strip():
            remaining.append({"solution": row.get("solution_id"), "missing": "milestones", "command": f"esoi next {row.get('solution_id')}"})
        if not ids(row.get("metric_ids", "")):
            remaining.append({"solution": row.get("solution_id"), "missing": "metric", "command": f"esoi next {row.get('solution_id')}"})
    text = (f"the Specify loop is complete for {intent.row.get('name') or intent.intent_id}: its problems, ideals and solutions are written and linked. " +
            ("What remains: " + "; ".join(f"{r['solution']} has no {r['missing']} (`{r['command']}`)" for r in remaining) + "." if remaining else
             "Nothing remains in it. What needs a model or a person: whether the set is the right set (is any problem missing, do two solutions overlap), which `esoi next` cannot judge."))
    return {"kind": "specify-loop-complete", "intent": intent.intent_id, "remaining": remaining, "holder": {"type": "", "name": ""}, "text": text}


def advance_act(config, loaded, row: Dict[str, str], milestone_act: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """Advance a solution: when the latest run of its selected arm failed cases, what to apply next is chosen from what fell short, not from a fixed list: write another implementation aimed at those cases,
    improve the metric or its cases, or run the next tier (the milestone's own act). Switching the selected implementation is not offered: it is automatic by metric (`esoi select --promote`)."""
    from pathlib import Path
    from esoi.optimization.leaderboard import cascade_report
    from esoi.optimization.leaderboard.case_identity import cases_digest
    from esoi.optimization.when_metrics_are_run import run_log
    sid = row.get("solution_id", "")
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    metric = by_id.get((row.get("authoritative_metric_id") or "").strip()) or next((by_id[m] for m in ids(row.get("metric_ids", "")) if m in by_id), None)
    if metric is None:
        return None
    try:
        component, arm = cascade_report.metric_arm(config, loaded, metric, [sid])
    except Exception:
        return None
    if not (component and arm):
        return None
    failing = run_log.failed_cases(Path(config.root) / config.runs_log, component, arm, cases_digest(component, config.evaluation))
    if not failing:
        return None
    shown = ", ".join(failing[:6]) + (" ..." if len(failing) > 6 else "")
    choices = [{"id": "write-implementation", "label": f"Write another implementation aimed at {shown}", "command": f'esoi admit {sid} NAME --why "aimed at the cases {failing[0]}..."'},
               {"id": "improve-cases", "label": "Improve the metric or its cases (the cases are where the shortfall was measured)", "command": f"edit {config.evaluation_dir}/{component}/cases.*"}]
    if milestone_act and milestone_act.get("command"):
        choices.append({"id": "run-next-tier", "label": "Run the next tier toward the milestone", "command": milestone_act["command"]})
    text = (f"the latest run of {arm} on {sid} fell short on {len(failing)} case(s): {shown}. What to apply next depends on that: " +
            "; ".join(f"{c['id']}: {c['label']} (`{c['command']}`)" for c in choices) +
            f". Switching to a better implementation is not a choice here: it is automatic by the metric (`esoi select --promote {sid}`).")
    return {"kind": "advance-solution", "solution": sid, "arm": arm, "failing_cases": failing, "choices": choices, "holder": {"type": "", "name": ""}, "text": text}


def add_problem_act(loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """A solution with no problem that exists: a solution is there because of a problem, so the act offers to write one (a dry run first) and link it."""
    known = {p.get("problem_id") for p in loaded.problems}
    if any(p in known for p in ids(row.get("problem_ids", ""))):
        return None
    sid, intent = row.get("solution_id", ""), row.get("intent_id", "")
    command = f'esoi specs add {intent} problem "WHAT GOES WRONG WITHOUT {sid}, in one sentence"'
    return {"kind": "add-problem", "solution": sid, "intent": intent, "command": command, "then": f'esoi specs set {sid} problem_ids PROBLEM_ID --by person', "holder": {"type": "", "name": ""},
            "text": f"{sid} names no problem that exists, and a solution is there because of one. Write the problem: `{command}` shows what would be written (add --apply to write it), "
                    f"then link it with `esoi specs set {sid} problem_ids PROBLEM_ID --by person`."}


FORMULA_WORDS = ("a metric that combines other metrics has their ids with weights, [(metric-id, weight), ...], written by `esoi metric compose SOLUTION_ID --use A:0.6,B:0.4 --apply`; "
                 "a metric measured directly has how it is measured, the measuring solutions it applies and their weights, [(measuring-solution-id, weight), ...]")


def authoritative_id(row: Dict[str, str], metric_rows) -> Tuple[str, List[str]]:
    """``(the id of the solution's authoritative metric, its candidates)``: the one it names, else its own ``metric-SOLUTION_ID``, else its only metric; the id is empty when several metrics leave it open."""
    sid = row.get("solution_id", "")
    known = {m.get("metric_id") for m in metric_rows}
    linked = [m for m in ids(row.get("metric_ids", "")) if m in known]
    linked += [m.get("metric_id") for m in metric_rows if sid in ids(m.get("solution_ids", "")) and m.get("metric_id") not in linked]
    named = (row.get("authoritative_metric_id") or "").strip()
    if named in known:
        return named, linked
    if f"metric-{sid}" in linked:
        return f"metric-{sid}", linked
    return (linked[0] if len(linked) == 1 else ""), linked


def components_of(formula: str, metric_rows) -> List[str]:
    """The metric ids a composed formula names (``[(metric-a, 0.6), (metric-b, 0.4)]``), none for a leaf formula."""
    known = {m.get("metric_id") for m in metric_rows}
    return [name for name in re.findall(r"\(\s*([a-z0-9][a-z0-9_-]*)\s*,", formula or "") if name in known]


def metric_field_act(config, loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution whose metric exists: the metric's first empty field among purpose, formula and the cases file, with the exact command (what `new solution` and `new metric` leave for the owner)."""
    sid = row.get("solution_id", "")
    mid, linked = authoritative_id(row, loaded.metrics)
    if not linked:
        return None
    if not mid:
        command = f"esoi specs set {sid} authoritative_metric_id METRIC_ID --by person"
        return {"kind": "specify-metric-field", "solution": sid, "field": "authoritative_metric_id", "command": command, "holder": {"type": "", "name": ""},
                "text": f"{sid} has several metrics ({', '.join(linked)}) and none decides: name the authoritative one with `{command}`; the others are its components or case sources."}
    metric = next((m for m in loaded.metrics if m.get("metric_id") == mid), None)
    if metric is not None:
        for field, ask in (("purpose", "what the metric measures, as a share or a count"), ("formula", FORMULA_WORDS)):
            if field in metric and not (metric.get(field) or "").strip():
                command = f'esoi specs set {mid} {field} "TEXT" --by person' + (f"   (or `esoi metric compose {sid} --use A:0.6,B:0.4 --apply`)" if field == "formula" else "")
                return {"kind": "specify-metric-field", "solution": sid, "metric": mid, "field": field, "command": command.split("   (")[0], "holder": {"type": "", "name": ""},
                        "text": f"{mid} measures {sid} and its {field} is still empty: {ask}. Write it with `{command}`, then `esoi next {sid}` again; the cases are written in evaluation/components/{sid.replace('-', '_')}/ (`esoi labels` reviews them). The other metrics of {sid} that its formula combines are asked nothing."}
    return None
