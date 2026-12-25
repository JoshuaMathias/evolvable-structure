"""Rules about intents as containers: S28 and S29, S46 (a name is a name, not a handle) and S49 (a review prompt for a solution whose implementations may serve different purposes). They apply only where the structure folder holds an ``intent.csv``.

S28 the intent folders and the link from a sub-intent to the implementation it arises from, S29 ids across the tree
and the solutions an implementation builds on. The specification rules (R1 to R8, inside S26) check each specification type.
"""
from __future__ import annotations

import re
from collections import defaultdict
from typing import Dict, List

from esoi.terminal_text import plural
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.specs import FILES, MAY_BE_EMPTY
from esoi.structure.intent_registry import sub_intents
from esoi.structure.intent_registry.tables import ids
from esoi.structure.structure_check.rules.base import Context, RuleGroup
from esoi.structure.structure_quality.interface import ARMS_SHARE_LITTLE, mean_overlap

CROSS_PROJECT = re.compile(r"^@[\w.-]+/[\w.-]+$")
CROSS_PROJECT_IMPLEMENTS = re.compile(r"^@[\w.-]+/[\w.-]+(:[\w.-]+)?$")

SUMMARIES = {
    "S28": "Each intent folder has one intent.csv row with a unique intent_id and every field of the intent template; the "
           "top intent is a root (implements is empty, or names another project's solution as @project_id/solution_id); every intent below it is an implementation of a solution of its parent: a sub-intent is in a folder named by its intent_id, "
           "names, in implements, an implementation of its parent intent, that implementation names it back in "
           "sub_intent, and the sub-intent states the opportunities that justify it.",
    "S29": "A specification id is used once across the whole tree (also across specification types and intents), and every "
           "uses_solution_ids entry names a solution somewhere in the tree other than the implementation's own, or is written "
           "@project_id/solution_id for a solution of another project (listed in the local ESOI index, not read here).",
    "S46": "Advisory: a specification's `name` is the human-readable label that leads every generated page, not its handle: a name that is missing, equals its "
           "own id (or the arm part of it), is the id with a suffix or after a colon, or is written kebab-case or snake_case is informed, for intents, "
           "solutions, implementations, metrics, ideals, problems and components (waive as the specification id).",
    "S49": "Advisory review prompt: a solution with three or more implementations whose descriptions share little is read for one purpose and one level "
           "of specificity (a solution holds alternatives of the same job); a prompt, never a verdict (waive as the solution id).",
}

def review_prompts(ctx: Context) -> List[str]:
    """S49: a review prompt, not a verdict, for each solution with three or more implementations whose descriptions share little: read the list for
    one purpose and one level of specificity (a general solution's arms do the same job)."""
    out: List[str] = []
    by_solution: Dict[str, list] = defaultdict(list)
    for impl in ctx.registry.implementations:
        by_solution[impl.get("solution_id", "")].append(impl)
    for sid, impls in sorted(by_solution.items()):
        if len(impls) < 3 or not sid or ctx.waived("S49", sid):
            continue
        mean = mean_overlap(" ".join([i.get("name", ""), i.get("description", "")]) for i in impls)
        if mean < ARMS_SHARE_LITTLE:
            names = "; ".join(" ".join(i.get("name", "").split()) or i.get("implementation_id", "") for i in impls[:8])
            out.append(f"S49 {sid}: review prompt: read its {len(impls)} implementations for one purpose and one level of specificity ({names}). "
                       "A solution holds alternatives that do the SAME job; arms that serve different purposes mean it is mis-defined: split by purpose "
                       "(a general solution with general arms, specific solutions nested beneath or composed by it) and name the general alternatives missing")
    return out


HANDLE_STYLE = re.compile(r"^[a-z0-9]+(?:[-_][a-z0-9]+)+$")


def handle_reason(ident: str, name: str) -> str:
    """Why a name is a handle (missing, the id again or with a suffix, written like an id), or an empty string when it is a name. ``Farmers`` is a name, although its id, made from it, is ``farmers``."""
    tail = ident.split(":", 1)[-1].lower()
    low = name.lower()
    if not name:
        return "is missing"
    if name in (ident, tail) or (low in (ident.lower(), tail) and not name[:1].isupper()) or low.startswith(ident.lower() + ":") or low.startswith(ident.lower() + " (") \
            or low.startswith(tail + ":"):
        return "is the id again, or the id with a suffix"
    if HANDLE_STYLE.match(name):
        return "is written like an id (kebab-case or snake_case)"
    return ""


