"""Knowledge specifications: one row per piece of knowledge a solution's definition or implementations rest on, kept in ``knowledge.csv`` in a
specifications folder beside ``problems.csv`` and linked to any number of solutions.

Which knowledge bears on a pass depends on the situation, so a solution's prompt does not write all of it: by default the prompt is the
solution's stable part, and its knowledge items come back beside it as candidates for the caller's own context retrieval (each can
become a card in the caller's card store, ``cards``). With no retriever, ``ranked`` orders them by status, the strength of their
source and recency, contradicted ones labelled. Nothing is capped by a count: what fits is the caller's choice.

Columns: ``knowledge_id``, ``claim`` (one sentence), ``kind`` (assumption, best guess, evidence, theory, perspective, lesson), ``source``,
``solution_ids`` (``;``-separated), ``status`` (active, superseded, contradicted, expired), ``status_by`` (what superseded or contradicted
it), ``recorded`` and ``expiration`` (``YYYY-MM-DD``), and ``investigation_id`` (optional: the investigation specification, ``investigations.py``, that found it). A source is written as one of:

    result:<component>/<arm>@<date>        a row of the results log
    url:<address> grade <A-D>              public evidence, graded
    person:<who>, <date>: "<their words>"  a person's words
    mistake:<specification id>                    a mistake that taught it
    anything else                          a free source (weakest)

A solution whose ``knowledge`` cell is still free text has its sentences read as items too (source ``the solution's knowledge field``),
so nothing waits for ``esoi knowledge migrate``. Standard library only; no model call.
"""
from __future__ import annotations

import datetime
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry import days, intents
from esoi.structure.intent_registry.days import as_date
from esoi.structure.intent_registry.tables import SEP, ids, read_csv, write_csv
from esoi.understanding.solution_consideration import investigations
from esoi.understanding.find_applicable_solution import find_applicable
from esoi.understanding.spec_search.identifiers import tokens

FILE = "knowledge.csv"
COLUMNS = ["knowledge_id", "claim", "kind", "source", "perspective", "context", "solution_ids", "status", "status_by", "recorded", "expiration", "investigation_id"]
KINDS = ("assumption", "best guess", "evidence", "theory", "perspective", "feedback", "lesson")
#: Kinds that record an event on a specification or intent, so a reader finds it by its kind and not by a prefix of the claim: `away` (an owner is away), `review` and `reviewed` (a change waits to
#: be looked at, and the look is done), `override` (an owner's decision over a metric's choice or a finding), `archived` (a specification is retired, with the date and reason).
EVENT_KINDS = ("away", "review", "reviewed", "override", "archived")
LEGACY_PREFIX = {"AWAY ": "away", "REVIEWED ": "reviewed", "REVIEW ": "review"}   # claims written before the kinds existed: still read as the events they are


def archived_ids(config, items=None) -> dict:
    """``{specification id: "date: reason"}`` of the specifications retired by a knowledge item of kind ``archived`` (the claim is `ID: DATE: REASON`). Retiring writes this, not a column: a column on a
    specification file is a field of the template, which only its owner writes."""
    found = {}
    for item in all_items(config) if items is None else items:
        kind, body = event_of(item)
        if kind == "archived" and (item.get("status") or "active") == "active":
            ident, _, rest = body.partition(": ")
            found[ident.strip()] = rest.strip()
    return found


def event_of(item) -> tuple:
    """``(kind, body)`` of an item that records an event: its kind when it is an event kind, else the kind a legacy claim prefix implies (the body is the claim without the prefix and the stamp)."""
    claim = str(item.get("claim", ""))
    body = claim.rpartition(" @ ")[0] or claim
    kind = (item.get("kind") or "").strip().lower()
    if kind in EVENT_KINDS:
        return kind, body
    for prefix, legacy in LEGACY_PREFIX.items():
        if body.startswith(prefix):
            return legacy, body[len(prefix):]
    return kind, body


