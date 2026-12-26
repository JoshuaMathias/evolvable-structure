"""The block of one solution in a README: its purpose, the implementation selected now, its metric with the formula and the solutions that measure it.

Every name is bold and links to the specification it names (``readme_links``). Under a solution, in this order: its purpose and approach, its selected
(best) implementation with its one-liner and what it depends on, then each metric with its formula (the ``formula`` column, else the legacy ``record``
column) and the measuring solutions the metric uses, each with its purpose and the metric's parameters for it.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from esoi.optimization.leaderboard import ways_side_by_side
from esoi.structure.intent_registry import measuring, operators
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.specs import is_archived
from esoi.structure.intent_registry.tables import ids
from esoi.structure.library_adoption import inheritance
from esoi.understanding.readable_specs import already_decided, readme_links, readme_top_implementations
from esoi.understanding.readable_specs.readme_view import View, by_people, entry_call, impl_label, impl_row, one_line, recorded_call

NO_FORMULA = "No formula is written yet"


def formula_of(metric: Dict[str, str]) -> str:
    """A metric's formula text: its ``formula``, else its legacy ``record``, else a plain statement that none is written (never blank)."""
    return one_line(metric.get("formula", "")) or one_line(metric.get("record", "")) or NO_FORMULA


def implementation_line(registry: Registry, view: View, folder: Path, solution: Dict[str, str]) -> str:
    """The selected implementation: bold linked name, its one-liner and the solutions it uses (links), or the plain label when it has no specification."""
    sid, picked = solution.get("solution_id", ""), solution.get("selected", "")
    if not picked and solution.get(inheritance.BEST):   # the parent's best is this one's until it selects its own; the parent's results are not its own
        parent, _, picked = solution[inheritance.BEST].partition(":")
        row = impl_row(registry, parent, picked)
        name = impl_label(registry, parent, picked) if row is None else readme_links.entry(view, folder, row, "implementation_id")
        return f"- **{'Way in use' if by_people(view) else 'Selected implementation'} (inherited from {parent}):** {name}"
    row, label = impl_row(registry, sid, picked), "Way in use" if by_people(view) else "Selected implementation"
    if row is not None and (more := ways_side_by_side.beside(registry, sid)):
        first = readme_links.entry(view, folder, row, "implementation_id") + who_chose(solution)
        return "\n".join([f"- **{label}:** {first}", *(f"- **{label}, beside it:** {readme_links.entry(view, folder, impl_row(registry, sid, way), 'implementation_id')}" + (f"\n  - **Why:** {one_line(str(line['reason']))}" if line.get("reason") else "") for way, line in more.items())])
    if is_archived(row):
        label += " (retired: choose another)"
    if not picked and (settled := already_decided.of_view(view, registry).get(sid)) and settled.what:   # an answer in words is the decision: nothing is left to select
        return f"- **Decided:** {one_line(already_decided.because(settled.what, settled.why))}"
    if row is None and not picked and by_people(view) and (used := already_decided.used_as(registry, sid)):
        return f"- **{label}:** {one_line(used)}"
    if row is None:
        return f"- **{label}:** {impl_label(registry, sid, picked) if picked or not by_people(view) else 'None chosen yet'}{who_chose(solution)}"
    now = already_decided.of_view(view, registry).get(sid)
    return f"- **{label}:** {readme_links.entry(view, folder, row, 'implementation_id')}{f' ({now.undecided})' if now and now.undecided else ''}{who_chose(solution)}"


def ways_lines(registry: Registry, view: View, folder: Path, solution: Dict[str, str]) -> List[str]:
    """The ways of a solution that people carry out, while no table of results lists them."""
    ways = [r for r in registry.implementations if r.get("solution_id") == solution.get("solution_id", "")]
    if not ways or not by_people(view) or readme_top_implementations.metrics_of(registry, solution):
        return []
    return ["- **Ways to do it:**"] + [f"  - {readme_links.entry(view, folder, r, 'implementation_id')}" + (" (retired)" if is_archived(r) else "") for r in ways]


def not_returned(registry: Registry, view: View, solution: Dict[str, str]) -> List[str]:
    """The outputs a solution declares that its entry call doesn't return yet. Only for a solution whose entry returns a report (a dictionary) from the ``flow.py`` or module of the intent that carries it out:
    the names are read from that code, so the page says what the code does. An entry that returns its output itself has no names to compare."""
    from esoi.structure.intent_registry import interface_items
    sid = solution.get("solution_id", "")
    child = next((i for i in view.intents if i.row.get("implements", "").partition(":")[0].strip() == sid), None)
    decl = view.declared.get(sid)
    if view.config is None or child is None or decl is None:
        return []
    wanted = [i.name for i in interface_items.cells(solution)["outputs"] or []]
    marks = (f'@implementation("{sid}"', f"@implementation('{sid}'")
    code = [t for p in sorted(child.folder.glob("*.py")) if any(m in (t := p.read_text(encoding="utf-8")) for m in marks)]
    if not wanted or not code or not any("Dict[str, Any]:" in t for t in code):
        return []
    held = {name for t in code for name in interface_items.returned_names(t)}
    return [w for w in wanted if w not in held]


