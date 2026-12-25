"""A named owner writing a field that another named owner already set: it is held as a proposal, not written over.

``esoi specs set ID FIELD VALUE --by NAME`` where NAME is an owner the specification's intent lists: when the field holds a value that a different named owner wrote, the new value is
recorded as a proposal (who, value, when) and the field is left as it is; ``esoi next INTENT`` then returns an ``owners-disagree`` act that goes to the owner of the parent
intent. The one who decides applies the winner with ``--confirm``; with no owner of the parent intent the co-owners agree, and ``--agreed-by`` names them all. A different answer stays visible until
the one who gave it agrees. One owner writing again replaces their own value as before. Anyone else affected can record a dissent beside a field (``esoi disagree``): shown, and never binding.

The record is knowledge items on the intent: ``ID.FIELD = VALUE`` for a written value, ``PROPOSAL ...`` for a held one, ``DECIDED ...`` for a decision, ``DISSENT ...`` for an answer of someone who
is not an owner and ``AGREED ...`` when someone gives up a different answer, each from the one who gave it; nothing else is stored. Names are what the command was told: nobody checks them, and git is the
audit trail."""
from __future__ import annotations

import datetime
import shlex
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from esoi.structure.intent_registry import intents, rowedit
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.place_intent import owners_of

PROPOSAL, DECIDED, DISSENT, AGREED = PREFIXES = "PROPOSAL ", "DECIDED ", "DISSENT ", "AGREED "


def intent_of(config: Config, ident: str):
    """The intent whose folder holds the specification ``ident``, or None."""
    held = rowedit.locate(config, ident)
    return next((i for i in intents.discover(config) if held is not None and i.folder == held.folder and i.intent_id), None), held


def record(config: Config, intent_id: str, prefix: str, ident: str, field: str, value: str, who: str, told_by: str = "") -> None:
    from esoi.understanding.solution_consideration import knowledge
    stamp = datetime.datetime.now().isoformat(timespec="microseconds")   # the stamp keeps a repeated value a new entry, so the order of answers is kept
    knowledge.add(config, {"claim": f"{prefix}{ident}.{field} = {value} @ {stamp}", "kind": "perspective", "solution_ids": [intent_id], "perspective": who,
                           "source": f"person:{told_by or who}, {datetime.datetime.now().isoformat(timespec='seconds')}" + (f": says that {who} agreed" if told_by else "")})


def fold(items: Iterable[Mapping[str, Any]]) -> Dict[Tuple[str, str], Dict[str, Any]]:
    """``{(id, field): slot}`` of the recorded answers, read in the order they were recorded. A slot holds ``holder`` (who wrote the current value), ``proposals`` (owners' different answers that wait for a
    decision), ``kept`` (owners' different answers after someone else decided) and ``dissents`` (from people who are not owners, never binding), each ``{who: text}``. An answer leaves only when the one who
    gave it agrees, writes another, or the value becomes what they said."""
    out: Dict[Tuple[str, str], Dict[str, Any]] = {}
    for item in items:
        claim, who = str(item.get("claim", "")), str(item.get("perspective", ""))
        prefix = next((p for p in PREFIXES if claim.startswith(p)), "")
        body = claim[len(prefix):]
        if " = " not in body or "." not in body.split(" = ", 1)[0]:
            continue
        key, value = body.split(" = ", 1)
        value = value.rpartition(" @ ")[0] or value
        spec, _, fld = key.rpartition(".")
        slot = out.setdefault((spec, fld), {"holder": "", "proposals": {}, "kept": {}, "dissents": {}})
        if prefix in (PROPOSAL, DISSENT, AGREED):
            for name in ("proposals", "kept", "dissents"):
                slot[name].pop(who, None)
            if prefix != AGREED:
                slot["proposals" if prefix == PROPOSAL else "dissents"][who] = value
            continue
        slot["holder"] = who
        for name in ("proposals", "kept", "dissents"):
            slot[name] = {w: v for w, v in slot[name].items() if v != value and w != who}
        if prefix == DECIDED:
            slot["kept"].update(slot["proposals"])
            slot["proposals"] = {}
    return out


