"""``esoi place CHILD --solution ID [--apply] [--replace]``: connect an intent in a folder below another to the solution of that parent it helps carry out, by setting its
``implements``. A dry run unless ``--apply``: it prints the before and after. It refuses a solution that is not one of the parent intent's solutions (the error lists the valid ids), an
intent with no parent, and an intent that is already placed unless ``--replace``. The write is the one ``esoi specs set`` makes (``rowedit.write_changes``, by a person)."""
from __future__ import annotations

import datetime
from typing import Any, Dict, List, Optional, Tuple

from esoi.terminal_text import failure
from esoi.structure.intent_registry import intents, registry, rowedit
from esoi.structure.intent_registry.config import Config


CONFIRMATION = " implements "   # a confirmation is a knowledge item on the intent: "<child> implements <solution>", from the owner who gave it


def owners_of(intent) -> List[str]:
    """The owners an intent lists (``a;b``); any one of them may confirm."""
    return [o.strip() for o in (intent.row.get("owner") or "").split(";") if o.strip()]


def confirmations(config: Config, child: str) -> Dict[str, str]:
    """``{owner: the solution that owner confirmed}`` for an intent, read from its knowledge items (the newest answer of each owner)."""
    from esoi.understanding.solution_consideration import knowledge
    found: Dict[str, str] = {}
    for item in sorted(knowledge.all_items(config), key=lambda i: str(i.get("recorded", ""))):
        claim = str(item.get("claim", ""))
        if child in item.get("solution_ids", []) and claim.startswith(child + CONFIRMATION) and item.get("perspective"):
            answer = claim[len(child + CONFIRMATION):]
            found[str(item["perspective"])] = (answer.rpartition(" @ ")[0] or answer).strip()
    return found


def record_confirmation(config: Config, child: str, solution: str, by: str) -> None:
    from esoi.understanding.solution_consideration import knowledge
    stamp = datetime.datetime.now().isoformat(timespec="microseconds")   # the stamp keeps a repeated answer a new entry, so the order of answers is kept
    knowledge.add(config, {"claim": f"{child}{CONFIRMATION}{solution} @ {stamp}", "kind": "perspective", "source": f"person:{by}, {datetime.date.today().isoformat()}",
                           "solution_ids": [child], "perspective": by})


def stand_alone(config: Config, intent, apply: bool, by: str) -> Tuple[List[str], Optional[str]]:
    """``esoi place CHILD --solution none``: an equal with no parent, so that the owner of the intent whose folder it lies in decides nothing for it. Its own owners say so."""
    if intent.is_top:
        return [f"{intent.intent_id} has no parent already; nothing to change"], None
    owners = owners_of(intent)
    if owners and by not in owners:
        return [], f"whether {intent.intent_id} stands on its own is for its owners to say: --by {' or --by '.join(owners)}"
    if apply:
        rowedit.write_changes(config, rowedit.locate(config, intent.intent_id), {"implements": intents.NO_PARENT}, "person")
    return [f"{'Wrote' if apply else 'Would change (add --apply to write)'} {intent.intent_id}: an equal of {intent.parent}, with no parent; its own owners decide ({', '.join(owners) or 'none is listed'})"], None


