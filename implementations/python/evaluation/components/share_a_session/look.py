"""What a page holds, as the cases compare it."""
import re
from datetime import date

from esoi.optimization.keep_metric_record.next_milestone import rank_for_owner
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


def needs_shown(page, today):
    """Each decision of the owner's page as ``group number``, in the order it is shown."""
    found = needs.items(page, {}, date.fromisoformat(today))
    groups = {state: sorted((d for d in found if d["state"] == state), key=rank_for_owner) for state in owner_page.GROUPS}
    return {"sections": [], "found": [f"{state} {d['number']}" for state, rows in groups.items() for d in rows], "questions": 0}


def typed(page, entries):
    """What the owner typed as the answer to each question, and under how many of them words stand elsewhere."""
    read = [owner_page.typed(page, e) for e in entries]
    return {"sections": [], "found": [answer for answer, _ in read], "questions": sum(bool(elsewhere) for _, elsewhere in read)}
