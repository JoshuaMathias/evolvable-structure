"""The specification index: a small, deterministic, non-AI map of a repository's intent specifications, so a person or a system
can find the few specifications that matter for a new use case or input without reading them all.

It is built from the specifications and holds no copy of them that a person edits. Every specification becomes one entry with a
stable id (the specification's own id), a tier-0 line (kind, id, name), a tier-1 summary (what it says in a sentence or two),
weighted terms for lexical matching, and its links to other specifications in both directions. Reading goes by tiers
(progressive disclosure): tier 0 to scan, tier 1 to decide, tier 2 (the full specification row) only for what was chosen.

``find`` ranks entries lexically (field-weighted TF-IDF over the index's own document frequencies) and can pull in the
linked specifications of each hit (a problem's solutions, a solution's metrics). That is candidate narrowing and nothing more:
embeddings, vector stores and model calls are deliberately not here. A system that wants them (an agent runner is
one) takes the index's entries as its candidate set, adds its own semantic search and a model for the final choice.
The index is JSON-serializable (``build`` returns plain dicts) so that system can read it with no dependency on this
package; ``digest`` per entry and for the whole index says when a cached copy of it is stale. Standard library only.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import one_liner
from esoi.structure.intent_registry import intents, registry as registry_module
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import SEP
from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry import milestones

VERSION = 1
KINDS = {"intent": "intent", "problem": "problem_id", "ideal": "ideal_id", "solution": "solution_id",
         "implementation": "implementation_id", "metric": "metric_id"}
# Columns that carry the words a person would use for the specification, by weight. The first non-empty one is the title.
TITLE = {"intent": ["name"], "problem": ["name", "description"], "ideal": ["name", "principle"], "solution": ["name"],
         "implementation": ["name"], "metric": ["name"]}
# The summary leads with the type's one-liner (one_liner.fields, from the template), then the fields that back it up.
SUMMARY = {kind: list(dict.fromkeys(([one_liner.field_of(kind)] if one_liner.field_of(kind) else []) + rest)) for kind, rest in
           {"intent": [], "problem": ["significance"], "ideal": ["state_description"], "solution": ["purpose", "milestones"],
            "implementation": ["description"], "metric": []}.items()}
BODY = {"intent": ["opportunities"], "problem": ["who_has_it", "impediment", "constraints", "workarounds"], "ideal": ["hints_of_measurement"],
        "solution": ["description", "out_of_scope", "knowledge", "usage_notes", "inputs", "outputs"], "implementation": ["advantages"],
        "metric": ["record"]}
WEIGHTS = {"id": 3.0, "title": 3.0, "summary": 2.0, "body": 1.0}
STOP = frozenset("a an and are as at be by for from has have in is it its of on or that the their this to was were which "
                 "with without not no but can may use used uses when what who why how into than then them they there so "
                 "such each every any all one more most only also other another own same too very if over under up out "
                 "about after before between both do does done get gets via per".split())
TOKEN = re.compile(r"[a-z0-9]+")
MAX_TERMS = 60
SUMMARY_CHARS = 280
LINK_COLUMN = re.compile(r"_ids?$")
# When reading outward from a specification, what matters most first: a problem leads to the solutions that address it and the
# ideals it opposes, a solution to its metrics and implementations. Lower rank is shown first within one step.
KIND_RANK = {"problem": 0, "solution": 1, "ideal": 2, "metric": 3, "implementation": 4, "intent": 5}


def tokens(text: str) -> List[str]:
    """Lowercase words of at least three letters (or a digit) that are not stop words, with a light plural fold."""
    out = []
    for word in TOKEN.findall((text or "").lower()):
        if word in STOP or (len(word) < 3 and not word.isdigit()):
            continue
        out.append(fold_plural(word))
    return out


def fold_plural(word: str) -> str:
    """The singular of a plural word: ``ies`` becomes ``y`` and a lone trailing ``s`` is dropped."""
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def squash(text: str) -> str:
    return " ".join((text or "").split())


def first_text(row: Dict[str, str], columns: List[str]) -> str:
    return next((squash(row[c]) for c in columns if squash(row.get(c, ""))), "")


def clip(text: str, chars: int) -> str:
    if len(text) <= chars:
        return text
    cut = text[:chars].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "..."


def weighted_terms(entry_id: str, title: str, summary: str, body: str) -> Dict[str, float]:
    """The entry's terms with the heaviest field each appeared in, the strongest ``MAX_TERMS`` kept."""
    found: Dict[str, float] = {}
    for field, text in (("id", entry_id.replace("-", " ").replace(":", " ").replace("_", " ")), ("title", title),
                        ("summary", summary), ("body", body)):
        for term in tokens(text):
            found[term] = max(found.get(term, 0.0), WEIGHTS[field])
    kept = sorted(found.items(), key=lambda kv: (-kv[1], kv[0]))[:MAX_TERMS]
    return dict(sorted(kept))


