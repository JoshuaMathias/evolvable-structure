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

import datetime
import json
from dataclasses import replace
from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import milestones
from esoi.structure.intent_registry.milestones import Milestone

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
        detail = f"{cascade_report.run_command(component, listed[0], stage)}" if listed and not stage.unrun else "No command runs it yet"
        return {"kind": "describe", "metric_id": mid, "metric_name": name, "tier": label.lower(), "stage": stage.name,
                "text": f"{name}, tier {label} ({stage.name}): {detail}"}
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
            **work_fields(config, data["id"]), "act": act_for(config, loaded, solution, found, today)}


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
            "act": {"kind": "migrate", "text": "migrate it with `esoi milestones migrate` (keeps every word)"}}


def next_of(config, loaded, solution: Dict[str, str], today: Optional[datetime.date] = None, informs: bool = False, tree=None) -> Optional[Dict[str, Any]]:
    """The next milestone of a solution (first unmet, unarchived) with its act, or None when it has none left."""
    found, _, structured = milestones.of_row(solution)
    if not structured:
        return prose_entry(solution, tree, informs)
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
        mine = order([e for e in (next_of(config, loaded, s, today, False, tree) for s in intent_solutions(loaded, sub.intent_id)) if e])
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
    own = order([e for e in (next_of(config, loaded, s, today, False, tree) for s in intent_solutions(loaded, intent.intent_id)) if e])
    down = descend(config, loaded, tree, own[0]["solution_id"], today) if own else []
    return {"kind": "intent", "intent_id": intent.intent_id, "intent_name": intent.row.get("name", "") or intent.intent_id,
            "containing": containing, "next": own if all_solutions else own[:1], "down": down}


def resolve(config, argument: str) -> Tuple[str, Any, Any]:
    """``(kind, subject, registry)`` for the argument: ``solution``, ``intent``, ``milestone`` (subject ``(solution row, key)``), or ``("error", message, loaded)``."""
    from esoi.structure.intent_registry import intents, registry as registry_module
    loaded = registry_module.load(config)
    found = intents.discover(config)
    if argument and "#" in argument:
        sid, key = milestones.split_id(argument)
        row = solution_named(loaded, sid) if sid else None
        return ("milestone", (row, key), loaded) if row is not None else ("error", f"no solution {sid!r} for milestone id {argument!r}", loaded)
    if not argument:
        top = next((i for i in found if i.is_top), None)
        return ("intent", top, loaded) if top else ("error", "no intent specifications here", loaded)
    row = solution_named(loaded, argument)
    if row is not None:
        return "solution", row, loaded
    intent = next((i for i in found if i.intent_id == argument), None)
    return ("intent", intent, loaded) if intent else ("error", f"{argument!r} is not a solution id, an intent id or a milestone id (<solution id>#<key>)", loaded)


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
        return f"{e['solution_id']} (not yet structured, so it has no id yet)"
    return f"{e['id']} (<solution ID>#<milestone key>)"

def heading_of(e: Dict[str, Any], prefix: str = "Next milestone") -> str:
    return f'{prefix} ({e["position"]} of {e["total"]}) of solution "{e["solution_name"] or e["solution_id"]}"'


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


def render(loaded, result: Dict[str, Any]) -> List[str]:
    """The text lines of a result."""
    if result["kind"] == "milestone":
        return [result["error"]] if "error" in result else block(loaded, result["milestone"], heading_of(result["milestone"], "Milestone"))
    if result["kind"] == "solution":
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
    if not result["next"]:
        out.append("(none of this intent's solutions has a milestone left to work on)")
        return out
    for i, e in enumerate(result["next"]):
        out += block(loaded, e, heading_of(e, "Next milestone" if i == 0 else "Then milestone"))
        out.append("")
    out += chain_lines(loaded, result.get("down", []), 1)
    return out[:-1] if out and out[-1] == "" else out


