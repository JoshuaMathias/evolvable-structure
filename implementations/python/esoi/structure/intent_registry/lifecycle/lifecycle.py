"""What happens to a specification over time, each a dry run unless ``--apply``, each with its reason kept as knowledge on the specification or its intent:

* ``retire`` (``esoi retire ID --why TEXT [--into TARGET]``): a solution, intent, problem, ideal or metric is marked ``archived`` (a date and the reason; nothing is deleted). With ``--into`` it is a MERGE:
  every link to it in the other specifications (the ``*_ids`` columns and ``implements``) is pointed at the target, and the target gets a record of the merge. An archived intent is no longer
  offered as a candidate or counted as having no parent.
* ``override_selection`` (``esoi override SOLUTION --implementation NAME --why TEXT``): the owner chooses an implementation the metric did not select; ``selected`` is written, the override and who made it are
  recorded, and it holds until a person lifts it (``lift_override``, ``esoi override SOLUTION --lift --why TEXT``) or overrides again: later results only propose a switch. An AI is never recorded as
  the person (``who_writes.not_a_person``).
* ``override_finding`` (``esoi override-finding CODE KEY --why TEXT``): the owner overrides a check finding. It is a waiver recorded as an override (who, when, why; a person only, never an AI), and a record
  on the intent; ``esoi check`` counts the overridden findings.
* ``away`` (``esoi away OWNER --intent ID --until DATE --why TEXT``): an owner is unavailable until a date. The stand-in rule is in ``next_milestone.unavailable_act``: when every owner of an intent is away, the act
  goes to the owner of the parent intent, and when there is none it waits (deferred until the first owner is back); an AI never answers for an owner."""
from __future__ import annotations

import csv
import datetime
import re
import shlex
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import intents, registry, rowedit
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.place_intent import owners_of
from esoi.structure.intent_registry.specs import is_archived, retired_ways
from esoi.structure.intent_registry.tables import SEP, read_csv, read_header, write_csv
from esoi.structure.intent_registry.who_writes import agent_variable, not_a_person

LINK_SUFFIXES = ("_ids",)
LINK_COLUMNS = ("implements", "selected", "authoritative_metric_id", "specializes", "adopts")
NAMED_IN = ("formula", "parameters", "cascading_conditionals", "origin")      # text that names a specification by its id among other words
LINKED_FILES = ("intent.csv", "problems.csv", "ideals.csv", "solutions.csv", "implementations.csv", "metrics.csv", "applied_solutions.csv", "knowledge.csv")


def links_in(column: str, value: str, ident: str) -> bool:
    """Whether a cell links to the specification ``ident``."""
    if column.endswith(LINK_SUFFIXES) or column in LINK_COLUMNS:
        return ident in [t.strip() for t in value.split(SEP)]
    return column in NAMED_IN and bool(whole(ident).search(value))


def whole(ident: str) -> "re.Pattern[str]":
    """``ident`` where it stands as an id of its own, and not as a part of a longer one."""
    return re.compile(rf"(?<![\w-]){re.escape(ident)}(?![\w-])")


def repointed(column: str, value: str, ident: str, into: str) -> str:
    if column in NAMED_IN:
        return whole(ident).sub(into, value)
    return SEP.join(dict.fromkeys(into if t == ident else t for t in (t.strip() for t in value.split(SEP)) if t))


def links_to(config: Config, found: rowedit.Located, ident: str) -> List[Tuple[str, str, str]]:
    """``(file, the id of its row, column)`` of every cell of the project's specifications, applied solutions and knowledge that links to ``ident``. An item of knowledge that records what happened to
    ``ident`` itself (its retirement, an override) stays with it."""
    from esoi.understanding.solution_consideration import knowledge as knowledge_module
    out: List[Tuple[str, str, str]] = []
    for path in dict.fromkeys(folder / name for _, folder in intents.folders(config) for name in LINKED_FILES if (folder / name).is_file()):
        for row in read_csv(path):
            if row.get(rowedit.KINDS[found.kind][1]) == ident or (row.get("knowledge_id") and row.get("kind") in knowledge_module.EVENT_KINDS):
                continue
            out += [(str(path), next((row[c] for c in row if c.endswith("_id") and row[c]), "?"), column) for column, value in row.items() if links_in(column, value, ident)]
    return out


def today() -> str:
    return datetime.date.today().isoformat()


def stamp() -> str:
    return datetime.datetime.now().isoformat(timespec="seconds")


