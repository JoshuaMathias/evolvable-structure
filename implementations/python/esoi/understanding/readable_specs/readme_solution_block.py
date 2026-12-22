"""The block of one solution in a README: its purpose, the implementation selected now, its metric with the formula and the solutions that measure it.

Every name is bold and links to the specification it names (``readme_links``). Under a solution, in this order: its purpose and approach, its selected
(best) implementation with its one-liner and what it depends on, then each metric with its formula (the ``formula`` column, else the legacy ``record``
column) and the measuring solutions the metric uses, each with its purpose and the metric's parameters for it.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from esoi.structure.intent_registry import measuring
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.tables import ids
from esoi.understanding.readable_specs import readme_links, readme_top_implementations
from esoi.understanding.readable_specs.readme_view import View, entry_call, impl_label, impl_row, one_line, selected_of

NO_FORMULA = "No formula is written yet"


def formula_of(metric: Dict[str, str]) -> str:
    """A metric's formula text: its ``formula``, else its legacy ``record``, else a plain statement that none is written (never blank)."""
    return one_line(metric.get("formula", "")) or one_line(metric.get("record", "")) or NO_FORMULA


def implementation_line(registry: Registry, view: View, folder: Path, solution: Dict[str, str]) -> str:
    """The selected implementation: bold linked name, its one-liner and the solutions it uses (links), or the plain label when it has no specification."""
    sid, picked = solution.get("solution_id", ""), selected_of(registry, solution)
    row = impl_row(registry, sid, picked)
    if row is None:
        return f"- **Selected implementation:** {impl_label(registry, sid, picked)}"
    return f"- **Selected implementation:** {readme_links.entry(view, folder, row, 'implementation_id')}"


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
        out.append(f"  - {readme_links.entry(view, folder, row, 'solution_id', 'solution', purpose)}")
        if one_line(answers.get(sid, "")):
            out.append(f"    - **Parameters:** {one_line(answers[sid])}")
    return out


def metric_lines(registry: Registry, view: View, folder: Path, metric: Dict[str, str]) -> List[str]:
    """One metric: bold linked name with its one-liner, its purpose when that adds to the one-liner, its formula and its measuring solutions."""
    purpose = one_line(metric.get("purpose", ""))
    lines = [f"- **Metric:** {readme_links.entry(view, folder, metric, 'metric_id')}"]
    if purpose and purpose != readme_links.one_liner_of(metric, "metric_id"):
        lines.append(f"  - **Purpose:** {purpose}")
    lines.append(f"  - **Formula:** {formula_of(metric)}")
    measured = measuring_lines(registry, view, folder, metric)
    return lines + (["  - **Measured by:**"] + [("  " + m if m.startswith("  - ") else "  " + m) for m in measured] if measured else [])


def block(registry: Registry, view: View, folder: Path, solution: Dict[str, str], level: str = "###", show_purpose: bool = True,
          leaderboard: bool = True, unmeasured=None) -> List[str]:
    """The block of one solution: heading with its bold linked name, purpose, selected implementation, metrics with formulas and measuring solutions, and
    (when ``leaderboard``) the top implementations table under it."""
    sid = solution.get("solution_id", "")
    name = readme_links.name_of(solution, "solution_id")
    full = readme_links.links_of(view).specs_entry(folder, sid)   # the handle opens the solution's every field
    lines = [f"{level} {readme_links.linked(view, folder, sid, name, 'solution')} ({f'[`{sid}`]({full})' if full else f'`{sid}`'})", ""]
    purpose, approach = one_line(solution.get("purpose", "")) or one_line(solution.get("description", "")), one_line(solution.get("approach", ""))
    if purpose and show_purpose:
        lines += [f"**Purpose:** {purpose}", ""]
    if approach:
        lines += [f"**Approach:** {approach}", ""]
    for label, column in (("Application question", "application_question"), ("Out of scope", "out_of_scope")):   # the order of the template in SKILL.md
        said = one_line(solution.get(column, ""))
        if said and said.lower().rstrip(".") != "none":
            lines += [f"**{label}:** {said}", ""]
    lines += connection_lines(registry, view, folder, solution)
    lines += [f"- **Entry call:** {entry_call(view, view.config.package if view.config else '', sid, solution)}", implementation_line(registry, view, folder, solution)]
    for metric in readme_top_implementations.metrics_of(registry, solution):
        lines += metric_lines(registry, view, folder, metric)
    lines.append("")
    if leaderboard:
        lines += readme_top_implementations.section(registry, view, solution, unmeasured, level + "#", folder)
    return lines
