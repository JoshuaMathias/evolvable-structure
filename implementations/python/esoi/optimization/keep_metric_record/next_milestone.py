"""``esoi next [SOLUTION | INTENT | MILESTONE_ID]``: the next milestone to work on and the next measurement toward it. A view computed on read; nothing here is
stored.

* A solution: its first milestone that is neither met nor archived (the list is in priority order), and the next measurement toward it.
* An intent: first the next milestone of the solution it implements in its parent intent (the containing solution, when it has one), labelled "Informs
  priorities" because it informs which of the intent's own milestones come first; then the next milestone of each of the intent's own solutions, earliest
  target completion time first (a milestone with no target time follows those with one, in the solutions' listed order). With ``all_solutions`` every
  solution's is listed; otherwise only the first.
* No argument: the top intent. A milestone id (``<solution id>#<key>``): that milestone and its next measurement, met or not.

Whichever of these a block shows, when its solution's selected implementation is itself a sub-intent (an intent that implements the solution), the chain
descends into that sub-intent and shows its own next milestone the same way, indented one level further, down to a solution whose next measurement is
concrete (a tier with a command, or a translation to make): see ``descend``.

The next measurement toward a milestone that names a tier of a metric is the first tier of that metric's cascade, up to the named tier, that the selected
implementation has no passing recorded result for (the walk ``esoi cascade`` and ``esoi.optimization.leaderboard.tiers`` make), with the command that
records it when the metric has one. A task in another system carries the milestone id and nothing else; ESOI stores no task. Prose milestones (not yet
converted by ``esoi milestones migrate``) have no id and no metric, so their act is to convert them.

``run_cli`` prints one labelled, indented block per level of the chain (``render``); ``--json`` gives the same data, nested, with names and ids.
"""
from __future__ import annotations

import shlex

import datetime
import json
import re
from dataclasses import replace
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.terminal_text import amount, failure, quoted, sentence
from esoi.structure.intent_registry import milestones
from esoi.structure.intent_registry.milestones import Milestone
from esoi.structure.intent_registry.tables import inherited

NO_TARGET = "no target completion time yet"
FIELD_WIDTH = 19   # every label, with its colon, padded to this width before the value ("Next measurement:" is the longest)


def moment(text: str) -> str:
    """A target as one sortable text: a date counts as the start of that day."""
    return text if "T" in text else f"{text}T00:00"


def owning_intent_name(tree, solution: Dict[str, str]) -> str:
    """The name of the intent a solution belongs to (``tree`` is ``intents.discover``'s result), or its id when the intent is not found."""
    iid = solution.get("intent_id", "")
    hit = next((i for i in tree if i.intent_id == iid), None) if tree else None
    return (hit.row.get("name", "") if hit else "") or iid or "(its intent)"


def chosen_sub_intent(config, solution: Dict[str, str]):
    """The sub-intent (an intent whose ``implements`` names this solution) that the solution's ``selected`` cell names, or ``None`` when its selected
    implementation is not one."""
    from esoi.structure.intent_registry import intents
    selected = (solution.get("selected") or "").strip().rsplit(":", 1)[-1]
    if not selected:
        return None
    sid = solution.get("solution_id", "")
    return next((i for i in sub_intents_of(intents.discover(config), sid) if i.intent_id == selected), None)


DEFAULT_HOLDER = "code"   # a class that states no holder is applied by code
DEFAULT_PERSPECTIVE = "automated"   # a class that states no perspective needs no participant: code runs it unattended; every other kind is open


def remaining_cases(config, component: str, arm: str) -> List[str]:
    """The ids of the component's cases the arm has no passing result for in the run log (what a tier applied to the parts still unmeasured would cover)."""
    from pathlib import Path
    from esoi.optimization.leaderboard.case_identity import cases_digest
    from esoi.optimization.measurement_harness.case_loading import load_cases
    from esoi.optimization.when_metrics_are_run import run_log
    latest = run_log.latest_by_case(run_log.read(Path(config.root) / config.runs_log), component, arm, cases_digest(component, config.evaluation))
    return [str(c["id"]) for c in load_cases(component, config) if latest.get(str(c["id"]), {}).get("ok") != "1"]


def split_perspective(value: str) -> Dict[str, str]:
    """``{"kind", "name"}`` of a perspective value ``kind`` or ``kind:name`` (``blind-walker:ai``, ``domain-expert:a-person``): the kind is open, the name optional for any kind."""
    kind, _, name = (value or "").strip().partition(":")
    return {"kind": kind.strip() or DEFAULT_PERSPECTIVE, "name": name.strip()}


def split_holder(value: str) -> Dict[str, str]:
    """``{"type", "name"}`` of a holder value ``type`` or ``type:name`` (``ai:haiku``, ``human:a-person``, ``code``): the type is open, the name optional for any type."""
    kind, _, name = (value or "").strip().partition(":")
    return {"type": kind.strip() or DEFAULT_HOLDER, "name": name.strip()}


def application(config, loaded, metric: Dict[str, str], stage, component: str, arm: str, command: str, what: str) -> Dict[str, Any]:
    """The act of one tier: apply the measuring solution it names (``applies``, else the metric's own) with the tier's parameters to the parts still
    unmeasured, from the perspective its class gives (the stage's ``perspective``, else the ``perspective`` on its ``specializes`` chain down to
    ``measure-by-perspective``, else ``automated``; the kinds stay open). An arm that an agent carries out (it defines a brief) is handed with its brief."""
    from esoi.optimization.measurement_harness.agent_trial import carries_brief
    from esoi.structure.intent_registry import measuring
    from esoi.structure.library_adoption.resolve import holder_of, perspective_of
    own = [m.strip() for m in (metric.get("measuring_solution_ids") or "").split(";") if m.strip()]
    applied = stage.applies or (own[0] if own else "")
    perspective = split_perspective(stage.perspective or perspective_of(loaded, applied))
    holder = split_holder(stage.holder or holder_of(loaded, applied))
    who = perspective["kind"] + (f" ({perspective['name']})" if perspective["name"] else "")
    by_whom = holder["type"] + (f" ({holder['name']})" if holder["name"] else "")
    params = {k: v for k, v in (("sample", stage.sample), ("real", {True: "yes", False: "no"}.get(stage.real, "")), ("by", stage.by)) if v}
    answer = measuring.parameters_of(metric).get(applied, "")
    if answer:
        params["application"] = answer
    left = remaining_cases(config, component, arm) if stage.applies else []
    out: Dict[str, Any] = {"perspective": perspective, "holder": holder, "applies": applied, "parameters": params, "remaining": left}
    shown = f" (parameters: {', '.join(f'{k}={v}' for k, v in params.items())})" if params else ""
    part = f" to the {amount(len(left), 'part')} without a passing result ({', '.join(left[:6])}{' ...' if len(left) > 6 else ''})" if left else ""
    base = f"{what}: apply {applied}{shown}{part}; perspective {who}, held by {by_whom}"
    if perspective["kind"] == DEFAULT_PERSPECTIVE and holder["type"] == DEFAULT_HOLDER:
        out["text"] = f"{base}, no one is needed: {command}"
    elif carries_brief(config, component, arm):
        brief = f"esoi run {component} --impl {arm} --brief" + (f" --scenario {','.join(left)}" if left else "")
        out.update(brief=brief, text=f"{base}. Hand it `{brief}` (one id or a batch); each `--submit FILE` fills only the part it covers; then record with `{command}`")
    else:
        out["text"] = f"{base}; to be done from that perspective, then record with `{command}`"
    return out


def act_for_tier(config, loaded, solution: Dict[str, str], metric: Dict[str, str], ref: milestones.MetricRef, today: Optional[datetime.date]) -> Dict[str, Any]:
    """The next measurement toward a tier of one metric: the first tier (up to the named one) with no passing result for the selected implementation."""
    from esoi.optimization.leaderboard import cascade_report, tiers
    from esoi.optimization.leaderboard.cascade_stages import load_stages
    sid = solution.get("solution_id", "")
    mid = metric.get("metric_id", "")
    name = metric.get("name", "") or mid
    stages, errors = load_stages(config, metric)
    if errors or not stages:
        return {"kind": "describe", "metric_id": mid, "metric_name": name,
                "text": f"{name} has no readable cascading conditionals ({errors[0] if errors else 'none written'}): write its tiers first"}
    cascade = tiers.cascade_of(config, loaded, sid, metric, stages, today)
    component, arm = cascade_report.metric_arm(config, loaded, metric, [sid])
    status = tiers.status_of(cascade, arm) if arm else tiers.TierStatus("", mid)
    wanted = tiers.number(ref.at)
    for stage_name, tier, how in status.stages:
        if tier is not None and tier <= wanted and not how.startswith("passed"):
            stage = next(s for s in stages if s.name == stage_name)
            label = tiers.label(tier)
            act: Dict[str, Any] = {"kind": "run", "metric_id": mid, "metric_name": name, "tier": label.lower(), "stage": stage_name, "implementation": arm}
            if stage.idea:
                act.update(kind="rate", text=f"tier {label} ({stage_name}) of {name}: the intent owner rates the specification")
            elif component and arm and not stage.unrun:
                command = cascade_report.run_command(component, arm, stage)
                act.update(command=command, text=f"tier {label} ({stage_name}) of {name}: {command}")
                act.update(application(config, loaded, metric, stage, component, arm, command, f"tier {label} ({stage_name}) of {name}"))
            else:
                act.update(text=f"tier {label} ({stage_name}) of {name}: not yet run; no command records it")
            return act
    if not arm:
        sub = chosen_sub_intent(config, solution)
        if sub is not None:
            iname = sub.row.get("name", "") or sub.intent_id
            return {"kind": "sub-intent", "metric_id": mid, "metric_name": name, "intent_id": sub.intent_id, "intent_name": iname,
                    "text": f"carried out through intent {iname}"}
        from esoi.structure.intent_registry.registry import harness_arms
        first_index = next((i for i, t in enumerate(cascade.tiers) if t is not None), None)
        if first_index is None:
            return {"kind": "describe", "metric_id": mid, "metric_name": name, "text": f"{name} has no tiers to run"}
        stage, label = stages[first_index], tiers.label(cascade.tiers[first_index])
        listed = [i for c, i in harness_arms(config, metric.get("command", "")) if c == component] if component else []
        if listed and not stage.unrun:
            detail = cascade_report.run_command(component, listed[0], stage)
            return {"kind": "describe", "metric_id": mid, "metric_name": name, "tier": label.lower(), "stage": stage.name, "text": f"{name}, tier {label} ({stage.name}): {detail}"}
        if stage.idea:   # nothing is built to run: the owner, or an AI acting as them, rates the specification, and the prompt for that is one command
            command = f'esoi spec prompt {sid} --task {quoted(f"rate how likely {sid} achieves the purpose of {name}")}'
            return {"kind": "rate", "metric_id": mid, "metric_name": name, "tier": label.lower(), "stage": stage.name, "command": command,
                    "text": f"{name}, tier {label} ({stage.name}): nothing is built to run yet, so the intent owner (or an AI acting as them) rates the specification; `{command}` prints what to answer"}
        return {"kind": "describe", "metric_id": mid, "metric_name": name, "tier": label.lower(), "stage": stage.name,
                "text": f"{name}, tier {label} ({stage.name}): no command records it yet; do what the stage's instruction says (`esoi cascade {sid}` shows it) and record the result by hand"}
    return {"kind": "mark-met", "metric_id": mid, "metric_name": name, "tier": ref.at,
            "text": "none left to run; record the milestone as met (`esoi next --met MILESTONE_ID DATE`)"}


def act_for(config, loaded, solution: Dict[str, str], found: Milestone, today: Optional[datetime.date]) -> Dict[str, Any]:
    """The next measurement toward one structured milestone."""
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    if not found.metrics:
        return {"kind": "translate", "text": "none yet (the milestone names no metric)"}
    for ref in found.metrics:
        metric = by_id.get(ref.metric_id)
        if metric is None:
            return {"kind": "describe", "metric_id": ref.metric_id, "metric_name": ref.metric_id, "text": f"{ref.metric_id} is not a metric record"}
        if ref.kind == "tier":
            try:
                return act_for_tier(config, loaded, solution, metric, ref, today)
            except (ValueError, OSError) as exc:
                name = metric.get("name", "") or ref.metric_id
                return {"kind": "describe", "metric_id": ref.metric_id, "metric_name": name, "text": f"the cascade of {name} cannot be read: {exc}"}
    ref = found.metrics[0]
    metric = by_id[ref.metric_id]
    name = metric.get("name", "") or ref.metric_id
    command = metric.get("command", "")
    text = name + (f": compare with {ref.at}" if ref.kind == "value" else ": say which tier or value this milestone stands for")
    return {"kind": "measure", "metric_id": ref.metric_id, "metric_name": name, **({"command": command} if command else {}),
            "text": text + (f": {command}" if command else "")}


def work_folder(config, sid: str):
    """The folder that holds a solution's ``solutions.csv`` row, where its ``milestone_work.csv`` lives beside it, or ``None``."""
    from esoi.structure.intent_registry import rowedit
    found = rowedit.locate(config, sid)
    return found.folder if found is not None else None


def work_of(config, mid: str):
    """The logged work of a milestone id, or ``None`` when it has none or no id."""
    from esoi.structure.intent_registry import milestone_work
    if not mid:
        return None
    sid, _ = milestones.split_id(mid)
    folder = work_folder(config, sid) if sid else None
    return milestone_work.of(folder, mid) if folder is not None else None


def work_fields(config, mid: str) -> Dict[str, str]:
    work = work_of(config, mid)
    return {"latest_work": work.latest_work if work else "", "latest_artifacts": work.latest_artifacts if work else "",
            "latest_by": work.by if work else "", "latest_at": work.at if work else ""}


def entry(config, loaded, solution: Dict[str, str], found: Milestone, position: int, total: int, today: Optional[datetime.date],
          tree=None, informs: bool = False) -> Dict[str, Any]:
    """One result: the milestone as data (id first), its place in the list, the work last logged toward it, and the next measurement toward it."""
    sid = solution.get("solution_id", "")
    data = milestones.as_data(sid, [found])[0]
    return {**data, "solution_id": sid, "solution_name": solution.get("name", "") or sid, "position": position, "total": total, "structured": True,
            "target_text": found.target or NO_TARGET, "informs": informs, "intent_name": owning_intent_name(tree, solution) if tree is not None else "",
            **work_fields(config, data["id"]), "act": act_for(config, loaded, solution, found, today), **operator_of(config, solution)}


