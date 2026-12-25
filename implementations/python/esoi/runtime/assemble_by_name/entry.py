"""One line for any solution or intent: ``run(id, input)`` returns what that solution or intent is for.

The same call works at every level of a project's hierarchy, because every level is reached through a declared interface:

    import hubofhubs
    hubofhubs.run("card-store", "rust release")       # a leaf: the store's answer to the query
    hubofhubs.run("remember-and-recall", "rust")      # a container: its composition arm's answer
    hubofhubs.run("hub-of-hubs", "latest Rust?")      # the whole repository: its top intent's root solution

A package exposes ``run = esoi.runtime.assemble_by_name.entry.runner(<its Assembler>)``; ``esoi.run`` is the same function bound to esoi's own solutions.
``run`` also takes an interface class declared with ``@solution``: ``run(CardStore)`` returns the ready handle, typed as that
Protocol, so an editor or a type checker knows its methods.
What comes back depends on the solution's declared kind (``@solution(id, kind=..., entry=...)``, see ``esoi.runtime.implementation_selection.declare``):

- ``event``: the output of the entry method for the input (a search, an answer, a routing);
- ``evaluate``: the entry's feedback or score on the artifact passed as input (a check, a judge, a guard);
- ``store``: with no input, the ready handle (a database, a card store, an index); with an input, the entry's answer to it.

An intent is reached through its root solution (the one solution of the intent that nothing inside it uses, on the selected
implementations); a sub-intent with several roots is reached as the implementation of its parent's solution that it is.
Every seat is filled from the specifications (the arm the metric selected); keywords override only what differs (``arms``,
``options``, ``provided``, ``lock``). ``environ`` defaults to the process environment. A seat that cannot run until something is
set raises ``Pending``, whose lines (and structured ``reasons``) name exactly what to set; nothing is attempted. Standard library and ``esoi`` only.
"""
from __future__ import annotations

import inspect
import os
from dataclasses import replace
from pathlib import Path
from typing import Any, Callable, List, Mapping, Optional, Tuple, Type, TypeVar, overload

from esoi.terminal_text import amount
from esoi.runtime.assemble_by_name.entry_types import EntryError, Pending
from esoi.runtime.assemble_by_name.intent_map import intent_target, library_only, packaged_map, specs_root, tree
from esoi.runtime.assemble_by_name.needs_by_call import code_used, values_used
from esoi.runtime.assemble_by_name.pending_needs import pending_for
from esoi.runtime.assemble_by_name.seat_blockers import blockers
from esoi.runtime.assemble_by_name.target_lookup import declared, locate, solution_of
from esoi.runtime.implementation_selection import call_context, declare
from esoi.runtime.implementation_selection import selection_cascade, selection_registry, settings

__all__ = ["Runner", "call_entry", "describe", "run", "runner", "targets"]


def process_environment() -> Mapping[str, str]:
    """The one place this module reads the process environment: the entry function's default ``environ``."""
    return os.environ


SHARING_OFF = "ESOI_ENTRY_SHARE"    # set to "0" to switch the sharing of one entry check off (the differential test, diagnosis)


def sharing_entries(env: Optional[Mapping[str, str]] = None) -> bool:
    """Whether entry calls are shared: only while an entry check runs (``ESOI_IN_ENTRY_CHECK``, rule S37), and not when ``ESOI_ENTRY_SHARE=0``."""
    process = process_environment() if env is None else env
    return bool(process.get("ESOI_IN_ENTRY_CHECK")) and process.get(SHARING_OFF) != "0"


def prepare(assembler: Any, target: str, environ: Optional[Mapping[str, str]], arms: Optional[Mapping[str, str]]):
    env = process_environment() if environ is None else environ
    where = locate(assembler, target)
    chosen = dict(arms or {})
    if unknown := sorted(sid for sid in chosen if not assembler.known_solution(sid) and not any((one.scope, sid) in selection_registry.REGISTRY for one in assembler.chain())):
        raise EntryError(f"arms names {', '.join(map(repr, unknown))}, which is no solution of {assembler.scope}" + "".join(f" or {one.scope}" for one in assembler.chain()[1:]))
    if where.arm:
        chosen.setdefault(where.solution_id, where.arm)
    return env, where.solution_id, chosen


