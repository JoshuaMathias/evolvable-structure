"""Who normally carries out a solution by providing its inputs (the ``operator`` field), written ``name (type)``.

    Ana (human)                                          Ana normally does it; anyone can
    Ana (human, required)                                it can't be carried out without Ana
    Ana (human); nightly run (automation)                a list: any one of them
    [Ana (human); Ben (human)]; [auditor (entity)]       lists in a list: every inner list is needed

A list in square brackets may hold lists again; the lists that count are the innermost ones, and each of them is needed. An innermost list is covered by at least one of its operators, or by all of
those marked required when some are. Where nothing is marked and there is no list in a list, the operator is who normally does it and anyone can.

The types are AI, human, entity and automation; a project adds its own under ``[records] operator_types``. An empty field says nothing and is never a finding. Standard library only."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Union

TYPES = ("AI", "human", "entity", "automation")
ONE = re.compile(r"^(?P<name>.*\S)\s*\((?P<marks>[^()]*)\)$", re.S)
REQUIRED = "required"
FORM = "write `name (type)`, or `name (type, required)` when nobody else can do it; `;` between several, and square brackets around each list when every list is needed"


class OperatorError(ValueError):
    """The field can't be read; the message says why in plain words."""


@dataclass(frozen=True)
class Operator:
    name: str
    type: str
    required: bool = False

    def text(self) -> str:
        return f"{self.name} ({self.type}{', required' if self.required else ''})"


Tree = List[Union[Operator, "Tree"]]


def pieces(text: str) -> List[str]:
    """The parts between the ``;`` that stand outside any bracket."""
    out, depth, start = [], 0, 0
    for at, letter in enumerate(text):
        depth += {"[": 1, "(": 1, "]": -1, ")": -1}.get(letter, 0)
        if depth < 0:
            raise OperatorError("a bracket is closed that was never opened")
        if letter == ";" and not depth:
            out.append(text[start:at])
            start = at + 1
    if depth:
        raise OperatorError("a bracket is opened and never closed")
    return [one.strip() for one in [*out, text[start:]] if one.strip()]


def read_one(text: str, types: Iterable[str]) -> Operator:
    found = ONE.match(text)
    if not found:
        raise OperatorError(f"{text!r} doesn't say what kind of operator it is")
    marks = [m.strip() for m in found.group("marks").split(",")]
    required = [m for m in marks[1:] if m.lower() == REQUIRED]
    if len(marks) > 2 or len(required) != len(marks) - 1:
        raise OperatorError(f"{text!r} holds more than a type and `required` in its brackets")
    known = {t.lower(): t for t in (*TYPES, *types)}
    if marks[0].lower() not in known:
        raise OperatorError(f"{marks[0]!r} is no kind of operator here (there are {', '.join(known.values())}; a project adds its own under `[records] operator_types`)")
    return Operator(" ".join(found.group("name").split()), known[marks[0].lower()], bool(required))


def parse(text: str, types: Iterable[str] = ()) -> Tree:
    """The operators as they are written: a list of operators, or of lists. Empty for an empty field; ``OperatorError`` for one that can't be read."""
    out: Tree = []
    types = tuple(types)
    for piece in pieces(text or ""):
        if piece.startswith("["):
            inner = parse(piece[1:-1], types) if piece.endswith("]") else []
            if not inner:
                raise OperatorError(f"{piece!r} is not one list of operators in square brackets")
            out.append(inner)
        else:
            out.append(read_one(piece, types))
    if len({isinstance(one, Operator) for one in out}) > 1:
        raise OperatorError("it mixes an operator with a list of operators, so it can't be told which are needed; put the single operator in square brackets too")
    return out


def groups(tree: Tree) -> List[List[Operator]]:
    """The innermost lists: each of them is needed."""
    if not tree:
        return []
    if isinstance(tree[0], Operator):
        return [list(tree)]
    return [found for inner in tree for found in groups(inner)]


def missing(tree: Tree, present: Iterable[str]) -> List[List[Operator]]:
    """The innermost lists that ``present`` (operator names) doesn't cover: empty when the solution can be carried out by them."""
    here = {name.strip().lower() for name in present}
    out = []
    nested = bool(tree) and not isinstance(tree[0], Operator)
    for group in groups(tree):
        marked = [o for o in group if o.required]
        if marked and not all(o.name.lower() in here for o in marked) or (nested and not marked and not any(o.name.lower() in here for o in group)):
            out.append(marked or group)
    return out


def render(tree: Tree) -> str:
    """The field as it is written."""
    return "; ".join(one.text() if isinstance(one, Operator) else f"[{render(one)}]" for one in tree)


def as_data(text: str, types: Iterable[str] = ()) -> List[Any]:
    """The operators as plain data (name, type, required), in the same lists; empty for a field that can't be read."""
    def plain(tree: Tree) -> List[Any]:
        return [{"name": o.name, "type": o.type, "required": o.required} if isinstance(o, Operator) else plain(o) for o in tree]
    try:
        return plain(parse(text, types))
    except OperatorError:
        return []


def in_words(text: str, types: Iterable[str] = ()) -> str:
    """Who normally does it, for a person to read: empty for an empty field, and the field's own words when it can't be read."""
    try:
        found = groups(parse(text, types))
    except OperatorError:
        return " ".join((text or "").split())

    def said(group: List[Operator]) -> str:
        marked = [f"{o.name} ({o.type})" for o in group if o.required]
        return f"{' and '.join(marked)}, who can't be replaced" if marked else " or ".join(f"{o.name} ({o.type})" for o in group)
    return "; and ".join(said(group) for group in found)


def findings(rows: Iterable[Dict[str, str]], types: Iterable[str] = ()) -> List[str]:
    """R9 for each solution whose own operator field can't be read."""
    from esoi.structure.intent_registry.tables import stated
    out, types = [], tuple(types)
    for row in rows:
        try:
            parse(stated(row).get("operator", ""), types)
        except OperatorError as error:
            out.append(f"R9 {row.get('solution_id', '')}: its operator can't be read: {error}; next: {FORM}")
    return out
