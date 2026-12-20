"""A named owner writing a field that another named owner already set: it is held as a proposal, not written over.

``esoi specs set ID FIELD VALUE --by NAME`` where NAME is an owner the specification's intent lists: when the field holds a value that a different named owner wrote, the new value is
recorded as a proposal (who, value, when) and the field is left as it is; ``esoi next INTENT`` then returns an ``owners-disagree`` act that goes to the owner of the parent
intent. The one who decides applies the winner with ``--confirm`` (written, and the proposals closed). One owner writing again replaces their own value as before. The record is knowledge items on
the intent, ``ID.FIELD = VALUE`` for a written value, ``PROPOSAL ...`` for a held one and ``DECIDED ...`` for a decision, each from the owner who gave it; nothing else is stored."""
from __future__ import annotations

import datetime
from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import intents, rowedit
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.place_intent import owners_of

PROPOSAL, DECIDED = "PROPOSAL ", "DECIDED "


def intent_of(config: Config, ident: str):
    """The intent whose folder holds the specification ``ident``, or None."""
    held = rowedit.locate(config, ident)
    return next((i for i in intents.discover(config) if held is not None and i.folder == held.folder and i.intent_id), None), held


def record(config: Config, intent_id: str, prefix: str, ident: str, field: str, value: str, who: str) -> None:
    from esoi.understanding.solution_consideration import knowledge
    stamp = datetime.datetime.now().isoformat(timespec="microseconds")   # the stamp keeps a repeated value a new entry, so the order of answers is kept
    knowledge.add(config, {"claim": f"{prefix}{ident}.{field} = {value} @ {stamp}", "kind": "perspective", "solution_ids": [intent_id], "perspective": who,
                           "source": f"person:{who}, {datetime.datetime.now().isoformat(timespec='seconds')}"})


def state(config: Config, intent_id: str, ident: str = "", field: str = "") -> Dict[Tuple[str, str], Dict[str, Any]]:
    """``{(id, field): {"holder": who wrote the current value, "proposals": {who: value}}}`` read in the order the items were recorded."""
    from esoi.understanding.solution_consideration import knowledge
    out: Dict[Tuple[str, str], Dict[str, Any]] = {}
    for item in knowledge.all_items(config):
        if intent_id not in item.get("solution_ids", []):
            continue
        claim, who = str(item.get("claim", "")), str(item.get("perspective", ""))
        kind = "proposal" if claim.startswith(PROPOSAL) else "decided" if claim.startswith(DECIDED) else "set"
        body = claim[len(PROPOSAL):] if kind == "proposal" else claim[len(DECIDED):] if kind == "decided" else claim
        if " = " not in body or "." not in body.split(" = ", 1)[0]:
            continue
        key, value = body.split(" = ", 1)
        value = value.rpartition(" @ ")[0] or value
        spec, _, fld = key.rpartition(".")
        slot = out.setdefault((spec, fld), {"holder": "", "proposals": {}})
        if kind == "proposal":
            slot["proposals"][who] = value
        else:
            slot["holder"], slot["proposals"] = who, {}
    return out


def before_set(config: Config, ident: str, field: str, value: str, by: str, confirm: bool) -> Tuple[bool, str]:
    """``(write it, message)``: False holds the value as a proposal (or refuses a confirmation by someone who does not decide)."""
    intent, held = intent_of(config, ident)
    if intent is None:
        return True, ""
    tree = {i.intent_id: i for i in intents.discover(config)}
    deciders = owners_of(tree[intent.parent]) if intent.parent in tree else []
    if confirm:   # one rule: the owner of the parent intent decides; with no parent owner the co-owners agree and one of them decides
        who = deciders or owners_of(intent)
        if who and by not in who:
            return False, (f"{by!r} does not decide here: " + (f"the owner of {intent.parent} decides ({', '.join(deciders)})" if deciders else f"{intent.parent or 'the parent intent'} lists no owner, so the co-owners decide ({', '.join(owners_of(intent))})"))
        return True, ""
    if by not in owners_of(intent):
        return True, ""
    current = (held.row.get(field) or "").strip()
    holder = state(config, intent.intent_id).get((ident, field), {}).get("holder", "")
    if current and holder and holder != by and current != value.strip():
        record(config, intent.intent_id, PROPOSAL, ident, field, value.strip(), by)
        where = f"the owner of {intent.parent}: {', '.join(deciders)}" if deciders else "no owner of the parent intent is recorded, so the co-owners agree and one of them decides"
        return False, (f"{ident}.{field} was written by {holder}; {by}'s different value is held as a proposal, not written over it. `esoi next {intent.intent_id}` shows the "
                       f"disagreement and it goes to {where}; whoever decides applies the winner with `--confirm`")
    return True, ""