def latest_result(registry: Registry, view: View, solution: Dict[str, str]) -> str:
    """The newest result recorded for a solution's metric, by a program or noted by hand, with its date; else that it isn't measured yet."""
    from esoi.structure.intent_registry.registry import harness_arms
    if view.config is None:
        return ""
    sid, found = solution.get("solution_id", ""), []
    for metric in readme_top_implementations.metrics_of(registry, solution):
        for component, _ in harness_arms(view.config, metric.get("command", "")):
            found += [(row.get("date", ""), row) for row in view.results.get(component, {}).values()]
    if found:
        when, row = max(found, key=lambda pair: pair[0])
        return f"- **Latest result:** {readme_top_implementations.impl_name(registry, sid, row.get('impl', ''))}, {readme_top_implementations.result_cell(row)}" + (f", {when}" if when else "")
    noted = readme_top_implementations.noted_standing.comparison(view.config, sid, registry)
    tries = [t for one in noted.standings for held in one.held.values() for t in held] if noted is not None else []
    if tries:
        return f"- **Latest result:** noted by hand, {one_line(readme_top_implementations.noted_standing.told(tries[-1]))}"
    return "- **Latest result:** not measured yet"


def chosen_differently(view: View, sid: str) -> List[str]:
    """That the owners of a solution chose different ways and have not agreed, with their names and reasons."""
    if view.config is None:
        return []
    from esoi.optimization.leaderboard import selected_implementation
    if view.differing is None:
        view.differing = selected_implementation.differing(view.config)
    return [f"  - **Not agreed yet:** {one_line(selected_implementation.differing_in_words(view.differing[sid]))}. They have to agree"] if sid in view.differing else []


def who_chose(solution: Dict[str, str]) -> str:
    """Who or what chose the selected implementation, when and why (``selected_by``), as the line under it; empty when nothing was recorded."""
    said = one_line(solution.get("selected_by", ""))
    return f"\n  - **Who chose it:** {said}" if said and one_line(solution.get("selected", "")) else ""


def connection_lines(registry: Registry, view: View, folder: Path, solution: Dict[str, str]) -> List[str]:
    """What connects to the solution, so a reader sees its role: its problems and ideals (each a bold linked name with its one-liner), then the
    solutions it uses (through its implementations) and the solutions that use it, as links."""
    sid = solution.get("solution_id", "")
    out: List[str] = []
    for title, key, rows in (("Problems", "problem_id", registry.problems), ("Ideals", "ideal_id", registry.ideals)):
        column = "problem_ids" if key == "problem_id" else "ideal_ids"
        wanted = [i for i in ids(solution.get(column, "")) + ids(solution.get("parent_" + column, "")) ]
        held = {r.get(key, ""): r for r in rows}
        found = [held[i] for i in dict.fromkeys(wanted) if i in held]
        if found:
            out += [f"- **{title}:**"] + [f"  - {readme_links.entry(view, folder, r, key)}" for r in found]
    rows = readme_links.links_of(view).rows_of(registry)
    uses_ids: List[str] = []
    used_by: List[str] = []
    for impl in registry.implementations:
        used = ids(impl.get("uses_solution_ids", ""))
        if impl.get("solution_id", "") == sid:
            uses_ids += [u for u in used if u != sid]
        elif sid in used:
            used_by.append(impl.get("solution_id", ""))
    for title, found in (("Uses", uses_ids), ("Used by", used_by)):
        shown = [readme_links.linked(view, folder, i, readme_links.name_of(rows[i], "solution_id"), "solution") if i in rows else f"`{i}`"
                 for i in dict.fromkeys(found)]
        if shown:
            out.append(f"- **{title}:** " + ", ".join(shown))
    return out


def measuring_lines(registry: Registry, view: View, folder: Path, metric: Dict[str, str]) -> List[str]:
    """The solutions a metric uses to measure: each a bold linked name with its purpose, then the metric's parameters for it."""
    rows = readme_links.links_of(view).rows_of(registry)
    answers = measuring.parameters_of(metric)
    out: List[str] = []
    for sid in measuring.measuring_ids(metric):
        row = rows.get(sid)
        if row is None:
            out.append(f"  - **`{sid}`**")
            continue
        purpose = one_line(row.get("purpose", "")) or one_line(row.get("description", ""))
        out.append(f"  - {readme_links.entry(view, folder, row, 'solution_id', 'solution', inheritance.with_source(row, purpose, 'purpose', 'description'))}")
        if one_line(answers.get(sid, "")):
            out.append(f"    - **Parameters:** {one_line(answers[sid])}")
    return out


