"""The flows of Understanding: how a set of specifications is settled with its owner (``esoi run-flow understanding``), and how ESOI reaches the people and agents who apply it. It calls the one-line entry of each part in the order the work happens."""
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

from esoi.runtime.assemble_by_name.lazy_need import Lazy
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import load
from esoi.runtime.implementation_selection.declare import implementation
from esoi.runtime.run_a_solution_flow.flow_function import ask_model, ask_person, call, flow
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
        with intents.one_state(load(Path(project))):    # every part only reads the project, and they ask much the same of it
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
            report["intent_specification"] = report["readable-specs"]   # the specification as it stands, as a page to read
            from esoi.structure.intent_registry.registry import load_project
            from esoi.understanding.spec_search import spec_index, spec_search
            config, _ = load_project(project)
            views = spec_search.views_from_index(spec_index.build(config))
            report["spec-search"] = {"views": len(views)}
            from esoi.understanding.solution_consideration.fan_out import consider_solution
            report["solution-consideration"] = {"chars": consider_solution(project)["chars"]}
            return report


@flow("understanding")
def settle_specifications(suggestions=(), problems=(), source_material="", solution_coherence="", intent=""):
    """From many suggestions to the set of specifications to keep. What a model judges, a person is asked when no model is set."""
    traced = ask_model("For each suggestion, name the problem of the intent that it answers (by id). A suggestion that answers no problem is marked none and is cut.",
                       {"suggestions": suggestions, "problems": problems})
    grouped = ask_model("Group the suggestions that remain by purpose: one group for each thing they are for.", traced)
    best = ask_model("Definition-of-best test for each group: say what 'best' means for each member. The same best means the members are merged into one; a different best means they "
                     "stay separate.", grouped)
    survivors = ask_model("Extend-before-adding test for each survivor, three parts: (1) it has a distinct purpose from every existing specification, (2) there are competing alternatives "
                          "for how to carry it out, (3) it lasts beyond the present situation. A survivor that fails a part extends an existing specification instead of being added.", best)
    coherence = ask_model("Lay the survivors against the intent's solution-coherence paragraph. A gap is a missing link between what the paragraph says and a survivor; a surplus is a "
                          "survivor the paragraph does not reach.", {"survivors": survivors, "solution_coherence": solution_coherence})
    own_list = ask_model("Name every kind of use this intent has, and every kind of perspective that would judge specifications of it differently, those new to it among them. One list of short names.",
                         {"intent": intent})
    heard = ask_model("List the kinds of use this intent has and the kinds of perspective that would judge the survivors differently, then hear at least one perspective of each kind. Would this "
                      "perspective argue that there is a better option than all the existing alternatives, justified by data or evidence that has not been proven wrong? Answer with uses, perspectives "
                      "and heard: for each perspective who, kind, uses, found and argues (option, evidence, answered). own_list was made by someone who hasn't "
                      "seen your lists: give it back unshortened as second_look, by your names where they mean the same.", {"survivors": survivors, "intent": intent, "own_list": own_list})
    coverage = call("measure-perspective-coverage", heard)
    settled = ask_model("Settle every tie between a suggestion and the person's own words in the source material in favour of the person's own words, over AI suggestions.",
                        {"survivors": survivors, "source_material": source_material, "coverage": coverage})
    decided = ask_person("Keep, cut, merge or reword each survivor? The set is the owner's to decide.", show={"set": settled, "gaps_and_surplus": coherence},
                         choices={"kept": "the set is right as shown", "revise": "change it, then run again"})
    return {"set": settled, "decided": decided}
