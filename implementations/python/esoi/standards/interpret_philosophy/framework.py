"""The interpretive framework as data: a philosophy and assumptions by kind, each assumption with an id, its text, its kind and its source.

The author's framework is the default layer (``author_framework.json`` beside this file). A person's layer, or a project's own file, states
assumptions in the same shape; ``merge`` keeps the author's assumption wherever the layer says nothing for it and drops it only where the
layer's contradicts it (which ones contradict is a judgement the caller supplies, see ``judged_merge``). Nothing here calls a model.

A layer file is JSON or TOML: ``{"holder": "Name", "assumptions": [{"kind": "epistemological", "text": "...", "id": "optional"}]}``, or
``{"epistemological": ["..."], "axiological": ["..."]}``.
"""
from __future__ import annotations

import copy
import hashlib
import json
import tomllib
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence

KINDS = ("ontological", "epistemological", "axiological", "methodological")
AUTHOR_FILE = Path(__file__).with_name("author_framework.json")


def author_framework() -> Dict[str, Any]:
    """The author's framework, as the default layer: philosophy, kinds (what each asks and how a judgement follows) and assumptions."""
    data = json.loads(AUTHOR_FILE.read_text(encoding="utf-8"))
    data["layers"] = [{"holder": data["holder"], "assumptions": len(data["assumptions"])}]
    data["replaced"] = []
    data["fingerprint"] = fingerprint(data)
    return data


def fingerprint(framework: Mapping[str, Any]) -> str:
    """Twelve hex characters that change when the philosophy or any assumption's id, kind or text changes (sources and notes do not count; an assumption's interpretations do)."""
    core = {"philosophy": (framework.get("philosophy") or {}).get("text", ""),
            "assumptions": sorted([a["id"], a["kind"], a["text"], [i["text"] for i in a.get("interpretations", [])]] for a in framework.get("assumptions", []))}
    return hashlib.sha256(json.dumps(core, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:12]


def normalize_layer(layer: Mapping[str, Any]) -> Dict[str, Any]:
    """A person's or project's layer in the framework's shape: every assumption has an id, text, kind and source. A layer that already
    is a resolved framework (it carries a fingerprint) is returned as it is."""
    if layer.get("fingerprint"):
        return dict(layer)
    holder = str(layer.get("holder") or "a person").strip()
    given = layer.get("assumptions")
    if given is None:
        given = [{"kind": kind, "text": text} for kind in KINDS for text in layer.get(kind, []) or []]
    out: List[Dict[str, Any]] = []
    for number, item in enumerate(given, 1):
        entry = {"text": item} if isinstance(item, str) else dict(item)
        kind = str(entry.get("kind", "")).strip().lower()
        text = str(entry.get("text", "")).strip()
        if kind not in KINDS or not text:
            raise ValueError(f"an assumption needs a kind (one of {', '.join(KINDS)}) and its text, got {entry!r}")
        out.append({"id": entry.get("id") or f"{holder.lower().replace(' ', '-')}-{kind}-{number}", "kind": kind, "text": text, "holder": holder,
                    "source": f"person:{holder}", "cited": entry.get("cited", "")})
    return {"holder": holder, "philosophy": layer.get("philosophy"), "assumptions": out}


def load_layer(path: Path) -> Dict[str, Any]:
    """A layer file (JSON or TOML) read and normalized."""
    text = Path(path).read_text(encoding="utf-8")
    data = tomllib.loads(text) if str(path).endswith(".toml") else json.loads(text)
    return normalize_layer(data)


def merge(base: Mapping[str, Any], layer: Mapping[str, Any], contradicted: Mapping[str, Sequence[str]]) -> Dict[str, Any]:
    """One framework from the base and a layer. ``contradicted`` maps each of the layer's assumption ids to the base assumption ids it contradicts.
    A base assumption stays unless a layer assumption contradicts it; every layer assumption is added."""
    out = copy.deepcopy(dict(base))
    known = {a["id"] for a in base["assumptions"]}
    dropped: Dict[str, str] = {}
    for mine, theirs in contradicted.items():
        for other in theirs:
            if other in known:
                dropped[other] = mine
    out["assumptions"] = [a for a in base["assumptions"] if a["id"] not in dropped] + [dict(a) for a in layer["assumptions"]]
    out["layers"] = list(base.get("layers", [])) + [{"holder": layer.get("holder", "a person"), "assumptions": len(layer["assumptions"])}]
    out["replaced"] = list(base.get("replaced", [])) + [{"id": o, "by": b} for o, b in sorted(dropped.items())]
    if layer.get("philosophy"):
        out["person_philosophy"] = layer["philosophy"]
    out["fingerprint"] = fingerprint(out)
    return out


def render(framework: Mapping[str, Any]) -> str:
    """The framework as text for a prompt: the philosophy, then for each kind what it asks, how a judgement follows and its assumptions with ids."""
    philosophy = framework.get("philosophy") or {}
    lines = [f"Interpretive framework ({framework.get('fingerprint', '')}). Philosophy: {philosophy.get('name', '')}. {philosophy.get('text', '')}"]
    if framework.get("person_philosophy"):
        lines.append(f"The person's own philosophy: {framework['person_philosophy']}")
    for kind in KINDS:
        info = (framework.get("kinds") or {}).get(kind, {})
        lines.append(f"{kind.capitalize()} ({info.get('asks', '')}) A judgement follows: {info.get('judgement_follows', '')}")
        found = [a for a in framework.get("assumptions", []) if a["kind"] == kind]
        for a in found:
            lines.append(f"- [{a['id']}] {a['text']}")
            lines += [f"  The holder's own interpretation ({i['holder']}, {i['date']}): {i['text']}" for i in a.get("interpretations", [])]
        lines += [] if found else ["- (none stated)"]
    return "\n".join(lines)


def project_layer(root: Optional[Path], table: Mapping[str, Any]) -> Optional[Dict[str, Any]]:
    """The layer of a project's ``[philosophy] assumptions = "file"`` (relative to its root), or None when it names none."""
    named = str(table.get("assumptions") or "").strip()
    if not named or root is None:
        return None
    path = Path(named) if Path(named).is_absolute() else Path(root) / named
    if not path.is_file():
        raise ValueError(f"[philosophy] assumptions names {named}, which is not a file")
    return load_layer(path)
