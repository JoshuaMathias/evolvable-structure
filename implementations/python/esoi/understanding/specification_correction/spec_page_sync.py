"""Keep each specifications page and its CSV files in step, in both directions, without ever overwriting a person's edit or a change to the specifications.

Three views of one specification: the CSV cell (what code reads), the page text and the hash the page's hidden comment holds (what both were at the last
sync). Per field the shared three-way merge (``review_tracker.field_merge``) says what happened:

* the page differs, the specifications still hold the base: a person edited the page. ``apply`` writes that field into the CSV (recorded as the person's
  with the file's ``reviewed_by`` mark) and the page is regenerated. ``esoi check`` reports it as *changes not yet applied*, with the command.
* the specifications differ, the page still holds the base: the specifications changed. The page is *out of date* and ``esoi check --write-docs`` regenerates it.
* both differ from the base and from each other: a conflict. Neither side is changed; it is listed. ``prefer`` (``page`` or ``records``) settles it.
* a ``### new`` section: a new specification; it gets an id in the naming form of its kind (``prob-<name>``, ``ideal-<name>``, ``metric-<name>``, a solution's
  name, an implementation's ``<solution>:<name>``) and a row in the file of its kind in this folder.

``plan`` reads and compares and writes nothing; ``apply`` and ``write`` are the only writers. Standard library only.
"""
from __future__ import annotations

import datetime
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry import authorship, definitions, edges, intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import HUMAN_COLUMN
from esoi.understanding.specification_correction import spec_page_metric as metric_view
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.rowedit import KINDS, Located, add_row, edit_row, link_back, link_new, new_id, write_changes
from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.intent_registry.template_sync.template import load_for
from esoi.structure.intent_registry.tables import ids, read_csv
from esoi.understanding.specification_correction import spec_page as rp
from esoi.understanding.specification_correction import spec_page_chosen as chosen_module
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.readable_specs import spec_knowledge
from esoi.understanding.specification_correction.spec_page_parse import ParsedSpec, parse
from esoi.understanding.review_tracker import field_merge


@dataclass
class PagePlan:
    """What comparing one page with its specifications found. Nothing is written by making it."""
    data: rp.PageData
    expected: str
    existing: Optional[str]
    changes: Dict[str, Dict[str, str]] = field(default_factory=dict)       # specification id -> {column: new cell} a person edited on the page
    conflicts: List[Tuple[str, str, str, str]] = field(default_factory=list)   # (specification id, column, specification value, page value)
    new: List[ParsedSpec] = field(default_factory=list)
    knowledge: Dict[str, List[Dict[str, str]]] = field(default_factory=dict)   # specification id -> the knowledge items its list holds on the page, when a person changed them
    problems: List[str] = field(default_factory=list)

    @property
    def human(self) -> int:
        return sum(len(c) for c in self.changes.values()) + len(self.new)

    @property
    def stale(self) -> bool:
        return self.existing is not None and not (self.human or self.conflicts or self.problems) and self.existing != self.expected

    @property
    def rel(self) -> str:
        return self.data.path.name


def expected_pages(config: Config, registry: Registry, results=None) -> Tuple[List[rp.PageData], Dict[Path, str]]:
    """Every page's data and the text the specifications generate for it."""
    pages = rp.collect(config)
    index = rp.Index(config, pages)
    template = load_for(config)
    tree = tree_of(config)
    chosen = chosen_module.chosen_lines(config, registry, index, pages, results)
    owned: Dict[str, List[Dict[str, str]]] = {}
    for row in registry.every_solution():
        owned.setdefault(row.get("intent_id", ""), []).append(row)
    texts: Dict[Path, str] = {}
    found = intents.discover(config)
    for page in pages:
        here = next((s for s in page.sections if s.kind == "intent"), None)
        above = [d for d in definitions.resolve(found, here.ident) if d.intent_id != here.ident] if here else []
        texts[page.folder] = rp.render(page, index, template, chosen, tree, owned.get(here.ident, []) if here else None, above)
    return pages, texts


def tree_of(config: Config) -> rp.Tree:
    found = intents.discover(config)
    tree = rp.Tree({i.intent_id: i.parent for i in found if i.parent})
    for iid, folder, has in intents.located(config):
        tree.owner.setdefault(folder, iid)
    return tree


def columns_of(pages: List[rp.PageData], folder: Path, kind: str, template) -> List[str]:
    for page in pages:
        if page.folder == folder and kind in page.header:
            return page.header[kind]
    name, key = KINDS[kind]
    return declarations.table_rows(folder, name, key, template, kind)[0]


def edge_links_of(template) -> Dict[str, Dict[str, List[str]]]:
    """``{kind: {link column: [edge field]}}`` the template gives each kind of specification, plus a cascading conditional's own
    text fields on a metric (``spec_fields.cascade_edge_links``: not a template connection, but kept the same way)."""
    from esoi.understanding.readable_specs import spec_fields as rf
    return {kind: {**{link: [name for name, _ in found] for link, found in edges.edge_fields(template, kind).items()},
                  **rf.cascade_edge_links(kind)} for kind in KINDS}