def build_handle(assembler: Any, sid: str, env: Mapping[str, str], chosen: Mapping[str, str], options: Optional[Mapping[str, Any]],
                 provided: Optional[Mapping[str, Any]], lock: Any) -> Any:
    """The ready handle of a solution built from the selected arms, or ``Pending`` naming what to set."""
    from esoi.runtime.assemble_by_name.assembly_config import AssemblyConfig
    cfg = AssemblyConfig(selections=dict(chosen), options=dict(options or {}), consumer_environ=dict(env), lock=lock, share_entries=sharing_entries())
    given = dict(provided or {})
    pending = pending_for(assembler, cfg, given)          # what nothing can build yet, each with the line saying why
    lines, reasons = blockers(assembler, cfg, pending, sid, given)
    if lines:
        raise Pending(sid, lines, reasons)
    system = assembler.assemble(replace(cfg, solutions=(sid,)), given)    # only the target and what it needs
    return system[sid]


def run(target: Any, input: Any = None, *, assembler: Any, environ: Optional[Mapping[str, str]] = None,
        arms: Optional[Mapping[str, str]] = None, options: Optional[Mapping[str, Any]] = None,
        provided: Optional[Mapping[str, Any]] = None, lock: Any = None, framework: Optional[Mapping[str, Any]] = None) -> Any:
    """Run the solution or intent ``target`` on ``input`` and return what its declared kind returns (module docstring). Given an
    interface class declared with ``@solution`` instead of an id, return the ready handle. Packages bind ``assembler`` with
    ``runner``; callers write ``<package>.run(id, input)``. Every call carries the interpretive framework in its context
    (``esoi.runtime.implementation_selection.call_context``): the layer passed as ``framework`` (a person's), else the project's, else the author's."""
    if framework is not None:
        with call_context.using_framework(framework):
            return run(target, input, assembler=assembler, environ=environ, arms=arms, options=options, provided=provided, lock=lock)
    call_context.framework()   # resolved once for this call, whatever the caller is (an outer using_framework block keeps its own)
    handle_only = not isinstance(target, str)
    env, sid, chosen = prepare(assembler, solution_of(assembler, target) if handle_only else target, environ, arms)
    if not handle_only:
        try:
            answer = run_one(assembler, sid, env, chosen, input, options, provided, lock, handle_only)
            from esoi.runtime.run_a_solution_flow import run_records
            run_records.resolve_failures(sid)   # a run that works closes the failures of earlier runs of it
            return answer
        except Exception as error:   # a failed run is kept as a record, and `esoi next` returns the way back; the error still reaches the caller
            from esoi.runtime.run_a_solution_flow import run_records
            if not isinstance(error, (EntryError, Pending)) and not os.environ.get("ESOI_IN_ENTRY_CHECK"):   # the entry check runs every example to see whether it answers: its failures are findings (S37), not failures of a person's run
                run_records.record_failure(sid, chosen.get(sid, ""), input, error, where="esoi.run")
                say_where(error, assembler, sid, env, chosen)
            raise
    return run_one(assembler, sid, env, chosen, input, options, provided, lock, handle_only)


def say_where(error: Exception, assembler: Any, sid: str, env: Mapping[str, str], chosen: Mapping[str, str]) -> None:
    """Add to a failed run's error which implementation ran, where its code is and what chose it, as a direct call does (``declare.Solution.where``)."""
    entry = declared(assembler, sid)
    scope = next((one.scope for one in assembler.chain() if selection_registry.REGISTRY.get((one.scope, sid)) is entry), "")
    try:
        choice = selection_cascade.choose(sid, chosen.get(sid), env, scope)
        place = declare.place_of(declare.resolve(sid, chosen.get(sid), environ=env, scope=scope))
    except Exception:    # nothing could be chosen, which the error already says
        return
    if not any(note.startswith(f"{sid} runs ") for note in getattr(error, "__notes__", ())):
        error.add_note(f"{sid} runs {choice.name} at {place}, chosen by {choice.layer}" + (f" ({choice.source})" if choice.source else ""))


