"""Whose judgement a specification holds: the one standard way ESOI tracks what came from a person and what came from an AI (the skill's principle 10:
"human input and corrections are recorded separately and learned from").

In most work an AI acts as the intent owner and makes the decisions; a person can override any of them. Every judgement recorded for a metric
(a tier 1 rating, ``tier_one``; a correction or choice of a case, ``case_corrections``) carries the same cells:

* ``judge``: who judged, ``ai`` or ``human`` (the line between AI and human input is always kept);
* ``role``: in what capacity, ``owner`` (deciding for the intent, which an AI usually does) or ``rater`` (an assessment the owner weighs);
* ``by``: who, by name or role, or the AI and what it judged from;
* ``evidence``: for a person, where their own words are (a decision id, a link, a commit, a message); for an AI, optional;
* ``date``.

A person's judgement counts over an AI's (the override), when it names ``by`` and ``evidence``: recorded human input is never ignored by default.
A program that must not take a written claim on trust (a study's policy gate, a release gate) names a verifier that checks a person's evidence at
its source:

    [tier_one]
    verifier = "mypackage.approvals:verify"   # verify(config, row) -> (True, "") or (False, why)

Only an answer of exactly ``(True, ...)`` accepts. A gate whose policy needs a person's decision, not an AI's, also sets ``owner = "human"``
in that table (or writes ``by=human`` on the stage): then only a verified person's judgement in the owner role decides (``decides``). A row written before ``role`` existed with ``judge=owner`` reads as a person acting as owner.
``counts`` says how much of a set of specifications came from people and how much from an AI."""
from __future__ import annotations

from typing import Dict, Iterable, Tuple

from esoi.structure.intent_registry import project_code

UNCHECKED = "not yet checked independently"      # said beside each number whose working nobody outside its making has recalculated; the list is in docs/explanation/what-is-esoi.md
JUDGES = ("ai", "human")
ROLES = ("owner", "rater")
LEGACY = {"owner": ("human", "owner")}   # judge=owner, from before role existed
PEOPLE = ("human", "owner")              # judge values that mean a person (owner only in older rows)


def judge_of(row: Dict[str, str]) -> str:
    judge = (row.get("judge") or "").strip()
    return LEGACY[judge][0] if judge in LEGACY else judge


def role_of(row: Dict[str, str]) -> str:
    """The capacity of the judgement: its ``role``, else ``owner`` for an older ``judge=owner`` row, else ``rater``."""
    role = (row.get("role") or "").strip()
    if role:
        return role
    judge = (row.get("judge") or "").strip()
    return LEGACY[judge][1] if judge in LEGACY else "rater"


def is_person(row: Dict[str, str]) -> bool:
    return judge_of(row) == "human"


def is_owner(row: Dict[str, str]) -> bool:
    return role_of(row) == "owner"


def problem(row: Dict[str, str]) -> str:
    """What is missing from a specification's provenance, or an empty string."""
    if judge_of(row) not in JUDGES:
        return f"judge {(row.get('judge') or '').strip()!r} is not one of {', '.join(JUDGES)}"
    if role_of(row) not in ROLES:
        return f"role {(row.get('role') or '').strip()!r} is not one of {', '.join(ROLES)}"
    if is_person(row) and not ((row.get("by") or "").strip() and (row.get("evidence") or "").strip()):
        return "a person's judgement names who (by) and where their own words are (evidence)"
    return ""


def verifier(config):
    """The project's verifier of a person's word (``[tier_one] verifier``, ``module:function``, from the loaded configuration), or ``None``."""
    import importlib
    name = str((getattr(config, "tier_one", None) or {}).get("verifier") or "").strip()
    if not name:
        return None
    if project_code.withhold(f"the verifier {name}"):
        return lambda config, row: (False, "the project's verifier is not run with --no-code")
    module, _, function = name.partition(":")
    try:
        found = getattr(importlib.import_module(module), function)
    except (ImportError, AttributeError, ValueError) as exc:
        raise ValueError(f"[tier_one] verifier = {name!r} cannot be loaded ({exc})") from exc
    if not callable(found):
        raise ValueError(f"[tier_one] verifier = {name!r} is not a function")
    return found


OWNERS = ("any", "human")   # [tier_one] owner: who may decide as the intent owner (default any: an AI usually does, a person overrides)


def person_required(config) -> bool:
    """Whether the project requires a person as the intent owner (``[tier_one] owner = "human"``): a gate whose policy needs a person's decision."""
    owner = str((getattr(config, "tier_one", None) or {}).get("owner") or "any").strip()
    if owner not in OWNERS:
        raise ValueError(f"[tier_one] owner = {owner!r} is not one of {', '.join(OWNERS)}")
    if owner == "human":   # a required person's word that nobody checks is a written claim taken on trust
        checked(config, '[tier_one] owner = "human"')
    return owner == "human"


def stage_requires_person(config, component: str) -> bool:
    """Whether a metric that runs ``component`` writes ``by=human`` on its tier 1 stage, so its case corrections need a person's decision too."""
    from esoi.optimization.leaderboard.cascade_stages import load_stages
    from esoi.structure.intent_registry.registry import harness_arms, load
    for metric in load(config).metrics:
        if component in [c for c, _ in harness_arms(config, metric.get("command", ""))]:
            stages, errors = load_stages(config, metric)
            if not errors and any(s.idea and s.by == "human" for s in stages):
                checked(config, "by=human on a tier 1 stage")
                return True
    return False


def checked(config, what: str) -> None:
    """A required person's word must be checked at its source: refuse a requirement that names no verifier."""
    if verifier(config) is None:
        raise ValueError(f"{what} needs [tier_one] verifier, which checks a person's evidence at its source")


def decides(config, row: Dict[str, str], person: bool = False) -> Tuple[bool, str]:
    """Whether a judgement may decide for the intent: it is in the owner role, it counts (``verified``), and it is a person's when a person is
    required (``person``, or ``[tier_one] owner = "human"``). A rater's judgement is data the owner weighs, never a decision."""
    if not is_owner(row):
        return False, "it is a rater's judgement, which the owner weighs but which decides nothing"
    if (person or person_required(config)) and not is_person(row):
        return False, "a person's decision is required here and this one is an AI's"
    return verified(config, row)


def verified(config, row: Dict[str, str]) -> Tuple[bool, str]:
    """Whether a person's judgement counts: it names ``by`` and ``evidence``, and the project's verifier, when it names one, answers ``(True, ...)``.
    An AI's judgement needs no verifying: it is marked as the AI's and a person's overrides it."""
    if not is_person(row):
        return True, ""
    if not (row.get("evidence") or "").strip():
        return False, "it has no evidence of the person's own words"
    if not (row.get("by") or "").strip():
        return False, "it does not say who (by)"
    check = verifier(config) if config is not None else None
    if check is None:
        return True, ""
    try:
        answer = check(config, row)
    except Exception as exc:   # the project's own code: any error it raises is a refusal with the reason, never an escape
        return False, f"the verifier failed ({type(exc).__name__}: {exc})"
    if isinstance(answer, tuple) and len(answer) == 2 and answer[0] is True:
        return True, ""
    why = answer[1] if isinstance(answer, tuple) and len(answer) == 2 else f"the verifier answered {answer!r}, not (True, why)"
    return False, str(why or "the verifier refused it")


def counts(rows: Iterable[Dict[str, str]]) -> Dict[str, int]:
    """``{"person": n, "ai": n}``: how many of the specifications came from people and how many from an AI."""
    found = {"person": 0, "ai": 0}
    for row in rows:
        found["person" if is_person(row) else "ai"] += 1
    return found
