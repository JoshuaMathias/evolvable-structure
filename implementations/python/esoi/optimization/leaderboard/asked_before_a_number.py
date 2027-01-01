"""What has to be known about results noted by hand before anything says how rarely chance would give them, or proposes a way: the one gate every such number passes (``unknown``).

A chance figure assumes that the results are separate events, that both ways were tried under the same conditions and that each result weighs the same; and no number makes up for something that
must not happen. Nobody but the people who were there knows these things, so where one isn't known it is asked, once and only when a figure would follow from it, and the figure waits.

The answers are knowledge items of the solution, like those to the questions asked before a way is tried (``noted_by_hand.ASKED``), each beginning with its question's words. An answer about results names how
many there were, so it says nothing of later ones."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import closed_answers
from esoi.optimization.leaderboard.noted_by_hand import SHARE, Try, figure, said_about
from esoi.terminal_text import amount, quoted, word

UNEQUAL = 3      # one share out of three times as many as another weighs too differently to be one try like it
Held = Dict[str, List[Try]]


@dataclass(frozen=True)
class Open:
    """One thing that isn't known yet: its question, the command that answers it, and what it is about in a word or two."""
    question: str
    command: str
    label: str
    claim: str = ""      # the words an answer to it is kept under; blank where the command notes a result
    choices: Tuple[Mapping[str, str], ...] = ()      # what an answer that wasn't read can mean, each with its command

    @property
    def text(self) -> str:
        return in_a_line(self.question, self.command, self.choices)


def in_a_line(question: str, command: str, choices: Sequence[Mapping[str, str]] = ()) -> str:
    """A question with its command, and before it each thing the answer that was given can mean."""
    return question + "".join(f" {n} {one['label']}: `{one['command']}`." for n, one in enumerate(choices, 1)) + ("" if any(one["command"] == command for one in choices) else f"{' Or in other words:' if choices else ''} `{command}`")


BEGINS = {"who": "who decides", "never": "must not happen", "often": "how often", "look": "the day to look", "alike": "same conditions", "harm": "it happened with", "separate": "separate events with"}      # how an answer says which question it is for


def answer_command(solution_id: str, key: str = "", way: str = "") -> str:
    """The command that answers one question about a solution, or with no ``key`` the one that is open."""
    about_what = f"{BEGINS[key]}{f' {way}' if way else ''}: " if key else ""
    return f"esoi answer {solution_id} {quoted(about_what + 'YOUR ANSWER')} --apply"


def choices(solution_id: str, key: str, way: str = "", kept: bool = True) -> Tuple[Mapping[str, str], ...]:
    """What can be answered to a question that has a list, each with the command that says it. ``kept``: words were given before, and stay beside it."""
    about_what = f"{BEGINS[key]}{f' {way}' if way else ''}"
    return tuple({"label": one.label, "command": f"esoi answer {solution_id} " + (f"{quoted(about_what)} --meaning {quoted(one.meaning)}" if kept else quoted(f"{about_what}: {one.meaning}")) + " --apply"} for one in closed_answers.choices(key))


def not_read(said: str) -> str:
    """How the question begins once an answer was kept and not read."""
    return f"You said: “{closed_answers.words_of(said)}”. That is kept, and ESOI reads no sentences. "


def note_again(solution_id: str, one: Try, *more: str) -> str:
    """The command that says a result again with something added, which replaces the note it repeats."""
    ends = f" ({one.by})"
    reason = one.reason.removesuffix(ends) if one.by else one.reason
    metric = f" --metric {one.metric_id}" if one.metric_id else ""
    return (f"esoi attest {solution_id} {one.impl} --result {word(one.said)} --on {one.date}{metric}" + (f" --reason {quoted(reason)}" if reason else "") + (f" --by {quoted(one.by)}" if one.by else "")
            + (f" --where {quoted(one.condition)}" if one.condition else "") + "".join(f" {word}" for word in more))


def covers(answer: Tuple[str, str, str], position: int, date: str) -> bool:
    """Whether an answer speaks of the result at this place in the order they were noted: the first so many, or, where it names no number, those up to its day."""
    lead, _, day = answer
    first = re.search(r"\bfirst (\d+)\b", lead)
    return position < int(first[1]) if first else not day or date <= day


