"""What has to be known about results noted by hand before anything says how rarely chance would give them, or proposes a way: the one gate every such number passes (``unknown``).

A chance figure assumes that the results are separate events, that both ways were tried under the same conditions and that each result weighs the same; and no number makes up for something that
must not happen. Nobody but the people who were there knows these things, so where one isn't known it is asked, once and only when a figure would follow from it, and the figure waits.

The answers are knowledge items of the solution, like those to the questions asked before a way is tried (``noted_by_hand.ASKED``), each beginning with its question's words. An answer about results names how
many there were, so it says nothing of later ones."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from esoi.optimization.leaderboard.noted_by_hand import SHARE, Try, figure, said_about
from esoi.terminal_text import amount

UNEQUAL = 3      # one share out of three times as many as another weighs too differently to be one try like it
NO = re.compile(r"(?:no|none|nothing|never|not (?:once|at all|yet|with|that)|not$|nobody|nein|didn['’]t|did not|it didn['’]t|neither)\b", re.IGNORECASE)
YES = re.compile(r"(?:yes|y|yep|all|each|same|separate|they were|it was)\b", re.IGNORECASE)
UNSURE = re.compile(r"\b(?:(?:don|didn|can|couldn|wouldn)['’]?t (?:know|say|tell|note|check|look|ask|notice|remember)|(?:do|did|can|could) ?not (?:know|say|tell|note|check|look|ask|notice|remember)"
                    r"|not (?:sure|known|noted|checked|certain)|unsure|unknown|no idea|nobody (?:knows|noted|checked|looked|asked|can say)|perhaps|maybe|probably|i think)\b", re.IGNORECASE)   # an open answer: neither yes nor no
TURNS = re.compile(r"\b(?:but|except|apart from|only|although|different(?:ly)?|differed|varied|changed|unlike|other|not|no)\b|n['’]t\b", re.IGNORECASE)   # what takes back the first word, as in "each week was different"
SAME_EVENT = re.compile(r"\b(?:same|one|single) (?:event|thing|time|occasion)\b", re.IGNORECASE)
Held = Dict[str, List[Try]]


def is_yes(answer: str) -> bool:
    """Whether an answer says yes and nothing that takes it back. An answer that only begins like a yes is none."""
    return bool(YES.match(answer)) and not UNSURE.search(answer) and not TURNS.search(answer)


def is_no(answer: str) -> bool:
    """Whether an answer says no without a doubt and without an exception: "not known" and "no, except on Monday" are none."""
    first = NO.match(answer)
    return bool(first) and not UNSURE.search(answer) and not re.search(r"\b(?:but|except|apart from|only|although)\b", answer[first.end():], re.IGNORECASE)


@dataclass(frozen=True)
class Open:
    """One thing that isn't known yet: its question, the command that answers it, and what it is about in a word or two."""
    question: str
    command: str
    label: str
    claim: str = ""      # the words an answer to it is kept under; blank where the command notes a result

    @property
    def text(self) -> str:
        return f"{self.question} `{self.command}`"


BEGINS = {"who": "who decides", "never": "must not happen", "often": "how often", "alike": "same conditions", "harm": "it happened with", "separate": "separate events with"}      # how an answer says which question it is for


def answer_command(solution_id: str, key: str = "", way: str = "") -> str:
    """The command that answers one question about a solution, or with no ``key`` the one that is open."""
    about_what = f"{BEGINS[key]}{f' {way}' if way else ''}: " if key else ""
    return f'esoi answer {solution_id} "{about_what}YOUR ANSWER" --apply'


def covers(answer: Tuple[str, str, str], position: int, date: str) -> bool:
    """Whether an answer speaks of the result at this place in the order they were noted: the first so many, or, where it names no number, those up to its day."""
    lead, _, day = answer
    first = re.search(r"\bfirst (\d+)\b", lead)
    return position < int(first[1]) if first else not day or date <= day


def about(lead: str, impl: str) -> bool:
    return re.search(rf"\bof {re.escape(impl)}(?![\w-])", lead) is not None


def one_event(answer: str) -> bool:
    """Whether an answer says, or leaves open, that several notes are of one event."""
    return bool(NO.match(answer) or UNSURE.search(answer) or SAME_EVENT.search(answer))


def same_notes(found: List[Try]) -> List[Tuple[int, Try]]:
    """The results that say nothing an earlier one of the same way doesn't: the same day, result, words and place."""
    seen, out = set(), []
    for n, one in enumerate(found):
        key = (one.date, one.said, one.reason, one.condition)
        if key in seen:
            out.append((n, one))
        seen.add(key)
    return out


