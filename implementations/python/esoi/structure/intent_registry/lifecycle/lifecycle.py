"""What happens to a specification over time, each a dry run unless ``--apply``, each with its reason kept as knowledge on the specification or its intent:

* ``retire`` (``esoi retire ID --why TEXT [--into TARGET]``): a solution, intent, problem, ideal or metric is marked ``archived`` (a date and the reason; nothing is deleted). With ``--into`` it is a MERGE:
  every link to it in the other specifications (the ``*_ids`` columns and ``implements``) is pointed at the target, and the target gets a record of the merge. An archived intent is no longer
  offered as a candidate or counted as having no parent.
* ``override_selection`` (``esoi override SOLUTION --implementation NAME --why TEXT``): the owner chooses an implementation the metric did not select; ``selected`` is written, the override and who made it are
  recorded, and the output says that the metric still shows another implementation ahead and how to keep the owner's choice (``promotion = proposal``).
* ``override_finding`` (``esoi override-finding CODE KEY --why TEXT``): the owner overrides a check finding. It is a waiver recorded as an override (who, when, why; a person only, never an AI), and a record
  on the intent; ``esoi check`` counts the overridden findings.
* ``away`` (``esoi away OWNER --intent ID --until DATE --why TEXT``): an owner is unavailable until a date. The stand-in rule is in ``next_milestone.unavailable_act``: when every owner of an intent is away, the act
  goes to the owner of the parent intent, and when there is none it waits (deferred until the first owner is back); an AI never answers for an owner."""
from __future__ import annotations

import csv
import datetime
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import intents, registry, rowedit
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.place_intent import owners_of
from esoi.structure.intent_registry.tables import SEP, read_csv, read_header, write_csv

LINK_SUFFIXES = ("_ids",)
LINK_COLUMNS = ("implements", "selected", "authoritative_metric_id")


def today() -> str:
    return datetime.date.today().isoformat()


def stamp() -> str:
    return datetime.datetime.now().isoformat(timespec="seconds")


def record(config: Config, intent_id: str, claim: str, by: str, kind: str = "lesson") -> None:
    from esoi.understanding.solution_consideration import knowledge
    knowledge.add(config, {"claim": f"{claim} @ {stamp()}", "kind": kind, "source": f"person:{by}, {today()}", "solution_ids": [intent_id], "perspective": by})


def holder_intent(config: Config, found) -> Optional[str]:
    held = next((i for i in intents.discover(config) if i.folder == found.folder and i.intent_id), None)
    return held.intent_id if held else None


