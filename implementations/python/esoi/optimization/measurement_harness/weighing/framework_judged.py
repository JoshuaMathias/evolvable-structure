"""Weights from the interpretive framework's judgement of STRUCTURE, shared by code: the model never writes a weight.

``evidence`` holds ``known``: statements about the parts, each ``{"claim": "...", "basis": "evidence" | "perspective"}`` (the intent owner's own
stated priority is basis "owner", anyone else's view is "perspective"). The framework of the call, through Apply philosophy, judges only the structure: which parts stand as their own node,
which are grouped, and which differences are known given what the framework counts as knowing. The structure is a tree written as nested lists, a part
name or a list of items that are siblings (``["accuracy", ["cost", "time"]]``). Code then shares weight equally among the siblings at each named node
(the author's D2 and D3), so the same structure always gives the same weights: ``["accuracy", ["cost", "time"]]`` is 0.5, 0.25, 0.25 and
``["accuracy", "cost", "time"]`` is a third each. A different framework changes the structure it judges, and so the shares, and names the assumptions
that decided it. Nothing here is a default weight: with no model or no readable structure it raises.
"""
from __future__ import annotations

import ast
import json
import re
from typing import Any, Dict, List, Mapping, Sequence, Union

from esoi.optimization.measurement_harness.weighing import shares

Tree = Union[str, List[Any]]
DECISION = ("Decide the structure of these parts of a metric, and nothing else: {parts}. What is known about them: {known}. "
            "Answer in the judgement as one JSON list. Each item is a part's exact name, or a nested list that groups parts which have no known difference "
            "from each other. Siblings in a list are the options among which weight is shared; a part that is known to matter more than others stands as its own "
            "item beside the group of the others; parts with no known difference are siblings. Every part appears exactly once. Do not write any weight or number. "
            "A claim's basis is one of: evidence (a test or measurement), owner (the intent owner's own stated priority for their own intent), or perspective (anyone else's view). "
            "Judge what counts as known by the framework: a claim whose basis the framework does not accept as knowing is not a known difference.")


ROOTS = ("D2", "D3", "D4", "D5")   # the root judgements of derived_judgements.json that bear on a structure: no known difference, groups, "matters more", the owner's perspective


# The root judgements build on each other, so they are derived in this order and each is given the judgements it depends on (and records which it applied).
DEPENDS = {"D1": [], "D2": ["D1"], "D3": ["D2"], "D4": ["D2", "D3"], "D5": ["D4"], "D6": ["D2", "D5"], "D7": ["D1"]}


def derive(judge: Any, entries: Mapping[str, Mapping[str, Any]], wanted: Sequence[str], model: str = "", regenerate: Any = None, replaced: Sequence[str] = ()) -> Dict[str, Dict[str, Any]]:
    """Apply philosophy's judgement of each wanted root decision, after the ones it depends on, each shown the judgements it depends on.
    ``entries`` are the recorded roots (``decision``, and ``judgement`` once recorded). A judgement the owner confirmed (``confirmed``) is never regenerated and
    carries over to a person's framework as it stands, unless the merge ``replaced`` one of the assumptions it applied: only then is it derived again, and the new record says which replaced assumption triggered it (``rederived_because``); ``regenerate`` names the ones to derive again (all the others stand as recorded), and ``None`` derives every one that is not confirmed."""
    done: Dict[str, Dict[str, Any]] = {}

    def get(key: str) -> Dict[str, Any]:
        if key not in done:
            entry = entries[key]
            triggers = sorted({a["id"] for a in entry.get("assumptions_applied", [])} & set(replaced)) if entry.get("confirmed") else []
            if (entry.get("confirmed") and not triggers) or (regenerate is not None and key not in regenerate and entry.get("judgement")):
                done[key] = {"judgement": entry["judgement"], "assumptions_applied": entry.get("assumptions_applied", []), "earlier_applied": entry.get("earlier_applied", []),
                             "framework": "", "model": "", "confirmed": entry.get("confirmed")}
            else:
                prior = [{"id": d, "decision": entries[d]["decision"], "judgement": get(d)["judgement"]} for d in DEPENDS[key]]
                done[key] = judge.apply(entry["decision"], "weighing-metric-parts", model=model, prior=prior)
                if triggers:
                    done[key] = {**done[key], "rederived_because": triggers}
        return done[key]
    return {key: get(key) for key in wanted}


def decision_text(parts: Sequence[str], known: Sequence[Mapping[str, str]], roots: Sequence[str] = ()) -> str:
    stated = "; ".join(f"{k.get('claim', '')} (basis: {k.get('basis', 'perspective')})" for k in known) or "nothing distinguishes the parts"
    derived = ("Judgements already derived from this framework, which this decision follows:\n" + "\n".join(f"- {r}" for r in roots) + "\n\n") if roots else ""
    return derived + DECISION.format(parts=", ".join(parts), known=stated)


def read_tree(text: str) -> Tree:
    """The list a judgement writes, in JSON or with single quotes."""
    found = re.search(r"\[.*\]", text, re.S)
    if not found:
        raise ValueError("the judgement holds no structure: " + text[:120])
    try:
        return json.loads(found.group(0))
    except ValueError:
        return ast.literal_eval(found.group(0))


def leaves(tree: Tree) -> List[str]:
    return [tree] if isinstance(tree, str) else [leaf for item in tree for leaf in leaves(item)]


def share_out(tree: Tree, whole: float = 1.0) -> Dict[str, float]:
    """Equal shares among the siblings at each node (D2), the node's own share being what its parent gave it (D3)."""
    if isinstance(tree, str):
        return {tree: whole}
    out: Dict[str, float] = {}
    for item in tree:
        out.update(share_out(item, whole / len(tree)))
    return out


def weigh(parts: Sequence[str], evidence: Mapping[str, Any], judge: Any, roots: Sequence[str] = ()) -> Dict[str, Any]:
    """``judge(decision, solution)`` is Apply philosophy's ``apply``; its judgement is the structure, and code computes the weights from it."""
    names = shares.check_parts(parts)
    judged = judge(decision_text(names, evidence.get("known") or [], roots), "weighing-metric-parts")
    tree = read_tree(judged["judgement"])
    if sorted(leaves(tree)) != sorted(names):
        raise ValueError(f"the structure names {sorted(leaves(tree))}, not exactly the parts {names}")
    applied = ", ".join(a["id"] for a in judged["assumptions_applied"])
    return shares.result(shares.normalized(share_out(tree)),
                         f"structure judged by Apply philosophy under framework {judged['framework']} ({json.dumps(tree)}), shared equally among siblings at each node; assumptions applied: {applied}",
                         structure=tree, assumptions_applied=judged["assumptions_applied"], framework=judged["framework"])