def run_one(assembler: Any, sid: str, env: Mapping[str, str], chosen: Mapping[str, str], input: Any, options: Optional[Mapping[str, Any]], provided: Optional[Mapping[str, Any]],
            lock: Any, handle_only: bool) -> Any:
    """The part of ``run`` after the target is resolved (``run`` records a failure around it)."""
    entry = declared(assembler, sid)
    if entry is None:
        raise EntryError(f"{sid} declares no interface: declare it with @solution({sid!r}, kind=..., entry=...) on a Protocol or "
                         "a function where it lives (rule S37)", code="no-entry")
    if handle_only:
        return build_handle(assembler, sid, env, chosen, options, provided, lock)
    if not inspect.isclass(entry.interface):     # a function solution is its own entry
        scope = next(one.scope for one in assembler.chain() if selection_registry.REGISTRY.get((one.scope, sid)) is entry)
        return kept_answer(sid, entry, input, chosen, options, env, lambda: declare.resolve(sid, chosen.get(sid), environ=env, scope=scope),
                           lambda: run_function(assembler, sid, entry, env, chosen, input, (options, provided, lock)),
                           lambda: implementations_beneath(assembler, sid, chosen, options, provided, lock))
    handle = interface_handle(assembler, sid, entry, env, chosen, (options, provided, lock))
    if entry.kind == "store" and input is None:
        return handle
    return kept_answer(sid, entry, input, chosen, options, env, lambda: getattr(handle, entry.entry), lambda: entry_answer(sid, entry, handle, input),
                       lambda: implementations_beneath(assembler, sid, chosen, options, provided, lock))


def implementations_beneath(assembler: Any, sid: str, chosen: Mapping[str, str], options: Optional[Mapping[str, Any]], provided: Optional[Mapping[str, Any]],
                            lock: Any) -> List[Tuple[str, List[Any], List[Any]]]:
    """``(solution:implementation, the code it uses, the values that code reads from its modules)`` for everything a run of ``sid`` would use, helpers included, so that a kept answer is
    replaced when any of it changes."""
    from esoi.runtime.assemble_by_name.assembly_config import AssemblyConfig
    if provided:
        raise Varies(f"{', '.join(sorted(provided))}: an object that was passed in, whose code isn't read")
    cfg = AssemblyConfig(selections=dict(chosen), options=dict(options or {}), lock=lock)
    members = sorted(assembler.closure(cfg, dict(provided or {}), solutions=(sid,)), key=lambda one: one.label)
    if reuse_setting(assembler, sid).value != "always" or reuse_setting(assembler, sid).why != "declared":
        for one in members:
            found = reuse_setting(assembler, one.label.partition(":")[0], one.target)
            if found.value == "never":
                raise Varies(f"{one.label}: {found.why}")
    from esoi.runtime.run_a_solution_flow import kept_values
    return [(one.label, code_used(one.target) or [one.target], [[place, kept_values.identity(value)] for place, value in values_used(one.target)]) for one in members]


def reuse_setting(assembler: Any, sid: str, target: Any = None) -> settings.Setting:
    """Whether an answer of the solution may be reused, and what says so (``settings.setting``)."""
    scope = next((one.scope for one in assembler.chain() if (one.scope, sid) in selection_registry.REGISTRY), assembler.scope)
    return settings.setting("keep", sid, scope, target)


class Varies(ValueError):
    """An answer that is not kept, because something it rests on can answer differently the next time."""


LAST: dict = {"reused": False}   # whether the latest ``run`` was served from a kept output (read it right after the call)


