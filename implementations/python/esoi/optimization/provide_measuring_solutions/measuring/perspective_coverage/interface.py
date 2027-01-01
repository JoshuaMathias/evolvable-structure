"""The interface of Measure perspective coverage: whether the perspectives heard on a subject cover everything relevant, and whom to hear next.

Two lists are made before anyone is heard: the kinds of use the subject has, and the kinds of perspective that would judge it differently. Each perspective is asked one question (``QUESTION``). Coverage is
complete when every kind on both lists was heard, no argument for a better option stands unanswered, and the lists
themselves were checked: someone who hasn't seen them made lists of their own (``second_look``), and every kind on those is on these. A list nobody checked can be as short as its writer likes. How much the next perspective would still bring is shown beside it and decides nothing unless the
caller sets ``new_enough``: of 78 people who tried one project, the next still found something new about half the time, so waiting for that to end is waiting for ever.

Who the perspectives are is the caller's: a list written by hand, one drawn from real people or one chosen by a system that searches a space of meanings. This library calls no model: ``prompt`` is the question to
ask, ``read`` takes the reply, and ``coverage`` computes the rest."""
from __future__ import annotations

import json
from collections import Counter
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, Iterable, List, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["Argument", "Coverage", "OTHER", "PerspectiveCoverageMeasuring", "QUESTION", "Voice", "chance_of_new", "coverage", "next_kind", "prompt", "read"]

QUESTION = ("Would this perspective argue that there is a better option than all the existing alternatives, justified by data or evidence that has not been proven wrong?")
OTHER = "none of these"     # the kind of a voice that fits nowhere on a list: the list lacks a kind
NOTHING = ("", "none", "no", "n/a", "na", "null", "nothing", "empty", "no evidence")     # what a reply writes where it has nothing to say
ANSWERS = ("compared", "disproved")   # an argument is answered when its option is among the alternatives compared, or evidence showed it wrong


def stated(text: str) -> str:
    """The text, or nothing when it only says that there is nothing."""
    return "" if text.strip(" .").lower() in NOTHING else text.strip()


@dataclass(frozen=True)
class Argument:
    """The better option a perspective argues for. ``answered`` is empty while the argument stands."""
    option: str
    evidence: str = ""
    answered: str = ""

    def __post_init__(self) -> None:
        if self.answered and self.answered not in ANSWERS:
            raise ValueError(f"an argument is answered as {' or '.join(ANSWERS)}, not {self.answered!r}")

    @property
    def stands(self) -> bool:
        """An argument with no evidence doesn't stand: the question asks for an option that evidence justifies."""
        return bool(stated(self.option) and stated(self.evidence) and not self.answered)


@dataclass(frozen=True)
class Voice:
    """One perspective that was heard: its kind, the kinds of use it spoke for, what it found (the same finding has the same name in every voice) and the better option it argued for, if any."""
    who: str
    kind: str
    uses: Tuple[str, ...] = ()
    found: Tuple[str, ...] = ()
    argues: Optional[Argument] = None

    def __post_init__(self) -> None:
        if isinstance(self.found, str) or isinstance(self.uses, str):
            raise ValueError(f"{self.who}: found and uses are lists, not one text")


@dataclass(frozen=True)
class Coverage:
    """``share``: kinds heard divided by kinds listed, both lists together. ``chance_of_new``: how likely the next finding is one nobody brought yet (``None`` with fewer than two voices or no finding).
    ``unlisted``: the kinds a second look named that the lists lack. ``next_kind``: the kind of perspective to hear next, empty when no voice is missing."""
    share: float
    missing_uses: Tuple[str, ...]
    missing_kinds: Tuple[str, ...]
    unlisted: Tuple[str, ...]
    fits_nowhere: Tuple[str, ...]
    standing: Tuple[Voice, ...]
    chance_of_new: Optional[float]
    complete: bool
    next_kind: str
    why: Tuple[str, ...] = field(default=())


def chance_of_new(voices: Sequence[Voice]) -> Optional[float]:
    """The chance that the next finding is one nobody brought yet, from how many findings came from one voice only and how many from two (Chao and Jost 2012, the coverage of incidence data)."""
    heard = len(voices)
    times = Counter(name for voice in voices for name in set(voice.found))
    if heard < 2 or not times:
        return None
    brought, once, twice = sum(times.values()), sum(n == 1 for n in times.values()), sum(n == 2 for n in times.values())
    if not once:
        return 0.0
    if not twice:   # nothing was found by exactly two: too little overlap to expect less
        return once / brought
    rest = (heard - 1) * once
    return (once / brought) * rest / (rest + 2 * twice)


def next_kind(kinds: Sequence[str], voices: Sequence[Voice]) -> str:
    """The kind to hear next: the one heard least, the first listed of several. Going where the most was new did no better in the study of 78 people."""
    heard = Counter(voice.kind for voice in voices)
    return min(kinds, key=lambda kind: heard[kind], default="")