def handle_names(ctx: Context) -> List[str]:
    """S46: a specification's name that is missing, only its id again, its id plus a suffix, or kebab-case or snake_case is a handle, not a name."""
    out: List[str] = []
    registry = ctx.registry
    kinds = (("intent", [i.row for i in intents.discover(ctx.config)], "intent_id"), ("solution", registry.authored(), "solution_id"),
             ("implementation", registry.implementations, "implementation_id"), ("metric", registry.metrics, "metric_id"),
             ("ideal", registry.ideals, "ideal_id"), ("problem", registry.problems, "problem_id"),
             ("component", registry.components, "component_id"))
    for kind, rows, key in kinds:
        for row in rows:
            ident, name = row.get(key, "").strip(), " ".join(row.get("name", "").split())
            if not ident or ctx.waived("S46", ident):
                continue
            why = handle_reason(ident, name)
            if why:
                out.append(f"S46 {ident}: the {kind}'s name {name!r} {why}, which is a handle, not a name; next: write the human name a reader says "
                           "(`Mind`, `Card store`): it leads every generated page, diagram and table, and the id stays beside it as the handle")
    return out


def sub_intent_shape_problems(intent) -> List[str]:
    """S28 for a sub-intent: its folder is named by its id and it states its own opportunities."""
    bad: List[str] = []
    if intent.folder.name != intent.intent_id:
        bad.append(f"S28 {intent.intent_id}: its folder is named {intent.folder.name!r}; a sub-intent's folder is "
                   "named by its intent_id (rename the folder, or the id with every specification that names it)")
    if not intent.row.get("opportunities", "").strip():
        bad.append(f"S28 {intent.intent_id}: a sub-intent states in `opportunities` the opportunities that do not emerge "
                   "directly from its parent intent or the solution it implements (risks and uncertainties alone "
                   "belong in an implementation's disadvantages or the solution's metric)")
    return bad


def field_problems(intent, template: List[str], where: str) -> List[str]:
    """S28 for the fields of one intent specification: template fields left empty and the old ``opportunity`` column."""
    bad: List[str] = []
    empty = [k for k in template if not intent.row.get(k, "").strip() and k not in MAY_BE_EMPTY["intent"]]
    if empty:
        bad.append(f"S28 {intent.intent_id}: template {plural('field', empty)} not filled: {', '.join(empty)}"
                   + (" (the top intent is why this project exists, in its own words; the structure it applies is a "
                      "solution inside it)" if intent.is_top else ""))
    if "opportunity" in intent.row:
        bad.append(f"S28 {intent.intent_id}: {where} has the old column `opportunity`, renamed `opportunities` "
                   "(rename it in the header; the values stay)")
    return bad


def implementation_field_problems(intent, template: Dict[str, List[Dict[str, str]]]) -> List[str]:
    """S28 for a sub-intent, which is an implementation by type: every field the Implementation template requires is filled on the intent
    (the template's own marks decide; a top intent is never asked)."""
    if intent.is_top or not sub_intents.solution_of(intent.row.get("implements", "")):
        return []
    empty = [k for k in sub_intents.required_keys(template) if not intent.row.get(k, "").strip()]
    return [f"S28 {intent.intent_id}: a sub-intent is an implementation of the solution it implements; its {', '.join(empty)} "
            "state that implementation (they are columns of its intent.csv, not a separate implementation specification)"] if empty else []


