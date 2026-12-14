"""Convert one field between a local CSV cell and a remote value, translating the ids a link column holds through the map of local id and remote id.

A list column (ids joined by ``;`` in the cell) is a Python list at the adapter interface; a single-id column is one text; any other column is text. An id
the map does not know is passed through unchanged (it names a record of another intent, or one not synced yet). Standard library only.
"""
from __future__ import annotations

import json
from typing import Dict, List, Union

from esoi.structure.intent_registry import edges
from esoi.structure.intent_registry.tables import SEP
from esoi.understanding.readable_records import record_fields as rf

NOT_IDS = {"implementations", "selected", "sub_intent", "implements"}   # keys and intent ids, not record ids that two systems number differently


def is_link(column: str, key: str) -> bool:
    """Whether a column holds ids of records (translated through the map)."""
    return column not in NOT_IDS and (rf.is_list(column) or rf.is_single_link(column, key))


def is_list_column(column: str) -> bool:
    return rf.is_list(column)


def to_remote(column: str, key: str, cell: str, local_to_remote: Dict[str, str]) -> Union[str, List[str], Dict[str, str]]:
    """The value the remote is given for a local cell. An edge column (``metric_ids_limitations``) is a dict from remote id to text."""
    cell = rf.norm(cell)
    if edges.split_column(column):
        return {local_to_remote.get(i, i): text for i, text in edges.read(cell).items()}
    if is_list_column(column):
        parts = [p.strip() for p in cell.split(SEP) if p.strip()]
        return [local_to_remote.get(p, p) for p in parts] if is_link(column, key) else parts
    return local_to_remote.get(cell, cell) if is_link(column, key) else cell


def to_cell(column: str, key: str, value: object, remote_to_local: Dict[str, str]) -> str:
    """The local cell for a value the remote holds (list, text, dict for an edge column, or nothing)."""
    if value is None:
        return ""
    if edges.split_column(column):
        return json.dumps({remote_to_local.get(str(i), str(i)): str(text) for i, text in dict(value).items() if str(text).strip()}, ensure_ascii=False, sort_keys=True) \
            if value else ""
    parts = [str(v).strip() for v in value] if isinstance(value, (list, tuple)) else [str(value).strip()]
    if is_link(column, key):
        parts = [remote_to_local.get(p, p) for p in parts]
    return SEP.join(p for p in parts if p) if is_list_column(column) or len(parts) != 1 else parts[0]
