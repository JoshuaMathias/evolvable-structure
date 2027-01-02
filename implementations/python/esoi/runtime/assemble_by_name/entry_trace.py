"""What each example of an entry check rests on, so that a check after a change runs again only the examples the change can reach (rule S37).

While an id's example runs, Python reports every function of the project it starts (``sys.monitoring``, Python 3.12 or later; nothing is recorded before that, and every example then runs
each time). Each id gets the functions that ran, the project's source files and documents it read as data, the modules it loaded and the solutions it built. Three things keep
an answer from hiding what it rests on:

* An answer handed over within the check (``build_parts.share_entry``) carries what its first caller recorded (``part`` and ``again``).
* A function that ran and once called another is taken to rest on that one, even when a value it remembered spared the call this time (``CALLED``); so is one that names a
  decorated function, since a decorator may remember for it (``named_by``).
* What runs while a module loads counts for every id (``LOADING``), because a module loads once for all of them.

Who reads this decides what a change reaches: ``esoi.structure.structure_check.rules.entry_reuse``."""
from __future__ import annotations

import importlib
import importlib.util
import inspect
import os
import sys
from contextlib import contextmanager, suppress
from pathlib import Path
from types import CodeType
from typing import Any, Dict, Iterable, Iterator, List, Optional, Set, Tuple

from esoi.structure.intent_registry import kept_facts

Place = Tuple[str, str]   # (source file, the function or method in it that holds the code: ``Card.render``)
TOOL = "esoi entry check"
AS_DATA = (".py", ".md")   # files whose readers are recorded; every other file counts for every id
READS_SOURCE_AS_CODE = {"importlib._bootstrap_external", "linecache", "inspect", "tokenize",   # the modules that read a file to load, show or look up code
                        "esoi.optimization.leaderboard.lock_evidence"}   # and the one that asks whether a result still counts: the lock shows its verdict, and no example rests on it


HAND_ON = {("build_parts.py", "share_entry"), ("build_parts.py", "construct"), ("running_system.py", "bound"), ("entry.py", "call_entry"), ("tables.py", "once_per_snapshot"), ("kept_facts.py", "kept"),
           ("kept_facts.py", "of_file")}   # functions that only call what they are handed: what they start belongs to whoever asked, or every id would rest on what any id did through them


class Record:
    """What one stretch of work rested on."""

    def __init__(self) -> None:
        self.ran: Set[Place] = set()
        self.read: Set[str] = set()
        self.solutions: Set[str] = set()

    def add(self, other: "Record") -> None:
        self.ran |= other.ran
        self.read |= other.read
        self.solutions |= other.solutions


ROOTS: List[str] = []   # while a trace is on: the package folder, whose code is recorded, and the project folder, from which files are named
RECORDS: List[Record] = []   # the records being filled, the innermost last
PARTS: Dict[Any, Record] = {}   # what each shared answer rested on
CALLED: Dict[Place, Set[Place]] = {}   # a function -> the functions it was seen to call
READ_BY: Dict[Place, Set[str]] = {}   # a function -> the files it was seen to read
MENTIONED: Dict[Place, Set[str]] = {}   # a function -> the names its code mentions
IMPORTED: Dict[str, Set[str]] = {}   # a file -> the modules its code imported by a name it worked out (``importlib.import_module``)
LOADING: Set[Place] = set()   # functions that ran while a module was being loaded
PLACES: Dict[CodeType, Place] = {}
SUSPENDED = [0]
HOOKED = [False]


def available() -> bool:
    return hasattr(sys, "monitoring")


def place_of(code: CodeType) -> Place:
    """The file and the outermost function or method around a piece of code (a nested function belongs to the one it is written in)."""
    if code not in PLACES:
        PLACES[code] = (code.co_filename, code.co_qualname.split(".<locals>")[0])
    return PLACES[code]


def is_module(code: CodeType) -> bool:
    return code.co_name == "<module>"


def caller(frame: Any) -> Optional[Place]:
    """The project's function that called the one in ``frame``, through nothing but Python's own library and what only hands calls on (``HAND_ON``)."""
    here = frame.f_back
    while here is not None:
        name = here.f_code.co_filename
        if name.startswith(ROOTS[0]):
            if is_module(here.f_code):
                return None
            place = place_of(here.f_code)
            if (os.path.basename(place[0]), place[1]) not in HAND_ON:
                return place
        elif "esoi" in name and here.f_globals.get("__name__", "").startswith("esoi."):
            return None   # called by the library, for whichever id is running
        here = here.f_back
    return None


def while_loading(frame: Any) -> bool:
    """Whether a module of the project is being loaded. The program that was started (``__main__``) is a module too, and it is at the bottom of every call."""
    here = frame
    while here is not None:
        if is_module(here.f_code) and here.f_code.co_filename.startswith(ROOTS[0]) and here.f_globals.get("__name__") != "__main__":
            return True
        here = here.f_back
    return False


