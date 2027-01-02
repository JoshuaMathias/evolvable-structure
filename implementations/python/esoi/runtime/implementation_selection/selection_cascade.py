"""The selection cascade: from the specifications, snapshot, environment, deployment and context, which implementation a call would run, fetched and imported when chosen, and the selection snapshot."""
from __future__ import annotations

import importlib
import importlib.util
import json
import os
import re
import sys
import warnings
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Tuple
from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry import registry as registry_module
from esoi.structure.intent_registry.specs import is_archived
from esoi.structure.library_adoption.inheritance import BEST
from esoi.runtime.implementation_selection import call_context, variants
from esoi.runtime.implementation_selection.select import Selector, import_ref, specs_defaults
from esoi.runtime.implementation_selection.selection_registry import Choice, ENV_PREFIX, Entry, INSTALLED_FOLDERS, LAYERS, OVERRIDES, PROJECTS, Project, REGISTRY, ROOT_ENV, SNAPSHOT_ENV, SNAPSHOT_NAME, SelectionError, entry_of, key, locate

FOUND: Dict[Path, Path] = {}   # a folder -> the configuration it belongs to
TOLD = set()                   # (solution_id, name) of each retired implementation in use that was named once


def load_project(root: Optional[Path]) -> Optional[Project]:
    if root is None:
        return None
    found = FOUND.get(root)
    if found is None or not found.is_file():
        found = config_module.find(root)
        if found is None:
            return None
        FOUND[root] = found
    tag = str(found)
    if tag not in PROJECTS:
        try:
            cfg = config_module.load(found)
            project = Project(config=cfg, defaults=specs_defaults(cfg))
            loaded = registry_module.load(cfg)
            project.specifications = loaded
            project.retired = {(sid, key(name)) for sid, _, name in (r.get("implementation_id", "").partition(":") for r in loaded.implementations if is_archived(r))}
            for row in loaded.implementations:
                sid, _, name = row.get("implementation_id", "").partition(":")
                where = artifacts.code_of(row).strip().split("::")[0]
                if where.endswith(".py") and name and not where.startswith(cfg.evaluation_dir + "/"):   # a harness wrapper is no runtime choice
                    project.paths[(sid, key(name))] = where
            for row in loaded.every_solution():
                if row.get(BEST):
                    parent, _, name = row[BEST].rpartition(":")
                    scope, _, parent = parent[1:].partition("/") if parent.startswith("@") else ("", "", parent)
                    project.inherits[row["solution_id"]] = [scope, parent, key(name)]
            from esoi.structure.intent_registry.specify_from_code import declarations
            project.kept = dict(declarations.kept_targets(cfg))
            if cfg.selection_table:
                project.selector = Selector.from_config(cfg)
            PROJECTS[tag] = project
        except Exception:
            PROJECTS[tag] = None   # specifications that cannot load fall through to the snapshot, then a loud error
    return PROJECTS[tag]


def forget(root: Path) -> None:
    """Let the next call in this process read a project's specifications again, once they were changed."""
    for tag, project in list(PROJECTS.items()):
        if project is None or (project.config is not None and Path(project.config.root) == Path(root)):
            PROJECTS.pop(tag)


def read_snapshot(origin: Optional[Path], environ: Mapping[str, str]) -> Dict[str, Any]:
    wanted = environ.get(SNAPSHOT_ENV, "").strip()
    folders = [origin.parent, *origin.parents] if origin else []
    for path in ([Path(wanted)] if wanted else []) + [f / SNAPSHOT_NAME for f in folders]:
        if path.is_file():
            try:
                return json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                return {}
    return {}


def anchor_of(scope: str, entry: Optional[Entry]) -> Optional[Path]:
    """Where the lookup of specifications starts: the file that declares the solution, else the location of the scope's package
    (so a solution nothing has imported yet can still find its package's specifications or snapshot)."""
    if entry is not None and entry.origin is not None:
        return entry.origin
    if scope:
        try:
            spec = importlib.util.find_spec(scope)
        except (ImportError, ValueError):
            spec = None
        if spec is not None and spec.origin and spec.origin not in ("built-in", "frozen"):
            return Path(spec.origin).resolve()
    return None


