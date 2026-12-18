"""The flow of Understanding: how ESOI reaches the people and agents who apply it. It calls the one-line entry of each part in the order the work happens."""
from dataclasses import dataclass
from typing import Any, Dict

from esoi.runtime.assemble_by_name.lazy_need import Lazy
from esoi.structure.intent_registry import intents
from esoi.runtime.implementation_selection.declare import implementation
from esoi.understanding.interface import Understanding
from esoi.understanding.esoi_for_ai.interface import EsoiForAi
from esoi.understanding.readable_specs.interface import ReadableSpecs
from esoi.understanding.specification_correction.interface import SpecificationCorrecting
from esoi.understanding.review_tracker.interface import ReviewTracking
from esoi.understanding.remote_copy_sync.interface import RemoteCopySyncing
from esoi.understanding.local_application_index.interface import LocalApplicationIndexing
from esoi.understanding.specification_writing.interface import SpecificationWriting
from esoi.understanding.apply_solution.interface import ApplySolution


@implementation("communicate-intent", "understanding")
@dataclass
class UnderstandingFlow:
    """Hands the call to each part of Understanding in turn and gathers what each reports; the parts are typed needs, so each one can be
    replaced without changing this flow."""

    esoi_for_ai: Lazy[EsoiForAi]
    readable_specs: Lazy[ReadableSpecs]
    specification_correction: Lazy[SpecificationCorrecting]
    review_tracker: Lazy[ReviewTracking]
    remote_copy: Lazy[RemoteCopySyncing]
    local_index: Lazy[LocalApplicationIndexing]
    specification_writing: Lazy[SpecificationWriting]
    apply_solution: Lazy[ApplySolution]

    def review(self, project: str) -> Dict[str, Any]:
        with intents.session():    # the specification folders are found once for the whole review
            report: Dict[str, Any] = {
                "esoi-for-ai": self.esoi_for_ai.describe(project),
                "readable-specs": self.readable_specs.page(project),
                "specification-correction": self.specification_correction.pending(project),
                "review-tracker": self.review_tracker.stale(project),
                "remote-copy-sync": self.remote_copy.status(project),
                "local-application-index": self.local_index.describe(project),
                "specification-writing": self.specification_writing.describe(project),
                "apply-solution": {"problems": len(self.apply_solution.problems(project))},
            }
            from esoi.structure.intent_registry.registry import load_project
            from esoi.understanding.spec_search import spec_index, spec_search
            config, _ = load_project(project)
            views = spec_search.views_from_index(spec_index.build(config))
            report["spec-search"] = {"views": len(views)}
            from esoi.understanding.solution_consideration.fan_out import consider_solution
            report["solution-consideration"] = {"chars": consider_solution(project)["chars"]}
            return report