def record(config: Config, intent_id: str, claim: str, by: str, kind: str = "lesson", through: str = "") -> str:
    """Keep what was decided as knowledge on an intent; its id."""
    from esoi.understanding.solution_consideration import knowledge
    ident, _ = knowledge.add(config, {"claim": f"{claim} @ {stamp()}", "kind": kind, "source": f"person:{by}, {today()}{through}", "solution_ids": [intent_id], "perspective": by})
    if kind == "override":
        knowledge.close_replaced(config)
    return ident


def absences(config: Config, intent_id: str) -> Dict[str, Dict[str, str]]:
    """``{owner: {until, stand_in, may_choose}}`` from the newest absence recorded for each owner of an intent, past ones too; ``may_choose`` is ``yes`` when the owner let the stand-in choose the way in use."""
    from esoi.understanding.solution_consideration import knowledge
    latest: Dict[str, Dict[str, str]] = {}
    for item in knowledge.all_items(config):
        kind, body = knowledge.event_of(item)
        if kind == "away" and intent_id in item.get("solution_ids", []):
            who, _, rest = body.partition(" until ")
            stand, _, limit = rest.partition(" | stand-in ")[2].partition(MAY_CHOOSE)
            latest[who] = {"until": rest.split(":", 1)[0].strip(), "stand_in": stand.strip(), "may_choose": "yes" if MAY_CHOOSE in rest else ""}
    return latest


MAY_CHOOSE = " | may choose"   # the end of an absence whose stand-in may also choose the way in use


def cover_in_words(found: Dict[str, str]) -> str:
    """Who covers for an owner and until when, as the pages and the commands say it."""
    return f"away until {found['until']}" + (f"; {found['stand_in']} covers until then{' and may choose the way in use' if found['may_choose'] else ''}" if found["stand_in"] else "")


def deciders(config: Config, intent_id: Optional[str]):
    """``(the intent whose owners decide for this one, its owners, the owners above them)``: the nearest intent that lists an owner, then the nearest above that one."""
    tree = {i.intent_id: i for i in intents.discover(config)}

    def nearest(at):
        seen = set()
        while at is not None and not owners_of(at) and at.intent_id not in seen:
            seen.add(at.intent_id)
            at = tree.get(at.parent)
        return at
    at = nearest(tree.get(intent_id or ""))
    above = nearest(tree.get(at.parent)) if at is not None and at.parent else None
    return at, owners_of(at) if at is not None else [], owners_of(above) if above is not None else []


def not_theirs(config: Config, intent_id: Optional[str], by: str) -> str:
    """Why ``by`` may not choose which way an intent's solutions use, or an empty string: the owners decide, and while one is away a stand-in whom that owner let choose. With no owner on the
    intent, the nearest intent above that lists one counts; with none anywhere, nobody is refused. ``esoi override``, ``--lift`` and ``esoi reply`` all ask here. Names are compared, not verified."""
    at, listed, _ = deciders(config, intent_id)
    said = by.strip().casefold()
    if not listed or said in [o.casefold() for o in listed]:
        return ""
    gone = {who: found for who, found in absences(config, at.intent_id).items() if found["until"] >= today()}
    covers = [who for who, found in gone.items() if found["stand_in"].casefold() == said]
    if any(gone[who]["may_choose"] for who in covers):
        return ""
    owner = ", ".join(listed)
    if covers:
        return (f"that choice is the owner's: {owner} (owner only); {by} covers until {gone[covers[0]]['until']}, for everything else. The owner can hand it over: "
                f"`esoi away {covers[0]!r} --intent {at.intent_id} --until {gone[covers[0]]['until']} --stand-in {by!r} --may-choose --why TEXT --apply`")
    return (f"say who decides with --by NAME: the owner of {at.intent_id} is {owner}" if said in ("", "person") else f"{by!r} does not decide here: the owner of {at.intent_id} decides ({owner})")


def holder_intent(config: Config, found) -> Optional[str]:
    held = next((i for i in intents.discover(config) if i.folder == found.folder and i.intent_id), None)
    return held.intent_id if held else None


def way_in_use(config: Config, found) -> str:
    """The solution that uses an implementation now, or blank."""
    sid = found.row.get("solution_id", "")
    from esoi.optimization.leaderboard.arm_selection import chosen_name
    loaded = registry.load(config)
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == sid), {})
    return sid if chosen_name(row, loaded) == (found.row.get("implementation_id") or "").split(":", 1)[-1] else ""


