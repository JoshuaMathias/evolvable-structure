"""The one answer to "which implementation is selected for this solution, and which one actually runs": ``selected_implementation(config, solution_id)``.

``runs`` is what a call runs now, asked of the layers a call itself goes through (``what_a_call_runs``). ``id`` is what is selected: the specifications' ``selected`` (an owner's recorded override says
who chose it and why), else what the code runs, else the arm the recorded results put first. The results never change the answer by themselves: an arm ahead of the selected one is ``prefers``, and
``esoi select --promote`` makes it the selected one. ``arm`` is the measured arm that stands for the selected implementation in the results log. When a call can't run what is selected, ``note`` says why.
``esoi select``, ``cascade``, ``leaderboard``, ``spec show``, ``next``, ``override`` and ``run`` all print what this returns, so no two commands can name different selections."""
from __future__ import annotations

import os
import re
from typing import Any, Dict, List, Optional


def code_names(config, solution_id: str) -> List[str]:
    """The implementations the code declares for the solution, in the order the selection cascade lists them. What only a scorer registers, to name the functions it measures, is no declaration:
    it would be one whenever something had read that scorer's cases before, and none otherwise."""
    try:
        from esoi.runtime.implementation_selection import selection_cascade, selection_registry
        found = selection_registry.entry_of(solution_id)
        if found is not None and found.interface is None and found.origin is not None and found.origin.name == "score.py" and found.origin.is_relative_to(config.evaluation.resolve()):
            return []
        return list(selection_cascade.names(solution_id, dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)})))
    except Exception:
        return []


def without_results(why: str) -> str:
    """The reason of a recorded choice as it was given, without the results it was decided on, which stand behind it in brackets."""
    from esoi.optimization.leaderboard.decided import NONE_YET, ON
    return re.sub(rf" \[(?:{re.escape(ON)}[^\]]*|{re.escape(NONE_YET)})\]$", "", why.strip())


def choices_made(items: List[Any]) -> Dict[str, List[Dict[str, str]]]:
    """``{solution: [{id, by, why, on, lifted}, ...]}``: every recorded override, the oldest first."""
    from esoi.understanding.solution_consideration import knowledge
    found: Dict[str, List[Dict[str, str]]] = {}
    for item in sorted(items, key=lambda i: str(i.get("claim", "")).rpartition(" @ ")[2]):
        kind, body = knowledge.event_of(item)
        if kind != "override":
            continue
        if lifted := re.match(LIFTED.format(r"(\S+)"), body):
            for one in found.get(lifted.group(1), [])[-1:]:
                one["lifted"] = "yes"
        elif named := re.match(r"owner override on (\S+): .*?selected (\S+?)(?: over (?:the metric choice|\S+?))?: (.*)", body):
            found.setdefault(named.group(1), []).append({"id": named.group(2), "by": str(item.get("perspective", "")).strip(), "why": without_results(named.group(3)), "rests": named.group(3).strip()[len(without_results(named.group(3))):].strip(" []"), "on": str(item.get("recorded", "")), "lifted": ""})
    return found


def held_overrides(items: List[Any]) -> Dict[str, Dict[str, str]]:
    """``{solution: {id, by, why, on}}``: for each solution the newest recorded override that nobody lifted since."""
    return {sid: made[-1] for sid, made in choices_made(items).items() if not made[-1]["lifted"]}


def recorded_override(config, solution_id: str) -> Optional[Dict[str, str]]:
    """The newest recorded override of the solution's selection that nobody lifted since: ``{id, by, why, on}``, or None."""
    from esoi.understanding.solution_consideration import knowledge
    return held_overrides(knowledge.all_items(config)).get(solution_id)


DIFFERS = "owner differs on"   # the record of an owner who chooses another way than the one a co-owner's override holds


