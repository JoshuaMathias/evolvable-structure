"""The interface of Find an applicable solution, and the hook through which a repository adopts an implementation of it.

Find an applicable solution lets anyone about to create a solution, or to implement a job, find the existing solution that could do it. ESOI specifies only
the interface and the measure (Measure solution applicability, over the candidates returned, weighted by rank); how candidates are found and ordered is each
implementation's design choice, and the repository adopts one. Specification search and Consider existing solutions call it.

A finder is a function ``finder(entries, purpose, approach, problems, ideals, count)``. ``entries`` are the index entries in scope (``id``, ``kind``,
``title``, ``summary``, ``refs``, ``intent``, for a solution also ``purpose``, ``approach`` and ``parameters``, and where several libraries are in scope ``library``); ``purpose`` is the job in its own words and the only
required input; ``approach``, ``problems`` and ``ideals`` are optional narrowing text; ``count`` is how many candidates to return. It returns candidates, best
first: each a mapping ``{"id", "likelihood", "adapting_parameter"}`` (``likelihood`` from 0 to 1 that the entry can do the job, ``adapting_parameter`` the
parameters of its interface, by name, and the values that would fit the job, or an empty string), and an empty list when nothing applies. A pair
``(id, likelihood)`` is accepted as a candidate with no adapting parameter.

A repository adopts a finder with ``adopt(function)`` or by naming it ``module:function`` in ``ESOI_FINDER``. With none adopted ``adopted`` raises ``FinderNotAdopted`` naming this, so a missing
implementation is visible; a caller that also serves without one asks ``or_shipped``, which gives the lexical finder of this folder.
"""
from __future__ import annotations

import importlib
import os
import sys
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.structure.intent_registry.tables import id_of

FINDER_ENV = "ESOI_FINDER"
Finder = Callable[..., Sequence[Any]]
adopted_by_call: Dict[str, Optional[Finder]] = {"finder": None}

NOT_ADOPTED = (
    "no implementation of Find an applicable solution is adopted. ESOI specifies only its interface and its measure (Measure solution applicability): adopt an "
    f"implementation from the repository that provides one (the AI hub of hubs structure), by calling adopt(function) or setting {FINDER_ENV}=module:function")


class FinderNotAdopted(RuntimeError):
    """Raised by every search when no finder is adopted, so a missing implementation is never answered by something else."""


def adopt(finder: Optional[Finder]) -> None:
    """Adopt ``finder`` for the process, or release the adopted one with ``None``."""
    adopted_by_call["finder"] = finder


def named(spec: str) -> Finder:
    """The function a ``module:function`` string names."""
    module, _, name = spec.partition(":")
    if not module or not name:
        raise FinderNotAdopted(f"{FINDER_ENV} is {spec!r}, which is not module:function; {NOT_ADOPTED}")
    try:
        return getattr(importlib.import_module(module), name)
    except (ImportError, AttributeError) as error:
        raise FinderNotAdopted(f"{FINDER_ENV} names {spec!r}, which cannot be imported ({error}); {NOT_ADOPTED}") from error


def adopted(finder: Optional[Finder] = None) -> Finder:
    """The finder to use: the one passed, else the one adopted by a call, else the one the environment names. Raises ``FinderNotAdopted`` when there is none."""
    use = finder or adopted_by_call["finder"]
    if use is None and (spec := os.environ.get(FINDER_ENV, "").strip()):
        use = named(spec)
    if use is None:
        raise FinderNotAdopted(NOT_ADOPTED)
    sys.audit("esoi.chosen_code", getattr(sys.modules.get(getattr(use, "__module__", "")), "__file__", None) or "")   # a case that runs now used it, which no import shows (``seen_inputs``)
    return use


def or_shipped(finder: Optional[Finder] = None) -> Finder:
    """``adopted``, or the finder that comes with ESOI where none was passed, adopted or named: for a caller that also serves somebody who only installed ESOI."""
    if finder is None and adopted_by_call["finder"] is None and not os.environ.get(FINDER_ENV, "").strip():
        from esoi.understanding.find_applicable_solution.lexical_finder import lexical_finder
        return lexical_finder
    return adopted(finder)


def candidate_of(found: Any) -> Dict[str, Any]:
    """One returned candidate as ``{"id", "likelihood", "adapting_parameter"}``."""
    if isinstance(found, Mapping):
        ident, likelihood, adapting = found["id"], found.get("likelihood", 0.0), found.get("adapting_parameter", "")
    else:
        ident, likelihood = found[0], found[1]
        adapting = found[2] if len(found) > 2 else ""
    return {"id": str(ident), "likelihood": float(likelihood), "adapting_parameter": str(adapting or "")}


def in_scope(entries: Sequence[Mapping[str, Any]], scope: Sequence[str] = ()) -> List[Mapping[str, Any]]:
    """The entries of the libraries and intents the scope names (an entry's ``library`` or ``intent``); every entry when the scope is empty, which is the
    default: the project and every library it adopts."""
    wanted = set(scope or ())
    return [e for e in entries if not wanted or e.get("library") in wanted or e.get("intent") in wanted]


def find(entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "", count: int = 5,
         scope: Sequence[str] = (), finder: Optional[Finder] = None) -> List[Dict[str, Any]]:
    """Find an applicable solution: at most ``count`` candidates from ``entries`` (narrowed to ``scope``), best first, each as
    ``{"id", "likelihood", "adapting_parameter"}``. A solution whose id or name is the text itself comes first, whatever the finder makes of the words. A finder that returns an id no entry in scope has
    is refused."""
    use = adopted(finder)
    pool = in_scope(entries, scope)
    if not pool or not (purpose or "").strip():
        return []
    wanted = id_of(purpose)
    named = [str(e["id"]) for e in pool if wanted and e.get("kind") == "solution" and wanted in (id_of(str(e["id"])), id_of(str(e.get("title") or "")))]
    found = [candidate_of((ident, 1.0)) for ident in named]
    found = [*found, *(c for c in map(candidate_of, use(pool, purpose, approach, problems, ideals, count)) if c["id"] not in named)][:count]
    known = {e["id"] for e in pool}
    stray = [c["id"] for c in found if c["id"] not in known]
    if stray:
        raise ValueError(f"the adopted finder returned ids that are not among the entries in scope: {stray}")
    return found


def scored(entries: Sequence[Mapping[str, Any]], text: str, k: int, finder: Optional[Finder] = None) -> List[Tuple[str, float]]:
    """``(id, likelihood)`` of at most ``k`` entries for a task in its own words (its purpose), best first: the form Specification search and the choice of
    knowledge items read."""
    return [(c["id"], c["likelihood"]) for c in find(entries, text, count=k, finder=finder)]