def retire(config: Config, ident: str, why: str, into: str = "", by: str = "person", apply: bool = False, ends: bool = False) -> Tuple[List[str], Optional[str]]:
    """``ends``: somebody stops what they do themselves, so a way in use can end before another is chosen."""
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
    used_by = way_in_use(config, found) if found.kind == "implementation" else ""
    if used_by and not into and not ends:      # what everybody goes on using can't be gone: another is chosen first
        others = [i.get("implementation_id", "").split(":", 1)[-1] for i in registry.load(config).implementations if i.get("solution_id") == used_by and i.get("implementation_id") != ident and not is_archived(i)]
        return [], (f"not retired: {ident} is the way in use for {used_by}. " +
                    (f"Choose another first: `esoi override {used_by} --implementation {others[0] if len(others) == 1 else 'NAME'} --why TEXT --by NAME --apply`" + (f" (there: {', '.join(others)})" if len(others) > 1 else "")
                     if others else f"There is no other: add one with `esoi new implementation {used_by} \"WORDS\" --apply`") + f", or say that none is in use: `esoi specs set {used_by} selected \"\"`. Then retire it")
    if apply and not why.strip():
        return [], "a retirement records why: pass --why TEXT"
    mark = f"{today()}: " + (f"merged into {into}; " if into else "retired; ") + (why.strip() or "reason not given yet")
    lines = [f"{'Retired' if apply else 'Would retire (add --apply and --why TEXT to write)'} {found.kind} {ident}: archived = {mark}" + ("" if found.kind == "implementation" else " (kept as a knowledge item of kind archived, not a column)")]
    links = links_to(config, found, ident)
    if into:
        lines += [f"  Repoint {c} of {k} in {pathname.split('/')[-2]}/{pathname.split('/')[-1]}: {ident} -> {into}" for pathname, k, c in links] or ["  Nothing else links to it"]
        if found.kind == "solution":   # what the solution carries: its implementations, metrics and cases, and what happens to each
            held = registry.load(config)
            impls = [i.get("implementation_id", "") for i in held.implementations if i.get("solution_id") == ident]
            metrics = [m.get("metric_id", "") for m in held.metrics if ident in [t.strip() for t in (m.get("solution_ids") or "").split(SEP)]]
            for impl in impls:
                lines.append(f"  Implementation {impl}: stays with the retired {ident} (kept archived with it); move it to {into}: `esoi specs set {impl} solution_id {into} --by person`; or retire it too: `esoi retire {impl} --why TEXT --apply`")
            for metric in metrics:
                lines.append(f"  Metric {metric}: moved to {into} by the merge (listed above); if {into} already has a metric that measures the same thing, merge them: `esoi retire {metric} --into METRIC_ID --why TEXT --apply`")
            from esoi.optimization.leaderboard import arm_selection
            try:
                comps = sorted({c for m in held.metrics if m.get("metric_id") in metrics for c, _ in arm_selection.harness_arms(config, m.get("command", ""))})
            except Exception:
                comps = []
            for comp in comps:
                lines.append(f"  Cases of {comp}: kept in evaluation/components/{comp}/ (nothing is moved or deleted); decide whether {into}'s metric uses them: `esoi specs set METRIC_ID metric_command \"esoi run {comp} --impl NAME\" --by person`")
            if not (impls or metrics or comps):
                lines.append(f"  {ident} carries no implementations, metrics or cases of its own")
    if not into:   # nothing is repointed: say every specification that still lists it, so no link dangles unseen
        lines += [f"  Still listed by {k} in {c}: `esoi specs set {k} {c} \"LIST WITHOUT {ident}\" --by person`, or merge instead with `esoi retire {ident} --into OTHER --why TEXT --apply`" for _, k, c in links]
    if not apply:
        return lines, None
    from esoi.structure.intent_registry import corrections as corrections_module
    corrections_module.event(config, ident, found.kind, "(retired)", "", into or "", by, "retire")
    owner_scope = holder_intent(config, found) or (ident if found.kind == "intent" else None)
    if found.kind == "implementation":   # an implementation already has the column (the one place a retirement is a field)
        rowedit.write_changes(config, found, {"archived": mark}, by)
        from esoi.optimization.leaderboard import ways_side_by_side
        ways_side_by_side.settle(config, str(found.row.get("solution_id") or ident.split(":", 1)[0]), ident.split(":", 1)[-1], why)
        if used_by:      # merged: what takes its place is in use now
            rowedit.write_changes(config, rowedit.locate(config, used_by), {"selected": into.split(":", 1)[-1], "selected_by": f"chosen {today()}: {ident} was merged into {into}: {why.strip()}" if into else ""}, by)
    else:   # any other specification: a knowledge item of kind archived on it (or on the intent that holds it), because a new column would be a new template field
        holder = ident if found.kind in ("solution", "intent") else owner_scope
        if found.kind == "solution":
            from esoi.structure.intent_registry.review_the_impact_of_a_change import rests_on
            lines += [f"  {sid} uses it, and is asked to look again: `esoi next {sid}`" for sid in rests_on.ask_users(config, ident, f"it was {'merged into ' + into if into else 'retired'}: {why.strip()}", by)]
        knowledge_module.add(config, {"claim": f"{ident}: {mark} @ {stamp()}", "kind": "archived", "source": f"{by}:{today()}", "solution_ids": [holder], "perspective": by})
    for pathname in dict.fromkeys(name for name, _, _ in links) if into else ():
        header, rows = read_header(Path(pathname)), read_csv(Path(pathname))
        for row in rows:
            if row.get(rowedit.KINDS[found.kind][1]) != ident or found.kind == "intent":
                row.update({column: repointed(column, value, ident, into) for column, value in row.items() if links_in(column, value, ident)})
        write_csv(Path(pathname), header, rows)
    owner_intent = holder_intent(config, found) or (ident if found.kind == "intent" else None)
    scope = (into if into and found.kind == "solution" else None) or owner_intent
    if scope:
        record(config, scope, f"{'merged' if into else 'retired'} {found.kind} {ident}" + (f" into {into}" if into else "") + f": {why.strip()}", by, through=", written down by an AI agent" if agent_variable() and by not in ("person", "ai") else "")
        lines.append(f"  Recorded why on {scope}")
    return lines, None


