"""Review the labels of a metric's cases: ``esoi labels COMPONENT``. The cases are the metric's data; a label is the field of a case that says what is right. A person's correction or confirmation is kept in the
component's ``case_corrections.csv`` (the existing record, with the standard provenance: who, where their words are, when), apart from the labels that were written first, and it counts when the cases load.
Without ``--correct`` or ``--confirm`` it is a review sheet: each case, its label, and whether a person has looked at it. A dry run unless ``--apply``; nothing is relabelled for the person."""
from __future__ import annotations

import datetime
from typing import List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.optimization.measurement_harness import case_corrections
from esoi.optimization.measurement_harness.case_loading import load_cases, written_cases
from esoi.optimization.measurement_harness.component_folder import discover_components, prepare_path
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import write_csv


def resolve_component(config: Config, name: str) -> str:
    """The component a name stands for: a component with cases is itself; a metric id is the component its metric command runs."""
    if name.startswith("metric-") or name in {m.get("metric_id") for m in __import__("esoi.structure.intent_registry.registry", fromlist=["x"]).load(config).metrics}:
        from esoi.structure.intent_registry.registry import harness_arms, load
        for metric in load(config).metrics:
            if metric.get("metric_id") == name:
                arms = harness_arms(config, metric.get("command", "") or metric.get("metric_command", ""))
                if not arms:   # a metric's component is the one its solution's metric command names
                    for row in load(config).every_solution():
                        if name in [t.strip() for t in (row.get("metric_ids") or "").split(";")]:
                            arms = harness_arms(config, row.get("metric_command", ""))
                if arms:
                    return arms[0][0]
    return name


def with_cases(config: Config) -> List[str]:
    """The components of the project that have cases (the ids `esoi labels` takes)."""
    prepare_path(config)
    found = []
    for name in discover_components(config):
        folder = config.evaluation / name
        if (folder / "cases.json").is_file() or (folder / "cases.csv").is_file():
            found.append(name)
    return found


def sheet(config: Config, component: str) -> Tuple[List[str], Optional[str]]:
    component = resolve_component(config, component)
    valid = with_cases(config)
    if component not in valid:
        return [], (f"{component!r} is not a component with cases; the components with cases are: {', '.join(valid) or 'none (a metric gets cases with `esoi specs add INTENT metric ... --solution ID --apply`)'}"
                    + (f"; for example `esoi labels {valid[0]}`" if valid else ""))
    try:
        cases = written_cases(component, config)
    except Exception as error:
        return [], f"{component!r} has cases that cannot be read ({type(error).__name__}: {error})"
    rows = case_corrections.read(config.evaluation / component)
    seen = {r["case_id"]: r for r in rows}
    lines = [f"{amount(len(cases), 'case')} of {component}; a person has looked at {len(seen)} of {len(cases)}." +
             (f" Whose job: the owner of the intent the cases measure (`esoi next` names the owner; `esoi away` and `--stand-in` say who covers). To start: `esoi labels {component} --confirm CASE --why WHERE --by NAME --apply` for a label that is right, `--correct` for one that is not:" if not seen else " Whose job: the owner of the intent the cases measure:")]
    for c in cases:
        label = c.get("expect") if c.get("expect") is not None else {k: v for k, v in c.items() if k not in ("id", "kind", "area", "args", "heldout", "gate")}
        mark = f"looked at by {seen[str(c['id'])]['by']} ({seen[str(c['id'])]['field']}={seen[str(c['id'])]['value']})" if str(c["id"]) in seen else "not looked at by a person"
        lines.append(f"  {c['id']} [{c.get('area', '')}] label: {str(label)[:70]}  ({mark})")
    lines.append(f"correct one: `esoi labels {component} --correct CASE --field expect.FIELD --value TEXT --why WHERE --by NAME --apply`; confirm one: `esoi labels {component} --confirm CASE --why WHERE --by NAME --apply`")
    return lines, None


def correct(config: Config, component: str, case: str, field: str, value: str, why: str, by: str, apply: bool) -> Tuple[List[str], Optional[str]]:
    component = resolve_component(config, component)
    valid = with_cases(config)
    if component not in valid:
        return [], f"{component!r} is not a component with cases; the components with cases are: {', '.join(valid) or 'none'}"
    cases = {str(c["id"]): c for c in written_cases(component, config)}
    if case not in cases:
        return [], f"{case!r} is not a case of {component}; cases: {', '.join(list(cases)[:12])}"
    if not by.strip() or not why.strip():
        return [], "a label is a person's judgement: --by NAME and --why WHERE (where their words are) are needed"
    rows = case_corrections.read(config.evaluation / component)
    if not field:      # a confirmation; a case that was taken out comes back by it, which changes the cases
        choices = [r["value"] for r in rows if r["case_id"] == case and r["field"] == case_corrections.INCLUDE]
        field, value = (case_corrections.INCLUDE, "yes") if choices[-1:] == ["no"] else (case_corrections.CONFIRMED, "yes")
    elif not field.startswith("+") and field != case_corrections.INCLUDE and not case_corrections.has(cases[case], field):
        return [], f"{field!r} is not a field of {case}; a field the case lacks is added with a leading + (for example +expect.contains)"
    row = {"case_id": case, "field": field, "value": value, "judge": "human", "by": by.strip(), "evidence": why.strip(), "date": datetime.date.today().isoformat(), "role": "owner"}
    lines = [f"{'Wrote' if apply else 'Would write (add --apply to write)'} {component} {case}: {field} = {value} by {by.strip()} ({why.strip()})"]
    if apply:
        path = config.evaluation / component / case_corrections.FILE
        write_csv(path, list(case_corrections.FIELDS), rows + [row])
        lines.append("  No case changes by it, so every result keeps counting" if field == case_corrections.CONFIRMED else
                     "  The correction stales earlier results of this component (it is part of the case set): rerun with `esoi run`")
    return lines, None
