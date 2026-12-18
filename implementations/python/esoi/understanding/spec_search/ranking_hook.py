"""The ranking hook: how Specification search ranks specifications, supplied by the repository that adopts a ranking.

ESOI holds no ranking algorithm, neither words nor meaning (the author, 2026-12-17: a ranking that counts as AI belongs to the AI hub of hubs structure,
AHOHS). Specification search and Solution consideration therefore call a ranking they are given. The ranking compares a request with the specifications by
the similarity of problems first and then of ideals, which the intent that adopts it decides how to measure.

A ranking is a function ``ranking(entries, text, k)``: ``entries`` are the index entries (``id``, ``kind``, ``title``, ``summary``, ``refs``, ``intent``), ``text`` the
request in its own words and ``k`` how many to return; it returns ``(id, score)`` pairs of entries, best first, higher scores for a closer match, and an empty
list when nothing bears on the request. A repository adopts one with ``adopt(function)`` or by naming it as ``module:function`` in the environment variable
``ESOI_RANKING``. With none adopted every search raises ``RankingNotAdopted`` naming this; nothing here falls back to matching words.
"""
from __future__ import annotations

import importlib
import os
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

RANKING_ENV = "ESOI_RANKING"
Ranking = Callable[[Sequence[Mapping[str, Any]], str, int], Sequence[Tuple[str, float]]]
adopted_by_call: Dict[str, Optional[Ranking]] = {"ranking": None}

NOT_ADOPTED = (
    "no ranking is adopted for Specification search. ESOI holds no ranking algorithm: adopt one that ranks specifications by the similarity of problems and then "
    f"of ideals, from the repository that provides it (the AI hub of hubs structure), by calling adopt(function) or setting {RANKING_ENV}=module:function")


class RankingNotAdopted(RuntimeError):
    """Raised by every search when no ranking is adopted, so a missing ranking is never answered by something else."""


def adopt(ranking: Optional[Ranking]) -> None:
    """Adopt ``ranking`` for the process, or release the adopted one with ``None``."""
    adopted_by_call["ranking"] = ranking


def named(spec: str) -> Ranking:
    """The function a ``module:function`` string names."""
    module, _, name = spec.partition(":")
    if not module or not name:
        raise RankingNotAdopted(f"{RANKING_ENV} is {spec!r}, which is not module:function; {NOT_ADOPTED}")
    try:
        return getattr(importlib.import_module(module), name)
    except (ImportError, AttributeError) as error:
        raise RankingNotAdopted(f"{RANKING_ENV} names {spec!r}, which cannot be imported ({error}); {NOT_ADOPTED}") from error


def adopted(ranking: Optional[Ranking] = None) -> Ranking:
    """The ranking to use: the one passed, else the one adopted by a call, else the one the environment names. Raises ``RankingNotAdopted`` when there is none."""
    if ranking is not None:
        return ranking
    if adopted_by_call["ranking"] is not None:
        return adopted_by_call["ranking"]
    spec = os.environ.get(RANKING_ENV, "").strip()
    if spec:
        return named(spec)
    raise RankingNotAdopted(NOT_ADOPTED)


def rank(entries: Sequence[Mapping[str, Any]], text: str, k: int, ranking: Optional[Ranking] = None) -> List[Tuple[str, float]]:
    """The ``(id, score)`` pairs of at most ``k`` entries that the adopted ranking returns, best first; a ranking that returns an id no entry has is refused."""
    found = [(str(i), float(s)) for i, s in adopted(ranking)(entries, text, k)][:k]
    known = {e["id"] for e in entries}
    stray = [i for i, _ in found if i not in known]
    if stray:
        raise ValueError(f"the adopted ranking returned ids that are not among the entries: {stray}")
    return found