def digest_of(row: Dict[str, str]) -> str:
    return hashlib.sha256(json.dumps(row, sort_keys=True).encode("utf-8")).hexdigest()[:12]


def raw_entries(config: Config) -> List[Dict[str, Any]]:
    """One entry per specification of every intent, in tree order, each with its source row."""
    loaded = registry_module.load(config)
    return raw_entries_from([dict(i.row, intent_id=i.intent_id) for i in intents.discover(config)], {
        "problem": loaded.problems, "ideal": loaded.ideals, "implementation": loaded.implementations,
        "metric": loaded.metrics, "solution": loaded.every_solution()})


def raw_entries_from(intent_rows: List[Dict[str, str]], rows_by_kind: Dict[str, List[Dict[str, str]]]) -> List[Dict[str, Any]]:
    """One entry per specification of rows supplied by any source: intent rows (each with ``intent_id``) and the specification rows by kind."""
    entries: List[Dict[str, Any]] = []
    for row in intent_rows:
        row = dict(row)
        entries.append({"id": row.get("intent_id", ""), "kind": "intent", "intent": row.get("intent_id", ""), "source": row})
    from esoi.structure.intent_registry.measuring import measuring_set
    carried = measuring_set(rows_by_kind.get("metric", []))   # a measuring solution is its metric's words: the metric is the entry, not a second solution that competes with the measured one
    for kind, rows in rows_by_kind.items():
        for row in rows:
            if kind == "solution" and row.get("solution_id", "") in carried:
                continue
            if kind == "solution" and (row.get("milestones") or "").strip():
                row = dict(row, milestones=milestones.plain_text(row))   # a structured cell is searched by the owner's sentences, not its keys
            if row.get(KINDS[kind], "").strip():
                entries.append({"id": row[KINDS[kind]].strip(), "kind": kind, "intent": row.get("intent_id", ""), "source": row})
    return entries


def named_targets(entry: Dict[str, Any], known: set) -> List[str]:
    """The known specifications, other than itself, that one specification names in its link cells, in order and without repeats."""
    found: List[str] = []
    for column, cell in entry["source"].items():
        if not LINK_COLUMN.search(column) or column in (KINDS.get(entry["kind"]), "intent_id"):
            continue
        for target in (part.strip() for part in cell.split(SEP)):
            if target in known and target != entry["id"] and target not in found:
                found.append(target)
    return found


def links_between(entries: List[Dict[str, Any]]) -> Tuple[Dict[str, List[str]], Dict[str, List[str]]]:
    """The specifications each specification names in its `*_id` and `*_ids` cells, and for each specification the specifications that name it."""
    known = {e["id"] for e in entries}
    forward: Dict[str, List[str]] = {e["id"]: named_targets(e, known) for e in entries}
    back: Dict[str, List[str]] = {i: [] for i in known}
    for source, targets in forward.items():
        for target in targets:
            back[target].append(source)
    return forward, back


def entries_of(config: Config) -> List[Dict[str, Any]]:
    """One entry per specification of every intent, in tree order. Links are the cells of ``*_id`` and ``*_ids`` columns that
    name another specification, and each link is also recorded on the specification it points to."""
    return linked_entries(raw_entries(config))