CHOICE = re.compile(r"owner (?P<what>override on|lifted the override on|differs on) (?P<sid>[^\s:]+):")


def replaced(held: Sequence[Mapping[str, str]]) -> Dict[str, str]:
    """``{knowledge id: the id of what replaced it}`` of the records of an owner's choice (``esoi override``) that hold no longer: each choice for a solution, and each lifting of one, replaces what was
    recorded for it before. A co-owner's other choice is replaced by their own next one. So a choice that was withdrawn or corrected never reads as current."""
    last: Dict[Tuple[str, str], str] = {}
    out: Dict[str, str] = {}
    for row in sorted(held, key=lambda r: str(r.get("claim", "")).rpartition(" @ ")[2]):
        kind, body = event_of(row)
        found = CHOICE.match(body) if kind == "override" else None
        ident = (row.get("knowledge_id") or "").strip()
        if not found or not ident or (row.get("status") or "active").strip().lower() != "active":
            continue
        differs = found["what"] == "differs on"
        key = (found["sid"], str(row.get("perspective", "")).strip().casefold() if differs else "")
        for old in [k for k in last if k == key or (not differs and found["what"].startswith("lifted") and k[0] == key[0])]:
            out[last.pop(old)] = ident
        last[key] = ident
    return out


def close_replaced(config) -> None:
    """Write in ``knowledge.csv`` which records of a choice hold no longer, and what replaced each, so that the file itself reads right."""
    supersede(config, replaced(rows(config)))


def supersede(config, later: Mapping[str, str]) -> None:
    """Mark items as replaced: ``later`` says for each id the id of what replaced it."""
    for folder in {r["folder"] for r in rows(config) if r.get("knowledge_id") in later} if later else ():
        held = [investigations.renamed(r) for r in read_csv(Path(folder) / FILE)]
        write_csv(Path(folder) / FILE, COLUMNS, [{**r, "status": "superseded", "status_by": later[r["knowledge_id"]]} if r.get("knowledge_id") in later else r for r in held])


STATUSES = ("active", "superseded", "contradicted", "expired")
SOURCE_WEIGHT = {"person": 4.0, "result": 3.5, "mistake": 3.0, "evidence": 2.0, "other": 1.0, "field": 0.5}
GRADE_WEIGHT = {"A": 3.0, "B": 2.5, "C": 2.0, "D": 1.0}
LINKS = re.compile(r"^\s*knowledge\.csv:\s*(.*)$", re.I)
ENTRY = re.compile(r"^\s*\[(?P<kind>[a-z ]+)\]\s*(?P<claim>.*?)\s*(?:\(source:\s*(?P<source>[^)]*)\))?\s*$", re.I)
FIELD_SOURCE = "the solution's knowledge field"
KEEP_SHARE = 0.5   # the reference retriever keeps items scoring at least this share of the best one


def today() -> datetime.date:
    return datetime.date.today()


def source_kind(source: str) -> Tuple[str, str]:
    """``(kind, grade)`` of a source: result, evidence (with its grade), person, mistake, field or other."""
    text = (source or "").strip()
    low = text.lower()
    if low.startswith("result:") or "results.csv" in low:
        return "result", ""
    if low.startswith("url:") or low.startswith("http"):
        found = re.search(r"\bgrade\s+([A-D])\b", text)
        return "evidence", found.group(1) if found else ""
    if low.startswith("person:"):
        return "person", ""
    if low.startswith("mistake:"):
        return "mistake", ""
    if low.startswith(FIELD_SOURCE):
        return "field", ""
    return "other", ""


