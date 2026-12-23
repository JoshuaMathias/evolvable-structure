"""The interface of Measure change quality: one result for one change, from what applies to it and nothing else.

``change_selection.select`` says what applies: whose solution is changed, the rules, and the measures its tags call for. This module asks whether the rules hold and puts the parts together. It calls no
model and chooses no rule: the caller supplies both the model and the selection, which is the one its author was handed before writing.

The parts stay apart. ``structure_fit`` asks where the work sits, ``screen_quality`` asks whether a person understands a screen, and here each rule is asked for itself. A measure that is called for and
was not made is owed, and never counts as passed."""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.understanding.spec_search.change_selection import Rule, Selection

__all__ = ["BROKEN", "ChangeQualityMeasuring", "HOLDS", "NOT_SHOWN", "Reading", "Verdict", "prompt", "read", "together"]

HOLDS, BROKEN, NOT_SHOWN = "holds", "broken", "not shown"
TRACKED = ("measure-screen-quality",)      # said as advice and kept listed by the project's records; never stops a change


@dataclass(frozen=True)
class Reading:
    rule: str
    result: str         # holds, broken or not shown
    where: str          # what breaks it, named so it can be found


@dataclass(frozen=True)
class Verdict:
    passed: bool
    refused_by: Tuple[str, ...]          # the measures and rules that stop it
    owed: Tuple[str, ...]                # the measures called for and not made
    advice: Tuple[Reading, ...]          # broken rules that do not stop it

    def as_dict(self) -> Dict[str, Any]:
        return {"passed": self.passed, "refused_by": list(self.refused_by), "owed": list(self.owed), "advice": [{"rule": r.rule, "where": r.where} for r in self.advice]}


def prompt(rules: Sequence[Rule], shown: str) -> str:
    """Asks of each rule whether it holds. ``shown`` says what is judged: the lines of the change, or that pictures are attached."""
    listed = "\n".join(f"- {r.id}: {r.rule}" + (f" Ask: {r.question}" if r.question else "") for r in rules)
    return (f"You check one change against the rules that apply to it, and against nothing else.\n\nWHAT YOU JUDGE\n{shown}\n\nRULES\n{listed}\n\n"
            f"For each rule answer \"{HOLDS}\", \"{BROKEN}\" or \"{NOT_SHOWN}\". Say \"{BROKEN}\" only when you can point at the exact words or element that break it and most people who care about the rule "
            f"would agree; a small slip is not a break. Say \"{NOT_SHOWN}\" when what you were given cannot show it.\n"
            'Reply with JSON only: {"<rule id>": {"result": "", "where": "the words or element, only when broken"}, ...}')


def read(reply: str, rules: Sequence[Rule]) -> List[Reading]:
    """A reading for each rule asked, or ``ValueError``: a rule the reply leaves out was not judged, and is never taken to hold."""
    start, end = reply.find("{"), reply.rfind("}")
    try:
        found = json.loads(reply[start:end + 1])
        out = [Reading(r.id, str(found[r.id]["result"]).strip().lower(), str(found[r.id].get("where") or "")) for r in rules]
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"the reply does not judge every rule: {reply[:120]!r}") from error
    odd = [r for r in out if r.result not in (HOLDS, BROKEN, NOT_SHOWN)]
    if odd:
        raise ValueError(f"{odd[0].result!r} is not an answer to {odd[0].rule}")
    return out


def together(selection: Selection, readings: Sequence[Reading], made: Mapping[str, bool], deciding: Sequence[str] = ()) -> Verdict:
    """One result. ``made``: ``{measuring solution id: whether it passed}``. Every measure the selection calls for has to be made and to pass. A broken rule stops the change only when it is one of
    ``deciding``, the rules a project has measured its judge to be right about; any other is advice."""
    owed = tuple(m for m in selection.measures if m not in made and m not in TRACKED)
    refused = [m for m, passed in made.items() if m in selection.measures and not passed and m not in TRACKED]
    tracked = [Reading(m, BROKEN, "not passed; tracked, stops nothing") for m in selection.measures if m in TRACKED and not made.get(m)]
    broken = [r for r in readings if r.result == BROKEN]
    refused += [r.rule for r in broken if r.rule in deciding]
    return Verdict(not refused and not owed, tuple(refused), owed, tuple([*tracked, *(r for r in broken if r.rule not in deciding)]))


@solution("measure-change-quality", kind="evaluate", entry="measure", example={"selection": Selection(files=("a.py",)), "shown": "+ total = 1", "made": {}})
@runtime_checkable
class ChangeQualityMeasuring(Protocol):
    """Whether a change holds the rules that apply to it and passes the measures its tags call for."""

    def measure(self, selection: Selection, shown: str, made: Mapping[str, bool], ask_model: Optional[Callable[[str], str]] = None, deciding: Sequence[str] = ()) -> Dict[str, Any]: ...


@implementation("measure-change-quality", "each-rule-then-together")
class EachRuleThenTogether:
    """Every rule in one call, then one result with the measures already made. With no model the rules are owed."""

    def measure(self, selection: Selection, shown: str, made: Mapping[str, bool], ask_model: Optional[Callable[[str], str]] = None, deciding: Sequence[str] = ()) -> Dict[str, Any]:
        if selection.rules and ask_model is None:
            return {"passed": False, "refused_by": [], "owed": ["rules", *(m for m in selection.measures if m not in made)], "advice": [], "prompt": prompt(selection.rules, shown)}
        readings = read(ask_model(prompt(selection.rules, shown)), selection.rules) if selection.rules else []
        return together(selection, readings, made, deciding).as_dict()