def operator_of(config, solution: Dict[str, str]) -> Dict[str, str]:
    """Who normally carries the solution out, in words, and the command that shows what they should know first; nothing when its specification doesn't say."""
    from esoi.structure.intent_registry import operators
    said = operators.in_words(solution.get("operator", ""), config.operator_types if config is not None else ())
    return {"operator": said, "operator_briefing": f"esoi spec prompt {solution.get('solution_id', '')}"} if said else {}


def prose_entry(solution: Dict[str, str], tree=None, informs: bool = False) -> Optional[Dict[str, Any]]:
    """The first unmet prose milestone of a solution not yet converted (no id, no metric, and so no logged work either)."""
    from esoi.optimization.keep_metric_record import spec_slice
    cell = solution.get("milestones", "")
    step = spec_slice.next_milestone(cell)
    if step is None:
        return None
    return {"id": "", "key": "", "sentence": step.text, "metrics": [], "met": "", "end_condition": "", "target": "", "archived": "",
            "solution_id": solution.get("solution_id", ""), "solution_name": solution.get("name", "") or solution.get("solution_id", ""),
            "position": step.number, "total": len(spec_slice.parse_milestones(cell)), "structured": False, "target_text": NO_TARGET, "informs": informs,
            "intent_name": owning_intent_name(tree, solution) if tree is not None else "",
            "latest_work": "", "latest_artifacts": "", "latest_by": "", "latest_at": "",
            "act": {"kind": "migrate", "text": "migrate it with `esoi milestones migrate --apply` (keeps every word; without --apply it shows what would change)"}}


def next_of(config, loaded, solution: Dict[str, str], today: Optional[datetime.date] = None, informs: bool = False, tree=None) -> Optional[Dict[str, Any]]:
    """The next milestone of a solution (first unmet, unarchived) with its act, or None when it has none left."""
    found, _, structured = milestones.of_row(solution)
    if not structured:
        prose = prose_entry(solution, tree, informs)
        return {**prose, **operator_of(config, solution)} if prose else None
    for position, m in enumerate(found, 1):
        if m.open:
            return entry(config, loaded, solution, m, position, len(found), today, tree, informs)
    return None


def solution_named(loaded, ident: str) -> Optional[Dict[str, str]]:
    return next((s for s in loaded.every_solution() if s.get("solution_id") == ident), None)


def containing_solution(config, intent, loaded) -> Optional[Dict[str, str]]:
    """The solution of the parent intent that ``intent`` implements, when it has one."""
    from esoi.structure.intent_registry import sub_intents
    sid = sub_intents.solution_of(intent.row.get("implements", ""))
    return solution_named(loaded, sid) if sid else None


def intent_solutions(loaded, intent_id: str) -> List[Dict[str, str]]:
    return [s for s in loaded.every_solution() if s.get("intent_id", "") == intent_id]


def rank(e: Dict[str, Any]) -> Tuple[bool, str]:
    return (not e["target"], moment(e["target"]) if e["target"] else "")


def order(found: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Earliest target completion time first; those without one after, in the order given."""
    return sorted(found, key=rank)


def sub_intents_of(tree, solution_id: str) -> list:
    """The intents that implement a solution (their ``implements`` cell names it): where its work is specified in more detail."""
    from esoi.structure.intent_registry import sub_intents
    return [i for i in tree if not i.is_top and sub_intents.solution_of(i.row.get("implements", "")) == solution_id]


def descend(config, loaded, tree, solution_id: str, today: Optional[datetime.date], depth: int = 0) -> List[Dict[str, Any]]:
    """The chain below a solution's milestone: in the intents that implement the solution, the next milestone among their solutions (earliest target time
    first; across several such intents, the one whose next comes first), then the same inside the solution that milestone belongs to, down to the lowest."""
    best: Optional[Tuple[Any, Dict[str, Any]]] = None
    for sub in sub_intents_of(tree, solution_id) if depth < 12 else []:
        mine = order([e for e in (next_of(config, loaded, s, today, False, tree) for s in intent_solutions(loaded, sub.intent_id) if "milestones" not in inherited(s)) if e])
        if mine and (best is None or rank(mine[0]) < rank(best[1])):
            best = (sub, mine[0])
    if best is None:
        return []
    return [{"intent_id": best[0].intent_id, "intent_name": best[0].row.get("name", "") or best[0].intent_id, "entry": best[1]}] + \
        descend(config, loaded, tree, best[1]["solution_id"], today, depth + 1)


def for_intent(config, loaded, intent, today: Optional[datetime.date] = None, all_solutions: bool = False, tree=None) -> Dict[str, Any]:
    from esoi.structure.intent_registry import intents
    tree = tree if tree is not None else intents.discover(config)
    outer = containing_solution(config, intent, loaded)
    containing = next_of(config, loaded, outer, today, True, tree) if outer is not None else None
    own = order([e for e in (next_of(config, loaded, s, today, False, tree) for s in intent_solutions(loaded, intent.intent_id) if "milestones" not in inherited(s)) if e])   # an inherited milestone is offered once, at the solution it comes from
    down = descend(config, loaded, tree, own[0]["solution_id"], today) if own else []
    return {"kind": "intent", "intent_id": intent.intent_id, "intent_name": intent.row.get("name", "") or intent.intent_id,
            "containing": containing, "next": own if all_solutions else own[:1], "down": down}


ENTRY_SOLUTION, WRITING_SOLUTION = "start-where-owner-is", "specification-writing"   # the solutions whose interfaces the first two acts of a person with nothing apply


def library_registry(loaded, solution_id: str):
    """The registry that holds ``solution_id``: the project's own, else the specifications of this library (the repository the installed package
    comes from, found by its ``esoi.toml``), else the project's (the solution is then not found and its words are empty)."""
    if solution_named(loaded, solution_id) is not None:
        return loaded
    try:
        from pathlib import Path
        import esoi
        from esoi.structure.intent_registry import config as config_module, registry as registry_module
        found = config_module.load(Path(esoi.__file__).resolve().parent)
        return registry_module.load(found[0] if isinstance(found, tuple) else found)
    except Exception:   # an installed package comes without its repository, and carries the specifications of its solutions as files: read from there
        return shipped_registry(solution_id) or loaded


def shipped_registry(solution_id: str):
    """The solutions the installed package carries beside its code (``solutions.csv`` in each solution's folder), as a registry of the folder that holds ``solution_id``; None when none does."""
    from pathlib import Path
    from types import SimpleNamespace
    import esoi
    from esoi.structure.intent_registry.tables import read_csv
    from esoi.structure.library_adoption import applied, inheritance
    for path in sorted(Path(esoi.__file__).resolve().parent.rglob("solutions.csv")):
        rows = read_csv(path)
        if any(r.get("solution_id") == solution_id for r in rows):
            built = read_csv(path.with_name("implementations.csv"))
            inheritance.note_approaches([*rows, *applied.package_solutions().values()], built)
            return SimpleNamespace(solutions=rows, every_solution=lambda: rows, implementations=built)
    return None


HOLDER_TEXT = " Holder: the person answers. A classifier (ESOI_CLASSIFIER), when one is set, only ranks free text into the candidates; ESOI reads none of the words."


OPENING = "What's top of mind right now?"   # asks a person who has no intent for the input ``top_of_mind`` of the entry solution


def entry_act(loaded) -> Dict[str, Any]:
    """The act of a person with no intent: carry out the entry solution. What it needs is an input, ``top_of_mind``, so the person is asked ``OPENING``: its application question
    chooses parameters and is for whoever adds it to a structure. A prompt given with nothing else is the answer; with nothing, or an I don't know, the default entry applies."""
    from esoi.structure.intent_registry.tables import calls
    loaded = library_registry(loaded, ENTRY_SOLUTION)
    row = solution_named(loaded, ENTRY_SOLUTION) or {}
    question = OPENING
    default = next((u for i in loaded.implementations if i.get("solution_id") == ENTRY_SOLUTION for u in calls(i)), "")
    name = row.get("name", "") or ENTRY_SOLUTION
    holder, perspective = (row.get("holder") or "").strip(), (row.get("perspective") or "").strip()   # the entry's own default when its specification names one; empty otherwise
    text = (f"no intent yet: apply {name} ({ENTRY_SOLUTION}). First ask: {question} As specified, a prompt given with nothing else is to be taken as the answer, "
            f"so the question is to be asked once, and only when nothing was given; an empty answer or I don't know goes straight to the default entry, Life Design, with no re-ask"
            + (f" ({default})." if default else ".") + " Specifications with no intent yet are held, not lost: `esoi intent add --unplaced --apply` writes the holding intent, and `esoi specs move ID --to INTENT` moves them out later." + HOLDER_TEXT)
    return {"kind": "entry", "applies": ENTRY_SOLUTION, "question": question, "default": default, "holding_intent": "esoi intent add --unplaced --apply",
            "holder": split_holder(holder) if holder else {"type": "", "name": ""},
            "perspective": split_perspective(perspective) if perspective else {"kind": "", "name": ""}, "text": text}


SPECIFICATION_TYPES = (("problems", "problem_id"), ("ideals", "ideal_id"), ("solutions", "solution_id"))   # the order the types are specified in


def first_missing_type(loaded, intent_id: str) -> Tuple[str, int]:
    """``(the first type with no specification of its own in the intent, how many types it already has)``; the type is empty when it has all three."""
    held = {"problems": loaded.problems, "ideals": loaded.ideals, "solutions": [*loaded.every_solution(), *getattr(loaded, "applied", [])]}      # one it applies is a solution of the intent
    have = [t for t, _ in SPECIFICATION_TYPES if any(r.get("intent_id", "") == intent_id for r in held[t])]
    return next((t for t, _ in SPECIFICATION_TYPES if t not in have), ""), len(have)


def specify_first_type_act(loaded, specification_type: str = "problems", have: int = 0, intent_id: str = "INTENT") -> Dict[str, Any]:
    """The act of an intent with a type still unspecified: apply Write specifications to the first such type (problems, then ideals, then solutions);
    ``specify-first-type`` when it has none yet, ``specify-next-type`` when it has some."""
    name = (solution_named(library_registry(loaded, WRITING_SOLUTION), WRITING_SOLUTION) or {}).get("name", "") or WRITING_SOLUTION
    first, solutions = have == 0, specification_type == "solutions"
    return {"kind": "specify-first-type" if first else "specify-next-type", "applies": WRITING_SOLUTION, "parameters": {"specification_type": specification_type},
            "holder": {"type": "", "name": ""}, **({"command": f'esoi apply --to {intent_id} "LINE" "LINE"'} if solutions else {}),
            "text": (f"the intent has no specifications yet: " if first else f"the intent has {have} of its 3 types specified: ") +
                    f"apply {name} ({WRITING_SOLUTION}) with specification_type={specification_type}. Candidate one-liners are proposed from the intent's focus, "
                    "and the owner keeps, cuts or rewords them before any field is written in full."
                    + (f" Draft them all at once: `esoi apply --to {intent_id} \"LINE\" \"LINE\"` finds, for each line, what already does it and says how to give the list back." if solutions else "")}


def choose_intent_act(loaded, candidates) -> Dict[str, Any]:
    """The act when several intents have no parent and none is named: ask which one this is about, or whether it is something new (the entry)."""
    entry = entry_act(loaded)
    listed = [{"id": i.intent_id, "name": i.row.get("name", "") or "(unnamed)"} for i in candidates]
    lines = "; ".join(f"{c['id']} ({c['name']})" for c in listed)
    text = (f"several intents have no parent, so none is picked for you. Which of these is this about, or is it something new? {lines}. Naming one "
            f"(`esoi next ID`) continues with it. Something new means answering the entry question, {entry['question']} (the entry: {ENTRY_SOLUTION})." + HOLDER_TEXT)
    return {"kind": "choose-intent", "question": "Which of these is this about, or is it something new?", "candidates": listed, "entry": ENTRY_SOLUTION,
            "entry_question": entry["question"], "holder": {"type": "", "name": ""}, "perspective": {"kind": "", "name": ""}, "text": text}


LATER = "None of these, I'll decide later"


def several_intents_act(config, loaded, several) -> Tuple[Optional[Dict[str, Any]], Any, str]:
    """``(the act, the intent, why it comes first)`` when nothing says which of several intents comes first: the act asks what the others wait on, then what gets worse if late; once a person
    answered, no act and the intent they named with their reason. With neither, equals are asked about as before, and an intent with others below it goes on."""
    from esoi.optimization.keep_metric_record import which_comes_first
    given = which_comes_first.answers(config, several)
    asked = which_comes_first.question(several, given)
    if asked is None:
        chosen, why = which_comes_first.first(several, given)
        if chosen is not None or not all(i.is_top for i in several):
            return None, chosen or several[0], why
    act = choose_intent_act(loaded, several)
    if asked:
        act.update(asked, text=f"{asked['question']} `{asked['command']}` {act['text']}")
    return act, None, ""


