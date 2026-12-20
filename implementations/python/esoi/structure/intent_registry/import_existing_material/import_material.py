"""Bring existing material in, outside the entry and never over what is written: ``esoi import INTENT --from FILE`` and ``esoi retrofit PATH``. Both are a dry run unless ``--apply``.

* ``import_document``: the document's paragraphs (split at blank lines: structure, not meaning) become knowledge attached to the intent, each with its source (the file name, a digest of the file and the
  paragraph number). Nothing is read for meaning, no specification is written, and a paragraph already held is kept as it is. Proposing one-liners from this material (problems, ideals, solutions) is the
  Specify loop's, and needs a model or a person: `esoi next INTENT` shows the material to them.
* ``retrofit``: for a project already built. It writes only what is missing: a clean ``esoi.toml``, an empty ``esoi/intent.csv``, and one ``components.csv`` row per top-level folder (its path and no role: what a
  folder is for is for the owner to say), so every file has an owner and ``esoi check`` has nothing to say about S1. An existing file or row is never overwritten. In depth (what the code is for, which solution each
  part serves) is for a model or a person, and the knowledge it leaves says where it came from."""
from __future__ import annotations

import datetime
import hashlib
from pathlib import Path
from typing import List, Optional, Tuple

from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv

LIMIT = 200_000
SKIP = {".git", "node_modules", "__pycache__", ".esoi_cache", ".venv", "venv", ".idea", ".vscode", "dist", "build"}


def paragraphs(text: str) -> List[str]:
    """The paragraphs of a document (blocks between blank lines); a block made only of list items is one item for each bullet, not one paragraph."""
    out: List[str] = []
    for block in text.replace("\r\n", "\n").split("\n\n"):
        lines = [l for l in block.split("\n") if l.strip()]
        if len(lines) >= 2 and all(l.lstrip().startswith(("- ", "* ")) for l in lines):
            out += [" ".join(l.lstrip()[2:].split()) for l in lines]
        else:
            out.append(" ".join(block.split()))
    return [p for p in out if len(p) >= 20]


def list_items(text: str, marker: str = "") -> List[str]:
    """The list items of a document, one per bullet (a line starting `- ` or `* ` and the lines that continue it); with ``marker`` only the items that hold that text (for example a checkbox)."""
    items: List[List[str]] = []
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.startswith(("- ", "* ")):
            items.append([line[2:]])
        elif items and line.startswith("  ") and line.strip():
            items[-1].append(line.strip())
        elif not line.strip() or not line.startswith(" "):
            items.append([]) if items and items[-1] else None
    found = [" ".join(" ".join(i).split()) for i in items if i]
    return [f for f in found if len(f.split()) >= 3 and (not marker or marker in f)]   # an item of fewer than three words is a heading or a stray mark, and is skipped


def import_document(config: Config, intent_id: str, source: str, by: str = "person", apply: bool = False, items: bool = False, marker: str = "") -> Tuple[List[str], Optional[str]]:
    if not any(i.intent_id == intent_id for i in intents.discover(config)):
        return [], f"{intent_id!r} is not an intent here"
    path = Path(source)
    if not path.is_file():
        return [], f"{source!r} is not a file"
    if path.stat().st_size > LIMIT:
        return [], f"{path.name} is larger than {LIMIT // 1000} KB: split it, or import the part that matters"
    text = path.read_text(encoding="utf-8", errors="replace")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:10]
    found = list_items(text, marker) if items else paragraphs(text)
    skipped = (sum(1 for l in text.splitlines() if l.startswith(("- ", "* "))) - len(found)) if items and not marker else 0
    unit = "list item" if items else "paragraph"
    lines = [f"{'imported' if apply else 'would import (add --apply to write)'} {len(found)} {unit}(s) of {path.name} (digest {digest}) as knowledge on {intent_id}; no specification is written"]
    if skipped > 0:
        lines.append(f"  {skipped} list item(s) of fewer than three words were skipped (headings and stray marks)")
    lines += [f"  {unit} {n}: {p[:90]}" for n, p in enumerate(found[:5], 1)] + (["  ..."] if len(found) > 5 else [])
    if apply:
        from esoi.understanding.solution_consideration import knowledge
        added = 0
        for n, p in enumerate(found, 1):
            _, created = knowledge.add(config, {"claim": p[:400], "kind": "perspective", "source": f"file:{path.name} sha:{digest} {unit} {n}, imported {datetime.date.today().isoformat()} by {by}",
                                                "solution_ids": [intent_id], "perspective": by})
            added += created
        lines.append(f"  {added} new, {len(found) - added} already held and kept")
    lines.append(f"next: `esoi next {intent_id}` shows the material to whoever proposes the first one-liners (a model or the owner) while {intent_id} has no specification of its own yet; "
                 f"`esoi knowledge --intent {intent_id}` lists it at any time")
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
    lines = [f"{'wrote' if apply else 'would write (add --apply to write)'} for {root}: " + ("a clean esoi.toml and an empty esoi/intent.csv (kept if present), " if not (root / "esoi.toml").is_file() else "") +
             f"{len(new)} component row(s), one per folder, with a path and no role (what a folder is for is the owner's to say):"]
    lines += [f"  {'*' if n == 'project' and not (root / 'project').is_dir() else n + '/**'} ({c} file(s))" for n, c in new]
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
                knowledge.add(cfg, {"claim": f"retrofitted from {root.name}: {sum(c for _, c in found)} file(s) in {len(found)} folder(s), each folder a component with no role yet", "kind": "perspective",
                                    "source": f"retrofit {datetime.date.today().isoformat()}", "solution_ids": [intent_id], "perspective": "person"})
                lines.append(f"  recorded the source on {intent_id}")
    lines.append("next: `esoi intent add NAME --vision TEXT --apply` for the project's intent (or `esoi next`), then say what each folder is for: `esoi components set COMPONENT role \"TEXT\" --apply`; in depth, which solution each part serves, is for a model or the owner")
    return lines, None
