"""Convert one field between a local CSV cell and a remote value, translating the ids a link column holds through the map of local id and remote id.

A list column (ids joined by ``;`` in the cell) is a Python list at the adapter interface; a single-id column is one text; any other column is text. An id
the map does not know is passed through unchanged (it names a specification of another intent, or one not synced yet). Standard library only.
"""
from __future__ import annotations

import json
from typing import Dict, List, Union

from esoi.structure.intent_registry import edges, milestones
from esoi.structure.intent_registry.tables import SEP
from esoi.understanding.readable_specs import spec_fields as rf

NOT_IDS = {"implementations", "selected", "sub_intent", "implements"}   # keys and intent ids, not specification ids that two systems number differently


def is_link(column: str, key: str) -> bool:
    """Whether a column holds ids of specifications (translated through the map)."""
    return column not in NOT_IDS and (rf.is_list(column) or rf.is_single_link(column, key))


def is_list_column(column: str) -> bool:
    return rf.is_list(column)


def milestone_entries(cell: str, translate: Dict[str, str]) -> Union[List[Dict[str, object]], None]:
    """The structured ``milestones`` cell as a list of dicts, one per milestone in priority order (``key``, ``metrics`` with the metric id translated through
    ``translate``, ``met``, ``target``, ``archived``), or None when the cell is prose or not in canonical form (it then passes as text). The owner's words
    (``milestones_sentence``, ``milestones_end_condition``) pass as edge dicts keyed by the same keys."""
    found, bad = milestones.parse(cell, {"sentence": {}}) if cell.strip() else ([], [])
    if not found or any(not p.endswith("has no sentence (`milestones_sentence` holds the owner's words for each key)") for p in bad) or milestones.cell_of(found) != cell:
        return None
    data = milestones.as_data("", found)
    return [{"key": d["key"], "metrics": [{**m, "metric_id": translate.get(m["metric_id"], m["metric_id"])} for m in d["metrics"]],
             "met": d["met"], "target": d["target"], "archived": d["archived"]} for d in data]


def to_remote(column: str, key: str, cell: str, local_to_remote: Dict[str, str]) -> Union[str, List[str], List[Dict[str, object]], Dict[str, str]]:
    """The value the remote is given for a local cell. An edge column (``metric_ids_limitations``) is a dict from remote id to text."""
    cell = rf.norm(cell)
    if column == milestones.COLUMN:
        entries = milestone_entries(cell, local_to_remote)
        if entries is not None:
            return entries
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
    if column == milestones.COLUMN and isinstance(value, (list, tuple)) and value and all(isinstance(v, dict) for v in value):
        return milestones.cell_of(milestones.from_data([{**v, "metrics": [{**m, "metric_id": remote_to_local.get(str(m.get("metric_id", "")), m.get("metric_id", ""))}
                                                                         for m in v.get("metrics") or []]} for v in value]))
    if edges.split_column(column):
        return json.dumps({remote_to_local.get(str(i), str(i)): str(text) for i, text in dict(value).items() if str(text).strip()}, ensure_ascii=False, sort_keys=True) \
            if value else ""
    parts = [str(v).strip() for v in value] if isinstance(value, (list, tuple)) else [str(value).strip()]
    if is_link(column, key):
        parts = [remote_to_local.get(p, p) for p in parts]
    return SEP.join(p for p in parts if p) if is_list_column(column) or len(parts) != 1 else parts[0]