def retire(config: Config, ident: str, why: str, into: str = "", by: str = "person", apply: bool = False) -> Tuple[List[str], Optional[str]]:
    found = rowedit.locate(config, ident)
    if found is None:
        return [], f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    from esoi.understanding.solution_consideration import knowledge as knowledge_module
    held_archived = knowledge_module.archived_ids(config)
    if (found.row.get("archived") or "").strip() or ident in held_archived:
        return [f"{ident} is already retired ({found.row.get('archived') or held_archived.get(ident)})"], None
    target = rowedit.locate(config, into) if into else None
    if into and (target is None or target.kind != found.kind):
        return [], f"--into {into!r} must be a {found.kind} of this project"
    if into and into == ident:
        return [], "a specification cannot be merged into itself"
    if found.kind == "intent":
        children = [i.intent_id for i in intents.discover(config) if i.parent == ident and i.intent_id and not (i.row.get("archived") or "").strip()]
        if children:
            return [], f"{ident} still holds intents ({', '.join(children)}): move or retire them first (`esoi intent add`, `esoi place`)"
    if apply and not why.strip():
        return [], "a retirement records why: pass --why TEXT"
    mark = f"{today()}: " + (f"merged into {into}; " if into else "retired; ") + (why.strip() or "reason not given yet")
    lines = [f"{'retired' if apply else 'would retire (add --apply and --why TEXT to write)'} {found.kind} {ident}: archived = {mark}" + ("" if found.kind == "implementation" else " (kept as a knowledge item of kind archived, not a column)")]
    changes: List[Tuple[str, str, str, str]] = []   # (file, key, column, text) of links to repoint
    if into:
        for intent in intents.discover(config):
            for name in ("intent.csv", "problems.csv", "ideals.csv", "solutions.csv", "implementations.csv", "metrics.csv"):
                path = intent.folder / name
                if not path.is_file():
                    continue
                for row in read_csv(path):
                    for column, value in row.items():
                        if (column.endswith(LINK_SUFFIXES) or column in LINK_COLUMNS) and ident in [t.strip() for t in value.split(SEP)] and row.get(rowedit.KINDS[found.kind][1]) != ident:
                            changes.append((str(path), next((row[c] for c in row if c.endswith("_id") and row[c]), "?"), column, value))
        lines += [f"  repoint {c} of {k} in {pathname.split('/')[-2]}/{pathname.split('/')[-1]}: {ident} -> {into}" for pathname, k, c, _ in changes] or ["  nothing else links to it"]
        if found.kind == "solution":   # what the solution carries: its implementations, metrics and cases, and what happens to each
            held = registry.load(config)
            impls = [i.get("implementation_id", "") for i in held.implementations if i.get("solution_id") == ident]
            metrics = [m.get("metric_id", "") for m in held.metrics if ident in [t.strip() for t in (m.get("solution_ids") or "").split(SEP)]]
            for impl in impls:
                lines.append(f"  implementation {impl}: stays with the retired {ident} (kept archived with it); move it to {into}: `esoi specs set {impl} solution_id {into} --by person`; or retire it too: `esoi retire {impl} --why TEXT --apply`")
            for metric in metrics:
                lines.append(f"  metric {metric}: moved to {into} by the merge (listed above); if {into} already has a metric that measures the same thing, merge them: `esoi retire {metric} --into METRIC_ID --why TEXT --apply`")
            from esoi.optimization.leaderboard import arm_selection
            try:
                comps = sorted({c for m in held.metrics if m.get("metric_id") in metrics for c, _ in arm_selection.harness_arms(config, m.get("command", ""))})
            except Exception:
                comps = []
            for comp in comps:
                lines.append(f"  cases of {comp}: kept in evaluation/components/{comp}/ (nothing is moved or deleted); decide whether {into}'s metric uses them: `esoi specs set METRIC_ID metric_command \"esoi run {comp} --impl NAME\" --by person`")
            if not (impls or metrics or comps):
                lines.append(f"  {ident} carries no implementations, metrics or cases of its own")
    if not into:   # nothing is repointed: say every specification that still lists it, so no link dangles unseen
        still = []
        for intent in intents.discover(config):
            for name in ("intent.csv", "problems.csv", "ideals.csv", "solutions.csv", "implementations.csv", "metrics.csv"):
                path = intent.folder / name
                if not path.is_file():
                    continue
                for row in read_csv(path):
                    for column, value in row.items():
                        if (column.endswith(LINK_SUFFIXES) or column in LINK_COLUMNS) and ident in [t.strip() for t in value.split(SEP)] and row.get(rowedit.KINDS[found.kind][1]) != ident:
                            still.append((next((row[c] for c in row if c.endswith("_id") and row[c]), "?"), column))
        lines += [f"  still listed by {k} in {c}: `esoi specs set {k} {c} \"LIST WITHOUT {ident}\" --by person`, or merge instead with `esoi retire {ident} --into OTHER --why TEXT --apply`" for k, c in still]
    if not apply:
        return lines, None
    from esoi.structure.intent_registry import corrections as corrections_module
    corrections_module.event(config, ident, found.kind, "(retired)", "", into or "", by, "retire")
    owner_scope = holder_intent(config, found) or (ident if found.kind == "intent" else None)
    if found.kind == "implementation":   # an implementation already has the column (the one place a retirement is a field)
        rowedit.write_changes(config, found, {"archived": mark}, by)
    else:   # any other specification: a knowledge item of kind archived on it (or on the intent that holds it), because a new column would be a new template field
        holder = ident if found.kind in ("solution", "intent") else owner_scope
        knowledge_module.add(config, {"claim": f"{ident}: {mark} @ {stamp()}", "kind": "archived", "source": f"{by}:{today()}", "solution_ids": [holder], "perspective": by})
    if into:
        for intent in intents.discover(config):
            for name in ("intent.csv", "problems.csv", "ideals.csv", "solutions.csv", "implementations.csv", "metrics.csv"):
                path = intent.folder / name
                if not path.is_file():
                    continue
                header, rows, touched = read_header(path), read_csv(path), False
                for row in rows:
                    if row.get(rowedit.KINDS[found.kind][1]) == ident and found.kind != "intent":
                        continue
                    for column, value in list(row.items()):
                        tokens = [t.strip() for t in value.split(SEP) if t.strip()]
                        if (column.endswith(LINK_SUFFIXES) or column in LINK_COLUMNS) and ident in tokens:
                            row[column] = SEP.join(dict.fromkeys(into if t == ident else t for t in tokens))
                            touched = True
                if touched:
                    write_csv(path, header, rows)
    owner_intent = holder_intent(config, found) or (ident if found.kind == "intent" else None)
    scope = (into if into and found.kind == "solution" else None) or owner_intent
    if scope:
        record(config, scope, f"{'merged' if into else 'retired'} {found.kind} {ident}" + (f" into {into}" if into else "") + f": {why.strip()}", by)
        lines.append(f"  recorded why on {scope}")
    return lines, None