def harm(config: Any, solution_id: str, held: Held, never: str) -> Optional[Open]:
    """Whether what must not happen did, for each result that doesn't say."""
    if not never:
        return None
    said = said_about(config, solution_id, "harm")
    for impl, found in held.items():
        mine = [a for a in said if about(a[0], impl)]
        silent = [n for n, one in enumerate(found) if not (one.crossed or one.happened or one.kept) and not any(covers(a, n, one.date) and is_no(a[1]) for a in mine)]
        if silent:
            told = next((a[1] for a in reversed(mine) if not is_no(a[1])), "")
            question = f"Did this happen with {impl}: {never}? {amount(len(silent), 'result')} of it {'does' if len(silent) == 1 else 'do'}n't say. " + (f"You said: “{told}”. Say with which result: repeat that note with --crossed or --happened. Then, for the others, no. " if told else "")
            return Open(question + "Answer no, or what happened.", answer_command(solution_id, "harm", impl), "Must not happen", f"Whether it happened with the first {len(found)} results of {impl}")
    return None


def separate(config: Any, solution_id: str, held: Held) -> Tuple[Optional[Open], Held]:
    """Whether notes that read the same were separate events; and the results without the repeats, where they were not."""
    said, kept = said_about(config, solution_id, "separate"), dict(held)
    for impl, found in held.items():
        mine = [a for a in said if about(a[0], impl) or " of " not in a[0]]
        repeats = {}
        for n, one in same_notes(found):
            answer = next((a[1] for a in reversed(mine) if covers(a, n, one.date)), "")
            if not answer:
                many = 1 + sum(1 for _, other in same_notes(found) if (other.date, other.said, other.reason, other.condition) == (one.date, one.said, one.reason, one.condition))
                words = f" “{one.reason}”" if one.reason else ""
                return Open(f"{many} notes of {impl} say the same: {one.said}{words} on {one.date}. Was each a separate event, such as another day, person or batch? Answer yes, or no if it is one event noted {many} times.",
                            answer_command(solution_id, "separate", impl), "Separate events", f"Whether each of the first {len(found)} results of {impl} was a separate event"), held
            repeats[n] = one_event(answer)
        kept[impl] = [one for n, one in enumerate(found) if not repeats.get(n)]
    return None, kept


def alike(config: Any, solution_id: str, held: Held) -> Tuple[Optional[Open], str]:
    """Whether the ways were tried under the same conditions, unless each result says where it was; and what differed, where they were not."""
    if all(one.condition for found in held.values() for one in found):
        return None, ""
    said = said_about(config, solution_id, "alike")
    if not said:
        return Open(f"Were {' and '.join(held)} tried under the same conditions: the same kind of people, places and days? Answer yes, or what differed.", answer_command(solution_id, "alike"), "Same conditions", "Whether the ways were tried under the same conditions"), ""
    answer = said[-1][1]
    if is_yes(answer):
        return None, ""
    return None, f"nobody can say whether the ways were tried under the same conditions ({answer})" if not answer or UNSURE.search(answer) else f"the ways were not tried under the same conditions ({answer})"


def sizes(solution_id: str, held: Held) -> Optional[Open]:
    """Whether the results weigh the same: a share of 1 and a share of 1000 don't, and neither do one try and a vote of thirty."""
    shares = [(impl, one) for impl, found in held.items() for one in found if one.result.kind == SHARE and one.result.of]
    tries = [(impl, one) for impl, one in shares if not one.each]
    if not tries or not (unequal([one for _, one in tries]) or len(tries) < len(shares)):
        return None
    impl, one = max(tries, key=lambda t: t[1].result.of)
    small, large = (f(shares, key=lambda t: t[1].result.of)[1].said for f in (min, max))
    return Open(f"How many cases does each result hold? {small} and {large} can't weigh the same as one try each. If every one of them counts by itself, repeat each such note with --each-separate added, which replaces it.",
                f'esoi attest {solution_id} {impl} --result {one.said} --each-separate --on {one.date} --reason "{one.reason}"', "How many each holds")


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


def gate(config: Any, solution_id: str, held: Held, never: str = "") -> Gate:
    """The first thing that isn't known, the gravest first."""
    asks, kept = harm(config, solution_id, held, never), held
    if asks is None:
        asks, kept = separate(config, solution_id, held)
    if asks is None:
        asks = sizes(solution_id, kept)
    if asks is not None:
        return Gate(kept, asks)
    asks, differed = alike(config, solution_id, kept)
    return Gate(kept, asks, differed)
