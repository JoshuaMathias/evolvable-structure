"""What was worked out from the content of one file (its imports, the names it uses, what it declares), kept between runs, so that a changed file
costs one file.

``of_file(kind, path, compute, made_by, ...)`` returns ``compute()`` and remembers it under the kind, the content of the file, whatever else the
answer depends on (``also``) and the source of the code that works it out (``made_by``). There is no invalidation to get wrong: other content is
another key. The rule for a fact is that ``compute`` reads nothing but that content and ``also``.

The facts live in ``.esoi_cache/facts.sqlite`` under the project root while ``keeping`` is open, which ``esoi check`` does, and as plain JSON
values. Outside it, and with ``cache = false``, everything is worked out each time. A store that is missing, broken, locked or can't be written only
costs time. A fact nobody asked for in ``DAYS_KEPT`` days is dropped."""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import sqlite3
import sys
import threading
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Sequence, Tuple, TypeVar

from esoi.structure.intent_registry.tables import kept_here

T = TypeVar("T")
FILE = "facts.sqlite"
VERSION = 1
DAYS_KEPT = 14
OPEN: List["Facts"] = []   # the store of the innermost ``keeping``
MADE_BY: Dict[Tuple[str, ...], str] = {}   # source files -> the digest of their text, read once per process
CONTENT: Dict[Tuple[str, int, int], str] = {}   # (path, modification time, size) -> content digest, within one ``keeping``
SERVED: List[Callable[[Sequence[str]], None]] = []   # called with the source files a fact is made by when it is served from the store, where that code doesn't run (``entry_trace``)
STATS = {"worked out": 0, "kept": 0}   # what the tests read: facts computed, and facts served from the store


class Facts:
    """The store of one project: rows of ``(kind, key) -> JSON value`` with the day each was last asked for."""

    def __init__(self, folder: Path, read: bool = True):
        self.path = folder / FILE
        self.read = read
        self.lock = threading.Lock()   # the checks that wait on child processes ask from their own threads
        self.new: Dict[Tuple[str, str], str] = {}
        self.held: Dict[str, Dict[str, Tuple[str, str]]] = {}   # the facts of each kind asked for: key -> (value, day)
        self.asked: Dict[Tuple[str, str], str] = {}   # facts used in this run that were last used on another day
        self.today = datetime.date.today().isoformat()
        self.connection = self.connect()

    def connect(self) -> Optional[sqlite3.Connection]:
        try:
            kept_here(self.path)
            return self.opened()
        except sqlite3.DatabaseError as error:
            if isinstance(error, sqlite3.OperationalError):   # locked, or a folder that can't be written
                return None
        except OSError:
            return None
        try:   # not a database any more: start again
            self.path.unlink()
            return self.opened()
        except (OSError, sqlite3.Error):
            return None

    def opened(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path, timeout=2, check_same_thread=False, isolation_level=None)
        connection.execute("PRAGMA synchronous = OFF")   # a cache: nothing is lost with it
        if connection.execute("PRAGMA user_version").fetchone()[0] != VERSION:
            connection.execute("DROP TABLE IF EXISTS facts")
            connection.execute("CREATE TABLE facts (kind TEXT, key TEXT, value TEXT, day TEXT, PRIMARY KEY (kind, key)) WITHOUT ROWID")
            connection.execute(f"PRAGMA user_version = {VERSION}")
        return connection

    def get(self, kind: str, key: str) -> Optional[str]:
        with self.lock:
            if (kind, key) in self.new:
                return self.new[(kind, key)]
            if self.connection is None or not self.read:
                return None
            if kind not in self.held:   # a check asks for nearly every fact of a kind, one file after another: one question instead of a thousand
                try:
                    self.held[kind] = {name: (value, day) for name, value, day in self.connection.execute("SELECT key, value, day FROM facts WHERE kind = ?", (kind,))}
                except sqlite3.Error:
                    self.held[kind] = {}
            row = self.held[kind].get(key)
            if row is not None and row[1] != self.today:
                self.asked[(kind, key)] = self.today
            return None if row is None else row[0]

    def put(self, kind: str, key: str, value: str) -> None:
        with self.lock:
            self.new[(kind, key)] = value

    def close(self) -> None:
        with self.lock:
            if self.connection is None:
                return
            try:
                if self.new or self.asked:
                    self.connection.execute("BEGIN IMMEDIATE")
                    self.connection.executemany("INSERT OR REPLACE INTO facts VALUES (?, ?, ?, ?)", [(k, key, v, self.today) for (k, key), v in self.new.items()])
                    self.connection.executemany("UPDATE facts SET day = ? WHERE kind = ? AND key = ?", [(day, k, key) for (k, key), day in self.asked.items()])
                    oldest = (datetime.date.today() - datetime.timedelta(days=DAYS_KEPT)).isoformat()
                    self.connection.execute("DELETE FROM facts WHERE day < ?", (oldest,))
                    self.connection.execute("COMMIT")
            except sqlite3.Error:
                pass
            finally:
                self.connection.close()
                self.connection = None


