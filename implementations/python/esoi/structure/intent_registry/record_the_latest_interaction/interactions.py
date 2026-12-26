"""The latest-interaction record: what ESOI offered a person last, and what became of it. ESOI is not a chatbot: it owns the schema and the interface; a caller (a chat, an agent runner, a UI) owns the
conversation and the words, and decides who the person is. The person is an OPAQUE KEY the caller supplies; ESOI never resolves identity and writes no real name.

Schema, one record per person key: ``{"person", "revision", "focus", "acts": [{"id", "scope", "act", "spec_digest", "status", "offered", "reoffer_at", "answered_by", "answer", "answered", "earlier"}]}``
(``earlier``: the answers that a later one took the place of).
``act`` is the act as ``esoi next`` returned it (its kind, the solution and the choices with their exact commands); ``scope`` is an intent id, a solution id or ``overall``; ``spec_digest`` is the
digest of that scope's specifications when it was offered; ``status`` is ``open``, ``answered``, ``deferred`` or ``stale`` (offered, then the specifications changed); ``focus`` is the last focus the caller
named, kept only as the default for the next call. The store is pluggable: the file store (``esoi/interactions/KEY.json``, kept out of version control unless its .gitignore is emptied, because it holds what people said; not the throwaway cache) is the default arm, and
``ESOI_INTERACTION_STORE=module:factory`` names another (an object with ``load(key) -> dict`` and ``save(key, record)``). Nothing here reads free text: the caller chooses a choice id from the act. Standard library only."""
from __future__ import annotations

import shlex

import datetime
import hashlib
import importlib
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.terminal_text import failure
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.lifecycle.lifecycle import not_theirs

KEY = re.compile(r"^[A-Za-z0-9_.-]+( [A-Za-z0-9_.-]+)*$")   # a name with single spaces is a key too (the file is named after it); no path characters
OWNER_ONLY_CHOICES = {"another-implementation", "accept", "ask-owner", "continue", "stop", "accept-risk", "override", "override-selection"}   # the choices that are the owner's to make (see next_milestone.OWNER_ONLY)
NOT_RESOLVED = {"", "anonymous", "unknown", "none", "null"}
STORE_ENV = "ESOI_INTERACTION_STORE"


def resolved(person: str) -> bool:
    """Whether the caller supplied a usable opaque key (ESOI does not look the person up)."""
    return bool(KEY.match(person or "")) and len(person) <= 64 and person.lower() not in NOT_RESOLVED


def private(config: Config) -> Path:
    """The folder for what people said. It stays on this machine; empty its .gitignore to share it."""
    folder = Path(config.structure) / "interactions"
    folder.mkdir(parents=True, exist_ok=True)
    if not (folder / ".gitignore").exists():
        (folder / ".gitignore").write_text("*\n", encoding="utf-8")
    return folder