def run_cli(config, argument: str = "", as_json: bool = False, all_solutions: bool = False, today: Optional[datetime.date] = None, say=print) -> int:
    kind, subject, loaded = resolve(config, argument)
    if kind == "error":
        say(f"esoi next: {subject}")
        return 2
    if kind == "solution":
        from esoi.structure.intent_registry import intents
        tree = intents.discover(config)
        found = next_of(config, loaded, subject, today, False, tree)
        result: Dict[str, Any] = {"kind": "solution", "solution_id": subject.get("solution_id", ""), "milestone": found,
                                  "down": descend(config, loaded, tree, subject.get("solution_id", ""), today)}
    elif kind == "milestone":
        result = milestone_result(config, loaded, subject, today)
    else:
        result = for_intent(config, loaded, subject, today, all_solutions)
        result["has_container"] = containing_solution(config, subject, loaded) is not None
    if as_json:
        say(json.dumps(result, indent=1, ensure_ascii=False))
    else:
        for line in render(loaded, result):
            say(line)
    return 1 if result.get("error") else 0


# ---- logging the latest work toward a milestone from the command line ---------------------------------------------------------------------------------

def target_milestone_id(config, argument: str) -> Tuple[str, Optional[str]]:
    """``(milestone id, error)`` that ``argument`` writes to for ``--work``/``--artifacts``: its own id when it already is one, else the id of
    the next milestone the same argument would show for ``esoi next`` (a solution, an intent, or nothing for the top intent)."""
    kind, subject, loaded = resolve(config, argument)
    if kind == "error":
        return "", subject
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
        say(f"esoi next: {error}")
        return 2
    if artifacts_cell is not None:
        bad = artifacts.unresolved(artifacts_cell, lambda p: (config.root / p).exists())
        if bad:
            say(f"esoi next: latest_artifacts path {bad!r} does not exist")
            return 2
    sid, _ = milestones.split_id(mid)
    folder = work_folder(config, sid)
    if folder is None:
        say(f"esoi next: no solution {sid!r}")
        return 2
    milestone_work.write(folder, mid, by, work, artifacts_cell)
    say(f"{mid}: latest work updated ({by}, {milestone_work.moment()})")
    return 0


# ---- setting a target completion time or a met date from the command line -----------------------------------------------------------------------------

def set_field(config, ident: str, name: str, value: str, by: str = "person", replace_human: bool = False, say=print) -> int:
    """``esoi next --target ID DATE`` / ``--met ID DATE``: write one parameter of one milestone through the specifications path (so ``human_written_fields`` is respected).
    An empty value clears it."""
    from esoi.structure.intent_registry import rowedit
    sid, key = milestones.split_id(ident)
    if not sid:
        say(f"esoi next: {ident!r} is not a milestone id (<solution id>#<key>)")
        return 2
    kind, subject, loaded = resolve(config, ident)
    if kind != "milestone":
        say(f"esoi next: {subject}")
        return 2
    row = subject[0]
    found, _, structured = milestones.of_row(row)
    if not structured:
        say(f"esoi next: {sid}'s milestones are still prose; run `esoi milestones migrate` first")
        return 2
    if key not in [m.key for m in found]:
        say(f"esoi next: {sid} has no milestone {key!r} (its keys: {', '.join(m.key for m in found)})")
        return 2
    if value and not (milestones.MOMENT.match(value)):
        say(f"esoi next: {value!r} is not a date (YYYY-MM-DD) or a date and minute (YYYY-MM-DDTHH:MM)")
        return 2
    changed = [replace(m, **{name: value}) if m.key == key else m for m in found]
    try:
        _, done = rowedit.set_fields(config, sid, {"milestones": milestones.cell_of(changed)}, by, replace_human)
    except (rowedit.UnknownField, KeyError, ValueError) as exc:   # ValueError covers HumanFieldProtected
        say(f"esoi next: {exc}")
        return 2
    say(f"{ident}: {name} " + (f"set to {value}" if value else "cleared") if done else f"{ident}: {name} already {value or 'empty'}; nothing written")
    return 0