def after_set(config: Config, ident: str, field: str, value: str, by: str, confirm: bool) -> None:
    intent, _ = intent_of(config, ident)
    if intent is None:
        return
    tree = {i.intent_id: i for i in intents.discover(config)}
    deciders = owners_of(tree[intent.parent]) if intent.parent in tree else []
    if by not in owners_of(intent) and not (confirm and (by in deciders or not deciders)):
        return
    record(config, intent.intent_id, "", ident, field, value.strip(), by)
    if confirm:
        record(config, intent.intent_id, DECIDED, ident, field, value.strip(), by)


def pending(config: Config, intent_id: str) -> List[Dict[str, Any]]:
    """The fields of an intent's specifications with proposals still open."""
    return [{"spec": spec, "field": fld, "written_by": s["holder"], "proposals": dict(s["proposals"])} for (spec, fld), s in state(config, intent_id).items() if s["proposals"]]


def disagree(config: Config, ident: str, field: str, answer: str, by: str, apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """A second owner's different answer on a field, held beside the first (a proposal on the intent), never written over it; the owner of the parent intent decides with `esoi specs set ID FIELD TEXT --by NAME --confirm`."""
    intent, held = intent_of(config, ident)
    if held is None:
        return [], f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    if intent is None:
        return [], f"{ident} sits in no intent that lists owners, so there is no one to disagree with"
    if field not in rowedit.valid_fields(held):
        return [], f"{field!r} is not a field of {ident}; fields: {', '.join(rowedit.valid_fields(held))}"
    owners = owners_of(intent)
    if not (by or "").strip() or (owners and by not in owners):
        return [], f"a disagreement is a named owner's: --by NAME, one of {', '.join(owners) or 'the owners of ' + intent.intent_id}"
    if not (answer or "").strip():
        return [], "say the different answer: --answer TEXT"
    now = (held.row.get(field) or "").strip()
    if not now:
        return [], f"{ident}.{field} holds nothing yet, so there is nothing to disagree with: write it with `esoi specs set {ident} {field} \"TEXT\" --by {by}`"
    if now == answer.strip():
        return [f"{by} agrees: {ident}.{field} already says this"], None
    tree = {i.intent_id: i for i in intents.discover(config)}
    parent = tree.get(intent.parent)
    deciders = owners_of(parent) if parent else []
    lines = [f"{'recorded' if apply else 'would record (add --apply)'} {by}'s different answer on {ident}.{field}, held beside the written one, not written over it",
             f"  written: {now[:100]}", f"  {by}: {answer.strip()[:100]}",
             f"  `esoi next {intent.intent_id}` returns it; " + (f"the owner of {intent.parent} ({', '.join(deciders)}) decides with `esoi specs set {ident} {field} \"TEXT\" --by {deciders[0]} --confirm`" if deciders else
                                                              f"{intent.parent or 'the parent intent'} lists no owner, so the co-owners agree and one writes it with `esoi specs set {ident} {field} \"TEXT\" --by NAME --confirm`")]
    if apply:
        record(config, intent.intent_id, PROPOSAL, ident, field, answer.strip(), by)
    return lines, None


def show(config: Config, ident: str) -> Tuple[List[str], Optional[str]]:
    """Each field of the specification that has held proposals: the written answer and every owner's different answer."""
    intent, held = intent_of(config, ident)
    if held is None:
        return [], f"{ident!r} is not a specification here"
    if intent is None:
        return [f"{ident}: sits in no intent that lists owners; no disagreements"], None
    found = [(f, v) for (spec, f), v in state(config, intent.intent_id).items() if spec == ident]
    lines = [f"{ident}: owners of {intent.intent_id}: {', '.join(owners_of(intent)) or 'none listed'}"]
    for f, v in found:
        lines.append(f"  {f}: written by {v['holder'] or '(not recorded)'}: {(held.row.get(f) or '')[:80]}")
        lines += [f"    {who} answers: {val[:80]}" for who, val in v["proposals"].items()]
    if len(lines) == 1:
        lines.append("  no field of it has a different answer recorded; with a second owner who answers a field differently, `esoi disagree ID FIELD --answer TEXT --by NAME --apply` records it beside the written one")
    return lines, None
