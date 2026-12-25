"""Find the solutions that cannot be built from defaults alone, each with one line saying what the consumer must pass."""
from __future__ import annotations

import inspect
from dataclasses import replace
from typing import Any, Callable, Dict, List, Mapping, Optional

from esoi.runtime.assemble_by_name.environment_needs import checking, declarations
from esoi.runtime.assemble_by_name import entry_trace
from esoi.runtime.assemble_by_name.arm_inspection import builder_of
from esoi.runtime.assemble_by_name.assembly_config import AssemblyConfig
from esoi.runtime.assemble_by_name.environ_options import environ_fill, environ_lacking
from esoi.runtime.implementation_selection import selection_registry

PENDING: Dict[Any, "Pending"] = {}   # what ``pending_for`` hands to every id with the same choices, for the running entry check only


class Pending:
    """``{solution_id: one line}`` for each solution that cannot be built from defaults alone, worked out when it is asked for (see ``pending_needs``)."""

    def __init__(self, assembler: Any, config: AssemblyConfig, provided: Mapping[str, Any]):
        assembler.prepare()
        self.assembler, self.config, self.provided = assembler, config, provided
        self.found: Dict[str, str] = {}
        self.state: Dict[str, bool] = {}

    def can_be_built(self, sid: str) -> bool:
        if sid in self.state:
            return self.state[sid]
        self.state[sid] = True   # a cycle is left for assemble to name
        if sid in self.provided:
            return True
        try:
            picked = self.assembler.pick(sid, None, self.config)
        except Exception:
            del self.state[sid]    # the next to ask gets the error too
            raise
        line = no_arm_line(self.assembler, sid) if picked is None else pending_line(self.assembler, self.config, sid, picked.name, self.can_be_built)
        if line:
            self.found[sid] = line
        self.state[sid] = sid not in self.found
        return self.state[sid]

    def __contains__(self, sid: str) -> bool:
        if sid in self.state:
            return not self.state[sid]
        with entry_trace.apart():    # which seats wait and why is recorded for the ones an id reaches (``seat_blockers``)
            return not self.can_be_built(sid)

    def __getitem__(self, sid: str) -> str:
        return self.found[sid]

    def named_in(self, line: str) -> List[str]:
        """The pending solutions a line speaks of, in the order they were found."""
        among = [sid for sid in self.assembler.visible() if sid in line and sid in self]
        return [sid for sid in self.found if sid in among]


def pending_for(assembler: Any, config: AssemblyConfig, provided: Mapping[str, Any]) -> Pending:
    """What is pending, for a caller that builds one solution: only what that one reaches is worked out. As for all of them (``pending_needs``), a name a layer supplies that is unknown raises,
    whichever solution it is for. In an entry check the ids that make the same choices share one answer; a choice that names what would be picked anyway is no difference."""
    if not config.share_entries or provided or config.lock is not None or config.selection_environ or config.names:
        return checked(Pending(assembler, config, provided))
    plain, differs = replace(config, selections={}), {}
    for sid, name in config.selections.items():
        usual = assembler.pick(sid, None, plain)
        if usual is None or usual.name != name:
            differs[sid] = name
    key = (id(assembler), len(selection_registry.REGISTRY), repr(sorted(differs.items())), repr(sorted(config.options.items())), repr(sorted(config.consumer_environ.items())))
    if key not in PENDING:
        PENDING[key] = checked(Pending(assembler, replace(config, selections=differs), provided))
    return PENDING[key]


def checked(pending: Pending) -> Pending:
    """``pending`` once every solution's choice was looked up, so that a mistake in any of them is raised."""
    for sid in pending.assembler.visible():
        if sid not in pending.provided:
            pending.assembler.pick(sid, None, pending.config)
    return pending


def pending_needs(assembler: Any, config: AssemblyConfig, provided: Mapping[str, Any]) -> Dict[str, str]:
    """``{solution_id: one line}`` for each solution of the scope that cannot be built from defaults alone: no layer names an
    arm, the arm cannot be loaded, it needs a constructor argument that is not a solution (pass it in ``options``), or it needs
    a solution that is itself pending. A name a layer supplies that is unknown still raises: that is the caller's mistake."""
    pending = Pending(assembler, config, provided)
    for sid in assembler.visible():
        pending.can_be_built(sid)
    return pending.found


def no_arm_line(assembler: Any, sid: str) -> str:
    """The pending line of a solution no layer names an arm for."""
    available = ", ".join(assembler.names(sid))
    return (f"{sid}: no selected arm; pass arms={{{sid!r}: <one of {available}>}}" if available
            else f"{sid}: no arm yet; pass provided={{{sid!r}: <your object>}}")


def missing_arguments(target: Any, needs: Mapping[str, str], options: Mapping[str, Any]) -> List[str]:
    """Constructor parameters of the target that are no need, no option and have no default."""
    builder = builder_of(target)
    return [name for name, par in (inspect.signature(builder).parameters.items() if builder is not None else [])
            if name != "self" and name not in needs and name not in options and par.default is par.empty
            and par.kind not in (par.VAR_POSITIONAL, par.VAR_KEYWORD)]


def unmet_requirement_remedy(target: Any, config: AssemblyConfig, sid: str, options: Optional[Mapping[str, Any]] = None) -> str:
    """The remedy line for the target's declared requirements that fail and that no option given for the solution fills
    (``options`` are the ones an assembly built the part with, a selected variant's included; default: the config's)."""
    given_options = config.options.get(sid, {}) if options is None else options
    return checking.remedy_line(
        one for one in checking.check(declarations.declared(target), config.consumer_environ)
        if not (isinstance(one.requirement, declarations.Env) and one.requirement.option in given_options)
        and not (isinstance(one.requirement, declarations.Api) and one.requirement.key is not None
                 and one.requirement.key.option in given_options))


def pending_line(assembler: Any, config: AssemblyConfig, sid: str, arm: str, check: Callable[[str], bool]) -> str:
    """Why the picked arm cannot be built from defaults alone (empty when it can)."""
    try:
        target = assembler.load(sid, arm)
        needs = assembler.needs_of(target)
    except Exception as error:
        return f"{sid} ({arm}): cannot be loaded ({error}); install what it needs or pass provided={{{sid!r}: ...}}"
    options = {**config.options.get(sid, {}), **environ_fill(target, config.options.get(sid, {}), config.consumer_environ)}
    return blocked_line(sid, arm, (environ_lacking(target, config.options.get(sid, {}), config.consumer_environ),
                                   unmet_requirement_remedy(target, config, sid), [] if assembler.is_function(sid) else missing_arguments(target, needs, options),
                                   [need for need in assembler.needed(target) if not check(need)]))


def blocked_line(sid: str, arm: str, found: tuple) -> str:
    """The first reason that applies, in order: a variable to set, an unmet requirement, a missing option, a seat it waits on."""
    lacking, remedy, missing, unmet = found
    if lacking:
        return (f"{sid} ({arm}): set " + "; ".join(f"{' or '.join(names)} (option {' or '.join(repr(o) for o in group)})"
                for group, names in lacking.items()) + f" in the environ mapping you pass, or pass options={{{sid!r}: {{...}}}}")
    if remedy:
        return f"{sid} ({arm}): {remedy}"
    if missing:
        return f"{sid} ({arm}): pass options={{{sid!r}: {{{', '.join(repr(m) + ': ...' for m in missing)}}}}}"
    if unmet:
        return f"{sid} ({arm}): needs {', '.join(unmet)}; see those lines"
    return ""
