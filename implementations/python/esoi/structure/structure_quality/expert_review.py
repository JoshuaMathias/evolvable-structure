"""The paid arm of Structure Quality, specified and not run: an expert model reads a project's specifications and code outline and judges its scoping.

PAID: it calls a model, so it runs only with a cost estimate, a staged sample (3, 10, 30), a call budget and Joshua's approval
(``esoi/metric-run-policy.md``). ``prompt`` builds what the model reads, ``parse`` turns its reply into the same report shape the static arms
return, and ``review`` joins them through a ``provider`` the caller injects, so nothing here chooses a vendor or reads a key.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable, Dict

from esoi.optimization.leaderboard import rating_scale
from esoi.structure.structure_quality.balance import REFERENCE_LINE, WEIGHTS, balanced, Dimension
from esoi.structure.structure_quality.project import Project

PER_CALL_TOKENS = {"input": 6000, "output": 600}   # the estimate behind the cost line in the metric record: one call per project reviewed
OUTLINE_FILES = 60

# The expert's object is the dimensions an outline can show: scope, size, coupling and reuse. Surface (exports used), behavior (contract tests)
# and flow (specifications against code) need what the outline does not hold, so the static arms measure them and the expert is not asked to guess.
JUDGED = ("scope", "size", "coupling", "reuse")
# Every value the reviewer may give is defined, with its construct, object and domain (rating_scale): no number whose meaning nothing defines.
LEVELS = ("construct: how much the state of a dimension of the project's structure, taken as a whole, costs a safe change to the project; "
          "object: one of the dimensions scope, size, coupling or reuse, of one project; domain: only the outline given (units, files, line counts, "
          "longest functions, imports), not the code's run-time behavior or anything outside the outline; "
          "levels because: four levels separate what changes which scorer a project's review supports: structure that blocks change, makes it "
          "costly, is sound with small flaws, or shows none, and a finer split is a precision a review of an outline cannot give reliably; "
          "direction: higher is better; "
          "0 means the dimension as a whole blocks safe change (an offender such as a cycle through the core, a solution doing several jobs or a "
          "drifted copy makes any change risky); 0.33 means the dimension as a whole makes change costly: serious offenders in several units, "
          "each a real cost to change; 0.67 means the dimension as a whole is sound with only minor offenders, each cheap to fix and not in the "
          "way of change; 1 means the dimension as a whole is sound and the outline shows no offender in it")
SCALE = rating_scale.parse(LEVELS)

INSTRUCTIONS = (
    "You are an expert reviewer of how a software project is divided into solutions. For each dimension below, choose exactly one level from "
    "this scale, give a one-sentence reason grounded in the outline, and list the worst offenders as short strings that begin with a path or "
    "unit name. Never give any other number. Judge only what the outline shows. Do not use em dashes in any text you write.\n"
    "Each level describes the whole dimension at that level:\n" + SCALE.text() + "\n"
    "Dimensions, all four answered: scope (one job per solution, arms share one purpose, every arm implements its interface with real bodies, "
    "no solution whose arms only pass each call on), size (parts short and simple enough to read whole), coupling (units call each other only "
    "through declared entry points, no cycles, a library never names its consumers; a stable low-level module many units import and that "
    "imports no solution, such as configuration or error types, is a shared kernel and not a reach-in), reuse (no copied code).\n"
    'Reply with one JSON object: {"scope": {"level": 0.67, "reason": "...", "offenders": []}, "size": {...}, "coupling": {...}, "reuse": {...}}.'
)


def outline(project: Project) -> str:
    """Per unit, its files with their line counts and the names of its functions: what an expert reads in place of the whole code."""
    rows = []
    for path, module in sorted(project.modules.items())[:OUTLINE_FILES]:
        longest = max([function[2] for function in module.functions] or [0])
        rows.append(f"{module.unit} | {path} | {module.lines} lines | longest function {longest} | imports {', '.join(sorted({b for b, _ in module.imports})[:8])}")
    return "\n".join(rows)


def prompt(project: Project) -> str:
    return f"{INSTRUCTIONS}\n\nOutline of the project (unit | file | size | imports):\n{outline(project)}"


def parse(reply: str) -> Dict[str, Any]:
    """The report a reply describes: each judged dimension at a level the scale defines, with its reason. A reply with no JSON object, a judged
    dimension left out, or one answered with an undefined value or no reason is an error, never a dimension quietly dropped (which would raise
    the balanced number). The dimensions the expert does not judge are reported as such."""
    found = re.search(r"\{.*\}", reply, re.S)
    if not found:
        raise ValueError("the reviewer's reply holds no JSON object")
    data = json.loads(found.group(0))
    missing = [name for name in JUDGED if not isinstance(data.get(name), dict) or data[name].get("level") is None]
    if missing:
        raise ValueError(f"the reviewer left out {', '.join(missing)}: every judged dimension is answered")
    dims = []
    for name in WEIGHTS:
        if name not in JUDGED:
            dims.append(Dimension(name, None, {"not judged": "the outline does not show it; the static arms measure it"}, []))
            continue
        entry = data[name]
        answer = rating_scale.answer(SCALE, name, 1.0, entry["level"], str(entry.get("reason") or ""))
        dims.append(Dimension(name, round(SCALE.position(answer.level), 4),
                              {"expert_level": answer.level, "meaning": answer.meaning, "reason": answer.reason},
                              [str(o) for o in entry.get("offenders", [])]))
    verdict = balanced(dims)
    return {"stage": 3, **verdict, "reference_line": REFERENCE_LINE, "judged": list(JUDGED),
            "dimensions": {d.name: {"score": d.score, "parts": d.parts, "offenders": d.offenders, "note": "expert review"} for d in dims}}


def review(project: Project, provider: Callable[[str], str]) -> Dict[str, Any]:
    return parse(provider(prompt(project)))
