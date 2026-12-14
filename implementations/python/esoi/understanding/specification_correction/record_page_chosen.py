"""The generated line of a solution on a records page: the implementation chosen now, as a link to that implementation's record.

The implementation chosen now is the one the solution's ``selected`` cell names (the one that runs); a solution with none selected shows
the one its metric ranks first in the results log. The line also says when the chosen one leads the metric, and names the leader when
another implementation does. A measured arm is an implementation when its name is an implementation's key (dashes and underscores alike) or
when an implementation lists the arm's run command (``$ esoi run COMPONENT --impl ARM``) in its artifacts; an arm that is neither (a
reference arm kept to test the metric) is no implementation and is not named. When that implementation is a sub-intent the link goes to the sub-intent's
section. A solution with neither says so plainly. The line starts with ``>``, so reading a page back never takes it for an edit, and it is
regenerated with the page, so the staleness check covers it. Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
import re
from pathlib import Path
from typing import Dict, List, Optional

from esoi.optimization.leaderboard import ranking, results_log
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry, first_arm, harness_arms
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
    leader: str = ""              # the implementation key of the metric's leader when it is not the chosen one
    tier: str = ""                # the stage the leader was decided at, when the end user stated a sufficient tier and it decided

    def shown(self, index: rp.Index, folder: Path, key: str) -> str:
        """An implementation as a link to its section by its name, or its key in code marks when the page index does not hold it."""
        target = index.target(folder, f"{self.solution}:{key}") or index.target(folder, key)
        name = index.names.get(f"{self.solution}:{key}") or index.names.get(key) or key
        return f"[{name}]({target})" if target else f"`{key}`"

    def line(self, index: rp.Index, page_folder: Optional[Path] = None) -> str:
        """The blockquote line, its links written for a page in ``page_folder`` (default: the folder that holds the solution)."""
        folder = page_folder or self.source
        at = f" at {self.tier}, the tier stated as sufficient for switching," if self.tier else ""
        note = f" The metric's leader{at} is {self.shown(index, folder, self.leader)}." if self.leader else ""
        if not self.chosen:
            return "> No implementation is selected yet." + note
        return f"> Chosen now: {self.shown(index, folder, self.chosen)} ({self.why})." + note


def implementation_of_arm(implementations: List[dict], sid: str, component: str, arm: str) -> str:
    """The key of the implementation of ``sid`` that the measured arm ``arm`` of ``component`` is, or empty when it is none: the key equals
    the arm's name (dashes and underscores alike), or the implementation lists the arm's run command in its artifacts."""
    def same(text: str) -> str:
        return text.strip().lower().replace("-", "_")
    command = re.compile(rf"esoi run {re.escape(component)} --impl {re.escape(arm)}(?![\w-])")
    own = [(i.get("implementation_id", "").partition(":")[2], i) for i in implementations if i.get("solution_id") == sid]
    for key, row in own:
        if same(key) == same(arm):
            return key
    return next((key for key, row in own if command.search(row.get("artifacts", ""))), "")


def sufficient_leader(config: Config, registry: Registry, row: dict, component: str) -> tuple:
    """``(arm, stage name)`` of the cascade's winner when the solution states a sufficient tier and it decided (results at a later stage did not), else ``("", "")``."""
    from esoi.optimization.leaderboard import cascade_stages, stage_standings, switching_policy
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry.tables import ids
    sufficient = switching_policy.sufficient_tier_for(config, row.get("solution_id", ""))
    history = results_log.all_results(config.results_path).get(component, {}) if sufficient else {}
    for metric in registry.metrics if history else []:
        if row.get("solution_id", "") not in ids(metric.get("solution_ids", "")) or ids(metric.get("measures_metric_ids", "")):
            continue
        stages, errors = cascade_stages.load_stages(config, metric)
        if errors or not stages:
            continue
        decision = stage_standings.decision_for(config, component, stages, history, lambda r: stale_reason(config, component, r, False),
                                                None, (row.get("selected") or "").strip().partition(":")[2], sufficient=sufficient)[1]
        return (decision.winner, decision.sufficient) if decision.winner and decision.sufficient else ("", "")
    return "", ""


def chosen_lines(config: Config, registry: Registry, index: rp.Index, pages: List[rp.PageData], results=None) -> Dict[str, Chosen]:
    """``{solution id: Chosen}`` for every solution a page holds."""
    results = results_log.latest_results(config.results_path) if results is None else results
    folder_of = {s.ident: p.folder for p in pages for s in p.sections}
    out: Dict[str, Chosen] = {}
    for row in registry.every_solution():
        sid = row.get("solution_id", "")
        if sid not in folder_of:
            continue
        top = leader_of(config, results, row.get("metric_command", ""))
        component = first_arm(config, row.get("metric_command", ""))[0]
        selected = (row.get("selected") or "").strip().partition(":")[2] or (row.get("selected") or "").strip()
        by_metric = implementation_of_arm(registry.implementations, sid, component, top["impl"]) if top else ""
        arm, stage = sufficient_leader(config, registry, row, component) if component else ("", "")
        if arm:   # the stated sufficient tier decided: its winner is the metric's leader, as the cascade reads it
            by_metric, top = implementation_of_arm(registry.implementations, sid, component, arm), (results.get(component, {}).get(arm) or top)
        leads = f"it leads the metric, {top.get('passed', '?')} of {top.get('cases', '?')} cases" if top else ""
        if selected:
            out[sid] = Chosen(folder_of[sid], sid, selected, f"it is the one selected and {leads}" if by_metric == selected else "it is the one selected",
                              by_metric if by_metric != selected else "", stage if by_metric != selected else "")
        else:
            out[sid] = Chosen(folder_of[sid], sid, by_metric, leads)
    return out
