"""The definitions of an intent: the terms its specifications use, written once where they are introduced and inherited by every intent below.

The intent template's optional ``definitions`` field holds one entry per term, written ``Term: definition`` on a line of its own (a note under a definition follows it on the same line). ``parse`` reads a cell,
``resolve`` gives the definitions that apply to one intent: its own in the order written, then those of its parent, then of its parent's
parent and so on up to the top intent. A term defined at a lower level hides the same term (compared without regard to case) from above, so each term
shows once, with the intent that defines it. Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

FIELD = "definitions"


@dataclass(frozen=True)
class Definition:
    """One term, what it means, and the intent whose ``definitions`` cell holds it."""
    term: str
    text: str
    intent_id: str


def parse(cell: str) -> List[Tuple[str, str]]:
    """``[(term, definition)]`` of a ``definitions`` cell, in the order written. A line with no colon, or nothing before it, names no term and is left out."""
    out: List[Tuple[str, str]] = []
    for line in (cell or "").replace("\r\n", "\n").split("\n"):
        term, colon, text = line.partition(":")
        term = " ".join(term.split())
        if colon and term:
            out.append((term, " ".join(text.split())))
    return out


def own(intent_id: str, cell: str) -> List[Definition]:
    """The definitions one intent's cell holds."""
    return [Definition(term, text, intent_id) for term, text in parse(cell)]


def chain(intents: Iterable, intent_id: str) -> List:
    """The intent and then its ancestors, nearest first (``intents`` have ``intent_id``, ``parent`` and ``row``). A loop in the parents ends the chain."""
    by_id: Dict[str, object] = {i.intent_id: i for i in intents}
    out: List = []
    current = by_id.get(intent_id)
    while current is not None and current not in out:
        out.append(current)
        current = by_id.get(current.parent) if current.parent else None
    return out


def resolve(intents: Iterable, intent_id: str) -> List[Definition]:
    """The definitions that apply to ``intent_id``: its own, then each ancestor's, nearest first, each term once (the nearest definition wins)."""
    seen: set = set()
    out: List[Definition] = []
    for intent in chain(intents, intent_id):
        for d in own(intent.intent_id, intent.row.get(FIELD, "")):
            key = d.term.casefold()
            if key not in seen:
                seen.add(key)
                out.append(d)
    return out