def item_of(row: Mapping[str, str], on: datetime.date) -> Dict[str, Any]:
    """One knowledge row as the dict a consumer reads, its status made current (an active item past its expiration is expired)."""
    kind, grade = source_kind(row.get("source", ""))
    status = (row.get("status") or "active").strip().lower()
    expires = as_date(row.get("expiration", ""))
    if status == "active" and expires is not None and expires < on:
        status = "expired"
    recorded = as_date(row.get("recorded", ""))
    age = (on - recorded).days if recorded else 3650
    rank = SOURCE_WEIGHT.get(kind, 1.0) + (GRADE_WEIGHT.get(grade, 0.0) / 3 if kind == "evidence" else 0.0) + max(0.0, 1 - age / 365)
    return {"id": (row.get("knowledge_id") or "").strip(), "claim": " ".join((row.get("claim") or "").split()),
            "kind": (row.get("kind") or "").strip().lower(), "source": (row.get("source") or "").strip(), "perspective": " ".join((row.get("perspective") or "").split()),
            "context": " ".join((row.get("context") or "").split()), "source_kind": kind, "grade": grade,
            "solution_ids": ids(row.get("solution_ids", "")), "status": status, "status_by": (row.get("status_by") or "").strip(),
            "recorded": (row.get("recorded") or "").strip(), "expiration": (row.get("expiration") or "").strip(), "rank": round(rank, 3)}


def rows(config) -> List[Dict[str, str]]:
    """Every row of every ``knowledge.csv`` in the specification folders, each with the folder it is in (``folder``)."""
    out = []
    for _, folder in intents.folders(config):
        for row in read_csv(folder / FILE):
            out.append({**investigations.renamed(row), "folder": str(folder)})
    return out


def field_items(solution: Mapping[str, str]) -> List[Dict[str, str]]:
    """The items a free-text ``knowledge`` cell holds: one per ``[kind] claim (source: ...)`` line, else one per sentence."""
    text = (solution.get("knowledge") or "").strip()
    if not text or LINKS.match(text):
        return []
    sid = solution.get("solution_id", "")
    parts = [p for p in re.split(r"\n+", text) if p.strip()]
    if not any((m := ENTRY.match(p)) and m.group("kind").lower() in KINDS for p in parts):
        parts = [p for p in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text) if p.strip()]
        if len(parts) == 1 and "; " in parts[0]:   # one sentence listing several sources of knowledge: one item per entry
            parts = [p.strip().rstrip(".") + "." for p in parts[0].split("; ") if p.strip()]
    out = []
    for n, part in enumerate(parts, 1):
        found = ENTRY.match(part)
        kind = (found.group("kind").lower() if found and found.group("kind").lower() in KINDS else "best guess")
        claim = found.group("claim") if found and found.group("kind").lower() in KINDS else part
        source = (found.group("source") if found and found.group("source") else f"{FIELD_SOURCE} of {sid}")
        out.append({"knowledge_id": f"{sid}-field-{n}", "claim": claim.strip(), "kind": kind, "source": source, "solution_ids": sid,
                    "status": "active"})
    return out


