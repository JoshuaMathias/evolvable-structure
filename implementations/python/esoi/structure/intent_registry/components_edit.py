"""``esoi components set ID FIELD VALUE [--apply]``: change one field of a component's row in ``components.csv`` (the file that says which part of the project each file belongs to), a dry run unless ``--apply``. A component is
not a specification (it has no `esoi specs` id), so this is how the owner writes what a folder is for after ``esoi retrofit``: ``esoi components set src role "The application code" --apply``. Nothing else of the row changes."""
from __future__ import annotations

from typing import List, Optional, Tuple

from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv


def set_field(config: Config, ident: str, field: str, value: str, apply: bool = False) -> Tuple[List[str], Optional[str]]:
    path = config.structure / "components.csv"
    if not path.is_file() and not (field == "path" and (value or "").strip()):
        return [], f"{path.relative_to(config.root)} does not exist: `esoi retrofit PATH --apply` writes one row per folder, or `esoi components set ID path \"GLOB\" --apply` writes the first"
    header = read_header(path) if path.is_file() else ["component_id", "name", "layer", "path", "role", "solutions", "documents"]
    rows = read_csv(path) if path.is_file() else []
    row = next((r for r in rows if r.get("component_id") == ident), None)
    if row is None and field == "path" and (value or "").strip():   # a new component: its id and the files it owns (the owner says what it is for next)
        layer = "core" if "core" in config.layer_names else next(iter(config.layer_names), "scripts")   # a layer the project uses
        row = {h: "" for h in header} | {"component_id": ident, "name": ident, "layer": layer, "path": value.strip()}
        lines = [f"{'Wrote' if apply else 'Would add (add --apply to write)'} component {ident}: path {value.strip()[:60]}; then say what it is for: `esoi components set {ident} role \"TEXT\" --apply`"]
        if apply:
            write_csv(path, header, rows + [row])
        return lines, None
    if row is None:
        return [], f"no component {ident!r}; components: {', '.join(r.get('component_id', '') for r in rows) or 'none'}; `esoi components set {ident} path \"GLOB\" --apply` adds it"
    if field not in header or field == "component_id":
        return [], f"{field!r} is not a field to set; fields: {', '.join(h for h in header if h != 'component_id')}"
    if not (value or "").strip():
        return [], "the value is empty: say what it is"
    lines = [f"{'Wrote' if apply else 'Would change (add --apply to write)'} component {ident}: {field}: {(row.get(field) or '(empty)')[:60]} -> {value.strip()[:60]}"]
    if apply:
        row[field] = value.strip()
        write_csv(path, header, rows)
    return lines, None