def metric_lines(registry: Registry, view: View, folder: Path, metric: Dict[str, str]) -> List[str]:
    """One metric: bold linked name with its one-liner, its purpose when that adds to the one-liner, its formula and its measuring solutions."""
    purpose = one_line(metric.get("purpose", ""))
    lines = [f"- **{'What to look at' if by_people(view) else 'Metric'}:** {readme_links.entry(view, folder, metric, 'metric_id')}"]
    if purpose and purpose != readme_links.one_liner_of(metric, "metric_id"):
        lines.append(f"  - **Purpose:** {purpose}")
    if formula_of(metric) != NO_FORMULA or not by_people(view):
        lines.append(f"  - **Formula:** {formula_of(metric)}")
    measured = measuring_lines(registry, view, folder, metric)
    return lines + (["  - **Measured by:**"] + [("  " + m if m.startswith("  - ") else "  " + m) for m in measured] if measured else [])


def inherited_metric_lines(registry: Registry, view: View, folder: Path, solution: Dict[str, str]) -> List[str]:
    """One line for each metric that is the parent's, with whose it is; its formula and results are on the parent's page."""
    where = inheritance.came_from(solution, "metric_ids")
    rows = {m.get("metric_id", ""): m for m in registry.metrics}
    return [f"- **Metric {where}:** {readme_links.entry(view, folder, rows[one], 'metric_id') if one in rows else f'`{one}`'}" for one in ids(solution.get("metric_ids", ""))] if where else []


def marked(label: str, solution: Dict[str, str], *columns: str) -> str:
    """A label with whose the value is, when the solution inherits it."""
    return " ".join(part for part in (label, inheritance.came_from(solution, *columns)) if part)


def block(registry: Registry, view: View, folder: Path, solution: Dict[str, str], level: str = "###", show_purpose: bool = True,
          leaderboard: bool = True, unmeasured=None, latest: bool = False) -> List[str]:
    """The block of one solution: heading with its bold linked name, purpose, selected implementation, metrics with formulas and measuring solutions, and
    (when ``leaderboard``) the top implementations table under it, or (when ``latest``) its newest result in one line."""
    sid = solution.get("solution_id", "")
    name = readme_links.name_of(solution, "solution_id")
    full = readme_links.links_of(view).specs_entry(folder, sid)   # the handle opens the solution's every field
    lines = [f"{level} {readme_links.linked(view, folder, sid, name, 'solution')} ({f'[`{sid}`]({full})' if full else f'`{sid}`'})", ""]
    purpose, approach = one_line(solution.get("purpose", "")) or one_line(solution.get("description", "")), one_line(solution.get("approach", ""))
    if purpose and show_purpose:
        lines += [f"**{marked('Purpose', solution, 'purpose', 'description')}:** {purpose}", ""]
    if approach:
        lines += [f"**{marked('Approach', solution, 'approach')}:** {approach}", ""]
    for label, column in (("Application question", "application_question"), ("Out of scope", "out_of_scope")):   # the order of the template in SKILL.md
        said = one_line(solution.get(column, ""))
        if said and said.lower().rstrip(".") != "none":
            lines += [f"**{marked(label, solution, column)}:** {said}", ""]
    if (solution.get("operator") or "").strip():
        lines += [f"**{marked('Normally carried out by', solution, 'operator')}:** {operators.in_words(solution['operator'], view.config.operator_types if view.config else ())}", ""]
    if solution.get("specializes") and (said := inheritance.told(solution)):   # nothing of this is written into the solution's own specification
        lines += [f"**Inherited:** {'; '.join(said)}", ""]
    lines += connection_lines(registry, view, folder, solution)
    if not by_people(view) or recorded_call(solution):
        lines.append(f"- **Entry call:** {entry_call(view, view.config.package if view.config else '', sid, solution)}")
    if not by_people(view) or solution.get("selected") or sid in already_decided.of_view(view, registry) or solution.get(inheritance.BEST) or any(r.get("solution_id") == sid for r in registry.implementations):
        lines.append(implementation_line(registry, view, folder, solution))
    lines += ways_lines(registry, view, folder, solution)
    lines += chosen_differently(view, sid)
    if latest and (said := latest_result(registry, view, solution)):   # for a page that shows no table of results for it
        lines.append(said)
    if missing := not_returned(registry, view, solution):
        lines.append(
            f"- **Declared, but not returned by the entry call yet:** {', '.join(f'`{m}`' for m in missing)}. The call returns a report on the parts of the solution")
    for metric in readme_top_implementations.metrics_of(registry, solution):
        lines += metric_lines(registry, view, folder, metric)
    lines += inherited_metric_lines(registry, view, folder, solution)
    lines.append("")
    if leaderboard:
        lines += readme_top_implementations.section(registry, view, solution, unmeasured, level + "#", folder)
    return lines
