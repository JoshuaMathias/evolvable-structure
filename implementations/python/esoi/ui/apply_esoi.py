"""The entry of ESOI User Interface: Apply the framework to a project. ``esoi.run("apply-framework", ".")`` calls the other five sub-intents in the
order the work happens, each through its one-line entry: Standards, Understanding, Structure, Optimization, Runtime."""
import re
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Protocol, Tuple, runtime_checkable

from esoi.optimization.interface import Optimizing
from esoi.runtime.assemble_by_name.lazy_need import Lazy
from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.standards.interface import Standards
from esoi.structure.interface import Structuring
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import load
from esoi.ui.the_steps.interface import TheSteps
from esoi.understanding.interface import Understanding
from esoi.runtime.interface import review_runtime


# The four statements that make ESOI the root structure of an intent (the rating of Application effort, tiers 2 and 3), each with the
# words the guidance uses to say it (tier 2 checks that the guidance does) and the part of the review that answers it for a project.
STATEMENTS: Tuple[Tuple[str, str, str, str], ...] = (
    ("specified", "The intent is specified so that others can begin to carry it out.",
     r"others? (can|could|may) (begin|start|carry)|begin to carry|carry (it|the intent) out", "understanding"),
    ("comprehensive", "Everything built toward it falls under one of its solutions.",
     r"falls? under (one of its |a |one )?solution|everything (implemented|built)", "structure"),
    ("measured", "Each solution has an authoritative metric and a selected implementation.",
     r"(?s)authoritative metric.*selected implementation|selected implementation.*authoritative metric", "structure"),
    ("selected", "Those who depend on a solution use that selection.",
     r"automatic(ally)? use of the (best|selected)|use[sd]? (the |that )?(selected|selection)|depend\w* on .{0,60}(selected|selection)", "runtime"),
)
FIELD_GAP = r"[\s_'\u2019-]*(?:s)?[\s_'\u2019-]*"


def guidance_text(project: str) -> str:
    """The text of the guidance the project keeps for an intent owner: every markdown file of its copy of the skill (empty without one)."""
    from esoi.structure.skill_distribution.interface import skill_file
    entry = skill_file(project, "SKILL.md")
    return "\n".join(path.read_text(encoding="utf-8", errors="replace") for path in sorted(entry.parent.rglob("*.md"))) if entry.is_file() else ""


def names_field(text: str, key: str) -> bool:
    """Whether the guidance names a template field, by its key or by its label (``solution_coherence`` or ``Solution Coherence``)."""
    return re.search(r"(?<![A-Za-z])" + FIELD_GAP.join(re.escape(word) for word in key.split("_")) + r"(?![A-Za-z])", text, re.IGNORECASE) is not None


def guidance_form(project: str, text: Optional[str] = None) -> Dict[str, Any]:
    """The form check of Application effort (tier 2), free of cost: whether the guidance covers every field of every specification template
    of the project and each of the four statements of the root structure. ``passed`` is true only when nothing is uncovered."""
    from esoi.structure.intent_registry.registry import load_project
    from esoi.structure.intent_registry.template_sync.template import load_for
    guidance = guidance_text(project) if text is None else text
    config, _ = load_project(project)
    fields = [(entity, row["field_key"]) for entity, rows in load_for(config).items() for row in rows]
    uncovered = sorted({f"{entity}.{key}" for entity, key in fields if not names_field(guidance, key)})
    statements = {name: bool(re.search(pattern, guidance, re.IGNORECASE)) for name, _, pattern, _ in STATEMENTS}
    return {"fields": len(fields), "uncovered_fields": uncovered, "statements": statements,
            "uncovered_statements": [name for name, covered in statements.items() if not covered],
            "passed": not uncovered and all(statements.values())}


