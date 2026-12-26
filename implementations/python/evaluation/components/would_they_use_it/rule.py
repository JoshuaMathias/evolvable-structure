"""The rule that decides ESOI's overall metric, on plain verdicts: with how many people of a round does it not fail?

A person fails it when, on a task of their own done the ordinary way, they met at least one flaw that clearly justifies "careless", "novice" or "I can't rely on this", and no supported way of ESOI takes care of it.
``person_result`` judges one person, ``round_result`` one round, and ``replay`` reads all rounds in order and says what comes next. Rounds are never added together.

A finding holds ``found`` (a few words), ``true``, ``weights`` (one from each of the two blind judges), ``change`` (would the owner have changed it, had they thought of it: ``yes`` or ``no`` from each), and from the
third judge, who has the log: ``met``, ``supported_way`` with ``way_worked`` (tried, not assumed) and ``misleads``. ``same_as`` names the same finding in this or an earlier round, and ``recheck`` how its fix was checked."""
from __future__ import annotations

from typing import Any, Dict, List, NamedTuple, Optional

from esoi.optimization.leaderboard.stats import wilson_interval

GATES = {3: 3, 10: 8, 30: 24, 100: 90}                      # how many people, and with how many it must not fail
AFTER = {3: 10, 10: 30, 30: 100, 100: None}                 # what a passed gate opens
AGAIN = {3: 3, 10: 10, 30: 10, 100: 10}                     # where a missed gate goes back to, after the fixes and with new people
WEIGHTS = ("no", "partly", "clearly")
MET = ("met", "brought forward", "unclear", "probed")
MISLEADS = ("", "false statement", "unnoticed wrong result")   # nobody looks for a way around what they have no sign of
RECHECKS = ("test:", "read:")
Finding = Dict[str, Any]
Round = Dict[str, Any]


class Next(NamedTuple):
    """What follows the rounds so far."""
    gate: Optional[int]          # how many people the next round asks; None when the last gate is passed
    why: str
    stop: str                    # why to look at the metric and the design before any other round; blank when nothing says so
    problems: List[str]          # where the rounds so far broke their order


def weight(finding: Finding) -> str:
    """The stricter of the two judges stands."""
    return max(finding["weights"], key=WEIGHTS.index)


def met(finding: Finding) -> bool:
    """What was brought forward and what is unclear count as met."""
    return finding["met"] != "probed"


def taken_care_of(finding: Finding) -> bool:
    """Whether a supported way that was tried excuses it. A false statement or a wrong result that nobody notices is never excused."""
    return bool(finding.get("supported_way") and finding.get("way_worked")) and not finding.get("misleads")


def fails(finding: Finding) -> bool:
    return finding["true"] and weight(finding) == "clearly" and met(finding) and not taken_care_of(finding)


def to_change(finding: Finding) -> bool:
    """What the owner would have changed, had they thought of it. One judge who says so is enough, and it counts however it was found."""
    return finding["true"] and "yes" in finding["change"]


def person_result(person: Dict[str, Any]) -> Dict[str, Any]:
    findings = person["findings"]
    against = [one for one in findings if fails(one)]
    clear = [one for one in findings if one["true"] and weight(one) == "clearly" and not fails(one)]
    if against:
        why = "; ".join(one["found"] for one in against)
    elif not findings:
        why = "Nothing was found"
    else:
        why = "Nothing that clearly counts was met" + (f"; found on purpose or taken care of by a supported way: {'; '.join(one['found'] for one in clear)}" if clear else "")
    return {"passed": not against, "why": why[:1].upper() + why[1:], "findings": len(findings), "change": sum(map(to_change, findings)), "new": sum(to_change(one) and not one.get("same_as") for one in findings),
            "agree": sum((one["weights"][0] == "clearly") == (one["weights"][1] == "clearly") for one in findings)}


def is_void(one: Round) -> bool:
    """The people who got the copy with hidden faults missed most of them, so the round can't show that a flaw would have been noticed."""
    return 2 * one["hidden"]["met"] < one["hidden"]["planted"]


def new_each(one: Round, first: int = 0) -> float:
    """New findings to change per person, over everybody or over the first so many."""
    people = one["people"][:first or None]
    return round(sum(person_result(person)["new"] for person in people) / len(people), 2)