def kept_answer(sid: str, entry: Any, input: Any, chosen: Mapping[str, str], options: Optional[Mapping[str, Any]], env: Mapping[str, str],
                implementation: Callable[[], Any], compute: Callable[[], Any], beneath: Callable[[], List[Tuple[str, List[Any], List[Any]]]] = lambda: []) -> Any:
    """The answer of an ``event`` or ``evaluate`` solution, kept: the same solution, implementation version, input and parameters (the arms chosen, the
    options and the interpretive framework) are answered from the kept output (``esoi.runtime.reuse_outputs.reuse``); a changed input, parameter or implementation computes
    again and replaces it. An entry check runs the example itself, since a kept answer would say it still works. ``ESOI_REUSE=never`` turns it off, and so does ``keep="never"`` on the declaration of the solution, or of any
    solution a run of it calls, for one whose result can vary or that changes something. An answer that can't be written
    down and read back as it was (``kept_values``) is returned without being kept, and so is one of code that changed its input, and every answer to a call whose input or options hold something that is not data (a client, a function): such a thing can only be named by
    its address in memory, which another object may have later, and the kept answer would then be given to a different call."""
    from esoi.runtime.reuse_outputs import reuse
    from esoi.runtime.run_a_solution_flow import kept_values
    LAST["reused"] = False
    if entry.kind not in ("event", "evaluate") or entry.keep == "never" or os.environ.get("ESOI_IN_ENTRY_CHECK") or (env.get("ESOI_REUSE", "") or "").strip().lower() == "never":
        return compute()
    try:
        asked, given = kept_values.encode(input), kept_values.encode(dict(options or {}))      # NotKept here means the call holds something that is not data, so nothing names it reliably
        method = implementation()
        owner = getattr(method, "__self__", None)
        arm = f"{type(owner).__module__}.{type(owner).__qualname__}" if owner is not None else f"{getattr(method, '__module__', '')}.{getattr(method, '__qualname__', '')}"
        parameters = {"arms": dict(chosen), "arm": arm, "options": given, "framework": repr(call_context.framework())}   # the arm that runs is part of the key
        used = beneath()
        version = reuse.version_of(method, type(owner) if owner is not None else method, *(each for _, code, _ in used for each in code))   # and so is the code of its module, and of every implementation beneath it
        parameters["beneath"] = [[label, values] for label, _, values in used]
        found = reuse.lookup(sid, asked, parameters, version, "always")
    except (TypeError, ValueError):
        found = None
    if found is None:    # outside the handler, so an error of the solution doesn't open with why its answer isn't kept
        return compute()
    if found["reused"]:
        try:
            answer = kept_values.decode(found["outputs"])
            LAST["reused"] = True
            return answer
        except (KeyError, AttributeError, TypeError, ValueError):    # a class it was made of has gone or changed: it is worked out again
            pass
    outputs = compute()
    try:
        held, changed = kept_values.encode(outputs), kept_values.encode([input, dict(options or {})]) != [asked, given]
    except (TypeError, ValueError):
        return outputs
    if not changed:    # code that changes its input does something for its caller that a kept answer would leave out
        reuse.record(sid, asked, parameters, version, held)
    return outputs


def interface_handle(assembler: Any, sid: str, entry: Any, env: Mapping[str, str], chosen: Mapping[str, str], rest: tuple) -> Any:
    """The ready handle of a solution declared on an interface class; it must declare its kind and entry."""
    if not entry.kind or not entry.entry:
        raise EntryError(f"{sid} declares no kind or entry: add kind=\"event\"|\"evaluate\"|\"store\" and entry=\"<method>\" to its "
                         f"@solution on {entry.interface.__name__} (rule S37)", code="no-entry")
    options, provided, lock = rest
    return build_handle(assembler, sid, env, chosen, options, provided, lock)


def entry_answer(sid: str, entry: Any, handle: Any, input: Any) -> Any:
    """What the entry method answers for the input; an ``evaluate`` entry needs an artifact to evaluate."""
    if entry.kind == "evaluate" and input is None:
        raise EntryError(f"{sid} evaluates an artifact: pass it as the input (for example {entry.example!r})")
    return call_entry(getattr(handle, entry.entry), input)


def run_function(assembler: Any, sid: str, entry: Any, env: Mapping[str, str], chosen: Mapping[str, str], input: Any,
                 rest: tuple = (None, None, None)) -> Any:
    """Run a solution that is a function, its own entry, as a system: a choice made for this run holds for every solution called beneath it."""
    scope = next(one.scope for one in assembler.chain() if selection_registry.REGISTRY.get((one.scope, sid)) is entry)
    if input is None and entry.example is None:
        raise EntryError(f"{sid} takes an input")
    options, provided, lock = rest
    top = {} if lock is not None else {sid: selection_cascade.choose(sid, chosen.get(sid), env, scope).name}
    return call_entry(build_handle(assembler, sid, env, {**top, **chosen}, options, provided, lock), input)


def call_entry(method: Callable[..., Any], input: Any) -> Any:
    """Pass the input as the entry's one argument. A mapping whose keys are all parameter names of the entry, when the entry
    takes more than one parameter, goes in as keywords instead (``{"goal": ..., "brief": ...}``). Read from the signature only."""
    if isinstance(input, Mapping) and input:
        params = {p.name for p in inspect.signature(method).parameters.values()
                  if p.name != "self" and p.kind not in (p.VAR_POSITIONAL, p.VAR_KEYWORD)}
        if len(params) > 1 and set(input) <= params:
            return method(**input)
    return method(input)