@contextmanager
def keeping(root: Path, enabled: bool = True, read: bool = True) -> Iterator[None]:
    """Within the block the facts of the project at ``root`` are kept in its ``.esoi_cache``. ``read=False`` works every fact out again and writes it
    (``esoi check --full``). Inside an open block for the same project this does nothing."""
    folder = Path(root) / ".esoi_cache"
    if not enabled or (OPEN and OPEN[-1].path.parent == folder):
        yield
        return
    OPEN.append(Facts(folder, read))
    try:
        yield
    finally:
        OPEN.pop().close()
        if not OPEN:
            CONTENT.clear()


def source_digest(files: Sequence[str]) -> str:
    """The digest of the source files a fact is worked out by, with the Python version (what ``ast`` gives differs between versions)."""
    key = tuple(sorted(set(files)))
    if key not in MADE_BY:
        digest = hashlib.sha1(repr(sys.version_info[:2]).encode())
        for name in key:
            try:
                digest.update(Path(name).read_bytes())
            except OSError:
                digest.update(name.encode())
        MADE_BY[key] = digest.hexdigest()
    return MADE_BY[key]


def bytes_digest(path: Path) -> Optional[str]:
    try:
        with open(path, "rb") as handle:
            return hashlib.sha1(handle.read()).hexdigest()
    except OSError:
        return None


def content_digest(path: Path) -> Optional[str]:
    """The digest of a file's bytes, read once per block while its size and time stay the same; None when it can't be read."""
    name = os.fspath(path)
    try:
        info = os.stat(name)
    except OSError:
        return None
    key = (name, info.st_mtime_ns, info.st_size)
    if key in CONTENT and OPEN:
        return CONTENT[key]
    found = bytes_digest(path)
    if found is not None and OPEN:
        CONTENT[key] = found
    return found


def kept(kind: str, content: str, compute: Callable[[], T], made_by: Sequence[str], also: Any = None, holds: Callable[[], bool] = lambda: True,
         renewed: Callable[[T], T] = lambda value: value) -> T:
    """``compute()``, remembered under the kind, the ``content`` digest, ``also`` (JSON data) and the source it is made by. What comes back is what JSON
    makes of it: lists for tuples and sets are the caller's to restore. ``holds`` is asked after the work: when it says no, the answer isn't kept. ``renewed`` brings an answer that names the state it was made for up to now; another
    answer than it was given takes its place."""
    if not OPEN:
        STATS["worked out"] += 1
        return compute()
    key = hashlib.sha1(json.dumps([content, also, source_digest(made_by)], sort_keys=True).encode()).hexdigest()
    found = OPEN[-1].get(kind, key)
    if found is not None:
        try:
            held = json.loads(found)
            value = renewed(held)
            if value is not held:
                OPEN[-1].put(kind, key, json.dumps(value))
            STATS["kept"] += 1
            for told in SERVED:
                told(made_by)
            return value
        except ValueError:
            pass
    STATS["worked out"] += 1
    value = compute()
    if holds():
        OPEN[-1].put(kind, key, json.dumps(value))
    return value


def of_file(kind: str, path: Path, compute: Callable[[], T], made_by: Sequence[str], also: Any = None) -> T:
    """``kept`` for what one file says. A file that can't be read is worked out each time, and what was read from a file somebody changed meanwhile isn't kept."""
    content = content_digest(path) if OPEN else None
    if content is None:
        return compute()
    return kept(kind, content, compute, made_by, also, lambda: bytes_digest(path) == content)
