"""The items of a problem's ``context`` field: the real signals that suggest the problem is present, each with when it occurred, where it was seen and what was seen.

One item per line, ``WHEN (source): what was seen``, for example ``2026-03-14 (support call): Asked for the change twice.`` WHEN is a year, a month, a day or a minute,
or two of them joined by ``to``; either WHEN or the source may be missing. A line in no such form is an item of which only the text is known. An item whose
source is ``background`` quotes the intent's own background. ``parse`` reads a cell and ``render`` writes one, so a cell read and written again is unchanged in
meaning. Standard library only; nothing here calls a model.
"""
from __future__ import annotations

import calendar
import re
from dataclasses import dataclass
from datetime import date
from typing import Iterable, List, Optional, Tuple

FIELD = "context"
BACKGROUND = "background"
MOMENT = r"\d{4}(?:-\d{2}(?:-\d{2}(?:[ T]\d{2}:\d{2}(?::\d{2})?Z?)?)?)?"
ITEM = re.compile(rf"^(?:(?P<when>{MOMENT}(?:\s+to\s+{MOMENT})?)\s*)?(?:\((?P<source>[^()]*)\)\s*)?:\s*(?P<text>.+)$")
QUOTE = re.compile(r"[\"“]([^\"“”]+)[\"”]")


@dataclass(frozen=True)
class Signal:
    """One thing that happened: ``when`` (empty when unknown), ``source`` (where it was seen, by kind) and ``text`` (what was seen)."""
    when: str
    source: str
    text: str

    @property
    def traceable(self) -> bool:
        """Whether a reader could go and look: it has a real date and a source."""
        return bool(self.source) and self.last is not None

    @property
    def occasion(self) -> Tuple[str, str]:
        """What counts as one occasion: the day (or month, or year) and the source. Several reports of one occasion are one signal's worth of evidence."""
        return (self.when[:10].casefold(), self.source.casefold())

    @property
    def first(self) -> Optional[date]:
        return day_of(re.split(r"\s+to\s+", self.when)[0], end=False)

    @property
    def last(self) -> Optional[date]:
        return day_of(re.split(r"\s+to\s+", self.when)[-1], end=True)


def day_of(moment: str, *, end: bool) -> Optional[date]:
    """The first or last day a moment may stand for (``2026-03`` is 1 or 31 March), or None when it names no real date."""
    parts = [int(p) for p in moment[:10].split("-") if p.isdigit()]
    if not parts:
        return None
    try:
        year = parts[0]
        month = parts[1] if len(parts) > 1 else (12 if end else 1)
        day = parts[2] if len(parts) > 2 else (calendar.monthrange(year, month)[1] if end else 1)
        return date(year, month, day)
    except (ValueError, calendar.IllegalMonthError):
        return None


def squash(text: str) -> str:
    return " ".join((text or "").split())


def parse_line(line: str) -> Optional[Signal]:
    """The signal of one line, or None for an empty line."""
    line = squash(re.sub(r"^\s*[-*]\s+", "", line))
    if not line:
        return None
    found = ITEM.match(line)
    if found and (found["when"] or found["source"]):
        return Signal(squash(found["when"] or ""), squash(found["source"] or ""), found["text"].strip())
    return Signal("", "", line)


def parse(cell: str) -> List[Signal]:
    """The signals of a ``context`` cell, in the order written."""
    return [s for s in map(parse_line, (cell or "").replace("\r\n", "\n").split("\n")) if s]


def render(signals: Iterable[Signal]) -> str:
    """The cell for these signals: one line each."""
    lines = []
    for s in signals:
        source = f"({s.source.replace('(', '').replace(')', '')})" if s.source else ""
        head = " ".join(part for part in (s.when, source) if part)
        lines.append(f"{head}: {squash(s.text)}" if head else squash(s.text))
    return "\n".join(lines)


def missing_quotes(signals: Iterable[Signal], background: str) -> List[str]:
    """The quotes said to be from the intent's background that its text does not hold."""
    held = squash(background).casefold()
    return [quote for s in signals if s.source.casefold() == BACKGROUND
            for quote in QUOTE.findall(s.text) if squash(quote).casefold() not in held]