def override_selection(config: Config, solution: str, implementation: str, why: str, by: str = "person", apply: bool = False) -> Tuple[List[str], Optional[str]]:
    if not (by or "").strip() or by.strip().lower() == "ai":
        return [], "an override of the metric's choice is a person's: --by person, or --by NAME (a person's name)"
    found = rowedit.locate(config, solution)
    if found is None or found.kind != "solution":
        return [], f"{solution!r} is not a solution here"
    held = [i.get("implementation_id", "").split(":", 1)[-1] for i in registry.load(config).implementations if i.get("solution_id") == solution]
    listed = [t.strip() for t in (found.row.get("implementations") or "").split(SEP) if t.strip()] or held
    if implementation not in set(listed) | set(held):
        return [], (f"{implementation!r} is not an implementation of {solution}; known: {', '.join(sorted(set(listed) | set(held)))}" if (listed or held) else
                    f"{solution} has no implementation recorded yet, so there is nothing to choose between: record one with `esoi admit {solution} NAME --why TEXT`")
    try:   # what `esoi select` can run: the implementations the code declares for the solution
        import os
        from esoi.runtime.implementation_selection import selection_cascade, selection_registry
        declared = list(selection_cascade.names(solution, dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)})))
    except Exception:
        declared = []
    before = (found.row.get("selected") or "").strip()
    if before == implementation:
        return [f"{solution} already selects {implementation}; nothing to change"], None
    if apply and not why.strip():
        return [], "an override records why: pass --why TEXT"
    lines = [f"{'wrote' if apply else 'would override (add --apply and --why TEXT to write)'} {solution}: selected {before or '(none)'} -> {implementation}, the owner's choice over the metric's",
             f"  the metric may still show {before or 'another implementation'} ahead: `esoi select --promote {solution}` would propose switching back; keep the choice with `esoi specs set {solution} promotion proposal --by person`"]
    if apply:
        rowedit.write_changes(config, found, {"selected": implementation}, "person")
        scope = holder_intent(config, found)
        if scope:
            record(config, scope, f"owner override on {solution}: selected {implementation} over {before or 'the metric choice'}: {why.strip()}", by, "override")
            lines.append(f"  recorded why on {scope}")
        from esoi.optimization.leaderboard import selection_line
        lines.append("  " + selection_line.line(config, solution))   # the one answer every command now gives
        from esoi.optimization.leaderboard.selected_implementation import selected_implementation
        found_now = selected_implementation(config, solution)
        if found_now and found_now["id"] == implementation and found_now["note"]:   # chosen, but nothing runs it yet: a pending build, with the command that starts it
            lines.append((f"  recorded. Its code exists as the arm {found_now['arm_file']}; to make a call run it, declare it with `@implementation(\"{solution}\", \"{implementation}\")` and run `esoi specs sync`; until then the code runs {found_now['runs'] or 'nothing'}" if found_now.get("arm_file") else
                          f"  recorded. To make it run, add code: `esoi new implementation {solution} {implementation} --apply` (a dry run without --apply); until then the selection is a pending build, and the code runs {found_now['runs'] or 'nothing'}"))
    return lines, None


