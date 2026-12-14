"""The contract between the specifications of an intent and a remote copy of them that people edit elsewhere, and two adapters that follow it.

The library holds the general stages (``remote_sync``): read both sides, match specifications, merge per field against the last sync, write each side.
Everything specific to the system that holds the remote copy sits behind an adapter, which a repository names in ``esoi.toml``::

    [remote]
    adapter = "package.module:factory"      # a module name, or a path to a .py file, then the factory after a colon
    state_file = ".esoi_remote_state.json"  # remote ids are real ids: keep this file out of git (the default is the file named here)
    [remote.options]
    anything = "the factory wants"          # handed to the factory unchanged

``factory(options: dict, root: pathlib.Path)`` returns an object with these methods (``root`` is the repository root). Specification types are the
words ``intent``, ``problem``, ``ideal``, ``solution``, ``implementation`` and ``metric``; fields are the CSV column names. A value is text, and a
list column (one that holds several ids) is a Python list at this interface; the library converts to and from the ``;`` cell.

``columns(spec_type) -> list[str]``
    The columns the remote holds for that type. Every other column of the local file stays local and untouched.
``read() -> {"intent": {field: value}, "records": [{"remote_id", "type", "fields", "revision", "local_id"?, "author"?}, ...]}``
    The remote copy now. ``local_id`` (optional) is the local id the specification was created from, so a first sync with no state can match by it;
    ``author`` (optional) says who last edited it; ``revision`` is any text that changes with each edit. ``authors`` (optional) is
    ``{field: "person" | "ai"}``, the source of each field's current text in the remote system; a pull marks a person's fields in the local row's
    ``human_written_fields`` column and clears an AI's. The intent dict may carry the same under ``"authors"``.
``create(spec_type, fields, local_id[, authors]) -> remote_id``
    Make a specification from the local one; the adapter may keep ``local_id`` to return it on the next ``read``. ``authors`` (``{field: "person" | "ai"}``,
    from the row's ``human_written_fields``) is passed as a keyword only when the method declares a parameter of that name (or ``**kwargs``): map it
    to the other system's person or AI source.
``update(remote_id, changed_fields, revision[, authors]) -> None``
    Change only these fields, with ``authors`` for them as in ``create``. ``revision`` is the one ``read`` returned (None for a specification created in this run); an adapter that finds the
    specification changed since may raise ``RevisionChanged``, and the library skips that specification and says so.
``remove(remote_id) -> None``
    Delete a specification (the library calls it only with ``--delete``).
``update_intent(changed_fields[, authors]) -> None``
    Change fields of the intent's own specification (``authors`` as in ``create``).
``derived_columns(spec_type) -> list[str]``   (optional)
    Columns the remote computes and shows read-only: they are pulled and never pushed.

``MemoryAdapter`` keeps everything in a dict (tests, and the shortest worked example); ``FolderAdapter`` keeps the same in one JSON file, so a person
or a script can play the remote side by editing it. Standard library only.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

TYPES = ("intent", "problem", "ideal", "solution", "implementation", "metric")


class RevisionChanged(Exception):
    """The remote specification changed since it was read; the update was not made."""


class MemoryAdapter:
    """A remote copy in memory. ``held`` gives the columns held for each type (default: every column asked for), ``derived`` the read-only ones."""

    def __init__(self, held: Optional[Dict[str, List[str]]] = None, derived: Optional[Dict[str, List[str]]] = None, prefix: str = "r-"):
        self.held = held or {}
        self.derived = derived or {}
        self.prefix = prefix
        self.intent: Dict[str, Any] = {}
        self.records: Dict[str, Dict[str, Any]] = {}
        self.counter = 0

    def columns(self, spec_type: str) -> List[str]:
        return list(self.held.get(spec_type, []))

    def derived_columns(self, spec_type: str) -> List[str]:
        return list(self.derived.get(spec_type, []))

    def read(self) -> Dict[str, Any]:
        return {"intent": dict(self.intent), "records": [json.loads(json.dumps(r)) for r in self.records.values()]}

    def create(self, spec_type: str, fields: Dict[str, Any], local_id: str, authors: Optional[Dict[str, str]] = None) -> str:
        self.counter += 1
        remote_id = f"{self.prefix}{self.counter:04d}"
        self.records[remote_id] = {"remote_id": remote_id, "type": spec_type, "fields": dict(fields), "revision": "1", "local_id": local_id,
                                   "authors": dict(authors or {})}
        self.saved()
        return remote_id

    def update(self, remote_id: str, changed_fields: Dict[str, Any], revision: Optional[str], authors: Optional[Dict[str, str]] = None) -> None:
        spec_row = self.records[remote_id]
        if revision is not None and revision != spec_row["revision"]:
            raise RevisionChanged(remote_id)
        spec_row["fields"].update(changed_fields)
        spec_row.setdefault("authors", {}).update(authors or {})
        spec_row["revision"] = str(int(spec_row["revision"]) + 1)
        self.saved()

    def remove(self, remote_id: str) -> None:
        self.records.pop(remote_id, None)
        self.saved()

    def update_intent(self, changed_fields: Dict[str, Any], authors: Optional[Dict[str, str]] = None) -> None:
        self.intent.update(changed_fields)
        if authors:
            self.intent.setdefault("authors", {}).update(authors)
        self.saved()

    def edit(self, remote_id: str, fields: Dict[str, Any], author: str = "a person") -> None:
        """What a person does on the remote side: change fields of a specification (not part of the contract)."""
        spec_row = self.records[remote_id]
        spec_row["fields"].update(fields)
        spec_row.setdefault("authors", {}).update({f: "ai" if author == "ai" else "person" for f in fields})
        spec_row["revision"] = str(int(spec_row["revision"]) + 1)
        spec_row["author"] = author
        self.saved()

    def add(self, spec_type: str, fields: Dict[str, Any], author: str = "a person") -> str:
        """What a person does on the remote side: write a new specification there (not part of the contract)."""
        remote_id = self.create(spec_type, fields, "")
        self.records[remote_id]["author"] = author
        self.saved()
        return remote_id

    def saved(self) -> None:
        """Called after every change; the folder adapter writes its file here."""


class FolderAdapter(MemoryAdapter):
    """The same remote copy kept in ``<path>/remote.json``. Options: ``path`` (a folder, relative to the repository root), ``columns`` (type to columns
    held) and ``derived`` (type to read-only columns)."""

    def __init__(self, path: Path, held=None, derived=None):
        super().__init__(held, derived)
        self.file = Path(path) / "remote.json"
        if self.file.is_file():
            data = json.loads(self.file.read_text(encoding="utf-8"))
            self.intent, self.counter = data.get("intent", {}), data.get("counter", 0)
            self.records = {r["remote_id"]: r for r in data.get("records", [])}

    def saved(self) -> None:
        self.file.parent.mkdir(parents=True, exist_ok=True)
        data = {"intent": self.intent, "counter": self.counter, "records": list(self.records.values())}
        self.file.write_text(json.dumps(data, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def folder_adapter(options: Dict[str, Any], root: Path) -> FolderAdapter:
    """The factory ``esoi.understanding.remote_copy_sync.remote_adapter:folder_adapter``, the worked example of a ``factory(options, root)``."""
    path = Path(options.get("path", "remote_copy"))
    return FolderAdapter(path if path.is_absolute() else Path(root) / path, options.get("columns"), options.get("derived"))


def load_adapter(spec: str, options: Dict[str, Any], root: Path):
    """The adapter a ``module:factory`` string names (a module name, or a path ending ``.py``), built with ``factory(options, root)``."""
    from esoi.structure.structure_check.rules import load_plugin
    module_name, _, factory_name = spec.rpartition(":")
    if not module_name or not factory_name:
        raise ValueError(f"adapter {spec!r} must be written module:factory")
    module = load_plugin(module_name, Path(root))
    factory = getattr(module, factory_name, None)
    if factory is None:
        raise ValueError(f"module {module_name!r} has no {factory_name!r}")
    return factory(dict(options or {}), Path(root))