def take_up(config: Config, ident: str, why: str, by: str) -> None:
    """Let a retired specification count again. The record of its retirement stays, with its reason, and says that it holds no longer."""
    from esoi.structure.intent_registry import corrections
    from esoi.understanding.solution_consideration import knowledge
    found = rowedit.locate(config, ident)
    if found.kind == "implementation":
        rowedit.write_changes(config, found, {"archived": ""}, "person")
    corrections.event(config, ident, found.kind, "(taken up)", "", "", by, "take-up")
    ended = [r["knowledge_id"] for r in knowledge.rows(config) if (r.get("status") or "active") == "active" and str(r.get("claim")).startswith((f"retired {found.kind} {ident}: ", f"{ident}: "))]
    now = record(config, holder_intent(config, found) or ident, f"taken up again: {found.kind} {ident}: {why.strip()}", by)
    knowledge.supersede(config, dict.fromkeys(ended, now))


def named(by: str) -> str:
    """The name of who decided as a sentence says it."""
    return "a person (no name given)" if by.strip().lower() in ("", "person") else by.strip()


def of_another_owner(config: Config, scope: Optional[str], held: Optional[Dict[str, str]], by: str, agreed_by: str = "") -> str:
    """Whose choice holds, when it is another owner's than ``by`` and that owner has not agreed; blank when ``by`` may change it: their own, no owner's, agreed, that owner's stand-in, or an owner
    of the intent above, who settles what the owners here can't."""
    at, listed, above = deciders(config, scope)
    said, whose = by.strip().casefold(), (held or {}).get("by", "").strip()
    here, over = [o.casefold() for o in listed], [o.casefold() for o in above]
    if not whose or whose.casefold() == said or whose.casefold() not in here + over or whose.casefold() in [n.strip().casefold() for n in re.split("[,;]", agreed_by)]:
        return ""
    if said in over and whose.casefold() not in over:
        return ""
    gone = {who.casefold(): found for who, found in absences(config, at.intent_id).items() if found["until"] >= today()}
    cover = gone.get(whose.casefold())
    return "" if cover and cover["may_choose"] and cover["stand_in"].casefold() == said else whose


def how_they_agree(config: Config, scope: Optional[str], whose: str, command: str) -> str:
    """How two owners who chose differently settle it, with the command that ends in ``--apply``."""
    above = [o for o in deciders(config, scope)[2] if o.casefold() != whose.casefold()]
    return f"{whose} has to agree. Once {whose} does: `{command} --agreed-by {shlex.quote(whose)} --apply`" + (f". If they can't agree, the owner of the intent above decides, with --by: {', '.join(above)}" if above else "")


