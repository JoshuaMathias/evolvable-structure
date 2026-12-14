"""``esoi next [SOLUTION | INTENT | MILESTONE_ID]``: the next milestone to work on and the next act toward it. A view computed on read; nothing here is stored.

* A solution: its first milestone that is neither met nor archived (the list is in priority order), and the next act toward it.
* An intent: first the next milestone of the solution it implements in its parent intent (the containing solution, when it has one), which informs which of the
  intent's own milestones come first; then the next milestone of each of the intent's own solutions, earliest target completion time first (a milestone with
  no target time follows those with one, in the solutions' listed order). With ``all_solutions`` every solution's is listed; otherwise only the first.
* No argument: the top intent. A milestone id (``<solution id>#<key>``): that milestone and its next act, met or not.

The next act toward a milestone that names a tier of a metric is the first tier of that metric's cascade, up to the named tier, that the selected implementation has no
passing recorded result for (the walk ``esoi cascade`` and ``esoi.optimization.leaderboard.tiers`` make), with the command that records it when the metric has one.
A task in another system carries the milestone id and nothing else; ESOI stores no task. Prose milestones (not yet converted by ``esoi milestones migrate``) have
no id and no metric, so their act is to convert them.
"""
from __future__ import annotations

import datetime
import json
from dataclasses import replace
from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import milestones
from esoi.structure.intent_registry.milestones import Milestone

NO_TARGET = "no target completion time yet"


def moment(text: str) -> str:
    """A target as one sortable text: a date counts as the start of that day."""
    return text if "T" in text else f"{text}T00:00"


def act_for_tier(config, loaded, sid: str, metric: Dict[str, str], ref: milestones.MetricRef, today: Optional[datetime.date]) -> Dict[str, Any]:
    """The act toward a tier of one metric: the first tier (up to the named one) with no passing result for the selected implementation."""
    from esoi.optimization.leaderboard import cascade_report, tiers
    from esoi.optimization.leaderboard.cascade_stages import load_stages
    mid = metric.get("metric_id", "")
    stages, errors = load_stages(config, metric)
    if errors or not stages:
        return {"kind": "describe", "metric_id": mid, "text": f"{mid} has no readable cascading conditionals ({errors[0] if errors else 'none written'}): write its tiers first"}
    cascade = tiers.cascade_of(config, loaded, sid, metric, stages, today)
    component, arm = cascade_report.metric_arm(config, loaded, metric, [sid])
    status = tiers.status_of(cascade, arm) if arm else tiers.TierStatus("", mid)
    wanted = tiers.number(ref.at)
    for name, tier, how in status.stages:
        if tier is not None and tier <= wanted and not how.startswith("passed"):
            stage = next(s for s in stages if s.name == name)
            act: Dict[str, Any] = {"kind": "run", "metric_id": mid, "tier": tiers.label(tier).lower(), "stage": name, "implementation": arm, "why": how}
            if stage.idea:
                act.update(kind="rate", text=f"tier {tiers.label(tier)} of {mid} ({name}) has no passing rating: the intent owner rates the specification ({how})")
            elif component and arm and not stage.unrun:
                command = cascade_report.run_command(component, arm, stage)
                act.update(command=command, text=f"tier {tiers.label(tier)} of {mid} ({name}) has no passing result for {arm} ({how}): {command}")
            else:
                act.update(text=f"tier {tiers.label(tier)} of {mid} ({name}) is not passed ({how}); no command records it")
            return act
    if not arm:
        return {"kind": "describe", "metric_id": mid, "text": f"{mid} names no implementation to measure yet: add an implementation and its command"}
    return {"kind": "mark-met", "metric_id": mid, "tier": ref.at,
            "text": f"every tier of {mid} up to {ref.at} passes for {arm}: record the milestone as met (`esoi next --met MILESTONE_ID DATE`)"}