def intent_problems(ctx: Context, intent, template: List[str], by_id: Dict[str, "intents.Intent"]) -> List[str]:
    """S28 for one intent folder: one specification, an id used once, the template filled, `implements` and `opportunities` as its level needs."""
    bad: List[str] = []
    where = str(intent.folder.relative_to(ctx.config.root)) + "/intent.csv"
    if not intent.rows:
        return [f"S28 {where}: holds 0 rows; an intent has exactly one specification"]
    if intent.rows != 1:
        bad.append(f"S28 {where}: holds {intent.rows} rows; an intent has exactly one specification")
    if not intent.intent_id:
        return bad + [f"S28 {where}: intent_id is empty"]
    if intent.intent_id in by_id:
        bad.append(f"S28 {where}: intent_id {intent.intent_id} is already used by another intent")
    by_id[intent.intent_id] = intent
    bad += field_problems(intent, template, where)
    bad += implementation_field_problems(intent, ctx.template)
    implements = intent.row.get("implements", "").strip()
    if intent.is_top:
        if implements and not CROSS_PROJECT_IMPLEMENTS.match(implements):
            bad.append(f"S28 {intent.intent_id}: the top intent is a root: it implements nothing of this repository. It may "
                       "name the solution of another project's intent it implements, written @project_id/solution_id "
                       f"(optionally :implementation), and says {implements!r}")
        return bad
    return bad + sub_intent_shape_problems(intent)


def solution_problems(intent, implements: str, solutions: Dict[str, Dict[str, str]]) -> List[str]:
    """S28 for a sub-intent whose ``implements`` is a solution id: the solution exists and lives in the parent intent."""
    spec_row = solutions.get(implements)
    if spec_row is None:
        return [f"S28 {intent.intent_id}: implements {implements!r}, which is not a solution"]
    if spec_row.get("intent_id", "") != intent.parent:
        return [f"S28 {intent.intent_id}: implements {implements}, which lives in {spec_row.get('intent_id', '')!r}, "
                f"not in its parent intent {intent.parent!r}"]
    return []


def implements_problems(intent, spec_rows: Dict[str, Dict[str, str]], solutions: Dict[str, Dict[str, str]]) -> List[str]:
    """S28 for one sub-intent: it implements a solution of its parent (or, in the older form, an implementation specification that
    names it back in `sub_intent`)."""
    implements = intent.row.get("implements", "").strip()
    if sub_intents.solution_of(implements):
        return solution_problems(intent, implements, solutions)
    spec_row = spec_rows.get(implements)
    if spec_row is None:
        return [f"S28 {intent.intent_id}: implements {implements!r}, which is not an implementation specification"]
    bad: List[str] = []
    if spec_row.get("intent_id", "") != intent.parent:
        bad.append(f"S28 {intent.intent_id}: implements {implements}, which lives in {spec_row.get('intent_id', '')!r}, "
                   f"not in its parent intent {intent.parent!r}")
    if spec_row.get("sub_intent", "").strip() != intent.intent_id:
        bad.append(f"S28 {implements}: the implementation a sub-intent arises from names it in `sub_intent` "
                   f"({intent.intent_id}), and this one says {spec_row.get('sub_intent', '').strip()!r}")
    return bad


def old_form_findings(found: list, spec_rows: Dict[str, Dict[str, str]]) -> List[str]:
    """Advice for each sub-intent still written the older way (`implements` names an implementation specification of the parent)."""
    return [f"S28 {i.intent_id}: implements {i.row.get('implements', '').strip()!r}, an implementation specification; a sub-intent is the "
            "implementation of its parent's solution, so its `implements` names the solution and its description, advantages and "
            "disadvantages live on the intent; run `esoi fields sub-intents --apply`"
            for i in found if not i.is_top and ":" in i.row.get("implements", "") and i.row.get("implements", "").strip() in spec_rows]


def sub_intent_link_problems(found: list, spec_rows: Dict[str, Dict[str, str]], by_id,
                             solutions: Dict[str, Dict[str, str]]) -> List[str]:
    """S28 for the link between a sub-intent and the implementation it arises from, in both directions."""
    bad: List[str] = []
    for intent in found:
        if not intent.is_top and intent.intent_id:
            bad += implements_problems(intent, spec_rows, solutions)
    for iid, spec_row in spec_rows.items():
        sub = spec_row.get("sub_intent", "").strip()
        if not sub:
            continue
        if sub not in by_id:
            bad.append(f"S28 {iid}: sub_intent names {sub!r}, which is not an intent")
        elif by_id[sub].row.get("implements", "").strip() not in (iid, spec_row.get("solution_id", "") if iid == f"{spec_row.get('solution_id', '')}:{sub}" else iid):
            bad.append(f"S28 {iid}: sub_intent names {sub}, whose intent.csv implements "
                       f"{by_id[sub].row.get('implements', '').strip()!r}")
    return bad