def linked_entries(entries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Raw entries with their titles, summaries, terms, links both ways and digests."""
    forward, back = links_between(entries)
    out = []
    for e in entries:
        row = e.pop("source")
        title = clip(first_text(row, TITLE[e["kind"]]), 100)
        summary = clip(first_text(row, SUMMARY[e["kind"]]), SUMMARY_CHARS)
        body = " ".join(squash(row.get(c, "")) for c in BODY[e["kind"]])
        refs = forward[e["id"]] + [i for i in back[e["id"]] if i not in forward[e["id"]]]
        out.append({**e, "title": title, "summary": summary, "refs": refs, "terms": weighted_terms(e["id"], title, summary, body),
                    "digest": digest_of(row)})
    return out


def build(config: Config) -> Dict[str, Any]:
    """The whole index: ``version``, ``digest``, entry count ``n``, ``df`` (how many entries hold each term) and ``entries``."""
    return index_of(entries_of(config))


def build_from_rows(tables: Dict[str, List[Dict[str, str]]]) -> Dict[str, Any]:
    """The same index from rows any source supplies (a database, an API): ``tables`` maps ``intents``, ``problems``, ``ideals``,
    ``solutions``, ``implementations`` and ``metrics`` to lists of row dicts with the specification template's columns."""
    kinds = {"problem": "problems", "ideal": "ideals", "implementation": "implementations", "metric": "metrics", "solution": "solutions"}
    return index_of(linked_entries(raw_entries_from([dict(r) for r in tables.get("intents", [])],
                                                    {kind: [dict(r) for r in tables.get(name, [])] for kind, name in kinds.items()})))


def index_of(entries: List[Dict[str, Any]]) -> Dict[str, Any]:
    df = Counter(term for e in entries for term in e["terms"])
    whole = hashlib.sha256("".join(e["id"] + e["digest"] for e in entries).encode("utf-8")).hexdigest()[:12]
    return {"version": VERSION, "digest": whole, "n": len(entries), "df": dict(sorted(df.items())), "entries": entries}


def line(entry: Dict[str, Any]) -> str:
    """Tier 0: one line a reader or a model can scan."""
    return f"{entry['kind']} {entry['id']}: {entry['title']}"


def find_specs(index: Dict[str, Any], text: str, k: int = 8, expand: int = 0) -> List[Dict[str, Any]]:
    """The ``k`` entries of ``index`` that best match the words of a new use case or input, best first, each as
    ``{id, kind, score, matched, via}`` (``via`` is the hit a linked entry came in through, empty for a direct match).
    ``expand`` adds up to that many linked entries per hit after the direct matches. No model is called. This is the field-weighted
    ranking Word ranking has selected (``weighted_tfidf`` today); ``term_overlap`` is the baseline arm kept beside it so the metric can show
    what the weighting buys."""
    return rank_by_words(index, text, k, expand)


@solution("word-ranking", kind="event", example={"index": {"n": 0, "df": {}, "entries": []}, "text": "which solution ranks implementations"})
def rank_by_words(index: Dict[str, Any], text: str, k: int = 8, expand: int = 0) -> List[Dict[str, Any]]:
    """The entries of ``index`` that share words with ``text``, best first, each as ``{id, kind, score, matched, via}``. The implementation
    that Word ranking has selected answers; ``index`` needs ``n``, ``df`` and ``entries`` (each with ``id``, ``kind``, ``terms``, and ``refs``
    when ``expand`` is above zero)."""


def ranked(index: Dict[str, Any], text: str, idf_of) -> List[Dict[str, Any]]:
    query = Counter(tokens(text))
    scored = []
    for entry in index["entries"]:
        matched = sorted(t for t in query if t in entry["terms"])
        if not matched:
            continue
        score = sum(entry["terms"][t] * idf_of(t) for t in matched)
        scored.append({"id": entry["id"], "kind": entry["kind"], "score": round(score, 3), "matched": matched, "via": ""})
    return sorted(scored, key=lambda h: (-h["score"], h["id"]))


def with_links(index: Dict[str, Any], hits: List[Dict[str, Any]], k: int, expand: int) -> List[Dict[str, Any]]:
    by_id = {e["id"]: e for e in index["entries"]}
    out = hits[:k]
    if expand > 0:
        seen = {h["id"] for h in out}
        for hit in list(out):
            added = 0
            for ref in by_id[hit["id"]]["refs"]:
                if ref not in seen and added < expand:
                    seen.add(ref)
                    added += 1
                    out.append({"id": ref, "kind": by_id[ref]["kind"], "score": 0.0, "matched": [], "via": hit["id"]})
    return out


@implementation("word-ranking", "weighted-tfidf")
def weighted_tfidf(index: Dict[str, Any], text: str, k: int = 8, expand: int = 0) -> List[Dict[str, Any]]:
    """Field-weighted TF-IDF over the index's own document frequencies: a rare term is worth more than a common one, and
    a word in a specification's id or name is worth more than one in its body."""
    n, df = index["n"], index["df"]
    return with_links(index, ranked(index, text, lambda t: math.log((n + 1) / (df.get(t, 0) + 1)) + 1.0), k, expand)


@implementation("word-ranking", "term-overlap")
def term_overlap(index: Dict[str, Any], text: str, k: int = 8, expand: int = 0) -> List[Dict[str, Any]]:
    """The baseline: count shared terms, every term and field worth the same. Kept so the metric can show what the
    weighting buys."""
    flat = {**index, "entries": [{**e, "terms": {t: 1.0 for t in e["terms"]}} for e in index["entries"]]}
    return with_links(index, ranked(flat, text, lambda t: 1.0), k, expand)


def related(index: Dict[str, Any], entry_id: str, depth: int = 1, limit: int = 30) -> List[Dict[str, Any]]:
    """The specifications connected to ``entry_id``, nearest first (breadth first over the links, both directions), each as
    ``{id, kind, depth, via}``. Within one step the order is ``KIND_RANK``. ``depth`` 1 is the direct links, 2 their links.
    Raises KeyError for an id the index does not hold. No model, no specification read."""
    by_id = {e["id"]: e for e in index["entries"]}
    if entry_id not in by_id:
        raise KeyError(entry_id)
    seen, out, frontier = {entry_id}, [], [entry_id]
    for step in range(1, max(depth, 0) + 1):
        found = []
        for source in frontier:
            for ref in by_id[source]["refs"]:
                if ref in by_id and ref not in seen:
                    seen.add(ref)
                    found.append({"id": ref, "kind": by_id[ref]["kind"], "depth": step, "via": source})
        found.sort(key=lambda h: (KIND_RANK.get(h["kind"], 9), h["id"]))
        out += found
        frontier = [h["id"] for h in found]
    return out[:limit]


def of_intent(index: Dict[str, Any], intent_id: str = "") -> List[Dict[str, Any]]:
    """Every specification of one intent (the intent's own id; empty means all), problems first, as index entries. It is the list
    to scan when a request is known to belong to an intent but not to a specification."""
    return sorted((e for e in index["entries"] if not intent_id or e["intent"] == intent_id or e["id"] == intent_id),
                  key=lambda e: (KIND_RANK.get(e["kind"], 9), e["id"]))


def stamp_of(config: Config) -> str:
    """Cheap fingerprint of the specification files (names, sizes, modification times): it changes when a specification is edited, without
    reading or parsing them."""
    parts = []
    from esoi.structure.intent_registry import intents
    paths = [p for p in sorted(config.structure.rglob("*.csv")) if config.tracker_folder not in p.relative_to(config.structure).parts]
    paths += [folder / name for folder in intents.beside_folders(config) for name in (intents.INTENT_FILE, *intents.SPEC_FILES)
              if (folder / name).is_file()]
    for path in paths:
        info = path.stat()
        parts.append(f"{path.relative_to(config.root)}:{info.st_size}:{info.st_mtime_ns}")
    return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:16]