def place_intent_act(loaded, intent, by_id: Dict[str, Any]) -> Dict[str, Any]:
    """The act of an intent in a folder below another that is not yet connected to a solution: ask, in plain words, which of the parent's own solutions it helps carry
    out, with numbered choices read from the parent's real solutions. The command of each choice is drafted for an AI; a person only answers the number."""
    name = intent.row.get("name", "") or intent.intent_id
    pname = (by_id[intent.parent].row.get("name", "") if intent.parent in by_id else "") or intent.parent
    found = [r for r in loaded.every_solution() if r.get("intent_id", "") == intent.parent]
    choices = [{"id": r.get("solution_id", ""), "solution_id": r.get("solution_id", ""), "name": r.get("name", "") or r.get("solution_id", ""),
                "purpose": " ".join((r.get("purpose") or r.get("description") or "").split()),
                "command": f"esoi place {intent.intent_id} --solution {r.get('solution_id', '')} --apply",
                "dry_run": f"esoi place {intent.intent_id} --solution {r.get('solution_id', '')}", "preselected": len(found) == 1}
               for r in found]
    from esoi.structure.intent_registry.place_intent import owners_of
    owners = owners_of(intent)
    if owners:   # any one listed owner may confirm, and who did is recorded with --by
        for c in choices:
            c["command"] += f" --by {owners[0]}"
            c["dry_run"] += f" --by {owners[0]}"
    act: Dict[str, Any] = {"kind": "place-intent", "intent": intent.intent_id, "parent": intent.parent, "choices": choices, "owners": owners,
                           "confirm": ("any one of the owners may confirm; --by NAME records who did" if owners else "no owner is listed; --by NAME is optional"),
                           "later": {"id": "later", "label": LATER, "command": None}, "holder": {"type": "", "name": ""}}
    if not found:
        act["question"] = f"{name} isn't connected to anything yet, and {pname} has no solutions yet, so there is nothing to connect it to."
        act["next_step"] = {"say": f"Specify a solution of {pname} first", "command": f"esoi next {intent.parent}"}
        act["text"] = act["question"] + f" Next: specify one with `esoi next {intent.parent}`, then come back."
        return act
    one = len(found) == 1
    act["question"] = (f"{name} isn't connected to anything yet. {pname} has " + ("this solution" if one else "these solutions") +
                       f". {'Does' if one else 'Which one does'} {name} help " + ("carry it out?" if one else "carry out?"))
    lines = [f"- {c['id']}: {c['name']}" + (f": {c['purpose']}" if c["purpose"] else "") + (" (suggested)" if c["preselected"] else "") + f"\n     {c['command']}" for c in choices]
    act["text"] = "\n".join([act["question"], *lines, f"- later: {LATER} (it stays unconnected and tracked)"])
    return act


def review_act(config, scope: str) -> Optional[Dict[str, Any]]:
    """The act for a solution or intent whose dependency changed: what changed and why, and the command that closes the review once the owner has decided what (if anything) to change."""
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    open_ = trace.open_reviews(config, scope)
    if not open_:
        return None
    first = open_[0]
    heading = (f"{first['changed'][12:]} says ESOI was applied wrongly on {scope}: {first['why']}." if first["changed"].startswith("feedback-by-") else f"{scope} depends on {first['changed']}, which changed: {first['why'].rstrip('.')}.")
    text = (f"{heading} Look at it: `esoi specs show {scope}` and `esoi why {scope}` show what it rests on; change what no longer fits with `esoi specs set`; then close the review with "
            f"`esoi reviewed {scope} --of {first['changed']} --why \"WHAT YOU DECIDED\" --apply`." + (f" (After it: {amount(len(open_) - 1, 'more change')}.)" if len(open_) > 1 else ""))
    close = f'esoi reviewed {scope} --of {first["changed"]} --why "WHAT YOU DECIDED" --apply'
    choices = [{"id": "see-why", "label": "See what it rests on", "command": f"esoi why {scope}"},
               {"id": "correct-a-field", "label": "Change a field that no longer fits (a dry run first; add --apply)", "command": f'esoi specs write {scope} FIELD "TEXT"'},
               {"id": "roll-back", "label": "Put a field back to the text before a person's last change", "command": f'esoi rollback {scope} --field FIELD --why "WHY" --apply'},
               {"id": "close-review", "label": "Close the review once decided (nothing needs changing is a valid decision)", "command": close}]
    text += " Choices, each with its exact command: " + "; ".join(f"{c['id']}: `{c['command']}`" for c in choices) + "."
    return {"kind": "review-after-change", "scope": scope, "open": open_, "choices": choices, "command": close, "holder": {"type": "", "name": ""}, "text": text}


def unavailable_act(config, intent, tree: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """The stand-in rule: when every owner an intent lists is away, the act goes to the owner of the parent intent (if one is listed and present), else it waits until the first owner is back. An AI never answers for an owner."""
    from esoi.structure.intent_registry.lifecycle import lifecycle
    from esoi.structure.intent_registry.place_intent import owners_of
    owners = owners_of(intent)
    gone = lifecycle.away_owners(config, intent.intent_id)
    if not owners or any(o not in gone for o in owners):
        return None
    parent = tree.get(intent.parent)
    stand = [o for o in lifecycle.stand_ins(config, intent.intent_id) if o not in gone] or [o for o in (owners_of(parent) if parent else []) if o not in lifecycle.away_owners(config, parent.intent_id)] if parent or lifecycle.stand_ins(config, intent.intent_id) else []
    back = min(gone.values())
    if stand:
        text = (f"every owner of {intent.row.get('name') or intent.intent_id} is away ({', '.join(f'{o} until {d}' for o, d in sorted(gone.items()))}), so the act goes to " + (f"the stand-in recorded for it: " if lifecycle.stand_ins(config, intent.intent_id) else f"the owner of {parent.row.get('name') or parent.intent_id}: ") +
                f"{', '.join(stand)}, who is the stand-in. Offer it with `esoi next --person KEY --focus {intent.intent_id}`.")
    else:
        text = (f"every owner of {intent.row.get('name') or intent.intent_id} is away (until {back} at the earliest) and no owner of a parent intent can stand in, so the act waits: "
                f"put it off with `esoi defer ACT --person KEY --until {back} --why \"owner away\"`. Nothing is decided for an owner meanwhile.")
    return {"kind": "owner-unavailable", "intent": intent.intent_id, "away": gone, "stand_in": stand, "waits_until": None if stand else back,
            "holder": {"type": "person", "name": stand[0]} if stand else {"type": "", "name": ""}, "text": text,
            "choices": [{"id": "done", "label": "Acknowledge, and cover what can wait"}] + ([{"id": cid, "label": f"{label} (owner only, waits for {', '.join(sorted(gone)) or 'the owner'})", "owner_only": True} for cid, label in
                        (("override-selection", "Override the selection"), ("accept", "Accept where a run stands"))] if stand else [])}


def ways_differ_act(config, intent) -> Optional[Dict[str, Any]]:
    """The act when two owners of an intent chose different ways for one of its solutions with ``esoi override``: who chose what, and that they have to agree."""
    from esoi.optimization.leaderboard.selected_implementation import differing, differing_in_words
    from esoi.structure.intent_registry import rowedit
    from esoi.structure.intent_registry.lifecycle import lifecycle
    for sid, found in differing(config).items():
        at = rowedit.locate(config, sid)
        if at is None or lifecycle.holder_intent(config, at) != intent.intent_id:
            continue
        other, above = found["others"][0], lifecycle.deciders(config, intent.intent_id)[2]
        asks = f"The owners of {intent.row.get('name') or intent.intent_id} chose different ways for {at.row.get('name') or sid}: {differing_in_words(found)}. They have to agree. What do they decide?"
        change = f"esoi override {sid} --implementation {other['id']} --why TEXT --by {shlex.quote(other['by'])} --agreed-by {shlex.quote(found['holds']['by'])} --apply"
        text = (f"{asks} `esoi override {sid} --implementation {other['id']} --why TEXT --by {shlex.quote(other['by'])} --agreed-by {shlex.quote(found['holds']['by'])} --apply` is for {other['id']}, "
                f"`esoi override {sid} --implementation {found['holds']['id']} --by {shlex.quote(other['by'])} --apply` is to stay with {found['holds']['id']}."
                + (f" If they can't agree, the owner of the intent above decides, with --by: {', '.join(above)}." if above else ""))
        return {"kind": "owners-disagree", "scope": "way", "intent": intent.intent_id, "solution": sid, "answers": {o["by"]: o["id"] for o in [found["holds"], *found["others"]]},
                "decider": {"intent": intent.parent, "owners": above}, "holder": {"type": "", "name": ""}, "question": asks, "command": change, "text": text}
    return None


def owners_disagree_act(config, intent, tree: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """The act when two owners of an intent chose different ways (``ways_differ_act``) or confirmed different solutions for it: the latter goes to the owner of the parent intent, or says there is none."""
    from esoi.structure.intent_registry.place_intent import confirmations, owners_of
    answers = dict(confirmations(config, intent.intent_id))
    placed = (intent.row.get("implements") or "").strip()
    if placed and answers and placed not in answers.values():
        answers["(whoever placed it, not recorded)"] = placed   # an answer recorded with no name still counts against a different one
    from esoi.structure.intent_registry import owner_fields
    open_fields = owner_fields.pending(config, intent.intent_id)
    if len(set(answers.values())) < 2 and not open_fields:
        return ways_differ_act(config, intent)
    parent = tree.get(intent.parent)
    deciders = [o.strip() for o in ((parent.row.get("owner") if parent else "") or "").split(";") if o.strip()]
    if len(set(answers.values())) < 2 and open_fields:
        f = open_fields[0]
        who = ", ".join(f"{w}: {v}" for w, v in sorted(f["proposals"].items()))
        text = (f"{f['written_by'] or 'Someone (no name was recorded)'} wrote {f['spec']}.{f['field']} and another owner proposes a different value ({who}); it goes to the owner of {intent.parent or 'the parent intent'}: "
                f"{', '.join(deciders) if deciders else 'none is recorded, so the co-owners agree and one of them decides'}. Whoever decides runs "
                f"`esoi specs set {f['spec']} {f['field']} \"VALUE\" --by NAME --confirm`" + ("." if deciders else f", with `--agreed-by {','.join(owners_of(intent)) or 'NAME,NAME'}` once they agree."))
        return {"kind": "owners-disagree", "scope": "field", "intent": intent.intent_id, "fields": open_fields, "decider": {"intent": intent.parent, "owners": deciders},
                "holder": {"type": "", "name": ""}, "text": text}
    lines = ", ".join(f"{who}: {sol}" for who, sol in sorted(answers.items()))
    owners_here = ", ".join(o for o in owners_of(intent)) if owners_of(intent) else "NAME,NAME"
    if deciders:   # one rule, printed once: the parent intent's owner resolves a recorded disagreement
        rule = (f"The rule: the owner of the parent intent ({parent.row.get('name') or parent.intent_id}: {', '.join(deciders)}) resolves it with "
                f"`esoi place {intent.intent_id} --solution ID --replace --by {deciders[0]} --apply`; the other owner's earlier answer stays recorded.")
    else:
        rule = (f"The rule: the parent intent has no owner, so the co-owners agree and one of them runs "
                f"`esoi place {intent.intent_id} --solution ID --replace --by {owners_of(intent)[0] if owners_of(intent) else 'NAME'} --agreed-by {owners_here.replace(', ', ',')} --apply`.")
    text = (f"the owners of {intent.row.get('name') or intent.intent_id} gave different answers about the solution it helps carry out ({lines}). {rule}")
    return {"kind": "owners-disagree", "intent": intent.intent_id, "answers": answers, "decider": {"intent": intent.parent, "owners": deciders},
            "holder": {"type": "", "name": ""}, "text": text}


def existing_material(config, intent_id: str) -> List[str]:
    """What exists already for an intent (knowledge items attached to the intent before any solution exists), as the claims."""
    from esoi.optimization.keep_metric_record.which_comes_first import ASKED
    from esoi.understanding.solution_consideration import knowledge
    order = tuple(f"{words}:" for words in ASKED.values())   # the answers to which intent comes first are no material of it
    return [str(i.get("claim", "")) for i in knowledge.all_items(config) if intent_id in i.get("solution_ids", []) and not str(i.get("claim", "")).startswith(order) and not re.search(r" @ \d{4}-\d\d-\d\dT", str(i.get("claim", "")))]   # not the owners' records of placements and field proposals


ROUTES = ({"id": "new-intention", "text": "a new intention: its own top-level intent with no parent (`esoi intent add NAME --vision TEXT --apply`)"},
          {"id": "project-under-way", "text": "a project under way: the same, with what exists already kept as existing material (`esoi knowledge add --intent ID ...`)"},
          {"id": "whole-life", "text": "my whole life: Specify an integrated self (specify-integrated-self)"},
          {"id": "unmatched", "text": "anything else: one clarifying question, then an unplaced new intention"})


def prompt_act(loaded, text: str, config=None, person: str = "") -> Dict[str, Any]:
    """A free-text prompt bound to the entry question as the ``top_of_mind`` answer. Empty, "I don't know" and the like go straight to Life Design. Anything else becomes the ``interpret-request`` act: the
    candidates (the person's open acts, the intents and solutions, `esoi find`, `esoi learn`, a new intention), each with an id and its exact command, and the holder named: the classifier the caller configured
    (ESOI_CLASSIFIER, refused when paid and not approved) or the person. Nothing here reads the words, except that someone who says they don't know what they want, or that it is too much, is not asked
    to name it (``first_words``)."""
    import os
    from esoi.optimization.keep_metric_record import first_words
    entry = entry_act(loaded)
    said = " ".join((text or "").split())
    unknown = said.lower().strip(" .!?") in ("", "i don't know", "i dont know", "dont know", "don't know", "not sure", "no idea", "idk")
    base = {"applies": ENTRY_SOLUTION, "question": entry["question"], "input": {"top_of_mind": said}, "take_apart": {"open": "esoi answer --json", "command": "esoi answer --from FILE --apply"}, "perspective": {"kind": "", "name": ""}}
    if unknown:
        return {"kind": "entry-routed", "route": "life-design", **base, "holder": {"type": "", "name": ""}, "applies_next": entry["default"],
                "text": f"your answer to \"{entry['question']}\" was empty or not known, so the route is Life Design: apply Specify an integrated self ({entry['default']})." + HOLDER_TEXT}
    if (act := first_words.unnamed_act(said, base)) is not None:
        return act
    classifier = os.environ.get("ESOI_CLASSIFIER", "").strip()
    holder = {"type": "ai", "name": classifier} if classifier else {"type": "human", "name": person or "the person asking"}
    choices: List[Dict[str, Any]] = []
    if config is not None:
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions
        from esoi.structure.intent_registry.interpret_a_request import interpret
        pool = interpret.candidates(config, person) if interactions.resolved(person) else [{**c, "command": f"esoi next --focus {c['id']}"} for c in interactions.focus_candidates(config)]
        from esoi.understanding.find_applicable_solution.lexical_finder import stems
        wanted = stems(said)   # the four closest by shared words (a ranking by overlap, not a reading of the words); the person still chooses
        scored = sorted(((len(wanted & stems(f"{c['name']} {c['purpose']}")), n, c) for n, c in enumerate(pool)), key=lambda t: (-t[0], t[1]))
        denom = max(len(wanted), 1)
        leader_share = scored[0][0] / denom if scored else 0.0
        runner_share = scored[1][0] / denom if len(scored) > 1 else 0.0
        clear_top = scored[0][2]["id"] if scored and leader_share >= 0.4 and leader_share - runner_share >= 0.15 else ""   # one candidate clearly ahead by shared words: act on it
        choices += [{"id": c["id"], "name": c["name"], "purpose": c["purpose"], "command": c["command"]} for score, _, c in scored[:4] if score > 0] or \
                   [{"id": c["id"], "name": c["name"], "purpose": c["purpose"], "command": c["command"]} for c in pool[:1]]
    choices += [{"id": "find", "name": "Find a solution that does this", "purpose": "the default finder is lexical (it ranks by shared words; the hub of hubs' finding is better)", "command": f"esoi find {shlex.quote(said)}"},
                {"id": "learn", "name": "Learn what a part of ESOI is", "purpose": "the topics ESOI can explain", "command": "esoi learn"},
                {"id": "new-intention", "name": "Start a new intention", "purpose": "its own top-level intent with no parent", "command": 'esoi intent add NAME --vision "I am ..."  (add --apply to write; the vision is one line in the present tense, in your own words, starting "I am")'},
                *([{"id": "project-under-way", "name": "A project already under way", "purpose": "what exists is brought in, not retyped", "command": 'esoi intent add NAME --vision "WHAT THE PROJECT IS FOR" --apply, then esoi import NAME --from FILE --apply for each document (its material is kept as knowledge); or, for a code folder, esoi retrofit PATH --apply'}]
                  if __import__("esoi.understanding.find_applicable_solution.lexical_finder", fromlist=["stems"]).stems(said) & {"exist", "file", "project", "folder", "document", "draft", "already", "repositori", "repo", "code", "underway", "progres"} else []),
                {"id": "none", "name": "None of these", "purpose": "say it again with more words", "command": 'esoi next --prompt "YOUR WORDS, more specific"'},
                {"id": "whole-life", "name": "Design the whole life", "purpose": "one integrated-self intent with areas proposed from what the person gathered", "command": 'esoi intent design NAME --vision TEXT --areas "A;B"  (add --apply to write)'}]
    chosen, note = None, ""
    from esoi.understanding.commands import ACT_COMMANDS, route_by_act   # an act named in the words (form the metric, write the code) is a candidate with its command
    for act_name, act_solution in route_by_act(said, [])[1]:
        choices.append({"id": f"act-{act_name}", "name": f"The act `{act_name}` (carried out by {act_solution})", "purpose": "the act `esoi next` returns for it", "command": ACT_COMMANDS.get(act_name, "esoi next SOLUTION_OR_INTENT_ID")})
    from esoi.understanding.find_applicable_solution.lexical_finder import stems as word_stems
    route_words = {"whole-life": "whole life design areas integrated self everything organized balance", "new-intention": "new intention start begin create goal want", "learn": "learn explain teach what is how does",
                   "find": "find solution search existing", "project-under-way": "project under way existing folder files documents"}
    wanted_all = word_stems(said)
    ranked = sorted(((len(wanted_all & word_stems(f"{c['name']} {c['purpose']} {route_words.get(c['id'], '')}")), n, c) for n, c in enumerate(choices) if c["id"] != "none"), key=lambda t: (-t[0], t[1]))
    top_share = ranked[0][0] / max(len(wanted_all), 1) if ranked else 0.0
    next_share = ranked[1][0] / max(len(wanted_all), 1) if len(ranked) > 1 else 0.0
    clear_top = ranked[0][2]["id"] if ranked and top_share >= 0.4 and top_share - next_share >= 0.15 else ""   # one candidate clearly ahead by shared words: act on it
    if classifier:   # the caller's classifier answers among the candidates; a paid one is refused unless approved; ESOI reads none of the words
        import importlib
        from pathlib import Path
        from esoi.structure.intent_registry.interpret_a_request.interpret import load_classifier
        from esoi.optimization.when_metrics_are_run.paid_gating import declares_paid
        try:
            fn = load_classifier(classifier)
            if fn is not None and declares_paid(Path(importlib.import_module(classifier.partition(":")[0]).__file__)) and os.environ.get("ESOI_PAID_OK") != "1":
                fn, note = None, f"the classifier {classifier} is declared PAID = True, so it was not called; set ESOI_PAID_OK=1 once the spend is approved"
        except (ImportError, AttributeError) as error:
            fn, note = None, f"the classifier {classifier} cannot be loaded ({error}), so the person holds the choice"
        if fn is not None:
            answer = fn(said, choices)
            picked = answer.get("choice") if isinstance(answer, dict) else answer if isinstance(answer, str) else None   # a mapping with `choice`, or a bare candidate id
            chosen = picked if picked in {c["id"] for c in choices} else None
            note = "" if chosen else (f"the classifier answered {type(answer).__name__}, not a candidate id or a mapping with `choice`, so the person holds the choice" if picked is None and answer is not None
                                      else "the classifier named nothing that was offered, so the person holds the choice")
    lead = (f"the classifier {classifier} chose {chosen}: run its command" if chosen else f"{'the classifier ' + classifier if classifier and not note else 'the person'} holds this choice" + (f" ({note})" if note else ""))
    if clear_top and not chosen:   # the prompt points at one candidate: its act is the answer, the rest are buttons
        top = next(c for c in choices if c["id"] == clear_top)
        rest = [c for c in choices if c["id"] != clear_top]
        return {"kind": "interpret-request", "route": "act-on-the-closest", **base, "holder": holder, "choices": choices, "chosen": clear_top,
                "text": (f"your prompt is taken as the answer to \"{entry['question']}\": {said!r}. ESOI does not interpret the words; the finder only ranks by shared words, closest: {top['name']} ({top['id']}), so run: `{top['command']}`. "
                         f"{'Or: ' + '; '.join(c['id'] + ': `' + c['command'] + '`' for c in rest) + '.' if rest else ''}")}
    return {"kind": "interpret-request", "route": "choose-among-candidates", **base, "holder": holder, "choices": choices, "chosen": chosen,
            "question": "Which of these do you mean? Run the command of the one you mean.",
            "text": (f"your prompt is taken as the answer to \"{entry['question']}\": {said!r}. ESOI does not interpret the words; {lead}. The one question: Which of these do you mean? Run the command of the one you mean. Candidates (id, then the exact command):\n" +
                     "\n".join(f"- {c['id']}: {c['name']}   {c['command']}" for c in choices) +
                     "\nWhich candidate fits is chosen by the person or the classifier, never by ESOI. For the whole life (\"My whole life\") the command is `esoi intent design NAME --vision V --areas \"A;B\"` "
                     "(areas proposed from what the person gathered; `--seed` with nothing gathered; a dry run until --apply).")}


def registry_module_load(config):
    from esoi.structure.intent_registry import registry
    return registry.load(config)


def switch_choice(config, loaded, sid: str, last: Dict[str, Any], others: List[str]) -> Dict[str, Any]:
    """The choice to use another implementation: the one that does the switching (`esoi override`), naming the best other implementation that has code, or saying there is none."""
    from esoi.optimization.leaderboard.selected_implementation import code_names
    from esoi.optimization.measurement_harness.arm_loading import load_impl
    from esoi.structure.intent_registry.registry import harness_arms
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == sid), {})
    arms = harness_arms(config, row.get("metric_command", ""))
    comp = arms[0][0] if arms else ""
    from esoi.optimization.measurement_harness.component_folder import prepare_path
    prepare_path(config)   # the component's arms are importable only with the evaluation folder on the path
    runnable = []
    for name in dict.fromkeys(list(code_names(config, sid)) + [o for o in others if o]):
        if name == (last.get("implementation") or ""):
            continue
        try:
            if name in code_names(config, sid) or (comp and load_impl(name, comp, config)):
                runnable.append(name)
        except Exception:
            continue
    if not runnable:
        return {"id": "another-implementation", "label": "Use another implementation: none has code yet; write one first", "candidates": others, "command": f"esoi new implementation {sid} NAME --apply"}
    from esoi.optimization.leaderboard import ranking, results_log, stage_standings
    from esoi.optimization.promote_the_winner.interface import solution_stages
    recorded = {i: rows[-1] for i, rows in results_log.all_results(config.results_path).get(comp, {}).items()} if comp else {}
    out = stage_standings.not_adoptable(solution_stages(config, loaded, row), recorded) if recorded else {}
    runnable = [name for name in runnable if name not in out]
    if not runnable:
        return {"id": "another-implementation", "label": "Use another implementation: none may be adopted; " + "; ".join(f"{name} {why}" for name, why in out.items()), "candidates": [], "command": f"esoi new implementation {sid} NAME --apply"}
    runnable.sort(key=lambda n: -ranking.pass_rate(recorded[n]) if n in recorded else 1.0)
    best = runnable[0]
    return {"id": "another-implementation", "label": f"Switch to {best}, the leaderboard's best with code" + (f" ({ranking.result_words(recorded[best])})" if best in recorded else " (not measured yet)") + f" (this records the owner's selection; " + (f"the code then runs {best}" if best in code_names(config, sid) else f"the code runs {(code_names(config, sid) or ['nothing'])[0]} until {best} is declared with `@implementation`") + "; `esoi select` only reports)", "candidates": runnable,
            "command": f'esoi override {sid} --implementation {best} --why "{(last.get("implementation") or "the selected one")} failed" --by NAME --apply'}