def project_for(solution_id: str, environ: Mapping[str, str], scope: str = "") -> Optional[Project]:
    origin = anchor_of(scope, entry_of(solution_id, scope))
    explicit = environ.get(ROOT_ENV, "").strip()
    if explicit:
        root: Optional[Path] = Path(explicit).expanduser()
    elif origin is not None and any(part in INSTALLED_FOLDERS for part in origin.parts):
        root = None   # the folders around an installed package belong to whatever installed it, not to the package
    else:
        root = origin.parent if origin else Path.cwd()
    project = load_project(root)
    if project is None:
        found = read_snapshot(origin, environ)
        project = Project(snapshot=found, inherits={sid: held["inherits"] for sid, held in found.items() if isinstance(held, dict) and held.get("inherits")})
    return project


def scope_in(solution_id: str, scope: Optional[str], environ: Mapping[str, str]) -> str:
    """The scope a call reaches: the package of the project ``environ`` names, when that project's specifications hold the solution (another project loaded beside it may declare the same id),
    else the only package that declares it."""
    root = environ.get(ROOT_ENV, "").strip()
    if not scope and root and any(sid == solution_id for _, sid in REGISTRY):
        project = load_project(Path(root).expanduser())
        if project is not None and project.config.package and any(sid == solution_id for sid, _ in project.paths):
            return project.config.package
    return locate(solution_id, scope)


def env_name(solution_id: str, scope: str = "") -> str:
    def part(text: str) -> str:
        return re.sub(r"[^0-9A-Za-z]+", "_", text).upper()
    return ENV_PREFIX + (part(scope) + "_" if scope else "") + part(solution_id)


def known_names(solution_id: str, project: Optional[Project], scope: str = "") -> List[str]:
    entry = entry_of(solution_id, scope)
    found = set(entry.implementations) if entry else set()
    if project is not None:
        found |= {name for sid, name in project.paths if sid == solution_id}
        found |= set(project.snapshot.get(solution_id, {}).get("modules", {}))
        found |= set(project.inherits.get(solution_id, [])[2:])
        if project.selector is not None and solution_id in project.selector.table:
            found |= set(project.selector.names(solution_id))
    return sorted(found)


def kept_names(solution_id: str, project: Optional[Project]) -> List[str]:
    """The ways of a comparison kept with ``esoi compare --keep``. A call by the solution's id reaches them, and they are no declarations: the project's own code calls its functions as it did before."""
    return sorted(name for sid, name in project.kept if sid == solution_id) if project is not None else []


def names(solution_id: str, environ: Optional[Mapping[str, str]] = None, scope: Optional[str] = None) -> List[str]:
    """Every implementation name that can be chosen for a solution: declared, recorded, or in the legacy table."""
    env = os.environ if environ is None else environ
    where = scope_in(solution_id, scope, env)
    return known_names(solution_id, project_for(solution_id, env, where), where)


def project_default(solution_id: str, project: Optional[Project]) -> str:
    if project is None:
        return ""
    if project.selector is not None and solution_id in project.selector.table:
        try:
            return project.selector.default_name(solution_id)
        except ValueError:
            return ""
    return project.defaults.get(solution_id) or project.snapshot.get(solution_id, {}).get("default", "") or "".join(project.inherits.get(solution_id, [])[2:])


def environment_choice(solution_id: str, scope: str, project: Optional[Project],
                       environ: Mapping[str, str]) -> Tuple[str, str]:
    """``(name, variable)`` from the first variable that is set: the scoped one, the plain one, then the older names a
    package lists under ``[selection_env]`` (``solution_id = "VARIABLE"``, or a list of them)."""
    older: Any = project.config.selection_env.get(solution_id, []) if project and project.config else []
    variables = ([env_name(solution_id, scope)] if scope else []) + [env_name(solution_id)] \
        + ([older] if isinstance(older, str) else list(older))
    for variable in variables:
        value = key(environ.get(variable, ""))
        if value:
            return value, variable
    return "", ""


def layer_values(solution_id: str, using: Optional[str], project: Optional[Project], environ: Mapping[str, str],
                 scope: str = "") -> List[Tuple[str, str, str]]:
    """``(layer, name, source)`` for each layer of the cascade that names an implementation, innermost first."""
    pushed = [n for sid, n, where in reversed(OVERRIDES.get()) if sid == solution_id and where in ("", scope)]
    chosen, variable = environment_choice(solution_id, scope, project, environ)
    values = [("call", key(using or ""), "using="), ("context", pushed[0] if pushed else "", "override()"),
              ("environment", chosen, variable),
              ("deployment", key(project.config.selection_choices.get(solution_id, "")) if project and project.config else "",
               "[selection] in esoi.toml"),
              ("project", key(project_default(solution_id, project)), "the specifications")]
    named = [(layer, name, source) for layer, name, source in values if name]
    if named:
        return named
    known = known_names(solution_id, project, scope)
    if len(known) == 1:
        return [("only", known[0], "the only implementation there is")]
    recorded = sorted({name for sid, name in project.paths if sid == solution_id} | set(project.snapshot.get(solution_id, {}).get("modules", {}))) if project else []
    return [("only", recorded[0], "the only one recorded; `esoi specs sync` records the others")] if len(recorded) == 1 else []   # one just added never breaks the callers of the one there was


