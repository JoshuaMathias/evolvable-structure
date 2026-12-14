"""The flow of Understanding: how ESOI reaches the people and agents who apply it. It calls the one-line entry of each part in the order the work happens."""
from dataclasses import dataclass
from typing import Any, Dict

from esoi.runtime.assemble_by_name.lazy_need import Lazy
from esoi.structure.intent_registry import intents
from esoi.runtime.implementation_selection.declare import implementation
from esoi.understanding.interface import Understanding
from esoi.understanding.the_standard.interface import TheStandard
from esoi.understanding.esoi_for_ai.interface import EsoiForAi
from esoi.understanding.readable_records.interface import ReadableRecording
from esoi.understanding.specification_correction.interface import SpecificationCorrecting
from esoi.understanding.review_tracker.interface import ReviewTracking
from esoi.understanding.remote_copy_sync.interface import RemoteCopySyncing
from esoi.understanding.local_application_index.interface import LocalApplicationIndexing
from esoi.understanding.specification_writing.interface import SpecificationWriting


@implementation("esoi-understanding", "understanding")
@dataclass
class UnderstandingFlow:
    """Hands the call to each part of Understanding in turn and gathers what each reports; the parts are typed needs, so each one can be
    replaced without changing this flow."""

    the_standard: Lazy[TheStandard]
    esoi_for_ai: Lazy[EsoiForAi]
    readable_records: Lazy[ReadableRecording]
    specification_correction: Lazy[SpecificationCorrecting]
    review_tracker: Lazy[ReviewTracking]
    remote_copy: Lazy[RemoteCopySyncing]
    local_index: Lazy[LocalApplicationIndexing]
    specification_writing: Lazy[SpecificationWriting]

    def review(self, project: str) -> Dict[str, Any]:
        with intents.session():    # the record folders are found once for the whole review
            report: Dict[str, Any] = {
                "the-standard": self.the_standard.describe(project),
                "esoi-for-ai": self.esoi_for_ai.describe(project),
                "readable-records": self.readable_records.page(project),
                "specification-correction": self.specification_correction.pending(project),
                "review-tracker": self.review_tracker.stale(project),
                "remote-copy-sync": self.remote_copy.status(project),
                "local-application-index": self.local_index.describe(project),
                "specification-writing": self.specification_writing.describe(project),
            }
            from esoi.structure.intent_registry.registry import load_project
            from esoi.understanding.spec_search import spec_index, spec_search
            config, _ = load_project(project)
            views = spec_search.views_from_index(spec_index.build(config))
            report["spec-search"] = {"views": len(views)}
            from esoi.understanding.solution_consideration.fan_out import consider_solution
            report["solution-consideration"] = {"chars": consider_solution(project)["chars"]}
            return report
