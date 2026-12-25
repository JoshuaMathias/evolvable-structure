"""Bring existing material in, outside the entry and never over what is written: ``esoi import INTENT --from FILE`` and ``esoi retrofit PATH``. Both are a dry run unless ``--apply``.

* ``import_document``: the document's paragraphs, list items and table rows (its structure, not its meaning), whole, become knowledge attached to the intent, each with its source (the file name, a digest of
  the file and its number) and the headings it stands under. What can't be read as text is refused with how to convert it (``read_document``). Nothing is read for meaning, no specification is written, and a paragraph already held is kept as it is. Proposing one-liners from this material (problems, ideals, solutions) is the
  Specify loop's, and needs a model or a person: `esoi next INTENT` shows the material to them.
* ``retrofit``: for a project already built. It writes only what is missing: a clean ``esoi.toml``, an empty ``esoi/intent.csv``, and one ``components.csv`` row per top-level folder (its path and no role: what a
  folder is for is for the owner to say), so every file has an owner and ``esoi check`` has nothing to say about S1. An existing file or row is never overwritten. In depth (what the code is for, which solution each
  part serves) is for a model or a person, and the knowledge it leaves says where it came from."""
from __future__ import annotations

import datetime
import hashlib
import re
import shlex
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.import_existing_material import read_document
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv

SKIP = {".git", "node_modules", "__pycache__", ".esoi_cache", ".venv", "venv", ".idea", ".vscode", "dist", "build"}
LONG = 600   # characters: a longer paragraph often holds several instructions, so it is split at the ends of its sentences
SHORT = 20   # characters: a line this short with no full stop is a title of what follows it
BULLET = re.compile(r"^(\s*)(?:[-*+\u2022\u25cf\u25aa\u2023\u2013]\s+)(?=\S)")
NUMBER = re.compile(r"^(\s*)(?=(?:\d{1,3}|[A-Za-z])[.)]\s+\S)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*$")
RULE = re.compile(r"^\|?[\s:|-]+\|?$")   # the line under a table's head
UNITS = ("paragraph", "list item", "table row", "heading")


@dataclass(frozen=True)
class Passage:
    """One item of a document: its words whole, what kind of item it is, and the headings it stands under."""
    text: str
    unit: str = "paragraph"
    under: str = ""


def in_parts(text: str) -> List[str]:
    """A long paragraph as parts that end where a sentence ends, none cut inside one; together they are the whole text."""
    if len(text) <= LONG:
        return [text]
    parts = [""]
    for sentence in re.split(r"(?<=[.!?;])\s+", text):
        if parts[-1] and len(parts[-1]) + len(sentence) >= LONG:
            parts.append(sentence)
        else:
            parts[-1] = f"{parts[-1]} {sentence}".strip()
    return parts


def cells_of(line: str) -> List[str]:
    return [" ".join(c.replace("\\|", "|").split()) for c in re.split(r"(?<!\\)\|", line.strip().removeprefix("|").removesuffix("|"))]


def table_items(lines: List[str]) -> List[str]:
    """One item for each row of a table, every cell with the name of its column when the table has a head."""
    if len(lines) > 1 and RULE.match(lines[1]):
        head, rows = cells_of(lines[0]), [cells_of(l) for l in lines[2:] if not RULE.match(l)]
        if not rows:
            return ["; ".join(filter(None, head))]
        return ["; ".join(f"{head[n]}: {cell}" if n < len(head) and head[n] else cell for n, cell in enumerate(row) if cell) for row in rows]
    return ["; ".join(filter(None, cells_of(l))) for l in lines if not RULE.match(l)]


def block_items(block: str) -> List[Tuple[str, str]]:
    """``(unit, text)`` of a block between blank lines: each list item and each table row is one item, the lines around them paragraphs."""
    out: List[Tuple[str, List[str]]] = []
    for line in block.split("\n"):
        if not line.strip():
            continue
        if line.strip().startswith("|") and line.count("|") > 1:
            unit = "table row"
        elif BULLET.match(line) or NUMBER.match(line):
            unit = "list item"
            line = BULLET.sub("", line)   # the mark goes, a number stays: other text may refer to it
        elif HEADING.match(line.strip()):
            unit = "heading"
        else:
            unit = "paragraph"
        if out and ((unit == "table row" == out[-1][0]) or (unit == "paragraph" and out[-1][0] in ("paragraph", "list item"))):   # a table's next row, or a line that goes on
            out[-1][1].append(line)
        else:
            out.append((unit, [line]))
    found: List[Tuple[str, str]] = []
    for unit, lines in out:
        found += [(unit, row) for row in table_items(lines)] if unit == "table row" else [(unit, " ".join(" ".join(lines).split()))]
    return [(unit, text) for unit, text in found if any(c.isalnum() for c in text)]   # a line of dashes holds no words


