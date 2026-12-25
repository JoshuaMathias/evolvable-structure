"""What a page holds, as the cases compare it."""
import re


def look(page, find):
    return {"sections": re.findall(r"^## (?!\d+\.)(.+)$", page, re.M), "found": sorted((t for t in find if t in page), key=page.index), "questions": len(re.findall(r"^## \d+\.", page, re.M))}