def coverage(uses: Sequence[str], kinds: Sequence[str], voices: Sequence[Voice], new_enough: Optional[float] = None, second_look: Optional[Sequence[str]] = None) -> Coverage:
    """Whether what was heard covers the subject, why not, and whom to hear next. ``second_look``: every kind of use and of perspective named by someone who hadn't seen the lists, by the lists' names where
    they mean the same."""
    for name, given in (("the kinds of use", uses), ("the kinds of perspective", kinds), ("the second look", second_look)):
        if isinstance(given, str):
            raise ValueError(f"{name}: a list is needed, not one text")
    if not uses or not kinds:
        raise ValueError("list the kinds of use and the kinds of perspective first: " + ("no use" if not uses else "no kind of perspective") + " is listed")
    spoken = {use for voice in voices for use in voice.uses}
    heard = {voice.kind for voice in voices}
    unknown = sorted((spoken - set(uses) | heard - set(kinds)) - {OTHER})
    if unknown:
        raise ValueError(f"not on a list: {', '.join(unknown)}; add it to the list, or write {OTHER!r}")
    missing_uses, missing_kinds = tuple(u for u in uses if u not in spoken), tuple(k for k in kinds if k not in heard)
    nowhere = tuple(v.who for v in voices if v.kind == OTHER or OTHER in v.uses)
    unlisted = tuple(kind for kind in dict.fromkeys(second_look or ()) if kind not in {*uses, *kinds})
    standing = tuple(v for v in voices if v.argues and v.argues.stands)
    new = chance_of_new(voices)
    why: List[str] = []
    if missing_kinds:
        why.append("no voice yet from: " + ", ".join(missing_kinds))
    if missing_uses:
        why.append("no voice yet for the use: " + ", ".join(missing_uses))
    hear = bool(why)
    if not second_look:
        why.append("nobody else has looked for a kind the lists lack: have someone who hasn't seen them make their own")
    if unlisted:
        why.append("a second look named what the lists lack: " + ", ".join(unlisted))
    if nowhere:
        why.append("a list lacks a kind, for: " + ", ".join(nowhere))
    why += [f"{v.who} argues for a better option, {v.argues.option}: compare it, or show that its evidence is wrong" for v in standing if v.argues]
    if new_enough is not None and (new is None or new > new_enough):
        hear = True
        why.append("too little was found to say whether anything new would come" if new is None else f"about {new:.0%} of what the next voice finds would be new")
    listed = len(set(uses)) + len(set(kinds))
    return Coverage((listed - len(set(missing_uses)) - len(set(missing_kinds))) / listed, missing_uses, missing_kinds, unlisted, nowhere, standing, new, not why, next_kind(list(kinds), voices) if hear else "", tuple(why))


def prompt(who: str, subject: str, alternatives: Iterable[str]) -> str:
    """What to ask one perspective, a person or a model that takes it."""
    listed = "\n".join(f"- {one}" for one in alternatives) or "- none yet"
    return (f"You are {who}. Judge from there and nowhere else.\n\nWHAT IT IS ABOUT\n{subject.strip()}\n\nTHE EXISTING ALTERNATIVES\n{listed}\n\n{QUESTION}\n"
            "Doing nothing, or what you do today, counts as an option. Say no when you have only a preference and no evidence. Then name what you found that should change, each in a few words.\n"
            'Reply with JSON only: {"option": "the better option, or empty", "evidence": "the data or evidence for it, or empty", "found": ["..."]}')


def read(reply: str, who: str, kind: str, uses: Sequence[str] = ()) -> Voice:
    """The voice in a reply; a reply that holds none is a ``ValueError``."""
    start, end = reply.find("{"), reply.rfind("}")
    try:
        held = json.loads(reply[start:end + 1])
        option, evidence, found = stated(str(held["option"] or "")), stated(str(held.get("evidence") or "")), held.get("found") or []
        if not isinstance(found, list):
            raise TypeError("found is no list")
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"the reply holds no answer: {reply[:120]!r}") from error
    return Voice(who, kind, tuple(uses), tuple(str(one).strip() for one in found if str(one).strip()), Argument(option, evidence) if option else None)


def voice_of(one: Mapping[str, Any]) -> Voice:
    """A voice from plain data."""
    for name in ("uses", "found"):
        if isinstance(one.get(name), str):
            raise ValueError(f"{one.get('who', 'a voice')}: {name} is a list, not one text")
    said = one.get("argues") or {}
    argument = Argument(str(said.get("option") or ""), str(said.get("evidence") or ""), str(said.get("answered") or "")) if said else None
    return Voice(str(one["who"]), str(one["kind"]), tuple(one.get("uses") or ()), tuple(one.get("found") or ()), argument)


@solution("measure-perspective-coverage", kind="evaluate", entry="measure", example={
    "uses": ["plan a week", "plan a year"], "perspectives": ["someone new to it", "an expert"],
    "heard": [{"who": "a baker", "kind": "someone new to it", "uses": ["plan a week"], "found": ["no example"]}]})
@runtime_checkable
class PerspectiveCoverageMeasuring(Protocol):
    """Whether every kind of use and of perspective that bears on a subject was heard, and what is still missing."""

    def measure(self, uses: Sequence[str], perspectives: Sequence[str], heard: Sequence[Mapping[str, Any]], new_enough: Optional[float] = None,
                second_look: Optional[Sequence[str]] = None) -> Dict[str, Any]: ...


@implementation("measure-perspective-coverage", "every-kind-on-two-lists")
class EveryKindOnTwoLists:
    """Every kind on both lists heard, and no argument for a better option left standing."""

    def measure(self, uses: Sequence[str], perspectives: Sequence[str], heard: Sequence[Mapping[str, Any]], new_enough: Optional[float] = None,
                second_look: Optional[Sequence[str]] = None) -> Dict[str, Any]:
        return asdict(coverage(uses, perspectives, [voice_of(one) for one in heard], new_enough, second_look))