def holds(name: str, parts: Mapping[str, Any], project: str) -> Tuple[Optional[bool], str]:
    """``(whether the statement holds for the project, the evidence)`` from the review parts; ``None`` when the part that answers it was not run."""
    part = parts.get(dict((n, p) for n, _, _, p in STATEMENTS)[name])
    if part is None:
        return None, "the part that answers it was not run"
    if name == "specified":
        writing = part.get("specification-writing") or {}
        rated, passing = writing.get("rated"), writing.get("passing")
        return (None, "no rated specifications") if not rated else (passing == rated, f"{passing} of {rated} rated specifications pass")
    if name == "comprehensive":
        unowned = part.get("ownership-map")
        return (None, "no ownership report") if unowned is None else (not unowned, f"{len(unowned)} files belong to no component")
    if name == "measured":
        from esoi.structure.intent_registry.registry import load_project
        from esoi.structure.library_adoption.inheritance import BEST
        rows = load_project(project)[1].every_solution()
        lacking = sorted(r.get("solution_id", "") for r in rows if not (r.get("authoritative_metric_id") or "").strip() or not (r.get("selected") or r.get(BEST) or "").strip())
        return not lacking, f"{len(rows) - len(lacking)} of {len(rows)} solutions have both" + (f"; lacking: {', '.join(lacking)}" if lacking else "")
    chosen, names = part.get("implementation-selection"), part.get("assemble-by-name")
    if chosen is None or names is None:
        return None, "no selection or assembly report"
    return getattr(chosen, "name", None) in names, f"the cascade picks {getattr(chosen, 'name', chosen)} from the specifications and the assembler offers {', '.join(names) or 'nothing'}"


def root_structure(project: str, parts: Mapping[str, Any]) -> Dict[str, Any]:
    """The four statements of the root structure: each with whether the guidance covers it (the form check), whether it holds for the
    project and the evidence, and the form check as a whole."""
    form = guidance_form(project)
    out: List[Dict[str, Any]] = []
    for name, text, _, part in STATEMENTS:
        held, evidence = holds(name, parts, project)
        out.append({"statement": name, "text": text, "answered_by": part, "covered_by_guidance": form["statements"][name], "holds": held, "evidence": evidence})
    return {"statements": out, "form": form}


def step_and_intent(priority: Dict[str, Any]) -> Dict[str, Any]:
    """The two outputs the solution declares, from the next priority: ``next_step`` in plain words with its command, and the ``intent`` it belongs to."""
    if not priority or priority.get("error"):
        return {"next_step": {}, "intent": ""}
    from esoi.optimization.keep_metric_record import next_step
    act = priority.get("act") or {}
    intent = str(act.get("intent") or priority.get("intent") or "")
    step = next_step.step_of(priority, str(priority.get("solution_id") or intent), True)
    return {"next_step": {"says": step.says, "command": step.command}, "intent": intent}


@solution("apply-framework", kind="evaluate", entry="review", example=".")
@runtime_checkable
class ApplyingEsoi(Protocol):
    """How far a project applies ESOI: one read-only report from each container, and the four statements that make ESOI the root structure
    of the intent (each with whether the guidance covers it and whether it holds)."""

    def review(self, project: str) -> Dict[str, Any]: ...


@implementation("apply-framework", "ui")
class EsoiUserInterface:
    """Standards, then Understanding, then Structure, then Optimization, then Runtime, each called through its entry."""

    def __init__(self, standards: Lazy[Standards], understanding: Lazy[Understanding], structure: Lazy[Structuring], optimization: Lazy[Optimizing],
                 steps: Lazy[TheSteps]):
        self.steps = steps
        self.standards, self.understanding, self.structure, self.optimization = standards, understanding, structure, optimization

    def review(self, project: str) -> Dict[str, Any]:
        with intents.one_state(load(Path(project))):    # every part only reads the project, and they ask much the same of it
            parts = {"standards": self.standards.review(project), "understanding": self.understanding.review(project), "structure": self.structure.review(project),
                     "optimization": self.optimization.review(project), "runtime": review_runtime(),
                     "ui": {"the-steps": self.steps.describe(project)}}
            return {**parts, "root_structure": root_structure(project, parts), **step_and_intent(parts["structure"]["next_priority"])}


@implementation("apply-framework", "documents-only")
class DocumentsOnly:
    """What applying ESOI by hand needs: Understanding alone, with no checks and no measurements."""

    def __init__(self, understanding: Lazy[Understanding]):
        self.understanding = understanding

    def review(self, project: str) -> Dict[str, Any]:
        parts = {"understanding": self.understanding.review(project)}
        from esoi.optimization.keep_metric_record.next_milestone import next_priority
        return {**parts, "root_structure": root_structure(project, parts), **step_and_intent(next_priority(load(Path(project))))}
