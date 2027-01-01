"""The finder that comes with ESOI: lexical, from the project's own specifications of every kind. The likelihood of an entry is the share of the job's words that it holds, where a rare word counts
more than a common one, and a word of its id or name (3) more than one of its summary, purpose or approach (2) or of its other words (1). To a solution, the best of
the problems, ideals, metrics and implementations that are linked to it adds half its likelihood of what is missing. It can't tell that two different words mean the same thing; the hub of hubs' finding is better. Callers
that ask ``find_applicable.or_shipped``, such as ``esoi find`` and ``esoi consider``, use it when no finder is adopted (``adopt(function)`` or ``ESOI_FINDER=module:function`` wins); the others raise ``FinderNotAdopted``. The specification slice also reads its likelihood (``best_likelihoods``) as the evidence that a request concerns the
solution the adopted finder put first."""
from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence

from esoi.structure.intent_registry.tables import parse_csv
from esoi.understanding.spec_search.identifiers import tokens

NO_CANDIDATE_BELOW = 0.23   # a likelihood under this is no candidate
FIELDS = ((1, ("vocab",)), (2, ("summary", "purpose", "approach")), (3, ("id", "title")))      # the weight of a word by where it stands, lightest first; `vocab`: added by `esoi find`
BRINGING = 20      # how many of the best matches bring the solutions they are linked to


def stem(word: str) -> str:
    """A crude common stem (one rule set for every word, no list per scenario), so that `labelling` and `labelled`, or `reuses` and `reuse`, meet."""
    for suffix in ("ations", "ation", "ings", "ing", "ies", "ied", "ers", "ed", "es", "ly", "er", "s"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            return word[: -len(suffix)] + ("y" if suffix in ("ies", "ied") else "")
    return word


def stems(text: str) -> set:
    return {stem(t) for t in tokens(text)}


def alike(text: str) -> set:
    """``stems`` with the group of each word that ``data/find_synonyms.csv`` lists (owner and collaborator, cap and budget), so that a request names an act of `esoi next` in other words. The ranking
    doesn't use it: it found fewer of the solutions that a request concerns with it."""
    words = stems(text)
    return words | {"syn:" + group for group, alike in groups().items() if words & alike}


@lru_cache(maxsize=1)
def groups() -> Dict[str, set]:
    return {row["group"]: {stem(w) for w in row["words"].split(";")} for row in parse_csv(Path(__file__).resolve().parents[2] / "data" / "find_synonyms.csv")}


def lexical_finder(entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "", count: int = 5) -> List[Dict[str, Any]]:
    """The ``count`` entries that hold most of the job's words, best first, each ``{"id", "likelihood", "adapting_parameter"}``."""
    found = ranked(worded(entries), " ".join([purpose, approach, problems, ideals]))
    return [{"id": i, "likelihood": round(likelihood, 3), "adapting_parameter": ""} for i, likelihood in found[:count]]


def best_likelihoods(entries: Sequence[Mapping[str, Any]], texts: Sequence[str]) -> Dict[str, float]:
    """``{id: its highest likelihood over the texts}``, each text a job of its own: the evidence a long request holds, which one likelihood over all its words would dilute."""
    words = worded(entries)
    best: Dict[str, float] = {}
    for ident, likelihood in (found for text in dict.fromkeys(texts) for found in ranked(words, text)):
        best[ident] = max(best.get(ident, 0.0), likelihood)
    return best


def worded(entries: Sequence[Mapping[str, Any]]) -> List[tuple]:
    """``(entry, {word: the weight of the heaviest field that holds it})`` of each entry."""
    return [(e, {w: weight for weight, fields in FIELDS for w in stems(" ".join(str(e.get(f, "")) for f in fields).replace("-", " ").replace("_", " "))}) for e in entries]


def ranked(words: Sequence[tuple], job: str) -> List[tuple]:
    """``(id, likelihood)`` of the entries that share a word with the job, best first."""
    rarity = {w: 1 + math.log((len(words) + 1) / (1 + sum(w in held for _, held in words))) for w in stems(job)}
    most = sum(rarity.values()) * FIELDS[-1][0]
    share = {str(e["id"]): sum(held[w] * r for w, r in rarity.items() if w in held) / most for e, held in words if rarity.keys() & held.keys()}
    solutions = {str(e["id"]) for e, _ in words if e.get("kind") == "solution"}
    refs = {str(e["id"]): e.get("refs", ()) for e, _ in words}
    brought: Dict[str, float] = {}      # the best of them for each solution: many that hold the same word say no more than one
    for ident in sorted(share, key=lambda i: (-share[i], i))[:BRINGING]:
        for solution in solutions.intersection(refs[ident]) if ident not in solutions else ():
            brought[solution] = max(brought.get(solution, 0.0), share[ident])
    for solution, likelihood in brought.items():
        share[solution] = share.get(solution, 0.0) + (1 - share.get(solution, 0.0)) * likelihood / 2
    return sorted(share.items(), key=lambda s: (-s[1], s[0]))
