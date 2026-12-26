"""A solution's knowledge as a short list for people, on the specifications page, edited there and written back to ``knowledge.csv``.

The data model is one row of ``knowledge.csv`` per item (claim, kind, source, status ...) linked to its solutions; a solution's ``knowledge`` cell lists
the ids (``knowledge.csv: k-a;k-b``). A person reads and edits a list, so the page shows each item as one bullet, the claim first and a compact tail
for its kind and source (and, when the row has one, its perspective and context, the optional columns that say from whose perspective, and in what context, the knowledge holds)::

    - Whether to keep exploring or act on the best known alternative is a trade-off with a mathematical treatment. *(theory; Multi-armed bandits, Robbins 1952)* <!-- k-example-1 -->
    - A claim that holds only for one group. *(lesson; person:Joshua, 2026-12-15)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-example-2 -->

The hidden id at the end says which row the bullet is. Editing the claim, the kind or the source of a bullet changes that row; a bullet without an id is a new
item (it gets ``k-<solution>-<n>``, its row, and a place in the solution's cell); a bullet taken away is unlinked from the solution (the row stays for
other solutions and for history). A ``knowledge`` cell that is still free text is shown as it is. Standard library only.
"""
from __future__ import annotations

import datetime
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.rowedit import add_row, edit_row
from esoi.structure.intent_registry.tables import SEP, ids, read_csv, read_header

FILE = "knowledge.csv"
COLUMNS = ["knowledge_id", "claim", "kind", "source", "perspective", "context", "solution_ids", "status", "status_by", "recorded", "expiration", "investigation_id"]
LINKS = re.compile(r"^\s*knowledge\.csv:\s*(.*)$", re.I)
KNOWLEDGE_ID = re.compile(r"^k-[\w.-]+$")
TAIL = re.compile(r"^(?P<claim>.*?)\s*\*\((?P<kind>[^;)]*?)\s*(?:;\s*(?P<source>.*?))?\)\*\s*(?:\[perspective:\s*(?P<perspective>[^\]]*)\]\s*)?(?:\[context:\s*(?P<context>[^\]]*)\]\s*)?(?:<!--\s*(?P<id>[\w.:-]+)\s*-->)?\s*$")
Items = List[Dict[str, str]]
UNCHECKED = ", not checked"      # beside a claim called evidence whose source nobody could look up, so that the doubt stays with the claim


def load(config) -> Dict[str, Dict[str, str]]:
    """Every knowledge row of the tree by id, each with the folder it is in (``folder``)."""
    out: Dict[str, Dict[str, str]] = {}
    for _, folder in intents.folders(config):
        for row in read_csv(folder / FILE):
            if row.get("knowledge_id", "").strip():
                out[row["knowledge_id"].strip()] = {**row, "folder": str(folder)}
    return out


def linked_ids(cell: str) -> Optional[List[str]]:
    """The ids a ``knowledge`` cell lists, or None when the cell is empty or free text (shown as written)."""
    text = (cell or "").strip()
    found = LINKS.match(text)
    entries = ids(found.group(1) if found else text)
    return entries if entries and all(KNOWLEDGE_ID.match(e) for e in entries) else None


def items_of(cell: str, rows: Dict[str, Dict[str, str]]) -> Optional[Items]:
    """The items a cell lists, in its order (an id with no row is shown by its id alone), or None for free text."""
    found = linked_ids(cell)
    if found is None:
        return None
    return [{"id": i, "claim": rows.get(i, {}).get("claim", i), "kind": rows.get(i, {}).get("kind", ""), "source": rows.get(i, {}).get("source", ""),
             "perspective": rows.get(i, {}).get("perspective", ""), "context": rows.get(i, {}).get("context", "")} for i in found]


def view(items: Items) -> str:
    """The text the three-way merge compares for a knowledge field: one line per item with its id, claim, kind and source."""
    return "\n".join(f"{i['id']}\t{' '.join(i['claim'].split())}\t{i['kind'].strip()}\t{' '.join(i['source'].split())}"
                     + "".join(f"\t{' '.join(i[k].split())}" for k in ("perspective", "context") if i.get(k, "").strip()) for i in items)


def render(items: Items) -> List[str]:
    """The bullets of a knowledge field."""
    from esoi.understanding.solution_consideration import knowledge      # which reads this module too
    out = []
    for i in items:
        doubt = UNCHECKED if knowledge.unchecked_evidence(i["kind"], i["source"]) else ""
        tail = f"*({i['kind'].strip()}{doubt}" + (f"; {' '.join(i['source'].split())}" if i["source"].strip() else "") + ")*"
        extra = "".join(f" [{k}: {' '.join(i[k].split())}]" for k in ("perspective", "context") if i.get(k, "").strip())
        out.append(f"- {' '.join(i['claim'].split())} {tail}{extra} <!-- {i['id']} -->")
    return out


