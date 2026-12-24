"""Parameter values that a project states already, read from where they stand so that nobody is asked for them and no second copy is kept: the ``parameters`` of a metric that uses the solution
(``Cases: ... Pass rule: ...`` or a JSON object) and, for an application that names its implementation, the defaults its function declares. No code is run and no model is called."""
from __future__ import annotations

import ast
import json
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Tuple

from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.interface_items import snake
from esoi.structure.intent_registry.tables import ids
from esoi.structure.library_adoption.applied import parse_origin

Known = Dict[str, Tuple[Any, str]]      # {parameter: (its value, where it is stated)}
LABEL = re.compile(r"(?:^|(?<=[.;])\s+)([A-Z][A-Za-z _-]{1,40}|[a-z][a-z_]{1,40}):\s+")


def labelled(text: str) -> Dict[str, str]:
    """``{parameter: words}`` of ``Cases: ... Pass rule: ...``."""
    marks = list(LABEL.finditer(text))
    return {snake(m.group(1)): text[m.end():(marks[n + 1].start() if n + 1 < len(marks) else len(text))].strip().rstrip(".") for n, m in enumerate(marks)}


def of_metrics(metrics: Iterable[Mapping[str, Any]], intent_id: str, names: Iterable[str]) -> Known:
    """What the intent's metrics state for one of ``names`` (the solution's id, or the application's) as their measuring solution. Metrics that differ settle nothing."""
    wanted, found = set(names), {}      # type: ignore[var-annotated]
    for metric in metrics:
        if metric.get("intent_id") != intent_id or not (mine := wanted & set(ids(str(metric.get("measuring_solution_ids") or "")))):
            continue
        said = str(metric.get("parameters") or "").strip()
        try:
            held = json.loads(said) if said.startswith("{") else said
        except json.JSONDecodeError:
            continue
        for part in [held[i] for i in mine if i in held] if isinstance(held, dict) else [held]:
            for name, value in (part.items() if isinstance(part, dict) else labelled(str(part)).items()):
                found.setdefault(name, []).append((value, f"the metric {metric.get('metric_id', '')}"))
    return {name: given[0] for name, given in found.items() if all(value == given[0][0] for value, _ in given)}


def of_code(root: Path, reference: str) -> Known:
    """The literal defaults that the function ``path.py::name`` declares, or a class in its fields."""
    path, _, symbol = reference.partition("::")
    file = root / path.strip()
    if not symbol or file.suffix != ".py" or not file.is_file():
        return {}
    try:
        nodes: List[ast.AST] = list(ast.parse(file.read_text(encoding="utf-8")).body)
        node: Any = None
        for name in symbol.strip().split("."):
            node = next((n for n in nodes if getattr(n, "name", None) == name), None)
            nodes = list(getattr(node, "body", []))
    except (SyntaxError, UnicodeDecodeError):
        return {}
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        plain = [*node.args.posonlyargs, *node.args.args]
        pairs = [*zip(reversed(plain), reversed(node.args.defaults)), *zip(node.args.kwonlyargs, node.args.kw_defaults)]
        given = [(arg.arg, value) for arg, value in pairs]
    elif isinstance(node, ast.ClassDef):
        given = [(n.target.id, n.value) for n in node.body if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name)]
    else:
        return {}
    out: Known = {}
    for name, value in given:
        try:
            said = ast.literal_eval(value) if value is not None else None
        except (ValueError, SyntaxError):
            continue
        if said is not None:
            out[name] = (said, reference)
    return out


def of_row(root: Path, loaded: Any, row: Mapping[str, Any]) -> Known:
    """What the project states elsewhere for an applied row. A metric comes before a declaration in code."""
    origin = parse_origin(str(row.get("origin") or ""))
    if origin is None:
        return {}
    named = str(row.get("implementation_id") or "").strip()
    chosen = next((r for r in loaded.implementations if r.get("implementation_id") in (named, f"{origin.solution_id}:{named}")), None) if named else None
    code = of_code(root, artifacts.code_of(chosen).split("|")[0].strip()) if chosen else {}
    names = {origin.solution_id, str(row.get("applied_id") or "")} - {""}
    return {**code, **of_metrics(loaded.metrics, str(row.get("intent_id") or ""), names)}
