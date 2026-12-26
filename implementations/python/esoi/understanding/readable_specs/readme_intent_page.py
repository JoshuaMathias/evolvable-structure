"""The README of one intent folder in each layout (glance, full, links): the glance page is one page (vision, how the solutions fit, diagram, problems and ideals, solutions with their implementation, metric and measuring solutions, links); full is the specification tables."""
from __future__ import annotations

from pathlib import Path
from typing import List, Optional
from esoi.understanding.readable_specs import already_decided, diagram, readme_adopted, readme_applied, readme_definitions, readme_intent_fields, readme_links, readme_solution_block as solution_block, readme_top_implementations, readme_trail
from esoi.structure.intent_registry import authorship, one_liner
from esoi.structure.intent_registry.intents import Intent
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.specs import HUMAN_COLUMN
from esoi.understanding.readable_specs.readme_view import DIVIDER, DRAFT, FILE, LIST_LIMIT, NOTE, SPEC_FILES, SPECS_LINE, View, by_people, entry_call, first_sentence, impl_label, leader, link, list_item, metric_names, mine, named, one_line, spec_cell, vision_lines

SPECS_PAGE = "SPECS.md"


def heading(intent: Intent, view: View) -> List[str]:
    """The title, the vision statement under it, and the breadcrumb line to this page."""
    name, vision = one_line(intent.row.get("name", "")) or intent.intent_id or "The intent of this project", intent.row.get("vision_statement", "")
    return [f"# {name}", ""] + vision_lines(vision, "vision_statement" in authorship.listed(intent.row.get(HUMAN_COLUMN)), one_line(vision) in drafts(view, intent)) + \
        [readme_trail.breadcrumb(intent.folder, readme_trail.intent_steps(view, intent)), ""]


def drafts(view: View, intent: Intent) -> List[str]:
    """The texts of an intent that somebody worked out or suggested, and its owner has not said yet whether they are right."""
    from esoi.optimization.leaderboard import left_open
    return left_open.standing_open(view.config, intent.intent_id)["right"] if view.config is not None and intent.intent_id else []


def children_of(view: View, intent: Intent) -> List[Intent]:
    """The sub-intents of an intent; none for one without an id yet, which every top intent would name as its parent, itself too."""
    return [i for i in view.intents if intent.intent_id and i.parent == intent.intent_id]


def arising(intent: Intent) -> str:
    """How a sub-intent is named in its page's sentence: an implementation of a solution (the solution id is its `implements`)."""
    implements = intent.row.get("implements", "")
    return f"is an implementation of the solution `{implements}`" if implements and ":" not in implements else \
        f"arises as the implementation `{implements}`"


def arises(view: View, intent: Intent) -> str:
    """The sentence saying which implementation of which parent intent a sub-intent is."""
    parent = view.intent(intent.parent)
    where = f"[`{intent.parent}`]({link(intent.folder, parent.folder / FILE)})" if parent and view.config else f"`{intent.parent}`"
    return f"This sub-intent {arising(intent)} of its parent intent {where}."


def spec_links(view: View, registry: Registry, intent: Intent) -> List[str]:
    """The lines linking the specifications kept beside the code, the specification files of the intent and its diagram page."""
    root = view.config.root
    out: List[str] = []
    places = [folder for owner, folder in view.beside if owner == intent.intent_id]
    if places:
        out.append("- Specifications beside the code: " + ", ".join(f"[{one_line(folder.relative_to(root).as_posix())}]({link(intent.folder, folder / FILE)})"
                                                            for folder in places))
    shown = [f"[{name}]({name})" for name, _ in SPEC_FILES if (intent.folder / name).is_file()]
    if (intent.folder / "intent.csv").is_file():
        shown.insert(0, "[intent.csv](intent.csv)")
    if shown:
        out.append(SPECS_LINE)
        out.append("- Specifications: " + ", ".join(shown))
    if places and (intent.folder / "intent.csv").is_file():
        out.append("- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification")
    if diagram.block(registry, intent):
        out.append("- Diagram page: [diagram.md](diagram.md)")
    return out