def parse(first: str, rest: List[str]) -> Optional[Items]:
    """The items a knowledge field's lines hold, or None when they are not a list of items with a kind and source tail (free text)."""
    lines = [l.strip() for l in ([first] if first.strip() else []) + rest if l.strip()]
    found: Items = []
    for line in lines:
        text = re.sub(r"^[-*+]\s+", "", line)
        matched = TAIL.match(text)
        if not matched:
            if found and not re.match(r"^[-*+]\s+", line):   # a reflowed continuation of the item before it
                found[-1]["pending"] = found[-1].get("pending", "") + " " + line
                continue
            return None
        found.append({"id": matched.group("id") or "", "claim": matched.group("claim").strip(), "kind": (matched.group("kind") or "").strip(),
                      "source": (matched.group("source") or "").strip(), "perspective": (matched.group("perspective") or "").strip(), "context": (matched.group("context") or "").strip()})
    for item in found:
        item["kind"] = item["kind"].removesuffix(UNCHECKED)      # the page's remark and no part of the kind
    for item in found:   # a continuation line is re-read with its item
        extra = item.pop("pending", "")
        if extra:
            again = TAIL.match(f"{item['claim']} *({item['kind']}; {item['source']})* {extra}".strip())
            if again:
                item.update(claim=again.group("claim").strip(), kind=(again.group("kind") or "").strip(), source=(again.group("source") or "").strip(),
                            perspective=(again.group("perspective") or item.get("perspective", "")).strip(),
                            context=(again.group("context") or item.get("context", "")).strip(), id=again.group("id") or item["id"])
    return found or None


def change(config, solution_id: str, folder: Path, row: Dict[str, str], wanted: Items, by_date: Optional[datetime.date] = None) -> List[str]:
    """Write a solution's knowledge items as the page lists them: edit the rows whose claim, kind or source changed, add a row for each item with no id, and set
    the solution's cell to the ids in the page's order. Returns one line per change."""
    rows = load(config)
    done: List[str] = []
    final: List[str] = []
    for item in wanted:
        ident = item["id"]
        if not ident or ident not in rows:
            ident = next((i for i, r in rows.items() if " ".join(r.get("claim", "").split()) == " ".join(item["claim"].split())
                          and " ".join(r.get("perspective", "").split()).lower() == " ".join(item.get("perspective", "").split()).lower()
                          and solution_id in ids(r.get("solution_ids", ""))), "")
        if ident:
            have = rows[ident]
            changes = {k: item[k] for k in ("claim", "kind", "source", "perspective", "context")
                       if " ".join(have.get(k, "").split()) != " ".join(item.get(k, "").split()) and (k not in ("perspective", "context") or k in have or item.get(k, "").strip())}
            if changes:
                edit_row(Path(have["folder"]), FILE, "knowledge_id", ident, changes)
                done.append(f"knowledge {ident}: {', '.join(changes)} changed")
            if solution_id not in ids(have.get("solution_ids", "")):
                edit_row(Path(have["folder"]), FILE, "knowledge_id", ident, {"solution_ids": SEP.join(ids(have.get("solution_ids", "")) + [solution_id])})
        else:
            n = 1 + max([int(m.group(1)) for i in rows if (m := re.match(rf"k-{re.escape(solution_id)}-(\d+)$", i))] + [0])
            ident = f"k-{solution_id}-{n}"
            header = read_header(folder / FILE) if (folder / FILE).is_file() else COLUMNS
            add_row(folder, FILE, header, {"knowledge_id": ident, "claim": item["claim"], "kind": item["kind"], "source": item["source"], "perspective": item.get("perspective", ""), "context": item.get("context", ""), "solution_ids": solution_id,
                                           "status": "active", "recorded": (by_date or datetime.date.today()).isoformat()})
            rows[ident] = {"knowledge_id": ident, "claim": item["claim"], "folder": str(folder), "solution_ids": solution_id}
            done.append(f"knowledge {ident}: new item")
        final.append(ident)
    for gone in [i for i in (linked_ids(row.get("knowledge", "")) or []) if i not in final]:
        have = rows.get(gone)
        if have:
            edit_row(Path(have["folder"]), FILE, "knowledge_id", gone, {"solution_ids": SEP.join(s for s in ids(have.get("solution_ids", "")) if s != solution_id)})
        done.append(f"knowledge {gone}: unlinked from {solution_id}")
    prefix = "knowledge.csv: " if LINKS.match(row.get("knowledge", "")) or not row.get("knowledge", "").strip() else ""
    new_cell = prefix + SEP.join(final)
    if new_cell != row.get("knowledge", ""):
        edit_row(folder, "solutions.csv", "solution_id", solution_id, {"knowledge": new_cell})
        done.append(f"{solution_id}: knowledge list now {', '.join(final) or 'empty'}")
    return done
