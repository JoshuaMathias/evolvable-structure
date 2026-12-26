"""Apply a solution to an intent: the applied-solution record, its origin read through, and its bindings checked.

An intent that uses a solution that already exists does not copy it. It keeps one row, an APPLIED solution, in ``applied_solutions.csv`` beside its
``solutions.csv`` (or, in an application that stores its intents elsewhere, the same fields in its own store). The row holds only what is the
applying intent's own: which solution (``origin``), which version policy, the parameter values it binds, its answer to the solution's application question,
how sure it is, and which of its own problems and ideals the use serves. Everything the solution itself says (name, description, purpose, approach,
interface, measures of success, its problems, ideals and metrics) is read from the origin each time and is never stored on the row.

Columns (``COLUMNS``): ``applied_id`` (the row's id), ``intent_id`` (the applying intent), ``kind`` (``solution``: one of the intent's solutions; ``measure``:
carries the parameters of ONE measuring solution for the solution named in ``serves_solution_id``, so a metric's ``measuring_solution_ids`` may name it),
``origin``, ``version_policy``, ``implementation_id`` (empty: selection picks the best implementation for the context), ``parameters`` (the bindings),
``application_answer``, ``certainty``, ``serves_problem_ids``, ``serves_ideal_ids``, ``serves_solution_id`` and ``knowledge_ids`` (reserved, not checked).
Two optional ones say why, and are never taken for one another: ``reason`` why this solution was chosen for the intent instead of other solutions, and ``answer_reason`` why the answer is this one instead of others.

``origin`` is written in the grammar of ``adopts`` (``@<library>/<solution id>``, chains followed as ``resolve.follow`` follows them), plus
``@esoi/<solution id>`` for a solution of the installed ``esoi`` package itself and ``@intent:<intent id>/<solution id>`` for a solution of another
intent (another person's, or the same person's earlier one).

``version_policy`` is ``latest`` or ``pinned:<version>``. Empty means the default: ``latest`` for a library solution, an ``esoi`` solution and the
applier's own earlier intent (it keeps improving), ``pinned`` only for a solution another person shared outside a library; the caller says whether
the applier owns the origin (``default_version_policy``). With no word of ownership the default is ``latest``.

The per-use answer takes the shape of the ``use_record`` of an ESOI application (what a person answered for one use of a solution) (``values``, ``sources``, ``certainty``, ``by``): ``parameters`` holds the ``values``, ``sources`` the source of
each (``stated``, ``known``, ``default`` or ``inferred``), ``certainty`` the number of ESOI's named scale ``certainty`` (``esoi.named_scale("certainty")``; empty for an AI draft the
person has not seen), ``by`` who gave the answer (``person`` or ``ai draft``) and ``application_answer`` the answer to the application question in the person's words;
``fields_of_use_record`` and ``use_record_of`` convert without renaming. A person's answer may have a certainty; a draft has none.

``parameters`` is a JSON object, one entry per origin interface item (a parameter, or an input a person supplies): a plain value is a literal (``{"pace": "weekly"}``), and
``{"from": "abilities"}`` passes down the parameter ``abilities`` of the solution that contains the intent. A parameter is required unless its description
says it is optional or has a default.

The functions take plain dicts, never CSV, so an application can pass rows from its own database: ``apply_solution`` resolves one row against a
``lookup`` (a function ``lookup(origin, version) -> row or None`` that returns the origin solution's columns, or raises ``OriginError`` when it cannot be
read; ``DictLookup`` and ``package_lookup`` build one, ``chained`` joins several) and returns an ``Applied``: the origin's fields read through, the
parsed bindings, ``update_available`` and every problem found. Standard library only.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Dict, FrozenSet, Iterable, List, Mapping, Optional, Sequence, Tuple

from esoi.structure.intent_registry import interface_items
from esoi.structure.intent_registry.tables import ids, read_csv
from esoi.structure.library_adoption.resolve import MAX_CHAIN_DEPTH, parse as parse_library_reference

FILE = "applied_solutions.csv"
KEY = "applied_id"
COLUMNS = ("applied_id", "intent_id", "kind", "origin", "reason", "version_policy", "implementation_id", "parameters", "sources", "application_answer", "certainty", "answer_reason", "by",
           "serves_problem_ids", "serves_ideal_ids", "serves_solution_id", "knowledge_ids")
#: Why this solution was chosen here and no other, and why the answer is this one and no other: both optional, in words. Neither is in every file, so a column is added with the first of them.
REASON, ANSWER_REASON = "reason", "answer_reason"
#: Who carries out this use, where the applying intent says it itself: it stands in place of the origin's `operator`, which stays as it is. Written only when it is said.
OPERATOR = "operator"
#: ``option`` for a line that could be done and wasn't chosen, so that nobody asks about it or carries it out; empty for every other. ``esoi answer`` writes it.
#: What was chosen among several is ``chosen``, and what was chosen before and turned out wrong says so: ``option, ruled out: WHY``.
STATE, OPTION, CHOSEN, RULED_OUT = "state", "option", "chosen", "option, ruled out: "
#: Columns a row of the file may also carry besides ``COLUMNS``: the review marks every specification file has.
MARKS = (OPERATOR, STATE, "reviewed_by", "human_written_fields")
KINDS = ("solution", "measure")
#: Where a value came from, and who gave the answer: the words of an ESOI application's ``use_record``. A person's answer carries a
#: certainty on ESOI's named scale ``certainty`` when it is known; an AI draft the person has not seen has none.
SOURCES = ("stated", "known", "default", "inferred")
AUTHORS = ("person", "ai draft")
LATEST, PINNED = "latest", "pinned:"
PACKAGE = "esoi"   # ``@esoi/<solution id>``: the solutions of the installed package
#: What only the origin may say: a row that carries any of these has copied the solution instead of applying it. (``parameters`` is not here: on a row it holds the bindings.)
ORIGIN_ONLY = ("name", "description", "purpose", "approach", "out_of_scope", "measures_of_success", "milestones", "limitations", "inputs", "outputs",
               "effects", "usage_notes", "application_question", "problem_ids", "ideal_ids", "metric_ids")
#: The fields of the origin solution that are read through: returned with an applied row, never stored on it.
READ_THROUGH = ("solution_id", "name", "description", "purpose", "approach", "out_of_scope", "measures_of_success", "milestones", "limitations", "parameters",
                "inputs", "outputs", "effects", "usage_notes", "application_question", "operator", "problem_ids", "ideal_ids", "metric_ids")
UNBOUND = "it does not bind the required parameter "   # how the problem of a required parameter without a value begins: a question not answered yet
INTENT_REFERENCE = re.compile(r"^@intent:([\w.-]+)/([\w.-]+)$")
OPTIONAL = re.compile(r"\b(optional|by default|default)\b", re.I)


def only_an_option(row: Mapping[str, Any]) -> bool:
    """Whether a line could be done and wasn't chosen, or not any more."""
    return str(row.get(STATE) or "").startswith(OPTION)


