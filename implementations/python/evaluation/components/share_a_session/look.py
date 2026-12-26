"""What a page holds, as the cases compare it."""
import re

from esoi.ui.share_a_session import owner_page


def look(page, find):
    return {"sections": re.findall(r"^## (?!\d+\.)(.+)$", page, re.M), "found": sorted((t for t in find if t in page), key=page.index), "questions": len(re.findall(r"^## \d+\.", page, re.M))}


def typed(page, entries):
    """What the owner typed as the answer to each question, and under how many of them words stand elsewhere."""
    read = [owner_page.typed(page, e) for e in entries]
    return {"sections": [], "found": [answer for answer, _ in read], "questions": sum(bool(elsewhere) for _, elsewhere in read)}
