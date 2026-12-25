"""Which fields of a specification a person wrote: the one place that keeps the ``human_written_fields`` column true.

The column (``records.HUMAN_COLUMN``, on every specification table) holds the ``;``-joined names of the columns of that row whose current text was last
written by a person; empty means the AI wrote every field. It is library metadata, not a template field. Every writer goes through ``stamp``:

* a person's write (``by == "person"``) adds each text field whose text changes; where an AI agent runs the command and a person wrote the text that is there, it has to name the person whose words
  the new ones are (``words_of``), as it has to for a choice;
* an AI's write (any other ``by``) to a field the list holds is refused (``HumanFieldProtected``) unless the caller says ``replace_human``, in
  which case the field leaves the list;
* a link column (an id, a list of ids, a place) is never protected and never listed: links need no approval.

Standard library only.
"""
from __future__ import annotations

import contextlib
import contextvars
from typing import Dict, Iterator, List, Mapping, Optional, Tuple

from esoi.structure.intent_registry import milestones
from esoi.structure.intent_registry.specs import HUMAN_COLUMN, REVIEW_COLUMN, is_link_or_tracking
from esoi.structure.intent_registry.tables import SEP
from esoi.structure.intent_registry.who_writes import agent_variable, not_a_person

LINK_COLUMNS = frozenset({"implementations", "selected", "selected_by", "sub_intent", "implements", "knowledge", "interface_name", "tags", "dependencies", REVIEW_COLUMN, HUMAN_COLUMN})
FLAG = "--replace-human"


class HumanFieldProtected(ValueError):
    """An AI write reached a field a person wrote; the message names the fields and the flag that replaces them."""


NAMED: contextvars.ContextVar[str] = contextvars.ContextVar("whose words", default="")


@contextlib.contextmanager
def words_of(name: str) -> Iterator[None]:
    """While a command writes for a person that it names (``--by NAME``)."""
    held = NAMED.set(name.strip())
    try:
        yield
    finally:
        NAMED.reset(held)


def is_text(column: str) -> bool:
    """Whether a column holds text that someone words (not an id, a link list or a mark)."""
    return column not in LINK_COLUMNS and not is_link_or_tracking(column)


def listed(cell: Optional[str]) -> List[str]:
    """The field names a ``human_written_fields`` cell holds."""
    return [n.strip() for n in (cell or "").split(SEP) if n.strip()]


def moved_columns(row: Mapping[str, str], changes: Mapping[str, str], by: str) -> List[str]:
    """The fields (``milestones`` stands for its cell and the owner's words beside it) whose text changes. An AI's change to the ``milestones`` cell that
    only translates or dates existing milestones (``milestones.ai_may_change``) leaves the owner's field alone."""
    moved: List[str] = []
    for c, v in changes.items():
        if c == HUMAN_COLUMN or not is_text(c) or (row.get(c) or "") == v:
            continue
        if by != "person" and c == milestones.COLUMN and milestones.ai_may_change(row.get(c) or "", v):
            continue
        group = milestones.group_column(c)
        if group not in moved:
            moved.append(group)
    return moved


def stamp(row: Mapping[str, str], changes: Mapping[str, str], by: str, replace_human: bool = False, ident: str = "") -> Dict[str, str]:
    """The ``human_written_fields`` cell to write along with ``changes`` to ``row`` (``{}`` when it stays as it is). Only a field whose text changes counts.
    Raises ``HumanFieldProtected`` for an AI change to a listed field unless ``replace_human``."""
    current = listed(row.get(HUMAN_COLUMN))
    moved = moved_columns(row, changes, by)
    if by == "person":
        theirs = [c for c in moved if c in current and (row.get(c) or "").strip()]
        if theirs and agent_variable() and not_a_person(NAMED.get()):
            raise HumanFieldProtected(f"{ident or 'this specification'}: a person wrote {', '.join(theirs)}, and an AI agent runs this command. If a person gave the new words, pass --by NAME, that person's name. "
                                      f"To replace theirs with an AI's, pass --by ai {FLAG} (the field then counts as AI-written).")
        new = current + [c for c in moved if c not in current]
    else:
        hit = [c for c in moved if c in current]
        if hit and not replace_human:
            raise HumanFieldProtected(f"{ident or 'this specification'}: {', '.join(hit)} {'was' if len(hit) == 1 else 'were'} written by a person; an AI write is refused. "
                                      f"If the new words are a person's, pass --by NAME, their name; to replace it with an AI's anyway pass {FLAG} (the field then counts as AI-written).")
        new = [c for c in current if c not in hit]
    return {HUMAN_COLUMN: SEP.join(new)} if new != current else {}


def refused(row: Mapping[str, str], changes: Mapping[str, str], by: str) -> Tuple[str, ...]:
    """The fields of ``changes`` an AI write may not touch (a person wrote them), for a caller that skips them instead of failing."""
    if by == "person":
        return ()
    current = set(listed(row.get(HUMAN_COLUMN)))
    return tuple(c for c in moved_columns(row, changes, by) if c in current)


def stamp_remote(row: Mapping[str, str], changes: Mapping[str, str], authors: Mapping[str, str], by: str = "person") -> Tuple[Dict[str, str], Tuple[str, ...]]:
    """For text pulled from a remote copy: ``(cell, skipped)``. ``authors`` is the remote's per-field source (``person`` or ``ai``); a field it does not
    name takes ``by``. A person's field is added to the list, an AI's removed (the remote says the AI wrote what is there now). A field the list holds
    that arrives with no author while ``by`` is not ``person`` is skipped (returned), not written."""
    current = listed(row.get(HUMAN_COLUMN))
    new, skipped = list(current), []
    for column, text in changes.items():
        if column == HUMAN_COLUMN or not is_text(column) or (row.get(column) or "") == text:
            continue
        who = authors.get(column) or by
        if who == "person":
            new += [column] if column not in new else []
        elif column in new and not authors.get(column):
            skipped.append(column)
        elif column in new:
            new.remove(column)
    return ({HUMAN_COLUMN: SEP.join(new)} if new != current else {}), tuple(skipped)


def authors_of(row: Mapping[str, str], columns) -> Dict[str, str]:
    """``{column: "person" | "ai"}`` for ``columns`` of a row: what an adapter maps to the other system's person or AI source."""
    mine = set(listed(row.get(HUMAN_COLUMN)))
    return {c: ("person" if c in mine else "ai") for c in columns if is_text(c)}
