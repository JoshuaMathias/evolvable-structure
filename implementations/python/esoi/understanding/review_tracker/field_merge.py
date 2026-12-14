"""The three-way merge every two-way sync of specifications shares: one value, or one field of one specification, against what both sides held at the last sync.

A specification is kept in step between two views of it (the CSV file and a sheet, the CSV file and a Markdown page, the CSV file and a copy held
by another system). Each sync remembers the hash of every value it last made equal on both sides (the base). Per value:

* both sides hold the same text: nothing to do;
* only the other side differs from the base: the other side changed it, take it;
* only this side differs from the base: this side changed it, keep it;
* both differ from the base (or there is no base and they differ): a conflict, never decided here silently; the caller applies its
  stated preference and reports it.

``changed_side`` is the one decision (the sheet merge uses it per row); ``merge_fields`` applies it per field of a specification, so a person
who edits one field elsewhere and code that edits another field here both keep their change. Pure functions, standard library only.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional

SAME, OTHER, LOCAL, CONFLICT = "same", "other", "local", "conflict"
EMPTY = hashlib.sha256(b"").hexdigest()[:8]   # the hash of an empty value: a field the base does not list was empty


def text_hash(text: str) -> str:
    """A short stable hash of one value."""
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()[:8]


def changed_side(local_hash: str, other_hash: str, base_hash: Optional[str]) -> str:
    """Which side changed since the base: ``same``, ``other``, ``local`` or ``conflict`` (``base_hash`` None when the values were never synced)."""
    if local_hash == other_hash:
        return SAME
    if local_hash == base_hash:
        return OTHER
    if other_hash == base_hash:
        return LOCAL
    return CONFLICT


@dataclass
class FieldMerge:
    """The merge of one specification: the value each field keeps, and the fields by what happened to them."""
    kept: Dict[str, str] = field(default_factory=dict)
    took_other: List[str] = field(default_factory=list)   # the other side changed it: this side takes it
    kept_local: List[str] = field(default_factory=list)   # this side changed it: the other side takes it
    conflicts: List[str] = field(default_factory=list)    # both changed it differently

    @property
    def clean(self) -> bool:
        return not self.conflicts


def merge_fields(fields: Iterable[str], local: Dict[str, str], other: Dict[str, str], base: Dict[str, str], prefer: str = OTHER) -> FieldMerge:
    """Merge each of ``fields`` of one specification. ``base`` maps a field to the hash both sides held at the last sync (a field it does not list was empty). A conflict keeps ``prefer`` (``other`` or ``local``) in ``kept`` and is listed."""
    out = FieldMerge()
    for name in fields:
        mine, theirs = local.get(name, ""), other.get(name, "")
        side = changed_side(text_hash(mine), text_hash(theirs), base.get(name, EMPTY))
        if side == SAME:
            out.kept[name] = mine
        elif side == OTHER:
            out.kept[name] = theirs
            out.took_other.append(name)
        elif side == LOCAL:
            out.kept[name] = mine
            out.kept_local.append(name)
        else:
            out.kept[name] = theirs if prefer == OTHER else mine
            out.conflicts.append(name)
    return out


def base_of(values: Dict[str, str]) -> Dict[str, str]:
    """The base to remember after a sync: the hash of every non-empty field (an absent field is empty)."""
    return {name: text_hash(text) for name, text in values.items() if (text or "") != ""}
