"""Small helpers every module shares: CSV reading and writing, ``;``-separated cells, path globs, repo files.

Standard library only. ``glob_re`` keeps ``*`` inside one path segment and lets ``**`` cross segments, so a
component's ``path`` cell means the same thing to every rule.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import unicodedata
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path
from typing import Callable, Dict, Iterator, List, Mapping, Tuple, TypeVar
from esoi.terminal_text import failure

SEP = ";"
csv.field_size_limit(2 ** 31 - 1)     # a row that keeps every file a case read passes Python's 131,072 characters, and the reader then lost that row and all after it


def id_of(text: str, words: int = 0) -> str:
    """The id a name in any script gets: its words in plain Latin letters without accents, joined by hyphens (at most ``words`` of them), and, where letters can't be written that way, a short
    hash of the whole name, so that a name is never reported as missing and two names never become one. Empty only for a text with no letter or digit."""
    folded = unicodedata.normalize("NFKD", " ".join((text or "").split()).casefold())
    plain = "".join(c for c in folded if not unicodedata.combining(c))
    kept = "-".join(re.sub(r"[^0-9a-z]+", " ", plain).split()[:words or None])
    lost = any(c.isalnum() and not c.isascii() for c in plain)
    return "-".join(part for part in (kept, "name-" + hashlib.sha1(folded.encode("utf-8")).hexdigest()[:8] if lost else "") if part)


def nearest_first(start, above):
    """``start`` and everything ``above`` it leads to, the nearest first and in the order written, each once. ``above(one)`` gives what is directly above one. It is how
    ``specializes`` is followed wherever it is read (a cell written before a solution had one parent may still name several)."""
    waiting, seen = [start], {start}
    while waiting:
        one = waiting.pop(0)
        yield one
        for other in above(one):
            if other not in seen:
                seen.add(other)
                waiting.append(other)


INHERITED_KEY = "inherited"   # on a loaded solution row only, never a column of a file: JSON of ``{column: where its value comes from}``


def inherited(row: Dict[str, str]) -> Dict[str, str]:
    """``{column: the solution its value comes from}`` for every value a loaded solution takes from the solution it specializes. Empty for one that states everything itself."""
    return json.loads(row.get(INHERITED_KEY) or "{}")


def stated(row: Dict[str, str]) -> Dict[str, str]:
    """The row with only what the solution states itself, as its file holds it: every inherited value is empty again."""
    taken = inherited(row)
    return {k: "" if k in taken else v for k, v in row.items() if k != INHERITED_KEY} if taken else row


def general_of(row: Dict[str, str]) -> List[str]:
    """What holds for everything a loaded row is made after: the solution it specializes, then the approaches its implementation in use applies."""
    return list(dict.fromkeys(ids(row.get("specializes") or "") + ids(row.get(APPLIES) or "")))


APPLIES = "applies"           # on loaded rows only, never a column of a file: the approaches among an implementation's dependencies, and on a solution those its implementation in use applies
IS_APPROACH = "is_approach"   # on a loaded solution row only: "yes" when it is itself an approach to staying changeable (``library_adoption.inheritance.note_approaches`` says when)


def is_approach(row: Mapping[str, str]) -> bool:
    """Whether a loaded solution is itself an approach to staying changeable, which an implementation applies."""
    return bool(row.get(IS_APPROACH))


def calls(implementation: Mapping[str, str]) -> List[str]:
    """The solutions among the dependencies (``uses_solution_ids``) of a loaded implementation that it calls or hands work to: all but the approaches it applies, which say how it is made and are no
    step of it. Rows read straight from a file go through ``library_adoption.inheritance.note_approaches`` first, which finds those."""
    applied = ids(implementation.get(APPLIES) or "")
    return [one for one in ids(implementation.get("uses_solution_ids") or "") if one not in applied]


SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules", ".pytest_cache", "build", "dist", ".esoi_cache"}
CACHE_PREFIX = ".esoi_cache/"


READ_CACHE: Dict[str, tuple] = {}   # path -> (mtime_ns, size, rows); filled only while ``remembering`` is open
REMEMBERING = [0]


@contextmanager
def remembering():
    """Within this block a file read twice unchanged is parsed once. An entry holds only while the file's modification time and size
    are the same, so a file edited inside the block is read again; every caller gets its own copy of the rows. Nothing outside the
    block is remembered."""
    REMEMBERING[0] += 1
    try:
        yield
    finally:
        REMEMBERING[0] -= 1
        if not REMEMBERING[0]:
            READ_CACHE.clear()


T = TypeVar("T")
SNAPSHOT: Dict[tuple, object] = {}   # derived answers held while a ``snapshot`` is open
HOLDING_SNAPSHOT = [0]


@contextmanager
def snapshot():
    """Within this block the tree is judged as it was when the block opened: an answer derived from it (why a recorded result is stale, the
    circumstances, the libraries a repository adopts from) is worked out once and shared by every rule that asks. A check opens one, so the
    twenty rules that each ask the same question about the same row share one answer; a command that edits specifications does not, and
    ``write_csv`` ends what is held. Nothing outside the block is remembered."""
    HOLDING_SNAPSHOT[0] += 1
    try:
        yield
    finally:
        HOLDING_SNAPSHOT[0] -= 1
        if not HOLDING_SNAPSHOT[0]:
            SNAPSHOT.clear()


def once_per_snapshot(key: tuple, compute: Callable[[], T]) -> T:
    """``compute()``, remembered under ``key`` while a snapshot is open (the answer is shared, so a caller must not change it)."""
    if not HOLDING_SNAPSHOT[0]:
        return compute()
    if key not in SNAPSHOT:
        SNAPSHOT[key] = compute()
    return SNAPSHOT[key]  # type: ignore[return-value]


FILE_HELD: Dict[tuple, tuple] = {}   # (what was worked out, path) -> (modification time and size, the answer)


def once_per_file(name: str, path: Path, compute: Callable[[], T]) -> T:
    """``compute()``, what ``name`` works out from the file at ``path``, remembered while the file stays the same (the answer is shared, so a caller must not change it). For a
    log that every recorded result asks and that only grows: a command that reads it once per question spends its time reading."""
    path = Path(path)
    if not path.is_file():
        return compute()
    now = path.stat()
    stamp = (now.st_mtime_ns, now.st_size)
    held = FILE_HELD.get((name, str(path)))
    if held is None or held[0] != stamp:
        held = FILE_HELD[(name, str(path))] = (stamp, compute())
    return held[1]


def parse_csv(path: Path) -> List[Dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:   # a sheet export may start with a byte-order mark
        return [{k: (v or "") for k, v in row.items() if k} for row in csv.DictReader(handle)]


def read_csv(path: Path) -> List[Dict[str, str]]:
    """The rows of a CSV as dicts, or an empty list when the file does not exist."""
    if not REMEMBERING[0]:
        path = Path(path)
        return parse_csv(path) if path.exists() else []
    key = os.fspath(path)
    try:
        stat = os.stat(key)
    except OSError:
        return []
    held = READ_CACHE.get(key)
    if held and held[0] == stat.st_mtime_ns and held[1] == stat.st_size:
        return [dict(row) for row in held[2]]
    rows = parse_csv(Path(key))
    READ_CACHE[key] = (stat.st_mtime_ns, stat.st_size, rows)
    return [dict(row) for row in rows]


def overflow_rows(path: Path) -> List[str]:
    """The rows of a CSV that hold more cells than its header, each as ``line N (first cell)``. ``read_csv`` drops the
    cells past the header, so an unquoted comma shifts every later cell one column left without any error; a check
    reports these rows by name instead."""
    path = Path(path)
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        width = len(next(reader, []))
        return [f"line {reader.line_num} ({row[0]})" for row in reader if len(row) > width]


SAID: set = set()   # the broken log lines already told of, so a command that reads a log many times says each once


def broken_row(header: List[str], cells: List[str]) -> str:
    """Why a line of a log is not one whole row: cells are missing, or left over because two rows ran together. Empty when it is whole; what a cell says is for its reader to judge."""
    if len(cells) == len(header):
        return ""
    return f"it has {len(cells)} of {len(header)} cells" if len(cells) < len(header) else f"it has {len(cells)} cells for {len(header)} columns"


def log_lines(path: Path) -> Iterator[Tuple[List[str], str]]:
    """``(cells, why it is broken or an empty string)`` of each line of a log the tools append to, the header first. A run that is stopped while it writes leaves half a row, so
    a broken line is told of once, with its file, its line and what to do, and the reader leaves it out."""
    path = Path(path)
    if not path.is_file():
        return
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as handle:   # a character cut in half is part of a broken line, not a reason to stop
        reader = csv.reader(handle)
        header: List[str] = []
        at = 0
        try:
            for cells in reader:
                line, at = at + 1, reader.line_num
                if not cells or cells == header:   # an empty line, or a header two writers both wrote
                    continue
                why = broken_row(header, cells) if header else ""
                header = header or cells
                if why:
                    say_broken(path, line, why)
                yield cells, why
        except csv.Error as error:
            say_broken(path, at + 1, str(error))


def say_broken(path: Path, line: int, why: str) -> None:
    if (str(path), line, why) not in SAID:
        SAID.add((str(path), line, why))
        print(failure(f"{path}, line {line} is not a whole row ({why}), so it is skipped; a run was probably stopped while writing it. "
              "Delete that line, or put it back from version control, and record that run again"), file=sys.stderr)


def read_log(path: Path) -> List[Dict[str, str]]:
    """The whole rows of a log the tools append to (``log_lines``), as dicts."""
    lines = log_lines(path)
    header = next(lines, ([], ""))[0]
    return [dict(zip(header, cells)) for cells, why in lines if not why]


def kept_here(path: Path) -> Path:
    """``path`` with its folder made, for a file that only this machine needs. ``.esoi_cache`` ignores itself, by a ``.gitignore`` of its own, so ``git add .`` leaves it out and the project's own is not
    touched."""
    path.parent.mkdir(parents=True, exist_ok=True)
    for folder in path.parents:
        if folder.name == ".esoi_cache" and not (folder / ".gitignore").exists():
            (folder / ".gitignore").write_text("*\n", encoding="utf-8")
    return path


def append_log(path: Path, text: str) -> None:
    """Add whole lines to a log in one write, so that two runs writing together don't mix. Half a line that an earlier run left is ended first, so the new row never joins it."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    before = b""
    if path.is_file() and path.stat().st_size:
        with path.open("rb") as handle:
            handle.seek(-1, os.SEEK_END)
            if handle.read(1) != b"\n":
                handle.seek(0)
                before = b'"\n' if handle.read().count(b'"') % 2 else b"\n"   # a quote that was never closed would swallow the new row
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, before + text.encode("utf-8"))
    finally:
        os.close(fd)


