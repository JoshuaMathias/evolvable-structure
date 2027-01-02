"""``esoi new solution <id>``: one command for everything a new solution needs.

It writes the specification rows (problem, ideal, solution, implementation, metric) into the intent folder, the code skeleton
with the declarations (``@solution`` on the interface and ``@implementation`` on a first alternative), and the
evaluation folder (a scorer using the declarative ``expect``, and one example case). The text only a person can write
is left empty, so ``esoi check`` names it; nothing is filled with sample prose. Nothing that exists is overwritten.

``esoi new solution <id> "WHAT IT IS FOR"`` starts it as one line instead: its purpose and its code. The rest is written when someone starts to improve it on purpose.
"""
from __future__ import annotations

import ast
import json
import re
from pathlib import Path
from typing import Dict, List, Optional

from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.intent_registry import registry as registry_module
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import TEMPLATE_DATA, load_template
from esoi.structure.intent_registry import besidecode, intents
from esoi.structure.intent_registry.rowedit import edit_row
from esoi.structure.intent_registry.tables import glob_re, id_of, ids, read_csv, read_header, write_csv

IMPLEMENTATION = "simple"
GENERAL = "evolve-python-code"   # what the code written here is: Python whose implementations can be replaced without callers changing
MODULE = '''"""{title}: the interface and its first implementation. Edit both; `esoi specs sync` keeps the specifications in step."""
from esoi import implementation, solution


@solution("{sid}")
def {fn}(value: str) -> str:
    """{purpose}"""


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
EXAMPLES = {"str": "x", "int": 1, "float": 1.0, "bool": True, "list": [], "dict": {}}   # an example value for each plain type a signature names


def example_of(annotation: Optional[str]) -> object:
    """An example value for a type as a signature writes it (``bool``, ``List[int]``, ``Optional[str]``); text when it names none that is known."""
    named = re.sub(r"\b(?:typing|Optional)\b[.\[]*", "", annotation or "").strip("'\" ")
    return EXAMPLES.get(re.split(r"\W", named, maxsplit=1)[0].lower(), "x")


def first_case(parameters: str = "value: str", returns: str = "str") -> str:
    """The cases file with one example case, its input and its expected answer made from the signature: a value of each type, for the owner to replace."""
    args = ast.parse(f"def f({parameters}): ...").body[0].args
    plain = args.posonlyargs + args.args
    needed = [a for a in plain[:len(plain) - len(args.defaults)] if a.arg not in ("self", "cls")] + [a for a, d in zip(args.kwonlyargs, args.kw_defaults) if d is None]
    given = {a.arg: example_of(ast.unparse(a.annotation) if a.annotation else "") for a in needed}
    answer = example_of(returns)
    expect = {"eq": answer} if answer == {} else answer   # a part-by-part `expect` is an object, so an object as the whole answer is said with `eq`
    return json.dumps([{"id": "C-1", "kind": "run", "area": "example", "args": given, "expect": expect}]) + "\n"


def slug(text: str) -> str:
    return id_of(text)


def new_spec_rows(tables: Dict[str, tuple], sid: str, module: str, command: str, general: str = "") -> Dict[str, Dict[str, str]]:
    """The five specifications a new solution adds: its problem, ideal, solution, implementation and metric. ``general`` is the approach its implementation applies."""
    return {
        "problems": declarations.blank(tables["problems"][0], problem_id=f"prob-{sid}", solution_ids=sid, ideal_ids=f"ideal-{sid}"),
        "ideals": declarations.blank(tables["ideals"][0], ideal_id=f"ideal-{sid}", problem_ids=f"prob-{sid}", solution_ids=sid),
        "solutions": declarations.blank(tables["solutions"][0], solution_id=sid, name=declarations.title(sid),
                                        problem_ids=f"prob-{sid}", ideal_ids=f"ideal-{sid}", metric_ids=f"metric-{sid}", authoritative_metric_id=f"metric-{sid}",
                                        implementations=IMPLEMENTATION, selected=IMPLEMENTATION),
        "implementations": declarations.blank(tables["implementations"][0], implementation_id=f"{sid}:{IMPLEMENTATION}",
                                              solution_id=sid, artifacts=module, name=declarations.title(IMPLEMENTATION), uses_solution_ids=general),
        "metrics": declarations.blank(tables["metrics"][0], metric_id=f"metric-{sid}", solution_ids=sid, command=command),
    }


def write_components(config: Config, folder: Path, sid: str, fn: str, module: str, component: str) -> str:
    """Add the component rows of the new solution's code and cases (or list the solution on the component that already owns them); returns the file written. ``component``: the folder of its cases, empty when it has none yet."""
    columns, rows = declarations.table_rows(folder, "components.csv", "component_id", {}, "component")
    columns = columns if (folder / "components.csv").is_file() else ["component_id", "layer", "path", "role", "solutions"]
    layer = next(iter(config.layer_names), "core")
    extra: List[Dict[str, str]] = [] if registry_module.load(config).components else first_components(config, columns, layer, sid)
    rows = rows + extra
    extra = []
    for cid, path, where, role in ((fn, module, module,
                                    f"The {declarations.title(sid).lower()} solution's interface and implementations."),
                                   (f"eval-{fn}", f"{component}/**", f"{component}/score.py", f"Cases and scorer for {sid}."))[:2 if component else 1]:
        owners = [r for r in rows if any(glob_re(p).match(where) for p in ids(r.get("path", "")))]
        above = [] if owners else [(at, r) for _, at in intents.folders(config) if at.resolve() != folder.resolve() for r in read_csv(at / "components.csv")
                                   if any(glob_re(p).match(where) for p in ids(r.get("path", "")))]   # a component another intent lists, such as the whole package
        if above:
            at, row = above[0]
            edit_row(at, "components.csv", "component_id", row["component_id"], {"solutions": ";".join(dict.fromkeys(ids(row.get("solutions", "")) + [sid]))})
        elif not owners:
            extra.append(declarations.blank(columns, component_id=cid, layer="evaluation" if cid.startswith("eval-") else layer,
                                            path=path, role=role, solutions=sid))
        elif sid not in ids(owners[0].get("solutions", "")):
            owners[0]["solutions"] = ";".join(ids(owners[0].get("solutions", "")) + [sid])   # the owning component serves it too
    if not rows + extra:   # components of another intent own all of it
        return str((above[0][0] / "components.csv").relative_to(config.root))
    write_csv(folder / "components.csv", columns, rows + extra)
    return str((folder / "components.csv").relative_to(config.root))


def first_components(config: Config, columns: List[str], layer: str, sid: str) -> List[Dict[str, str]]:
    """The component rows of a project that has none, as ``esoi init --example`` writes them: from the first row on, every file belongs to a component (S1), so the files
    that are there already are placed with it."""
    code = [f"{path.rstrip('/')}/**" if (config.root / path).is_dir() else path for path in ([config.package_dir] if config.package_dir else config.code_paths)]
    places = [("package", layer, ";".join(code), "The package's code."), ("evaluation", "evaluation", f"{config.evaluation_dir.split('/')[0]}/**", "Cases, scorers and implementations the harness runs."),
              ("tests", "tests", "tests/**", "Tests that pin the package."), ("structure-registry", "docs", f"{config.structure_dir}/**", "The intent specifications and the placement map."),
              ("project-files", "docs", "*", "Files at the repository root.")]
    return [declarations.blank(columns, component_id=cid, layer=where, path=path, role=role, solutions=sid) for cid, where, path, role in places
            if path and (cid != "tests" or any(p.is_file() for p in (config.root / "tests").rglob("*"))) and (cid != "project-files" or all("/" in one for one in code))]      # `*` would own a program at the root a second time


def code_module(config: Config, fn: str, folder: Path, beside: bool) -> str:
    """Where the new solution's code goes: with specs kept beside the code, a folder of its own below the owning intent's folder (the package folder
    for the top intent), so its specifications sit with it and not in the intent's top list; otherwise one file in the package folder."""
    if not beside:
        return f"{config.package_dir}/{fn}.py"
    package = (config.root / config.package_dir).resolve()
    base = folder.resolve() if folder.resolve() != config.structure.resolve() and package in [folder.resolve(), *folder.resolve().parents] else package
    return f"{(base / fn / fn).relative_to(config.root.resolve()).as_posix()}.py"


def create(config: Config, solution_id: str, intent_id: Optional[str] = None, apply: bool = True, purpose: str = "", by: str = "person") -> List[str]:
    """Create the solution ``solution_id``, as one line when its ``purpose`` is given (worded by a ``person`` or an ``ai``); returns the files written or changed (repository-relative). Raises
    ``ValueError`` when the id is taken, the package is not configured, or any file it would write exists."""
    sid = slug(solution_id)
    if sid and not config.package_dir and purpose.strip():
        return create_in_words(config, sid, intent_id, apply, " ".join(purpose.split()), by)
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
    if elsewhere := declarations.scan(config).solutions.get(sid):
        raise ValueError(f"{sid} is already declared in {elsewhere.file}:{elsewhere.line}; `esoi specs sync` writes its specifications from there")
    template = load_template(TEMPLATE_DATA)
    tables = {name: declarations.table_rows(folder, f"{name}.csv", key, template, entity) for name, key, entity in (
        ("problems", "problem_id", "problem"), ("ideals", "ideal_id", "ideal"), ("solutions", "solution_id", "solution"),
        ("implementations", "implementation_id", "implementation"), ("metrics", "metric_id", "metric"))}
    new_rows = new_spec_rows(tables, sid, module, f"esoi run {fn} --impl {IMPLEMENTATION}",
                             GENERAL if GENERAL in {r.get("solution_id") for r in loaded.every_solution()} else f"@esoi/{GENERAL}")
    purpose = " ".join(purpose.split()).replace('"""', "'''").replace("\\", "/")
    brief = bool(purpose) and not exists    # one line is enough for a small part
    if brief:
        new_rows = {name: new_rows[name] for name in ("solutions", "implementations")}
        new_rows["solutions"].update(purpose=purpose, problem_ids="", ideal_ids="", metric_ids="", authoritative_metric_id="")
        if by == "person" and "human_written_fields" in new_rows["solutions"]:
            new_rows["solutions"]["human_written_fields"] = "purpose"
    written: List[str] = []
    if not apply:   # a dry run: the files that would be written or changed, nothing written
        planned = [str((folder / f"{name}.csv").relative_to(config.root)) for name in (tables if exists else new_rows)] + [str((folder / "components.csv").relative_to(config.root)),
                                                                                                module] + ([] if brief else [f"{component}/__init__.py", f"{component}/score.py", f"{component}/cases.json"])
        return planned
    if exists:   # a solution first measured by hand in words now has code to run: its metric runs the code
        from esoi.structure.intent_registry import rowedit
        own = next((m for m in loaded.metrics if m.get("metric_id") == f"metric-{sid}" and (m.get("command") or "").startswith("esoi attest ")), None)
        if own is not None:
            rowedit.write_changes(config, rowedit.locate(config, own["metric_id"]), {"command": new_rows["metrics"]["command"]}, "ai")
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
        if exists or name not in new_rows:
            continue
        write_csv(folder / f"{name}.csv", columns, rows + [new_rows[name]])
        written.append(str((folder / f"{name}.csv").relative_to(config.root)))
    written.append(write_components(config, folder, sid, fn, module, "" if brief else component))
    files = {module: MODULE.format(title=declarations.title(sid), sid=sid, fn=fn, impl=IMPLEMENTATION,
                                     purpose=purpose or "Say here, in one sentence, what this solution does for its caller."),
             **({} if brief else {f"{component}/__init__.py": "", f"{component}/score.py": SCORE.format(sid=sid), f"{component}/cases.json": first_case()})}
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


