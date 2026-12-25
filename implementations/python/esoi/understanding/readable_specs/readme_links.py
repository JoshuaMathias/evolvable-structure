"""Links from a generated README to the full specification of any specification, and the bold linked name a README writes before a one-liner.

A name in a README is bold and is a markdown link to the specification it names: the specification's own page when it has a folder README (a solution
folder kept beside the code, a sub-intent), otherwise ``SPECS.md#<anchor>`` of the folder that holds it, the anchor being the heading ``spec_page``
writes (so a link resolves exactly where the specifications page puts the specification). A specification no page holds is named without a link.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

from esoi.structure.intent_registry import one_liner
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.library_adoption import inheritance
from esoi.understanding.readable_specs import readme_trail
from esoi.understanding.readable_specs.readme_view import FILE, View, link, one_line, without_id_prefix

SPECS = "SPECS.md"
ONE_LINER_OF = {"problem_id": "problem", "ideal_id": "ideal", "solution_id": "solution", "implementation_id": "implementation",
                "metric_id": "metric", "intent_id": "intent"}


class Links:
    """Where every specification of a repository is described: its own page when it has one, else its section of a ``SPECS.md``."""

    def __init__(self, view: View):
        self.view = view
        self.index: Any = None
        self.solution_pages: Dict[str, Path] = {}
        self.cached_for: Optional[Registry] = None
        self.solution_rows: Dict[str, Dict[str, str]] = {}
        config = view.config
        if config is not None and config.intent_mode:
            from esoi.understanding.specification_correction import spec_page
            self.index = spec_page.Index(config, spec_page.collect(config))
            self.solution_pages = readme_trail.solution_folders(view)

    def where(self, from_folder: Path, ident: str, kind: str = "") -> str:
        """The relative link target of a specification seen from a README in ``from_folder`` ('' when no page describes it)."""
        if kind == "intent":
            intent = self.view.intent(ident)
            return link(from_folder, intent.folder / FILE) if intent is not None else ""
        page = self.solution_pages.get(ident) if kind == "solution" else None
        if page is not None:
            return link(from_folder, page / FILE)
        found = self.index.where.get(ident) if self.index is not None else None
        if not found:
            return ""
        folder, anchor = found
        return f"{link(from_folder, folder / SPECS)}#{anchor}"

    def specs_entry(self, from_folder: Path, ident: str) -> str:
        """The relative link to the specification's own section of a ``SPECS.md`` ('' when none holds it), so a handle can open every field of it."""
        found = self.index.where.get(ident) if self.index is not None else None
        if not found:
            return ""
        folder, anchor = found
        return f"{link(from_folder, folder / SPECS)}#{anchor}"

    def rows_of(self, registry: Registry) -> Dict[str, Dict[str, str]]:
        """The solution rows of a registry by id (built once for each registry)."""
        if self.cached_for is not registry:
            self.cached_for, self.solution_rows = registry, {r.get("solution_id", ""): r for r in registry.every_solution()}
        return self.solution_rows


def links_of(view: View) -> Links:
    """The links of a view, built on first use."""
    if view.links is None:
        view.links = Links(view)
    return view.links


def name_of(row: Dict[str, str], key: str) -> str:
    """A specification's name as a README shows it: its ``name`` without a repeated ``id:`` prefix, or its id when it has none."""
    ident = row.get(key, "")
    return without_id_prefix(one_line(row.get("name", "")), ident) or ident


def linked(view: View, from_folder: Path, ident: str, text: str, kind: str = "") -> str:
    """``[text](target)`` when a page describes ``ident``, else ``text``."""
    target = links_of(view).where(from_folder, ident, kind)
    return f"[{text}]({target})" if target else text


def one_liner_of(row: Dict[str, str], key: str) -> str:
    """The text shown after a name: the type's one-liner field; an implementation (which has none) shows its description."""
    entity = ONE_LINER_OF.get(key, key[:-len("_id")])
    return one_line(one_liner.text(row, entity)) or (one_line(row.get("description", "")) if key == "implementation_id" else "")


def entry(view: View, from_folder: Path, row: Dict[str, str], key: str, kind: str = "", said: Optional[str] = None) -> str:
    """``**[Name](link):** one-liner``: the bold linked name of a specification, then its one-liner (the name alone when it has none)."""
    sub = row.get("sub_intent", "").strip() if key == "implementation_id" else ""
    if sub and view.intent(sub) is not None:   # an implementation carried out by a sub-intent opens that intent's page
        shown = linked(view, from_folder, sub, name_of(row, key), "intent")
    else:
        shown = linked(view, from_folder, row.get(key, ""), name_of(row, key), kind)
    text = one_liner_of(row, key) if said is None else one_line(said)
    if key == "solution_id" and said is None:
        text = inheritance.with_source(row, text, one_liner.field_of("solution"))
    return f"**{shown}:** {text}" if text and text.rstrip(".").casefold() != one_line(name_of(row, key)).casefold() else f"**{shown}**"


def uses(view: View, registry: Registry, from_folder: Path, implementation: Dict[str, str]) -> str:
    """The solutions an implementation depends on (``uses_solution_ids``) as links to their specifications, '' when it has none."""
    from esoi.structure.intent_registry.tables import ids
    parts: List[str] = []
    rows = links_of(view).rows_of(registry)
    for sid in ids(implementation.get("uses_solution_ids", "")):
        row = rows.get(sid)
        parts.append(linked(view, from_folder, sid, name_of(row, "solution_id") if row else sid, "solution") if row else f"`{sid}`")
    return ", ".join(parts)
