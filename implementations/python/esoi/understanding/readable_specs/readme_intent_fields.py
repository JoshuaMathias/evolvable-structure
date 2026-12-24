"""The fields of an intent a README shows at its top, each as ``**Label:** text`` in the order the intent template lists them.

The template (the repository's own parsed copy, else the shipped one) gives the order: the intent's own fields, then the implementation fields an intent carries
because it implements a solution of its parent. A field that has no text is left out. The name is the page's title and the vision statement stands in its
heading, so neither is here; the fields that have a section of their own (the solution coherence, the diagram, the definitions) and the columns that are not
template fields (ids, links) never appear. A field a person wrote carries ``[human]`` inside its bold label, as on the SPECS.md page.
"""
from __future__ import annotations

from pathlib import Path
from typing import List, Optional

from esoi.structure.intent_registry import artifacts, authorship
from esoi.structure.intent_registry.intents import Intent
from esoi.structure.intent_registry.lifecycle import lifecycle
from esoi.structure.intent_registry.specs import HUMAN_COLUMN, load_template
from esoi.structure.intent_registry.template_sync.template import load_for
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.readable_specs.readme_view import View, link, one_line

IN_HEADING = ("name", "vision_statement")                          # the title and the line under it
OWN_SECTION = ("solution_coherence", "solution_diagram", "definitions")   # each has a section of its own further down the page


def keys(view: View) -> List[str]:
    """The template's field keys an intent page shows as labelled lines, in the template's order."""
    template = load_for(view.config) if view.config is not None else load_template()
    wanted = [r["field_key"] for entity in ("intent", "implementation") for r in template.get(entity, []) if r.get("group") in ("specify", "interface")]
    return [k for n, k in enumerate(wanted) if k not in wanted[:n] and k not in IN_HEADING + OWN_SECTION]


def artifact_links(view: View, folder: Path, cell: str) -> str:
    """The ``artifacts`` cell as the links a reader can follow: a file or folder of the repository that exists, a URL, else the reference as written."""
    root = view.config.root if view.config is not None else None
    def target(entry: artifacts.Artifact) -> Optional[str]:
        return link(folder, root / entry.path) if root is not None and entry.path and (root / entry.path).exists() else None
    return "; ".join(rf.artifact_line(a, "", lambda token, solution, a=a: target(a)) for a in artifacts.parse(cell))


def lines(view: View, intent: Intent) -> List[str]:
    """``**Label:** text`` for each filled field of the intent, a blank line after each (nothing when it has none)."""
    human = authorship.listed(intent.row.get(HUMAN_COLUMN))
    away = lifecycle.absences(view.config, intent.intent_id) if view.config is not None and (intent.row.get("owner") or "").strip() else {}
    out: List[str] = []
    for key in keys(view):
        text = (intent.row.get(key) or "").strip()
        if not text:
            continue
        shown = artifact_links(view, intent.folder, text) if key == "artifacts" else one_line(text)
        if key == "owner" and away:   # who covers and until when, beside the owner; the date is said, so the page stays true when it has passed
            shown += " (" + "; ".join(f"{who} is {lifecycle.cover_in_words(found)}" for who, found in away.items()) + ")"
        out += [f"**{rf.label_of(key)}{' ' + rf.HUMAN_MARK if key in human else ''}:** {shown}", ""]
    return out
