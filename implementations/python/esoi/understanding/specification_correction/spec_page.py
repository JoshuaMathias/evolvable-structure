"""The specifications page of a folder: every specification of the folder written as a document a person reads, follows links through and edits (``SPECS.md``).

One page per folder that holds specifications (the structure folder, each intent folder, each solution folder beside the code), because that is where
the CSV files are: a page stays short, two people editing two folders never meet, and a link to a specification keeps its address (the heading of a
specification is its id). The page has a section for the intent (when the folder holds ``intent.csv``) and one for each kind of specification, each specification a
``###`` heading with its id, then its fields as ``**Name**: text`` (see ``spec_fields``), empty required fields visible and the empty optional
ones listed in one line. Every id that names another specification is a relative link to its section, in this folder or another, so a reader navigates
the whole tree on GitHub; an intent page also links its parent and sub-intents and shows, for each solution, the implementation chosen now.

A line that starts with ``>`` is generated (the chosen implementation, the empty fields) and is never read back as an edit. A hidden comment
after each heading holds the hash of each field as the page last made it equal to the specifications, so ``spec_page_sync`` can tell a person's edit
from a change to the specifications. The page is read back by ``spec_page_parse``. Standard library only.
"""
from __future__ import annotations

import os
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import authorship, edges, intents, owner_fields
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import HUMAN_COLUMN, is_baseline
from esoi.structure.intent_registry.rowedit import KINDS
from esoi.structure.intent_registry.tables import read_csv, read_header
from esoi.structure.library_adoption import inheritance
from esoi.understanding.review_tracker import field_merge
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.readable_specs import spec_knowledge
from esoi.understanding.specification_correction import spec_page_metric as metric_view

PAGE = "SPECS.md"
BASE_MARK = "esoi-base"
TITLES = {"intent": "Intent", "problem": "Problems", "ideal": "Ideals", "solution": "Solutions", "implementation": "Implementations",
          "baseline": "Baselines", "metric": "Metrics"}
INTRO = ("*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on "
         "GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the "
         "kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes "
         "not yet applied. Lines that start with `>` are generated and are not read back.*")


@dataclass
class Section:
    """One specification of a page: its kind, id and CSV row."""
    kind: str
    ident: str
    row: Dict[str, str]


@dataclass
class PageData:
    """One folder's specifications: the folder, its page path, the columns of each file and the specifications in reading order."""
    folder: Path
    header: Dict[str, List[str]] = field(default_factory=dict)
    sections: List[Section] = field(default_factory=list)

    @property
    def path(self) -> Path:
        return self.folder / PAGE


def collect(config: Config) -> List[PageData]:
    """The pages of a repository: one for each folder of specifications that holds at least one specification, in tree order."""
    out: List[PageData] = []
    seen = set()
    for _, folder in intents.folders(config):
        if folder in seen:
            continue
        seen.add(folder)
        page = PageData(folder)
        for kind, (name, key) in KINDS.items():
            path = folder / name
            rows = read_csv(path) if path.is_file() else []
            if rows:
                page.header[kind] = [c for c in read_header(path) if c != HUMAN_COLUMN]   # metadata: shown as a marker beside each field, never as a field
                page.sections += [Section(kind, r.get(key, "").strip(), r) for r in rows if r.get(key, "").strip()]
        if page.sections:
            out.append(page)
    return out


def slug(text: str) -> str:
    """The anchor GitHub gives a heading: lower case, only letters, digits, spaces, hyphens and underscores kept, spaces as hyphens."""
    kept = "".join(c for c in unicodedata.normalize("NFKC", text.lower()) if c.isalnum() or c in " -_")
    return kept.replace(" ", "-")


def in_group(section: Section, kind: str) -> bool:
    """Whether a section belongs under the page group ``kind``: an implementation specification splits into ``implementation`` (it carries out the
    solution's approach) and ``baseline`` (``records.is_baseline``: a workaround kept to measure against), shown in separate lists; every
    other kind groups by its own ``section.kind``."""
    if kind in ("implementation", "baseline"):
        return section.kind == "implementation" and is_baseline(section.row) == (kind == "baseline")
    return section.kind == kind