def differing(config, items: Optional[List[Any]] = None) -> Dict[str, Dict[str, Any]]:
    """``{solution: {"holds": {id, by, why}, "others": [{id, by, why}]}}`` for each solution whose owners chose different ways and have not agreed. It ends when they choose the same way, when somebody
    else than the one whose choice holds settles it with a new override, or when the override is lifted."""
    from esoi.understanding.solution_consideration import knowledge
    holds: Dict[str, Dict[str, str]] = {}
    others: Dict[str, Dict[str, Dict[str, str]]] = {}
    for item in sorted(knowledge.all_items(config) if items is None else items, key=lambda i: str(i.get("claim", "")).rpartition(" @ ")[2]):
        kind, body = knowledge.event_of(item)
        found = re.match(rf"(owner override on|{DIFFERS}) (\S+): selected (\S+?)(?: over (?:the metric choice|\S+?))?: (.*)", body) if kind == "override" else None
        by = str(item.get("perspective", "")).strip()
        if kind == "override" and (lifted := re.match(LIFTED.format(r"(\S+)"), body)):
            holds.pop(lifted.group(1), None)
            others.pop(lifted.group(1), None)
        elif found:
            what, sid, chosen, why = found.groups()
            said = {"id": chosen, "by": by, "why": without_results(why)}
            if what == DIFFERS:
                others.setdefault(sid, {})[by.casefold()] = said
                continue
            if sid in holds and holds[sid]["by"].casefold() != by.casefold():
                others.pop(sid, None)
            holds[sid] = said
    out = {}
    for sid, found_here in others.items():
        left = [o for o in found_here.values() if sid in holds and not same(o["id"], holds[sid]["id"]) and o["by"].casefold() != holds[sid]["by"].casefold()]
        if left:
            out[sid] = {"holds": holds[sid], "others": left}
    return out


def differing_in_words(found: Dict[str, Any]) -> str:
    """Who chose what and why, in one line."""
    held = found["holds"]
    return "; ".join([f"{held['by']} chose {held['id']} (“{held['why']}”), which is in use"] + [f"{o['by']} chooses {o['id']} (“{o['why']}”)" for o in found["others"]])


RESTART = "A program that is already running keeps what it loaded, so restart it to use this"   # each process settles its choices once (``selection_cascade``)

LIFTED = "owner lifted the override on {}:"   # the record that ends an override: the results decide again


def standing_override(config, solution_id: str, selected: str) -> Optional[Dict[str, str]]:
    """The person's override that still holds: recorded, never lifted, and what the specifications select. Results only propose a switch while it does."""
    found = recorded_override(config, solution_id)
    return found if found and selected and same(found["id"], selected) and found["by"].strip().lower() != "ai" else None


def same(one: str, other: str) -> bool:
    """Whether two names mean one implementation: case, dashes and underscores don't count, as in a call."""
    from esoi.runtime.implementation_selection.selection_registry import key
    return re.sub(r"[-_\s]+", "-", key(one)) == re.sub(r"[-_\s]+", "-", key(other))


def what_a_call_runs(config, solution_id: str) -> Dict[str, str]:
    """``{name, source, error}`` of a call of the solution made now, from the layers a call itself goes through: the implementation and what decided it, or why the call fails."""
    from esoi.runtime.implementation_selection import selection_cascade, selection_registry
    try:
        found = selection_cascade.choose(solution_id, None, dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)}))
        return {"name": found.name, "source": f"the {found.layer} layer: {found.source}", "error": ""}
    except selection_registry.SelectionError as error:
        return {"name": "", "source": "", "error": str(error)}