def explain(solution_id: str, using: Optional[str] = None, environ: Optional[Mapping[str, str]] = None,
            scope: Optional[str] = None) -> List[Tuple[str, str, str]]:
    """Every layer that names an implementation for the solution, innermost first: the first one decides."""
    env = os.environ if environ is None else environ
    where = scope_in(solution_id, scope, env)
    return layer_values(solution_id, using, project_for(solution_id, env, where), env, where)


def nothing_selected(solution_id: str, project: Optional[Project], where: str, known: List[str]) -> SelectionError:
    """The error for a solution no layer of the cascade names an implementation for."""
    solutions = sorted({sid for scoped, sid in REGISTRY if scoped == where} | {sid for sid, _ in (project.paths if project else {})})
    return SelectionError(f"no implementation is selected for {solution_id!r}: no layer of the cascade "
                          f"({', '.join(LAYERS)}) names one" + (f"; choices: {', '.join(known)} (`esoi specs sync` selects the one that ran before; for one call: using={known[0]!r})" if known else
                          " and none is declared or recorded (declare one with @implementation, or find the specifications "
                          f"with {ROOT_ENV})" + (f"; solutions that have implementations: {', '.join(solutions)}"
                                                 if solutions else ""))
                          + ("" if project is not None and project.config is not None else f". No specifications (the esoi/ folder and esoi.toml) were found here. To ship a build without them, run "
                             f"`esoi select --snapshot YOUR_PACKAGE/{SNAPSHOT_NAME}` where they are and ship that file inside the package; to stop using ESOI, "
                             "`esoi select --standalone FILE.py` writes a small file to import from instead"))


def still_in_use(solution_id: str, name: str, source: str) -> None:
    """Say once that a retired implementation somebody chose goes on working for now."""
    if (solution_id, name) not in TOLD:
        TOLD.add((solution_id, name))
        warnings.warn(f"{name} of {solution_id} was retired and is deprecated: it still runs because {source} names it. Choose another when you can", FutureWarning, stacklevel=2)


def choose(solution_id: str, using: Optional[str] = None, environ: Optional[Mapping[str, str]] = None,
           scope: Optional[str] = None) -> Choice:
    """The implementation that runs for the solution now, and the layer that chose it."""
    env = os.environ if environ is None else environ
    where = scope_in(solution_id, scope, env)
    project = project_for(solution_id, env, where)
    layers = layer_values(solution_id, using, project, env, where)
    known = known_names(solution_id, project, where) or kept_names(solution_id, project)
    if not layers:
        raise nothing_selected(solution_id, project, where, known)
    layer, name, source = layers[0]
    try:
        variants.split(name)
    except ValueError as exc:
        raise SelectionError(f"{exc} (named by the {layer} layer: {source})") from exc
    if variants.base_of(name) not in known:
        raise SelectionError(f"unknown implementation {name!r} for {solution_id!r} (named by the {layer} layer: {source}); "
                             f"choices: {', '.join(known) or 'none'}")
    if project is not None and project.retired and (solution_id, variants.base_of(name)) in project.retired:
        still_in_use(solution_id, name, source)
    carried = call_context.RESOLVED.get()
    return Choice(name, layer, source, framework=carried["fingerprint"] if carried else "")


def import_module_of(project: Project, module: str) -> None:
    roots = [project.config.root / p for p in project.config.python_path] + [project.config.root]
    for folder in map(str, roots):
        if folder not in sys.path:
            sys.path.append(folder)
    importlib.import_module(module)


def module_for(project: Project, relative: str) -> str:
    """The dotted module of a repository-relative file, under the first configured ``python_path`` folder that holds it."""
    config = project.config
    path = Path(relative)
    for base in [Path(p) for p in config.python_path] + [Path(".")]:
        try:
            parts = path.relative_to(base).with_suffix("").parts
        except ValueError:
            continue
        return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)
    return ".".join(path.with_suffix("").parts)