def headings(page: PageData, metric_titles: Optional[Dict[str, str]] = None) -> List[Tuple[str, str, str]]:
    """``(kind, heading text, specification id)`` of every ``##`` and ``###`` heading of a page, in order (the id is empty for a heading that is not a
    specification's). A metric's heading is ``metric_titles[id]`` when it has one (``spec_page_metric.titles``), else its id."""
    out: List[Tuple[str, str, str]] = [("title", f"Specifications of {page.folder.name}", "")]
    for kind in TITLES:
        mine = [s for s in page.sections if in_group(s, kind)]
        if mine:
            out.append(("type", TITLES[kind], ""))
            out += [(kind if kind != "baseline" else "implementation", (metric_titles or {}).get(s.ident, s.ident) if s.kind == "metric" else s.ident, s.ident)
                    for s in mine]
    return out


class Index:
    """Where every specification is: its page and the anchor of its heading (GitHub numbers a repeated heading text ``-1``, ``-2``)."""

    def __init__(self, config: Config, pages: List[PageData]):
        self.config = config
        self.where: Dict[str, Tuple[Path, str]] = {}
        self.names: Dict[str, str] = {}
        self.knowledge = spec_knowledge.load(config)
        self.answers = owner_fields.for_pages(self.knowledge.values())   # what others answer differently, beside the field
        self.questions: Dict[str, str] = {}
        self.purposes: Dict[str, str] = {}
        for page in pages:
            for s in page.sections:
                name = s.row.get("name", "").strip() or s.row.get("vision_statement", "").strip()
                if name:
                    self.names[s.ident] = name if len(name) <= 80 else name[:77].rstrip() + "..."
                if s.kind == "solution":
                    self.purposes[s.ident] = metric_view.one_line(s.row.get("purpose", "") or s.row.get("description", ""))
                if s.kind == "solution" and s.row.get("application_question", "").strip():
                    self.questions[s.ident] = s.row["application_question"].strip()
        self.metric_titles = metric_view.titles([s.row for page in pages for s in page.sections if s.kind == "metric"], self.names)
        for page in pages:
            used: Dict[str, int] = {}
            for kind, text, ident in headings(page, self.metric_titles):
                base = slug(text)
                count = used.get(base, 0)
                used[base] = count + 1
                if kind in KINDS:
                    self.where[ident] = (page.folder, base if not count else f"{base}-{count}")
        for page in pages:
            for s in page.sections:
                if s.kind == "implementation" and s.row.get("solution_id"):
                    self.names.setdefault(f"{s.row['solution_id']}:{s.ident.partition(':')[2]}", self.names.get(s.ident, ""))

    def relative(self, source: Path, target: Path) -> str:
        return Path(os.path.relpath(target, source)).as_posix()

    def target(self, source: Path, ident: str) -> Optional[str]:
        """The link target of a specification id from a page in folder ``source``: ``#anchor`` on the same page, else a relative path and the anchor."""
        found = self.where.get(ident)
        if found is None:
            return None
        folder, anchor = found
        return f"#{anchor}" if folder == source else f"{self.relative(source, folder / PAGE)}#{anchor}"

    def resolver(self, source: Path) -> rf.Resolver:
        def resolve(token: str, solution: str) -> Optional[str]:
            for candidate in (token, f"{solution}:{token}" if solution else ""):
                target = self.target(source, candidate) if candidate else None
                if target:
                    return target
            code = token.partition("::")[0]
            if "/" in code and (self.config.root / code).exists():
                return self.relative(source, self.config.root / code)
            return None
        return resolve


def optional_columns(config: Config, kind: str, template: Dict[str, List[Dict[str, str]]], columns: List[str]) -> List[str]:
    """The columns a specification of this kind may leave empty: every column the template does not mark required."""
    required = {r["field_key"] for r in template.get(kind, []) if r.get("required", "").strip().lower() == "yes"}
    return [c for c in columns if c not in required]


def base_comment(row: Dict[str, str], columns: List[str], key: str, shown: Optional[Dict[str, str]] = None) -> str:
    """The hidden comment of a specification: the hash of each non-empty field (``shown`` gives the text of a field whose page form differs from its cell)."""
    pairs = field_merge.base_of({c: (shown or {}).get(c, rf.norm(row.get(c, ""))) for c in columns if c != key})
    return "<!-- " + BASE_MARK + ": " + " ".join(f"{c}={h}" for c, h in pairs.items()) + " -->"


def edge_values(section: Section, column: str, links: Dict[str, List[str]]) -> Dict[str, Dict[str, str]]:
    """``{edge field: {id: text}}`` of a link column, from the edge columns of the row."""
    out: Dict[str, Dict[str, str]] = {}
    for name in links.get(column, []):
        try:
            values = edges.read(section.row.get(edges.column(column, name), ""))
        except ValueError:
            values = {}
        if values:
            out[name] = values
    return out


