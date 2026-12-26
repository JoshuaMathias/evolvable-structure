"""How often something can be tried and when somebody will look, read from their own words, and what was understood of them. Whether a thing is done one time and gets one answer (``one_answer``) decides
what is said about it: then nobody takes turns, no number of tries is asked for, and the person decides by the sign they wrote themselves."""
from __future__ import annotations

import datetime
import re
from typing import Tuple

from esoi.terminal_text import amount
from esoi.understanding.solution_consideration import look_again

PERIODS = {"day": 1, "daily": 1, "night": 1, "evening": 1, "morning": 1, "weekday": 1, "week": 7, "weekly": 7, "weekend": 7, "fortnight": 14, "month": 30, "monthly": 30, "season": 90, "quarter": 90,
           "year": 365, "yearly": 365, "annually": 365}
COUNTED = {"once": 1, "one": 1, "twice": 2, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "few": 3}
AGAIN = re.compile(r"\b(?:each|every|per|whenever|a new|daily|weekly|monthly|yearly|annually|twice|(?:\d+|two|three|four|five|six|several|many|few) times|times|as often as|(?<!in )(?<!within )a (?:"
                   + "|".join(PERIODS) + r"))\b")      # "once with each new customer" is often, and not once


def rhythm(said: str) -> Tuple[str, float]:
    """How often something can be tried, from a person's plain words: ``("once", 0)``, ``("date", its ordinal)``, ``("every", days between two tries)``, or ``("", 0)`` when the words don't say."""
    text = said.lower()
    if day := look_again.day_chosen(said):
        return "date", day.toordinal()
    if re.search(r"\b\d{4}-\d\d-\d\d\b", text):      # a day that doesn't exist
        return "", 0
    unit = next((m for m in re.finditer(r"[a-z]+", text) if m[0].removesuffix("s") in PERIODS or m[0] in PERIODS), None)
    if unit is None:
        return ("once", 0) if not AGAIN.search(text) and re.search(r"\b(once|one time|1 time|one-off|a single time)\b", text) else ("", 0)
    days = PERIODS.get(unit[0]) or PERIODS[unit[0].removesuffix("s")]
    before = text[:unit.start()]
    number = next((int(w) if w.isdigit() else COUNTED[w] for w in re.findall(r"\d+|[a-z]+", before) if (w.isdigit() and int(w)) or w in COUNTED), 1)
    if apart := re.search(r"\bevery (\d+|two|three|four|five|six|few|other|second)\b", before):   # every three days, every other week
        return "every", days * (int(apart[1]) or 1 if apart[1].isdigit() else COUNTED.get(apart[1], 2))
    return "every", days / number


def one_answer(said: str) -> bool:
    """Whether the words tell of something done one time: "only once", or a day to look and no word of doing it again."""
    kind = rhythm(said)[0]
    return kind == "once" or kind == "date" and not AGAIN.search(said.lower())


def in_words(day: datetime.date) -> str:
    return f"{day.day} {day:%B %Y}"


def understood(said: str) -> str:
    """What was made of an answer to how often it can be tried, for whoever gave it."""
    kind, number = rhythm(said)
    if kind == "date":
        day = datetime.date.fromordinal(int(number))
        come = day <= datetime.date.today()
        return (f"it is done one time, and you look on {in_words(day)}" if one_answer(said) else f"it can be tried more than once until you look on {in_words(day)}") + (", a day that has come already" if come else "")
    if kind == "once":
        return "it can be done only once, and no day is set to look"
    if kind == "every":
        pace = (f"about {amount(round(1 / number), 'time')} a day" if number < 1 else "every day" if number == 1 else f"about {amount(round(7 / number), 'time')} a week" if number < 7 else
                "about once a week" if number == 7 else f"about once in {round(number)} days")
        return f"it can be tried {pace}, and no day is set to look"
    return "neither how often nor a day (a day reads as 2027-02-05 or 5 February 2027)"