def all_items(config, registry=None, on: Optional[datetime.date] = None) -> List[Dict[str, Any]]:
    """Every knowledge item of the repository: the rows of its knowledge tables and the items still held as free text."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = registry or registry_module.load(config)
    on = on or today()
    held = rows(config)
    later = replaced(held)
    found = [item_of({**r, "status": "superseded", "status_by": later[r["knowledge_id"]]} if r.get("knowledge_id") in later else r, on) for r in held]
    for solution in loaded.every_solution():
        found += [item_of(r, on) for r in field_items(solution)]
    return found


def items(network, sid: str) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """``(active, inactive)`` items linked to one solution, each list best first by ``rank``."""
    on = network.today or today()
    every = network.knowledge if getattr(network, "knowledge", None) is not None else all_items(network.config, network.registry, on)
    mine = [i for i in every if sid in i["solution_ids"]]
    active = sorted((i for i in mine if i["status"] == "active"), key=lambda i: (-i["rank"], i["id"]))
    inactive = sorted((i for i in mine if i["status"] != "active"), key=lambda i: (-i["rank"], i["id"]))
    return active, inactive


def line(item: Mapping[str, Any]) -> str:
    """One item as a prompt line; an item that is not active says so and what replaced it."""
    label = "" if item["status"] == "active" else f" [{item['status'].upper()}" + (f" by {item['status_by']}" if item["status_by"] else "") + "]"
    grade = f", grade {item['grade']}" if item["grade"] else ""
    where = "".join(f" {name}: {item[key]}" for key, name in (("perspective", "Perspective"), ("context", "Context")) if item.get(key))
    return f"{item['id']} ({item['kind']}; {item['source_kind']}{grade}){label}: {item['claim']} Source: {item['source']}{where}"


def select(found: Sequence[Mapping[str, Any]], task: str, finder: Any = None) -> List[Mapping[str, Any]]:
    """The items the adopted finder puts first for the task (its purpose), best first, keeping those whose likelihood is near the best's. With no finder
    adopted (``find_applicable_solution.find_applicable``) this raises ``FinderNotAdopted``. A consumer with its own retriever (cards, vectors) uses that
    instead."""
    if not task.strip() or not found:
        return []
    entries = [{"id": item["id"], "kind": "knowledge", "title": item["claim"][:100], "summary": item["claim"], "refs": list(item["solution_ids"]),
                "intent": ""} for item in found]
    ranked = find_applicable.scored(entries, task, len(entries), finder)
    if not ranked:
        return []
    by_id = {item["id"]: item for item in found}
    best = max(score * (1 + by_id[i]["rank"] / 10) for i, score in ranked)
    return [by_id[i] for i, score in sorted(ranked, key=lambda p: (-p[1] * (1 + by_id[p[0]]["rank"] / 10), p[0]))
            if best > 0 and score * (1 + by_id[i]["rank"] / 10) >= KEEP_SHARE * best]


def folder_of(config, sid: str) -> Path:
    """The specifications folder whose ``solutions.csv`` holds ``sid``, or the folder of the intent that is ``sid`` (existing material attached to an intent); the structure folder when none does."""
    for found in intents.discover(config):
        if found.intent_id == sid:
            return found.folder
    for _, folder in intents.folders(config):
        if any(r.get("solution_id") == sid for r in read_csv(folder / "solutions.csv")):
            return folder
    return config.structure


def add(config, item: Mapping[str, Any]) -> Tuple[str, bool]:
    """Write one knowledge item, ensure-one: an item with the same ``knowledge_id``, else the same claim, perspective and solutions, is kept as it is (the same claim from a distinct perspective, or in another
    context, is a separate item). Returns ``(knowledge_id, created)``. The item goes to the specifications folder of its first solution."""
    return add_all(config, [item])[0]


def one_line(value: Any) -> str:
    return " ".join(str(value or "").split())


def add_all(config, new: Sequence[Mapping[str, Any]]) -> List[Tuple[str, bool]]:
    """``add`` for many items at once: all are checked before any is written, and each file is written once."""
    from esoi.structure.intent_registry import registry as registry_module
    known = {r.get("solution_id") for r in registry_module.load(config).every_solution()} | {i.intent_id for i in intents.discover(config)}
    checked = []
    for item in new:
        solutions = list(item.get("solution_ids") or []) if not isinstance(item.get("solution_ids"), str) else ids(item["solution_ids"])
        if not solutions or not (item.get("claim") or "").strip() or not (item.get("source") or "").strip():
            raise ValueError("a knowledge item needs a claim, a source and at least one solution id")
        if unknown := [sid for sid in solutions if sid not in known]:
            raise ValueError(f"no solution or intent {', '.join(map(repr, unknown))}: a knowledge item belongs to solutions or intents that exist (esoi specs where ID finds one)")
        kind = (item.get("kind") or "best guess").strip().lower()
        if kind not in KINDS + EVENT_KINDS:
            raise ValueError(f"kind must be one of {', '.join(KINDS + EVENT_KINDS)}, not {kind!r}")
        days.check_days(item)
        checked.append((item, solutions, kind))
    files: Dict[Path, List[Dict[str, str]]] = {}
    seen: Dict[Path, Dict[Any, List[Dict[str, str]]]] = {}   # the rows of each file by what makes two the same
    folders: Dict[str, Path] = {}
    numbers: Dict[Path, Dict[str, int]] = {}
    taken: Dict[Path, set] = {}
    out: List[Tuple[str, bool]] = []
    written = set()
    key_of = lambda claim, solutions, perspective: (one_line(claim), frozenset(solutions), one_line(perspective).lower())
    for item, solutions, kind in checked:
        if solutions[0] not in folders:
            folders[solutions[0]] = folder_of(config, solutions[0])
        folder = folders[solutions[0]]
        if folder not in files:
            files[folder] = [investigations.renamed(r) for r in read_csv(folder / FILE)]
            seen[folder], numbers[folder], taken[folder] = {}, {}, {r.get("knowledge_id", "") for r in files[folder]}
            for row in files[folder]:
                seen[folder].setdefault(key_of(row.get("claim"), ids(row.get("solution_ids", "")), row.get("perspective")), []).append(row)
        key, context, given = key_of(item["claim"], solutions, item.get("perspective")), one_line(item.get("context")), item.get("knowledge_id")
        same = next((r for r in files[folder] if r.get("knowledge_id") == given), None) if given else None
        same = same or next((r for r in seen[folder].get(key, []) if (r.get("status") or "active").strip().lower() == "active" and (not context or not one_line(r.get("context")) or one_line(r.get("context")) == context)), None)      # what was replaced once can be said again
        if same is not None:
            out.append((same.get("knowledge_id", ""), False))
            continue
        new_id = given or next_id(solutions[0], numbers[folder], taken[folder])
        row = {"knowledge_id": new_id, "claim": one_line(item["claim"]), "kind": kind, "source": str(item["source"]).strip(), "perspective": one_line(item.get("perspective")),
               "context": context, "solution_ids": SEP.join(solutions), "status": (item.get("status") or "active"), "status_by": item.get("status_by", ""),
               "recorded": item.get("recorded") or today().isoformat(), "expiration": item.get("expiration", ""), "investigation_id": item.get("investigation_id", "")}
        files[folder].append(row)
        seen[folder].setdefault(key, []).append(row)
        taken[folder].add(new_id)
        written.add(folder)
        out.append((new_id, True))
    for folder in written:
        write_csv(folder / FILE, COLUMNS, files[folder])
    return out


def next_id(sid: str, numbers: Dict[str, int], taken: set) -> str:
    """The first free ``k-SOLUTION-N``, counting on from the last one given out in ``numbers``."""
    number = numbers.get(sid) or sum(1 for t in taken if t.startswith(f"k-{sid}-")) + 1
    while f"k-{sid}-{number}" in taken:
        number += 1
    numbers[sid] = number
    return f"k-{sid}-{number}"


def link(config, sid: str, knowledge_id: str) -> str:
    """List an item in its solution's ``knowledge`` field, which is what the solution's page shows; returns what to say when it can't be listed there, else an empty string."""
    from esoi.structure.intent_registry.rowedit import edit_row
    from esoi.understanding.readable_specs import spec_knowledge
    folder = folder_of(config, sid)
    row = next((r for r in read_csv(folder / "solutions.csv") if r.get("solution_id") == sid), None)
    if row is None:
        return ""   # an intent: its items are read by `esoi next` and `esoi knowledge list`
    cell = (row.get("knowledge") or "").strip()
    listed = spec_knowledge.linked_ids(cell)
    if cell and listed is None:
        return f"the page shows only the text already written in the knowledge field of {sid}; `esoi knowledge migrate --apply` turns that text into items too, and then the page lists them all"
    if knowledge_id not in (listed or []):
        edit_row(folder, "solutions.csv", "solution_id", sid, {"knowledge": ("knowledge.csv: " if not cell or LINKS.match(cell) else "") + SEP.join((listed or []) + [knowledge_id])})
    return ""


