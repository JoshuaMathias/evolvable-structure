"""Say so when every try of one way came before every try of another: then the season, practice or tiredness may explain the gap as well as the way does. It is read from the weeks or days the notes
name, else from their dates, and only for results that people carried out: a program gives the same answer whichever ran first."""
from __future__ import annotations

import re
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

PERIOD = re.compile(r"\b(day|week|month|term|quarter|round|season)s?\s+(\d+)(?:\s*(?:to|until|through|and|-|–)\s*(\d+))?", re.I)
Noted = Tuple[str, str]      # the date of a try, and the words noted with it


def span(tries: Sequence[Noted]) -> Optional[Tuple[str, str, str]]:
    """``(unit, first, last)`` that a way was tried in: the periods its notes name when each names one, else their dates; None when neither is known."""
    named = [PERIOD.search(words) for _, words in tries]
    if tries and all(named) and len({m[1].lower() for m in named}) == 1:
        return named[0][1].lower(), f"{min(int(m[2]) for m in named):09d}", f"{max(int(m[3] or m[2]) for m in named):09d}"
    days = [date for date, _ in tries]
    return ("day", min(days), max(days)) if len(days) > 1 and all(days) else None      # one try each always follows another


def one_after_the_other(held: Mapping[str, Sequence[Noted]]) -> str:
    """One sentence when the tries of the ways follow each other without mixing, blank otherwise."""
    spans: Dict[str, Tuple[str, str, str]] = {way: found for way, tries in held.items() if (found := span(tries))}
    if len(spans) < 2 or len(spans) < len(held) or len({unit for unit, _, _ in spans.values()}) > 1:
        return ""
    order: List[str] = sorted(spans, key=lambda way: spans[way][1:])
    if not all(spans[a][2] < spans[b][1] for a, b in zip(order, order[1:])):
        return ""
    return (f"Every try of {order[0]} came before those of {' and '.join(order[1:])}, so the time or the order may explain the gap. "
            f"To tell them apart, begin with {order[-1]} for some and with {order[0]} for others.")