def compare(page: rp.PageData, expected: str, pages: List[rp.PageData], template, prefer: str = "", knowledge=None) -> PagePlan:
    """Compare one page's text with its specifications, field by field."""
    existing = page.path.read_text(encoding="utf-8") if page.path.is_file() else None
    plan = PagePlan(page, expected, existing)
    if existing is None:
        return plan
    keys = {k: v[1] for k, v in KINDS.items()}
    columns = {k: [c for c in columns_of(pages, page.folder, k, template) if not edges.split_column(c)] for k in KINDS}
    links = edge_links_of(template)
    parsed = parse(existing, columns, keys, links)
    by_id = {(p.kind, p.heading): p for p in parsed}
    for p in parsed:
        plan.problems += [f"{page.path.name} {line}" for line in p.problems]
        if p.is_new:
            plan.new.append(p)
        elif p.base is not None or any(s.ident == p.heading for pg in pages for s in pg.sections):
            continue   # a specification the tool wrote that has moved or gone, or that lives in another folder now: the page is out of date, not edited
        elif not any(s.ident == p.heading and s.kind == p.kind for s in page.sections):
            plan.problems.append(f"{page.path.name} line {p.line}: `{p.heading}` is not a {p.kind} of this folder (start a new specification with a `### new` heading)")
    for s in page.sections:
        p = by_id.get((s.kind, s.ident))
        if p is None:
            continue   # not on the page yet: the page is out of date
        key = keys[s.kind]
        names = [c for c in columns[s.kind] if c != key] + edges.columns_of(template, s.kind)
        names += [c for c in columns_of(pages, page.folder, s.kind, template) if (edges.split_column(c) or ("", ""))[0] == rf.MILESTONE_COLUMN and c not in names]
        mine = {c: rf.norm(s.row.get(c, "")) for c in names}
        if s.kind == "metric":
            mine["parameters"] = metric_view.page_form(s.row)   # compared as the page shows it
        shown = spec_knowledge.items_of(s.row.get("knowledge", ""), knowledge or {}) if s.kind == "solution" else None
        if shown is not None:
            mine["knowledge"] = spec_knowledge.view(shown)   # a list of items is compared as the page shows it
        theirs = {c: rf.norm(p.fields.get(c, "")) for c in names}
        merged = field_merge.merge_fields(names, mine, theirs, p.base or {}, prefer=field_merge.OTHER)
        edits = {c: theirs[c] for c in merged.took_other}
        for c in merged.conflicts:
            if prefer == "page":
                edits[c] = theirs[c]
            elif prefer != "records":
                plan.conflicts.append((s.ident, c, mine[c], theirs[c]))
        if edits:
            plan.changes[s.ident] = edits
            if "knowledge" in edits and p.knowledge is not None:
                plan.knowledge[s.ident] = p.knowledge
    return plan


def apply_plan(config: Config, plan: PagePlan, pages: List[rp.PageData], template, by: str, say: Callable[[str], None], replace_human: bool = False) -> int:
    """Write a plan's person edits and new specifications into the CSV files; returns the number of fields and specifications written."""
    count = 0
    where = {(s.kind, s.ident): s for s in plan.data.sections}
    keys = {k: v for k, v in KINDS.items()}
    for ident, edits in plan.changes.items():
        section = next(s for (k, i), s in where.items() if i == ident)
        name, key = keys[section.kind]
        located = Located(ident, section.kind, plan.data.folder, name, key, section.row, tuple(plan.data.header[section.kind]))
        if ident in plan.knowledge:   # a list of knowledge items: the rows of knowledge.csv change, and the solution's list of ids
            for line in spec_knowledge.change(config, ident, plan.data.folder, section.row, plan.knowledge[ident]):
                say(f"  {line}")
            edits = {c: v for c, v in edits.items() if c != "knowledge"}
        try:
            wrote = write_changes(config, located, edits, by, "records apply", replace_human) if edits else False
        except authorship.HumanFieldProtected as exc:
            plan.problems.append(f"{plan.rel}: {exc}")
            say(f"  {exc}")
            continue
        count += len(edits) if wrote else 0
        if wrote and section.kind == "solution":
            link_back(config, ident, {c: (section.row.get(c, ""), v) for c, v in edits.items()})
        for column, cell in edits.items():
            say(f"  {ident}: {rf.label_of(column)} changed from the page")
    taken = {s.ident for page in pages for s in page.sections}
    added: List[Tuple[str, str, Dict[str, str]]] = []
    for p in plan.new:
        kind = p.kind
        name, key = keys[kind]
        columns = columns_of(pages, plan.data.folder, kind, template)
        columns = columns + [c for c in p.fields if c not in columns and p.fields[c]]   # an edge column the file does not have yet
        row = {c: p.fields.get(c, "") for c in columns}
        if kind == "implementation" and not row.get("solution_id"):
            plan.problems.append(f"{plan.rel} line {p.line}: a new implementation needs its Solution id")
            continue
        if by == "person":   # a specification a person wrote on the page: every text field it has is theirs
            row[HUMAN_COLUMN] = ";".join(c for c in columns if c != key and row.get(c) and authorship.is_text(c))
        row[key] = new_id(kind, row, taken)
        taken.add(row[key])
        items = p.knowledge if kind == "solution" else None
        if items is not None:
            row["knowledge"] = ""
        add_row(plan.data.folder, name, columns, row)
        if items is not None:
            spec_knowledge.change(config, row[key], plan.data.folder, row, items)
        if kind == "implementation":
            link_to_solution(config, row)
        say(f"  New {kind} {row[key]}")
        added.append((kind, row[key], row))
        count += 1
    for kind, ident, row in added:   # once all are written, so new ones may name each other
        for line in link_new(config, kind, ident, row):
            say(f"  {line}")
    return count