def recovery_act(config, loaded, solutions: List[str], intent_id: str = "") -> Optional[Dict[str, Any]]:
    """The act after a solution run failed at runtime (the latest failure record not resolved): retry, use another implementation (the existing select and promotion decide which), or ask the owner."""
    from esoi.runtime.run_a_solution_flow import run_records
    found = [r for r in run_records.unresolved(config.root) if r["solution"] in solutions or (intent_id and r.get("where", "").startswith(f"flow {intent_id} "))]
    if not found:
        return None
    last = found[-1]
    sid = last["solution"]
    others = [i.get("implementation_id", "").split(":", 1)[-1] for i in loaded.implementations
              if i.get("solution_id") == sid and i.get("implementation_id", "").split(":", 1)[-1] != last.get("implementation")]
    choices = [{"id": "retry", "label": "Try it again (the cause may have passed)", "command": f"esoi run-flow INTENT --apply" if last.get("where", "").startswith("flow") else f"call {sid} again with the same input"},
               switch_choice(config, loaded, sid, last, others),
               {"id": "see-the-failure", "label": "See the last failure and its inputs", "command": f"esoi next {sid} --json"},
               {"id": "roll-back-the-change", "label": "If a change to its specification caused it, put the field back (a person decides)", "command": f'esoi rollback {sid} --why "WHY" --apply'},
               {"id": "ask-owner", "label": "Ask the owner", "command": f"esoi defer ACT_ID --person KEY --until YYYY-MM-DD --why \"asked the owner about {sid}\""}]
    if last.get("where", "").startswith("esoi run"):   # a run of the measured component failed: no flow is rerun; the code is fixed, the change rolled back, or another implementation selected
        comp = last["where"].split()[-1]
        choices[0] = {"id": "fix-the-code", "label": "Fix the code of the implementation that failed, then rerun only the failed cases", "command": f"esoi run {comp} --impl {last.get('implementation') or 'NAME'} --failed"}
    elif not last.get("where", "").startswith("flow"):
        choices[0]["command"] = f"esoi run COMPONENT --impl {last.get('implementation') or 'NAME'}   (or call {sid} again through `esoi.run` with the same input)"
    if last.get("where", "").startswith("flow "):
        choices[0]["command"] = f"esoi run-flow {last['where'].split()[1]} --apply"
    text = (f"{sid}{' (' + last['implementation'] + ')' if last.get('implementation') else ''} failed on {last['when']} ({last['error'].splitlines()[0]}; inputs {last['inputs_hash']}). Choose: " +
            "; ".join(f"{c['id']}: {c['label']}" + (f" (`{c['command']}`)" if c["command"] else "") for c in choices) +
            ". `esoi select` shows which implementation runs now and why; `esoi select --promote` switches to a rival that is ahead and may be adopted, and decides nothing else.")
    return {"kind": "recover", "solution": sid, "failure": last, "choices": choices, "holder": {"type": "", "name": ""}, "text": text}


