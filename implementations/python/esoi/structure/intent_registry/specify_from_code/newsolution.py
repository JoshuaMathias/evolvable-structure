"""``esoi new solution <id>``: one command for everything a new solution needs.

It writes the specification rows (problem, ideal, solution, implementation, metric) into the intent folder, the code skeleton
with the declarations (``@solution`` on the interface and ``@implementation`` on a first alternative), and the
evaluation folder (a scorer using the declarative ``expect``, and one example case). The text only a person can write
is left empty, so ``esoi check`` names it; nothing is filled with sample prose. Nothing that exists is overwritten.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Optional

from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.intent_registry import registry as registry_module
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import TEMPLATE_DATA, load_template
from esoi.structure.intent_registry import besidecode, intents
from esoi.structure.intent_registry.tables import glob_re, ids, read_csv, read_header, write_csv

IMPLEMENTATION = "simple"
MODULE = '''"""{title}: the interface and its first implementation. Edit both; `esoi specs sync` keeps the specifications in step."""
from esoi import implementation, solution


@solution("{sid}")
def {fn}(value: str) -> str:
    """Say here, in one sentence, what this solution does for its caller."""


@implementation("{sid}", "{impl}")
def {impl}(value: str) -> str:
    """The first and simplest way."""
    return value
'''
SCORE = '''"""Score one {sid} case against its declarative ``expect`` (see ``esoi.optimization.measurement_harness.scripted_check.expect``)."""
from esoi import expect


def score_case(fn, case):
    return expect.score_kind_case(fn, case)
'''
CASES = '[{"id": "C-1", "kind": "run", "area": "example", "args": {"value": "x"}, "expect": {"eq": {"text": "x"}}}]\n'


def slug(text: str) -> str:
    return re.sub(r"[^0-9a-z]+", "-", text.lower()).strip("-")


def new_spec_rows(tables: Dict[str, tuple], sid: str, module: str, command: str) -> Dict[str, Dict[str, str]]:
    """The five specifications a new solution adds: its problem, ideal, solution, implementation and metric."""
    return {
        "problems": declarations.blank(tables["problems"][0], problem_id=f"prob-{sid}", solution_ids=sid, ideal_ids=f"ideal-{sid}"),
        "ideals": declarations.blank(tables["ideals"][0], ideal_id=f"ideal-{sid}", problem_ids=f"prob-{sid}"),
        "solutions": declarations.blank(tables["solutions"][0], solution_id=sid, name=declarations.title(sid),
                                        problem_ids=f"prob-{sid}", ideal_ids=f"ideal-{sid}", metric_ids=f"metric-{sid}", authoritative_metric_id=f"metric-{sid}",
                                        implementations=IMPLEMENTATION, selected=IMPLEMENTATION),
        "implementations": declarations.blank(tables["implementations"][0], implementation_id=f"{sid}:{IMPLEMENTATION}",
                                              solution_id=sid, artifacts=module, name=declarations.title(IMPLEMENTATION)),
        "metrics": declarations.blank(tables["metrics"][0], metric_id=f"metric-{sid}", solution_ids=sid, command=command),
    }


def write_components(config: Config, folder: Path, sid: str, fn: str, module: str, component: str) -> str:
    """Add the component rows of the new solution's code and cases (or list the solution on the component that already owns them); returns the file written."""
    columns, rows = declarations.table_rows(folder, "components.csv", "component_id", {}, "component")
    columns = columns if (folder / "components.csv").is_file() else ["component_id", "layer", "path", "role", "solutions"]
    layer = next(iter(config.layer_names), "core")
    extra: List[Dict[str, str]] = []
    for cid, path, where, role in ((fn, module, module,
                                    f"The {declarations.title(sid).lower()} solution's interface and implementations."),
                                   (f"eval-{fn}", f"{component}/**", f"{component}/score.py", f"Cases and scorer for {sid}.")):
        owners = [r for r in rows if any(glob_re(p).match(where) for p in ids(r.get("path", "")))]
        if not owners:
            extra.append(declarations.blank(columns, component_id=cid, layer="evaluation" if cid.startswith("eval-") else layer,
                                            path=path, role=role, solutions=sid))
        elif sid not in ids(owners[0].get("solutions", "")):
            owners[0]["solutions"] = ";".join(ids(owners[0].get("solutions", "")) + [sid])   # the owning component serves it too
    write_csv(folder / "components.csv", columns, rows + extra)
    return str((folder / "components.csv").relative_to(config.root))


