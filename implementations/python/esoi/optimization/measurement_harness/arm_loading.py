"""Load an implementation (an arm) of a component: its wrapper, a module:function, or the one the code declares."""
from __future__ import annotations

import ast
import functools
import importlib
import inspect
import pkgutil
import textwrap
from typing import Any, Callable, Dict, List, Optional

from esoi.optimization.measurement_harness.resource_metering.interface import CallMeter
from esoi.optimization.measurement_harness.run_errors import RunError
from esoi.runtime.implementation_selection import variants
from esoi.structure.intent_registry.config import Config


def declared_target(config: Config, component: str, name: str) -> Any:
    """The implementation of that name the code declares for the solution this component measures, or None."""
    return declared_targets(config, component).get(name.strip().lower())


def declared_targets(config: Config, component: str) -> Dict[str, Any]:
    """``{name: implementation}`` the code declares (``esoi.runtime.implementation_selection.declare``) for the solutions this component measures. Nothing else is imported."""
    from esoi.runtime.implementation_selection import selection_cascade
    from esoi.runtime.implementation_selection import selection_registry
    from esoi.structure.intent_registry.registry import harness_arms, load
    found: Dict[str, Any] = {}
    for row in load(config).every_solution():
        if any(comp == component for comp, _ in harness_arms(config, row.get("metric_command", ""))):
            try:
                found.update(selection_cascade.load_declared(config, row["solution_id"]))
            except selection_registry.SelectionError:
                continue
    return found


def answering(target: Any, build: Callable) -> Callable:
    """What answers a case: a function as it is, or the entry (such as ``weigh``) of an instance when the implementation is a class of an interface that names one."""
    from esoi.runtime.implementation_selection.selection_registry import REGISTRY
    entry = next((e.entry for e in REGISTRY.values() if inspect.isclass(e.interface) and e.entry and any(i is target for i in e.implementations.values())), "")
    return getattr(build(), entry) if entry and inspect.isclass(target) else build


def declared_build(config: Config, component: str, name: str) -> Optional[Callable]:
    """``build(meter)`` for an implementation the code declares (``esoi.runtime.implementation_selection.declare``) for the solution this component
    measures, or None when there is none of that name."""
    target = declared_target(config, component, name)
    if target is None:
        return None
    score = importlib.import_module(f"{component}.score")

    def build(meter: CallMeter, **params: Any) -> Callable:
        bound = functools.partial(check_parameters(target, params, name), **params) if params else target   # esoi.runtime.implementation_selection.variants
        bound = answering(target, bound)
        if hasattr(score, "adapt"):
            return score.adapt(bound, meter)
        return lambda kind, args: bound(**args)
    return build


def counts_calls(config: Config, component: str, impl: str) -> bool:
    """Whether an arm is handed the meter and uses it, so that its model calls can be counted: the ``build(meter)`` of its file, or the ``adapt(implementation, meter)`` of its scorer. Without either it is a
    plain function, and what it calls inside isn't seen."""
    spec = variants.split(impl)[0]
    if ":" in spec:
        return uses(load_impl(spec, component, config), 0)
    if spec in arm_files(config, component):
        return uses(getattr(importlib.import_module(f"{component}.impls.{spec}"), "build", None), 0)
    return uses(getattr(importlib.import_module(f"{component}.score"), "adapt", None), 1)


def uses(fn: Any, at: int) -> bool:
    """Whether a function does anything with the parameter it gets at this place. True for one whose code can't be read."""
    if fn is None or getattr(fn, "counts_calls", None) is False:
        return False
    try:
        name = list(inspect.signature(fn).parameters)[at]
        tree = ast.parse(textwrap.dedent(inspect.getsource(inspect.unwrap(fn))))
    except IndexError:
        return False
    except (TypeError, ValueError, OSError, SyntaxError):
        return True
    return any(isinstance(node, ast.Name) and node.id == name for node in ast.walk(tree))


def each_use_counts(fn: Callable, meter: CallMeter) -> Callable:
    """``fn``, with each use of it counted as one call before it is made, so that a budget holds for what can't count itself."""
    def counted(*args: Any, **options: Any) -> Any:
        meter.record()
        return fn(*args, **options)
    return counted