def code_view(registry: Registry, intent: Intent, view: Optional[View] = None) -> List[str]:
    """``## Code view``: one line for each solution of the intent, ``outputs = solution_id(inputs, parameter=parameter)``, with inputs by position and
    parameters by name, from the names of its interface items (a solution whose interface is free text shows what it can: ``result`` and ``...``)."""
    from esoi.structure.intent_registry import interface_items as items
    if by_people(view):
        return []
    lines: List[str] = []
    for r in mine(registry.every_solution(), intent.intent_id):
        got = items.cells(r)
        outs = [i.name for i in got["outputs"] or []] or (["result"] if (r.get("outputs") or "").strip() else [])
        ins = [i.name for i in got["inputs"]] if got["inputs"] is not None else ["..."]
        params = [f"{i.name}={i.name}" for i in got["parameters"] or []] if got["parameters"] is not None else ["..."]
        call = f"{r.get('solution_id', '').replace('-', '_')}({', '.join(ins + params)})"
        lines.append(f"{', '.join(outs)} = {call}" if outs else call)
    lines = list(dict.fromkeys(lines + applied_lines(registry, intent, view)))   # a solution the intent both holds and applies is one call
    return ["## Code view", "", "Each solution as a function call: inputs by position, parameters by name, outputs on the left.", "", "```python"] + lines + ["```", ""] if lines else []


def applied_lines(registry: Registry, intent: Intent, view: Optional[View]) -> List[str]:
    """The code view lines of the intent's applied solutions (``applied_solutions.csv``, kind solution), each a call of its origin solution with its bindings; none without a configuration."""
    mine_here = [r for r in registry.applied if r.get("intent_id", intent.intent_id) == intent.intent_id and r.get("kind", "solution") == "solution"]
    if not mine_here or view is None or view.config is None:
        return []
    from esoi.structure.library_adoption import applied, applied_repo
    from esoi.structure.library_adoption.resolve import Libraries
    found = applied_repo.resolve_all(Libraries(view.config), registry, {i.intent_id: i for i in view.intents})
    return applied.code_lines(a for a in found if a.row in mine_here)


def navigation(view: View, registry: Registry, intent: Intent) -> List[str]:
    """Where to go next: sub-intents, the parent intent, the repository's top README and the specification files."""
    if view.config is None:
        return []
    root = view.config.root
    out: List[str] = []
    for child in children_of(view, intent):
        name = one_line(child.row.get("name", "")) or child.intent_id
        said = one_line(one_liner.text(child.row, "intent"))
        out.append(f"- Sub-intent: **[{name}]({link(intent.folder, child.folder / FILE)})**" + (f": {said}" if said else ""))
    parent = view.intent(intent.parent) if intent.parent else None
    if parent is not None:
        out.append(f"- Parent intent: [{one_line(parent.row.get('name', '')) or parent.intent_id}]({link(intent.folder, parent.folder / FILE)})")
    if (root / FILE).is_file():
        out.append(f"- Repository: [top README]({link(intent.folder, root / FILE)})")
    return out + spec_links(view, registry, intent)


def one_level_below(view: View, registry: Registry, intent: Intent) -> List[str]:
    """The section naming what lies one level below the intent, each child with its kind so a reader sees before clicking whether it goes
    deeper: a sub-intent with its vision statement, a solution with its own page (a solution with implementations) with its purpose, and a
    solution with no page of its own with its purpose and where its implementations are. A sub-intent is the implementation of one solution
    (``implements`` names ``solution:implementation``), so that solution is shown by the sub-intent."""
    children = children_of(view, intent)
    refined = {i.row.get("implements", "").partition(":")[0].strip() for i in children}
    held = readme_trail.solution_folders(view)
    lines: List[str] = []
    lines += [readme_trail.sub_intent_line(child, intent.folder) for child in children]
    for r in mine(registry.every_solution(), intent.intent_id) if not by_people(view) else []:      # a page without code is short: its solutions are right above
        sid = r.get("solution_id", "")
        folder = held.get(sid)
        if sid in refined or (folder is not None and readme_trail.has_page_above(view, intent, folder)):
            continue   # shown by its sub-intent, or listed on the page of the solution folder above it
        lines.append(readme_trail.solution_page_line(view, registry, intent.folder, r, folder))
    if not lines:
        return []
    intro = "What this consists of, each with a page of its own." if by_people(view) else "This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper."
    if any("SPECS.md#" in line for line in lines):
        intro += " A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there."
    return ["## One level below", "", intro, ""] + lines + [""]