def shared_id_problems(ctx: Context, by_id) -> List[str]:
    """S29: an id is used by one kind of specification, and no intent id is also a specification id."""
    bad: List[str] = []
    users: Dict[str, List[str]] = defaultdict(list)
    for entity, (_, key) in FILES.items():
        rows = {"problem": ctx.registry.problems, "ideal": ctx.registry.ideals, "solution": ctx.registry.every_solution(),
                "implementation": ctx.registry.implementations, "metric": ctx.registry.metrics}[entity]
        for row in rows:
            if row.get(key):
                users[row[key]].append(f"{entity} in {row.get('intent_id', '')}")
    for rid, where in sorted(users.items()):
        kinds = {w.split(" in ")[0] for w in where}
        if len(kinds) > 1:
            bad.append(f"S29 {rid}: used by more than one kind of specification ({'; '.join(where)}); ids are unique across the tree")
    for rid in sorted(by_id):
        if rid in users:
            bad.append(f"S29 {rid}: an intent id is also the id of a specification ({'; '.join(users[rid])})")
    return bad


def uses_problems(ctx: Context, spec_rows: Dict[str, Dict[str, str]]) -> List[str]:
    """S29 for each solution an implementation builds on that is malformed, unknown or its own."""
    bad: List[str] = []
    solutions = {r.get("solution_id", "") for r in ctx.registry.every_solution()}
    for iid, spec_row in spec_rows.items():
        for target in ids(spec_row.get("uses_solution_ids", "")):
            if target.startswith("@"):
                if not CROSS_PROJECT.match(target):
                    bad.append(f"S29 {iid}: uses_solution_ids entry {target!r} is not written @project_id/solution_id")
            elif target not in solutions:
                bad.append(f"S29 {iid}: uses_solution_ids names {target!r}, which is not a solution in the tree")
            elif target == spec_row.get("solution_id"):
                bad.append(f"S29 {iid}: builds on its own solution {target}")
    return bad


UNPLACED_FIX = ("Fix: {name} isn't connected to a solution yet. Run `esoi next {id}`: it asks which of its parent's solutions {name} helps carry out "
                "(until then it is tracked, not a failure)")


FILL_FIX = ("Fix: write what is missing on {name}: `esoi specs set {id} FIELD \"YOUR TEXT\" --by person` for each field the line names "
            "(until then it is tracked, not a failure)")


def unplaced_to_advisory(ctx: Context, found: list, bad: List[str]) -> List[str]:
    """Findings that wait on the owner's words, not on a mistake, go to the advisory findings with the step that clears them, and do not fail the check: an intent in a subfolder
    whose ``implements`` is still empty (unplaced: it implements nothing, and states no opportunities of its own), and a placed sub-intent whose own words (opportunities, description,
    advantages, disadvantages) are not written yet."""
    unplaced = {i.intent_id for i in found if not i.is_top and i.intent_id and not i.row.get("implements", "").strip()}
    placed = {i.intent_id for i in found if not i.is_top and i.intent_id and i.row.get("implements", "").strip()}
    kept: List[str] = []
    names = {i.intent_id: (i.row.get("name", "") or i.intent_id) for i in found}
    for line in bad:
        who = line.split(":", 1)[0].removeprefix("S28 ")
        waiting = "states in `opportunities`" in line or "a sub-intent is an implementation of the solution it implements; its" in line
        if who in unplaced and ("implements ''" in line or "states in `opportunities`" in line):
            ctx.advisory.append(f"{line}. {UNPLACED_FIX.format(id=who, name=names.get(who, who))}")
        elif who in placed and waiting:
            ctx.advisory.append(f"{line}. {FILL_FIX.format(id=who, name=names.get(who, who))}")
        else:
            kept.append(line)
    return kept


TOP_UNLINKED_FIX = ("Fix: write `implements` on {name}'s top intent as @life-design/<solution>, the solution of the owner's life design that this project "
                    "carries out (`esoi specs set {id} implements \"@life-design/SOLUTION\" --by person`); the owner's account holds the same project id "
                    "as the repository id of the intent (until then it is tracked, not a failure)")