def leader(config, row: Dict[str, str], loaded) -> Optional[str]:
    """The arm with the best result among the latest of the solution's component that may be adopted (no gate case failed, not below its stage's minimum), when there is one clear leader."""
    try:
        from esoi.optimization.leaderboard import ranking, results_log, stage_standings
        from esoi.optimization.promote_the_winner.interface import solution_stages
        from esoi.structure.intent_registry.registry import harness_arms
        arms = harness_arms(config, row.get("metric_command", ""))
        if not arms:   # no program measures it, and what people noted by hand is nobody's choice until a person makes it
            return None
        latest = {i: rows[-1] for i, rows in results_log.all_results(config.results_path).get(arms[0][0], {}).items()}
        out = stage_standings.not_adoptable(solution_stages(config, loaded, row), latest)
        share = {i: ranking.pass_rate(r) for i, r in latest.items() if i not in out}
        if not share:
            return None
        best = max(share.values())
        tops = [i for i, v in share.items() if v == best]
        return tops[0] if len(tops) == 1 else None
    except Exception:
        return None


def selected_implementation(config, solution_id: str, loaded: Optional[Any] = None) -> Optional[Dict[str, str]]:
    """``{id, source, runs, note, by, why}`` for the solution, or None when it is not a solution here."""
    from esoi.structure.intent_registry import intents, registry
    from esoi.optimization.leaderboard import arm_selection
    from esoi.structure.library_adoption.inheritance import BEST
    if loaded is None:
        with intents.session():
            loaded = registry.load(config)
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), None)
    if row is None:
        return None
    declared = code_names(config, solution_id)
    recorded = arm_selection.chosen_name(row, loaded)   # the name the specifications' `selected` cell stands for
    override = recorded_override(config, solution_id)
    arm = arm_selection.selected_arm(config, row, "", loaded)[1]   # the measured arm that stands for it in the results
    lead = leader(config, row, loaded) or ""
    ran = what_a_call_runs(config, solution_id) if declared else {"name": "", "source": "", "error": ""}
    by = why = ""
    if override and (not recorded or same(recorded, override["id"])):   # a later promotion replaces an override
        chosen, source, by, why = override["id"], "override", override["by"], override["why"]
    elif recorded:
        chosen, source = recorded, "specifications"
    elif ran["name"] and not (row.get(BEST) and same(ran["name"], row[BEST].partition(":")[2])):
        chosen, source = ran["name"], "code"
    elif lead:
        chosen, source = lead, "metric"
    elif row.get(BEST):
        chosen, source = row[BEST].partition(":")[2], "inherited"
        why = row[BEST].partition(":")[0]
    else:
        chosen, source = declared[0] if declared else "", "code"
    runs = ran["name"]
    prefers = lead if lead and not same(lead, chosen) and lead != arm else ""
    note, arm_file, stub, measured = "", "", "", ""
    if chosen and source != "inherited" and not same(chosen, runs):
        from esoi.structure.intent_registry.registry import harness_arms
        arms = harness_arms(config, row.get("metric_command", ""))
        if arms:   # the code of a measured arm exists as a file even when the code does not declare it: never say there is no code for that
            candidate = config.evaluation / arms[0][0] / "impls" / f"{chosen}.py"
            arm_file = str(candidate.relative_to(config.root)) if candidate.is_file() else ""
            if arm_file and 'NotImplementedError("write the ' in candidate.read_text(encoding="utf-8"):   # the stub `esoi new implementation` wrote is not code yet
                stub, arm_file = arm_file, ""
            measured = "yes" if not declared and only_measured(config, solution_id, chosen, arms[0][0]) else ""
        if measured:
            pass      # nothing is to be declared: the project's own code calls the function, and which one is changed there
        elif stub:
            note = f"{chosen} has only a stub ({stub}); write the stub's code"
        elif arm_file and arm_selection.measures_the_package(config, arms[0][0], chosen):
            note = f"{chosen} is the name the metric gives to measuring the package's own code"
        elif arm_file:
            note = f"{chosen} is code in {arm_file} (measured, not declared with `@implementation`); declare it to make it run"
        elif not declared and in_words(config, solution_id, chosen, loaded):
            note = "described in words: people carry it out, so there is no code to run"
        else:
            note = f"{chosen} has no code declared; declare it with `@implementation` in the code" if chosen not in declared else ""
    return {"id": chosen, "source": source, "runs": runs, "note": note, "by": by, "why": why, "arm_file": arm_file, "stub": stub,
            "arm": arm, "prefers": prefers, "leads": "yes" if lead and not prefers else "", "declared": declared[0] if declared else "", "measured": measured, "decided": ran["source"], "error": ran["error"]}