def about(lead: str, impl: str) -> bool:
    return re.search(rf"\bof {re.escape(impl)}(?![\w-])", lead) is not None


def same_notes(found: List[Try]) -> List[Tuple[int, Try]]:
    """The results that say nothing an earlier one of the same way doesn't: the same day, result, words and place."""
    seen, out = set(), []
    for n, one in enumerate(found):
        key = (one.date, one.said, one.reason, one.condition)
        if key in seen:
            out.append((n, one))
        seen.add(key)
    return out


def harm(config: Any, solution_id: str, held: Held, never: str) -> Tuple[Optional[Open], str]:
    """Whether what must not happen did, for each result that doesn't say; and what nobody can say of it. What happened on a day that nobody knows is never put to a result."""
    if not never:
        return None, ""
    unknown, sometime = [], []
    said = said_about(config, solution_id, "harm")
    for impl, found in held.items():
        mine = [a for a in said if about(a[0], impl)]
        silent = [(n, one) for n, one in enumerate(found) if not (one.crossed or one.happened or one.kept)]
        told = {n: next((a[1] for a in reversed(mine) if covers(a, n, one.date)), None) for n, one in silent}
        means = {n: closed_answers.read("harm", told[n]).meaning if told[n] else "" for n, _ in silent}
        unknown += [impl] if "unknown" in means.values() else []
        sometime += [impl] if "sometime" in means.values() else []
        silent = [(n, one) for n, one in silent if means[n] not in ("no", "unknown", "sometime")]
        if not silent:
            continue
        answer, claim = next((told[n] for n, _ in silent if told[n]), ""), f"Whether it happened with the first {len(found)} results of {impl}"
        question = f"Did this happen with {impl}: {never}? {amount(len(silent), 'result')} of it {'does' if len(silent) == 1 else 'do'}n't say."
        meaning = closed_answers.read("harm", answer).meaning if answer else ""
        if meaning == "yes":
            first = next(one for n, one in silent if told[n] == answer)
            return Open(f"You said that this happened with {impl}: {never}. With which result? Say that one again with what happened. This is the first that doesn't say:", note_again(solution_id, first, '--crossed "WHAT HAPPENED"'), "Must not happen",
                        choices=tuple(one for one in choices(solution_id, "harm", impl) if closed_answers.SOMETIME in one["command"])), ""
        command = answer_command(solution_id, "harm", impl)
        if answer and not meaning:
            return Open(f"{not_read(answer)}{question}", command, "Must not happen", claim, choices(solution_id, "harm", impl)), ""
        return Open(question + " Answer yes, no or don't know.", command, "Must not happen", claim), ""
    return None, "; ".join([f"this happened with {' and '.join(sometime)} on a day that nobody can name, so a person has to decide whether it rules that out: {never}"] * bool(sometime)
                           + [f"nobody can say whether this happened with {' and '.join(unknown)}: {never}"] * bool(unknown))


def separate(config: Any, solution_id: str, held: Held) -> Tuple[Optional[Open], Held]:
    """Whether notes that read the same were separate events; and the results without the repeats, where they were not."""
    said, kept = said_about(config, solution_id, "separate"), dict(held)
    for impl, found in held.items():
        mine = [a for a in said if about(a[0], impl) or " of " not in a[0]]
        repeats = {}
        for n, one in same_notes(found):
            answer = next((a[1] for a in reversed(mine) if covers(a, n, one.date)), "")
            meaning = closed_answers.read("separate", answer).meaning if answer else ""
            if not meaning:
                many = 1 + sum(1 for _, other in same_notes(found) if (other.date, other.said, other.reason, other.condition) == (one.date, one.said, one.reason, one.condition))
                words = f" “{one.reason}”" if one.reason else ""
                return Open((not_read(answer) if answer else "") + f"{many} notes of {impl} say the same: {one.said}{words} on {one.date}. Was each a separate event, such as another day, person or batch? Answer yes, or no if it is one event noted {many} times.",
                            answer_command(solution_id, "separate", impl), "Separate events", f"Whether each of the first {len(found)} results of {impl} was a separate event", choices(solution_id, "separate", impl) if answer else ()), held
            repeats[n] = meaning != "yes"      # what nobody can say counts as one event
        kept[impl] = [one for n, one in enumerate(found) if not repeats.get(n)]
    return None, kept