def passages(text: str) -> List[Passage]:
    """Every word of a document as items: paragraphs (a long one in parts), list items and table rows. A heading, or a short line without a full stop, is kept as what the items after it
    stand under; one with nothing after it is an item of its own. Nothing is left out."""
    out: List[Passage] = []
    above: List[Tuple[int, str, bool]] = []   # (level, words, whether an item stands under it)

    def leave(level: int) -> None:
        while above and above[-1][0] >= level:
            _, words, used = above.pop()
            if not used:
                out.append(Passage(words, "heading", " > ".join(w for _, w, _ in above)))
                above[:] = [(n, w, True) for n, w, _ in above]

    for block in re.split(r"\n[ \t]*\n|\f", text.replace("\r\n", "\n").replace("\r", "\n")):
        for unit, words in block_items(block):
            heading = HEADING.match(words) if unit == "heading" else None
            if heading or (unit == "paragraph" and len(words) < SHORT and not words.endswith((".", "!", "?", ";", ","))):
                level = len(heading.group(1)) if heading else 8 if words.endswith(":") else 7   # "Do this:" stands under the title before it
                leave(level)
                above.append((level, heading.group(2) if heading else words, False))
                continue
            under = " > ".join(w for _, w, _ in above)
            out += [Passage(part, unit, under) for part in (in_parts(words) if unit == "paragraph" else [words])]
            above[:] = [(n, w, True) for n, w, _ in above]
    leave(0)
    return out


def paragraphs(text: str) -> List[str]:
    """The words of each item of a document (``passages``), without what it stands under."""
    return [p.text for p in passages(text)]


def list_items(text: str, marker: str = "") -> List[str]:
    """The list items of a document, one for each mark or number at the start of a line and the lines that continue it, whole; with ``marker`` only the items that hold that text (for example a checkbox)."""
    items: List[List[str]] = []
    for line in text.replace("\r\n", "\n").split("\n"):
        start = BULLET.match(line) or NUMBER.match(line)
        if start and not start.group(1):
            items.append([BULLET.sub("", line)])
        elif items and items[-1] and line.startswith((" ", "\t")) and line.strip():
            items[-1].append(line.strip())
        elif items and items[-1]:
            items.append([])
    found = [" ".join(" ".join(i).split()) for i in items if i]
    return [f for f in found if any(c.isalnum() for c in f) and (not marker or marker in f)]


def import_document(config: Config, intent_id: str, source: str, by: str = "person", apply: bool = False, items: bool = False, marker: str = "") -> Tuple[List[str], Optional[str]]:
    if not any(i.intent_id == intent_id for i in intents.discover(config)):
        return [], intents.unknown(config, intent_id)
    path = Path(source)
    if not path.is_file():
        return [], f"{source!r} is not a file"
    try:
        text, notes = read_document.read(path)
    except read_document.Unreadable as error:
        return [], f"{error}. Nothing was imported"
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:10]
    found = [Passage(i, "list item") for i in list_items(text, marker)] if items else passages(text)
    if not found:
        return [], f"no {'list items' + (f' with {marker!r}' if marker else '') if items else 'text'} found in {path.name}, so there is nothing to import"
    counts = ", ".join(amount(n, unit) for unit in UNITS if (n := sum(p.unit == unit for p in found)))
    lines = [f"{'Imported' if apply else 'Would import (add --apply to write)'} {counts} of {path.name} (digest {digest}) as knowledge on {intent_id}; no specification is written"]
    lines += [f"  {note}" for note in notes]
    if items:
        lines.append("  Only list items" + (f" with {marker!r}" if marker else "") + " were taken; the rest of the document was not (leave out --items to bring in all of it)")
    else:
        lines.append(f"  Every word is kept: each list item and table row is one item, and a paragraph over {LONG} characters is split where a sentence ends"
                     + ("; headings are kept with the items below them" if any(p.under for p in found) else ""))
    lines += [f"  {p.unit} {n}: {textwrap.shorten(p.text, 90, placeholder=' ...')}" for n, p in enumerate(found[:5], 1)] + ([f"  ... and {len(found) - 5} more (shown shortened, kept whole)"] if len(found) > 5 else [])
    if not apply:
        command = f"esoi import {intent_id} --from {shlex.quote(source)}" + (" --items" if items else "") + (f" --marker {shlex.quote(marker)}" if marker else "") + " --apply"
        return lines + [f"Next: `{command}` writes them"], None
    from esoi.understanding.solution_consideration import knowledge
    today = datetime.date.today().isoformat()
    made = knowledge.add_all(config, [{"claim": p.text, "kind": "perspective", "source": f"file:{path.name} sha:{digest} {p.unit} {n}, imported {today} by {by}", "context": p.under,
                                       "solution_ids": [intent_id], "perspective": by} for n, p in enumerate(found, 1)])
    added = sum(created for _, created in made)
    lines.append(f"  {added} new, {len(found) - added} already held and kept")
    lines.append(f"Next: `esoi next {intent_id}` asks for the first one-liners, which a model or the owner can draw from this; `esoi knowledge list --intent {intent_id}` lists it at any time")
    return lines, None