def only_measured(config, solution_id: str, name: str, component: str) -> bool:
    """Whether the way is a function of the project that the component's scorer names and nothing calls through ESOI, as ``esoi compare --keep`` writes it."""
    from esoi.structure.intent_registry.specify_from_code import declarations
    scorer = config.evaluation / component / "score.py"
    return scorer.is_file() and (solution_id, name) in declarations.declared_in(scorer, "score.py").implementations


def in_words(config, solution_id: str, name: str, loaded) -> bool:
    """Whether an alternative is something people do rather than code: it lists no code, and the project has none or its results are noted by hand."""
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.structure.intent_registry import artifacts
    row = next((r for r in loaded.implementations if r.get("implementation_id") == f"{solution_id}:{name}"), None)
    return row is not None and not artifacts.code_of(row).strip() and (not config.package_dir or bool(noted_by_hand.joined(config, solution_id)))


def unchosen(found: Dict[str, str]) -> bool:
    """Whether nobody chose, and no call goes through ESOI that would take the metric's leader: the project's own code calls what it calls, and the leader is only the one to choose."""
    return found["source"] == "metric" and bool(found.get("measured")) and not found["runs"]


def describe(found: Dict[str, str], solution_id: str) -> str:
    """The one line every command prints."""
    where = {"override": f"the owner's override ({found['by'] or 'a person'}: {found['why'] or 'reason not given'})", "metric": "the metric's leader", "code": "the code declares it", "specifications": "the specifications record it",
             "inherited": f"inherited from {found['why']}, whose results are not its own; it holds until this solution selects its own"}[found["source"]]
    if not found["id"] or unchosen(found):
        where = "nothing is chosen yet" + (f", and {found['id']} leads the metric" if found["id"] else "")
    if found["runs"]:
        now = f"a call runs {found['runs']} now" + (f", decided by {found['decided']}" if not same(found["runs"], found["id"]) else "")
    else:
        now = "a call fails now" if found["error"] else f"your own code calls it, and ESOI measures it; esoi.resolve(\"{solution_id}\") gives it too" if found.get("measured") else "no code to call"
    return f"Selected implementation of {solution_id}: {'none' if unchosen(found) else found['id'] or 'none'} ({now}; source: {where}" + (f"; {found['note']}" if found["note"] else "") + ")"


def for_component(config, component: str, loaded: Optional[Any] = None) -> Optional[Dict[str, str]]:
    """The selection of the first solution whose metric measures the component (what a leaderboard header says it is)."""
    from esoi.structure.intent_registry import intents, registry
    from esoi.structure.intent_registry.registry import harness_arms
    if loaded is None:
        with intents.session():
            loaded = registry.load(config)
    for row in loaded.every_solution():
        if any(comp == component for comp, _ in harness_arms(config, row.get("metric_command", ""))):
            found = selected_implementation(config, row["solution_id"], loaded)
            if found:
                return {**found, "solution": row["solution_id"]}
    return None


def if_the_count_is_wrong(registry, solution_id: str) -> str:
    """What to do when a person chose against a metric because it counts the wrong thing: say in the metric what to count, so that it no longer proposes the other way. Blank without a metric."""
    from esoi.optimization.leaderboard import closed_answers, noted_by_hand
    metric = next((m for m in registry.metrics if solution_id in [s.strip() for s in (m.get("solution_ids") or "").split(";")]), None)
    if metric is None:
        return ""
    words = closed_answers.without_better(noted_by_hand.words_of(metric))
    return ("If the reason is that the metric counts the wrong thing" + (f" (now “{words}”)" if words else "") + ", correct the metric too, or it goes on proposing the other way: "
            f"`esoi specs set {metric['metric_id']} purpose \"WHAT TO COUNT\"`")