Interface = TypeVar("Interface")


class Runner:
    """``run`` bound to one package's Assembler. ``run(id, input=None, **overrides)`` runs an id; ``run(CardStore)`` with an interface
    class declared by ``@solution`` returns the ready handle, typed as that class."""

    def __init__(self, assembler: Any):
        self.assembler = assembler
        self.__name__ = "run"
        self.__doc__ = run.__doc__

    @overload
    def __call__(self, target: Type[Interface], input: Any = None, **overrides: Any) -> Interface: ...

    @overload
    def __call__(self, target: str, input: Any = None, **overrides: Any) -> Any: ...

    def __call__(self, target: Any, input: Any = None, **overrides: Any) -> Any:
        return run(target, input, assembler=self.assembler, **overrides)


def runner(assembler: Any) -> Runner:
    """``run`` bound to one package's Assembler: ``hubofhubs.run = esoi.runtime.assemble_by_name.entry.runner(HUB)``."""
    return Runner(assembler)


def targets(assembler: Any) -> List[Tuple[str, str, str, Any]]:
    """Every id the package's one line can be called with: ``(id, level, kind, example)`` for each solution of its specifications or
    packaged intent map (own scope only) and each intent. ``kind`` is empty where no interface is declared yet."""
    assembler.prepare()
    root = specs_root(assembler)
    out: List[Tuple[str, str, str, Any]] = []

    def row(ident: str, level: str, sid: str) -> Tuple[str, str, str, Any]:
        entry = declared(assembler, sid)
        return (ident, level, (entry.kind if entry is not None else "") or "", entry.example if entry is not None else None)
    if root is None:
        packaged = packaged_map(assembler) or {}
        out += [row(sid, "solution", sid) for sid in sorted(s for s, scope in packaged.get("scopes", {}).items() if scope == assembler.scope)]
        out += [row(iid, "intent", info["root"]) for iid, info in sorted(packaged.get("intents", {}).items())]
        return out
    found, solutions, _ = tree(root)
    out += [row(sid, "solution", sid) for sid in sorted(solutions)]
    for iid in sorted(found):
        if library_only(found[iid]):
            continue
        try:
            out.append(row(iid, "intent", intent_target(iid, root).solution_id))
        except EntryError:
            out.append((iid, "intent", "", None))
    return out


def describe(value: Any, limit: int = 3) -> str:
    """A short printable form of an entry's result, for the README and the metric's report."""
    if isinstance(value, (list, tuple)):
        head = [describe(v, 0) for v in value[:limit]]
        return f"{amount(len(value), 'item')}" + (": " + "; ".join(head) if head else "")
    if isinstance(value, Mapping):
        return "{" + ", ".join(f"{k}: {str(v)[:40]}" for k, v in list(value.items())[:limit]) + "}"
    text = str(value)
    return text if len(text) <= 160 else text[:157] + "..."


SELF_DECLARING = ("esoi.understanding.spec_search.spec_index", "esoi.understanding.spec_search.spec_search",
                  "esoi.optimization.when_metrics_are_run.public_evidence.evidence_grading",
                  "esoi.optimization.when_metrics_are_run.know_what_a_result_measures.staleness")


def own_modules(package: Path) -> Tuple[str, ...]:
    """Every module of esoi that declares a solution: the root's ``apply_esoi``, each solution's ``interface.py`` beside its code, and the
    few modules that declare a solution in the file that does its work."""
    interfaces = sorted("esoi." + ".".join(p.relative_to(package).with_suffix("").parts) for p in package.rglob("interface.py"))
    return ("esoi.ui.apply_esoi", *interfaces, *SELF_DECLARING)


def own_runner() -> Runner:
    """``run`` bound to esoi's own solutions (each ``interface.py``), with this checkout's specifications when there is one."""
    from esoi.runtime.assemble_by_name.assemble import Assembler
    package = Path(__file__).resolve().parents[2]
    root = package.parents[2] if (package.parents[2] / "esoi.toml").is_file() else None
    return runner(Assembler("esoi", package, modules=own_modules(package), records=root))
