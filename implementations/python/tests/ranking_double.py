"""A stand-in ranking for tests only: counts the words a request shares with an entry. ESOI holds no ranking; this double is what a test adopts so the search
stages above the hook can be exercised, and it is never shipped."""
import re

TOKEN = re.compile(r"[a-z0-9]+")


def words(text):
    return {w for w in TOKEN.findall((text or "").lower()) if len(w) > 2}


def ranking(entries, text, k):
    wanted = words(text)
    scored = []
    for entry in entries:
        shared = wanted & words(" ".join([entry["id"].replace("-", " "), entry.get("title", ""), entry.get("summary", "")]))
        if shared:
            scored.append((entry["id"], 10.0 * len(shared)))   # scaled so the default Gate thresholds, tuned to one ranking's scores, mean something
    return sorted(scored, key=lambda pair: (-pair[1], pair[0]))[:k]
