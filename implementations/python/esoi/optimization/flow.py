"""The flow of Optimizing: how a project comes to run the implementation the evidence shows is best. It calls the one-line entry of each part in the order the work happens."""
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

from esoi.runtime.assemble_by_name.lazy_need import Lazy
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import load
from esoi.runtime.implementation_selection.declare import implementation
from esoi.optimization.interface import Optimizing
from esoi.optimization.measurement_harness.interface import MeasurementHarnessing
from esoi.optimization.when_metrics_are_run.interface import WhenMetricsAreRun
from esoi.optimization.leaderboard.interface import Leaderboarding
from esoi.optimization.promote_the_winner.interface import WinnerPromoting
from esoi.optimization.keep_metric_record.interface import MetricRecordKeeping


@implementation("optimize-intent", "optimization")
@dataclass
class OptimizationFlow:
    """Hands the call to each part of Optimization in turn and gathers what each reports, with ``best_implementations``: the one selected for each solution; the parts are typed needs, so each one can be
    replaced without changing this flow."""

    harness: Lazy[MeasurementHarnessing]
    when: Lazy[WhenMetricsAreRun]
    board: Lazy[Leaderboarding]
    promotion: Lazy[WinnerPromoting]
    record: Lazy[MetricRecordKeeping]

    def review(self, project: str) -> Dict[str, Any]:
        with intents.one_state(load(Path(project))):    # every part only reads the project, and they ask much the same of it
            report: Dict[str, Any] = {
                "measurement-harness": self.harness.components(project),
                "when-metrics-are-run": self.when.describe(project),
                "leaderboard": self.board.standings(project),
                "promote-the-winner": self.promotion.proposals(project),
                "keep-metric-record": self.record.readings(project),
            }
            from esoi.optimization.leaderboard.arm_selection import chosen_name
            from esoi.structure.intent_registry.registry import load_project
            from esoi.structure.library_adoption.inheritance import BEST
            loaded = load_project(project)[1]
            report["best_implementations"] = {row["solution_id"]: chosen for row in loaded.every_solution() if (chosen := chosen_name(row, loaded) or row.get(BEST, ""))}
            return report
