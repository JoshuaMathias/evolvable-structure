"""The "Top implementations" table of a solution's README: the best-scoring alternatives with their recorded results, and what the metric measures.

A person reading a solution's folder wants to know which alternatives compete, which one wins and by how much, and what the score means. The table
is generated from the metric specifications and the results log the leader line uses, so it cannot disagree with them: alternatives are ranked best first
by ``ranking.rank`` (pass rate or balanced score, then cost), the top ``TOP`` are shown with the selected one always included, and a short note says
what the metric measures (its ``purpose``). A solution whose metric has no recorded result says so instead of showing an empty table.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from esoi.optimization.leaderboard import ranking
from esoi.structure.intent_registry.registry import Registry, harness_arms
from esoi.understanding.readable_specs.readme_view import View, first_sentence, impl_row, one_line, selected_of

TOP = 3


def metrics_of(registry: Registry, solution: Dict[str, str]) -> List[Dict[str, str]]:
    """The metric specifications a solution names (by name or id), else those whose ``solution_ids`` hold it, in specification order."""
    sid = solution.get("solution_id", "")
    named = {one_line(part).lower() for part in (solution.get("metric", "") or "").split(";") if one_line(part)}
    found = [m for m in registry.metrics if one_line(m.get("name", "")).lower() in named or m.get("metric_id", "").lower() in named]
    return found or [m for m in registry.metrics if sid in [s.strip() for s in (m.get("solution_ids", "") or "").split(";")]]


def impl_name(registry: Registry, solution_id: str, impl: str) -> str:
    """An alternative as a person reads it: its specification name with its handle in code font, or the handle alone."""
    base = impl.split("@")[0]
    for row in registry.implementations:
        ident = row.get("implementation_id", "")
        if row.get("solution_id") == solution_id and ident in (base, f"{solution_id}:{base}"):
            name = one_line(row.get("name", ""))
            if name and name.lower() != impl.lower():
                return f"{name} (`{impl}`)"
    return f"`{impl}`"


def result_cell(row: Dict[str, str]) -> str:
    """``94% (31 of 33 cases)``, or the balanced score when the run has one."""
    try:
        cases, passed = int(float(row.get("cases") or 0)), int(float(row.get("passed") or 0))
    except ValueError:
        return "recorded, unreadable"
    if str(row.get("balanced") or "").strip():
        return f"score {ranking.pass_rate(row):.2f} ({passed} of {cases} cases)"
    return f"{100 * ranking.pass_rate(row):.0f}% ({passed} of {cases} cases)" if cases else "no cases"


def cost_cell(row: Dict[str, str]) -> str:
    per = ranking.cost_per_passing(row)
    if per is None:
        return "n/a"
    unit, amount = per
    if unit != "usd":
        return f"{amount:.1f} calls"
    return "free" if amount == 0 else f"${amount:.4f}" if amount < 0.1 else f"${amount:.2f}"


def shown(ranked: List[Dict[str, str]], picked: str) -> List[Dict[str, str]]:
    """The top ``TOP`` rows, plus the selected arm when it ranks lower, so the reader always sees what is in use."""
    return ranked[:TOP] + [r for r in ranked[TOP:] if r.get("impl", "").split("@")[0] == picked]


def section(registry: Registry, view: View, solution: Dict[str, str], unmeasured: Optional[List[str]] = None, level: str = "###",
            folder: Optional[Path] = None) -> List[str]:
    """The heading, table and metric note of one solution ([] when it has no metric specification at all). A solution with no recorded result is
    named in ``unmeasured`` and given no section when the caller passes that list, so a page states it once for all of them."""
    sid = solution.get("solution_id", "")
    picked = selected_of(registry, solution).split(":")[-1].split("@")[0]
    lines: List[str] = []
    for metric in metrics_of(registry, solution)[:1]:
        arms = harness_arms(view.config, metric.get("command", "")) if view.config is not None else []
        rows = view.results.get(arms[0][0], {}) if arms else {}
        ranked = ranking.rank(rows) if rows else []
        lines += [f"{level} Top implementations of {one_line(solution.get('name', '')) or sid}", ""]
        if not ranked:
            lines += unmeasured_table(registry, sid, picked)
        if ranked:
            lines += ["| # | Implementation | Result | Cost per pass | In use |", "|---|---|---|---|---|"]
            for row in shown(ranked, picked):
                lines.append(f"| {ranked.index(row) + 1} | {impl_name(registry, sid, row['impl'])} | {result_cell(row)} | {cost_cell(row)} | "
                             f"{'selected' if row['impl'].split('@')[0] == picked else ''} |")
            if picked and ranked[0]["impl"].split("@")[0] != picked:
                lines += ["", "The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here."]
            more = len(ranked) - len(shown(ranked, picked))
            if more > 0:
                lines += ["", f"{more} more compared; the full list is in the results log."]
        else:
            lines += ["", "*No implementation has a recorded result yet, so the choice is not backed by a measurement.*"]
        name = one_line(metric.get("name", "")) or metric.get("metric_id", "")
        if folder is not None:
            from esoi.understanding.readable_specs import readme_links
            name = f"**{readme_links.linked(view, folder, metric.get('metric_id', ''), name)}**"
        what = first_sentence(metric.get("purpose", "")) or first_sentence(metric.get("record", ""))
        lines += ["", f"**How it is scored:** {name}." + (f" {what}" if what and what.rstrip('.') != name.rstrip('.') else ""),
                  "Result is the share of the metric's cases an implementation passes (its balanced score when it has one); "
                  "cost per pass is dollars per passing case.", ""]
    return lines


def unmeasured_table(registry: Registry, sid: str, picked: str) -> List[str]:
    """The implementations of a solution with no recorded result: each with 'not measured', the selected one marked, so what is in use shows without a measurement."""
    rows = [r for r in registry.implementations if r.get("solution_id") == sid]
    if not rows:
        return []
    chosen = impl_row(registry, sid, picked)
    lines = ["| Implementation | Result | In use |", "|---|---|---|"]
    for r in sorted(rows, key=lambda r: r is not chosen):
        short = r.get("implementation_id", "").partition(":")[2] or r.get("implementation_id", "")
        lines.append(f"| {impl_name(registry, sid, short)} | not measured | {'selected' if r is chosen else ''} |")
    return lines


def unmeasured_note(names: List[str], level: str = "###") -> List[str]:
    """The one line that names every solution of a page with no recorded result, in place of the same sentence under each."""
    if not names:
        return []
    return [f"{level} Not yet measured", "", f"*No implementation of {', '.join(names)} has a recorded result yet, so those choices are not backed by a measurement.*", ""]