def has_life_design(ctx: Context, found: list) -> bool:
    """Whether this project belongs to a life design or a parent library: it says so (``[rules.S28] life_design = true``), it names a parent (``[parent]``), or one of its top
    intents already carries out a solution of another project. Nobody else is asked about one: a project stands on its own until its owner says otherwise."""
    return bool(ctx.config.option("S28", "life_design", False) or ctx.config.parent or any(i.is_top and i.row.get("implements", "").strip().startswith("@") for i in found))


def untraced_top_findings(found: list) -> List[str]:
    """S28 (advisory, only where ``has_life_design``): a project's top intent whose ``implements`` is empty is not traced to a solution of the owner's life design, so nobody can follow the project up to
    the intent it serves. The connection is one id, the project's own intent id, plus the life design solution it carries out."""
    return [f"S28 {i.intent_id}: the top intent implements no solution of the owner's life design, so the project cannot be traced up to the intent it serves. "
            + TOP_UNLINKED_FIX.format(id=i.intent_id, name=i.row.get("name", "") or i.intent_id)
            for i in found if i.is_top and i.intent_id and not i.row.get("implements", "").strip()]


def flow_diagram_findings(ctx: Context, found: list) -> List[str]:
    """S38 (advisory): where an intent has both a ``flow.json`` and a generated ``diagram.md``, every solution the flow calls should be a node of the diagram; flow.json is a third copy of the flow beside the
    coherence paragraph and the diagram, so a disagreement is shown, not failed."""
    import json
    import re
    out: List[str] = []
    names = {r.get("solution_id", ""): (r.get("name") or r.get("solution_id", "")) for r in ctx.registry.every_solution()}
    for intent in found:
        flow, diagram = intent.folder / "flow.json", intent.folder / "diagram.md"
        if not (flow.is_file() and diagram.is_file()):
            continue
        try:
            data = json.loads(flow.read_text(encoding="utf-8"))
        except ValueError:
            continue
        nodes = set(re.findall(r'\["([^"]+)"\]', diagram.read_text(encoding="utf-8")))
        calls: List[str] = []

        def visit(steps):
            for st in steps:
                if "call" in st:
                    calls.append(st["call"])
                for key in ("then", "else", "do"):
                    visit(st.get(key, []))
        visit(data.get("steps", []))
        for sid in dict.fromkeys(calls):
            label = names.get(sid, sid)
            if label not in nodes and sid not in nodes:
                out.append(f"S38 {intent.intent_id}: its flow.json calls {sid} ({label}), which is not a node of its diagram.md; next: draw it into the diagram (the implementations' `uses_solution_ids` and the solutions' outputs make the diagram, "
                           "then `esoi check --write-docs`), or take the call out of the flow")
    return out


def run(ctx: Context) -> List[str]:
    config = ctx.config
    if not config.intent_mode:
        return []
    found = intents.discover(config)
    template = [r["field_key"] for r in ctx.template.get("intent", []) if r["group"] == "specify" and r["required"] == "yes"]
    by_id: Dict[str, intents.Intent] = {}
    bad: List[str] = []
    for intent in found:
        bad += intent_problems(ctx, intent, template, by_id)
    spec_rows = {r.get("implementation_id", ""): r for r in ctx.registry.implementations}
    solutions = {r.get("solution_id", ""): r for r in ctx.registry.every_solution()}
    bad += sub_intent_link_problems(found, spec_rows, by_id, solutions)
    ctx.advisory.extend(old_form_findings(found, spec_rows))
    bad = unplaced_to_advisory(ctx, found, bad)
    ctx.advisory.extend(flow_diagram_findings(ctx, found))
    if has_life_design(ctx, found):
        ctx.advisory.extend(untraced_top_findings(found))
    bad += shared_id_problems(ctx, by_id)
    bad += uses_problems(ctx, spec_rows)
    if not config.is_disabled("S46"):
        ctx.advisory.extend(handle_names(ctx))
    if not config.is_disabled("S49"):
        ctx.advisory.extend(review_prompts(ctx))
    return bad


READS = frozenset({"tree", "records", "code", "docs", "config"})   # intents: specifications, the template, text overlap helpers in the library
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