def code_module(config: Config, fn: str, folder: Path, beside: bool) -> str:
    """Where the new solution's code goes: with specs kept beside the code, a folder of its own below the owning intent's folder (the package folder
    for the top intent), so its specifications sit with it and not in the intent's top list; otherwise one file in the package folder."""
    if not beside:
        return f"{config.package_dir}/{fn}.py"
    package = (config.root / config.package_dir).resolve()
    base = folder.resolve() if folder.resolve() != config.structure.resolve() and package in [folder.resolve(), *folder.resolve().parents] else package
    return f"{(base / fn / fn).relative_to(config.root.resolve()).as_posix()}.py"


def create(config: Config, solution_id: str, intent_id: Optional[str] = None, apply: bool = True) -> List[str]:
    """Create the solution ``solution_id``; returns the files written or changed (repository-relative). Raises
    ``ValueError`` when the id is taken, the package is not configured, or any file it would write exists."""
    sid = slug(solution_id)
    if not sid or not config.package_dir:
        raise ValueError("a solution needs an id and a configured package (`package` in esoi.toml)")
    loaded = registry_module.load(config)
    exists = sid in {r.get("solution_id") for r in loaded.every_solution()}   # a solution written with `esoi specs add` gets its code and evaluation folder here, without its specifications written twice
    fn = sid.replace("-", "_")
    component = f"{config.evaluation_dir}/{fn}"
    if exists:
        holder = next((r for r in loaded.every_solution() if r.get("solution_id") == sid), {}).get("intent_id") or intent_id
        intent_id = intent_id or holder
    folder = declarations.intent_folder(config, intent_id)
    beside = bool(besidecode.hosts(config))
    module = code_module(config, fn, folder, beside)
    taken = [p for p in (module, f"{component}/score.py", f"{component}/cases.json") if (config.root / p).exists()]
    if taken:
        raise ValueError(f"would overwrite {', '.join(taken)}")
    template = load_template(TEMPLATE_DATA)
    tables = {name: declarations.table_rows(folder, f"{name}.csv", key, template, entity) for name, key, entity in (
        ("problems", "problem_id", "problem"), ("ideals", "ideal_id", "ideal"), ("solutions", "solution_id", "solution"),
        ("implementations", "implementation_id", "implementation"), ("metrics", "metric_id", "metric"))}
    new_rows = new_spec_rows(tables, sid, module, f"esoi run {fn} --impl {IMPLEMENTATION}")
    written: List[str] = []
    if not apply:   # a dry run: the files that would be written or changed, nothing written
        planned = [str((folder / f"{name}.csv").relative_to(config.root)) for name in tables] + [str((folder / "components.csv").relative_to(config.root)),
                                                                                                module, f"{component}/__init__.py", f"{component}/score.py", f"{component}/cases.json"]
        return planned
    if exists:   # a solution written by `specs add` still gets its metric row (the id the next-step text names), linked back from the solution
        solution_row = next((r for r in loaded.every_solution() if r.get("solution_id") == sid), {})
        if not (solution_row.get("metric_ids") or "").strip() and "metrics" in tables:
            columns, rows = tables["metrics"]
            if not any(r.get("metric_id") == new_rows["metrics"].get("metric_id") for r in rows):
                write_csv(folder / "metrics.csv", columns, rows + [new_rows["metrics"]])
                written.append(str((folder / "metrics.csv").relative_to(config.root)))
                from esoi.structure.intent_registry import rowedit
                located = rowedit.locate(config, sid)
                if located is not None:
                    rowedit.write_changes(config, located, {"metric_ids": new_rows["metrics"]["metric_id"], "authoritative_metric_id": new_rows["metrics"]["metric_id"]}, "ai")
    for name, (columns, rows) in tables.items():
        if exists:
            continue
        write_csv(folder / f"{name}.csv", columns, rows + [new_rows[name]])
        written.append(str((folder / f"{name}.csv").relative_to(config.root)))
    written.append(write_components(config, folder, sid, fn, module, component))
    files = {module: MODULE.format(title=declarations.title(sid), sid=sid, fn=fn, impl=IMPLEMENTATION),
             f"{component}/__init__.py": "", f"{component}/score.py": SCORE.format(sid=sid), f"{component}/cases.json": CASES}
    for rel, text in files.items():
        path = config.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(rel)
    if beside:   # the solution's specifications go beside its code, not into the intent's top list
        init = (config.root / module).parent / "__init__.py"
        if not init.exists():
            init.write_text("", encoding="utf-8")
            written.append(str(init.relative_to(config.root)))
        besidecode.place_ids(config, {sid, f"{sid}:{IMPLEMENTATION}", f"metric-{sid}", f"prob-{sid}", f"ideal-{sid}"})
    return written


