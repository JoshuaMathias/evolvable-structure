"""An implementation's artifacts: references to its tangible existence in the real world, one home for every kind.

The template's optional field ``artifacts`` is a list of references. It is the one field that says where an implementation exists: the code the library
pairs on, a folder, a document, a service, a command, or, when there is no organized place, a plain description of where it is applied (a writing technique
applied to different parts of an essay). It is written in one cell, entries joined by ``;``, each entry a reference and an optional note of which aspect of it
is the implementation, after `` | ``::

    implementations/python/esoi/understanding/readable_records/interface.py::AtAGlanceReadme
    docs/how-to/apply-by-hand.md | the steps a person follows;https://example.org/guide;$ esoi run readable_records --impl at_a_glance
    The thesis paragraph and the opening of each section | where the technique is applied

The kind of an entry is read from its form, so nothing is declared:

* ``url``: starts with ``http://`` or ``https://``;
* ``command``: starts with ``$ `` (the command follows);
* ``folder``: a path with no space that ends with ``/``;
* ``code``: a path with no space that names a file (a ``.`` extension, or a ``/`` in it) with an optional ``::Symbol`` (a class, a function or a row id of a registry file);
* ``text``: anything else, a description in words.

The library pairs on the entries of kind code and folder (``paths``): the first is ``code_reference``, the value every reader that wanted the old ``filepath`` reads.
A note never contains ``;``. An empty cell is valid for an idea not yet built. Standard library only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Optional

SEP = ";"
NOTE = " | "
CODE = re.compile(r"^[\w@+./-]+(?:::[\w.:-]+)?$")


@dataclass(frozen=True)
class Artifact:
    """One entry: its text as written, its reference, the note after it and the kind its form says."""
    reference: str
    note: str
    kind: str

    @property
    def path(self) -> str:
        """The repository path of a code or folder entry (the part before ``::``), else empty."""
        return self.reference.partition("::")[0] if self.kind in ("code", "folder") else ""

    @property
    def text(self) -> str:
        return self.reference + (NOTE + self.note if self.note else "")


def kind_of(reference: str) -> str:
    """``url``, ``command``, ``folder``, ``code`` or ``text``, from the form of a reference."""
    ref = reference.strip()
    if ref.startswith(("http://", "https://")):
        return "url"
    if ref.startswith("$ "):
        return "command"
    if CODE.match(ref):
        if ref.endswith("/") and "::" not in ref:
            return "folder"
        return "code" if ("." in ref.partition("::")[0] or "/" in ref.partition("::")[0] or "::" in ref) else "text"
    return "text"


def parse(cell: str) -> List[Artifact]:
    """The entries of an ``artifacts`` cell, in order."""
    out: List[Artifact] = []
    for part in (cell or "").split(SEP):
        reference, _, note = part.strip().partition(NOTE)
        reference, note = reference.strip(), note.strip()
        if reference:
            out.append(Artifact(reference, note, kind_of(reference)))
    return out


def paths(cell: str) -> List[str]:
    """The references of the code and folder entries, in order: what the library pairs on."""
    return [a.reference for a in parse(cell) if a.kind in ("code", "folder")]


def code_reference(cell: str) -> str:
    """The first code or folder reference of an ``artifacts`` cell ('' when there is none): the value the old ``filepath`` held."""
    found = paths(cell)
    return found[0] if found else ""


def entry(reference: str, note: str = "") -> str:
    """One entry as it is written in the cell."""
    return reference.strip() + (NOTE + note.strip().replace(SEP, ",") if note.strip() else "")


def add(cell: str, reference: str, note: str = "") -> str:
    """``cell`` with one more entry, unless its reference is already there."""
    if reference.strip() in [a.reference for a in parse(cell)]:
        return cell
    return SEP.join([p for p in [(cell or "").strip(), entry(reference, note)] if p])


def derive(row: Dict[str, str]) -> Dict[str, str]:
    """``row`` with the read-only key ``filepath`` added: the code reference of its ``artifacts`` (or the old ``filepath`` cell a file not yet migrated holds).
    A row is never written with it: it is a view for the readers that pair on one code reference."""
    out = dict(row)
    if "artifacts" in row:
        out["filepath"] = code_reference(row["artifacts"])
    return out


def unresolved(cell: str, exists) -> Optional[str]:
    """The first path entry for which ``exists(path)`` is false, or None."""
    return next((a.path for a in parse(cell) if a.path and not exists(a.path)), None)


def code_of(row: Dict[str, str]) -> str:
    """The code reference of an implementation (or sub-intent) row, read whichever way the row holds it: the first code or folder entry of its ``artifacts``
    cell, else the cell of the older ``filepath`` column a file not yet migrated still has ('' when it names none)."""
    if "artifacts" in row:
        return code_reference(row.get("artifacts", ""))
    return (row.get("filepath") or "").strip()