class FileStore:
    """The default arm: one JSON file per person key, beside the specifications, which version control leaves out by default."""

    def __init__(self, config: Config) -> None:
        self.config, self.folder = config, Path(config.structure) / "interactions"

    def load(self, person: str) -> Dict[str, Any]:
        try:
            return json.loads((self.folder / f"{person}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"person": person, "revision": 0, "focus": "", "acts": []}

    def keys(self) -> List[str]:
        return sorted(p.stem for p in self.folder.glob("*.json")) if self.folder.is_dir() else []

    def save(self, person: str, record: Dict[str, Any]) -> None:
        (private(self.config) / f"{person}.json").write_text(json.dumps(record, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def store_for(config: Config):
    named = os.environ.get(STORE_ENV, "").strip()
    if named:
        module, _, factory = named.partition(":")
        if not module or not factory:
            raise ValueError(f"{STORE_ENV} is {named!r}; it must be module:factory (a module that can be imported, and the function in it that takes the configuration and returns the store)")
        try:
            return getattr(importlib.import_module(module), factory)(config)
        except (ImportError, AttributeError) as error:
            raise ValueError(f"{STORE_ENV} names {named!r}, which cannot be loaded ({type(error).__name__}: {error}); it must be module:factory") from error
    return FileStore(config)


def now() -> str:
    return datetime.datetime.now().isoformat(timespec="seconds")


def spec_digest(config: Config, scope: str) -> str:
    """A digest of the specifications of the scope (an intent's folder, a solution's row, or all of them): it changes when what was offered may no longer be right."""
    from esoi.structure.intent_registry import intents, registry
    parts: List[str] = []
    every = intents.discover(config)
    found = [i for i in every if scope in ("overall", i.intent_id)]
    if found:
        for i in found:
            folders = [i.folder] + [p.folder for p in every if p.intent_id == i.parent and p.intent_id]   # what an act offered about an intent rests on includes its parent's specifications
            for folder in folders:
                for f in sorted(folder.glob("*.csv")):
                    parts.append(f.read_text(encoding="utf-8"))
    else:
        parts = [json.dumps(r, sort_keys=True) for r in registry.load(config).every_solution() if r.get("solution_id") == scope]
    return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:12]


def choice_ids(act: Dict[str, Any]) -> List[str]:
    ids = [str(c.get("solution_id") or c.get("id")) for c in act.get("choices", [])]
    ids += [key for key in ("none", "later") if act.get(key)]
    if act.get("kind") == "specify-field":
        ids = ["write"]
    return ids or ["done"]


def act_id(scope: str, act: Dict[str, Any]) -> str:
    body = [scope, act.get("kind"), act.get("spec_id"), act.get("field"), [c.get("command") for c in act.get("choices", [])]]
    if act.get("screen"):      # an act that shows a screen is what it asks: the next question or line of the same intent is another act
        body += [act.get("applied_id"), act.get("question")]
    body = json.dumps(body, sort_keys=True, default=str)
    return "a-" + hashlib.sha256(body.encode("utf-8")).hexdigest()[:10]


def offer(config: Config, person: str, scope: str, act: Dict[str, Any]) -> Dict[str, Any]:
    """Record the act as offered to the person (once: the same open act is not recorded twice) and return its entry."""
    store = store_for(config)
    record = store.load(person)
    ident = act_id(scope, act)
    entry = next((a for a in record["acts"] if a["id"] == ident and a["status"] in ("open", "deferred")), None)
    if entry and any(entry["act"].get(k) != act.get(k) for k in ("question", "parameters")) and not act.get("screen"):      # the same kind of step asks for something else by now
        entry["status"], entry = "superseded", None
    if act.get("screen"):      # one screen of a scope is current: what an earlier one asked is no longer what is asked
        for other in record["acts"]:
            if other["scope"] == scope and other["id"] != ident and other["status"] == "open" and other["act"].get("screen"):
                other["status"] = "superseded"
    if entry is None:
        entry = {"id": ident, "scope": scope, "act": act, "spec_digest": spec_digest(config, scope), "status": "open", "offered": now(), "reoffer_at": "", "answered_by": "", "answer": "", "answered": ""}
        record["acts"].append(entry)
    record["focus"] = scope if scope != "overall" else record.get("focus", "")
    record["revision"] += 1
    store.save(person, record)
    return entry


def pending(config: Config, person: str, today: Optional[str] = None) -> List[Dict[str, Any]]:
    """The open acts and the deferred ones whose time has come."""
    day = today or datetime.date.today().isoformat()
    return [a for a in store_for(config).load(person)["acts"] if a["status"] == "open" or (a["status"] == "deferred" and a["reoffer_at"] <= day)]


def defer(config: Config, person: str, ident: str, until: str, why: str) -> Tuple[str, Optional[str]]:
    if not resolved(person):
        return "", "defer needs the person key the caller supplies (--person KEY)"
    try:
        datetime.date.fromisoformat(until)
    except ValueError:
        return "", "--until is a date, YYYY-MM-DD"
    if not why.strip():
        return "", "a deferral says why: --why TEXT"
    store = store_for(config)
    record = store.load(person)
    entry = next((a for a in reversed(record["acts"]) if a["id"] == ident), None)
    if entry is None or entry["status"] not in ("open", "deferred"):
        return "", (f"no open act {ident!r} for {person}: an act is recorded for a person only when `esoi next --person KEY` shows it (`esoi next` without --person records nothing), "
                    f"and `esoi pending --person {shlex.quote(person)}` lists what is open for that key")
    entry.update(status="deferred", reoffer_at=until, answer=why.strip())
    record["revision"] += 1
    store.save(person, record)
    return f"deferred {ident} until {until}: {why.strip()}", None


def focus_candidates(config: Config) -> List[Dict[str, str]]:
    """The intents and solutions as data (id, kind, name, purpose), for a caller to offer as a picker or to classify among; nothing is chosen here."""
    from esoi.structure.intent_registry import intents, registry
    from esoi.understanding.solution_consideration.knowledge import archived_ids
    retired = archived_ids(config)   # a retired specification no longer steers: it is not offered as a focus
    out = [{"id": i.intent_id, "kind": "intent", "name": i.row.get("name", "") or "(unnamed)", "purpose": i.row.get("vision_statement", "")} for i in intents.discover(config) if i.intent_id and i.intent_id not in retired and not (i.row.get("archived") or "").strip()]
    out += [{"id": r.get("solution_id", ""), "kind": "solution", "name": r.get("name", ""), "purpose": " ".join((r.get("purpose") or "").split()), "intent": r.get("intent_id", "")}
            for r in registry.load(config).every_solution() if r.get("solution_id") and r.get("solution_id") not in retired and not (r.get("archived") or "").strip()]
    return out


def owners_for(config: Config, *names: str) -> Tuple[str, List[str]]:
    """``(intent id, its owners)`` for the first name that is an intent, or a solution of one (an act is scoped to either)."""
    from esoi.structure.intent_registry import intents as intents_module, registry
    from esoi.structure.intent_registry.place_intent import owners_of
    found = {i.intent_id: i for i in intents_module.discover(config)}
    solutions = {r.get("solution_id"): r.get("intent_id", "") for r in registry.load(config).every_solution()}
    for name in names:
        if name in found:
            return name, owners_of(found[name])
        if name in solutions and solutions[name] in found:
            return solutions[name], owners_of(found[solutions[name]])
    return "", []


def close(store: Any, person: str, record: Dict[str, Any], entry: Dict[str, Any], answer: str, by: str) -> None:
    """Keep the answer to an act, with the one it takes the place of, and close the act for everybody else it was offered to: one authorized answer is enough."""
    if entry["answer"] and entry["status"] == "answered":
        entry.setdefault("earlier", []).append({k: entry[k] for k in ("answer", "answered_by", "answered")})
    entry.update(status="answered", answered_by=by, answer=answer, answered=now())
    record["revision"] += 1
    store.save(person, record)
    for other in (store.keys() if hasattr(store, "keys") else []):
        theirs = store.load(other) if other != person else {"acts": []}
        for a in (a for a in theirs["acts"] if a["id"] == entry["id"] and a["status"] in ("open", "deferred")):
            a.update({k: entry[k] for k in ("status", "answered_by", "answer", "answered")})
            theirs["revision"] += 1
            store.save(other, theirs)


def reply(config: Config, person: str, ident: str, choice: str, answer: str = "", revision: Optional[int] = None, apply: bool = False, as_ai: str = "", say=print) -> int:
    """Answer an offered act with one of its choice ids. Compare-and-set on the act id (and the record revision when given); a changed specification refuses and re-offers; the first authorized answer
    closes the act for everyone, and a different later answer from another owner is kept as a disagreement."""
    if apply and not resolved(person):
        say(failure("--apply needs the person key the caller supplies (--person KEY): ESOI does not know who is asking"))
        return 2
    store = store_for(config)
    record = store.load(person)
    entry = next((a for a in reversed(record["acts"]) if a["id"] == ident), None)   # the latest offer of this act
    if entry is None or (choice not in choice_ids(entry["act"]) and choice in OWNER_ONLY_CHOICES):
        if choice in OWNER_ONLY_CHOICES:   # a choice only the owner makes, asked by someone else: refused with the owner named, wherever the act was offered
            scope = (entry or {}).get("scope", "")
            if not scope:
                for key in store.keys():
                    other = next((a for a in store.load(key).get("acts", []) if a.get("id") == ident), None)
                    if other:
                        scope = other.get("scope", "")
                        break
            held, listed = owners_for(config, scope)
            if (not listed or person not in listed) and not (listed and choice == "override-selection" and not not_theirs(config, held, person)):
                say(failure(f"That choice is the owner's: {', '.join(listed) or 'the owner of ' + (scope or 'the intent')} (owner only); {person} may answer the other choices of the act"))
                return 2
        if entry is None:
            say(failure(f"{person} has no act {ident!r}; `esoi pending --person {person}` lists them"))
            return 2
    if revision is not None and revision != record["revision"]:
        say(failure(f"The record changed (revision {record['revision']}, not {revision}); read `esoi pending --person {person}` again"))
        return 2
    act = entry["act"]
    if entry["status"] == "answered":
        if choice == entry["answer"].split(" | ")[0]:
            say(f"{ident} was already answered by {entry['answered_by']} ({entry['answer']}); it is closed for everyone, nothing changes")
            return 0
        if act.get("kind") == "place-intent" and apply:
            from esoi.structure.intent_registry import place_intent
            lines, error = place_intent.plan(config, act["intent"], choice, True, False, person)
            say(f"{ident} was closed by {entry['answered_by']} with {entry['answer'].split(' | ')[0]}; a different answer from {person} is recorded: " + (error or "; ".join(lines)))
            say(f"`esoi next {act['intent']}` returns the disagreement for the owner of the parent intent to decide")
            return 0
        say(failure(f"{ident} was closed by {entry['answered_by']} with {entry['answer'].split(' | ')[0]}; a different answer is a disagreement for the owner to decide"))
        return 2
    if choice not in choice_ids(act):
        say(failure(f"{choice!r} is not a choice of this act; the choices are: {', '.join(choice_ids(act))}"))
        return 2
    picked = next((c for c in act.get("choices", []) if isinstance(c, dict) and c.get("id") == choice), {})
    if picked.get("owner_only") and not as_ai:   # a choice only the owner makes: a stand-in or anyone else is refused, with the owner named
        held, listed = owners_for(config, act.get("intent") or "", entry["scope"], act.get("solution") or "")
        if listed and person not in listed and not (choice == "override-selection" and not not_theirs(config, held, person)):
            say(failure(f"That choice is the owner's: {', '.join(listed)} (owner only); {person} may answer the other choices of the act"))
            return 2
    if entry["spec_digest"] != spec_digest(config, entry["scope"]):   # what was offered may no longer be right: do not apply it, offer it again
        entry["status"] = "stale"
        store.save(person, record)
        from esoi.optimization.keep_metric_record import next_milestone
        out: List[str] = []
        next_milestone.run_cli(config, entry["scope"] if entry["scope"] != "overall" else "", True, say=out.append, person=person)
        say(failure(f"The specifications of {entry['scope']} changed since {ident} was offered, so the answer was not applied; it is offered again: `esoi pending --person {person}`"))
        return 2
    from esoi.structure.intent_registry import place_intent, rowedit
    owners = place_intent.owners_of(next(i for i in __import__("esoi.structure.intent_registry.intents", fromlist=["discover"]).discover(config) if i.intent_id == act["intent"])) if act.get("kind") == "place-intent" else []
    if owners and person not in owners and not as_ai:
        say(failure(f"{person} is not one of the owners of {act['intent']} ({', '.join(owners)}), so cannot answer for it"))
        return 2
    what = ""
    if act.get("kind") == "place-intent":
        if choice == "later":
            what = f"{act['intent']} stays unplaced and tracked"
        else:
            lines, error = place_intent.plan(config, act["intent"], choice, apply, False, person if person in owners else "")
            if error:
                say(failure(f"{error}"))
                return 2
            what = "; ".join(lines)
    elif act.get("kind") == "specify-field":
        if not answer.strip():
            say(failure("This act is answered with the text for the field: --answer TEXT"))
            return 2
        what = f"{'would write' if not apply else 'wrote'} {act['spec_id']}.{act['field']}"
        if apply:
            rowedit.write_changes(config, rowedit.locate(config, act["spec_id"]), {act["field"]: answer.strip()}, "ai" if as_ai else "person")
    else:
        what = "recorded; the act's own command does the rest"
    if not apply:
        say(f"Would answer {ident} with {choice} (add --apply to write): {what}")
        return 0
    close(store, person, record, entry, f"{choice} | {answer.strip()}" if answer.strip() else choice, as_ai or person)
    if answer.strip() and entry["scope"] != "overall":   # an answer that teaches is kept as knowledge on what it is about
        from esoi.understanding.solution_consideration import knowledge
        try:
            knowledge.add(config, {"claim": answer.strip(), "kind": "perspective", "source": f"person:{person}, {datetime.date.today().isoformat()}", "solution_ids": [entry["scope"]], "perspective": person})
        except ValueError:
            pass
    say(f"Answered {ident} with {choice} by {as_ai or person}: {what}; it is closed for everyone")
    return 0