def hold_beside(config: Config, found, solution: str, implementation: str, why: str, by: str, apply: bool, held: Dict[str, str], whose: str) -> List[str]:
    """Another owner's choice stands: record this one beside it, change nothing that runs, and say who chose what."""
    from esoi.optimization.leaderboard.selected_implementation import DIFFERS
    scope = holder_intent(config, found) or solution
    command = f"esoi override {solution} --implementation {implementation} --why TEXT --by {shlex.quote(by)}"
    if apply:
        record(config, scope, f"{DIFFERS} {solution}: selected {implementation} over {held['id']}: {why.strip()}", by, "override", ", written down by an AI agent" if agent_variable() else "")
    return [f"not changed: {solution} stays on {held['id']}. {held['by']} chose {held['id']} (“{held['why']}”), and {named(by)} chooses {implementation}" + (f" (“{why.strip()}”)" if why.strip() else ""),
            f"  {how_they_agree(config, scope, whose, command)}",
            f"  {'recorded' if apply else 'with --apply and --why TEXT it is recorded'} beside the other choice, and `esoi next {scope}` shows both"]


def override_selection(config: Config, solution: str, implementation: str, why: str, by: str = "person", apply: bool = False, agreed_by: str = "", look: str = "") -> Tuple[List[str], Optional[str]]:
    if refused := not_a_person(by):
        return [], f"an override of the metric's choice is a person's: {refused}"
    if not implementation:
        return [], "say which one: --implementation NAME (or --lift, to end the choice that holds)"
    from esoi.optimization.leaderboard import closed_answers
    if look and closed_answers.one_day(look) is None:
        return [], f"--look takes a day as YYYY-MM-DD, such as 2027-01-31, not {look!r}"
    found = rowedit.locate(config, solution)
    if found is None or found.kind != "solution":
        return [], f"{solution!r} is not a solution here"
    from esoi.optimization.leaderboard.selected_implementation import DIFFERS, RESTART, code_names, differing, recorded_override
    scope, open_here = holder_intent(config, found), differing(config).get(solution)
    settles = bool(open_here) and by.strip().casefold() in [o.casefold() for o in deciders(config, scope)[2]]   # the owners here chose differently: an owner of the intent above settles it
    if (refused := not_theirs(config, scope, by)) and not settles:
        return [], refused
    loaded = registry.load(config)
    ended = next((str(i["archived"]) for i in loaded.implementations if i.get("implementation_id") == f"{solution}:{implementation}" and is_archived(i)), "")
    try:   # what `esoi select` can run: the implementations the code declares for the solution
        import os
        from esoi.runtime.implementation_selection import selection_cascade, selection_registry
        declared = list(selection_cascade.names(solution, dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)})))
    except Exception:
        declared = []
    before = (found.row.get("selected") or "").strip()
    from esoi.optimization.leaderboard.selected_implementation import standing_override
    from esoi.optimization.keep_metric_record import understood
    from esoi.optimization.leaderboard import decided, noted_by_hand, noted_standing, way_in_use
    from esoi.structure.library_adoption import written_for_a_person
    known = noted_standing.crossed_since(config, loaded, solution, implementation)   # a harm noted since: choosing this way again answers it, and what was answered before stays answered
    answered = noted_standing.crossed_since(config, loaded, solution, implementation, every=True)
    against = way_in_use.known_to(config, loaded, solution, implementation) if (now := way_in_use.way_in_use(config, loaded, solution)).open or now.proposed else ""      # and so it does what the results propose instead
    held_by = standing_override(config, solution, before.split(":", 1)[-1])
    barred = decided.passes_over(config, loaded, found.row, implementation)
    rests, was = decided.rested_on(config, loaded, solution), found.row.get("selected_by") or ""
    moved_on = bool(held_by and rests and rests not in was)      # the results are no longer those that were decided on, so the same choice is a new decision
    if before == implementation and open_here and any(o["by"].casefold() == by.strip().casefold() for o in open_here["others"]):   # who differed now chooses the same way
        if apply:
            record(config, scope or solution, f"{DIFFERS} {solution}: selected {implementation} over {before}: {why.strip() or 'agreed'}", by, "override", ", written down by an AI agent" if agent_variable() else "")
        return [f"{solution} stays on {implementation}: {named(by)} {'now agrees' if apply else 'would agree (add --apply to write)'} with {open_here['holds']['by']}"], None
    if before == implementation and settles:
        held_by = None   # settled for the way in use: written as a decision of its own
    elif before == implementation and not ended and (not why.strip() or held_by and not moved_on and not known and not now.open and not look and not now.day and " ".join(why.split()) == " ".join(held_by["why"].split())):      # another reason, or another day to look, is a decision of its own
        return [f"{solution} already selects {implementation}; nothing to change" + ("" if held_by and not moved_on else " (add --why TEXT and --apply to keep it on the results there are now)")], None
    if apply and not why.strip():
        return [], "an override records why: pass --why TEXT"
    if held_by and not same_way(held_by["id"], implementation) and (whose := of_another_owner(config, scope, held_by, by, agreed_by)):
        return hold_beside(config, found, solution, implementation, why, by, apply, held_by, whose), None
    with_whom = f", agreed by {agreed_by.strip()}" if agreed_by.strip() else ""
    moved = f"selected {before or '(none)'} -> {implementation}" if before != implementation else f"stays on {implementation}"
    open_day = noted_by_hand.day_to_look(config, solution)
    told = [f"The day to look{f', in place of {open_day}' if open_day and str(open_day) != look else ''}: {told}"] if (told := understood.day_said_back(closed_answers.one_day(look))) else [*([f"The day that was set before, {open_day}, {'is closed' if apply else 'would be closed'}: this decision answers it"] if open_day else []),
            f"To look at it again on a day (none is read from the reason): `esoi answer {solution} --look YYYY-MM-DD --apply`"]
    lines = [f"{'Wrote' if apply else 'Would override (add --apply and --why TEXT to write)'} {solution}: {moved}, chosen by {named(by)}{with_whom}",
             *(f"  {line}" for line in told),
             f"  It holds until a person lifts it (`esoi override {solution} --lift --why TEXT --apply`): later results only propose a switch, and show this reason"]
    back = [f"{implementation} was ruled out ({ended.rstrip('.')}). This choice takes it up again, and what was said then stays with it"] if ended else []
    lines += [f"  {line}" for line in back]
    if known:
        lines.append(f"  {noted_standing.KNOWING}{'; '.join(known)}")
    warned = [f"Beware: {implementation} {barred}. So its own metric says that it may not be adopted, whatever its result, and this decision {'puts' if apply else 'would put'} it in use all the same{', and says so' if apply else ''}"] if barred else []
    if unkept := decided.not_kept(config, loaded, solution, implementation):
        warned.append(unkept)
    lines += [f"  {line}" for line in warned]
    if noted := noted_standing.comparison(config, solution, loaded):
        lines.append(f"  The results noted by hand: {noted.verdict.text}")
    if apply:
        through = ", written down by an AI agent" if agent_variable() else ""
        if ended:
            take_up(config, f"{solution}:{implementation}", why, by)
        rowedit.write_changes(config, found, {"selected": implementation, "selected_by": f"chosen {today()} by {named(by)}{with_whom}{through}: {why.strip()}" + (f"; {rests}" if rests else "") + (f"; {against}" if against else "") + (f"; {decided.ALTHOUGH}{barred}" if barred else "") + (f"; {noted_standing.KNOWING}{'; '.join(answered)}" if answered else "")}, "person")
        scope = holder_intent(config, found) or solution
        record(config, scope, f"owner override on {solution}: selected {implementation}{f' over {before}' if before else ''}: {why.strip()}{f' [{rests}]' if rests else ''}", by, "override", through)      # the next decision writes another ``selected_by``, and this line stays
        understood.set_day(config, solution, look, by)
        lines.append(f"  Recorded why on {scope}" + (f", as the decision of {by}, written down by an AI agent" if through else ""))
        from esoi.optimization.leaderboard import selection_line
        from esoi.runtime.implementation_selection import selection_cascade
        selection_cascade.forget(config.root)   # so that the line below reads the selection just written
        if written_for_a_person.reads(config):
            title = next((i.get("name") or implementation for i in loaded.implementations if i.get("implementation_id") == f"{solution}:{implementation}"), implementation)
            return [*written_for_a_person.chosen(solution, title, why, "; ".join(known)), *warned, *back, *told], None
        lines.append("  " + selection_line.line(config, solution))   # the one answer every command now gives
        from esoi.optimization.leaderboard.selected_implementation import if_the_count_is_wrong, in_words, selected_implementation
        if before != implementation and (correct := if_the_count_is_wrong(loaded, solution)):
            lines.append(f"  {correct}")
        found_now = selected_implementation(config, solution)
        if found_now and found_now["runs"] and before != implementation:
            lines.append(f"  {RESTART}")
        if found_now and found_now["id"] == implementation and found_now["note"] and not in_words(config, solution, implementation, loaded):   # chosen, but nothing runs it yet: a pending build, with the command that starts it
            lines.append((f"  recorded. Its code exists as the arm {found_now['arm_file']}; to make a call run it, declare it with `@implementation(\"{solution}\", \"{implementation}\")` and run `esoi specs sync`; until then {'a call runs ' + found_now['runs'] if found_now['runs'] else 'a call fails'}" if found_now.get("arm_file") else
                          f"  recorded. To make it run, add code: `esoi new implementation {solution} {implementation} --apply` (a dry run without --apply); until then the selection is a pending build, and {'a call runs ' + found_now['runs'] if found_now['runs'] else 'a call fails'}"))
    return lines, None