def state(config: Config, intent_id: str, ident: str = "", field: str = "") -> Dict[Tuple[str, str], Dict[str, Any]]:
    """The recorded answers on the fields of one intent's specifications (``fold``)."""
    from esoi.understanding.solution_consideration import knowledge
    return fold(item for item in knowledge.all_items(config) if intent_id in item.get("solution_ids", []))


def answer_lines(slot: Mapping[str, Any]) -> List[str]:
    """The different answers on one field, one line each, saying whose it is and what it counts for: the same words on the page and in the terminal."""
    out = [f"{who} (an owner) answers differently, not decided yet: {text}" for who, text in slot["proposals"].items()]
    out += [f"{who} (an owner) still answers differently: {text}" for who, text in slot["kept"].items()]
    return out + [f"{who} dissents (not an owner, not binding): {text}" for who, text in slot["dissents"].items()]


def for_pages(rows: Iterable[Mapping[str, Any]]) -> Dict[Tuple[str, str], List[str]]:
    """``{(id, field): lines}`` for the generated pages, from every knowledge row (an earlier reading of a field in no dispute gives no line)."""
    return {key: lines for key, slot in fold(rows).items() if (lines := answer_lines(slot))}


def named_in(text: str) -> List[str]:
    return [a.strip() for a in (text or "").split(",") if a.strip()]


def before_set(config: Config, ident: str, field: str, value: str, by: str, confirm: bool, agreed_by: str = "") -> Tuple[bool, str]:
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
        slot = state(config, intent.intent_id).get((ident, field))
        others = {w: t for w, t in {**slot["kept"], **slot["proposals"]}.items() if w != by and t != value.strip()} if slot and not deciders else {}
        missing = [o for o in owners_of(intent) if o != by and o not in named_in(agreed_by)] if any(w not in named_in(agreed_by) for w in others) else []
        if missing:   # one co-owner alone does not settle what another answered differently
            return False, (f"not written: {'; '.join(f'{w} answers {t!r}' for w, t in others.items())}, and {by} alone does not decide that. Once agreed with {' and '.join(missing)}: "
                           f"`esoi specs set {ident} {field} {shlex.quote(value.strip())} --by {shlex.quote(by)} --confirm --agreed-by {shlex.quote(','.join(owners_of(intent)))}`")
        return True, ""
    if owners_of(intent) and by not in owners_of(intent):
        return True, f"note: {by} is not a listed owner of {intent.intent_id} ({', '.join(owners_of(intent))}); names are not checked, so git is what shows who changed it"
    current = (held.row.get(field) or "").strip()
    holder = state(config, intent.intent_id).get((ident, field), {}).get("holder", "")
    if current and holder and holder != by and current != value.strip():
        record(config, intent.intent_id, PROPOSAL, ident, field, value.strip(), by)
        where = f"the owner of {intent.parent}: {', '.join(deciders)}" if deciders else "no owner of the parent intent is recorded, so the co-owners agree and one of them decides"
        return False, (f"{ident}.{field} was written by {holder}; {by}'s different value is held as a proposal, not written over it. `esoi next {intent.intent_id}` shows the "
                       f"disagreement and it goes to {where}; whoever decides applies the winner with `--confirm`")
    return True, ""


def after_set(config: Config, ident: str, field: str, value: str, by: str, confirm: bool, agreed_by: str = "") -> None:
    intent, _ = intent_of(config, ident)
    if intent is None:
        return
    tree = {i.intent_id: i for i in intents.discover(config)}
    deciders = owners_of(tree[intent.parent]) if intent.parent in tree else []
    if by not in owners_of(intent) and not (confirm and (by in deciders or not deciders)):
        return
    record(config, intent.intent_id, "", ident, field, value.strip(), by)
    if confirm:
        for who in named_in(agreed_by):
            if who != by and who in owners_of(intent):
                record(config, intent.intent_id, AGREED, ident, field, value.strip(), who, told_by=by)
        record(config, intent.intent_id, DECIDED, ident, field, value.strip(), by)