def flow_outcome_act(config, intent_id: str) -> Optional[Dict[str, Any]]:
    """The act after a flow run that stopped for its budget or at a loop limit: resume it, lower its scope, or ask the owner."""
    from esoi.runtime.run_a_solution_flow import run_records
    record = run_records.flow_record(intent_id, config.root)
    outcome = record.get("outcome")
    if outcome == "waiting-for-person":
        pause = record.get("pause") or {}
        choices = [{"id": c["id"], "label": c["label"], "command": f"esoi run-flow {intent_id} --answer {pause.get('step')}={c['id']} --apply"} for c in pause.get("choices", [])] or \
                  [{"id": "TEXT", "label": "your answer in words", "command": f"esoi run-flow {intent_id} --answer {pause.get('step')}=TEXT --apply"}]
        return {"kind": "waiting-for-person", "intent": intent_id, "step": pause.get("step"), "question": pause.get("question"), "shown": pause.get("shown"), "choices": choices,
                "holder": {"type": "human", "name": "the person who owns the intent"},
                "text": f"the flow of {intent_id} is waiting for a person at step {pause.get('step')}: {pause.get('question')}. " + (f"Shown: {json.dumps(pause.get('shown'), ensure_ascii=False)[:500]}. " if pause.get("shown") is not None else "") +
                        "Answer with: " + "; ".join(f"{c['id']}: `{c['command']}`" for c in choices) + ". The run resumes at that step and keeps every earlier output."}
    if outcome not in ("budget-out", "limit-reached", "budget-unmeasurable", "paid-refused"):   # an accepted run is closed
        return None
    spent = ", ".join(f"{k} {v:g}" for k, v in record.get("spent", {}).items() if v) or "nothing"
    done, left = record.get("done", []), record.get("remaining", [])
    if outcome in ("budget-unmeasurable", "paid-refused"):
        what = ("a result reported no usage while a tokens or cost cap is set, so the cap cannot be kept" if outcome == "budget-unmeasurable" else "a call to a paid solution was refused without --paid-ok")
        text = (f"the flow of {intent_id} stopped: {what} ({record.get('why')}). Done: {', '.join(done) or 'nothing'}; remaining: {', '.join(left) or 'nothing'}. "
                + ("Give the step an `estimate` and a solution that reports its usage, or drop the cap." if outcome == "budget-unmeasurable" else
                   f"If the spend is approved, run `esoi run-flow {intent_id} --apply --paid-ok`; otherwise lower the scope or ask the owner."))
        choices = [{"id": "approve-spend" if outcome == "paid-refused" else "fix-cap", "label": "Approve the spend" if outcome == "paid-refused" else "Fix the cap", "command": f"esoi run-flow {intent_id} --apply --paid-ok" if outcome == "paid-refused" else None},
                   {"id": "ask-owner", "label": "Ask the owner", "command": f"esoi defer ACT_ID --person KEY --until YYYY-MM-DD --why \"asked the owner about {intent_id}\""}]
    elif outcome == "budget-out":
        resume_cap = int(record.get("spent", {}).get("calls", 0) or 0) + max(len(left), 1)   # a number that finishes the remaining calls: what was spent plus what is left
        text = (f"the flow of {intent_id} stopped: budget out ({record.get('why')}). Done: {', '.join(done) or 'nothing'}; remaining: {', '.join(left) or 'nothing'}; spent: {spent}. "
                f"Choose: raise the cap and resume (`esoi run-flow {intent_id} --apply --budget calls={resume_cap}`: it continues at the first call whose input changed, the calls done are not repeated), "
                f"or lower the scope (edit the steps of the flow, or run less), or ask the owner.")
        choices = [{"id": "resume", "label": "Raise the cap and resume", "command": f"esoi run-flow {intent_id} --apply --budget calls={resume_cap}"},
                   {"id": "lower-scope", "label": "Lower the scope", "command": f"esoi run-flow {intent_id}"}, {"id": "ask-owner", "label": "Ask the owner", "command": f"esoi next {intent_id}"}]
    else:
        loop = next((lp for lp in record.get("loops", []) if lp.get("stopped") == "limit-reached"), {})
        text = (f"the flow of {intent_id} stopped at a loop limit: `{loop.get('stopping_rule')}` was not met after {amount(loop.get('iterations'), 'iteration')}. The owner decides: accept where it stands, "
                f"raise the maximum in the flow, or change the rule. Done: {', '.join(done) or 'nothing'}. To accept where it stands: `esoi accept {intent_id} --why TEXT --by NAME --apply`.")
        step = (record.get("pause") or {}).get("step") or loop.get("step") or "STEP"
        choices = [{"id": "continue", "label": "Go on, up to twice the limit", "command": f"esoi run-flow {intent_id} --answer {step}=continue --apply"},
                   {"id": "stop", "label": "Accept where it stands and go on past the loop", "command": f"esoi run-flow {intent_id} --answer {step}=stop --apply"},
                   {"id": "accept", "label": "Accept the whole run where it stands (records who and why)", "command": f"esoi accept {intent_id} --why TEXT --by NAME --apply"}]
    return {"kind": {"budget-out": "resume-or-lower-scope", "limit-reached": "limit-reached"}.get(outcome, outcome), "intent": intent_id, "record": {k: record.get(k) for k in ("outcome", "why", "done", "remaining", "spent", "caps")},
            "choices": choices, "holder": {"type": "", "name": ""}, "text": text}


def has_specifications(loaded, intent_id: str) -> bool:
    """Whether the intent has any problem, ideal or solution of its own."""
    return any(r.get("intent_id", "") == intent_id for table in (loaded.problems, loaded.ideals, loaded.solutions) for r in table)


def resolve(config, argument: str) -> Tuple[str, Any, Any]:
    """``(kind, subject, registry)`` for the argument: ``solution``, ``intent``, ``milestone`` (subject ``(solution row, key)``), or ``("error", message, loaded)``."""
    from esoi.structure.intent_registry import intents, registry as registry_module
    loaded = registry_module.load(config)
    found = intents.discover(config)
    if argument and "#" in argument:
        sid, key = milestones.split_id(argument)
        row = solution_named(loaded, sid) if sid else None
        return ("milestone", (row, key), loaded) if row is not None else ("error", f"no solution {sid!r} for milestone id {argument!r}", loaded)
    if not argument and solution_named(loaded, "apply-framework") is not None:   # an ESOI project (this one): the default subject is the solution that applies the framework
        return "solution", solution_named(loaded, "apply-framework"), loaded
    if not argument:
        from esoi.understanding.solution_consideration.knowledge import archived_ids
        retired = archived_ids(config)
        from esoi.optimization.keep_metric_record import which_comes_first
        several = which_comes_first.candidates(config, loaded, found, retired)
        if len(several) > 1:   # several intents that nothing connects: none is picked for the person
            return "choose", several, loaded
        top = next((i for i in found if i.is_top and i.intent_id), None) or next((i for i in found if i.intent_id), None)   # an empty top intent leaves its children as the intents there are
        return ("intent", top, loaded) if top else ("entry", None, loaded)
    metric = next((m for m in loaded.metrics if m.get("metric_id") == argument), None)
    if metric is not None:   # a metric id is answered through the solution it measures
        measured = [t.strip() for t in (metric.get("solution_ids") or "").split(";") if t.strip()]
        if measured and solution_named(loaded, measured[0]) is not None:
            return "solution", solution_named(loaded, measured[0]), loaded
    from esoi.understanding.solution_consideration.knowledge import archived_ids
    gone = archived_ids(config).get(argument)
    if gone:   # a retired specification no longer steers: `next` says so and points at what replaced it
        return "error", f"{argument} was retired ({gone}); `esoi specs show {argument}` shows it, and `esoi find \"WHAT YOU WANT\"` finds what to use instead", loaded
    row = solution_named(loaded, argument)
    if row is not None:
        return "solution", row, loaded
    intent = next((i for i in found if i.intent_id == argument), None)
    if intent:
        return "intent", intent, loaded
    from esoi.structure.intent_registry import rowedit
    held = rowedit.locate(config, argument)
    if held is not None:   # a specification of another kind: say what to run instead
        owner = next((i.intent_id for i in found if i.folder == held.folder), "")
        return "error", (f"{argument!r} is {'an' if held.kind[0] in 'aeiou' else 'a'} {held.kind}, and `esoi next` takes a solution, an intent or a milestone id. " +
                         (f"Run `esoi next {owner}` for the intent that holds it (it names the first open step of its specifications), or " if owner else "Run ") +
                         f"`esoi specs show {argument}` to read it"), loaded
    return ("error", f"{argument!r} is not a solution id, an intent id or a milestone id (<solution id>#<key>)", loaded)


def milestone_result(config, loaded, subject, today) -> Dict[str, Any]:
    from esoi.structure.intent_registry import intents
    row, key = subject
    found, _, structured = milestones.of_row(row)
    position = next((i for i, m in enumerate(found, 1) if m.key == key), 0)
    if not structured or not position:
        return {"kind": "milestone", "error": f"{row.get('solution_id')} has no milestone with key {key!r}" + ("" if structured else " (its milestones are still prose)")}
    tree = intents.discover(config)
    return {"kind": "milestone", "milestone": entry(config, loaded, row, found[position - 1], position, len(found), today, tree)}


# ---- text rendering -----------------------------------------------------------------------------------------------------------------------------------

def put(pad: str, label: str, value: str) -> str:
    return f"{pad}{(label + ':').ljust(FIELD_WIDTH)}{value}"


def metric_text(loaded, e: Dict[str, Any]) -> str:
    """The ``Measured by`` value: each named metric's name, with its tier or value."""
    if not e["metrics"]:
        row = next((r for r in loaded.every_solution() if r.get("solution_id") == e.get("solution_id")), {})   # the milestone names no metric: the solution's own metric measures it, and the leaderboard has the results
        linked = [m for m in [(row.get("authoritative_metric_id") or "").strip()] + [t.strip() for t in (row.get("metric_ids") or "").split(";")] if m]
        by_name = {m.get("metric_id", ""): m for m in loaded.metrics}
        if linked and linked[0] in by_name:
            return f"none named on this milestone; the solution's metric {by_name[linked[0]].get('name') or linked[0]} ({linked[0]}), results in `esoi leaderboard`"
        return "none yet"
    from esoi.optimization.leaderboard import tiers
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    parts = []
    for m in e["metrics"]:
        name = by_id.get(m["metric_id"], {}).get("name", "") or m["metric_id"]
        if m["tier"]:
            parts.append(f"{name}, tier {tiers.label(tiers.number(m['tier']))}")
        elif m["value"]:
            parts.append(f"{name}, value {m['value']}")
        else:
            parts.append(name)
    return "; ".join(parts)


def reference_text(e: Dict[str, Any]) -> str:
    """The ``Reference`` value: the milestone's id, with what it is made of, since a bare id says nothing on its own."""
    if not e["id"]:
        return f"{e['solution_id']} (its milestones are prose: `esoi milestones migrate --apply` gives each an id like {e['solution_id']}#KEY)"
    return f"{e['id']} (<solution ID>#<milestone key>)"

def heading_of(e: Dict[str, Any], prefix: str = "Next milestone") -> str:
    return f'{prefix} ({e["position"]} of {e["total"]}) of solution "{e["solution_name"] or e["solution_id"]}" ({e["solution_id"]})'


def artifact_lines(cell: str) -> List[str]:
    """The ``latest_artifacts`` cell's entries as written (``esoi.structure.intent_registry.artifacts``), in order."""
    from esoi.structure.intent_registry import artifacts
    return [a.text for a in artifacts.parse(cell)]


def block(loaded, e: Dict[str, Any], heading: str, depth: int = 0) -> List[str]:
    """One labelled block: the intent and solution it belongs to, the milestone in full, what measures it, the work last logged toward it (when
    there is any), and the next measurement."""
    pad = "    " * depth
    fpad = pad + "  "
    out = [f"{pad}Intent: {e.get('intent_name') or '(its intent)'}", "", f"{pad}{heading}",
           put(fpad, "Milestone", e["sentence"] or "(no words yet)"),
           put(fpad, "Measured by", metric_text(loaded, e)),
           put(fpad, "Target time", e["target"] or "None set")]
    if e.get("operator"):
        out.append(put(fpad, "Normally done by", f"{e['operator']} (what to know first: `{e['operator_briefing']}`)"))
    if e.get("latest_work"):
        out.append(put(fpad, "Latest work", e["latest_work"]))
    entries = artifact_lines(e.get("latest_artifacts", ""))
    if entries:
        out.append(put(fpad, "Latest artifacts", entries[0]))
        out += [f"{fpad}{' ' * FIELD_WIDTH}{a}" for a in entries[1:]]
    if e.get("latest_work") or entries:
        out.append(put(fpad, "Updated", ", ".join(x for x in (e.get("latest_by", ""), e.get("latest_at", "")) if x)))
    out += [put(fpad, "Next measurement", e["act"]["text"]), put(fpad, "Reference", reference_text(e))]
    return out


def chain_lines(loaded, levels: List[Dict[str, Any]], depth: int) -> List[str]:
    out: List[str] = []
    for level in levels:
        out.append("")
        out += block(loaded, level["entry"], heading_of(level["entry"]), depth)
    return out


def unplaced_line(result: Dict[str, Any]) -> List[str]:
    found = result.get("unplaced") or []
    return ["", "Not connected to a solution yet: " + "; ".join(f"{u['intent_id']} ({u['name']})" for u in found) + ". `esoi next ID` asks where each belongs."] if found else []


def render(loaded, result: Dict[str, Any]) -> List[str]:
    """The text lines of a result."""
    from esoi.structure.library_adoption import options
    if result.get("subject"):   # the top-level kind names the first act; what was asked about is `subject`
        result = dict(result, kind=result["subject"])
    if result["kind"] == "milestone":
        return [result["error"]] if "error" in result else block(loaded, result["milestone"], heading_of(result["milestone"], "Milestone"))
    if result["kind"] in ("entry", "choose-intent", "entry-routed"):
        return [sentence(result["act"]["text"])]
    if result["kind"] == "solution":
        if result.get("act") and (not result.get("milestone") or result["act"]["kind"] in ("form-metric", "recover", "advance-solution", "review-after-change", "write-code", "owner-unavailable", "specify-metric-field", "harm-in-use")):
            return [sentence(result["act"]["text"])]
        if not result.get("milestone"):
            return [f"{result['solution_id']}: no milestone left to work on (every one is met or archived, or none is written)"]
        out = block(loaded, result["milestone"], heading_of(result["milestone"]))
        out += chain_lines(loaded, result.get("down", []), 1)
        return out
    out: List[str] = []
    if result["containing"]:
        out += block(loaded, result["containing"], heading_of(result["containing"], "Informs priorities: next milestone"))
        out.append("")
    elif result.get("has_container"):
        out += ["(the containing solution has no milestone left to inform priorities)", ""]
    if result.get("act") and result["act"]["kind"] in (*options.STEP_OF, "harm-in-use", "reevaluate-experiment", "place-intent", "owners-disagree", "specify-field", "specify-loop-complete", "recover", "resume-or-lower-scope", "limit-reached", "budget-unmeasurable", "paid-refused", "owner-unavailable", "advance-solution", "review-after-change", "write-code"):
        return out + [f"Intent: {result['intent_name']}", "", sentence(result["act"]["text"])]
    if result.get("act"):
        return out + [f"Intent: {result['intent_name']}", "", f"Next act: {result['act']['text']}"] + unplaced_line(result)
    if not result["next"]:
        out.append("(none of this intent's solutions has a milestone left to work on)")
        return out + unplaced_line(result)
    for i, e in enumerate(result["next"]):
        out += block(loaded, e, heading_of(e, "Next milestone" if i == 0 else "Then milestone"))
        out.append("")
    out += chain_lines(loaded, result.get("down", []), 1)
    return (out[:-1] if out and out[-1] == "" else out) + unplaced_line(result)


OWNER_ONLY = {"another-implementation", "accept", "ask-owner", "continue", "stop", "accept-risk", "override"}   # choices that are the owner's to make, whoever is answering the act