def unlink(config, sid: str, gone: Iterable[str]) -> None:
    """Take items that hold no longer out of their solution's ``knowledge`` field, so that its page shows only what does."""
    from esoi.structure.intent_registry.rowedit import edit_row
    from esoi.understanding.readable_specs import spec_knowledge
    folder, gone = folder_of(config, sid), set(gone)
    cell = next((r.get("knowledge") or "" for r in read_csv(folder / "solutions.csv") if r.get("solution_id") == sid), "")
    if gone & set(listed := spec_knowledge.linked_ids(cell) or []):
        left = [i for i in listed if i not in gone]
        edit_row(folder, "solutions.csv", "solution_id", sid, {"knowledge": "knowledge.csv: " + SEP.join(left) if left else ""})


def a_published_work(source: str) -> bool:
    """Whether a source reads like a work somebody can look up, a name and a year ("Rogers, Diffusion of Innovations, 1962"), and not like something that was told."""
    return bool(re.search(r"\b(1[5-9]|20)\d\d\b", source) and re.search(r"\b[A-Z][a-z]{2,}", source) and not re.search(r"\b(told|said|says|heard|rumou?rs?|person|spoke|conversation|phone|call)\b", source, re.I))


def unchecked_evidence(kind: str, source: str) -> str:
    """The remark on a claim called evidence whose source nobody could look up, or an empty string. ESOI never judges whether a claim is true."""
    if (kind or "").strip().lower() != "evidence" or source_kind(source)[0] in ("result", "evidence", "mistake") or re.search(r"\b(doi:|10\.\d{4,}/|file:|isbn)", source, re.I) or a_published_work(source):
        return ""
    return (f"this is called evidence, but nobody can look up {source.strip()!r}: name where it can be checked (`--source \"url:https://... grade B\"`, `result:COMPONENT/ARM@DATE`, `file:NAME`), or call it a guess "
            "(`--kind \"best guess\"`). ESOI does not check whether a claim is true")


