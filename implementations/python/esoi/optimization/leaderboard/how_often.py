"""How often something can be tried and when somebody will look, as ``closed_answers`` read it, and that in words for whoever said it. Whether a thing is done one time and gets one answer (``one_answer``)
decides what is said about it: then nobody takes turns, no number of tries is asked for, and the person decides by the sign they wrote themselves."""
from __future__ import annotations

import datetime
from typing import Tuple

from esoi.optimization.leaderboard.closed_answers import in_words, read
from esoi.terminal_text import amount


def rhythm(said: str) -> Tuple[str, float]:
    """How often something can be tried: ``("once", 0)``, ``("date", its ordinal)``, ``("every", days between two tries)``, or ``("", 0)`` when no rhythm and no day was said."""
    found = read("often", said)
    if found.look:
        return "date", found.look.toordinal()
    return (found.kind, found.days) if found.kind in ("once", "every") else ("", 0)


def one_answer(said: str) -> bool:
    """Whether the thing is done one time: "only once", or nothing but a day to look."""
    return read("often", said).kind == "once"


def understood(said: str) -> str:
    """What was made of an answer to how often it can be tried, for whoever gave it; blank where nothing was."""
    found = read("often", said)
    if not found.meaning:
        return ""
    if found.meaning == "unknown":
        return "it is tried when it fits, and no day is set to look"
    if found.kind == "every":
        times = found.days
        pace = "it can be tried " + (f"about {amount(round(1 / times), 'time')} a day" if times < 1 else "every day" if times == 1 else f"about {amount(round(7 / times), 'time')} a week" if times < 7 else
                                     "about once a week" if times == 7 else f"about once in {round(times)} days")
    else:
        pace = "it is done one time" if found.kind == "once" else "it can be tried again and again"
    if not found.look:
        return f"{pace}, and no day is set to look"
    return f"{pace}, and you look on {in_words(found.look)}" + (", a day that has come already" if found.look <= datetime.date.today() else "")