def beside(view: View, intent: Intent) -> List[str]:
    """The section naming the other intents that have no parent either: each stands on its own, and none is a part of another."""
    others = [i for i in view.intents if i.intent_id and i.is_top and i.intent_id != intent.intent_id] if intent.is_top and intent.intent_id else []
    return ["## Beside it", "", "Each stands on its own, with a page of its own.", "", *(readme_trail.sub_intent_line(i, intent.folder) for i in others), ""] if others else []


def solutions_table(view: View, registry: Registry, intent: Intent) -> List[str]:
    rows = mine(registry.every_solution(), intent.intent_id)
    if not rows:
        return []
    package = view.config.package if view.config else ""
    lines = ["| Solution | Handle | Entry call | Selected implementation | Metric |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {spec_cell(r, 'solution_id', 'SPECS.md#' + r.get('solution_id', ''))} | `{r.get('solution_id', '')}` | {entry_call(view, package, r.get('solution_id', ''), r)} | "
                     f"{impl_label(registry, r.get('solution_id', ''), r.get('selected', ''))} | "
                     f"{metric_names(r.get('metric', ''))} |")
    return lines


def more(view: View, from_folder: Path, rows: List[dict], key: str, name: str) -> List[str]:
    """The line that points from a capped short list to the rest, which are in the specifications page of the folder that holds the first one left out."""
    if len(rows) <= LIST_LIMIT:
        return []
    target = readme_links.links_of(view).where(from_folder, rows[LIST_LIMIT].get(key, ""))
    page = target.partition("#")[0] or SPECS_PAGE
    return [f"- and {len(rows) - LIST_LIMIT} more: all {len(rows)} are in [{page}]({page}#{name})"]


def short_lists(view: View, registry: Registry, intent: Intent) -> List[str]:
    """Problems then ideals, each a bold linked name and its one-liner (the link goes to the full specification)."""
    out: List[str] = []
    unsure = drafts(view, intent)
    for title, rows, key, name in (("Problems", mine(registry.problems, intent.intent_id), "problem_id", "problems"),
                                   ("Ideals", mine(registry.ideals, intent.intent_id), "ideal_id", "ideals")):
        if rows:
            out += [f"**{title}**", ""] + [f"- {readme_links.entry(view, intent.folder, r, key)}" + (DRAFT if one_line(r.get("description") or r.get("state_description")) in unsure else "") for r in rows[:LIST_LIMIT]]
            out += more(view, intent.folder, rows, key, name) + [""]
    return out


def unattached_metrics(view: View, registry: Registry, intent: Intent) -> List[str]:
    """The metrics of the intent that no solution block shows (a solution's own block carries its metrics), each a bold linked name with its one-liner."""
    shown = {m.get("metric_id", "") for r in mine(registry.every_solution(), intent.intent_id) for m in readme_top_implementations.metrics_of(registry, r)}
    rows = [r for r in mine(registry.metrics, intent.intent_id) if r.get("metric_id", "") not in shown]
    out = []
    for r in rows[:LIST_LIMIT]:
        tail = leader(view, r)
        out.append(f"- {readme_links.entry(view, intent.folder, r, 'metric_id')}" + (f" ({tail})" if tail else ""))
    return out + more(view, intent.folder, rows, "metric_id", "metrics")


def where_cell(view: Optional[View], folder: Path, filepath: str) -> str:
    """Where an implementation is: a link to the file (or registry) it names when that exists, else the path as written."""
    shown = one_line(filepath)
    entry = filepath.partition("::")[0].strip()
    if view is not None and view.config is not None and entry and (view.config.root / entry).is_file():
        return f"[{shown}]({link(folder, view.config.root / entry)})"
    return shown


