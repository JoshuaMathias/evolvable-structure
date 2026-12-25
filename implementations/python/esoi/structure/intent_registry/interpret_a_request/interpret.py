"""Interpret a request in the person's own words: ESOI does NOT read the words. It hands the text, with the candidates (the open acts offered to the person, and the intents and solutions of
the project as ids, names and purposes), to a classifier the CALLER supplies, and records which arm answered.

* The classifier arm is ``module:function`` named by ``ESOI_CLASSIFIER`` (or passed in): ``function(text, candidates) -> {"choice": a candidate id or None, "reason": text}``. It is usually a model, so a module that
  declares ``PAID = True`` is refused unless the call is given ``--paid-ok`` (the same guard as ``esoi run-flow``); its answer is accepted only when it names one of the candidates.
* The model-free arm asks one question with every candidate as an exact command. It reads nothing of the text, so the same request worded two ways gets the same question. It is what runs when no
  classifier is named, when the classifier is paid and not approved, or when its answer names nothing offered.
* Either way the person's interaction record keeps one line: when, which arm answered, what it chose, and a digest of the text (not the text)."""
from __future__ import annotations

import shlex

import hashlib
import importlib
import os
from typing import Any, Callable, Dict, List, Optional

from esoi.terminal_text import failure
from esoi.optimization.when_metrics_are_run.paid_gating import declares_paid
from esoi.structure.intent_registry.record_the_latest_interaction import interactions
from esoi.structure.intent_registry.config import Config

CLASSIFIER_ENV = "ESOI_CLASSIFIER"
FALLBACK = "model-free"


def candidates(config: Config, person: str) -> List[Dict[str, Any]]:
    """The open acts of the person first, then the intents and solutions: each with an id, what it is, a name and a purpose, and the exact command that takes it."""
    out: List[Dict[str, Any]] = []
    for a in interactions.pending(config, person):
        act = a["act"]
        out.append({"id": a["id"], "kind": "act", "name": a["scope"], "purpose": str(act.get("question") or act.get("text", ""))[:160],
                    "command": f"esoi reply --person {shlex.quote(person)} --act {a['id']} --choice ID --apply  (choices: {', '.join(interactions.choice_ids(act))})"})
    for c in interactions.focus_candidates(config):
        out.append({**c, "command": f"esoi next --person {shlex.quote(person)} --focus {c['id']}"})
    return out


def load_classifier(spec: str) -> Optional[Callable]:
    module, _, name = spec.partition(":")
    return getattr(importlib.import_module(module), name) if module and name else None


def interpret(config: Config, person: str, text: str, paid_ok: bool = False, classifier: Optional[Callable] = None) -> Dict[str, Any]:
    if not interactions.resolved(person):
        return {"error": "interpret needs the person key the caller supplies (--person KEY)"}
    pool = candidates(config, person)
    ids = {c["id"]: c for c in pool}
    spec = os.environ.get(CLASSIFIER_ENV, "").strip()
    arm, note, chosen = FALLBACK, "", None
    fn = classifier
    if fn is None and spec:
        try:
            fn = load_classifier(spec)
            if fn is not None and not paid_ok and declares_paid(__import__("pathlib").Path(importlib.import_module(spec.partition(":")[0]).__file__)):
                fn, note = None, f"the classifier {spec} is declared PAID = True and the call was not given --paid-ok, so the model-free question is asked"
        except (ImportError, AttributeError) as error:
            fn, note = None, f"the classifier {spec} cannot be loaded ({error}), so the model-free question is asked"
    if fn is not None:
        answer = fn(text, pool)
        picked = answer.get("choice") if isinstance(answer, dict) else answer if isinstance(answer, str) else None   # a mapping with `choice`, or a bare candidate id
        if picked in ids:
            arm, chosen = spec or "classifier", ids[picked]
        else:
            note = "the classifier named nothing that was offered, so the model-free question is asked"
    store = interactions.store_for(config)
    record = store.load(person)
    record.setdefault("interpretations", []).append({"when": interactions.now(), "arm": arm, "chose": chosen["id"] if chosen else None, "text_digest": hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]})
    record["revision"] += 1
    store.save(person, record)
    if chosen:
        return {"arm": arm, "chosen": chosen, "command": chosen["command"], "note": note}
    question = "Which of these do you mean? Run the command of the one you mean (or say none of them):"
    return {"arm": arm, "chosen": None, "question": question, "choices": [{"id": c["id"], "name": c["name"], "purpose": c["purpose"], "command": c["command"]} for c in pool],
            "none": "None of these: it is a new request; `esoi next --person KEY --prompt \"YOUR WORDS\"` takes it as the answer to the entry question", "note": note}


def render(found: Dict[str, Any]) -> List[str]:
    if found.get("error"):
        return [failure(found["error"])]
    if found["chosen"]:
        c = found["chosen"]
        return [f"answered by {found['arm']}: {c['kind']} {c['id']} ({c['name']}). Run: {c['command']}"]
    lines = [f"answered by {found['arm']} (it reads nothing of the words): {found['question']}"]
    lines += [f"  - {c['id']}: {c['name']}: {c['purpose'][:80]}   {c['command']}" for c in found["choices"]]
    lines.append(f"  - none: {found['none']}")
    if found["note"]:
        lines.append(f"({found['note']})")
    return lines