def ruled_out(row: Mapping[str, Any]) -> str:
    """Why a line that was chosen before is ruled out; blank for every other."""
    said = str(row.get(STATE) or "")
    return said[len(RULED_OUT):] if said.startswith(RULED_OUT) else ""


class OriginError(Exception):
    """A lookup raises this when it cannot read the origin at all (a library that cannot be read, a chain that breaks); the message names why."""


@dataclass(frozen=True)
class Origin:
    """A parsed ``origin`` reference: ``kind`` is ``library`` (``@<library>/<id>``), ``esoi`` (``@esoi/<id>``) or ``intent`` (``@intent:<intent>/<id>``);
    ``owner`` is the library name or intent id."""
    kind: str
    owner: str
    solution_id: str

    @property
    def text(self) -> str:
        return f"@intent:{self.owner}/{self.solution_id}" if self.kind == "intent" else f"@{self.owner}/{self.solution_id}"


def parse_origin(cell: str) -> Optional[Origin]:
    """The ``Origin`` an ``origin`` cell names, or None when it is empty or not written ``@library/solution``, ``@esoi/solution`` or ``@intent:intent/solution``."""
    text = (cell or "").strip()
    found = INTENT_REFERENCE.match(text)
    if found:
        return Origin("intent", found.group(1), found.group(2))
    library = parse_library_reference(text)
    if library is None:
        return None
    return Origin("esoi" if library[0] == PACKAGE else "library", library[0], library[1])