IMPL_STUB = '''"""{name}: an implementation of {sid} (a stub: write what it does, then `esoi run {comp} --impl {name} --record`)."""


def build(meter):
    def run(kind, args):
        raise NotImplementedError("write the {name} implementation of {sid}")
    return run
'''


def create_implementation(config: Config, solution_id: str, name: str, apply: bool = False) -> List[str]:
    """``esoi new implementation SOLUTION NAME [--apply]``: the arm file with a ``build`` stub and the implementation row, so a selection that names it has code to write. A dry run unless ``apply``."""
    from esoi.structure.intent_registry.registry import harness_arms
    loaded = registry_module.load(config)
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), None)
    if row is None:
        raise ValueError(f"{solution_id!r} is not a solution here")
    name = slug(name).replace("-", "_")
    if not name:
        raise ValueError("name the implementation: `esoi new implementation SOLUTION NAME`")
    arms = harness_arms(config, row.get("metric_command", ""))
    if not arms:
        raise ValueError(f"{solution_id} has no metric component yet, so an implementation has nowhere to be measured: `esoi next {solution_id}` names the metric to add first")
    comp = arms[0][0]
    rel = f"{config.evaluation_dir}/{comp}/impls/{name}.py"
    if (config.root / rel).exists():
        raise ValueError(f"{rel} exists; nothing is overwritten")
    folder = next((i.folder for i in intents.discover(config) if i.intent_id == row.get("intent_id")), None) or declarations.intent_folder(config, None)
    rows_path = folder / "implementations.csv"
    header = read_header(rows_path) if rows_path.is_file() else ["implementation_id", "solution_id", "name", "description", "advantages", "disadvantages", "artifacts", "sub_intent", "uses_solution_ids"]
    new_row = {c: "" for c in header} | {"implementation_id": f"{solution_id}:{name}", "solution_id": solution_id, "name": name, "description": f"The {name} implementation of {solution_id} (a stub until its code is written).", "artifacts": rel}
    lines = [f"{'wrote' if apply else 'would write'} {rel} (a `build` stub) and the implementation {solution_id}:{name} in {rows_path.relative_to(config.root)}"]
    if apply:
        path = config.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(IMPL_STUB.format(name=name, sid=solution_id, comp=comp), encoding="utf-8")
        write_csv(rows_path, header, (read_csv(rows_path) if rows_path.is_file() else []) + [new_row])
        lines.append(f"next: write the code in {rel}, then `esoi run {comp} --impl {name} --record`")
    else:
        lines.append("add --apply to write them")
    return lines
