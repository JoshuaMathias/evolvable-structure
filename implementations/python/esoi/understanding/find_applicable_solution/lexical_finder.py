"""A default finder for Find an applicable solution: lexical, from the project's own specifications. It ranks the solutions of the index by how many of the words of the job appear
in each one's name, purpose and approach (name and purpose count double), and returns the best first with a likelihood from 0 to 1. It is a word-overlap finder and nothing more: it
cannot tell that two different words mean the same thing, and the hub of hubs' finding is better. ``esoi find`` uses it only when no finder is adopted (``adopt(function)`` or
``ESOI_FINDER=module:function`` keeps working and wins); the library's other callers still raise ``FinderNotAdopted`` with none adopted, so a missing finder stays visible there. The specification slice also reads its likelihood (``best_likelihoods``) as the evidence
that a request concerns the solution the adopted finder put first, because this one is not relative to the best candidate."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Sequence

from esoi.understanding.spec_search.identifiers import tokens

NO_CANDIDATE_BELOW = 0.2   # a likelihood under this is no candidate


def stem(word: str) -> str:
    """A crude common stem (one rule set for every word, no list per scenario), so that `labelling` and `labelled`, or `reuses` and `reuse`, meet."""
    for suffix in ("ations", "ation", "ings", "ing", "ies", "ied", "ers", "ed", "es", "ly", "er", "s"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            return word[: -len(suffix)] + ("y" if suffix in ("ies", "ied") else "")
    return word


_GROUPS: dict = {}


def groups() -> dict:
    """``{stem: group id}`` read once from ``data/find_synonyms.csv``: words that mean the same thing for finding a solution (owner and collaborator, cap and budget). One table for every solution."""
    if not _GROUPS:
        import csv
        from pathlib import Path
        path = Path(__file__).resolve().parents[2] / "data" / "find_synonyms.csv"
        if path.is_file():
            for row in csv.DictReader(open(path, encoding="utf-8")):
                for w in row["words"].split(";"):
                    _GROUPS.setdefault(stem(w.strip().lower()), row["group"])
        _GROUPS.setdefault("", "")
    return _GROUPS


def stems(text: str) -> set:
    base = {stem(t) for t in tokens(text)}
    table = groups()
    return base | {"syn:" + table[w] for w in base if table.get(w)}


def lexical_finder(entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "", count: int = 5) -> List[Dict[str, Any]]:
    """``entries`` are index entries; returns ``[{"id", "likelihood", "adapting_parameter"}]`` best first for the solutions among them. A word counts by how rare it is among the solutions (a word in
    every solution says little), a name or purpose word counts double, and the vocabulary of a solution includes the problems and ideals it links to, so a request in the words of the problem it
    solves finds it."""
    wanted = stems(" ".join([purpose, approach, problems, ideals]))
    if not wanted:
        return []
    scored = scored_against(documents(entries), wanted)
    return [{"id": i, "likelihood": round(l, 3), "adapting_parameter": ""} for l, i in scored[:count]]


def best_likelihoods(entries: Sequence[Mapping[str, Any]], texts: Sequence[str]) -> Dict[str, float]:
    """``{solution id: its highest likelihood over the texts}``, each text scored on its own as a job: the evidence a long request holds, which one score over all its words would dilute."""
    docs = documents(entries)
    best: Dict[str, float] = {}
    for text in dict.fromkeys(texts):
        wanted = stems(text)
        for likelihood, sid in scored_against(docs, wanted) if wanted else ():
            best[sid] = max(best.get(sid, 0.0), likelihood)
    return best


def documents(entries: Sequence[Mapping[str, Any]]) -> List[tuple]:
    """``(id, name and purpose words, the other words)`` of each solution among the entries."""
    by_id = {str(e["id"]): e for e in entries}
    docs = []
    for entry in entries:
        if entry.get("kind") != "solution":
            continue
        double = stems(" ".join(str(entry.get(k, "")) for k in ("title", "purpose")))
        single = stems(" ".join(str(entry.get(k, "")) for k in ("approach", "summary", "vocab")))   # `vocab`: what the solution's usage, outputs and commands say, added by `esoi find`
        for ref in entry.get("refs", []):   # the problems and ideals it answers say in other words what it is for
            linked = by_id.get(str(ref))
            if linked is not None and linked.get("kind") in ("problem", "ideal"):
                single |= stems(" ".join(str(linked.get(k, "")) for k in ("title", "summary")))
        docs.append((str(entry["id"]), double, single - double))
    return docs


def scored_against(docs: Sequence[tuple], wanted: set) -> List[tuple]:
    """``(likelihood, solution id)`` of the solutions that share a word with ``wanted``, best first."""
    seen = {w: sum(1 for _, d, one in docs if w in d or w in one) for w in wanted}
    weight = {w: 1.0 / (1 + seen[w]) ** 0.5 for w in wanted}   # a rarer word is worth more
    total = sum(weight.values()) * 2 or 1.0
    scored = []
    for sid, double, single in docs:
        hits = sum(weight[w] * 2 for w in wanted & double) + sum(weight[w] for w in wanted & single)
        if hits:
            scored.append((min(1.0, hits / total * 1.4), sid))
    scored.sort(key=lambda s: (-s[0], s[1]))
    return scored