def pending(config: Config, intent_id: str) -> List[Dict[str, Any]]:
    """The fields of an intent's specifications with proposals still open."""
    return [{"spec": spec, "field": fld, "written_by": s["holder"], "proposals": dict(s["proposals"])} for (spec, fld), s in state(config, intent_id).items() if s["proposals"]]


def disagree(config: Config, ident: str, field: str, answer: str, by: str, apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """A different answer on a field, held beside the written one, never written over it. An owner's is a proposal that the owner of the parent intent decides; anyone else's is a dissent, shown and not binding.
    Giving the written answer agrees with it, and takes back a different one."""
    intent, held = intent_of(config, ident)
    if held is None:
        return [], f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    if intent is None:
        return [], f"{ident} sits in no intent that lists owners, so there is no one to disagree with"
    if field not in rowedit.valid_fields(held):
        return [], f"{field!r} is not a field of {ident}; fields: {', '.join(rowedit.valid_fields(held))}"
    owners = owners_of(intent)
    if not (by or "").strip():
        return [], f"say whose answer it is: --by NAME, an owner ({', '.join(owners) or 'none is listed'}) or anyone affected (a word such as \"interviewee 12\" will do)"
    by = by.strip()
    affected = bool(owners) and by not in owners
    if not (answer or "").strip():
        return [], "say the different answer: --answer TEXT"
    now = (held.row.get(field) or "").strip()
    if not now:
        return [], f"{ident}.{field} holds nothing yet, so there is nothing to disagree with: write it with `esoi specs set {ident} {field} \"TEXT\" --by {by}`"
    if now == answer.strip():
        slot = state(config, intent.intent_id).get((ident, field), {})
        if any(by in slot.get(name, {}) for name in ("proposals", "kept", "dissents")):
            if apply:
                record(config, intent.intent_id, AGREED, ident, field, now, by)
            return [f"{by} agrees with {ident}.{field} now; their different answer is " + ("no longer shown" if apply else "taken back when applied (add --apply)")], None
        return [f"{by} agrees: {ident}.{field} already says this"], None
    if affected:
        if apply:
            record(config, intent.intent_id, DISSENT, ident, field, answer.strip(), by)
        return [f"{'Recorded' if apply else 'Would record (add --apply)'} {by}'s dissent on {ident}.{field}, held beside the written text, not written over it",
                f"  Written: {now[:100]}", f"  {by}: {answer.strip()[:100]}",
                f"  {by} is not an owner of {intent.intent_id} ({', '.join(owners)}), so it is not binding and nothing waits for it; the page (SPECS.md) shows it beside the field after `esoi check --write-docs`"], None
    tree = {i.intent_id: i for i in intents.discover(config)}
    parent = tree.get(intent.parent)
    deciders = owners_of(parent) if parent else []
    lines = [f"{'Recorded' if apply else 'Would record (add --apply)'} {by}'s different answer on {ident}.{field}, held beside the written one, not written over it",
             f"  Written: {now[:100]}", f"  {by}: {answer.strip()[:100]}",
             f"  `esoi next {intent.intent_id}` returns it; " + (f"the owner of {intent.parent} ({', '.join(deciders)}) decides with `esoi specs set {ident} {field} \"TEXT\" --by {deciders[0]} --confirm`" if deciders else
                                                              f"{intent.parent or 'the parent intent'} lists no owner, so the co-owners agree and one writes it with `esoi specs set {ident} {field} \"TEXT\" --by NAME --confirm --agreed-by {shlex.quote(','.join(owners) or 'NAME,NAME')}`")]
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
    found = [(f, v) for (spec, f), v in state(config, intent.intent_id).items() if spec == ident and answer_lines(v)]
    lines = [f"{ident}: owners of {intent.intent_id}: {', '.join(owners_of(intent)) or 'none listed'}"]
    for f, v in found:
        lines.append(f"  {f}: written by {v['holder'] or '(not recorded)'}: {(held.row.get(f) or '')[:80]}")
        lines += [f"    {line}" for line in answer_lines(v)]
    if len(lines) == 1:
        lines.append("  No field of it has a different answer recorded; `esoi disagree ID FIELD --answer TEXT --by NAME --apply` records one beside the written text, from an owner or from anyone affected")
    return lines, None