def create_kept(config: Config, sid: str, module: str, names: List[str]) -> None:
    """The specifications of a solution whose ways ``module`` registers and measures (``esoi compare --keep``), the first of ``names`` selected because it is what runs today."""
    if sid in {r.get("solution_id") for r in registry_module.load(config).every_solution()}:
        raise ValueError(f"{sid} exists already; choose another name")
    folder, fn, template = declarations.intent_folder(config, None), sid.replace("-", "_"), load_template(TEMPLATE_DATA)
    tables = {name: declarations.table_rows(folder, f"{name}.csv", f"{name[:-1]}_id", template, name[:-1]) for name in ("problems", "ideals", "solutions", "implementations", "metrics")}
    new = new_spec_rows(tables, sid, module, f"esoi run {fn} --impl {names[0]}")
    new["solutions"].update(problem_ids="", ideal_ids="", implementations=";".join(names), selected=names[0])
    new["metrics"].update(purpose="Share of the labelled cases answered right (higher is better)")
    ways = [{**new["implementations"], "implementation_id": f"{sid}:{name}", "name": declarations.title(name)} for name in names]
    for name, rows in (("solutions", [new["solutions"]]), ("implementations", ways), ("metrics", [new["metrics"]])):
        columns, there = tables[name]
        write_csv(folder / f"{name}.csv", columns, there + rows)
    if registry_module.load(config).components:
        write_components(config, folder, sid, fn, module, str(Path(module).parent))