def same_way(one: str, other: str) -> bool:
    from esoi.optimization.leaderboard.selected_implementation import same
    return same(one, other)


def rule_out(config: Config, solution: str, wanted: List[Tuple[str, str]], by: str = "person", apply: bool = False, instead: bool = False, ends: bool = False) -> Tuple[List[str], Optional[str]]:
    """Keep that ways of a solution were ruled out, ``(way, why)`` each: the implementation is retired, so ``esoi find`` and the pages say it, and nothing chooses it. ``instead``: another is
    chosen in the same command."""
    if refused := not_a_person(by):
        return [], f"ruling something out is a person's: {refused}"
    if refused := not_theirs(config, holder_intent(config, rowedit.locate(config, solution)), by):
        return [], refused
    if unsaid := [way for way, reason in wanted if not reason]:
        return [], f"say why {unsaid[0]} was ruled out: --ruled-out \"WHAT: WHY\""
    lines: List[str] = []
    for way, reason in wanted:
        found = rowedit.locate(config, f"{solution}:{way}")
        if found is None:
            return lines, f"{way} is only in the code of {solution}, so nothing can be kept about it yet: `esoi specs sync` writes it down"
        if is_archived(found.row):
            lines.append(f"{way} is ruled out already ({found.row['archived']})")
            continue
        if way_in_use(config, found) and not (instead and not apply or ends):
            return lines, f"{way} is the way in use for {solution}. Choose another in the same command: `esoi override {solution} --implementation NAME --why TEXT --ruled-out \"{way}: WHY\" --apply`"
        if apply:
            _, error = retire(config, found.ident, reason, by=by, apply=True, ends=ends)
            if error:
                return lines, error
        lines.append(f"{'Ruled out' if apply else 'Would rule out (add --apply to write)'} for {solution}: {found.row.get('name') or way}, because: {reason}")
    if apply:
        lines.append("  `esoi find` and esoi/README.md say so from now on" + (" (the page after `esoi check --write-docs`)" if config.has_code else ""))
    return lines, None