def override_finding(config: Config, code: str, key: str, why: str, by: str = "", apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """Waive one open finding as a recorded override: who (``--by``, a person's name, required), when and why. Refused without a name, by an AI, and for a code and key that no open finding names."""
    if not (by or "").strip():
        return [], "an override records who made it: pass --by NAME (a person's name); nothing is written without it"
    if by.strip().lower() == "ai":
        return [], "an override of a finding is a person's, never an AI's: --by NAME (a person's name)"
    from esoi.structure.structure_check import check as check_module
    bad, advisory, _, _ = check_module.check_reusing(config)   # groups whose inputs have not changed are replayed, so this is as fast as the last check
    if not any(line.startswith(code + " ") and key in line for line in bad + advisory):
        return [], (f"no open finding {code} names {key!r}: `esoi check --findings` lists the open ones, and each line starts with its code and the key to give here")
    path = config.structure / "waivers.csv"
    held = read_csv(path) if path.is_file() else []
    if any(r.get("rule") == code and r.get("path") == key for r in held):
        return [f"{code} {key} is already waived or overridden"], None
    if apply and not why.strip():
        return [], "an override records why: pass --why TEXT"
    reason = f"{today()}: {why.strip() or 'reason not given yet'}"
    lines = [f"{'wrote' if apply else 'would override (add --apply and --why TEXT to write)'} {code} {key} (by {by.strip()}): {reason}"]
    if apply:
        header = read_header(path) if path.is_file() else ["rule", "path", "reason"]
        if "by" not in header:
            header = header + ["by"]
        write_csv(path, header, [dict(r) for r in held] + [{"rule": code, "path": key, "reason": reason, "by": by.strip()}])
        top = next((i.intent_id for i in intents.discover(config) if i.is_top and i.intent_id), None)
        if top:
            record(config, top, f"overrode finding {code} {key}: {why.strip()}", by.strip(), "override")
            lines.append(f"  recorded on {top}; `esoi check` counts overridden findings")
    return lines, None


def overridden(config: Config) -> int:
    path = config.structure / "waivers.csv"
    return sum(1 for r in (read_csv(path) if path.is_file() else []) if (r.get("by") or "").strip())   # a waiver an owner made records who


def away(config: Config, owner: str, intent_id: str, until: str, why: str, apply: bool = False, stand_in: str = "") -> Tuple[List[str], Optional[str]]:
    found = next((i for i in intents.discover(config) if i.intent_id == intent_id), None)
    if found is None:
        return [], f"{intent_id!r} is not an intent here"
    note = ""
    if not owners_of(found):   # nobody is listed: the absence is still recorded for the person named
        note = f"warning: no owner listed; recorded for {owner} anyway ({intent_id} lists no owner, so nobody was checked); list owners with `esoi specs set {intent_id} owner NAME --by person` (a list is NAME;NAME)"
    elif owner not in owners_of(found) and not stand_in:
        return [], (f"{owner!r} is not an owner of {intent_id}; its owners: {', '.join(owners_of(found))}. To record who covers while an owner is away, name the owner and add `--stand-in NAME` "
                    f"(`esoi away OWNER --intent {intent_id} --until DATE --why TEXT --stand-in {owner} --apply`)")
    try:
        datetime.date.fromisoformat(until)
    except ValueError:
        return [], "--until is a date, YYYY-MM-DD"
    if apply and not why.strip():
        return [], "an absence records why: pass --why TEXT"
    lines = [f"{'recorded' if apply else 'would record (add --apply and --why TEXT)'}: {owner} is away from {intent_id} until {until}" + (f"; {stand_in} covers" if stand_in else "")]
    if note:
        lines.append(f"  note: {note}")
    if stand_in and stand_in not in owners_of(found):   # a stand-in need not be an owner: the acts of the absent owner go to them for the time
        lines.append(f"  {stand_in} is not an owner of {intent_id}; the acts for {owner} go to {stand_in} until {until} (a stand-in need not be an owner)")
    if apply:
        record(config, intent_id, f"{owner} until {until}: {why.strip()}" + (f" | stand-in {stand_in}" if stand_in else ""), owner, "away")
    return lines, None


def stand_ins(config: Config, intent_id: str) -> List[str]:
    """The people recorded as covering for an intent whose owner is away (the newest record of each owner counts)."""
    from esoi.understanding.solution_consideration import knowledge
    latest: Dict[str, str] = {}
    for item in knowledge.all_items(config):
        kind, body = knowledge.event_of(item)
        if kind == "away" and intent_id in item.get("solution_ids", []):
            who = body.partition(" until ")[0]
            latest[who] = body.partition(" | stand-in ")[2].strip()
    return [v for v in dict.fromkeys(latest.values()) if v]


def away_owners(config: Config, intent_id: str, on: Optional[str] = None) -> Dict[str, str]:
    """``{owner: back on date}`` for the owners of an intent that are away today (the newest record of each owner counts)."""
    from esoi.understanding.solution_consideration import knowledge
    day = on or today()
    latest: Dict[str, str] = {}
    for item in knowledge.all_items(config):
        from esoi.understanding.solution_consideration.knowledge import event_of
        kind, body = event_of(item)
        if intent_id in item.get("solution_ids", []) and kind == "away":
            who, _, rest = body.partition(" until ")
            latest[who] = rest.split(":", 1)[0].strip()
    return {w: u for w, u in latest.items() if u >= day}


def accept(config: Config, intent_id: str, why: str, by: str = "", apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """The owner accepts where a stopped flow stands (a loop limit reached, a budget used): the outcome becomes ``accepted``, the reason is recorded on the intent, and the run is not offered again."""
    from esoi.runtime.run_a_solution_flow import run_records
    if not (by or "").strip() or by.strip().lower() == "ai":
        return [], "accepting where a run stands is a person's decision: pass --by NAME (a person's name)"
    last = run_records.flow_record(intent_id, config.root)
    if not last or last.get("outcome") not in ("limit-reached", "budget-out", "budget-unmeasurable"):
        return [], f"the flow of {intent_id} has no stopped run to accept (its last outcome: {last.get('outcome', 'no run')}); `esoi next {intent_id}` says what is open"
    if apply and not why.strip():
        return [], "accepting records why: pass --why TEXT"
    from esoi.runtime.run_a_solution_flow import flow_run
    flow, _ = flow_run.flow_of(config, intent_id)
    every: List[str] = []

    def collect(steps):
        for st in steps or []:
            every.append(st.get("id", "?"))
            for part in ("then", "else", "do"):
                collect(st.get(part))
    collect((flow or {}).get("steps"))
    ran = {str(st.get("id", "")).split("@")[0] for st in last.get("steps", [])}
    not_run = [i for i in every if i not in ran]   # steps no run reached: said, so accepting is not mistaken for "nothing left"
    lines = [f"{'accepted' if apply else 'would accept (add --apply and --why TEXT)'} the flow of {intent_id} where it stands ({last['outcome']}; calls done: {', '.join(last.get('done', [])) or 'none'}; steps not run: {', '.join(not_run) or 'none'})",
             f"  accepting records on {intent_id}: the outcome `accepted`, who accepted ({by.strip() or 'NAME'}), why, and these steps as not run; the run is no longer offered"]
    if apply:
        run_records.write_flow_record(intent_id, dict(last, outcome="accepted", accepted_by=by.strip(), accepted_why=why.strip(), accepted_on=today()), config.root)
        scope = intent_id
        record(config, scope, f"accepted the flow of {intent_id} where it stood ({last['outcome']}; steps not run: {', '.join(not_run) or 'none'}): {why.strip()}", by.strip(), "override")
        lines.append(f"  recorded why on {scope}")
    return lines, None
