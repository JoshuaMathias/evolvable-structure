"""The exact answers ESOI takes: a yes or a no, not now, how often from a list (``OFTEN``), a day as YYYY-MM-DD, a number, a line's number. It has no model, so it works nothing out of a sentence.

``read`` gives the meaning of an answer that is one of these, and a blank one for all other words: they are kept as they were said, and ``choices`` gives what can be picked in their place, by number at a
terminal or by an exact command. An AI that can read says what somebody's words mean with ``--meaning``, and the meaning is kept in front of the words (``with_meaning``). A longer list of words is no way to
make this read more: an answer that is asked about is no fault, and one that is read wrongly is."""
from __future__ import annotations

import datetime
import re
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

YES, NO = {"yes", "y"}, {"no", "n"}
UNKNOWN = {"don't know", "dont know", "i don't know", "i dont know", "don't know yet", "unknown", "not sure", "nobody can say", "no idea", "idk", "?"}
NONE = {"nothing", "none"}
SKIPPED = {"", "skip", "skipped"}
SOMETIME = "yes, and nobody can say when"      # it happened, and the result it belongs to isn't known
ONCE, AGAIN = "once", "again and again"
#: How often something can be tried, and the days between two tries; 0 where no pace is fixed.
OFTEN: Dict[str, float] = {"every day": 1, "twice a week": 3.5, "every week": 7, "every 2 weeks": 14, "every month": 30, AGAIN: 0, ONCE: 0}
WENT = (("pass", "It went well"), ("fail", "It didn't go well"), ("in-between", "In between"))
IT_WENT = {"it worked": "pass", "worked": "pass", "it went well": "pass", "it didn't work": "fail", "didn't work": "fail", "it didn't go well": "fail", "in between": "in-between"}
COUNTED = "I counted something"
BETTER = re.compile(r"\s*\((lower|less|higher|more) is better\)$")      # what `esoi new metric ... --lower-is-better` writes behind the words of a metric, or as the pages say it
PICKED = re.compile(r"(.*?) \(in their words: “(.*)”\)", re.DOTALL)


@dataclass(frozen=True)
class Reading:
    """What an answer says. ``meaning`` is blank when it is none of the exact ones; ``words`` are theirs, as they were."""
    meaning: str
    words: str


@dataclass(frozen=True)
class Choice:
    """One thing an answer can mean: how it is said to a person, and the words that ``read`` takes for it."""
    label: str
    meaning: str


def plain(text: str) -> str:
    return " ".join((text or "").replace("’", "'").lower().split()).strip(" .!")


def unknown(said: str) -> bool:
    """Whether somebody says that they don't know, and nothing else."""
    return plain(said) in UNKNOWN


def with_meaning(meaning: str, words: str) -> str:
    """An answer with what was picked for it in front, as it is kept."""
    return meaning if plain(meaning) == plain(words) else f"{meaning} (in their words: “{words}”)"


def apart(said: str) -> Tuple[str, str]:
    """``(what the answer is read from, the words somebody gave)``."""
    found = PICKED.fullmatch(" ".join((said or "").split()))
    return (found[1], found[2]) if found else (said, said)


def words_of(said: str) -> str:
    return apart(said)[1]


def one_day(text: str) -> Optional[datetime.date]:
    """The day that YYYY-MM-DD says; None for every other text."""
    try:
        return datetime.date.fromisoformat(text.strip()) if re.fullmatch(r"\s*\d{4}-\d\d-\d\d\s*", text or "") else None
    except ValueError:
        return None


def not_now(said: str) -> Optional[str]:
    """The day before which somebody doesn't want to decide, blank where they name none: from "not now" or "not before YYYY-MM-DD". None for all other words."""
    text = plain(said)
    day = text.removeprefix("not before ")
    return "" if text == "not now" else day if day != text and one_day(day) else None


def says_only_that(said: str) -> bool:
    """Whether words given as something that happened are only a yes, a no or a "nothing", and name no event."""
    return plain(said) in YES | NO | UNKNOWN | NONE | {"nobody", "no one"}


def result_of(said: str) -> str:
    """The result that an answer is, as it is noted; blank for any other words."""
    from esoi.optimization.leaderboard import noted_by_hand
    if plain(said) in IT_WENT:
        return IT_WENT[plain(said)]
    for text in (said, plain(said)):
        try:
            noted_by_hand.read_result(text)
            return noted_by_hand.as_said(text)
        except ValueError:
            continue
    return ""