def recorded_module(solution_id: str, name: str, project: Optional[Project]) -> str:
    """The dotted module the specifications (or the packaged snapshot) name for an implementation, or an empty string."""
    if project is None:
        return ""
    if (solution_id, name) in project.paths:
        return module_for(project, project.paths[(solution_id, name)])
    return project.snapshot.get(solution_id, {}).get("modules", {}).get(name, "")


def import_recorded_module(module: str, project: Optional[Project]) -> None:
    """Import the module the specifications name (with the project's python path), when there is one."""
    if not module:
        return
    if project.config is not None:
        import_module_of(project, module)
    else:
        importlib.import_module(module)


def fetch(solution_id: str, name: str, project: Optional[Project], scope: str = "") -> Any:
    entry = entry_of(solution_id, scope)
    if entry is None or name not in entry.implementations:
        import_recorded_module(recorded_module(solution_id, name, project), project)
        entry = entry_of(solution_id, scope)
    if entry is not None and name in entry.implementations:
        target = entry.implementations[name]
        if isinstance(target, str):
            target = entry.implementations[name] = import_ref(target, project.config.root if project is not None and project.config is not None else None)
        return target
    if project is not None and (solution_id, name) in project.kept:
        target = project.kept[(solution_id, name)]
        if isinstance(target, str):
            target = project.kept[(solution_id, name)] = import_ref(target, project.config.root)
        return target
    if project is not None and project.selector is not None and solution_id in project.selector.table:
        return project.selector.resolve(solution_id, name)
    if project is not None and project.inherits.get(solution_id, [])[2:] == [name]:    # the implementation of the solution it specializes, and maintained there
        where, parent, _ = project.inherits[solution_id]
        return fetch(parent, name, project_for(parent, {}, where) if where else project, where or scope)
    raise SelectionError(f"{solution_id!r} lists {name!r} but no declaration of that name was found: declare it with "
                         f"@implementation({solution_id!r}, {name!r}) in the module its specification's `filepath` names")


def import_recorded(solution_id: str, name: str, project: Project, config: Any) -> None:
    """Import a recorded implementation's module under the first scope that declares it."""
    for where in sorted({s for s, i in REGISTRY if i == solution_id} | {config.package or ""}):
        try:
            fetch(solution_id, name, project, where)
            return
        except SelectionError:
            continue   # recorded, but its module declares no implementation of that name


def load_declared(config: Any, solution_id: str) -> Dict[str, Any]:
    """Import every implementation the specifications list for a solution and return the declared ones by name. Used by the
    harness, which measures declarations without an ``impls/`` wrapper."""
    project = load_project(config.root)
    if project is None:
        raise SelectionError(f"the specifications of {config.root} cannot be loaded")
    for sid, name in sorted(project.paths):
        if sid == solution_id:
            import_recorded(solution_id, name, project, config)
    scopes = [s for s, i in REGISTRY if i == solution_id]
    where = config.package if (config.package or "") in scopes else (scopes[0] if scopes else "")
    held = REGISTRY[(where, solution_id)].implementations if (where, solution_id) in REGISTRY else {}
    return {name: import_ref(target, config.root) if isinstance(target, str) else target for name, target in held.items()}


def snapshot(config: Any) -> Dict[str, Any]:
    """``{solution_id: {"default": name, "modules": {name: dotted module}}}`` from the specifications, for a package that ships
    without them (``esoi select --snapshot``). ``esoi.runtime.assemble_by_name.entry.snapshot`` adds the intent map."""
    from esoi.runtime.implementation_selection import settings
    from esoi.understanding.solution_consideration.knowledge import archived_ids
    project = load_project(config.root)
    out: Dict[str, Any] = {}
    gone = archived_ids(config) if project else {}   # what is retired is no choice, and its code may be removed: one module that is not there rejects the whole package
    for sid, name in sorted(project.paths if project else {}):
        if sid in gone or (sid, name) in project.retired:
            continue
        entry = out.setdefault(sid, {"default": project.defaults.get(sid, ""), "modules": {}})
        entry["modules"][name] = module_for(project, project.paths[(sid, name)])
        entry.update(settings.kinds_of(project).get(sid, {}))
    for sid, held in (project.inherits if project else {}).items():
        if sid in gone:
            continue
        out.setdefault(sid, {"default": "", "modules": {}, **settings.kinds_of(project).get(sid, {})})["inherits"] = held
    return out
