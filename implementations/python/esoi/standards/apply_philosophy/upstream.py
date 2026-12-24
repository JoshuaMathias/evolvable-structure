"""Review upstream: the chain from a recorded judgement to what it rests on, and the question to ask its owner when the reasoning does not match.

An AI that doubts a judgement walks upstream until it understands the reasoning: the judgement, then the earlier judgements it built on, then the assumptions applied (each with its holder, source and the
holder's own interpretations), then the framework (its layers and which of the author's assumptions a person's replaced). If the reasoning still does not match, the
owner is asked whether to change an assumption or anything along the way. This module only produces the chain and the question; the adopter delivers the question
(one application as a request for a decision, a person's tool as a prompt). Deterministic: no model is called.
"""
from __future__ import annotations

from typing import Any, Dict, List, Mapping


def chain(record: Mapping[str, Any], framework: Mapping[str, Any], decision: str = "", solution: str = "") -> List[Dict[str, Any]]:
    """The steps upstream of a judgement, nearest first. ``record`` is what Apply philosophy returned (``judgement``, ``assumptions_applied``)."""
    held = {a["id"]: a for a in framework.get("assumptions", [])}
    applied = []
    for item in record.get("assumptions_applied", []):
        found = held.get(item["id"], {})
        applied.append({"id": item["id"], "text": found.get("text", ""), "kind": found.get("kind", ""), "holder": found.get("holder", ""), "source": found.get("source", ""),
                        "interpretations": [i["text"] for i in found.get("interpretations", [])], "how": item.get("how", "")})
    return [{"step": "application", "decision": decision, "solution": solution},
            {"step": "judgement", "judgement": record.get("judgement", "")},
            {"step": "earlier judgements", "judgements": [dict(e) for e in record.get("earlier_applied", [])]},
            {"step": "assumptions applied", "assumptions": applied},
            {"step": "framework", "fingerprint": framework.get("fingerprint", ""), "layers": framework.get("layers", []), "replaced": framework.get("replaced", []),
             "philosophy": (framework.get("philosophy") or {}).get("text", "")}]


def question(steps: List[Dict[str, Any]]) -> str:
    """The question for the owner, naming each assumption and the application they could change. No em dashes."""
    application, applied = steps[0], steps[3]["assumptions"]
    named = "; ".join(f"[{a['id']}] \"{a['text']}\" (held by {a['holder'] or 'the framework'})" for a in applied) or "no assumption was recorded for it"
    asked = f"for the decision \"{application['decision']}\"" if application["decision"] else "for this decision"
    return (f"The judgement {asked} rests on these assumptions: {named}. Its reasoning did not match what was expected after reviewing upstream. "
            "Do you want to change any of these assumptions, or anything else along the way (the decision as asked, the solution it was asked for, an earlier judgement it built on, or the framework's layers)?")


def review(record: Mapping[str, Any], framework: Mapping[str, Any], decision: str = "", solution: str = "") -> Dict[str, Any]:
    """``{upstream, owner_question}`` for a recorded judgement."""
    steps = chain(record, framework, decision, solution)
    return {"upstream": steps, "owner_question": question(steps)}
