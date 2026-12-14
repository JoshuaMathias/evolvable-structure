"""The generated line of a solution on a records page: the implementation chosen now, as a link to that implementation's record.

The implementation chosen now is the one the solution's metric ranks first in the results log when that name is one of the solution's own
implementation records, else the one its ``selected`` cell names. When that implementation is a sub-intent the link goes to the sub-intent's
section. A solution with neither says so plainly. The line starts with ``>``, so reading a page back never takes it for an edit, and it is
regenerated with the page, so the staleness check covers it. Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

from esoi.optimization.leaderboard import ranking, results_log
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry, harness_arms
from esoi.understanding.specification_correction import record_page as rp


def leader_of(config: Config, results: dict, command: str) -> Optional[dict]:
    """The top-ranked row of the first component the metric command runs, or None when nothing is recorded."""
    arms = harness_arms(config, command)
    rows = results.get(arms[0][0], {}) if arms else {}
    ranked = ranking.rank(rows) if rows else []
    return ranked[0] if ranked else None


@dataclass
class Chosen:
    """The implementation chosen now for a solution, and why: enough to write the line on any page, since its link depends on the page's folder."""
    source: Path                  # the folder that holds the solution
    solution: str
    chosen: str = ""              # the implementation key
    why: str = ""
    leader: str = ""              # the metric's leader when it is not one of the solution's implementations

    def line(self, index: rp.Index, page_folder: Optional[Path] = None) -> str:
        """The blockquote line, its links written for a page in ``page_folder`` (default: the folder that holds the solution)."""
        folder = page_folder or self.source
        note = f" The metric's leader is `{self.leader}`." if self.leader else ""
        if not self.chosen:
            return "> No implementation is selected yet." + note
        target = index.target(folder, f"{self.solution}:{self.chosen}") or index.target(folder, self.chosen)
        name = index.names.get(f"{self.solution}:{self.chosen}") or index.names.get(self.chosen) or self.chosen
        shown = f"[{name}]({target})" if target else f"`{self.chosen}`"
        return f"> Chosen now: {shown} ({self.why})." + note


def chosen_lines(config: Config, registry: Registry, index: rp.Index, pages: List[rp.PageData], results=None) -> Dict[str, Chosen]:
    """``{solution id: Chosen}`` for every solution a page holds."""
    results = results_log.latest_results(config.results_path) if results is None else results
    folder_of = {s.ident: p.folder for p in pages for s in p.sections}
    out: Dict[str, Chosen] = {}
    for row in registry.every_solution():
        sid = row.get("solution_id", "")
        if sid not in folder_of:
            continue
        keys = [i.get("implementation_id", "").partition(":")[2] for i in registry.implementations if i.get("solution_id") == sid]
        top = leader_of(config, results, row.get("metric_command", ""))
        selected = (row.get("selected") or "").strip()
        by_metric = top["impl"] if top and top.get("impl") in keys else ""
        if by_metric:
            out[sid] = Chosen(folder_of[sid], sid, by_metric, f"it leads the metric, {top.get('passed', '?')} of {top.get('cases', '?')} cases")
        else:
            out[sid] = Chosen(folder_of[sid], sid, selected, "it is the one selected", top["impl"] if top else "")
    return out