def create_in_words(config: Config, sid: str, intent_id: Optional[str], apply: bool, purpose: str, by: str = "person") -> List[str]:
    """A solution of a project with no code: its purpose, and nothing for a program. Its alternatives and results are added in words too."""
    if sid in {r.get("solution_id") for r in registry_module.load(config).every_solution()}:
        raise ValueError(f"{sid} exists; add an alternative with `esoi new implementation {sid} \"WORDS\" --apply`")
    folder = declarations.intent_folder(config, intent_id)
    if not any(i.intent_id for i in intents.discover(config)):
        raise ValueError('say first what the project is for: `esoi intent add NAME --vision "WHAT YOU WANT" --apply`')
    columns, rows = declarations.table_rows(folder, "solutions.csv", "solution_id", load_template(TEMPLATE_DATA), "solution")
    row = declarations.blank(columns, solution_id=sid, name=declarations.title(sid), purpose=purpose, human_written_fields="purpose" if by == "person" else "")
    if apply:
        write_csv(folder / "solutions.csv", columns, rows + [row])
    return [str((folder / "solutions.csv").relative_to(config.root))]


def scaffold_cases(config: Config, solution_id: str) -> List[str]:
    """Everything `esoi run` needs to measure a solution whose code is declared: one example case from its signature, the scorer, the component row. Returns
    the files written; nothing that exists is overwritten. Empty when the code declares no implementation of it."""
    declared = declarations.scan(config)
    arms = sorted(name for sid, name in declared.implementations if sid == solution_id)
    if not arms:
        return []
    decl = declared.solutions.get(solution_id)
    fn = solution_id.replace("-", "_")
    component = f"{config.evaluation_dir}/{fn}"
    parameters, returns = (decl.parameters, decl.outputs) if decl and not decl.port else ("", "")
    written = []
    held = any((config.root / component / name).exists() for name in ("cases.json", "cases.csv"))
    for name, text in {"__init__.py": "", "score.py": SCORE.format(sid=solution_id), **({} if held else {"cases.json": first_case(parameters, returns)})}.items():
        path = config.root / component / name
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            written.append(f"{component}/{name}")
    if written:
        file = decl.file if decl else next(d.file for (sid, _), d in declared.implementations.items() if sid == solution_id)
        folder = declarations.holder(config, config.structure, "components.csv", "component_id", fn)
        written.append(write_components(config, folder, solution_id, fn, file, component))
    return written