def plan(config: Config, child: str, solution: str, apply: bool = False, replace: bool = False, by: str = "", agreed_by: str = "") -> Tuple[List[str], Optional[str]]:
    """``(the lines to print, the error or None)``; with ``apply`` the row is written."""
    found = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
    intent = found.get(child)
    if intent is None:
        return [], f"{child!r} is not an intent here; known: {', '.join(sorted(found)) or 'none'}"
    if solution == intents.NO_PARENT:
        return stand_alone(config, intent, apply, by)
    if intent.is_top:
        return [], f"{child} has no parent intent, so there is nothing for it to implement; `esoi place` is for an intent in a folder below another" + (
            f" (an equal is put back below the other with `esoi specs set {child} implements \"\" --by person`)" if intent.folder != config.structure else "")
    owners = owners_of(intent)
    parent_owners = owners_of(found[intent.parent]) if intent.parent in found else []   # the owner of the parent decides a disagreement among the child's owners, so `next` names them and `place` accepts them
    if by and owners and by not in owners and by not in parent_owners:
        return [], f"{by!r} is not an owner of {child} or of its parent {intent.parent}; any one of the owners of {child} may confirm ({', '.join(owners)}), and the owner of the parent decides a disagreement ({', '.join(parent_owners) if parent_owners else 'the parent intent lists no owner, so the co-owners agree: `--replace --agreed-by NAME,NAME`'})"
    valid = [r.get("solution_id", "") for r in registry.load(config).every_solution() if r.get("intent_id", "") == intent.parent]
    if solution not in valid:
        return [], (f"{solution!r} is not a solution of {intent.parent}, the parent of {child}; valid: {', '.join(valid) or 'none (specify one first: esoi next ' + intent.parent + ')'}")
    before = (intent.row.get("implements") or "").strip()
    if before and before != solution and replace:   # a replace by someone who did not give the recorded answer is a disagreement, not an overwrite
        given = confirmations(config, child)
        confirmers = [who for who, sol in given.items() if sol == before]
        tree = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
        deciders = owners_of(tree[intent.parent]) if intent.parent in tree else []
        disagreed = any(sol != before for sol in given.values())   # another owner already gave a different answer: the owner of the parent may now decide
        shared = len(owners_of(intent)) > 1 or bool(confirmers)
        agreed = bool(agreed_by) and not deciders and by in owners_of(intent) and set(a.strip() for a in agreed_by.split(",") if a.strip()) >= set(owners_of(intent))   # no owner above them: the co-owners all name that they agree
        allowed = (by in confirmers and not disagreed) or (by in deciders and disagreed) or (agreed and disagreed)   # once another owner's answer is recorded, the giver alone no longer decides
        if shared and not allowed:
            who = ', '.join(confirmers) or "someone who is not recorded"
            if not by:
                return [], f"{child} was placed on {before} by {who}; to replace it, say who you are (--by NAME): an owner who did not give that answer records a disagreement, and only the one who gave it, or the owner of the parent once a disagreement is recorded, decides"
            if apply:
                record_confirmation(config, child, solution, by)
            return [f"{child} was placed on {before} by {who}, so {by}'s different answer, {solution}, is " + ("recorded as a disagreement" if apply else "recorded as a disagreement when applied (add --apply)")
                    + f", not written over it; `esoi next {child}` returns it for the owner of the parent to decide"], None   # a recorded disagreement is an answer, not a refusal
    if before and before != solution and not replace:
        if by and (by in owners_of(intent) or not owners_of(intent)):   # an owner's different answer is kept, not lost: the intent now has two answers (--replace is for the owner who resolves them)
            if apply:
                record_confirmation(config, child, solution, by)
            return [f"{child} is already placed (it implements {before}); {by}'s different answer, {solution}, is " + ("recorded as a disagreement" if apply else "recorded as a disagreement when applied (add --apply)") +
                    f", not written over it; `esoi place {child} --show` lists each owner's answer and `esoi next {child}` returns it"], None
        return [], f"{child} is already placed (it implements {before}); add --replace to change it, or name an owner of {child} with --by to record a different answer"
    lines = [f"{'Wrote' if apply else 'Would change (add --apply to write)'} {child}: implements: {before or '(empty)'} -> {solution}"]
    if before == solution:
        return [f"{child} already implements {solution}; nothing to change"], None
    if apply:
        located = rowedit.locate(config, child)
        rowedit.write_changes(config, located, {"implements": solution}, "person")
        from esoi.structure.intent_registry.add_intent import register_implementation
        register_implementation(config, solution, child)
        if by:
            record_confirmation(config, child, solution, by)
            lines.append(f"recorded: {by} confirmed it")
    return lines, None


LATER = "None of these, I'll decide later"