def knowledge_items(section: Section, column: str, knowledge) -> Optional[List[Dict[str, str]]]:
    """The knowledge items of a solution's ``knowledge`` field, or None when the field is another or is free text."""
    return spec_knowledge.items_of(section.row.get(column, ""), knowledge) if section.kind == "solution" and column == "knowledge" else None


def field_block(page: PageData, index: Index, section: Section, column: str, key: str, links: Dict[str, List[str]]) -> List[str]:
    items = knowledge_items(section, column, index.knowledge)
    if section.kind == "metric" and column == metric_view.PARAMETERS and rf.norm(section.row.get(column, "")):
        return [f"**{rf.label_of(column)}:**"] + metric_view.parameters_lines(section.row, index.names, index.questions, link_to(page, index)) + [""]
    label = rf.label_of(column) + (f" {rf.HUMAN_MARK}" if column in authorship.listed(section.row.get(HUMAN_COLUMN)) else "")
    if items is not None:
        return [f"**{label}:**"] + spec_knowledge.render(items) + [""]
    lines = rf.render_lines(column, section.row.get(column, ""), key, section.row.get("solution_id", section.ident), index.resolver(page.folder), index.names,
                            edge_values(section, column, links))
    return [f"**{label}:**" + (f" {lines[0]}" if lines[0] else "")] + lines[1:] + [""]


def link_to(page: PageData, index: Index) -> "Callable[[str], str]":
    """A function that writes an id as a link to its specification from ``page`` (plain when none has it)."""
    return lambda ident: f"[{ident}]({index.target(page.folder, ident)})" if index.target(page.folder, ident) else ident


def spec_lines(page: PageData, index: Index, section: Section, template, chosen: Dict[str, Any]) -> List[str]:
    """The ``###`` section of one specification."""
    key = KINDS[section.kind][1]
    position = {r["field_key"]: n for n, r in enumerate(template.get(section.kind, []))}
    columns = sorted(page.header[section.kind], key=lambda c: position.get(c, len(position)))   # fields in the order of the template (SKILL.md), other columns after
    optional = optional_columns(index.config, section.kind, template, columns)
    items = knowledge_items(section, "knowledge", index.knowledge)
    shown = {"knowledge": spec_knowledge.view(items)} if items is not None else None
    heading = section.ident
    if section.kind == "metric":
        shown = {metric_view.PARAMETERS: metric_view.page_form(section.row)}
        heading = index.metric_titles.get(section.ident, section.ident)
    out = [f"### {heading}", "", base_comment(section.row, columns, key, shown), ""]
    if heading != section.ident:
        out += [metric_view.id_line(section.row, link_to(page, index)), ""]
    if section.ident in chosen:
        out += [chosen[section.ident].line(index, page.folder), *(f"> - {line}" for line in chosen[section.ident].settled), ""]
        if chosen[section.ident].inherited:   # shown, never written into the fields below
            out += [f"> Inherited, and not written here: {chosen[section.ident].inherited}.", ""]
    empty = []
    links = {**{link: [name for name, _ in found] for link, found in edges.edge_fields(template, section.kind).items()},
             **rf.cascade_edge_links(section.kind)}
    by_lines: List[str] = []
    if section.kind == "metric":
        by_lines = metric_view.measured_by_lines(section.row, index.names, link_to(page, index), index.purposes)
        columns = sorted(columns, key=lambda c: c not in metric_view.FORMULA_COLUMNS)   # the formula comes first, then who measures it
        if not rf.norm(section.row.get("formula", "")):
            out += metric_view.formula_lines(section.row)
        if not any(c in metric_view.FORMULA_COLUMNS for c in columns):
            out += by_lines
            by_lines = []
    for column in columns:
        if column == key or edges.split_column(column):
            continue
        if by_lines and column not in metric_view.FORMULA_COLUMNS:
            out, by_lines = out + by_lines, []
        if not rf.norm(section.row.get(column, "")) and column in optional:
            empty.append(rf.label_of(column))
            continue
        out += field_block(page, index, section, column, key, links)
        if (section.ident, column) in index.answers:
            out += [f"> - {' '.join(line.split())}" for line in index.answers[(section.ident, column)]] + [""]
    out += by_lines
    if links:
        shown = [f"{rf.label_of(link)} ({', '.join(rf.label_of(n).lower() for n in names)})" for link, names in links.items()]
        out += [f"> Edge fields (optional): under an item of {' or '.join(shown)} write a nested bullet such as `  - **{rf.label_of(next(iter(links.values()))[0])}:** text`.", ""]
    if empty:
        out += [f"> Not filled in (add a line such as `**{empty[0]}:** text` to fill one): {', '.join(empty)}.", ""]
    return out