def alike(config: Any, solution_id: str, held: Held) -> Tuple[Optional[Open], str]:
    """Whether the ways were tried under the same conditions, unless each result says where it was; and what differed, where they were not."""
    places = {one.condition for found in held.values() for one in found}
    if "" not in places and len(places) > 1:
        return None, ""
    said = said_about(config, solution_id, "alike")
    answer = said[-1][1] if said else ""
    if "" not in places and closed_answers.read("alike", answer).meaning not in ("no", "unknown"):      # one place for all of them tells nothing apart, so it doesn't take back a "no"
        return None, ""
    meaning = closed_answers.read("alike", answer).meaning if answer else "unknown" if said else ""
    if not meaning:
        return Open(f"{not_read(answer) if said else ''}Were {' and '.join(held)} tried under the same conditions: the same kind of work, people, places and days? If each person or team had only one of them, the answer is no. Answer yes, no or don't know.", answer_command(solution_id, "alike"), "Same conditions",
                    "Whether the ways were tried under the same conditions", choices(solution_id, "alike") if said else ()), ""
    words = f" ({closed_answers.words_of(answer)})" if answer else ""
    return None, {"yes": "", "unknown": f"nobody can say whether the ways were tried under the same conditions{words}", "no": f"the ways were not tried under the same conditions{words}"}[meaning]


def sizes(solution_id: str, held: Held) -> Optional[Open]:
    """Whether the results weigh the same: a share of 1 and a share of 1000 don't, and neither do one try and a vote of thirty."""
    shares = [(impl, one) for impl, found in held.items() for one in found if one.result.kind == SHARE and one.result.of]
    tries = [(impl, one) for impl, one in shares if not one.each]
    if not tries or not (unequal([one for _, one in tries]) or len(tries) < len(shares)):
        return None
    impl, one = max(tries, key=lambda t: t[1].result.of)
    small, large = (f(shares, key=lambda t: t[1].result.of)[1].said for f in (min, max))
    return Open(f"How many cases does each result hold? {small} and {large} can't weigh the same as one try each. If every one of them counts by itself, repeat each such note with --each-separate added, which replaces it.",
                note_again(solution_id, one, "--each-separate"), "How many each holds")


def unequal(found: List[Try]) -> bool:
    """Whether shares among these are out of numbers too different to be averaged as equals."""
    of = [one.result.of for one in found if one.result.of and not one.each]
    return bool(of) and max(of) >= UNEQUAL * min(of)


def pooled(found: List[Try]) -> str:
    """The share of all cases together, where the sizes differ so much that the average of the shares says something else; else blank."""
    if not unequal(found) or not all(one.result.of for one in found):
        return ""
    count, of = sum(one.result.count for one in found), sum(one.result.of for one in found)
    return f"; the sizes differ a lot, and all together it is {figure(round(100 * count / of, 1))}% ({figure(count)} of {figure(of)})"


@dataclass(frozen=True)
class Gate:
    """What stands between the results and a figure: something to ask (``asks``) or a reason why the comparison isn't fair (``unfair``). ``held`` is what counts."""
    held: Held
    asks: Optional[Open] = None
    unfair: str = ""
    where: bool = False      # whether saying where each result was tried would make it fair


def gate(config: Any, solution_id: str, held: Held, never: str = "") -> Gate:
    """The first thing that isn't known, the gravest first."""
    (asks, unsure), kept = harm(config, solution_id, held, never), held
    if asks is None:
        asks, kept = separate(config, solution_id, held)
    if asks is None:
        asks = sizes(solution_id, kept)
    if asks is not None:
        return Gate(kept, asks)
    asks, differed = alike(config, solution_id, kept)
    return Gate(kept, asks, "; ".join(filter(None, (unsure, differed))), bool(differed))