def read(key: str, said: str) -> Reading:
    """What an answer to one question says, or its words with no meaning."""
    text, words = plain(apart(said)[0]), words_of(said)
    if text in SKIPPED and key != "went":
        return Reading("skipped", words)
    if text in UNKNOWN:
        return Reading("unknown", words)
    if key == "often":
        return Reading(text if text in OFTEN else "", words)
    if key == "look":
        return Reading(text if one_day(text) else "", words)
    if key == "harm" and text == SOMETIME:
        return Reading("sometime", words)
    if key == "never":      # the words are the thing itself
        return Reading("none" if text in NONE else "named", words)
    if key == "went":
        return Reading(result_of(said), words)
    return Reading("yes" if text in YES else "no" if text in NO else "", words)


@dataclass(frozen=True)
class Picked:
    """What was picked from a numbered list: the number (``1,3`` for several), ``unknown`` for somebody who doesn't know, or blank for words that are none of these; and the words behind the number."""
    meaning: str = ""
    why: str = ""

    @property
    def numbers(self) -> List[int]:
        return [int(n) for n in self.meaning.split(",") if n.isdigit()]


def pick(said: str, options: Sequence[str]) -> Picked:
    """What somebody picks from a numbered list: a number, several with commas or "and" between them, a number with a comma or "because" and a reason behind it, or an option's own words."""
    text = " ".join((said or "").split())
    if unknown(text):
        return Picked("unknown")
    if own := [n for n, one in enumerate(options, 1) if plain(one) == plain(text)]:
        return Picked(str(own[0]) if len(own) == 1 else "")
    several = [int(n) for n in re.findall(r"\d+", text)] if re.fullmatch(r"\d+(?:(?: ?,(?: ?and)? ?| and | ?& ?)\d+)*(?:,? both)?\.?", text, re.IGNORECASE) else []
    found = re.fullmatch(r"(\d+)(?: ?[,:] ?(?:because )?| because )(\D.*)", text, re.IGNORECASE)
    numbers = several or ([int(found[1])] if found else [])
    if not numbers or not all(0 < n <= len(options) for n in numbers):
        return Picked()
    return Picked(",".join(map(str, dict.fromkeys(numbers))), found[2] if found and not several else "")


def how_it_went(said: str, counted: bool = True, more: Sequence[str] = ()) -> Picked:
    """How it went, from the numbered answers (``WENT``, and with ``counted`` that something was counted) or from a result such as 8/10: ``pass``, ``fail``, ``in-between``, ``counted``, the result, or
    ``unknown``. ``more``: what else stands in the list, which is its own answer."""
    found = pick(said, [label for _, label in WENT] + [COUNTED] * counted + list(more))
    if len(found.numbers) == 1:
        return Picked([*(result for result, _ in WENT), *["counted"] * counted, *more][found.numbers[0] - 1], found.why)
    result = "" if found.numbers else read("went", said).meaning
    return Picked(result if counted or result in ("pass", "fail", "in-between", "unknown") else "")


def without_better(said: str) -> str:
    """The words of a metric without the mark that says which way is better."""
    return BETTER.sub("", said.strip().rstrip("."))


def better(said: str) -> str:
    """Which way of a metric is better, ``lower`` or ``higher``, by the mark behind its words (``BETTER``); blank where a person hasn't said it yet."""
    found = BETTER.search((said or "").strip().rstrip("."))
    return {"less": "lower", "more": "higher"}.get(found[1], found[1]) if found else ""


YES_OR_NO: Dict[str, Tuple[str, str, str]] = {
    "alike": ("Yes, the conditions were the same", "No, something differed", "Nobody can say"), "separate": ("Yes, each was an event of its own", "No, it is one event", "Nobody can say"),
    "harm": ("Yes, it happened", "No, it didn't happen", "Nobody can say")}


def choices(key: str) -> List[Choice]:
    """What can be answered to a question that has a list."""
    if key == "often":
        return [Choice({AGAIN: "Again and again, with no fixed pace", ONCE: "Only one time"}.get(one, one[0].upper() + one[1:]), one) for one in OFTEN]
    return [Choice(label, meaning) for label, meaning in zip(YES_OR_NO.get(key, ()), ("yes", "no", "don't know"))] + [Choice("Yes, and nobody can say when", SOMETIME)] * (key == "harm")


def pace(said: str) -> str:
    """How often something can be tried, by the list; blank where nobody said it yet."""
    found = read("often", said).meaning
    return found if found in OFTEN else ""


def in_words(day: datetime.date) -> str:
    return f"{day.day} {day:%B %Y}"
