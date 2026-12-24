"""The definitions of an intent: the terms its specifications use, written once where they are introduced and inherited by every intent below.

The intent template's optional ``definitions`` field holds one entry per term: ``Term: intended meaning`` on a line of its own, and beneath it, each on an
indented line, what the template asks for besides: ``External definition:`` and one ``Reference:`` for each source.

    Structure: Something that is relatively stable over time.
        External definition: The arrangement of and relations between the parts of something complex.
        Reference: Author, A. (2020). Title. https://example.org

How a cell is stored has changed before and may again, so nothing outside this module reads one: ``parse`` gives the terms a cell holds in whichever shape it
was written (see ``evolve_data_model``), and ``resolve`` gives the definitions that apply to one intent: its own in the order written, then those of its
parent, then of its parent's parent and so on up to the top intent. A term defined at a lower level hides the same term (compared without regard to case)
from above, so each term shows once, with the intent that defines it. Standard library only.
"""
from __future__ import annotations

import functools
from dataclasses import dataclass, replace
from typing import Any, Dict, Iterable, List, Tuple

FIELD = "definitions"
EXTERNAL, REFERENCE = "External definition", "Reference"


@dataclass(frozen=True)
class Definition:
    """One term, its intended meaning, the external definition closest to it with its references, and the intent whose ``definitions`` cell holds it."""
    term: str
    intended_meaning: str
    intent_id: str = ""
    external_definition: str = ""
    references: Tuple[str, ...] = ()

    @property
    def text(self) -> str:
        """The intended meaning, by the name it had until template 15, for readers written before then."""
        return self.intended_meaning


def labelled(line: str) -> Tuple[str, str]:
    """``(label, text)`` of an indented line that adds to the term above it, or two empty strings."""
    label, colon, text = line.strip().partition(":")
    known = {EXTERNAL.casefold(): EXTERNAL, REFERENCE.casefold(): REFERENCE, "references": REFERENCE}
    return (known.get(label.casefold(), ""), one_line(text)) if colon and line[:1].isspace() else ("", "")


def one_line(text: str) -> str:
    return " ".join(text.split())


def lines_of(cell: str) -> List[str]:
    return (cell or "").replace("\r\n", "\n").split("\n")


def read_lines(cell: str) -> Tuple[Definition, ...]:
    """One term on each line. A line with no colon, or nothing before it, names no term and is left out."""
    parts = (line.partition(":") for line in lines_of(cell))
    return tuple(Definition(one_line(term), one_line(text)) for term, colon, text in parts if colon and term.strip())


def read_entries(cell: str) -> Tuple[Definition, ...]:
    """One term on each line, with the labelled lines beneath it."""
    out: List[Definition] = []
    for line in lines_of(cell):
        label, text = labelled(line)
        if not label:
            out.extend(read_lines(line))
        elif out and text:
            last = out[-1]
            out[-1] = replace(last, external_definition=text) if label == EXTERNAL else replace(last, references=(*last.references, text))
    return tuple(out)


def write_entries(found: Iterable[Definition]) -> str:
    return "\n".join(line for d in found for line in (
        f"{d.term}: {d.intended_meaning}", *([f"    {EXTERNAL}: {d.external_definition}"] if d.external_definition else []),
        *(f"    {REFERENCE}: {reference}" for reference in d.references)))


@functools.lru_cache(maxsize=None)
def stored_definitions() -> Any:
    """The data model of a ``definitions`` cell: the shape of template 14 and before, and the one that also holds an external definition and its references."""
    from esoi.structure.provide_evolvable_approaches.evolvability.interface import Shape, evolve_data_model
    return evolve_data_model(
        shapes=(Shape("a line for each term", recognises=lambda cell: True, read=read_lines),
                Shape("a term with labelled lines", recognises=lambda cell: any(labelled(line)[0] for line in lines_of(cell)), read=read_entries, write=write_entries)),
        examples={"Intent: A future state.\nTerm: With: a colon.": (Definition("Intent", "A future state."), Definition("Term", "With: a colon.")),
                  "Intent: A future state.\n    External definition: An aim.\n    Reference: A. (2020). B.\n    Reference: C.\nTerm: Bare.": (
                      Definition("Intent", "A future state.", external_definition="An aim.", references=("A. (2020). B.", "C.")), Definition("Term", "Bare."))})


def parse(cell: str) -> Tuple[Definition, ...]:
    """The terms a ``definitions`` cell holds, in the order written, whichever shape it is stored in."""
    return stored_definitions().read(cell or "")


def own(intent_id: str, cell: str) -> List[Definition]:
    """The definitions one intent's cell holds."""
    return [replace(d, intent_id=intent_id) for d in parse(cell)]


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