def cached(config: Config, path: Path) -> Dict[str, Any]:
    """The index, from the JSON file at ``path`` when the specification files have not changed since it was written, else rebuilt
    and written. A reader that calls this on every task pays the build once per edit, not once per call."""
    path = Path(path)
    stamp = stamp_of(config)
    try:
        held = json.loads(path.read_text(encoding="utf-8"))
        if held.get("stamp") == stamp and held.get("index", {}).get("version") == VERSION:
            return held["index"]
    except (OSError, ValueError, AttributeError):
        pass
    index = build(config)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"stamp": stamp, "index": index}, sort_keys=True), encoding="utf-8")
    return index


def get(index: Dict[str, Any], entry_id: str) -> Optional[Dict[str, Any]]:
    return next((e for e in index["entries"] if e["id"] == entry_id), None)


def show(config: Config, index: Dict[str, Any], entry_id: str, tier: int = 1) -> str:
    """Progressive disclosure of one entry. Tier 0 is its one line, tier 1 adds the summary and the linked ids, tier 2 is
    the full specification row read from the specifications (never from the index, which holds no copy of them)."""
    entry = get(index, entry_id)
    if entry is None:
        raise KeyError(entry_id)
    lines = [line(entry)]
    if tier >= 1:
        lines += [entry["summary"], "links: " + (", ".join(entry["refs"]) or "none")]
    if tier >= 2:
        row = full_row(config, entry)
        lines += [f"{key}: {squash(value)}" for key, value in row.items() if squash(value)]
    return "\n".join(lines)


def full_row(config: Config, entry: Dict[str, Any]) -> Dict[str, str]:
    loaded = registry_module.load(config)
    if entry["kind"] == "intent":
        found = [i.row for i in intents.discover(config) if i.intent_id == entry["id"]]
        return found[0] if found else {}
    rows = {"problem": loaded.problems, "ideal": loaded.ideals, "implementation": loaded.implementations,
            "metric": loaded.metrics, "solution": loaded.every_solution()}[entry["kind"]]
    return next((r for r in rows if r.get(KINDS[entry["kind"]], "").strip() == entry["id"]), {})


def render_scan(index: Dict[str, Any], hits: List[Dict[str, Any]]) -> str:
    """The tier-0 lines of a result, one per hit, for a person or a prompt."""
    by_id = {e["id"]: e for e in index["entries"]}
    return "\n".join(line(by_id[h["id"]]) + (f"  (via {h['via']})" if h["via"] else "") for h in hits)
