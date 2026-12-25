"""Build the parts of a program in dependency order from the chosen arms, injecting each need by name, failing on a cycle or an unmet need."""
from __future__ import annotations

import functools
import inspect
import logging
from dataclasses import replace
from typing import Any, Dict, Iterator, List, Mapping, Optional, Tuple

from esoi.terminal_text import plural
from esoi.runtime.assemble_by_name import entry_trace
from esoi.runtime.assemble_by_name.arm_inspection import builder_of, config_hash, package_version
from esoi.runtime.assemble_by_name.assembly import Assembly
from esoi.runtime.assemble_by_name.assembly_config import AssemblyConfig
from esoi.structure.intent_registry.interface import AssemblyError
from esoi.runtime.assemble_by_name.environ_options import environ_fill
from esoi.runtime.assemble_by_name.lazy_need import LazyNeed
from esoi.runtime.assemble_by_name.wiring import Wiring, enter_on_call
from esoi.runtime.implementation_selection import variants
from esoi.runtime.implementation_selection.running_system import bound, inside

log = logging.getLogger("esoi.runtime.assemble_by_name.assemble")

SHARED: Dict[Any, Tuple[bool, Any]] = {}   # (part, entry, arguments) -> (raised, the value or the exception), for the running entry check only


def freeze(value: Any) -> Any:
    """A hashable key of an argument, equal for equal values; raises ``TypeError`` for what cannot be hashed (it is then not shared)."""
    if isinstance(value, Mapping):
        return ("map", tuple(sorted(((freeze(k), freeze(v)) for k, v in value.items()), key=repr)))
    if isinstance(value, (list, tuple)):
        return (type(value).__name__, tuple(freeze(one) for one in value))
    if isinstance(value, (set, frozenset)):
        return ("set", frozenset(freeze(one) for one in value))
    hash(value)
    return (type(value).__name__, value)


def share_entry(obj: Any, name: str, part: Any) -> None:
    """Replace the entry method ``name`` of the instance ``obj`` by one that runs once per ``part`` and arguments within the entry
    check and hands its outcome (the value, or the exception it raised) to every later caller. The same instance method is what a
    composite's need and the check's own call reach, because both get the part from ``construct``."""
    method = getattr(obj, name, None)
    if not callable(method) or getattr(method, "entry_shared", False):
        return

    @functools.wraps(method)
    def shared(*args: Any, **kwargs: Any) -> Any:
        try:
            key = (part, freeze(args), freeze(kwargs))
        except TypeError:
            return method(*args, **kwargs)
        if key in SHARED:
            entry_trace.again(key)
            raised, held = SHARED[key]
            if raised:
                raise held
            return held
        try:
            with entry_trace.part(key):
                value = method(*args, **kwargs)
        except Exception as error:
            SHARED[key] = (True, error)
            raise
        if not isinstance(value, Iterator):    # a generator is used up by its first reader
            SHARED[key] = (False, value)
        return value
    shared.entry_shared = True
    try:
        setattr(obj, name, shared)
    except (AttributeError, TypeError):    # slots or a frozen object: it runs as before
        pass


def reachable(assembler: Any, cfg: AssemblyConfig, sid: str) -> List[str]:
    """The solutions ``sid`` needs, directly or through other needs, on the arms ``cfg`` picks (what a selection or an option could change)."""
    seen: List[str] = []
    todo = [sid]
    while todo:
        one = todo.pop()
        picked = assembler.pick(one, None, cfg)
        if one in seen or picked is None:
            continue
        seen.append(one)
        todo.extend(assembler.needed(assembler.load(one, variants.split(picked.name)[0]), lazy=True))
    return sorted(seen)


def share_part(assembler: Any, cfg: AssemblyConfig, sid: str, picked: Any, options: Mapping[str, Any], obj: Any) -> None:
    """Under an entry check, share the entry method of a part built from a solution declared on an interface class."""
    from esoi.runtime.assemble_by_name.target_lookup import declared
    entry = declared(assembler, sid)
    if entry is None or not inspect.isclass(entry.interface) or not entry.entry:
        return
    below = reachable(assembler, cfg, sid)    # only what the part builds on can change it: a composite's own arm does not
    changes = [(one, cfg.selections.get(one), cfg.options.get(one)) for one in below if one != sid and (one in cfg.selections or one in cfg.options)]
    part = (assembler.scope, sid, picked.name, entry.entry, repr(sorted(options.items(), key=repr)),
            repr(sorted(cfg.consumer_environ.items())), repr(changes))
    share_entry(obj, entry.entry, part)


