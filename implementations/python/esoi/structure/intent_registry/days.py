"""Whether a written day exists: the one place that asks, so that no command saves the thirteenth month or 30 February. Every command that writes a row asks ``check_days`` first (``rowedit``, ``knowledge.add_all``)."""
from __future__ import annotations

import datetime
import re
from typing import Mapping, Optional

DAY = re.compile(r"\d{4}-\d{2}-\d{2}")
MOMENT = re.compile(r"\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2})?")
HELD_IN = ("milestones", "recorded", "expiration", "starts_on", "reevaluate_time", "date")      # the columns that hold a day; a day in a person's sentence stays as written


def exists(text: str) -> bool:
    """Whether a day, or a day and minute, is in the calendar."""
    try:
        datetime.datetime.fromisoformat(text)
        return True
    except ValueError:
        return False


def as_date(text: str) -> Optional[datetime.date]:
    try:
        return datetime.date.fromisoformat((text or "").strip()[:10])
    except ValueError:
        return None


def is_day(text: str) -> bool:
    """Whether the text is a day that exists, written YYYY-MM-DD."""
    return bool(DAY.fullmatch(text)) and exists(text)


def is_moment(text: str) -> bool:
    """Whether the text is a day that exists, written YYYY-MM-DD, or a minute of it, written YYYY-MM-DDTHH:MM."""
    return bool(MOMENT.fullmatch(text)) and exists(text)


def wrong_day(cells: Mapping[str, str]) -> str:
    """The first day in the cells of a row that is not in the calendar, with its column; blank when every one is."""
    return next((f"{column} holds {found[0]}, which is not a date in the calendar" for column in HELD_IN for found in MOMENT.finditer(str(cells.get(column) or "")) if not exists(found[0])), "")


def check_days(cells: Mapping[str, str]) -> None:
    """Raises ``ValueError`` for the first day in the cells of a row that is not in the calendar."""
    if wrong := wrong_day(cells):
        raise ValueError(f"{wrong}, so nothing is saved. Write a day that exists (YYYY-MM-DD)")
