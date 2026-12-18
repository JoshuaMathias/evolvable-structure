"""Weights decided by Apply philosophy: the interpretive framework of the call judges how weight is shared among parts, given what is known about them.

``evidence`` holds ``known``: statements about the parts, each ``{"claim": "...", "basis": "evidence" | "perspective"}`` (for example the owner's
view that one part matters more is a perspective). The decision goes to Apply philosophy with the parts and what is known, and its judgement is the
weights as a JSON object; they are checked to name exactly the parts, to be positive, and are normalized to sum to 1. Which assumptions decided is
shown beside the weights, so a different framework gives different weights and says why. Nothing here is a default weight: with no model or no
parsable judgement it raises.
"""
from __future__ import annotations

import ast
import json
import re
from typing import Any, Dict, Mapping, Sequence

from esoi.optimization.measurement_harness.weighing import shares

DECISION = ("Share one whole of weight among these parts of a metric: {parts}. What is known about them: {known}. "
            "Put the weights in the judgement as a JSON object that maps each part's exact name to its weight as a decimal number, summing to 1, and explain in the same text only if needed.")


def decision_text(parts: Sequence[str], known: Sequence[Mapping[str, str]]) -> str:
    stated = "; ".join(f"{k.get('claim', '')} (basis: {k.get('basis', 'perspective')})" for k in known) or "nothing distinguishes the parts"
    return DECISION.format(parts=", ".join(parts), known=stated)


def number(value: Any) -> float:
    """A weight as a number: a decimal, a fraction (``1/3``) or a percentage (``25%``)."""
    text = str(value).strip()
    if text.endswith("%"):
        return float(text[:-1]) / 100
    if "/" in text:
        top, _, bottom = text.partition("/")
        return float(top) / float(bottom)
    return float(text)


def mapping(text: str) -> Mapping[str, Any]:
    """The object a judgement writes, in JSON or with single quotes."""
    try:
        return json.loads(text)
    except ValueError:
        return ast.literal_eval(text)


def weigh(parts: Sequence[str], evidence: Mapping[str, Any], judge: Any) -> Dict[str, Any]:
    """``judge(decision, solution)`` is Apply philosophy's ``apply``; the weights come from its judgement."""
    names = shares.check_parts(parts)
    judged = judge(decision_text(names, evidence.get("known") or []), "weighing-metric-parts")
    found = re.search(r"\{[^{}]*\}", judged["judgement"], re.S)
    if not found:
        raise ValueError("the judgement holds no weights: " + judged["judgement"][:120])
    raw = {str(k): number(v) for k, v in mapping(found.group(0)).items()}
    if set(raw) != set(names):
        raise ValueError(f"the judgement weighs {sorted(raw)}, not the parts {names}")
    applied = ", ".join(a["id"] for a in judged["assumptions_applied"])
    return shares.result(shares.normalized(raw), f"judged by Apply philosophy under framework {judged['framework']}; assumptions applied: {applied}",
                         assumptions_applied=judged["assumptions_applied"], framework=judged["framework"])