def started(code: CodeType, offset: int) -> Any:
    """Called when a function starts, the first time in a record (``recording`` has Python report every function again)."""
    if code is IMPORT_MODULE and ROOTS:
        return note_import(inspect.currentframe().f_back)
    if not ROOTS or not code.co_filename.startswith(ROOTS[0]) or is_module(code):
        return sys.monitoring.DISABLE
    frame = inspect.currentframe().f_back
    place = place_of(code)
    MENTIONED.setdefault(place, set()).update(code.co_names)
    if while_loading(frame):
        LOADING.add(place)
    elif RECORDS and not SUSPENDED[0]:
        RECORDS[-1].ran.add(place)
    else:
        return sys.monitoring.DISABLE
    if (above := caller(frame)) is not None and above != place:
        CALLED.setdefault(above, set()).add(place)
    return sys.monitoring.DISABLE


IMPORT_MODULE = importlib.import_module.__code__


def note_import(frame: Any) -> None:
    """A module imported by name, for the file whose code asks: reading that file doesn't show it."""
    asker = frame.f_back.f_code.co_filename if frame.f_back is not None else ""
    name, package = frame.f_locals.get("name"), frame.f_locals.get("package")
    if asker.startswith(ROOTS[0]) and isinstance(name, str):
        with suppress(ImportError, ValueError, TypeError):    # the import itself raises it
            IMPORTED.setdefault(asker, set()).add(importlib.util.resolve_name(name, package) if name.startswith(".") else name)


def heard(event: str, args: Tuple[Any, ...]) -> None:
    """The audit hook: a file of the project opened as data, or a program started."""
    if not ROOTS or not RECORDS or event not in ("open", "subprocess.Popen"):
        return
    if event == "open":
        path = args[0]
        if not isinstance(path, (str, bytes, os.PathLike)):
            return
        name = os.path.abspath(os.fsdecode(path))
        if not name.endswith(AS_DATA) or not name.startswith(ROOTS[1]):
            return
    else:
        name = "*"   # a program (git) may read any file
    frame = inspect.currentframe().f_back
    here, reader = frame, None
    while here is not None:
        if here.f_globals.get("__name__") in READS_SOURCE_AS_CODE or here.f_code.co_filename.startswith("<frozen importlib"):
            return
        if reader is None and here.f_code.co_filename.startswith(ROOTS[0]) and not is_module(here.f_code):
            reader = place_of(here.f_code)
        here = here.f_back
    if while_loading(frame):
        READ_BY.setdefault(("", ""), set()).add(name)   # read while a module loads: it counts for every id
        return
    RECORDS[-1].read.add(name)
    if reader is not None:
        READ_BY.setdefault(reader, set()).add(name)


def served(made_by: Iterable[str]) -> None:
    """An answer kept from an earlier run was used: the id rests on the code that works it out."""
    if RECORDS and ROOTS:
        RECORDS[-1].read |= {name for name in map(os.path.abspath, made_by) if name.startswith(ROOTS[1])}


def start(root: Path, package: Path) -> bool:
    """Record what the code of the ``package`` folder of the project at ``root`` does from here on. False when this Python can't tell."""
    if not available():
        return False
    ROOTS[:] = [str(Path(package).resolve()) + os.sep, str(Path(root).resolve()) + os.sep]
    for tool in range(6):
        if sys.monitoring.get_tool(tool) == TOOL:
            break
        if sys.monitoring.get_tool(tool) is None:
            sys.monitoring.use_tool_id(tool, TOOL)
            sys.monitoring.register_callback(tool, sys.monitoring.events.PY_START, started)
            break
    else:
        ROOTS.clear()
        return False
    sys.monitoring.set_events(tool, sys.monitoring.events.PY_START)
    if served not in kept_facts.SERVED:
        kept_facts.SERVED.append(served)
    if not HOOKED[0]:
        sys.addaudithook(heard)
        HOOKED[0] = True
    return True


def stop() -> None:
    """End the trace and forget what it recorded."""
    if available():
        for tool in range(6):
            if sys.monitoring.get_tool(tool) == TOOL:
                sys.monitoring.set_events(tool, 0)
                sys.monitoring.free_tool_id(tool)
    ROOTS.clear()
    if served in kept_facts.SERVED:
        kept_facts.SERVED.remove(served)
    for held in (RECORDS, PARTS, CALLED, READ_BY, MENTIONED, IMPORTED, LOADING, PLACES):
        held.clear()