def reject_unknown(sid: str, arm: str, params: Mapping[str, inspect.Parameter], kwargs: Mapping[str, Any], options: Mapping[str, Any]) -> None:
    """Raise ``AssemblyError`` when an option names a parameter the arm lacks or one already filled by a need."""
    extra = [k for k in options if k not in params or k in kwargs]
    if extra:
        raise AssemblyError(f"{sid} ({arm}) has no {plural('option', extra)} {', '.join(extra)}; its parameters: "
                            f"{', '.join(p for p in params if p != 'self' and p not in kwargs) or 'none'}")


def check_arguments(sid: str, arm: str, target: Any, kwargs: Mapping[str, Any], options: Mapping[str, Any], chain: List[Tuple[str, str]]) -> None:
    """Raise ``AssemblyError`` when the options name a parameter the arm lacks, or a required parameter has neither a need nor an option."""
    builder = builder_of(target)
    params = inspect.signature(builder).parameters if builder is not None else {}
    reject_unknown(sid, arm, params, kwargs, options)
    missing = [name for name, par in params.items() if name != "self" and name not in kwargs and name not in options and required(par)]
    if missing:
        chain_text = " -> ".join([p for p, a in chain] + [sid])
        raise AssemblyError(f"{sid} ({arm}) needs {plural('option', missing)} {', '.join(missing)} (chain: {chain_text}); remedy: "
                            f"pass options={{{sid!r}: {{{', '.join(repr(m) + ': ...' for m in missing)}}}}} or "
                            f"provided={{{sid!r}: ...}}")


def required(par: inspect.Parameter) -> bool:
    """Whether a parameter must be given: no default and not variadic."""
    return par.default is par.empty and par.kind not in (par.VAR_POSITIONAL, par.VAR_KEYWORD)


def construct(assembler: Any, cfg: AssemblyConfig, sid: str, picked: Any, chain: List[Tuple[str, str]], build: Any,
              wiring: Wiring) -> Tuple[Any, Any, str]:
    """``(target, object, reason)`` for one picked arm: its options filled from the variant and the environment, its needs built
    (lazily where declared) and injected, a class or factory called, anything else taken as the instance. The solutions its code calls are
    built first, so an unmet one is refused here. An implementation of a function solution is the part itself: its options and the parts it is
    handed are fixed, and it runs inside the system."""
    entry_trace.built(sid)
    base, variant_options = variants.split(picked.name)    # a selected variant (arm@option=value) is its base arm with options
    target = assembler.load(sid, base)
    options = {**variant_options, **dict(cfg.options.get(sid, {}))}
    filled = environ_fill(target, options, cfg.consumer_environ)
    options.update({option: str(cfg.consumer_environ[variable]).strip() for option, variable in filled.items()})
    lazy = assembler.lazy_needs_of(target)
    below = chain + [(sid, picked.name)]
    kwargs = {param: (LazyNeed(need, lambda need=need, below=below: build(need, below)) if param in lazy else build(need, below))
              for param, need in assembler.needs_of(target).items()}
    calls = assembler.calls_of(target)
    for need in calls:
        build(need, below)
    if assembler.is_function(sid) and callable(target):
        reject_unknown(sid, picked.name, inspect.signature(target).parameters, kwargs, options)
        obj = bound(functools.partial(target, **kwargs, **options) if kwargs or options else target, wiring)
    elif inspect.isclass(target) or inspect.isfunction(target):   # a class or factory is built; anything else is an instance
        check_arguments(sid, picked.name, target, kwargs, options, chain)
        with inside(wiring):
            obj = target(**kwargs, **options)
        obj = enter_on_call(obj, wiring) if calls else obj
    else:
        obj = target
    if cfg.share_entries:
        share_part(assembler, cfg, sid, picked, options, obj)
    from_env = ", options from consumer environ: " + ", ".join(f"{o} <- {v}" for o, v in filled.items()) if filled else ""
    why = ", reasons: " + "; ".join(picked.reasons) if picked.reasons else ""
    reason = (f"{sid} -> {picked.name} (layer: {picked.layer}, package version {package_version(target)}, "
              f"config hash {config_hash(options)}{from_env}{why})")
    return target, obj, reason