def migrate(config, apply: bool = False) -> List[str]:
    """Move every free-text ``knowledge`` cell into knowledge rows and leave the cell as the list of their ids. A dry run without ``apply``."""
    from esoi.structure.intent_registry.tables import read_header
    report: List[str] = []
    for _, folder in intents.folders(config):
        path = folder / "solutions.csv"
        solutions = read_csv(path)
        changed = False
        for solution in solutions:
            found = field_items(solution)
            if not found:
                continue
            made = []
            for item in found:
                item = {k: v for k, v in item.items() if k != "knowledge_id"}
                if item["source"].startswith(FIELD_SOURCE):
                    item["source"] = f"{FIELD_SOURCE} of {solution['solution_id']}, migrated {today().isoformat()}"
                made.append(add(config, item)[0] if apply else "new")
            report.append(f"{solution['solution_id']}: {amount(len(found), 'item')} -> {', '.join(made)}")
            if apply:
                linked = [r["knowledge_id"] for r in read_csv(folder / FILE) if solution["solution_id"] in ids(r.get("solution_ids", "")) and (r.get("status") or "active") == "active"
                          and (r.get("kind") or "").lower() in KINDS and r.get("knowledge_id")]   # items added while the field still held text
                solution["knowledge"] = "knowledge.csv: " + SEP.join(dict.fromkeys(made + linked))
                changed = True
        if changed:
            write_csv(path, read_header(path), solutions)
    return report


def stable_card(network, sid: str, text: str) -> Dict[str, Any]:
    """The solution's stable part as one managed card: its writer owns the digest, while learned notes may accrue onto it."""
    row = network.solutions[sid]
    return {"id": f"solution-{sid}", "kind": "solution", "title": row.get("name") or sid, "summary": row.get("purpose", ""),
            "content": text, "keywords": sorted(set(tokens(f"{sid} {row.get('name', '')} {row.get('purpose', '')}")))[:20],
            "tags": [f"solution:{sid}"], "managed_by": "esoi", "managed_fields": ["title", "summary", "content", "keywords"]}


