"""The generated line of a solution on a specifications page: the implementation chosen now, as a link to that implementation's specification.

The implementation chosen now is the one the solution's ``selected`` cell names (the one that runs); a solution with none selected shows
the one its metric ranks first in the results log. Where the metric has a readable cascade, the line's note on what the metric decides comes
from the same decision ``esoi cascade`` and the checks (S10, S33) read (``stage_standings.decide``), not a plain ranking of the latest rows: it
names the implementation the cascade determines best and the tier that decided it, says "kept until measured at <tier>" when the selected
arm stays only because it is a kept incumbent, and names a different implementation as a challenger rather than calling it "the leader" when
it only led at an earlier tier. A baseline (``records.is_baseline``) never appears as the implementation the cascade determines best. A
measured arm is an implementation when its name is an implementation's key (dashes and underscores alike) or when an implementation lists the
arm's run command (``$ esoi run COMPONENT --impl ARM``) in its artifacts; an arm that is neither (a reference arm kept to test the metric) is
no implementation and is not named. When that implementation is a sub-intent the link goes to the sub-intent's section. A solution with
neither says so plainly. The line starts with ``>``, so reading a page back never takes it for an edit, and it is regenerated with the page,
so the staleness check covers it. Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

from esoi.optimization.leaderboard import ranking, results_log, stage_standings
from esoi.optimization.leaderboard.arm_selection import implementation_of_arm
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry, first_arm, harness_arms
from esoi.structure.library_adoption import inheritance
from esoi.understanding.readable_specs import already_decided
from esoi.understanding.specification_correction import spec_page as rp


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
    leader: str = ""              # the implementation key of the metric's decision when it names one other than the chosen implementation
    tier: str = ""                # the stage the decision was decided at
    status: str = ""              # "" (plain), "kept" (the chosen one is a kept incumbent) or "challenger" (leader names a challenger)
    parent: str = ""              # the solution the chosen implementation is inherited from, when it is
    inherited: str = ""           # what else the solution takes from the one it specializes, in words
    used_as: str = ""             # the answers of the lines that apply it, where no way is selected
    decided: str = ""             # what a person decided where no way is selected: an answer they are sure of
    settled: List[str] = field(default_factory=list)   # what was ruled out, and what must not happen (``already_decided``)

    def shown(self, index: rp.Index, folder: Path, key: str) -> str:
        """An implementation as a link to its section by its name, or its key in code marks when the page index does not hold it."""
        holder = self.parent or self.solution
        target = index.target(folder, f"{holder}:{key}") or index.target(folder, key)
        name = index.names.get(f"{holder}:{key}") or index.names.get(key) or key
        return f"[{name}]({target})" if target else f"`{key}`"

    def line(self, index: rp.Index, page_folder: Optional[Path] = None) -> str:
        """The blockquote line, its links written for a page in ``page_folder`` (default: the folder that holds the solution)."""
        folder = page_folder or self.source
        at = f" at {self.tier}" if self.tier else ""
        if not self.leader:
            note = ""
        elif self.status == "kept":
            note = f" {self.shown(index, folder, self.leader)} stays chosen, kept until measured{at}."
        elif self.status == "challenger":
            note = f" {self.shown(index, folder, self.leader)} is a challenger{at}."
        else:
            sufficient = f" at {self.tier}, the tier stated as sufficient for switching," if self.tier else ""
            note = f" The metric's leader{sufficient} is {self.shown(index, folder, self.leader)}."
        if not self.chosen and self.decided:
            return f"> {self.decided}." + note
        if not self.chosen:
            return (f"> In use: {self.used_as}." if self.used_as else "> No implementation is selected yet.") + note
        return f"> Chosen now: {self.shown(index, folder, self.chosen)} ({self.why})." + note


def cascade_decision(config: Config, registry: Registry, row: dict, component: str):
    """``(decision, stage name)`` of the first metric of the solution with a readable cascade that has a counting result for this component
    (the same decision ``esoi cascade``, the checks and ``esoi select`` read: ``stage_standings.decide``), or ``(None, "")``."""
    from esoi.optimization.leaderboard import cascade_stages, stage_standings, switching_policy
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry.tables import ids
    sid = row.get("solution_id", "")
    history = stage_standings.counted_history(config, component, results_log.all_results(config.results_path).get(component, {}), stale_reason)
    sufficient = switching_policy.sufficient_tier_for(config, sid)
    selected = (row.get("selected") or "").strip().partition(":")[2]
    for metric in registry.metrics if history else []:
        if sid not in ids(metric.get("solution_ids", "")) or ids(metric.get("measures_metric_ids", "")):
            continue
        stages, errors = cascade_stages.load_stages(config, metric)
        if errors or not stages:
            continue
        decision = stage_standings.decision_for(config, component, stages, history, lambda r: stale_reason(config, component, r, False),
                                                None, selected, sufficient=sufficient)[1]
        if not decision.winner:
            return None, ""
        return decision, (decision.sufficient or (stages[decision.stage].name if 0 <= decision.stage < len(stages) else ""))
    return None, ""


def chosen_lines(config: Config, registry: Registry, index: rp.Index, pages: List[rp.PageData], results=None) -> Dict[str, Chosen]:
    """``{solution id: Chosen}`` for every solution a page holds."""
    results = results_log.latest_by_impl(stage_standings.counted_results(config)) if results is None else results
    folder_of = {s.ident: p.folder for p in pages for s in p.sections}
    out: Dict[str, Chosen] = {}
    for row in registry.every_solution():
        sid = row.get("solution_id", "")
        if sid not in folder_of:
            continue
        component = first_arm(config, row.get("metric_command", ""))[0]
        selected = (row.get("selected") or "").strip().partition(":")[2] or (row.get("selected") or "").strip()
        decision, tier = cascade_decision(config, registry, row, component) if component else (None, "")
        if decision is not None:
            by_metric = implementation_of_arm(registry.implementations, sid, component, decision.winner)
            top = results.get(component, {}).get(decision.winner)
            leads = f"the metric determines it best, {ranking.passed_words(top)}" if top else "the metric determines it best"
            kept = decision.winner in decision.kept
            if selected and (by_metric == selected or not by_metric):
                out[sid] = Chosen(folder_of[sid], sid, selected,
                                  f"it is the one selected and kept until measured{f' at {tier}' if tier else ''}" if kept
                                  else f"it is the one selected and {leads}" if by_metric == selected else "it is the one selected")
            elif selected:
                out[sid] = Chosen(folder_of[sid], sid, selected, "it is the one selected", by_metric, tier, "challenger")
            else:
                out[sid] = Chosen(folder_of[sid], sid, by_metric, leads)
            continue
        top = leader_of(config, results, row.get("metric_command", ""))   # no readable cascade with a counting result: the plain ranking
        by_metric = implementation_of_arm(registry.implementations, sid, component, top["impl"]) if top else ""
        leads = f"it leads the metric, {ranking.passed_words(top)}" if top else ""
        if selected:
            out[sid] = Chosen(folder_of[sid], sid, selected, f"it is the one selected and {leads}" if by_metric == selected else "it is the one selected",
                              by_metric if by_metric != selected else "")
        else:
            out[sid] = Chosen(folder_of[sid], sid, by_metric, leads)
    for sid, held in out.items():
        held.used_as = already_decided.used_as(registry, sid)
    for sid, one in already_decided.decisions(config, registry).items():
        if sid in out:
            out[sid].why += f", {one.undecided}" if one.undecided else ""
            out[sid].decided, out[sid].settled = one.chosen if one.what else "", one.lines()[bool(one.what) + bool(one.in_use):]
    for row in registry.every_solution():
        held = out.get(row.get("solution_id", ""))
        if held is None or not row.get("specializes"):
            continue
        if row.get(inheritance.BEST) and not held.chosen:
            held.parent, _, held.chosen = row[inheritance.BEST].partition(":")
            held.why = f"inherited from {held.parent} until this solution selects its own"
        held.inherited = "; ".join(inheritance.told(row))
    return out