Lookup = Callable[[Origin, str], Optional[Mapping[str, Any]]]


def default_version_policy(origin: Origin, applier_owns_origin: Optional[bool] = None) -> str:
    """The policy an empty ``version_policy`` means: ``latest``, except ``pinned`` for an intent's solution another person owns (``applier_owns_origin`` is False).
    A pinned default has no version here: the caller pins the version it read (``pinned:<version>``)."""
    return PINNED.rstrip(":") if origin.kind == "intent" and applier_owns_origin is False else LATEST


def parse_policy(cell: str) -> Optional[Tuple[str, str]]:
    """``(policy, version)`` of a ``version_policy`` cell (``("latest", "")`` or ``("pinned", "1.2")``); ``("", "")`` for an empty cell; None when malformed."""
    text = (cell or "").strip()
    if not text:
        return "", ""
    if text == LATEST:
        return LATEST, ""
    if text.startswith(PINNED) and text[len(PINNED):].strip():
        return "pinned", text[len(PINNED):].strip()
    return None


@dataclass(frozen=True)
class Binding:
    """The value one origin parameter gets: a ``literal``, or (``pass_down`` set) the parameter of the containing solution of that name."""
    parameter: str
    literal: Any = None
    pass_down: str = ""


def parse_bindings(cell: Any) -> Tuple[Dict[str, Binding], str]:
    """``({parameter: Binding}, error)`` for a ``parameters`` cell (a JSON object text) or an already parsed dict. An entry ``{"from": name}`` passes down
    the containing solution's parameter ``name``; any other value is a literal. An empty cell binds nothing; text that is not a JSON object is an error."""
    if isinstance(cell, str):
        text = cell.strip()
        if not text:
            return {}, ""
        try:
            cell = json.loads(text)
        except json.JSONDecodeError:
            return {}, "its parameters are not a JSON object ({\"parameter\": value}; {\"parameter\": {\"from\": \"name\"}} passes a parameter down)"
    if cell is None:
        return {}, ""
    if not isinstance(cell, Mapping):
        return {}, "its parameters are not a JSON object ({\"parameter\": value}; {\"parameter\": {\"from\": \"name\"}} passes a parameter down)"
    out: Dict[str, Binding] = {}
    for name, value in cell.items():
        if isinstance(value, Mapping) and set(value) == {"from"}:
            out[str(name)] = Binding(str(name), pass_down=str(value["from"]))
        else:
            out[str(name)] = Binding(str(name), literal=value)
    return out, ""


def interface_parameters(origin_row: Mapping[str, Any]) -> Optional[List[interface_items.Item]]:
    """The origin's interface parameters as items, or None when its parameters are free text (nothing can then be checked against them)."""
    return interface_items.parse(str(origin_row.get("parameters") or ""))


def required_parameters(items: Iterable[interface_items.Item]) -> List[str]:
    """The names of the parameters a row must bind: all but those whose description says they are optional or have a default."""
    return [i.name for i in items if not OPTIONAL.search(i.description)]


@dataclass
class Applied:
    """One applied row resolved: the row's own fields, the origin read through (not stored anywhere), the bindings and every problem found."""
    row: Dict[str, Any]
    origin: Optional[Origin] = None
    policy: str = LATEST                      # the effective policy: ``latest`` or ``pinned:<version>``
    read_through: Dict[str, str] = field(default_factory=dict)   # the origin's ``READ_THROUGH`` fields
    chain: Tuple[str, ...] = ()               # each ``@library/solution`` an adoption chain followed to the root row
    version: str = ""                         # the version read ("" when the lookup states none)
    latest_version: str = ""                  # the newest version the lookup knows ("" when it states none)
    update_available: bool = False            # pinned, and the origin has a newer version
    bindings: Dict[str, Binding] = field(default_factory=dict)
    problems: List[str] = field(default_factory=list)
    unresolved: List[str] = field(default_factory=list)   # why the origin could not be read (part of ``problems``; a caller may treat it as softer)

    @property
    def ok(self) -> bool:
        return not self.problems

    @property
    def applied_id(self) -> str:
        return str(self.row.get(KEY) or "")


