"""A question a flow waits with: put before the person it is for, answered, and closed once the flow goes on."""
from __future__ import annotations

from typing import Any, Dict, Optional, Tuple

from esoi.structure.intent_registry.config import Config

def offer_pending(config: Config, intent_id: str, pause: Dict[str, Any], outcome: str) -> Optional[Dict[str, str]]:
    """Write the paused question to the interaction store as an open act for the intent's owner (the first one listed), with the exact command for each answer."""
    try:
        from esoi.structure.intent_registry import intents as intents_module
        from esoi.structure.intent_registry.place_intent import owners_of
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions
        found = next((i for i in intents_module.discover(config) if i.intent_id == intent_id), None)
        owners = owners_of(found) if found else []
        role = str(pause.get("role") or "owner")
        person = (owners[0] if owners else "owner") if role == "owner" else role   # "owner" is the intent's first owner; any other role is the person key it names
        choices = [{"id": c["id"], "label": c.get("label", c["id"]), "command": f"esoi run-flow {intent_id} --answer {pause['step']}={c['id']} --apply"} for c in pause.get("choices", [])] or \
                  [{"id": "TEXT", "label": "your answer in words", "command": f"esoi run-flow {intent_id} --answer {pause['step']}=TEXT --apply"}]
        act = {"kind": outcome, "question": pause["question"], "shown": pause.get("shown"), "choices": choices, "holder": {"type": "person", "name": person},
               "text": f"{pause['question']} Answer with: " + "; ".join(f"{c['id']}: `{c['command']}`" for c in choices)}
        entry = interactions.offer(config, person, intent_id, act)
        close_pending(config, intent_id, (person, entry["id"]))    # an earlier question, perhaps to someone else, no longer waits
        return {"id": entry["id"], "person": person}
    except Exception:
        return None


def close_pending(config: Config, intent_id: str, still_open: Tuple[str, str] = ("", "")) -> None:
    """The flow went past its question: the open act is answered, whoever it was for. ``still_open``: the person and the act of the question that waits now."""
    try:
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions
        store = interactions.store_for(config)
        for person in store.keys():
            close_for(store, person, intent_id, still_open[1] if person == still_open[0] else "", interactions.now())
    except Exception:
        pass


def close_for(store: Any, person: str, intent_id: str, still_open: str, now: str) -> None:
    record = store.load(person)
    changed = False
    for a in record.get("acts", []):
        if a.get("id") != still_open and a.get("scope") == intent_id and a.get("status") in ("open", "deferred") and a.get("act", {}).get("kind") in ("waiting-for-person", "limit-reached"):
            a.update(status="answered", answered=now, answer="the flow went on")
            changed = True
    if changed:
        record["revision"] += 1
        store.save(person, record)


def answers_to(intent_id: str, waiting: Dict[str, Any], answers: Dict[str, str]) -> Tuple[Dict[str, str], str]:
    """The answers under the key of the question that waits, or what is wrong with them. An answer belongs to what was asked and shown, so one to a question nobody has been asked is refused:
    it would otherwise be used for whatever that step asks next."""
    for step, value in answers.items():
        if not waiting.get("key"):
            return {}, f"no question of the flow of {intent_id} waits for an answer; `esoi run-flow {intent_id} --apply` runs it up to its next question"
        if step != waiting["step"]:
            return {}, f"the flow of {intent_id} waits at {waiting['step']}, not at {step!r}"
        offered = [choice["id"] for choice in waiting.get("choices") or []]
        if offered and value not in offered:
            return {}, f"{value!r} is not an answer to step {step}; the choices are: {', '.join(offered)} (`esoi run-flow {intent_id} --answer {step}=CHOICE --apply`)"
    return {waiting["key"]: value for value in answers.values()}, ""
