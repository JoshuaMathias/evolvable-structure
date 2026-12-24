"""``## Definitions``: the terms an intent's specifications use, its own and those it inherits from the intents above it, each inherited term linking to the intent that defines it.

``esoi.structure.intent_registry.definitions.resolve`` decides which definitions apply; this module only writes them, for the README of an intent, the README of a solution
folder kept beside the code (the definitions of its owning intent) and the generated block of a SPECS.md page.
"""
from __future__ import annotations

from pathlib import Path
from typing import List, Optional

from esoi.structure.intent_registry import definitions
from esoi.understanding.readable_specs.readme_view import FILE, View, link, one_line


def entry_line(d: definitions.Definition, here: str, origin_name: str = "", origin_link: str = "") -> str:
    """One term as a bullet: ``**Term** ([defined in Intent name](link)): intended meaning``, with its external definition and references beneath; a term the intent here
    defines has no origin."""
    where = f" ([defined in {origin_name or d.intent_id}]({origin_link}))" if d.intent_id != here and origin_link else ""
    beneath = ([f"  - External definition: {d.external_definition}"] if d.external_definition else []) + [f"  - Reference: {r}" for r in d.references]
    return "\n".join([f"- **{d.term}**{where}: {one_line(d.intended_meaning)}", *beneath])


def lines(view: View, from_folder: Path, intent_id: str, level: str = "##") -> List[str]:
    """The Definitions section of the page of ``from_folder`` for the intent ``intent_id`` (no lines when no definition applies)."""
    found = definitions.resolve(view.intents, intent_id)
    if not found:
        return []
    out = [f"{level} Definitions", ""]
    for d in found:
        origin = view.intent(d.intent_id)
        out.append(entry_line(d, intent_id, (one_line(origin.row.get("name", "")) if origin else "") or d.intent_id,
                              link(from_folder, origin.folder / FILE) if origin is not None else ""))
    return out + [""]