def lift_override(config: Config, solution: str, why: str, by: str = "person", apply: bool = False, agreed_by: str = "") -> Tuple[List[str], Optional[str]]:
    """End a person's override, so that the results count again: of a program they choose, and of what people noted by hand they only propose. What is selected stays until then."""
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.optimization.leaderboard.noted_standing import TAKEN_BACK
    from esoi.optimization.leaderboard.selected_implementation import LIFTED, differing, standing_override
    from esoi.optimization.leaderboard.arm_selection import chosen_name
    if refused := not_a_person(by):
        return [], f"lifting an override is a person's: {refused}"
    found = rowedit.locate(config, solution)
    if found is None or found.kind != "solution":
        return [], f"{solution!r} is not a solution here"
    scope = holder_intent(config, found)
    held = standing_override(config, solution, chosen_name(found.row, registry.load(config)))
    settles = solution in differing(config) and by.strip().casefold() in [o.casefold() for o in deciders(config, scope)[2]]
    if (refused := not_theirs(config, scope, by)) and not settles:
        return [], refused
    if held is None:
        return [f"No override holds on {solution}; nothing to lift"], None
    if whose := of_another_owner(config, scope, held, by, agreed_by):
        return [], f"{whose} chose {held['id']} (“{held['why']}”), so it is not lifted by {named(by)} alone. {how_they_agree(config, scope, whose, f'esoi override {solution} --lift --why TEXT --by {shlex.quote(by)}')}"
    if apply and not why.strip():
        return [], "lifting an override records why: pass --why TEXT"
    lines = [f"{'Lifted' if apply else 'Would lift (add --apply and --why TEXT to write)'} the override of {solution}: {held['by'] or 'a person'} chose {held['id']} (“{held['why']}”)",
             f"  {held['id']} stays selected until " + ("a person chooses another: results noted by hand only propose one, and `esoi next` asks" if noted_by_hand.joined(config, solution) else f"the results choose another: `esoi select --promote {solution}`")]
    if apply:
        rowedit.write_changes(config, found, {"selected_by": "; ".join(t for t in ((found.row.get("selected_by") or "").strip(), f"{TAKEN_BACK}{today()}, lifted by {named(by)}: {why.strip()}") if t)}, "person")
        record(config, holder_intent(config, found) or solution, f"{LIFTED.format(solution)} {why.strip()}", by, "override", ", written down by an AI agent" if agent_variable() else "")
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
    lines = [f"{'Wrote' if apply else 'Would override (add --apply and --why TEXT to write)'} {code} {key} (by {by.strip()}): {reason}"]
    if apply:
        header = read_header(path) if path.is_file() else ["rule", "path", "reason"]
        if "by" not in header:
            header = header + ["by"]
        write_csv(path, header, [dict(r) for r in held] + [{"rule": code, "path": key, "reason": reason, "by": by.strip()}])
        top = next((i.intent_id for i in intents.discover(config) if i.is_top and i.intent_id), None)
        if top:
            record(config, top, f"overrode finding {code} {key}: {why.strip()}", by.strip(), "override")
            lines.append(f"  Recorded on {top}; `esoi check` counts overridden findings")
    return lines, None