@dataclass(frozen=True)
class IntentScope:
    """What the applying intent holds, for ``serves_*`` and ``serves_solution_id``: the ids of its own problems, ideals and solutions (applied rows of kind
    ``solution`` included). ``None`` for a field means the caller does not check it."""
    problem_ids: Optional[FrozenSet[str]] = None
    ideal_ids: Optional[FrozenSet[str]] = None
    solution_ids: Optional[FrozenSet[str]] = None


def follow_origin(lookup: Lookup, origin: Origin, version: str = "") -> Tuple[Optional[Mapping[str, Any]], Tuple[str, ...], str]:
    """``(root row, links followed, error)``: the origin's row, and while it ``adopts`` another library's solution the row that one names, as
    ``resolve.follow`` does (a malformed reference, a cycle and more than ``MAX_CHAIN_DEPTH`` hops are errors that name the chain). The pinned ``version``
    applies to the first hop only: a library's own adoption of another library follows that library's latest."""
    try:
        row = lookup(origin, version)
    except OriginError as error:
        return None, (), str(error)
    if row is None:
        return None, (), f"{origin.text} does not exist" + (f" at version {version}" if version else "")
    links: List[str] = []
    seen = {origin.text}
    while str(row.get("adopts") or "").strip():
        cell = str(row["adopts"]).strip()
        parsed = parse_origin(cell)
        named = " -> ".join([origin.text] + links)
        if parsed is None or parsed.kind == "intent":
            return None, tuple(links), f"adoption chain {named}: {cell!r} is not written @library/solution_id"
        if len(links) >= MAX_CHAIN_DEPTH:
            return None, tuple(links), f"adoption chain {named} -> {parsed.text}: more than {MAX_CHAIN_DEPTH} hops; next: adopt nearer the root"
        if parsed.text in seen:
            return None, tuple(links) + (parsed.text,), f"adoption chain {named} -> {parsed.text}: a cycle, {parsed.text} is reached twice"
        seen.add(parsed.text)
        links.append(parsed.text)
        try:
            row = lookup(parsed, "")
        except OriginError as error:
            return None, tuple(links), f"adoption chain {named} -> {parsed.text}: {error}"
        if row is None:
            return None, tuple(links), f"adoption chain {named} -> {parsed.text}: no such solution"
    return row, tuple(links), ""


def bind_problems(items: Optional[List[interface_items.Item]], bindings: Mapping[str, Binding], containing: Optional[Iterable[str]],
                  extra_items: Iterable[str] = ()) -> List[str]:
    """Problems of the bindings against the origin's interface parameters (``items``, None when free text; ``extra_items`` are further names a row may give a value, the origin's inputs) and the containing solution's parameter names
    (``containing``, None when the intent has no containing solution): each binding names a real parameter, a pass-down names a parameter of the containing
    solution, and every required parameter is bound."""
    out: List[str] = []
    held = set(containing) if containing is not None else None
    if items is not None:
        known = {i.name for i in items} | set(extra_items)
        out += [f"it binds {name!r}, which is not a parameter of the solution it applies ({', '.join(sorted(known)) or 'it has none'})" for name in bindings if name not in known]
        out += [f"{UNBOUND}{name!r}" for name in required_parameters(items) if name not in bindings]
    for binding in bindings.values():
        if not binding.pass_down:
            continue
        if held is None:
            out.append(f"it passes {binding.parameter!r} down from {binding.pass_down!r}, but the intent has no containing solution with parameters")
        elif binding.pass_down not in held:
            out.append(f"it passes {binding.parameter!r} down from {binding.pass_down!r}, which is not a parameter of the containing solution ({', '.join(sorted(held)) or 'it has none'})")
    return out