@contextmanager
def recording() -> Iterator[Record]:
    """Everything done in the block goes to one record, and to the record around it."""
    record = Record()
    if not ROOTS:
        yield record
        return
    RECORDS.append(record)
    sys.monitoring.restart_events()   # a function seen before is reported again
    try:
        yield record
    finally:
        RECORDS.remove(record)
        if RECORDS:
            RECORDS[-1].add(record)


@contextmanager
def part(key: Any) -> Iterator[None]:
    """The work of a shared answer: ``again(key)`` says later that the answer was used once more."""
    if not ROOTS:
        yield
        return
    with recording() as record:
        PARTS[key] = record
        yield


def again(key: Any) -> None:
    if RECORDS and key in PARTS:
        RECORDS[-1].add(PARTS[key])


@contextmanager
def apart() -> Iterator[None]:
    """Work done once for every id, whose outcome for one id is recorded elsewhere."""
    SUSPENDED[0] += 1
    try:
        yield
    finally:
        SUSPENDED[0] -= 1
        if RECORDS and not SUSPENDED[0]:
            sys.monitoring.restart_events()   # what ran in the block may run again for the id


def built(solution_id: str) -> None:
    """The id that runs rests on this solution, on whichever implementation."""
    if RECORDS and not SUSPENDED[0]:
        RECORDS[-1].solutions.add(solution_id)


def looked_at(code: Iterable[Any]) -> None:
    """The functions and classes whose code was read to find what an implementation needs (``needs_by_call``)."""
    if not RECORDS or SUSPENDED[0]:
        return
    for one in code:
        module = sys.modules.get(getattr(one, "__module__", "") or "")
        file = getattr(module, "__file__", None) or ""
        if file.startswith(ROOTS[0]):
            RECORDS[-1].ran.add((file, one.__qualname__.split(".<locals>")[0]))


def rested_on(record: Record) -> Dict[str, Any]:
    """A record as JSON data, with what the functions in it were seen to call or read added: ``{"ran": {file: [functions]}, "read": [files], "solutions": [ids]}``, files from the root."""
    by_name: Dict[str, Set[Place]] = {}
    for place in MENTIONED:
        by_name.setdefault(place[1].rsplit(".", 1)[-1], set()).add(place)
    ran, read = set(record.ran), set(record.read)
    todo = list(ran)
    while todo:
        one = todo.pop()
        read |= READ_BY.get(one, set())
        for other in CALLED.get(one, set()) | named_by(one, by_name):
            if other not in ran:
                ran.add(other)
                todo.append(other)
    return {"ran": grouped(ran), "read": sorted({below_root(name) for name in read | READ_BY.get(("", ""), set())}), "solutions": sorted(record.solutions)}


def named_by(place: Place, by_name: Dict[str, Set[Place]]) -> Set[Place]:
    """The decorated functions whose name the code of ``place`` mentions: one of them may have answered from what it remembers, without running."""
    return {other for name in MENTIONED.get(place, set()) for other in by_name.get(name, set()) if other in REMEMBERS}


REMEMBERS: Set[Place] = set()   # the project's functions that carry a decorator which may remember answers (``note_decorated``)


def note_decorated() -> None:
    """Find the functions of the loaded modules that a decorator stands in for (``functools.lru_cache`` and any other wrapper)."""
    REMEMBERS.clear()
    for module in list(sys.modules.values()):
        if not (getattr(module, "__file__", None) or "").startswith(ROOTS[0] if ROOTS else "\0"):
            continue
        for held in list(vars(module).values()):
            for one in (held, *(vars(held).values() if isinstance(held, type) else ())):
                inner = getattr(one, "__wrapped__", None) or getattr(one, "func", None)   # ``func`` is what a cached property holds
                code = getattr(inner, "__code__", None)
                if isinstance(code, CodeType):
                    REMEMBERS.add(place_of(code))


def grouped(places: Iterable[Place]) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for file, function in sorted(places):
        out.setdefault(below_root(file), []).append(function)
    return out


def below_root(name: str) -> str:
    return Path(name[len(ROOTS[1]):]).as_posix() if ROOTS and name.startswith(ROOTS[1]) else name


def loaded() -> Dict[str, Any]:
    """What loading the project did: the functions that ran meanwhile, the files of the modules that are loaded now, and what each file imported by a name it worked out."""
    by_name = {file: {held for name in names if (held := getattr(sys.modules.get(name), "__file__", None) or "").startswith(ROOTS[0])} for file, names in IMPORTED.items()}
    files = {getattr(module, "__file__", None) or "" for module in list(sys.modules.values())}
    return {"ran": grouped(LOADING), "files": sorted(below_root(name) for name in files if ROOTS and name.startswith(ROOTS[0])),
            "imports": {below_root(file): sorted(map(below_root, found)) for file, found in by_name.items() if found}}