def overridden(config: Config) -> int:
    path = config.structure / "waivers.csv"
    return sum(1 for r in (read_csv(path) if path.is_file() else []) if (r.get("by") or "").strip())   # a waiver an owner made records who


def away(config: Config, owner: str, intent_id: str, until: str, why: str, apply: bool = False, stand_in: str = "", may_choose: bool = False) -> Tuple[List[str], Optional[str]]:
    found = next((i for i in intents.discover(config) if i.intent_id == intent_id), None)
    if found is None:
        return [], intents.unknown(config, intent_id)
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
    if may_choose and not stand_in:
        return [], "--may-choose says what the stand-in may do: name them with --stand-in NAME"
    lines = [f"{'Recorded' if apply else 'Would record (add --apply and --why TEXT)'}: {owner} is away from {intent_id} until {until}" + (f"; {stand_in} covers" if stand_in else "")]
    if stand_in:
        lines.append(f"  {stand_in} may {'also' if may_choose else 'not'} choose which way is used (`esoi override`)" + ("" if may_choose else f": that waits for {owner}, or add --may-choose"))
    if note:
        lines.append(f"  Note: {note}")
    if stand_in and stand_in not in owners_of(found):   # a stand-in need not be an owner: the acts of the absent owner go to them for the time
        lines.append(f"  {stand_in} is not an owner of {intent_id}; the acts for {owner} go to {stand_in} until {until} (a stand-in need not be an owner)")
    if apply:
        record(config, intent_id, f"{owner} until {until}: {why.strip()}" + (f" | stand-in {stand_in}{MAY_CHOOSE if may_choose else ''}" if stand_in else ""), owner, "away")
    return lines, None


def stand_ins(config: Config, intent_id: str) -> List[str]:
    """The people recorded as covering for an intent whose owner is away (the newest record of each owner counts)."""
    return [v for v in dict.fromkeys(found["stand_in"] for found in absences(config, intent_id).values()) if v]


def away_owners(config: Config, intent_id: str, on: Optional[str] = None) -> Dict[str, str]:
    """``{owner: back on date}`` for the owners of an intent that are away today (the newest record of each owner counts)."""
    return {who: found["until"] for who, found in absences(config, intent_id).items() if found["until"] >= (on or today())}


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
    lines = [f"{'Accepted' if apply else 'Would accept (add --apply and --why TEXT)'} the flow of {intent_id} where it stands ({last['outcome']}; calls done: {', '.join(last.get('done', [])) or 'none'}; steps not run: {', '.join(not_run) or 'none'})",
             f"  Accepting records on {intent_id}: the outcome `accepted`, who accepted ({by.strip() or 'NAME'}), why, and these steps as not run; the run is no longer offered"]
    if apply:
        run_records.write_flow_record(intent_id, dict(last, outcome="accepted", accepted_by=by.strip(), accepted_why=why.strip(), accepted_on=today()), config.root)
        scope = intent_id
        record(config, scope, f"accepted the flow of {intent_id} where it stood ({last['outcome']}; steps not run: {', '.join(not_run) or 'none'}): {why.strip()}", by.strip(), "override")
        lines.append(f"  Recorded why on {scope}")
    return lines, None