def act_for(config, loaded, solution: Dict[str, str], found: Milestone, today: Optional[datetime.date]) -> Dict[str, Any]:
    """The next act toward one structured milestone."""
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    sid = solution.get("solution_id", "")
    if not found.metrics:
        return {"kind": "translate", "text": "no metric is named yet: an AI or the owner translates the sentence into a metric and tier "
                                              "(`esoi records set SOLUTION milestones ...`, then `milestones` lists `metric=<id>@tier-<N>`)"}
    for ref in found.metrics:
        metric = by_id.get(ref.metric_id)
        if metric is None:
            return {"kind": "describe", "metric_id": ref.metric_id, "text": f"metric {ref.metric_id} is not a metric record"}
        if ref.kind == "tier":
            try:
                return act_for_tier(config, loaded, sid, metric, ref, today)
            except (ValueError, OSError) as exc:
                return {"kind": "describe", "metric_id": ref.metric_id, "text": f"the cascade of {ref.metric_id} cannot be read: {exc}"}
    ref = found.metrics[0]
    command = by_id[ref.metric_id].get("command", "")
    text = f"measure {ref.metric_id}" + (f" and compare with {ref.at}" if ref.kind == "value" else " and say which tier or value this milestone stands for")
    return {"kind": "measure", "metric_id": ref.metric_id, **({"command": command} if command else {}), "text": text + (f": {command}" if command else "")}


def entry(config, loaded, solution: Dict[str, str], found: Milestone, position: int, today: Optional[datetime.date], informs: bool = False) -> Dict[str, Any]:
    """One result: the milestone as data (id first), its place in the list, and its next act."""
    sid = solution.get("solution_id", "")
    data = milestones.as_data(sid, [found])[0]
    return {**data, "solution_id": sid, "solution_name": solution.get("name", ""), "position": position, "structured": True,
            "target_text": found.target or NO_TARGET, "informs": informs, "act": act_for(config, loaded, solution, found, today)}


def prose_entry(solution: Dict[str, str], informs: bool = False) -> Optional[Dict[str, Any]]:
    """The first unmet prose milestone of a solution not yet converted (no id, no metric)."""
    from esoi.optimization.keep_metric_record import spec_slice
    step = spec_slice.next_milestone(solution.get("milestones", ""))
    if step is None:
        return None
    return {"id": "", "key": "", "sentence": step.text, "metrics": [], "met": "", "end_condition": "", "target": "", "archived": "", "solution_id": solution.get("solution_id", ""),
            "solution_name": solution.get("name", ""), "position": step.number, "structured": False, "target_text": NO_TARGET, "informs": informs,
            "act": {"kind": "migrate", "text": "this milestone is still prose, so it has no id, metric or target time: `esoi milestones migrate` converts it without changing its words"}}


def next_of(config, loaded, solution: Dict[str, str], today: Optional[datetime.date] = None, informs: bool = False) -> Optional[Dict[str, Any]]:
    """The next milestone of a solution (first unmet, unarchived) with its act, or None when it has none left."""
    found, _, structured = milestones.of_row(solution)
    if not structured:
        return prose_entry(solution, informs)
    for position, m in enumerate(found, 1):
        if m.open:
            return entry(config, loaded, solution, m, position, today, informs)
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


def sub_intents_of(found, solution_id: str) -> list:
    """The intents that implement a solution (their ``implements`` cell names it): where its work is specified in more detail."""
    from esoi.structure.intent_registry import sub_intents
    return [i for i in found if not i.is_top and sub_intents.solution_of(i.row.get("implements", "")) == solution_id]


def descend(config, loaded, found, solution_id: str, today: Optional[datetime.date], depth: int = 0) -> List[Dict[str, Any]]:
    """The chain below a solution's milestone: in the intents that implement the solution, the next milestone among their solutions (earliest target time first;
    across several such intents, the one whose next comes first), then the same inside the solution that milestone belongs to, down to the lowest."""
    best: Optional[Tuple[Any, Dict[str, Any]]] = None
    for sub in sub_intents_of(found, solution_id) if depth < 12 else []:
        mine = order([e for e in (next_of(config, loaded, s, today) for s in intent_solutions(loaded, sub.intent_id)) if e])
        if mine and (best is None or rank(mine[0]) < rank(best[1])):
            best = (sub, mine[0])
    if best is None:
        return []
    return [{"intent_id": best[0].intent_id, "entry": best[1]}] + descend(config, loaded, found, best[1]["solution_id"], today, depth + 1)