def mark_owner_only(act: Optional[Dict[str, Any]], owners: Optional[List[str]] = None, viewer: str = "") -> None:
    """Say, on each choice only the owner makes, `owner only` (a stand-in's reply to it is refused); the act's text says it too."""
    for c in (act or {}).get("choices", []):
        if isinstance(c, dict) and c.get("id") in OWNER_ONLY and not c.get("owner_only"):
            c["owner_only"] = True
            if isinstance(c.get("label"), str):
                before = f"{c['id']}: {c['label']}"
                c["label"] += f" (owner only, waits for {', '.join(owners)})" if owners and viewer and viewer not in owners else " (owner only)"
                if isinstance(act.get("text"), str):
                    act["text"] = act["text"].replace(before, f"{c['id']}: {c['label']}", 1)


ALSO_RANK = ("silent-fallbacks", "recover-first", "waiting", "decide", "override-selection", "owner-conflict", "field-conflict", "recheck-dependents", "re-apply-keeping-owner-text", "results", "label-cases", "command",
             "run-flow", "flow-new", "import-material")   # the ones about this solution or its open decisions first, the general ways in last
ALSO_SHOWN = 4


def capped(items: List[Dict[str, str]], ident: str, show_all: bool) -> List[Dict[str, str]]:
    """At most four "Also" lines, ranked (the acts of this solution first); the rest are said once and shown with `--all`."""
    rank = lambda i: (ALSO_RANK.index(i["id"]) if i["id"] in ALSO_RANK else (len(ALSO_RANK) if not i["id"].startswith("fix-") else len(ALSO_RANK) + 1))
    fixes = [i for i in items if i["id"].startswith("fix-")]   # a finding with its fix is an act, one per rule: never hidden
    ordered = sorted([i for i in items if not i["id"].startswith("fix-")], key=rank)
    if show_all or len(ordered) <= ALSO_SHOWN:
        return ordered + fixes
    return ordered[:ALSO_SHOWN] + [{"id": "more", "text": f"{len(ordered) - ALSO_SHOWN} more lines about {ident}: `esoi next {ident} --all` shows them", "command": ""}] + fixes


def also_for(config, loaded, ident: str, row: Optional[Dict[str, str]], person: str = "") -> List[Dict[str, str]]:
    """The "Also" lines for a subject, each with an id and its exact command, no two with the same command."""
    seen: set = set()
    out: List[Dict[str, str]] = []
    for item in also_lines(config, loaded, ident, row, person):
        key = item.get("command") or item["text"]
        if key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def also_lines(config, loaded, ident: str, row: Optional[Dict[str, str]], person: str = "") -> List[Dict[str, str]]:
    """What else can be done about this solution or intent, each with an id and its exact command: the recorded results, the owner's override of the selection, labelling the cases of its metric, and the
    re-check of what depends on it after a change."""
    from pathlib import Path
    out: List[Dict[str, str]] = []
    if row is not None:
        from esoi.optimization.leaderboard import cascade_report, results_log
        from esoi.structure.intent_registry import intents
        from esoi.structure.intent_registry.place_intent import owners_of
        by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
        metric = by_id.get((row.get("authoritative_metric_id") or "").strip()) or next((by_id[m] for m in (row.get("metric_ids") or "").split(";") if m in by_id), None)
        component = arm = ""
        if metric is not None:
            try:
                component, arm = cascade_report.metric_arm(config, loaded, metric, [ident])
            except Exception:
                component = arm = ""
        from esoi.optimization.leaderboard.selected_implementation import selected_implementation as one_answer
        now = one_answer(config, ident, loaded) or {}
        measured_as = next((i for i in (now.get("id", ""), now.get("arm", "")) if i and i in results_log.all_results(config.results_path).get(component, {})), "")   # the selected one's own results, else those of the arm that measures it
        if component:
            latest = {i: rows[-1] for i, rows in results_log.all_results(config.results_path).get(component, {}).items()}
            if latest:
                out.append({"id": "results", "text": f"recorded results of {component}: " + ", ".join(f"{i} {r.get('passed')}/{r.get('cases')}" + (" (selected)" if i == measured_as else "") for i, r in sorted(latest.items())) + ";", "command": f"esoi leaderboard"})
        listed = [t for t in (row.get("implementations") or "").split(";") if t.strip()]
        owner = next((i for i in intents.discover(config) if i.intent_id == row.get("intent_id")), None)
        owners = owners_of(owner) if owner else []
        from esoi.optimization.leaderboard import selection_line
        from esoi.optimization.leaderboard.selected_implementation import describe, if_the_count_is_wrong, selected_implementation
        from esoi.runtime.run_a_solution_flow import run_records
        official = selected_implementation(config, ident, loaded)   # the one answer: nothing below names a selection of its own
        failing = [f for f in run_records.unresolved(config.root) if f["solution"] == ident]
        if failing:   # a run just failed: recover first, and no advice to change the selection until it is understood
            out.append({"id": "recover-first", "text": f"{describe(official, ident) if official else ident}. The last run of {ident} failed ({failing[-1]['error'].splitlines()[0][:90]}); recover first, before any change of the selection: `esoi next {ident}` shows retry, see the failure and roll back"})
        if official and component and not failing:   # the selected implementation's own latest run failed cases: look at those first
            mine = (results_log.all_results(config.results_path).get(component, {}).get(measured_as) or [None])[-1]
            if mine and int(mine.get("passed") or 0) < int(mine.get("cases") or 0):
                failing = [{"error": f"{official['id']} passed {mine.get('passed')} of {mine.get('cases')} cases"}]
                out.append({"id": "recover-first", "text": f"{describe(official, ident)}. Its latest run failed cases ({mine.get('passed')}/{mine.get('cases')}); look at those before changing the selection: `esoi run {component} --impl {measured_as} --failed`"})
        if official and len(listed) >= 2:   # printed after the recover block, not hidden by it (only an away owner drops them)
            others = [n for n in [t.split("/")[-1].split(":")[-1].rsplit(".", 1)[0] for t in listed] if n != official["id"]]
            if official["source"] == "override":
                out.append({"id": "override-selection", "text": " ".join(filter(None, [describe(official, ident) + ".", if_the_count_is_wrong(loaded, ident)])) + " The owner can choose another, with why recorded (a dry run first):", "command": f"esoi override {ident} --implementation {others[0] if others else 'NAME'} --why TEXT --apply"})
            else:
                asked = selection_line.proposals(config, loaded, ident).get(ident)   # the one answer, as `esoi select --promote` gives it
                wanted = selection_line.preference(asked) if asked else ""
                default = wanted or ("it is the metric's leader" if official["leads"] else f"{official['prefers']} is ahead in the results, and `esoi select --promote` says whether that is enough to switch" if official["prefers"] else "nothing is measured yet: measure first")
                measure = f"`esoi run {component or 'COMPONENT'} --impl {others[0] if others else 'NAME'} --record`"
                metric_name = (row.get("authoritative_metric_id") or (row.get("metric_ids") or "").split(";")[0] or "none yet").strip()
                out.append({"id": "decide", "text": f"(solution: override-a-selection; metric: {metric_name}) {describe(official, ident)}. Recommended default: {default if wanted and (asked.failing or asked.status in ('promote', 'propose')) else f'keep it ({default})'}. Or choose another with the reason recorded, or measure one more ({measure}):", "command": f"esoi override {ident} --implementation {others[0] if others else 'NAME'} --why TEXT --apply"})
        if component and (config.evaluation / component).is_dir():
            from esoi.optimization.measurement_harness import case_corrections
            has_cases = (config.evaluation / component / "cases.json").is_file() or (config.evaluation / component / "cases.csv").is_file()
            if has_cases and not case_corrections.read(config.evaluation / component):
                out.append({"id": "label-cases", "text": f"no person has looked at the labels of the cases of {component}:", "command": f"esoi labels {component}"})
    if row is not None:   # the commands this solution's implementations and usage name: the way to carry it out, found from `next` too
        import re as _re
        texts = [row.get("usage_notes", ""), row.get("description", "")] + [i.get("description", "") + " " + i.get("name", "") for i in loaded.implementations if i.get("solution_id") == ident]
        commands = list(dict.fromkeys(m for t in texts for m in _re.findall(r"`(esoi [^`]{3,80})`", t or "")))[:3]
        if commands:
            out.append({"id": "command", "text": f"{ident} is carried out with: " + "; ".join(f"`{c}`" for c in commands) + " (`esoi spec show " + ident + " --tier 2` has the rest):", "command": commands[0]})
    from esoi.runtime.run_a_solution_flow import run_records as _fallbacks
    taken = _fallbacks.fallback_count(config.root)
    if row is not None and taken:   # the declared implementation ran in place of the selected one: counted, target 0
        out.append({"id": "silent-fallbacks", "text": f"Silent fallbacks: {taken} (target 0): the declared implementation ran in place of a selected one without code {amount(taken, 'time')}, each logged in .esoi_cache/fallbacks.json; write the code (`esoi new implementation SOLUTION NAME --apply`) so none is needed:", "command": ""})
    if row is not None and (row.get("human_written_fields") or "").strip():   # a person wrote some of its fields: an AI that writes again keeps them
        mine = row["human_written_fields"].split(";")[0]
        out.append({"id": "re-apply-keeping-owner-text", "text": f"{ident}.{mine} holds the owner's own words; an AI that writes the specification again keeps them (`esoi specs write` refuses to overwrite a field a person wrote), so re-apply with:", "command": f'esoi specs write {ident} FIELD "TEXT" --mode upsert --by ai --apply'})
    from esoi.structure.intent_registry import intents as intents_module
    scope = (row or {}).get("intent_id") or ident
    held = next((i for i in intents_module.discover(config) if i.intent_id == scope), None)
    if held is not None:   # what else can be done for this intent, whatever solution is in view: each with its exact command
        out.append({"id": "import-material", "text": f"existing documents or a project already built belong in {scope} as knowledge, not retyped: `esoi import {scope} --from FILE --apply` for a document (`--items --marker TEXT` for a list), `esoi retrofit PATH --apply` for a folder:", "command": f"esoi import {scope} --from FILE"})
        from esoi.structure.intent_registry.place_intent import confirmations, owners_of
        family = [i for i in intents_module.discover(config) if i.intent_id and (i.intent_id == scope or i.parent == scope)]
        tree_all = {i.intent_id: i for i in intents_module.discover(config) if i.intent_id}
        acts_here = {i.intent_id: owners_disagree_act(config, i, tree_all) for i in family}
        placement = [k for k, a in acts_here.items() if a and not a.get("scope")]   # a line only for what actually disagrees, in the words of one rule
        fields = [k for k, a in acts_here.items() if a and a.get("scope") == "field"]
        rule = "the owner of the parent intent resolves it (with no parent owner the co-owners agree and one of them decides)"
        if ways := [a for a in acts_here.values() if a and a.get("scope") == "way"]:
            out.append({"id": "way-conflict", "text": ways[0]["text"], "command": f"esoi next {ways[0]['intent']}"})
        if placement:
            out.append({"id": "owner-conflict", "text": f"the owners of {', '.join(placement)} answered a placement differently: `esoi next {placement[0]}` returns it; {rule} with `esoi place INTENT --solution ID --replace --by NAME --apply`; `esoi place INTENT --show` lists each owner's answer:", "command": f"esoi place {placement[0]} --show"})
        if fields:
            out.append({"id": "field-conflict", "text": f"the owners of {', '.join(fields)} answered a field differently: `esoi next {fields[0]}` returns it; {rule} with `esoi specs set ID FIELD TEXT --by NAME --confirm`; `esoi disagree ID` lists each answer:", "command": f"esoi next {fields[0]}"})
        from esoi.runtime.run_a_solution_flow.flow_text import all_steps, flow_file, flow_of
        written = flow_file(held.folder)
        if written is None:
            out.append({"id": "flow-new", "text": f"steps with conditions and loops, pauses for a person and a model's judgments, are a flow: `esoi flow new {scope}` writes a starter function in flow.py (`--template loop` one with a conditional loop, `--template converge` the converge flow), `esoi learn flows` explains how one is written, `esoi run-flow {scope}` runs it:", "command": f"esoi flow new {scope}"})
        else:
            flow = flow_of(config, scope)[0] or {}   # N: the flow's own calls cap, else the number of steps that make a call
            calls_n = int((flow.get("budget") or {}).get("calls") or sum("call" in st or "ask_model" in st for st in all_steps(flow.get("steps", []))) or 1)
            out.append({"id": "run-flow", "text": f"{scope} has a flow ({written.name}); a run stops at its budget, and `--budget` replaces the flow's own cap for one run, and `--simulate-calls` shows where a cap would stop it with no model arm set:", "command": f"esoi run-flow {scope} --apply --budget calls={calls_n}"})
    from esoi.structure.intent_registry import corrections
    from esoi.structure.intent_registry.review_the_impact_of_a_change import trace
    watched = [ident] + [t for col in ("problem_ids", "ideal_ids") for t in ((row or {}).get(col) or "").split(";") if t.strip()]
    from esoi.understanding.solution_consideration import knowledge as knowledge_module
    reviewed_ids = {knowledge_module.event_of(i)[1].partition(": ")[0] for i in knowledge_module.all_items(config) if knowledge_module.event_of(i)[0] in ("review", "reviewed")}   # `esoi affects ID --apply` already looked at it
    changed = [w for w in watched if w not in reviewed_ids and any(r.get("spec_id") == w and not r.get("field", "").startswith("(") for r in corrections.read(config))]
    if changed:
        found, _ = trace.dependents(config, changed[0])
        if found:
            out.append({"id": "recheck-dependents", "text": f"{changed[0]} was changed by a person. {amount(len(found), 'specification')} to review, because of it (`esoi affects {changed[0]}` lists them), and rerun what is derived from it (`esoi run --stale --plan` lists the recorded results that no longer describe the code):", "command": f"esoi affects {changed[0]} --why TEXT --apply"})
    if held is not None:   # an owner who is away decides nothing meanwhile: the acts that need that decision wait, said once
        from esoi.structure.intent_registry.lifecycle import lifecycle as lifecycle_module
        from esoi.structure.intent_registry.place_intent import owners_of as owners_listed
        gone = lifecycle_module.away_owners(config, held.intent_id)
        if owners_listed(held) and all(o in gone for o in owners_listed(held)):
            waiting = [i for i in out if i["id"] in ("decide", "override-selection", "owner-conflict", "recover-first")]
            if waiting:
                stand = lifecycle_module.stand_ins(config, held.intent_id)
                out = [i for i in out if i not in waiting] + [{"id": "waiting", "text": f"waiting for {'the stand-in ' + ', '.join(stand) if stand else 'the owner'}: every owner of {held.intent_id} is away ({', '.join(f'{o} until {d}' for o, d in sorted(gone.items()))}), so the decision to {', '.join(i['id'] for i in waiting)} waits; `esoi next {held.intent_id}` says who covers.", "command": f"esoi next {held.intent_id}"}]
    return out