IMPL_STUB = '''"""ALTERNATIVE {name}: an implementation of {sid} (a stub: write what it does, then `esoi run {comp} --impl {name} --record`)."""


def build(meter):
    def run(kind, args):
        raise NotImplementedError("write the {name} implementation of {sid}")
    return run
'''


def implementation_in_words(config: Config, loaded, solution_id: str, words: str, apply: bool) -> List[str]:
    """An alternative that is something people do, or whose code comes later: one line of words."""
    from esoi.structure.intent_registry import admit
    key = admit.slug(words)
    if f"{solution_id}:{key}" in {r.get("implementation_id") for r in loaded.implementations}:
        raise ValueError(f"{solution_id}:{key} is already recorded")
    if not apply:
        return [f"Would write the alternative {solution_id}:{key} ({words})", "Add --apply to write it"]
    admit.admit(config, loaded, solution_id, words, words)
    return [f"Wrote the alternative {solution_id}:{key} ({words})",
            f"Next: try it, and note how each try went: `esoi attest {solution_id} {key} --result RESULT --reason \"WHAT HAPPENED\"`"
            + (f". If it is code, write it and mark it with `@implementation(\"{solution_id}\", \"{key}\")`" if config.package_dir else "")]


def create_implementation(config: Config, solution_id: str, name: str, apply: bool = False) -> List[str]:
    """``esoi new implementation SOLUTION NAME [--apply]``: the arm file with a ``build`` stub and the implementation row, so a selection that names it has code to write. A dry run unless ``apply``."""
    from esoi.structure.intent_registry.registry import harness_arms
    loaded = registry_module.load(config)
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), None)
    if row is None:
        raise ValueError(f"{solution_id!r} is not a solution here")
    words, name = " ".join(name.split()), slug(name).replace("-", "_")
    if not name:
        raise ValueError("name the implementation: `esoi new implementation SOLUTION NAME`")
    arms = harness_arms(config, row.get("metric_command", ""))
    if not arms:   # no program measures it: the alternative is its words, before or after a metric
        return implementation_in_words(config, loaded, solution_id, words, apply)
    comp = arms[0][0]
    rel = f"{config.evaluation_dir}/{comp}/impls/{name}.py"
    if (config.root / rel).exists():
        raise ValueError(f"{rel} exists; nothing is overwritten")
    folder = next((i.folder for i in intents.discover(config) if i.intent_id == row.get("intent_id")), None) or declarations.intent_folder(config, None)
    rows_path = folder / "implementations.csv"
    header = read_header(rows_path) if rows_path.is_file() else ["implementation_id", "solution_id", "name", "description", "advantages", "disadvantages", "artifacts", "sub_intent", "uses_solution_ids"]
    new_row = {c: "" for c in header} | {"implementation_id": f"{solution_id}:{name}", "solution_id": solution_id, "name": name, "description": f"The {name} implementation of {solution_id} (a stub until its code is written).", "artifacts": rel}
    lines = [f"{'Wrote' if apply else 'Would write'} {rel} (a `build` stub) and the implementation {solution_id}:{name} in {rows_path.relative_to(config.root)}, named in solutions.csv beside it"]
    if apply:
        path = config.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(IMPL_STUB.format(name=name, sid=solution_id, comp=comp), encoding="utf-8")
        write_csv(rows_path, header, (read_csv(rows_path) if rows_path.is_file() else []) + [new_row])
        listed = declarations.holder(config, folder, "solutions.csv", "solution_id", solution_id)
        held = next((r for r in read_csv(listed / "solutions.csv") if r.get("solution_id") == solution_id), {})
        if "implementations" in held:
            edit_row(listed, "solutions.csv", "solution_id", solution_id, {"implementations": ";".join(dict.fromkeys(ids(held["implementations"]) + [name]))})
        lines.append(f"Next: write the code in {rel}, then `esoi run {comp} --impl {name} --record`")
    else:
        lines.append("Add --apply to write them")
    return lines