def for_intent(config, loaded, intent, today: Optional[datetime.date] = None, all_solutions: bool = False, found=None) -> Dict[str, Any]:
    from esoi.structure.intent_registry import intents
    found = found if found is not None else intents.discover(config)
    outer = containing_solution(config, intent, loaded)
    containing = next_of(config, loaded, outer, today, True) if outer is not None else None
    own = order([e for e in (next_of(config, loaded, s, today) for s in intent_solutions(loaded, intent.intent_id)) if e])
    down = descend(config, loaded, found, own[0]["solution_id"], today) if own else []
    return {"kind": "intent", "intent_id": intent.intent_id, "containing": containing, "next": own if all_solutions else own[:1], "down": down}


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
        return ("intent", top, loaded) if top else ("error", "no intent records here", loaded)
    row = solution_named(loaded, argument)
    if row is not None:
        return "solution", row, loaded
    intent = next((i for i in found if i.intent_id == argument), None)
    return ("intent", intent, loaded) if intent else ("error", f"{argument!r} is not a solution id, an intent id or a milestone id (<solution id>#<key>)", loaded)


def milestone_result(config, loaded, subject, today) -> Dict[str, Any]:
    row, key = subject
    found, _, structured = milestones.of_row(row)
    position = next((i for i, m in enumerate(found, 1) if m.key == key), 0)
    if not structured or not position:
        return {"kind": "milestone", "error": f"{row.get('solution_id')} has no milestone with key {key!r}" + ("" if structured else " (its milestones are still prose)")}
    return {"kind": "milestone", "milestone": entry(config, loaded, row, found[position - 1], position, today)}


def render(result: Dict[str, Any]) -> List[str]:
    """The text lines of a result."""
    def lines(e: Dict[str, Any], lead: str) -> List[str]:
        place = f"milestone {e['id']}" if e["id"] else f"milestone of {e['solution_id']} (not yet structured)"
        out = [f"{lead}{place} (number {e['position']}): {e['sentence']}"]
        if e["id"]:
            refs = ", ".join(f"{m['metric_id']}" + (f" tier {m['tier']}" if m["tier"] else f" value {m['value']}" if m["value"] else "") for m in e["metrics"]) or "none yet"
            out.append(f"    metric: {refs}; target: {e['target'] or NO_TARGET}" + (f"; end condition: {e['end_condition']}" if e["end_condition"] else ""))
        out.append(f"    next act: {e['act']['text']}")
        return out
    def below(levels: List[Dict[str, Any]]) -> List[str]:
        out: List[str] = []
        for level in levels:
            out += lines(level["entry"], f"  down in intent {level['intent_id']}: ")
        return out
    if result["kind"] == "solution":
        head = lines(result["milestone"], f"solution {result['solution_id']}, next ") if result.get("milestone") else [f"{result['solution_id']}: no milestone left to work on (every one is met or archived, or none is written)"]
        return head + below(result.get("down", []))
    if result["kind"] == "milestone":
        return [result["error"]] if "error" in result else lines(result["milestone"], "")
    out = [f"intent {result['intent_id']}:"]
    if result["containing"]:
        out += lines(result["containing"], "  informs priorities (the containing solution's next): ")
    elif result.get("has_container"):
        out.append("  the containing solution has no milestone left")
    if not result["next"]:
        out.append("  none of its solutions has a milestone left to work on")
    for i, e in enumerate(result["next"]):
        out += lines(e, "  next: " if i == 0 else "  then: ")
    out += below(result.get("down", []))
    return out


def run_cli(config, argument: str = "", as_json: bool = False, all_solutions: bool = False, today: Optional[datetime.date] = None, say=print) -> int:
    kind, subject, loaded = resolve(config, argument)
    if kind == "error":
        say(f"esoi next: {subject}")
        return 2
    if kind == "solution":
        found = next_of(config, loaded, subject, today)
        from esoi.structure.intent_registry import intents
        result: Dict[str, Any] = {"kind": "solution", "solution_id": subject.get("solution_id", ""), "milestone": found,
                                  "down": descend(config, loaded, intents.discover(config), subject.get("solution_id", ""), today)}
    elif kind == "milestone":
        result = milestone_result(config, loaded, subject, today)
    else:
        result = for_intent(config, loaded, subject, today, all_solutions)
        result["has_container"] = containing_solution(config, subject, loaded) is not None
    if as_json:
        say(json.dumps(result, indent=1, ensure_ascii=False))
    else:
        for line in render(result):
            say(line)
    return 1 if result.get("error") else 0


# ---- setting a target completion time or a met date from the command line -----------------------------------------------------------------------------

def set_field(config, ident: str, name: str, value: str, by: str = "person", replace_human: bool = False, say=print) -> int:
    """``esoi next --target ID DATE`` / ``--met ID DATE``: write one parameter of one milestone through the records path (so ``human_written_fields`` is respected).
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