def answer_problems(row: Mapping[str, Any]) -> List[str]:
    """Problems of the per-use answer against the ``use_record`` shape: ``sources`` is a JSON object of the sources ``SOURCES`` for names the row gives a value; ``by`` is
    ``person`` or ``ai draft``; ``certainty`` is a level of ESOI's named scale ``certainty``, optional for a person's answer and empty for an AI draft."""
    out: List[str] = []
    values, error = parse_bindings(row.get("parameters"))
    sources = row.get("sources")
    if sources is None:
        sources = {}
    if isinstance(sources, str):
        try:
            sources = json.loads(sources) if sources.strip() else {}
        except json.JSONDecodeError:
            sources = None
    if not isinstance(sources, Mapping):
        out.append("its sources are not a JSON object ({\"parameter\": \"stated\"})")
    else:
        out += [f"its source for {k!r} is {v!r}; it is one of {', '.join(SOURCES)}" for k, v in sources.items() if v not in SOURCES]
        out += [f"it gives a source for {k!r}, which it holds no value for" for k in sources if not error and k not in values]
    by = str(row.get("by") or "").strip()
    if by and by not in AUTHORS:
        out.append(f"its by is {by!r}; it is one of {', '.join(AUTHORS)}")
    certainty = row.get("certainty")
    given = certainty is not None and str(certainty).strip() != ""
    if given:
        try:
            number = certainty_number(certainty)
        except ValueError as problem:
            out.append(f"its certainty {certainty!r} is not a level of the scale certainty ({problem})")
            number = 0.0 if by != "ai draft" else None      # said once
        if by == "ai draft":
            out.append("it is an AI draft the person has not seen, so it has no certainty of theirs; next: empty certainty until the person has seen it")
        elif number is None:
            out.append("its certainty is not a number of the scale certainty")
    return out


def certainty_number(value: Any) -> Optional[float]:
    """The number of ESOI's named scale ``certainty`` for a number, a numeric string or a level's phrase; None for empty or n/a; ValueError for what the scale does not define."""
    from esoi.optimization.leaderboard.rating_scale import ScaleError, named_scale
    if value is None or str(value).strip().lower() in ("", "n/a"):
        return None
    try:
        found = named_scale("certainty").value_of(value)
    except ScaleError as error:
        raise ValueError(str(error)) from error
    return None if found is None or str(found).strip().lower() == "n/a" else float(found)


def fields_of_use_record(record: Mapping[str, Any], application_answer: str = "") -> Dict[str, Any]:
    """The applied-row fields of a ``use_record`` (a per-use answer: ``values``, ``sources``, ``certainty``, ``by``), with no renaming of its parts:
    ``values`` become ``parameters``. ``application_answer`` is the person's own words, which a use record does not carry."""
    return {"parameters": dict(record.get("values") or {}), "sources": dict(record.get("sources") or {}), "certainty": record.get("certainty"),
            "by": record.get("by") or "", "application_answer": application_answer}


def use_record_of(row: Mapping[str, Any]) -> Dict[str, Any]:
    """The ``use_record`` shape of an applied row (without ``solution_id``, which is the origin's): ``values``, ``sources``, ``certainty`` (the number) and ``by``."""
    bindings, _ = parse_bindings(row.get("parameters"))
    sources = row.get("sources")
    if isinstance(sources, str):
        try:
            sources = json.loads(sources) if sources.strip() else {}
        except json.JSONDecodeError:
            sources = {}
    try:
        number = certainty_number(row.get("certainty"))
    except ValueError:
        number = None   # a value the scale does not define is reported by ``apply_solution``, never carried into a record
    return {"values": {k: (b.literal if not b.pass_down else {"from": b.pass_down}) for k, b in bindings.items()}, "sources": dict(sources or {}), "certainty": number,
            "by": str(row.get("by") or "")}