def place_intent_act(loaded, intent, by_id: Dict[str, Any]) -> Dict[str, Any]:
    """The act of an intent in a folder below another that is not yet connected to a solution: ask, in plain words, which of the parent's own solutions it helps carry
    out, with numbered choices read from the parent's real solutions. That it stands on its own is an answer too, and it isn't asked again. The command of each choice is drafted for an AI; a person only answers the number."""
    name = intent.row.get("name", "") or intent.intent_id
    pname = (by_id[intent.parent].row.get("name", "") if intent.parent in by_id else "") or intent.parent
    found = [r for r in loaded.every_solution() if r.get("intent_id", "") == intent.parent]
    choices = [{"id": r.get("solution_id", ""), "solution_id": r.get("solution_id", ""), "name": r.get("name", "") or r.get("solution_id", ""),
                "purpose": " ".join((r.get("purpose") or r.get("description") or "").split()),
                "command": f"esoi place {intent.intent_id} --solution {r.get('solution_id', '')} --apply",
                "dry_run": f"esoi place {intent.intent_id} --solution {r.get('solution_id', '')}", "preselected": len(found) == 1}
               for r in found]
    owners = owners_of(intent)
    if owners:   # any one listed owner may confirm, and who did is recorded with --by
        for c in choices:
            c["command"] += f" --by {owners[0]}"
            c["dry_run"] += f" --by {owners[0]}"
    act: Dict[str, Any] = {"kind": "place-intent", "intent": intent.intent_id, "parent": intent.parent, "choices": choices, "owners": owners,
                           "confirm": ("any one of the owners may confirm; --by NAME records who did" if owners else "no owner is listed; --by NAME is optional"),
                           "none": {"id": intents.NO_PARENT, "label": f"No, {name} stands on its own", "command": f"esoi place {intent.intent_id} --solution {intents.NO_PARENT} --apply" + (f" --by {owners[0]}" if owners else "")},
                           "later": {"id": "later", "label": LATER, "command": None}, "holder": {"type": "", "name": ""}}
    if not found:
        act["question"] = f"{name} isn't connected to anything yet, and {pname} has no solutions yet, so there is nothing to connect it to. Is {name} a part of {pname}?"
        act["next_step"] = {"say": f"Specify a solution of {pname} first", "command": f"esoi next {intent.parent}"}
        act["text"] = act["question"] + f" Next: specify one with `esoi next {intent.parent}`, then come back. If it stands on its own: `{act['none']['command']}`"
        return act
    one = len(found) == 1
    act["question"] = (f"{name} isn't connected to anything yet. {pname} has " + ("this solution" if one else "these solutions") +
                       f". {'Does' if one else 'Which one does'} {name} help " + ("carry it out?" if one else "carry out?"))
    lines = [f"- {c['id']}: {c['name']}" + (f": {c['purpose']}" if c["purpose"] else "") + (" (suggested)" if c["preselected"] else "") + f"\n     {c['command']}" for c in choices]
    act["text"] = "\n".join([act["question"], *lines, f"- {act['none']['id']}: {act['none']['label']}\n     {act['none']['command']}", f"- later: {LATER} (it stays unconnected and tracked)"])
    return act


def run_cli(config: Config, child: str, solution: str, apply: bool, replace: bool, say=print, by: str = "", agreed_by: str = "") -> int:
    lines, error = plan(config, child, solution or "", apply, replace, by or "", agreed_by)
    if error:
        say(failure(f"{error}"))
        return 2
    for line in lines:
        say(line)
    return 0


def show(config: Config, child: str):
    """``(lines, error)``: what each owner of an intent answered about the solution it implements, the answer in the specifications, and who decides a disagreement."""
    found = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
    intent = found.get(child)
    if intent is None:
        return [], f"{child!r} is not an intent here; known: {', '.join(sorted(found)) or 'none'}"
    given = confirmations(config, child)
    placed = (intent.row.get("implements") or "").strip()
    parent = found.get(intent.parent)
    if intent.is_top:
        return [f"{child}: no parent, so nobody above it decides; owners: {', '.join(owners_of(intent)) or 'none listed'}, and what they can't agree on they settle together"], None
    lines = [f"{child}: implements {placed or '(nothing yet)'} in the specifications; owners: {', '.join(owners_of(intent)) or 'none listed'}"]
    lines += [f"  {who} answered {sol}" for who, sol in sorted(given.items())] or ["  No owner has answered through `esoi place --by NAME` yet"]
    if len(set(given.values())) > 1:
        parent_owner_text = f"the owner of {intent.parent} ({', '.join(owners_of(parent))}) decides with `esoi place {child} --solution ID --replace --by NAME --apply`" if parent and owners_of(parent) else \
                            f"{intent.parent or 'the parent intent'} lists no owner, so the co-owners agree: `esoi place {child} --solution ID --replace --by NAME --agreed-by {','.join(owners_of(intent)) or 'A,B'} --apply`"
        lines.append(f"  The owners disagree: {parent_owner_text}; `esoi next {child}` returns the same act")
    if len(set(given.values())) <= 1:   # the rule, even when nobody disagrees yet: one line and the commands
        lines.append(f"  With a second owner who answers differently, `esoi next {child}` returns the disagreement and the owner of {intent.parent or 'the parent intent'} resolves it with `esoi place {child} --solution ID --replace --by PARENT_OWNER --apply` (`--agreed-by A,B` when the parent has no owner)")
    return lines, None
