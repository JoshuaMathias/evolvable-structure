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
            scored.append((entry["id"], 10.0 * len(shared)))   # scaled so the default Gate thresholds, tuned to one finder's scores, mean something
    return sorted(scored, key=lambda pair: (-pair[1], pair[0]))[:count]
