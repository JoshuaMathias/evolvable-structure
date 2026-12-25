"""Which field of ESOI something fills: every item that is asked, shown, drafted, confirmed, changed or handed over says it, so it is always possible to know.

An item is ``{"label", "value", "field": {"type", "id", "field", "part"}, "applied_as", "origin", "words", "certainty"}`` (``item``). ``label`` is the plain word a person reads and ``field`` the exact place: the
type of the specification, or ``Applied solution`` and ``Application`` for what belongs to one use of a solution; its id (or the id it will get; for a use, its ``applied_id``), the field as the template names it, and the part of it where the field holds several (the name of one parameter or input). ``applied_as`` is the id
of the applied line it goes with. The names of these keys and how a field is printed (``shown``) stand here alone, so another form is a change in one place.

A field that isn't in the template can't be named (``exact`` refuses it). One thing fills none: a result, which is recorded for a metric. Its item says what it is a ``result_of``."""
from __future__ import annotations

import csv
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, FrozenSet, List, Mapping, Sequence, Tuple

TEMPLATE = Path(__file__).resolve().parents[2] / "data" / "esoi_template.csv"
NO_FIELD = "a result is recorded for a metric and fills no field of a specification"
SMALL = {"of", "it", "is", "to"}
Field = Dict[str, str]


@lru_cache(maxsize=1)
def template() -> FrozenSet[Tuple[str, str]]:
    """``(type, field)`` of everything the author's templates hold."""
    with TEMPLATE.open(encoding="utf-8", newline="") as handle:
        return frozenset((r["entity"], r["field_key"]) for r in csv.DictReader(handle) if r["field_key"] not in ("definition", "what_it_is_not"))


def named(key: str) -> str:
    """The field as the template writes it: ``measures_of_success`` is Measures of Success."""
    return " ".join(w if n and w in SMALL else w.capitalize() for n, w in enumerate(key.split("_")))


def exact(entity: str, key: str, ident: str = "", part: str = "") -> Field:
    if (entity, key) not in template():
        raise KeyError(f"{entity} has no field {key!r} in the template")
    return {"type": capital(entity.replace("_", " ")), "id": ident, "field": named(key), "part": part}


def item(label: str, value: Any, field: Mapping[str, str], applied_as: str = "", origin: str = "", words: str = "", certainty: str = "", **more: Any) -> Dict[str, Any]:
    return {"label": label, "value": value, "field": dict(field), "applied_as": applied_as, "origin": origin, "words": words, "certainty": certainty, **more}


def result(label: str, value: Any, metric_id: str, applied_as: str = "", words: str = "") -> Dict[str, Any]:
    """How something went. It is the one item without a ``field``."""
    return {"label": label, "value": value, "result_of": exact("metric", "formula", metric_id), "no_field": NO_FIELD, "applied_as": applied_as, "words": words}


def capital(text: Any) -> str:
    """A text as it starts a line or follows a label: its first letter raised, the rest as it was written."""
    text = str(text)
    return text[:1].upper() + text[1:]


def said(label: str, value: Any) -> str:
    """``Wind down: Phone out of the bedroom at 10:30 pm``."""
    return f"{capital(label)}: {capital(value)}"


def shown(*fields: Mapping[str, str]) -> str:
    """The exact fields as they are printed behind a plain label: ``[Application: Arguments, wind down]``. The part is in words here, and by its exact name in the data."""
    by_type: Dict[str, List[str]] = {}
    for f in fields:
        by_type.setdefault(f["type"], []).append(f["field"] + (f", {f['part'].replace('_', ' ')}" if f["part"] else ""))
    return f"[{'; '.join(f'{kind}: ' + ' + '.join(dict.fromkeys(names)) for kind, names in by_type.items())}]"


def fills(*places: Sequence[str]) -> str:
    """The same for a form, where no id is known yet: ``fills(("application", "answer"))``."""
    return shown(*(exact(*p) for p in places)).strip("[]")