def act_of(result: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """The act a result carries, wherever it sits."""
    if result.get("act"):
        return result["act"]
    milestone = result.get("milestone") or ((result.get("next") or [None])[0])
    return milestone.get("act") if isinstance(milestone, dict) else None


NOBODY_NAMED = "anonymous"   # whose record keeps the words when no --person is given; no caller can use it as a key


def intents_there(config) -> List[str]:
    from esoi.structure.intent_registry import intents
    return sorted(i.intent_id for i in intents.discover(config) if i.intent_id)


def keep_said(config, person: str, prompt: str) -> str:
    """Save an answer to the first question at once, and say where, or say that it isn't saved."""
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    said = " ".join(prompt.split())
    if not said:
        return ""
    key = person if interactions.resolved(person) else NOBODY_NAMED
    try:
        store = interactions.store_for(config)
        record = store.load(key)
        record["said"] = {"text": said, "when": interactions.now(), "intents": intents_there(config)}
        record["revision"] += 1
        store.save(key, record)
        return "Your words are saved" + (f" in {(store.folder / f'{key}.json').relative_to(config.root).as_posix()}." if isinstance(store, interactions.FileStore) else ".")
    except (OSError, ValueError) as error:
        return f"Your words are not saved ({error}), so keep them yourself."


def said_and_open(config, person: str) -> str:
    """What was answered to the first question and led to no intent yet; blank once an intent was added since."""
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    try:
        said = interactions.store_for(config).load(person if interactions.resolved(person) else NOBODY_NAMED).get("said") or {}
    except (OSError, ValueError):
        return ""
    return said.get("text", "") if said and set(intents_there(config)) <= set(said.get("intents", [])) else ""


def next_priority(config, argument: str = "") -> Dict[str, Any]:
    """The answer of ``esoi next`` as data, for a caller in code: the next unmet milestone and the act toward it. Nothing is recorded for anyone."""
    out: List[str] = []
    run_cli(config, argument, True, say=out.append, keep=False, brief=True)   # the step itself: what else could be done is `esoi next --all`
    try:
        return json.loads(out[-1]) if out else {}
    except ValueError:
        return {"error": out[-1]}


def run_cli(config, argument: str = "", as_json: bool = False, all_solutions: bool = False, today: Optional[datetime.date] = None, say=print,
            prompt: Optional[str] = None, person: str = "", focus: str = "", brief: bool = False, rules: bool = False, keep: bool = True, show: Optional[Callable[..., None]] = None) -> int:
    """Print the full answer, or with ``brief`` only its one step in plain words (``next_step``). In a project without code the full answer is in plain words too, unless ``rules`` asks for the rest.
    With ``show`` the one step is handed over instead of printed: the full answer, what it is about, and whether an intent exists."""
    from esoi.structure.intent_registry import lost_files
    from esoi.optimization.keep_metric_record import next_step, specify_acts
    from esoi.structure.library_adoption import carry_out, options, screen
    if brief and (gone := lost_files.lost(config)):   # nothing else can be judged while a file is missing
        say(f"{gone[0].path} is {'missing' if gone[0].missing else 'empty'}, and other files still refer to what it held. Bring it back first.")
        say(f"  git restore {gone[0].path}")
        say("Without version control: put back your last copy of the file. If there is none, `esoi specs sync --start-over` writes what the code still knows.")
        return 0
    first_entry = False
    if focus and not argument:   # a focus scopes `next` to that solution or intent, whoever asks, and says so
        argument = focus
        if not as_json:
            say(f"Focus: {focus}")
    from esoi.structure.intent_registry.record_the_latest_interaction import interactions
    if person:   # the caller names who is asking (an opaque key) and, as a parameter, what to focus on; the last focus is only the default
        record = interactions.store_for(config).load(person)
        from esoi.structure.intent_registry import intents as intents_module
        from esoi.structure.intent_registry.place_intent import owners_of
        owns = any(i.intent_id and (not owners_of(i) or person in owners_of(i)) for i in intents_module.discover(config)) or options.does_a_step(config, person)   # a person who owns an intent, does a step of one or finds one nobody else is named for, has begun: no entry question
        first_entry = not argument and not focus and not record.get("entry_asked") and prompt is None and not owns   # a person with nothing recorded is asked the entry question once
        argument = argument or focus or record.get("focus", "")
    if argument in ("label-cases", "results", "override-selection", "recheck-dependents"):   # the ids an `Also` line names: what each does, with the exact commands
        next_step.say_also_id(config, argument, as_json, say)
        return 0
    kind, subject, loaded = resolve(config, argument)
    if first_entry and kind not in ("error",):
        kind = "entry"
        store = interactions.store_for(config)
        record = store.load(person)
        record["entry_asked"] = interactions.now()
        record["revision"] += 1
        store.save(person, record)
    said_before, saved = said_and_open(config, person), ""
    if prompt is not None:   # what was typed is kept before anything is made of it
        saved = keep_said(config, person, prompt)
    elif kind == "entry" and said_before:   # they answered the first question already: go on from there
        prompt = said_before
    if prompt is not None:   # a prompt sent with nothing else is the answer to the entry question
        result = {"kind": "entry-routed", "act": prompt_act(loaded, prompt, config, person)}
        if brief:
            from esoi.structure.intent_registry import intents as intents_here
            begun = any(i.intent_id for i in intents_here.discover(config))
            if show:
                show(result, "", begun)
                return 0
            for line in next_step.lines(result, "", begun, screen.name_here(config) if say is print else "", saved):
                say(line)
            return 0
        if saved:
            result["saved"] = saved
        if not as_json and next_step.who_writes() == "ai":      # the same first step as without --all, then what else there is
            say("\n".join([*next_step.lines(result, "", False), "Or:"]))
        say(json.dumps(result, indent=1, ensure_ascii=False) if as_json else sentence(result["act"]["text"]))
        return 0
    if kind == "error":
        say(f"{subject}")
        return 0 if (" is a " in subject or " is an " in subject) and "`esoi next` takes" in subject else 2   # a problem or an ideal id is answered (what to run), not an error
    comes_first, alone = "", show is not None and not config.has_code      # a person answers at a terminal, with nobody to fill in the rest
    if kind == "choose":
        asks, chosen_first, comes_first = several_intents_act(config, loaded, subject)
        kind, subject = ("choose", subject) if asks else ("intent", chosen_first)
    if kind == "choose":
        result: Dict[str, Any] = {"kind": "choose-intent", "act": asks}
    elif kind == "entry":
        result = {"kind": "entry", "act": entry_act(loaded)}
        from esoi.structure.intent_registry.import_existing_material import import_material
        built = import_material.inventory(config.root) if config.root.is_dir() else []
        route = ("A project under way is a new intention with what exists kept as knowledge: `esoi intent add NAME --vision \"WHAT THE PROJECT IS FOR\" --apply`, then `esoi import NAME --from FILE --apply` takes a document's paragraphs "
                 "(`--items --marker TEXT` its list items) with their source, and `esoi next NAME` offers to propose the one-liners from them.")
        if built:   # the folder already holds something built: retrofit is the second way, for a code folder, with its path named
            route += (f" Or, for a code folder ({', '.join(n for n, _ in built[:5])} here): `esoi retrofit PATH --apply` (PATH is the folder; it writes a component row for each part), "
                      "then `esoi components set COMPONENT role \"TEXT\" --apply` says what each is for.")
            result["act"]["retrofit"] = "esoi retrofit PATH --apply"
        result["act"]["text"] += " " + route
        result["act"]["existing_material_route"] = "esoi intent add NAME --vision TEXT --apply, then esoi import NAME --from FILE --apply"
    elif kind == "solution":
        from esoi.structure.intent_registry import intents
        tree = intents.discover(config)
        found = next_of(config, loaded, subject, today, False, tree)
        result = {"kind": "solution", "solution_id": subject.get("solution_id", ""), "milestone": found,
                  "down": descend(config, loaded, tree, subject.get("solution_id", ""), today), **operator_of(config, subject)}
        holder_intent = tree_by_id = next((i for i in tree if i.intent_id == subject.get("intent_id", "")), None)
        gone_act = unavailable_act(config, holder_intent, {i.intent_id: i for i in tree}) if holder_intent is not None else None   # away applies to every act of that owner's intent, a solution's too
        from esoi.optimization.leaderboard.selected_implementation import in_words, selected_implementation as chosen_now
        pending = chosen_now(config, subject.get("solution_id", ""), loaded)
        if gone_act:
            result["act"] = gone_act
        elif pending and pending["source"] == "override" and pending["note"] and pending["runs"] != pending["id"] and not in_words(config, subject.get("solution_id", ""), pending["id"], loaded):   # the owner chose an implementation nothing runs yet: writing it is the act
            result["act"] = {"kind": "write-code", "solution": subject.get("solution_id", ""), "implementation": pending["id"], "command": (f"edit {pending['stub']}" if pending.get("stub") else f"esoi new implementation {subject.get('solution_id', '')} {pending['id']} --apply"),
                             "holder": {"type": "", "name": ""},
                             "text": (f"the owner selected {pending['id']} for {subject.get('solution_id', '')}; its code exists in {pending['arm_file']} as a measured arm, but the code does not declare it, so {'a call runs ' + pending['runs'] if pending['runs'] else 'a call fails'}: "
                                      f"declare it with `@implementation(\"{subject.get('solution_id', '')}\", \"{pending['id']}\")` where it lives, then `esoi specs sync` writes the specifications. A selection not yet declared is a pending build, not a contradiction."
                                      if pending.get("arm_file") else
                                      f"the owner selected {pending['id']} for {subject.get('solution_id', '')}, and its code is only the stub in {pending['stub']} ({'a call runs ' + pending['runs'] if pending['runs'] else 'a call fails until then'}): write the code there, then `esoi run COMPONENT --impl {pending['id']} --record`. A selection whose code is a stub is a pending build, not a contradiction."
                                      if pending.get("stub") else
                                      f"the owner selected {pending['id']} for {subject.get('solution_id', '')} and no code runs it yet ({'a call runs ' + pending['runs'] if pending['runs'] else 'a call fails until then'}): write the code for {pending['id']}. "
                                      f"`esoi new implementation {subject.get('solution_id', '')} {pending['id']} --apply` scaffolds it (a dry run without --apply), then `esoi run COMPONENT --impl {pending['id']} --record`. A selection without code is a pending build, not a contradiction.")}
        elif recovery := recovery_act(config, loaded, [subject.get("solution_id", "")]):
            result["act"] = recovery
        elif review := review_act(config, subject.get("solution_id", "")):
            result["act"] = review
        elif brief and not config.has_code and (tries := specify_acts.nothing_until_act(config, loaded, [subject]) or specify_acts.go_and_try_act(config, loaded, subject)):   # two ways and a sign: the empty fields wait for --all
            result["act"] = tries
        elif brief and not config.has_code and found is None and (step := specify_acts.by_people_act(config, loaded, subject)):
            result["act"] = step
        elif (found is None or found["act"].get("kind") in ("migrate", "translate")) and (problem_act := specify_acts.add_problem_act(loaded, subject)):
            result["act"] = problem_act
        elif (row_metric := (subject.get("purpose") or "").strip() and (subject.get("approach") or "").strip() and not (subject.get("metric_ids") or "").strip() and
              specify_acts.form_metric_act(config, loaded, subject)):   # the fields it needs exist: the metric comes before the milestones
            result["act"] = row_metric
        elif (metric_gap := not (subject.get("milestones") or "").strip() and (subject.get("purpose") or "").strip() and (subject.get("approach") or "").strip() and   # a new solution: milestones come after its metric
              specify_acts.metric_field_act(config, loaded, subject)):   # its metric exists but is not filled in
            result["act"] = metric_gap
        elif found is not None and (advance := specify_acts.advance_act(config, loaded, subject, found.get("act"))):
            result["act"] = advance
        elif found is None or found["act"].get("kind") in ("migrate", "translate"):   # nothing actionable toward a milestone: what is missing comes first
            if found is None and (gap := specify_acts.solution_gap_act(subject)):
                result["act"] = gap
            elif metric_act := specify_acts.form_metric_act(config, loaded, subject):
                result["act"] = metric_act
        if not brief:
            result["also"] = capped(also_for(config, loaded, subject.get("solution_id", ""), subject, person), subject.get("solution_id", ""), all_solutions or as_json)
    elif kind == "milestone":
        result = milestone_result(config, loaded, subject, today)
    else:
        result = for_intent(config, loaded, subject, today, all_solutions)
        result["has_container"] = containing_solution(config, subject, loaded) is not None
        from esoi.structure.intent_registry import intents as intents_module
        tree = {i.intent_id: i for i in intents_module.discover(config)}
        from esoi.understanding.solution_consideration import experiments
        unplaced = [i for i in tree.values() if not i.is_top and i.intent_id and not (i.row.get("implements") or "").strip()]
        disagree = owners_disagree_act(config, subject, tree)
        mine = [r.get("solution_id", "") for r in loaded.every_solution() if r.get("intent_id") == subject.intent_id]
        for child in (i for i in tree.values() if i.parent == subject.intent_id and i.intent_id):   # a disagreement among the owners of a child intent is decided by this intent's owner: it comes first
            if child_disagree := owners_disagree_act(config, child, tree):
                disagree = disagree or child_disagree
        if disagree and disagree.get("intent") != subject.intent_id:
            result["act"] = disagree
        elif recovery := (flow_outcome_act(config, subject.intent_id) or recovery_act(config, loaded, mine, subject.intent_id)):
            result["act"] = recovery
        elif away_act := unavailable_act(config, subject, tree):
            result["act"] = away_act
        elif review := review_act(config, subject.intent_id):
            result["act"] = review
        elif disagree:
            result["act"] = disagree
        elif overdue := experiments.reevaluate_act(config, subject.intent_id, subject.is_top):
            result["act"] = overdue
        elif waits := carry_out.of_intent(config, loaded, subject.intent_id, person, brief or not config.has_code, alone):      # what was understood and what is open of it, then one line to carry out
            result["act"] = waits
        elif (subject in unplaced or (subject.intent_id in tree and tree[subject.intent_id] in unplaced)) and not (brief and not intent_solutions(loaded, subject.parent)):   # with nothing to connect it to yet, its own first line comes before
            result["act"] = place_intent_act(loaded, tree[subject.intent_id], tree)
        elif unplaced and subject.is_top:
            result["unplaced"] = [{"intent_id": i.intent_id, "name": i.row.get("name", "") or "(unnamed)"} for i in unplaced if i.parent == subject.intent_id]
        nexts = result.get("next") or []
        if "act" not in result and (not nexts or nexts[0]["act"].get("kind") in ("migrate", "translate")):
            if (step := specify_acts.first_draft_act(config, loaded, subject, brief)) and step["kind"] != "draft-types":   # one line of each first, the details after
                result["act"] = step
            elif step:
                pass   # a type has no specification yet: said below, with what exists already
            elif step := specify_acts.specify_field_act(config, subject):   # a specification of the intent still has something missing
                result["act"] = step
            elif not first_missing_type(loaded, subject.intent_id)[0] and not (nexts and nexts[0]["act"].get("kind") not in ("migrate", "translate")):
                result["act"] = carry_out.carry_out_act(config, loaded, subject.intent_id, person) or specify_acts.loop_complete_act(config, subject)
        result["also"] = [] if brief else also_for(config, loaded, subject.intent_id, None, person)
        if subject.is_top and not brief:   # the findings of `esoi check` that have a correcting step: one fix-finding act per rule code
            from esoi.structure.structure_check import check as check_module
            for item in check_module.fix_acts(config):
                result["also"].append({"id": item["id"], "text": f"{item['text']} Or override it as the owner: `{item['override']}`.", "command": item["command"]})
        result["also"] = capped(result["also"], subject.intent_id, all_solutions or as_json)
        missing, have = first_missing_type(loaded, subject.intent_id)
        missing, left = specify_acts.still_to_ask(config, loaded, subject, missing, alone)
        if "act" not in result and missing and (have == 0 or not result["next"]):   # with solutions that have milestones the next milestone is the act, as before
            result["act"] = {**specify_first_type_act(loaded, missing, have, subject.intent_id), **({"alone": True} if alone else {}), **({"left": True} if left else {})}

    from esoi.optimization.leaderboard import way_in_use
    if isinstance(result, dict) and (first_of_all := way_in_use.first_act(config, loaded, way_in_use.solutions_of(loaded, kind, subject) if argument else None)):
        result["act"] = first_of_all
    if isinstance(result, dict) and kind == "solution":   # the top-level kind says what comes first: the act, or an open recovery, not only that a solution was asked about
        first = (result.get("act") or {}).get("kind") or ("recover-first" if any(i["id"].startswith("recover") for i in result.get("also", [])) else "")
        if first:
            result["subject"] = "solution"
            result["kind"] = first
    if isinstance(result, dict):
        owners_here: List[str] = []
        if person:
            from esoi.structure.intent_registry.record_the_latest_interaction import interactions as interactions_module
            owners_here = interactions_module.owners_for(config, subject.intent_id if kind == "intent" else subject.get("solution_id", "") if kind == "solution" else "", argument or "")[1]
        mark_owner_only(act_of(result), owners_here, person or "")
    if person and isinstance(result, dict) and (offered := act_of(result)):
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions
        scope = (subject.intent_id if kind == "intent" else subject.get("solution_id", "") if kind == "solution" else "") or argument or "overall"
        entry = interactions.offer(config, person, scope, offered)
        offered["act_id"], offered["choice_ids"] = entry["id"], interactions.choice_ids(offered)
        if isinstance(offered.get("text"), str):
            offered["text"] += f"\nAct {entry['id']}: answer with `esoi reply --person {shlex.quote(person)} --act {entry['id']} --choice ID --apply` (choices: {', '.join(offered['choice_ids'])})."
    if keep and not person and isinstance(result, dict) and (given := act_of(result)) and given.get("kind") == "owner-unavailable" and (given.get("holder") or {}).get("name"):   # the act goes to the stand-in: recorded for them, with its id
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions as _interactions
        scope_id = given.get("intent", "") or "overall"
        entry = _interactions.offer(config, given["holder"]["name"], scope_id, given)
        given["act_id"] = entry["id"]
        given["text"] += f" Act {entry['id']}: {given['holder']['name']} answers or defers it with `esoi defer {entry['id']} --person {shlex.quote(given['holder']['name'])} --until YYYY-MM-DD --why TEXT`; `esoi pending --person {shlex.quote(given['holder']['name'])}` lists it."
    if not person and isinstance(result, dict) and (shown := act_of(result)) and shown.get("kind") in ("waiting-for-person", "owners-disagree", "review-after-change", "owner-unavailable") and isinstance(shown.get("text"), str):
        shown["text"] += " (Not recorded for anyone: `esoi next --person KEY` records it, lists it under `esoi pending --person KEY` and lets that person put it off with `esoi defer ACT --person KEY --until YYYY-MM-DD --why TEXT`.)"
    act = result.get("act") if isinstance(result, dict) else None
    if act and act.get("kind") in ("place-intent", "specify-first-type", "specify-next-type") and kind == "intent":
        if material := existing_material(config, subject.intent_id):   # what exists already, read by the entry
            act["existing_material"] = material
            from esoi.runtime.run_a_solution_flow.flow_text import flow_file
            act["text"] += f"\nExisting material for this intent ({len(material)}): " + "; ".join(material[:5]) + "."
            if act["kind"] in ("specify-first-type", "specify-next-type"):   # material is there: the next step is to propose one-liners from it, and the act names who does that
                singular = {"problems": "problem", "ideals": "ideal", "solutions": "solution"}.get(act["parameters"]["specification_type"], "problem")
                act["kind"], act["holder"] = "propose-one-liners", {"type": "ai or human", "name": "whoever applies it"}
                act["command"] = f'esoi apply --to {subject.intent_id} "LINE" "LINE"' if singular == "solution" else f'esoi specs add {subject.intent_id} {singular} "ONE-LINER" --apply'
                act["text"] = (f"{amount(len(material), 'imported paragraph')} of material wait for this intent: " + "; ".join(m[:70].rstrip(".") for m in material[:5]) + (" ..." if len(material) > 5 else "") +
                               f". Propose the {singular} one-liners from them: whoever applies it (an AI or the owner) {'drafts them all at once with' if singular == 'solution' else 'writes each with'} `{act['command'].removesuffix(' --apply')}` "
                               f"({'it finds what already does each' if singular == 'solution' else 'a dry run; add --apply to write'}), and the owner keeps, cuts or rewords them. Reading the paragraphs for meaning is a judgement for a model or the owner."
                               + (f" This intent has a flow that converges many suggestions to the set to keep: `esoi run-flow {subject.intent_id} --apply` (each judgment waits for a person, or goes to the model arm ESOI_ASK_MODEL)." if any(i.intent_id == subject.intent_id and flow_file(i.folder) for i in __import__("esoi.structure.intent_registry.intents", fromlist=["x"]).discover(config)) else ""))
    if not result.get("error"):      # a day that has come speaks before anything else, and what comes next is said after it
        from esoi.understanding.solution_consideration import look_again
        asked = json.dumps(result.get("act") or {}, ensure_ascii=False)
        row = subject if kind == "solution" else subject[0] if kind == "milestone" else {}
        planning = brief and not config.has_code and specify_acts.day_before_planning(config, loaded, result, [row] if row else [r for r in loaded.every_solution() if kind == "intent" and r.get("intent_id") == subject.intent_id])
        due = [one for one in look_again.within(look_again.passed(config, loaded, with_experiments=False), [subject.intent_id] if argument and kind == "intent" else None, row.get("solution_id", "")) if not (one.day in asked and " has come" in asked)]
        if due:
            result["look_again"] = [{"id": one.ident, "day": one.day, "text": one.text, "commands": list(one.answer)} for one in due]
            if not as_json and show is None:      # at a terminal the screen shows them (``answer_in_place``)
                say("\n".join(look_again.lines(due)) + "\n" + (f"\nEverything else: `esoi next{' ' + argument if argument else ''} --all`." if planning else ""))
            result.update({"only_the_day": True} if planning else {})
    if comes_first:
        result["comes_first"] = comes_first
    if said_before:
        result["said_and_open"] = said_before
    if comes_first and not as_json:
        say(comes_first)
    if as_json:
        say(json.dumps(result, indent=1, ensure_ascii=False))
    elif (brief or not (config.has_code or rules)) and not result.get("error"):
        named = argument or (subject.intent_id if kind == "intent" else subject.get("solution_id", "") if kind == "solution" else "")
        if show:
            return show(result, named, True) or 0
        for line in [] if result.get("only_the_day") else next_step.lines(result, named, True, screen.name_here(config, named) if say is print else "") if brief else next_step.everything(result, named, True):
            say(line)
    else:
        for line in render(loaded, result):
            say(line)
        for item in result.get("also", []) if isinstance(result, dict) else []:
            exact, _, remark = re.sub(r"\s+\(", "\n(", item.get("command") or "", count=1).partition("\n")   # a remark after a command is not part of it
            say(f"Also, {item['id']}: {item['text']}" + (f" `{exact}`" if exact else "") + (f" {remark}" if remark else ""))
    if said_before and not as_json and not argument:
        say(f'Also open: you said: "{said_before}". To begin with that, give it a name: `esoi intent add "SHORT NAME" --vision "HOW IT IS ONCE IT GOES WELL" --apply`')
    return 1 if result.get("error") else 0


# ---- logging the latest work toward a milestone from the command line ---------------------------------------------------------------------------------

def target_milestone_id(config, argument: str) -> Tuple[str, Optional[str]]:
    """``(milestone id, error)`` that ``argument`` writes to for ``--work``/``--artifacts``: its own id when it already is one, else the id of
    the next milestone the same argument would show for ``esoi next`` (a solution, an intent, or nothing for the top intent)."""
    kind, subject, loaded = resolve(config, argument)
    if kind == "error":
        return "", subject
    if kind in ("entry", "choose"):
        return "", "no intent is named (or none exists yet), so there is no milestone to write to; name one with `esoi next ID`"
    if kind == "milestone":
        row, key = subject
        found, _, structured = milestones.of_row(row)
        if not structured or key not in [m.key for m in found]:
            return "", f"{row.get('solution_id')} has no milestone {key!r}" + ("" if structured else " (its milestones are still prose)")
        return milestones.milestone_id(row.get("solution_id", ""), key), None
    if kind == "solution":
        found = next_of(config, loaded, subject, None)
        return (found["id"], None) if found and found.get("id") else ("", f"{subject.get('solution_id', '')} has no open structured milestone to write to")
    result = for_intent(config, loaded, subject, None, False)
    own = result["next"]
    return (own[0]["id"], None) if own and own[0].get("id") else ("", "this intent's next milestone has no id yet (not structured, or none left)")


def write_work(config, argument: str, by: str, work: Optional[str] = None, artifacts_cell: Optional[str] = None, say=print) -> int:
    """``esoi next --work TEXT [--artifacts ENTRIES] [MILESTONE_ID]``: rewrite the latest actor's own account of the latest work toward a
    milestone, and what it last edited or monitored toward it, whole (never appended; git keeps the history). Neither is protected by
    ``human_written_fields``: any actor may rewrite them without ``--replace-human``."""
    from esoi.structure.intent_registry import artifacts, milestone_work
    mid, error = target_milestone_id(config, argument)
    if error:
        say(failure(f"{error}"))
        return 2
    if artifacts_cell is not None:
        bad = artifacts.unresolved(artifacts_cell, lambda p: (config.root / p).exists())
        if bad:
            say(failure(f"The latest_artifacts path {bad!r} does not exist"))
            return 2
    sid, _ = milestones.split_id(mid)
    folder = work_folder(config, sid)
    if folder is None:
        say(failure(f"No solution {sid!r}"))
        return 2
    milestone_work.write(folder, mid, by, work, artifacts_cell)
    say(f"{mid}: latest work updated ({by}, {milestone_work.moment()})")
    return 0


# ---- setting a target completion time or a met date from the command line -----------------------------------------------------------------------------

def set_field(config, ident: str, name: str, value: str, by: str = "person", replace_human: bool = False, say=print) -> int:
    """``esoi next --target ID DATE`` / ``--met ID DATE``: write one parameter of one milestone through the specifications path (so ``human_written_fields`` is respected).
    An empty value clears it."""
    from esoi.structure.intent_registry import days, rowedit
    sid, key = milestones.split_id(ident)
    if not sid:
        say(failure(f"{ident!r} is not a milestone id (<solution id>#<key>)"))
        return 2
    kind, subject, loaded = resolve(config, ident)
    if kind != "milestone":
        say(failure(f"{subject}"))
        return 2
    row = subject[0]
    found, _, structured = milestones.of_row(row)
    if not structured:
        say(failure(f"{sid}'s milestones are still prose; run `esoi milestones migrate` first"))
        return 2
    if key not in [m.key for m in found]:
        say(failure(f"{sid} has no milestone {key!r} (its keys: {', '.join(m.key for m in found)})"))
        return 2
    if value and not days.is_moment(value):
        say(failure(f"{value!r} is not a date in the calendar (YYYY-MM-DD), or a day and minute (YYYY-MM-DDTHH:MM)"))
        return 2
    changed = [replace(m, **{name: value}) if m.key == key else m for m in found]
    try:
        _, done = rowedit.set_fields(config, sid, {"milestones": milestones.cell_of(changed)}, by, replace_human)
    except (rowedit.UnknownField, KeyError, ValueError) as exc:   # ValueError covers HumanFieldProtected
        say(failure(f"{exc}"))
        return 2
    say(f"{ident}: {name} " + (f"set to {value}" if value else "cleared") if done else f"{ident}: {name} already {value or 'empty'}; nothing written")
    return 0