def link_to_solution(config: Config, row: Dict[str, str]) -> None:
    """List a new implementation's key in the ``implementations`` cell of its solution (as ``esoi admit`` does)."""
    sid = row.get("solution_id", "")
    for _, folder in intents.folders(config):
        for r in read_csv(folder / "solutions.csv"):
            if r.get("solution_id") == sid and "implementations" in r:
                key = row["implementation_id"].partition(":")[2]
                if key not in ids(r["implementations"]):
                    edit_row(folder, "solutions.csv", "solution_id", sid, {"implementations": ";".join(ids(r["implementations"]) + [key])})
                return


def plans(config: Config, registry: Registry, prefer: str = "", results=None) -> List[PagePlan]:
    """The comparison of every page with its specifications (writes nothing)."""
    pages, texts = expected_pages(config, registry, results)
    template = load_for(config)
    kmap = spec_knowledge.load(config)
    return [compare(p, texts[p.folder], pages, template, prefer, kmap) for p in pages]


def sync(config: Config, load: Callable[[], Registry], mode: str = "apply", prefer: str = "", by: str = "person",
         say: Callable[[str], None] = print, replace_human: bool = False) -> List[PagePlan]:
    """``mode`` is ``plan`` (read only), ``apply`` (write a person's edits into the specifications, then regenerate) or ``write`` (regenerate the pages
    that hold no edit of a person; edits are listed and left). Returns the final plans."""
    with intents.session():
        found = plans(config, load(), prefer)
    applied, held_back, blocked = set(), {}, set()
    if mode == "apply" and any(p.human for p in found):
        pages = [p.data for p in found]
        template = load_for(config)
        for plan in found:
            if plan.human:
                say(f"{plan.data.path.relative_to(config.root)}:")
                apply_plan(config, plan, pages, template, by, say, replace_human)
                if plan.conflicts:
                    held_back.setdefault(plan.data.folder, [])
                    blocked.add(plan.data.folder)
                if plan.problems:
                    held_back[plan.data.folder] = list(plan.problems)
                else:
                    applied.add(plan.data.folder)
    if mode in ("apply", "write"):
        with intents.session():
            found = plans(config, load(), prefer)
        for plan in found:
            settled = plan.data.folder in applied and plan.data.folder not in blocked and not plan.problems   # its person's edits are in the specifications now
            if plan.stale or plan.existing is None or (settled and plan.existing != plan.expected):
                plan.data.path.write_text(plan.expected, encoding="utf-8")
                say(f"Wrote {plan.data.path.relative_to(config.root)}")
            elif prefer == "records" and plan.existing != plan.expected:
                plan.data.path.write_text(plan.expected, encoding="utf-8")
                say(f"Wrote {plan.data.path.relative_to(config.root)} (the specifications won)")
        with intents.session():
            found = plans(config, load(), prefer)
        for plan in found:
            plan.problems += [line for line in held_back.get(plan.data.folder, []) if line not in plan.problems]
    return found


def problems_of(found: List[PagePlan], config: Config) -> List[str]:
    """The ``esoi check`` lines of a comparison: a page with changes not applied, one with conflicts, one out of date, and unreadable text."""
    out: List[str] = []
    for plan in found:
        rel = plan.data.path.relative_to(config.root)
        if plan.existing is None:
            out.append(f"S8 {rel}: missing (run `esoi check --write-docs`)")
        if plan.human:
            out.append(f"S8 {rel}: has {amount(plan.human, 'change')} a person made that are not applied to the specifications (run `esoi specs apply`)")
        if plan.conflicts:
            out.append(f"S8 {rel}: {amount(len(plan.conflicts), 'field')} changed on the page and in the specifications (run `esoi specs apply` to list them; "
                       "`--prefer page` or `--prefer records` settles them)")
        out += [f"S8 {line}" for line in plan.problems]
        if plan.stale:
            out.append(f"S8 {rel}: out of date, the specifications changed (run `esoi check --write-docs`)")
    return out