def read_lines(path: Path) -> List[str]:
    """The lines of a text file, or none when the file is not there."""
    return path.read_text(encoding="utf-8").splitlines() if path.is_file() else []


def read_header(path: Path) -> List[str]:
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        return next(csv.reader(handle), [])


def render_csv(columns: List[str], rows: List[Dict[str, str]]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        writer.writerow({c: row.get(c, "") for c in columns})
    return buf.getvalue()


def write_csv(path: Path, columns: List[str], rows: List[Dict[str, str]]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(render_csv(columns, rows), encoding="utf-8")
    SNAPSHOT.clear()   # a written specification ends what a snapshot held


#: The command a metric records a run through: ``esoi run <component> --impl <name>`` (a configuration may change it). The name
#: may be a variant, ``base@key=value,key=value`` (see ``esoi.runtime.implementation_selection.variants``).
DEFAULT_METRIC_COMMAND = r"(?:esoi run|run\.py) (\w+) --impl (\w[\w@=-]*(?:[.,][\w@=-]+)*)"


def is_command(text: str, pattern: str = DEFAULT_METRIC_COMMAND) -> bool:
    """Whether a metric's command cell holds a command that records a run. Anything else (empty, ``none``, a test
    command that records nothing) leaves the solution a specification: a run is what measures it."""
    return bool(re.search(pattern, text or ""))


def ids(cell: str) -> List[str]:
    """The ``;``-separated entries of a cell, stripped, empties dropped."""
    return list(entries(cell or ""))


@lru_cache(maxsize=65536)
def entries(cell: str) -> Tuple[str, ...]:
    """The entries of one cell, split once for however many rules ask."""
    return tuple(part.strip() for part in cell.split(SEP) if part.strip())


def glob_source(pattern: str) -> str:
    """A path glob as regular expression text, without an end: ``*`` stays inside a path segment, ``**`` crosses segments, ``?`` is one character."""
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        elif pattern[i] == "?":
            out, i = out + "[^/]", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return out


@lru_cache(maxsize=4096)
def glob_re(pattern: str) -> "re.Pattern[str]":
    """``*`` stays inside a path segment, ``**`` crosses segments, ``?`` is one character."""
    return re.compile(glob_source(pattern) + r"\Z")


def repo_files(root: Path) -> List[str]:
    """Files git knows about (tracked, or untracked and not ignored); a folder that is not a git checkout is walked."""
    root = Path(root)
    done = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=root,
                          capture_output=True, text=True)
    if done.returncode == 0:
        return sorted(f for f in set(done.stdout.splitlines()) if not f.startswith(CACHE_PREFIX) and (root / f).is_file())
    found = []
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if path.is_file() and not (set(rel.parts) & SKIP_DIRS):
            found.append(rel.as_posix())
    return sorted(found)


def matching_files(files: List[str], pattern: str) -> List[str]:
    """The files a path glob matches, in the order given; worked out once in a snapshot for one list of files (held with the answer, so its identity stands for it)."""
    return once_per_snapshot(("files of a glob", id(files), pattern), lambda: (files, [f for f in files if glob_re(pattern).match(f)]))[1]


UNWRITTEN = re.compile(r"^\s*unconfirmed(?:, from the call)?:\s*(?:for [\w .']+? to confirm\.?\s*)?", re.I)


def written(text: str) -> str:
    """A cell without a leading ``unconfirmed:`` marker: a cell that holds only the marker is unwritten, and a generated page
    states finished truth only, so it leaves the marker out."""
    return UNWRITTEN.sub("", text or "")