def row_problems(row: Mapping[str, Any], origin_row: Optional[Mapping[str, Any]], scope: Optional[IntentScope]) -> List[str]:
    """Problems of the row's own fields: id, kind, policy syntax, copied origin fields, an answer without a question, and ``serves_*`` ids the applying intent lacks."""
    out: List[str] = []
    for column in ("applied_id", "intent_id", "origin"):
        if not str(row.get(column) or "").strip():
            out.append(f"it has no {column}")
    kind = str(row.get("kind") or "").strip()
    if kind not in KINDS:
        out.append(f"its kind is {kind!r}; it is one of {', '.join(KINDS)}")
    if parse_policy(str(row.get("version_policy") or "")) is None:
        out.append(f"its version_policy {row.get('version_policy')!r} is not `latest` or `pinned:<version>`")
    copied = [k for k in ORIGIN_ONLY if str(row.get(k) or "").strip()]
    if copied:
        out.append(f"it carries {', '.join(copied)} of its own, which only the origin says; next: empty them (they are read from the origin; the problems and ideals this use serves are `serves_problem_ids` and `serves_ideal_ids`)")
    if str(row.get("application_answer") or "").strip() and origin_row is not None and not str(origin_row.get("application_question") or "").strip():
        out.append("it holds an application_answer, but the solution it applies has no application question")
    out += answer_problems(row)
    serves = str(row.get("serves_solution_id") or "").strip()
    if kind == "measure" and not serves:
        out.append("it is a measure but serves no solution (serves_solution_id)")
    if kind == "solution" and serves:
        out.append("it names serves_solution_id, which only a measure row has")
    if scope is not None:
        for column, held in (("serves_problem_ids", scope.problem_ids), ("serves_ideal_ids", scope.ideal_ids)):
            if held is not None:
                out += [f"{column} names {i!r}, which is not in the applying intent" for i in ids(str(row.get(column) or "")) if i not in held]
        if serves and scope.solution_ids is not None and serves not in scope.solution_ids:
            out.append(f"serves_solution_id names {serves!r}, which is not a solution of the applying intent")
    return out


def apply_solution(row: Mapping[str, Any], lookup: Lookup, scope: Optional[IntentScope] = None, containing_parameters: Optional[Iterable[str]] = None,
                   applier_owns_origin: Optional[bool] = None, check_version: bool = True) -> Applied:
    """Resolve one applied row (a plain dict with the ``COLUMNS``): read its origin through ``lookup`` at the row's version policy, parse its bindings, and
    check everything the record promises (origin resolves, the pinned version exists, bindings name real parameters, a pass-down names a parameter of the
    containing solution, required parameters are bound, ``serves_*`` ids exist in the applying intent, an answer only where the origin has a question, no copied
    origin field). Returns the ``Applied`` with its ``problems`` (empty when the row is sound); the stored row is never changed.

    ``scope`` is what the applying intent holds (``IntentScope``); ``containing_parameters`` are the parameter names of the solution that contains the intent
    (None: it has none); ``applier_owns_origin`` decides the default policy of an ``@intent:`` origin; ``check_version`` is False for a lookup that cannot tell
    which versions exist."""
    applied = Applied(dict(row))
    origin = parse_origin(str(row.get("origin") or ""))
    applied.origin = origin
    policy = parse_policy(str(row.get("version_policy") or ""))
    kind, pinned = (policy or ("", ""))
    if origin is None:
        applied.problems += [f"its origin {row.get('origin')!r} is not written @library/solution_id, @esoi/solution_id or @intent:intent_id/solution_id"] if str(row.get("origin") or "").strip() else []
        applied.problems += row_problems(row, None, scope)
        return applied
    kind = kind or default_version_policy(origin, applier_owns_origin)
    applied.policy = f"pinned:{pinned}" if kind == "pinned" and pinned else LATEST if kind == LATEST else kind
    root, links, error = follow_origin(lookup, origin, "")
    if root is None:
        applied.unresolved.append(error)
        applied.problems.append(f"its origin does not resolve: {error}")
    else:
        latest = str(root.get("version") or "")
        applied.latest_version = latest
        if pinned and check_version:
            fixed, links, error = follow_origin(lookup, origin, pinned)
            if fixed is None:
                applied.problems.append(f"its pinned version {pinned!r} does not exist for {origin.text}" if "does not exist" in error else f"its origin does not resolve at version {pinned}: {error}")
                root = None
            else:
                root = fixed
        if root is not None:
            applied.version = str(root.get("version") or "")
            applied.update_available = bool(pinned and latest and latest != pinned)
            applied.chain = links
            applied.read_through = {k: str(root.get(k) or "") for k in READ_THROUGH if k in root}
            if own := str(row.get(OPERATOR) or "").strip():      # who carries out this use, said by the applying intent
                applied.read_through[OPERATOR] = own
    applied.bindings, error = parse_bindings(row.get("parameters"))
    if error:
        applied.problems.append(error)
    elif root is not None:
        applied.problems += bind_problems(interface_parameters(root), applied.bindings, containing_parameters,
                                          interface_items.names(str(root.get("inputs") or "")))
    applied.problems += row_problems(row, root, scope)
    return applied