def solution_table(registry: Registry, solutions: List[dict], level: str) -> List[str]:
    """The table of the intent's solutions with their selected implementation and metric."""
    lines = [f"{level} Solutions", "", "| Solution | Handle | Selected | Metric |", "|---|---|---|---|"]
    lines += [f"| {spec_cell(r, 'solution_id')} | `{r.get('solution_id', '')}` | {impl_label(registry, r.get('solution_id', ''), r.get('selected', ''))} | "
              f"{metric_names(r.get('metric', ''))} |" for r in solutions]
    return lines + [""]


def implementation_table(view: Optional[View], intent: Intent, implementations: List[dict], level: str) -> List[str]:
    """The table of the intent's implementations with where each lives and the sub-intent it arises as."""
    lines = [f"{level} Implementations", "", "| Implementation | Handle | Where | Sub-intent |", "|---|---|---|---|"]
    lines += [f"| {one_line(r.get('name', '')) or r.get('implementation_id', '')} | `{r.get('implementation_id', '')}` | {where_cell(view, intent.folder, r.get('filepath', ''))} | "
              f"{sub_intent_cell(view, intent, r.get('sub_intent', ''))} |"
              for r in implementations]
    return lines + [""]


def running_experiments(view: View, intent: Intent) -> List[str]:
    """The intent's running experiments in priority order, before the solutions (nothing when it has none). The top intent's page, the
    repository's top page, also lists the running experiments of every sub-intent after its own, so the repository's research
    directions are in one place in priority order."""
    if view is None or view.config is None:
        return []
    from esoi.understanding.solution_consideration import experiments
    return experiments.running_lines(view.config, intent.intent_id, whole_tree=intent.is_top)


def spec_tables(registry: Registry, intent: Intent, level: str = "##", view: Optional[View] = None) -> List[str]:
    """The full specifications: every problem, ideal, solution, implementation and metric of the intent, by id."""
    iid = intent.intent_id
    lines: List[str] = []
    problems = mine(registry.problems, iid)
    if problems:
        lines += [f"{level} Problems", ""] + [list_item(r, "problem_id", 400) for r in problems] + [""]
    ideals = mine(registry.ideals, iid)
    if ideals:
        lines += [f"{level} Ideals", ""] + [list_item(r, "ideal_id", 400)
                                           for r in ideals] + [""]
    solutions = mine(registry.every_solution(), iid)
    if solutions:
        lines += solution_table(registry, solutions, level)
    implementations = mine(registry.implementations, iid)
    if implementations:
        lines += implementation_table(view, intent, implementations, level)
    if view is not None and view.config is not None:
        from esoi.understanding.solution_consideration import investigations
        lines += investigations.readme_lines(view.config, [r.get("solution_id", "") for r in solutions], level)
        from esoi.understanding.solution_consideration import experiments
        lines += experiments.readme_lines(view.config, iid, level)
    metrics = mine(registry.metrics, iid)
    if metrics:
        lines += [f"{level} Metrics", ""] + [f"- {named(r, 'metric_id')}: "
                                            + (f"{said}; " if (said := one_line(one_liner.text(r, 'metric'))) else "")
                                            + f"`{one_line(r.get('command', '')) or 'none'}`" for r in metrics] + [""]
    return lines


def sub_intent_cell(view: View, intent: Intent, sub_intent: str) -> str:
    """The Sub-intent cell of an implementation row: a link to the sub-intent's own page wherever its folder is (beside its code
    it is not under this intent's folder), the handle alone when no intent of that id exists, empty when the row names none."""
    child = view.intent(sub_intent) if sub_intent else None
    if child is None:
        return sub_intent
    return f"[{sub_intent}]({link(intent.folder, child.folder / FILE)})"