def item_card(item: Mapping[str, Any]) -> Dict[str, Any]:
    """One knowledge item as a card for the consumer's card store: kind and source are card fields; an inactive item is for quarantine."""
    return {"id": f"knowledge-{item['id']}", "kind": "knowledge", "knowledge_kind": item["kind"], "title": item["claim"][:100],
            "summary": item["claim"], "source": item["source"], "source_kind": item["source_kind"], "grade": item["grade"],
            "status": item["status"], "status_by": item["status_by"], "expiration": item["expiration"], "rank": item["rank"],
            "keywords": sorted(set(tokens(item["claim"])))[:20], "tags": [f"solution:{s}" for s in item["solution_ids"]],
            "managed_by": "esoi", "managed_fields": ["title", "summary", "source", "status", "knowledge_kind"]}


def problems(config, registry, history, on: Optional[datetime.date] = None) -> List[Tuple[str, str]]:
    """``(key, problem)`` for rule S61: a row without a source, an unknown kind, status or solution, an active item past its expiration,
    and an active item sourced on a result that a newer result of the same arm departs from."""
    on = on or today()
    known = {r.get("solution_id", "") for r in registry.every_solution()} | {i.intent_id for i in intents.discover(config) if i.intent_id}   # an item may be attached to an intent (existing material, a placement, a review)
    out: List[Tuple[str, str]] = []
    for row in rows(config):
        key = (row.get("knowledge_id") or "").strip() or "(no id)"
        item = item_of(row, on)
        if not item["source"]:
            out.append((key, "has no source; name a result, a graded address, a person's words with the date, or a mistake"))
        if item["kind"] == "feedback" and item["source"] and not item["source"].lower().startswith("person:"):
            out.append((key, "is feedback and doesn't say who gave it; write its source as `person:<who>, <date>`"))
        if item["kind"] not in KINDS + EVENT_KINDS:
            out.append((key, f"kind {item['kind']!r} is not one of {', '.join(KINDS + EVENT_KINDS)}"))
        if (row.get("status") or "active").strip().lower() not in STATUSES:
            out.append((key, f"status {row.get('status')!r} is not one of {', '.join(STATUSES)}"))
        if wrong := days.wrong_day(row):
            out.append((key, wrong))
        unknown = [s for s in item["solution_ids"] if s not in known]
        if not item["solution_ids"] or unknown:
            out.append((key, f"names no known solution or intent ({', '.join(unknown) or 'none'})"))
        if item["status"] == "expired" and (row.get("status") or "active").strip().lower() == "active":
            out.append((key, f"expired on {item['expiration']}; renew it with a new source or set its status to expired"))
        if item["status"] == "active" and (newer := newer_result(item["source"], history)):
            out.append((key, f"a newer result may contradict it ({newer}); re-confirm it, or set its status to superseded or contradicted"))
    return out


RESULT_SOURCE = re.compile(r"result:\s*(\w+)/(\w[\w@=.,-]*)@(\d{4}-\d{2}-\d{2})")


def newer_result(source: str, history: Mapping[str, Mapping[str, List[Mapping[str, str]]]]) -> str:
    """A newer row of the arm a ``result:`` source cites whose pass rate differs from the cited row's by a tenth or more, described."""
    found = RESULT_SOURCE.search(source or "")
    if not found:
        return ""
    component, arm, date = found.groups()
    rows_of = [r for r in history.get(component, {}).get(arm, []) if not r.get("not_known")]

    def rate(row) -> float:
        try:
            return int(row.get("passed") or 0) / max(int(row.get("cases") or 1), 1)
        except ValueError:
            return 0.0
    cited = [r for r in rows_of if (r.get("date") or "") == date]
    newer = [r for r in rows_of if (r.get("date") or "") > date]
    if not cited or not newer:
        return ""
    last = newer[-1]
    if abs(rate(last) - rate(cited[-1])) < 0.1:
        return ""
    return f"{component}/{arm} passed {last.get('passed')} of {last.get('cases')} on {last.get('date')}, against {cited[-1].get('passed')} of {cited[-1].get('cases')} cited"
