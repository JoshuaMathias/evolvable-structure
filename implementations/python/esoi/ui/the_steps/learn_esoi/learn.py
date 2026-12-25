"""Learn ESOI, at the moment a part is needed and only when the person lacks it: ``esoi learn [TOPIC] [--person KEY]``.

The explanation is ESOI's own words and nothing is written for the person: for a specification type (intent, problem, ideal, solution, implementation, metric) it is the template's definition, what it is
not and what it connects to; for a principle it is the first part of the principle's text in the bundled skill. ``esoi learn`` with no topic names the topics, so a caller picks one by its exact id (a model, or
the person): ESOI does not guess a topic from words.

Whether the person lacks what the topic needs is the context-sufficiency JUDGE. It is a model (named by ``ESOI_JUDGE=module:function``, ``function(record, topic) -> {"lacks": bool}``, refused when it
declares ``PAID = True`` and the call has no ``--paid-ok``). The model-free arm asks the person one question with two exact commands: show the explanation, or record that they already know the topic
(kept in the person's interaction record, so they are not asked again). Nothing is explained to a person who has said they know it."""
from __future__ import annotations

import shlex

import importlib
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.optimization.when_metrics_are_run.paid_gating import declares_paid
from esoi.structure.intent_registry.record_the_latest_interaction import interactions
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import load_template, types

SKILL = Path(__file__).resolve().parents[3] / "data" / "skill" / "evolvable-structure" / "principles"
JUDGE_ENV = "ESOI_JUDGE"


def first_sentence(text: str, limit: int = 110) -> str:
    one = " ".join(text.split()).split(". ")[0]
    return one if len(one) <= limit else one[:limit].rsplit(" ", 1)[0] + "..."


def article(word: str) -> str:
    return "an" if word[:1].lower() in "aeiou" else "a"


def topics() -> List[Dict[str, str]]:
    """The topics ESOI can explain, with where each explanation comes from."""
    template = types(load_template())
    out = [{"id": e, "kind": "specification type", "from": first_sentence(next((r["question"] for r in template[e] if r["field_key"] == "definition"), ""))} for e in template]
    out += [{"id": "flows", "kind": "principle", "from": "how a flow is written, as a function or as data, with one example of each step kind"}]
    out += [{"id": p.stem, "kind": "principle", "from": f"principles/{p.name} of the bundled skill"} for p in sorted(SKILL.glob("*.md"))] if SKILL.is_dir() else []
    return out


def explanation(topic: str, limit: int = 1200) -> Tuple[str, Optional[str]]:
    if topic == "flows":
        from esoi.runtime.run_a_solution_flow.flow_text import GRAMMAR
        return GRAMMAR, None
    template = types(load_template())
    if topic in template:
        rows = {r["field_key"]: r["question"] for r in template[topic]}
        parts = [f"What {article(topic)} {topic} is: {rows.get('definition', '')}"]
        if rows.get("what_it_is_not"):
            parts.append(f"What it is not: {rows['what_it_is_not']}")
        links = [r["field_key"] for r in template[topic] if r["field_key"].endswith("_ids")]
        parts.append(f"What it connects to: {', '.join(links) if links else 'the specifications that name it'}.")
        return "\n".join(parts), None
    path = SKILL / f"{topic}.md"
    if path.is_file():
        return path.read_text(encoding="utf-8")[:limit].rstrip() + " ...", None
    return "", f"{topic!r} is not a topic; the specification types are: {', '.join(t['id'] for t in topics() if t['kind'] == 'specification type')} (`esoi learn` lists them and the principles)"


def judge_lacks(spec: str, record: Dict[str, Any], topic: str, paid_ok: bool) -> Tuple[Optional[bool], str]:
    """``(lacks, note)``: the judge's answer, or None with the reason it did not answer."""
    module, _, name = spec.partition(":")
    try:
        loaded = importlib.import_module(module)
        if not paid_ok and declares_paid(Path(loaded.__file__)):
            return None, f"the judge {spec} is declared PAID = True and the call has no --paid-ok, so the person is asked instead"
        return bool((getattr(loaded, name)(record, topic) or {}).get("lacks")), ""
    except (ImportError, AttributeError) as error:
        return None, f"the judge {spec} cannot be loaded ({error}), so the person is asked instead"


def learn(config: Config, topic: str, person: str, explain: bool = False, known: bool = False, apply: bool = False, paid_ok: bool = False) -> Tuple[List[str], Optional[str]]:
    if not topic:
        kinds = [t["id"] for t in topics() if t["kind"] == "specification type"]
        lines = [f"Topics ESOI can explain ({len(kinds)} specification types: {', '.join(kinds)}; then the principles). Pick one by its exact id: `esoi learn TOPIC --person KEY`:"] + [f"  {t['id']}  ({t['kind']}: {t['from']})" for t in topics() if t["kind"] == "specification type"]
        principles = [t for t in topics() if t["kind"] != "specification type"]
        lines.append(f"Principles ({len(principles)}), by id: " + ", ".join(t["id"] for t in principles))
        lines.append("A novice starts with `intent`, then `problem`, `ideal` and `solution`, in that order; a model or a person chooses, ESOI does not read words to guess.")
        return lines, None
    text, error = explanation(topic)
    if error:
        return [], error
    if topic == "flows":   # a reference, not a concept to check the person already knows: printed at once
        return text.splitlines(), None
    store = interactions.store_for(config)
    record = store.load(person) if interactions.resolved(person) else {"knows": []}
    if topic in record.get("knows", []) and not explain:
        return [f"{person} has said they know {topic}; nothing is shown (`--explain` shows it anyway)"], None
    if known:
        if not interactions.resolved(person):
            return [], "recording what a person knows needs the person key the caller supplies (--person KEY)"
        lines = [f"{'recorded' if apply else 'would record (add --apply)'}: {person} knows {topic}, so it is not explained again"]
        if apply:
            record.setdefault("knows", []).append(topic)
            record["revision"] = record.get("revision", 0) + 1
            store.save(person, record)
        return lines, None
    note = ""
    lacks: Optional[bool] = True if explain else None
    spec = os.environ.get(JUDGE_ENV, "").strip()
    if lacks is None and spec:
        lacks, note = judge_lacks(spec, record, topic, paid_ok)
    if lacks is False:
        return [f"the judge says {person or 'the person'} has what {topic} needs; nothing is shown"], None
    if lacks is None:   # the model-free arm: one question, two exact commands
        who = f" --person {shlex.quote(person)}" if person else " --person KEY"
        return [f"Do you already know what {article(topic)} {topic} is in ESOI?", f"  - show: `esoi learn {topic}{who} --explain`", f"  - known: `esoi learn {topic}{who} --known --apply`"] + ([f"({note})"] if note else []), None
    return text.splitlines() + ["", f"(drawn from ESOI's own text; nothing was written for you. When you know it: `esoi learn {topic} --person KEY --known --apply`)"], None