def navigation(page: PageData, index: Index, tree: "Tree") -> List[str]:
    """The links at the top of a page: the overview README, the parent intent (or the intent a solution folder belongs to) and the sub-intents."""
    here = next((s for s in page.sections if s.kind == "intent"), None)
    owner = here.ident if here else tree.owner.get(page.folder, "")
    up = tree.parent.get(owner, "") if here else owner
    line = "**Go to**: " + ("[Overview of this folder](README.md)" if (page.folder / "README.md").is_file() else "")
    if up and index.target(page.folder, up):
        line += f"{' · ' if line.endswith(')') else ''}{'Parent intent' if here else 'Part of intent'}: [{index.names.get(up, up)}]({index.target(page.folder, up)})"
    out = [line, ""]
    subs = [i for i, p in tree.parent.items() if here and p == here.ident and index.target(page.folder, i)]
    if subs:
        out += ["**Sub-intents**:"] + [f"- [{i}]({index.target(page.folder, i)})" + (f" ({index.names[i]})" if i in index.names else "") for i in subs] + [""]
    return out


@dataclass
class Tree:
    """How the intents nest: each intent's parent, and the intent that owns each specification folder."""
    parent: Dict[str, str] = field(default_factory=dict)
    owner: Dict[Path, str] = field(default_factory=dict)


def solution_summary(page: PageData, index: Index, rows: List[Dict[str, str]], chosen: Dict[str, Any]) -> List[str]:
    """The generated list of an intent's solutions: each with its approach and the implementation chosen now."""
    out = ["> **Solutions of this intent at a glance** (generated)", ">"]
    for r in rows:
        sid = r.get("solution_id", "")
        target = index.target(page.folder, sid)
        approach = " ".join((r.get("approach") or r.get("purpose") or "").split())
        line = f"> - [{sid}]({target})" if target else f"> - {sid}"
        approach = inheritance.with_source(r, approach, "approach", "purpose")
        out.append(line + (f": {approach}" if approach else "") + (f" {chosen[sid].line(index, page.folder).lstrip('> ').strip()}" if sid in chosen else ""))
    return out + [""]


def inherited_definitions(page: PageData, index: Index, found: List[Any]) -> List[str]:
    """The generated block of the definitions an intent inherits (its own are the editable ``definitions`` field), each linking to the intent that defines it."""
    from esoi.understanding.readable_specs import readme_definitions
    out = ["> **Definitions inherited from the intents above** (generated)", ">"]
    for d in found:
        target = index.target(page.folder, d.intent_id)
        out.extend("> " + line for line in readme_definitions.entry_line(d, "", index.names.get(d.intent_id, d.intent_id), target or "").split("\n"))
    return out + [""]


def render(page: PageData, index: Index, template, chosen: Dict[str, Any], tree: Tree,
           owned_solutions: Optional[List[Dict[str, str]]] = None, inherited: Optional[List[Any]] = None) -> str:
    """The text of one folder's specifications page (``inherited``: the definitions the folder's intent takes from the intents above it)."""
    here = next((s for s in page.sections if s.kind == "intent"), None)
    title = (index.names.get(here.ident) if here else "") or page.folder.name
    lines = [f"# Specifications of {page.folder.name}", "", f"**{title}**" if here else "", INTRO, ""]
    lines += navigation(page, index, tree)
    bare = here is not None and not any(in_group(s, k) for s in page.sections for k in ("problem", "ideal", "solution"))   # a new intent: its three headings are shown empty
    for kind in TITLES:
        mine = [s for s in page.sections if in_group(s, kind)]
        if not mine and not (bare and kind in ("problem", "ideal", "solution")):
            continue
        lines += [f"## {TITLES[kind]}", ""]
        if not mine:
            lines += ["None yet.", ""]
        if kind == "solution" and here and owned_solutions:
            lines += solution_summary(page, index, owned_solutions, chosen)
        for s in mine:
            lines += spec_lines(page, index, s, template, chosen)
        if kind == "intent" and inherited:
            lines += inherited_definitions(page, index, inherited)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).rstrip() + "\n"