def inventory(root: Path) -> List[Tuple[str, int]]:
    out = []
    loose = [f for f in root.iterdir() if f.is_file() and f.name not in ("esoi.toml",) and not f.name.startswith(".")]
    if loose and not any(p.is_dir() and p.name not in SKIP and p.name != "esoi" and not p.name.startswith(".") for p in root.iterdir()):   # a folder with no subfolders: its files are the one component
        return [("project", len(loose))]
    for d in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in SKIP and p.name != "esoi" and not p.name.startswith(".")):   # `esoi/` holds the specifications themselves, not a part of what was built
        files = [f for f in d.rglob("*") if f.is_file() and not any(part in SKIP for part in f.parts)]
        out.append((d.name, len(files)))
    return out


def retrofit(path: str, intent_id: str = "", apply: bool = False) -> Tuple[List[str], Optional[str]]:
    root = Path(path).resolve()
    if not root.is_dir():
        return [], f"{path!r} is not a folder"
    found = inventory(root)
    if not found:
        return [], f"{root.name} has no folders to own: retrofit needs something already built"
    from esoi.standards.the_standard.scaffold import INTENT_HEADER, init_bare
    structure = root / "esoi"
    components = structure / "components.csv"
    have = {r.get("component_id") for r in read_csv(components)} if components.is_file() else set()
    new = [(n, c) for n, c in found if n not in have]
    lines = [f"{'Wrote' if apply else 'Would write (add --apply to write)'} for {root}: " + ("a clean esoi.toml and an empty esoi/intent.csv (kept if present), " if not (root / "esoi.toml").is_file() else "") +
             f"{amount(len(new), 'component row')}, one per folder, with a path and no role (what a folder is for is the owner's to say):"]
    lines += [f"  {'*' if n == 'project' and not (root / 'project').is_dir() else n + '/**'} ({amount(c, 'file')})" for n, c in new]
    if apply:
        init_bare(root, False, say=lambda t: None)
        header = read_header(components) if components.is_file() else ["component_id", "name", "layer", "path", "role", "solutions", "documents"]
        rows = read_csv(components) if components.is_file() else []
        for n, _ in new:
            rows.append({c: "" for c in header} | {"component_id": n, "name": n, "layer": n if n in ("docs", "evaluation", "examples", "prompts", "scripts", "tests", "vendor") else "core", "path": "*" if n == "project" and not (root / "project").is_dir() else f"{n}/**"})
        write_csv(components, header, rows)
        toml = root / "esoi.toml"
        if any(r.get("layer") == "core" for r in rows) and "layers" not in toml.read_text(encoding="utf-8"):   # a `core` layer is allowed only where the project lists it
            toml.write_text(toml.read_text(encoding="utf-8").rstrip("\n") + '\nlayers = ["core"]\n', encoding="utf-8")
        if intent_id:
            from esoi.structure.intent_registry import config as config_module
            from esoi.understanding.solution_consideration import knowledge
            loaded = config_module.load(root)
            cfg = loaded[0] if isinstance(loaded, tuple) else loaded
            if any(i.intent_id == intent_id for i in intents.discover(cfg)):
                knowledge.add(cfg, {"claim": f"retrofitted from {root.name}: {amount(sum(c for _, c in found), 'file')} in {amount(len(found), 'folder')}, each folder a component with no role yet", "kind": "perspective",
                                    "source": f"retrofit {datetime.date.today().isoformat()}", "solution_ids": [intent_id], "perspective": "person"})
                lines.append(f"  Recorded the source on {intent_id}")
    lines.append("Next: `esoi intent add NAME --vision TEXT --apply` for the project's intent (or `esoi next`), then say what each folder is for: `esoi components set COMPONENT role \"TEXT\" --apply`; in depth, which solution each part serves, is for a model or the owner")
    return lines, None