def render_full(registry: Registry, intent: Intent, view: View) -> str:
    """The specification tables only (the page as it was before the at-a-glance standard)."""
    lines = heading(intent, view)
    if not intent.is_top:
        lines += [f"This sub-intent {arising(intent)} of its parent intent `{intent.parent}`.", ""]
    lines += readme_intent_fields.lines(view, intent) + already_decided.page_section(view, registry, intent)
    if intent.row.get("solution_coherence", "").strip():
        lines += ["## How the solutions fit together", "", one_line(intent.row["solution_coherence"]), ""]
    lines += running_experiments(view, intent) + readme_adopted.lines(view, registry, intent)
    return "\n".join(lines + spec_tables(registry, intent, "##", view) + [NOTE]).rstrip() + "\n"


def solutions_section(view: View, registry: Registry, intent: Intent) -> List[str]:
    """``## Solutions``: the block of each solution of the intent (purpose, selected implementation, metric with formula and measuring solutions) with its
    top-implementations table when it has no page of its own (one refined by a sub-intent or held by a solution folder below has the table there), and
    one italic note naming the solutions with no recorded result."""
    rows = mine(registry.every_solution(), intent.intent_id)
    if not rows:
        return []
    refined = {i.row.get("implements", "").partition(":")[0].strip() for i in children_of(view, intent)}
    held = readme_trail.solution_folders(view)
    lines: List[str] = ["## Solutions", ""]
    unmeasured: List[str] = []
    for r in rows:
        sid, folder = r.get("solution_id", ""), held.get(r.get("solution_id", ""))
        own = not (sid in refined or (folder is not None and folder.resolve() != intent.folder.resolve()))
        lines += solution_block.block(registry, view, intent.folder, r, "###", True, own, unmeasured, not own)
    return lines + readme_top_implementations.unmeasured_note(unmeasured, "###")


def render_glance(registry: Registry, intent: Intent, view: View) -> str:
    """The at-a-glance page: the summary a reader needs first, a divider, then the full specifications."""
    lines = heading(intent, view)
    if not intent.is_top:
        lines += [arises(view, intent), ""]
    lines += readme_intent_fields.lines(view, intent) + already_decided.page_section(view, registry, intent)
    if intent.row.get("solution_coherence", "").strip():
        lines += ["## How the solutions fit together", "", one_line(intent.row["solution_coherence"]), ""]
    lines += readme_definitions.lines(view, intent.folder, intent.intent_id)
    picture = diagram.block(registry, intent)
    if picture:
        lines += ["## Diagram", "", "Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.", ""] + picture + [""]
    lines += code_view(registry, intent, view)
    lines += running_experiments(view, intent)
    shorts = short_lists(view, registry, intent)
    if shorts:
        lines += ["## Problems and ideals", ""] + shorts
    lines += readme_applied.lines(view, registry, intent)
    lines += solutions_section(view, registry, intent)
    lines += one_level_below(view, registry, intent) + beside(view, intent)
    lines += readme_adopted.lines(view, registry, intent)
    metrics = unattached_metrics(view, registry, intent)
    if metrics:
        lines += ["## Metrics", ""] + metrics + [""]
    files = spec_links(view, registry, intent) if view.config is not None else []
    if files:
        lines += ["## Specification files", ""] + files + [""]
    return "\n".join(lines + [NOTE]).rstrip() + "\n"


def render_links(registry: Registry, intent: Intent, view: View) -> str:
    """A compact page: name, vision statement and links to everything else."""
    lines = heading(intent, view)
    if not intent.is_top:
        lines += [arises(view, intent), ""]
    counts = []
    for name, key in SPEC_FILES:
        n = len(mine(registry.every_solution() if key == "solutions" else getattr(registry, key), intent.intent_id))
        counts.append(f"[{key} ({n})]({name})" if (intent.folder / name).is_file() else f"{key} ({n})")
    nav = navigation(view, registry, intent)
    lines += ["## Go to", ""] + [line for line in nav if not line.startswith("- Specifications")] + ["- Specifications: " + ", ".join(counts), "", NOTE]
    return "\n".join(lines).rstrip() + "\n"
