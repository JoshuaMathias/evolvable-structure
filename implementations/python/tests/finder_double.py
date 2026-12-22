"""A stand-in finder for tests only: counts the words a purpose shares with an entry. ESOI ships no implementation of Find an applicable solution; this double is
what a test adopts so the search stages above the hook can be exercised, and it is never shipped."""
import re

TOKEN = re.compile(r"[a-z0-9]+")


def words(text):
    return {w for w in TOKEN.findall((text or "").lower()) if len(w) > 2}


def finder(entries, purpose, approach, problems, ideals, count):
    wanted = words(purpose)
    scored = []
    for entry in entries:
        shared = wanted & words(" ".join([entry["id"].replace("-", " "), entry.get("title", ""), entry.get("summary", "")]))
        if shared:
            scored.append((entry["id"], len(shared)))
    best = max((n for _, n in scored), default=1)   # relative to the best, as a likelihood from 0 to 1: the finder contract, and how the hub's finder scores
    return [(i, n / best) for i, n in sorted(scored, key=lambda pair: (-pair[1], pair[0]))[:count]]