def apply_solutions(rows: Iterable[Mapping[str, Any]], lookup: Lookup, scopes: Optional[Mapping[str, IntentScope]] = None, **options: Any) -> List[Applied]:
    """``apply_solution`` for each row, each with the scope of its own ``intent_id`` (``scopes``, by intent id)."""
    return [apply_solution(r, lookup, (scopes or {}).get(str(r.get("intent_id") or "")), **options) for r in rows]


def measure_rows(rows: Iterable[Mapping[str, Any]], solution_id: Optional[str] = None) -> List[Mapping[str, Any]]:
    """The rows of kind ``measure`` (those serving ``solution_id`` when given): each carries one measuring solution's parameters for a solution."""
    return [r for r in rows if str(r.get("kind") or "") == "measure" and (solution_id is None or str(r.get("serves_solution_id") or "") == solution_id)]


def measure_ids(rows: Iterable[Mapping[str, Any]]) -> FrozenSet[str]:
    """The ids of the measure rows: a metric's ``measuring_solution_ids`` may name any of them as well as a measuring solution."""
    return frozenset(str(r.get(KEY) or "") for r in measure_rows(rows)) - {""}


def metric_measure_problems(metric: Mapping[str, Any], rows: Iterable[Mapping[str, Any]]) -> List[str]:
    """A metric names a measure row in ``measuring_solution_ids`` only when that row serves the solution the metric measures (``solution_ids``)."""
    mine = set(ids(str(metric.get("solution_ids") or metric.get("solution_id") or "")))
    held = {str(r.get(KEY) or ""): r for r in measure_rows(rows)}
    return [f"it names the measure {i} for {held[i].get('serves_solution_id')}, which is not the solution it measures ({', '.join(sorted(mine)) or 'none'})"
            for i in ids(str(metric.get("measuring_solution_ids") or "")) if i in held and str(held[i].get("serves_solution_id") or "") not in mine]


# ---- lookups ------------------------------------------------------------------------------------------------------------------------------------

class DictLookup:
    """A lookup over plain dicts, for an application that holds its library and intents itself.

    ``libraries`` is ``{library name: {solution id: row}}`` (the newest version of each solution), ``intents`` is ``{intent id: {solution id: row}}``, and
    ``versions`` is ``{origin text: {version: row}}`` for the solutions whose older versions are kept. A row's ``version`` key, when present, is its version.
    A pinned version that ``versions`` does not hold is found only when it is the newest row's own version."""

    def __init__(self, libraries: Optional[Mapping[str, Mapping[str, Mapping[str, Any]]]] = None, intents: Optional[Mapping[str, Mapping[str, Mapping[str, Any]]]] = None,
                 versions: Optional[Mapping[str, Mapping[str, Mapping[str, Any]]]] = None) -> None:
        self.libraries, self.intents, self.versions = libraries or {}, intents or {}, versions or {}

    def __call__(self, origin: Origin, version: str = "") -> Optional[Mapping[str, Any]]:
        table = self.intents.get(origin.owner) if origin.kind == "intent" else self.libraries.get(origin.owner)
        if table is None:
            if origin.kind in ("intent", "esoi"):
                return None   # an intent it does not hold, or the package's own solutions (``package_lookup``'s): not this lookup's to answer
            raise OriginError(f"the library {origin.owner} is not known")
        row = table.get(origin.solution_id)
        if version:
            old = (self.versions.get(origin.text) or {}).get(version)
            return old if old is not None else (row if row is not None and str(row.get("version") or "") == version else None)
        return row