def arm_targets(config: Config, component: str, impl: str) -> List[Any]:
    """The objects whose ``REQUIRES`` describe an arm: its module and ``build``, the ``module:function`` it names, or the
    implementation the code declares. An arm that cannot be found is left to ``load_impl`` to report."""
    spec = variants.split(impl)[0]
    try:
        if ":" in spec:
            module, _, attr = spec.partition(":")
            loaded = importlib.import_module(module)
            return [getattr(loaded, attr), loaded]
        loaded = importlib.import_module(f"{component}.impls.{spec}")
        return [loaded, getattr(loaded, "build", None)]
    except (ImportError, AttributeError):
        target = declared_target(config, component, spec)
        return [target] if target is not None else []


def check_parameters(fn: Callable, params: Dict[str, Any], name: str) -> Callable:
    """``fn``, or ``RunError`` when it takes none of a variant's parameters by that name: an unknown key fails the arm once,
    loudly, instead of failing every case into a 0/N row."""
    try:
        accepted = inspect.signature(fn).parameters
    except (TypeError, ValueError):
        return fn
    if not any(p.kind is p.VAR_KEYWORD for p in accepted.values()):
        unknown = sorted(set(params) - set(accepted))
        if unknown:
            raise RunError(f"{name} takes no parameter {', '.join(unknown)} (it takes: {', '.join(accepted) or 'none'})")
    return fn


def arm_files(config: Config, component: str) -> List[str]:
    """The implementations with a file in the component's ``impls``."""
    folder = config.evaluation / component / "impls"
    return sorted(m.name for m in pkgutil.iter_modules([str(folder)])) if folder.is_dir() else []


def spelled(config: Config, component: str, impl: str) -> str:
    """The implementation as it is known here, however it was typed: ``as-now`` for a file ``as_now.py``, and the other way round. What several names or none could mean is left as it is.
    The code of the project is read only for a name that no file has."""
    from esoi.optimization.leaderboard.selected_implementation import same
    if ":" in impl:
        return impl
    name, at, rest = impl.partition("@")
    for known in (arm_files, declared_targets):
        names = list(known(config, component))
        alike = [name] if name in names else [one for one in names if same(one, name)]
        if alike:
            return alike[0] + at + rest if len(alike) == 1 else impl
    return impl


def without_a_metric(config: Config, component: str) -> str:
    """What to do when the component stands for a solution that no metric measures yet, so that no implementation of it can be found; empty otherwise."""
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.registry import harness_arms
    if (config.evaluation / component / "impls").is_dir():      # there is something that measures it: only the name is wrong
        return ""
    rows = registry.load(config).every_solution()
    if any(component in [c for c, _ in harness_arms(config, r.get("metric_command", ""))] for r in rows):
        return ""
    sid = next((r["solution_id"] for r in rows if (r.get("solution_id") or "").replace("-", "_") == component.replace("-", "_")), "")
    return f"{sid} has no metric yet, so nothing says how to measure its implementations: `esoi new metric {sid} \"WHAT IT MEASURES\" --apply` writes one with its cases, then run this again" if sid else ""


def load_impl(spec: str, component: str, config: Optional[Config] = None) -> Callable:
    """``--impl name`` -> ``<component>/impls/name.py``'s ``build``, else the implementation of that name the code
    declares (needs ``config``); ``module:function`` is also accepted. A variant (``name@key=value``, see ``esoi.runtime.implementation_selection.variants``)
    resolves ``name`` and passes the parameters to its ``build(meter, **params)``."""
    if ":" in spec:
        module, _, attr = spec.partition(":")
        return getattr(importlib.import_module(module), attr)
    spec, params = variants.split(spec)
    if params:
        build = load_impl(spec, component, config)
        return lambda meter: check_parameters(build, params, spec)(meter, **params)
    try:
        return importlib.import_module(f"{component}.impls.{spec}").build
    except ModuleNotFoundError as exc:
        if exc.name not in (f"{component}.impls.{spec}", f"{component}.impls"):
            raise   # the implementation exists but one of its own imports is missing: that is the finding
        declared = declared_build(config, component, spec) if config is not None else None
        if declared is not None:
            return declared
        known = arm_files(config, component) if config is not None else []
        if config is not None:
            known += sorted(name for name in declared_targets(config, component) if name not in known)
        if config is not None and (missing := without_a_metric(config, component)):
            raise RunError(missing) from exc
        raise RunError(f"{component} has no implementation {spec!r}; known: {', '.join(known) or 'none'} (an implementation "
                       "declared with @implementation is found through the specifications: `esoi specs sync` writes them)") from exc
