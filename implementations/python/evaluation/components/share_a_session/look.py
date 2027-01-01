"""What a page holds, as the cases compare it."""
import re
from datetime import date

from esoi.ui.share_a_session import needs, owner_page


def look(page, find):
    return {"sections": re.findall(r"^## (?!\d+\.)(.+)$", page, re.M), "found": sorted((t for t in find if t in page), key=page.index), "questions": len(re.findall(r"^## \d+\.", page, re.M))}


def changed(old, page, find):
    """What the AI is told about a page that it read as ``old``: which of the texts, and how many lines were added or taken away."""
    told = owner_page.news(old, page)
    return {"sections": [], "found": [t for t in find if t in told], "questions": sum(line[:1] in ("+", "-") and bool(line[1:].strip()) for line in told.split("\n"))}


def held(page):
    """The status, then the answer of each decision, and how many questions of `esoi next` there are."""
    data = owner_page.as_data(page)
    return {"sections": [], "found": [data["status"], *(d["answer"] for d in data["decisions"])], "questions": len(data["questions"])}


def needs_shown(page, today, before=None):
    """Each decision that is shown to the owner as ``group number``, in order, and how many are only counted."""
    groups = needs.grouped(needs.items(page, {}, date.fromisoformat(today)), before, date.fromisoformat(today))
    return {"sections": [], "found": [f"{g} {d['number']}" for g in needs.GROUPS for d in groups[g]], "questions": groups["earlier"]}


def typed(page, entries):
    """What the owner typed as the answer to each question, and under how many of them words stand elsewhere."""
    read = [owner_page.typed(page, e) for e in entries]
    return {"sections": [], "found": [answer for answer, _ in read], "questions": sum(bool(elsewhere) for _, elsewhere in read)}