@lru_cache(maxsize=1)
def package_solutions() -> Dict[str, Dict[str, str]]:
    """Every solution the installed ``esoi`` package specifies (each ``solutions.csv`` beside its code), by solution id, each row stamped with ``version`` = the
    package's version. The first row of an id wins."""
    import esoi
    out: Dict[str, Dict[str, str]] = {}
    package = Path(esoi.__file__).resolve().parent
    for path in sorted(package.rglob("solutions.csv")):
        for row in read_csv(path):
            sid = (row.get("solution_id") or "").strip()
            if sid:
                out.setdefault(sid, {**row, "version": esoi.__version__})
    from esoi.structure.library_adoption import inheritance
    built = [row for path in sorted(package.rglob("implementations.csv")) for row in read_csv(path)]
    for path in sorted(package.rglob("intent.csv")):    # an intent is the implementation of the solution it is written for
        built += [{"solution_id": row["implements"].partition(":")[0], "implementation_id": row["implements"] if ":" in row["implements"] else f"{row['implements']}:{row.get('intent_id', '')}",
                   "uses_solution_ids": row.get("uses_solution_ids", "")} for row in read_csv(path) if (row.get("implements") or "").strip()]
    inheritance.note_approaches(out.values(), built)
    inheritance.complete(list(out.values()), None, built)
    return out


def package_lookup(origin: Origin, version: str = "") -> Optional[Mapping[str, Any]]:
    """The lookup of ``@esoi/<solution id>``: the solutions of the installed package, which holds one version only (a pinned version is found only when it is that one).
    Any other kind of origin is not this lookup's (None), so it chains with an application's own."""
    if origin.kind != "esoi":
        return None
    row = package_solutions().get(origin.solution_id)
    return row if row is not None and (not version or version == row.get("version")) else None


def chained(*lookups: Lookup) -> Lookup:
    """One lookup from several: the first that returns a row answers; an ``OriginError`` is raised only when none answered and one raised."""
    def lookup(origin: Origin, version: str = "") -> Optional[Mapping[str, Any]]:
        failure: Optional[OriginError] = None
        for each in lookups:
            try:
                row = each(origin, version)
            except OriginError as error:
                failure = failure or error
                continue
            if row is not None:
                return row
        if failure is not None:
            raise failure
        return None
    return lookup


# ---- the code view -------------------------------------------------------------------------------------------------------------------------------

def literal_text(value: Any) -> str:
    """A literal as the code view writes it: a string in double quotes, anything else as JSON."""
    return json.dumps(value, ensure_ascii=False)


def code_line(applied: Applied) -> str:
    """One line of the code view for a resolved applied row of kind solution: ``outputs = origin_solution(inputs, parameter=value)``, the function named by the
    origin solution's id, inputs by position (the names of the origin's inputs), each bound parameter by name (a literal, or the containing parameter it
    passes down), outputs from the origin's output names. A row whose origin could not be read shows what it can: its origin's id and its bindings."""
    through = applied.read_through
    outs = [i.name for i in interface_items.parse(through.get("outputs", "")) or []] or (["result"] if through.get("outputs", "").strip() else [])
    ins = [i.name for i in interface_items.parse(through.get("inputs", "")) or []] if through else []
    params = [f"{b.parameter}={b.pass_down or literal_text(b.literal)}" for b in applied.bindings.values()]
    name = (applied.origin.solution_id if applied.origin else str(applied.row.get("origin") or "applied")).replace("-", "_")
    call = f"{name}({', '.join(ins + params)})"
    return f"{', '.join(outs)} = {call}" if outs else call


def code_lines(applied: Iterable[Applied]) -> List[str]:
    """The code view lines of the applied rows of kind ``solution`` (measure rows are not solutions of the intent, so they are not listed)."""
    return [code_line(a) for a in applied if str(a.row.get("kind") or "solution") == "solution"]