def round_result(one: Round, before: Optional[Round] = None) -> Dict[str, Any]:
    """The result of one round. ``before`` is the last round with thirty people, which a round with a hundred is compared with."""
    each = [person_result(person) for person in one["people"]]
    count, held = len(each), sum(person["passed"] for person in each)
    low, high = wilson_interval(held, count)
    fewer = one["gate"] != 100 or (before is not None and new_each(one, 30) < new_each(before))
    void = is_void(one)
    return {"void": void, "passed": not void and held >= GATES[one["gate"]] and fewer, "people": count, "held": held, "share": round(held / count, 3), "low": round(low, 2), "high": round(high, 2),
            "fewer_new": fewer, "change": sum(person["change"] for person in each), "new_each": new_each(one), "agree": sum(person["agree"] for person in each),
            "findings": sum(person["findings"] for person in each), "hidden_met": one["hidden"]["met"], "hidden": one["hidden"]["planted"]}


def faults(one: Round) -> List[str]:
    """What is wrong or missing in a round as it is written down. Nothing is guessed: a verdict that isn't there is asked for."""
    found = [] if one.get("gate") in GATES else [f"The gate is one of {', '.join(map(str, GATES))}"]
    if len(one["people"]) != one.get("gate"):
        found.append(f"{len(one['people'])} people were counted where the gate asks {one.get('gate')}")
    if len({person["id"] for person in one["people"]}) != len(one["people"]):
        found.append("Somebody is counted twice")
    hidden = one.get("hidden") or {}
    if not 0 <= hidden.get("met", -1) <= hidden.get("planted", 0) or not hidden.get("planted"):
        found.append("Say how many faults were hidden (at least one) and how many of them the uncounted people met")
    names = [finding["id"] for person in one["people"] for finding in person["findings"]]
    found += [f"{name} stands twice" for name in sorted({name for name in names if names.count(name) > 1})]
    for finding in (finding for person in one["people"] for finding in person["findings"]):
        wrong = [key for key, right in (("found", bool(finding.get("found"))), ("true", isinstance(finding.get("true"), bool)), ("met", finding.get("met") in MET),
                                        ("weights", len(finding.get("weights", [])) == 2 and set(finding["weights"]) <= set(WEIGHTS)), ("misleads", finding.get("misleads") in MISLEADS),
                                        ("change", len(finding.get("change", [])) == 2 and set(finding["change"]) <= {"yes", "no"}),
                                        ("recheck", not finding.get("recheck") or finding["recheck"].startswith(RECHECKS))) if not right]
        found += [f"{finding['id']}: {key} is missing or isn't one of the answers" for key in wrong]
    return found


def stop_reason(done: List[Round], results: List[Dict[str, Any]]) -> str:
    """Nobody of three, or two misses in a row at one gate: look at the metric and the design first."""
    if not done or results[-1]["passed"]:
        return ""
    if done[-1]["gate"] == 3 and results[-1]["held"] == 0:
        return "it failed with all three"
    same = [result["passed"] for one, result in zip(done, results) if one["gate"] == done[-1]["gate"]]
    return f"the gate of {done[-1]['gate']} was missed twice in a row" if same[-2:] == [False, False] else ""


def replay(rounds: List[Round]) -> Next:
    """Read the rounds in order: which gate is next, and where the order was broken. A void round counts for nothing and is asked again with other people."""
    gate, why, problems = 3, "No round yet", []   # type: Optional[int], str, List[str]
    done: List[Round] = []
    results: List[Dict[str, Any]] = []
    met_before: set = set()
    for one in rounds:
        name, stop = f"Round {one['round']}", stop_reason(done, results)
        if one["gate"] != gate:
            problems.append(f"{name} asked {one['gate']} people where {gate or 'nobody'} came next")
        if done and not results[-1]["passed"] and one["version"] == done[-1]["version"]:
            problems.append(f"{name} was run on the version that missed the gate before, without a fix")
        if stop and not one.get("looked"):
            problems.append(f"{name} went on although {stop}: write under `looked` what was decided about the metric and the design")
        counted = {person["id"] for person in one["people"]}
        if one["gate"] < 30 and (again := sorted(counted & met_before)):
            problems.append(f"{name} counted people who had looked before: {', '.join(again)}")
        met_before |= counted | set(one["hidden"].get("people", []))
        if is_void(one):
            why = f"{name} is void: most hidden faults were missed. Ask as many other people"
            continue
        result = round_result(one, next((old for old in reversed(done) if old["gate"] == 30), None))
        done.append(one)
        results.append(result)
        gate = AFTER[one["gate"]] if result["passed"] else AGAIN[one["gate"]]
        why = f"{name} {'passed' if result['passed'] else 'missed'} the gate: {result['held']} of {result['people']}, where {GATES[one['gate']]} are needed"
        why += "" if result["fewer_new"] else ", and its first thirty people didn't bring fewer new findings than the thirty of Tier 4"
    return Next(gate, why, stop_reason(done, results), problems)
