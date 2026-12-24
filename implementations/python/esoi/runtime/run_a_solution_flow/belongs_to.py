"""What an answer and a kept output belong to. Both ways of writing a flow (a function, data) ask here, so an answer or an output can't be used for something else in one of them.

* An answer belongs to the person asked, the question, its choices and what was shown with it. When nothing is shown, whoever answers can only have meant the run as it stood, so the answer belongs
  to the flow's own code and to everything the run knew by then.
* A kept output belongs to the code that made it: the implementation chosen now, its files, the values that code reads from its modules, and the same for every solution it calls."""
from __future__ import annotations

import inspect
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Set, Tuple

from esoi.runtime.assemble_by_name.needs_by_call import Unfollowed, called_solutions, code_used, values_used
from esoi.runtime.implementation_selection import selection_cascade
from esoi.runtime.implementation_selection.declare import resolve
from esoi.runtime.implementation_selection.rests_on import readable_parts
from esoi.runtime.run_a_solution_flow import kept_values, run_records


CHANGED_INPUT = ("{0} changed what it was given, and a flow that goes on later gets its output and not that change; let it leave its input as it is and return the new value "
                 "(for a list, `[*items, one]` in place of `items.append(one)`)")


class NotShowable(ValueError):
    """Something handed over to be judged has no text of its own, or can't be told apart from another, so nobody could know what they judge."""


def asked(role: str, question: str, shown: Any, choices: Mapping[str, str], known: Any) -> List[Any]:
    """What an answer belongs to. ``known`` is all the run rests on so far, used when nothing is shown."""
    if shown is not None:
        return [role, question, sorted(choices.items()), kept_values.identity(shown), readable(shown)]
    if not kept_values.can_keep(known):
        kind = next(type(one).__name__ for one in readable_parts(known) if not (isinstance(one, (dict, list, tuple, set, frozenset)) or kept_values.can_keep(one)))
        raise NotShowable(f"the question shows nothing, and the flow holds a {kind}, which can't be compared with another, so an answer could be used for something else; show what is decided about "
                          "(`show=` in a function, \"show\" in data)")
    return [role, question, sorted(choices.items()), kept_values.encode(known)]


def readable(value: Any) -> Any:
    """The value as it is displayed. A thing that is no plain data and whose class writes no text for it would show little more than its address in memory, and is refused."""
    for one in readable_parts(value):
        written = any(inspect.isfunction(getattr(type(one), name)) for name in ("__str__", "__repr__"))
        if not (isinstance(one, (dict, list, tuple, set, frozenset)) or kept_values.can_keep(one) or written):
            raise NotShowable(f"a {type(one).__name__} has no text of its own, so nobody can see what it holds; show its parts, or make it a dataclass")
    return kept_values.plain(value)


def written_down(result: Any) -> Dict[str, Any]:
    """An output as a run keeps it: written so that it can be read back as it was, or why it can't be."""
    try:
        held = kept_values.encode(result)
    except kept_values.NotKept as error:
        return {"not_kept": str(error)}
    return {"output": held, "output_hash": run_records.digest(held)}


def read_back(before: Mapping[str, Any], code: str, finished: bool) -> Tuple[bool, Any]:
    """``(True, the output)`` when a kept one still holds: the same code made it, and it doesn't vary or its flow is still under way."""
    if "output" not in before or before.get("code") != code or (before.get("varies") and finished):
        return False, None
    try:
        return True, kept_values.decode(before["output"])
    except (KeyError, AttributeError, TypeError, kept_values.NotKept):    # a class it was made of has gone or changed
        return False, None


def own_code(function: Any) -> List[Any]:
    """What identifies a flow's own code: its files and the values it reads, those of the helpers it uses included; what can't be compared is left as it is, so ``asked`` can say so."""
    files, values = code_and_values(function)
    return [[Path(file).read_text(encoding="utf-8") for file in sorted(files)], values]


def code_and_values(target: Any) -> Tuple[Set[str], List[Any]]:
    files = {file for one in code_used(target) or [target if inspect.isroutine(target) else type(target)] if (file := inspect.getsourcefile(one))}
    return files, [[place, value.values() if isinstance(value, Unfollowed) else value] for place, value in values_used(target)]


def code_beneath(solution_id: str, scope: str, using: Optional[str] = None) -> str:
    """What identifies the code a call of the solution runs now."""
    files, values = used_beneath(solution_id, scope, using, set())
    chosen = selection_cascade.choose(solution_id, using, scope=scope).name
    return run_records.digest([chosen, values, [Path(file).read_text(encoding="utf-8") for file in sorted(files)]])


def used_beneath(solution_id: str, scope: str, using: Optional[str], seen: Set[Tuple[str, str]]) -> Tuple[Set[str], List[Any]]:
    """The files and the module values a call of the solution uses, those of the solutions it calls included."""
    seen.add((scope, solution_id))
    target = resolve(solution_id, using, scope=scope)
    target = getattr(target, "func", target)
    files, values = code_and_values(target)
    values = [[place, kept_values.identity(value)] for place, value in values]
    for where, other in sorted(called_solutions(target)):
        if (where, other) not in seen:
            more_files, more_values = used_beneath(other, where, None, seen)
            files |= more_files
            values += more_values
    return files, values


def scope_of(solution_id: str, runner: Any) -> Optional[str]:
    """The package whose code declares a solution known only by its id, once that code is loaded; None when no code does."""
    from esoi.runtime.assemble_by_name.entry import own_runner
    from esoi.runtime.assemble_by_name.target_lookup import declared
    from esoi.runtime.implementation_selection.selection_registry import REGISTRY
    assembler = getattr(runner, "assembler", None) or own_runner().assembler
    entry = declared(assembler, solution_id)
    return next((one.scope for one in assembler.chain() if REGISTRY.get((one.scope, solution_id)) is entry), None) if entry else None