def refuse_unmet_requirements(assembler: Any, cfg: AssemblyConfig, given: Mapping[str, Any], roots: List[str]) -> None:
    """Raise ``AssemblyError`` before any part is built when an arm the assembly would use declares a requirement of the
    environment that is unmet (a variable, key, package, program or network it cannot run without) and that no option fills,
    naming the chain of needs that led to it and the remedy. Needs a part takes lazily are checked when they are first used."""
    from esoi.runtime.assemble_by_name.pending_needs import unmet_requirement_remedy
    seen: set = set()

    def visit(sid: str, chain: List[Tuple[str, str]]) -> None:
        if sid in seen or sid in given:
            return
        seen.add(sid)
        picked = assembler.pick(sid, None, cfg)
        if picked is None:
            return    # a need nothing meets is named by the build itself
        base, variant_options = variants.split(picked.name)
        target = assembler.load(sid, base)
        options = {**variant_options, **dict(cfg.options.get(sid, {}))}
        remedy = unmet_requirement_remedy(target, cfg, sid, options)
        if remedy:
            raise AssemblyError(f"{sid} ({picked.name}) has an unmet requirement of the environment (chain: "
                                f"{' -> '.join([p for p, a in chain] + [sid])}); remedy: {remedy}")
        for need in assembler.needed(target):
            visit(need, chain + [(sid, picked.name)])

    for sid in roots:
        visit(sid, [])


def assemble_defaults(assembler: Any, config: Optional[AssemblyConfig] = None, provided: Optional[Mapping[str, Any]] = None) -> Assembly:
    """Build every solution of the scope that its chosen arm (explicit name, selections, then the package default) can build
    with what was passed, and report the rest in ``Assembly.pending`` instead of raising. With no arguments this is the
    zero-configuration call; a consumer passes only what differs: ``names``/``selections`` for an arm, ``options`` for its
    arguments, ``provided`` for objects it owns."""
    cfg = config or AssemblyConfig()
    given = dict(provided or {})
    assembler.prepare()
    pending = assembler.pending_needs(cfg, given)
    wanted = tuple(sid for sid in assembler.visible() if sid not in pending)
    built = assembler.assemble(replace(cfg, solutions=wanted), given)
    return Assembly(built.assembler, built.config, {sid: (built.objects[sid], built.reason_by_solution[sid], built.choices.get(sid),
                                                       built.implementations.get(sid)) for sid in built.objects}, pending)


def assemble(assembler: Any, config: Optional[AssemblyConfig] = None, provided: Optional[Mapping[str, Any]] = None) -> Assembly:
    """Build the solutions a consumer uses, in dependency order, once. A provided object wins for its solution; otherwise
    the cascade's arm is built with its needs injected and its ``options`` passed. A cycle or an unmet need fails here,
    naming the chain. The result is frozen: its choices and implementations are fixed."""
    cfg = config or AssemblyConfig()
    given = dict(provided or {})
    assembler.prepare()
    assembler.selection_environ(cfg)
    for sid in cfg.reasons:
        assembler.reasons_for(sid, cfg)
    for sid, obj in given.items():
        assembler.check_provided(sid, obj)
    built: Dict[str, Tuple[Any, str, Any, Any]] = {}
    wiring = Wiring(assembler)

    def need_error(chain: List[Tuple[str, str]], sid: str) -> AssemblyError:
        remedy = f"remedy: pass provided={{{sid!r}: ...}} or register an arm for it"
        if not chain:
            return AssemblyError(f"{sid}: no arm, not provided; {remedy}")
        parent, arm = chain[-1]
        return AssemblyError(f"{parent} ({arm}) needs {sid}: no arm, not provided (chain: "
                             f"{' -> '.join([p for p, a in chain] + [sid])}); {remedy}")

    def build(sid: str, chain: List[Tuple[str, str]]) -> Any:
        if sid in built:
            return built[sid][0]
        ring = [p for p, a in chain]
        if sid in ring:
            raise AssemblyError("dependency cycle: " + " -> ".join(ring[ring.index(sid):] + [sid]))
        if sid in given:
            reason = (f"{sid} -> {type(given[sid]).__name__} (layer: consumer provided, package version "
                      f"{package_version(given[sid])}, config hash {config_hash({})})")
            built[sid] = (given[sid], reason, None, None)
            wiring.parts[sid] = given[sid]
            return given[sid]
        picked = assembler.pick(sid, None, cfg)
        if picked is None:
            raise need_error(chain, sid)
        target, obj, reason = construct(assembler, cfg, sid, picked, chain, lambda need, below: build(need, below), wiring)
        built[sid] = (obj, reason, picked, target)
        wiring.parts[sid] = obj
        return obj

    wiring.build = lambda sid: build(sid, [])    # for a need only found while running
    roots = list(cfg.solutions) or sorted(set(given) | set(assembler.with_a_default(cfg)))
    for sid in roots:
        assembler.check_solution(sid)
    refuse_unmet_requirements(assembler, cfg, given, roots)   # the start is refused before any part is built
    for sid in roots:
        build(sid, [])
    for item in built.values():
        log.info(item[1])
    return Assembly(assembler, cfg, built)
