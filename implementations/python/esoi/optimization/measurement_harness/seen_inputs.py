"""What a case read besides its input while it ran, so that its result is kept only while all of that is the same.

A result is pinned to the commit of the measured code, which says nothing about a data file, a database, the clock or a module kept elsewhere. So while a case runs, the files
it opens for reading, the folders it lists and the databases it opens are noted (``watching``, from Python's own audit events), with the modules of the project outside the measured code, each
with a digest of what it held (``Seen``). What has no digest, such as the clock, a network connection, another program or a package whose code isn't read, is noted in words (``varies``).

``still_holds`` compares them with what is there now. A case that called a model is run again only for a changed file or module: running it again costs money and its answer varies anyway."""
from __future__ import annotations

import contextlib
import hashlib
import os
import site
import sys
import sysconfig
import tempfile
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Set

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import own_code_paths
from esoi.runtime.implementation_selection.code_apart import project_modules
from esoi.structure.intent_registry.config import Config

INPUTS, VARIES = "inputs", "varies"     # the two parts a case's kept row gains
GONE = "gone"
KERNEL = ("/proc/", "/sys/", "/dev/")     # what the running system says about itself: it differs every time and is nobody's data
NOT_DATA = (".py", ".pyc", ".pyi", ".so", ".pyd", ".dylib")
UNSEEN = {"socket.connect": "a network connection", "subprocess.Popen": "another program", "os.system": "another program", "os.posix_spawn": "another program"}


class Seen:
    """What is noted while one case runs."""

    def __init__(self) -> None:
        self.read: Set[str] = set()
        self.written: Set[str] = set()
        self.chosen: Set[str] = set()    # code that was chosen by a setting or a call, such as the finder in use: the imports of the measured code don't name it
        self.varies = ""
        self.spends = ""      # what may have cost money: another machine was reached, or a model's command started
        self.inside: List["Seen"] = []   # what was noted apart while this one was watched too (``watching``)

    def take(self, other: "Seen") -> None:
        self.read |= other.read
        self.written |= other.written
        self.chosen |= other.chosen
        self.varies = self.varies or other.varies
        self.spends = self.spends or other.spends
        for one in other.inside:
            self.take(one)


WATCHED: List[Seen] = []    # the case that runs now, if any: Python keeps an audit hook for good, so the one hook looks here
HOOKED: List[bool] = []


def heard(event: str, args: tuple) -> None:
    """The audit hook: notes a file opened, a folder listed, a database opened or something no digest can hold, while a case is watched."""
    if not WATCHED:
        return
    seen = WATCHED[-1]
    if event in ("open", "sqlite3.connect", "os.listdir", "os.scandir"):
        name = args[0] if args else None
        name = os.fsdecode(name) if isinstance(name, (str, bytes)) else ""
        if not name or name == ":memory:":
            return
        mode, flags = (args[1], args[2]) if event == "open" and len(args) > 2 else ("r", 0)
        writes = any(c in mode for c in "wax+") if isinstance(mode, str) else bool((flags or 0) & (os.O_WRONLY | os.O_RDWR))
        (seen.written if writes else seen.read).add(os.path.abspath(name.removeprefix("file:").partition("?")[0]))
    elif event == "esoi.chosen_code":
        seen.chosen.add(args[0])
    elif event in UNSEEN:
        seen.varies = seen.varies or UNSEEN[event]
        seen.spends = seen.spends or costly(event, args)


def costly(event: str, args: tuple) -> str:
    """What may have cost money, in words: a connection to another machine, or the command of a model; blank for this machine and any other program."""
    if event == "socket.connect":
        address = args[1] if len(args) > 1 else None
        host = str(address[0]) if isinstance(address, tuple) and address else ""
        return "the network" if host and host != "localhost" and not host.startswith("127.") and host not in ("::1", "0.0.0.0") else ""
    from esoi.optimization.measurement_harness.offline_guard import MODEL_COMMANDS
    first = args[1] if event == "subprocess.Popen" and len(args) > 1 else args[0] if args else ""
    first = first if isinstance(first, (str, bytes)) else (list(first) or [""])[0] if isinstance(first, (list, tuple)) else ""
    command = os.path.basename((os.fsdecode(first).split() or [""])[0])
    return command if command in MODEL_COMMANDS else ""


@contextlib.contextmanager
def watching() -> Iterator[Seen]:
    if not HOOKED:
        sys.addaudithook(heard)
        HOOKED.append(True)
    seen = Seen()
    if WATCHED:
        WATCHED[-1].inside.append(seen)
    WATCHED.append(seen)
    try:
        yield seen
    finally:
        WATCHED.remove(seen)


def digest_of(path: Path) -> str:
    """A short digest of what a file holds, or of the names in a folder."""
    try:
        held = "\n".join(sorted(p.name for p in path.iterdir() if p.name != "__pycache__")).encode() if path.is_dir() else path.read_bytes()
    except OSError:
        return GONE
    return hashlib.sha256(held).hexdigest()[:16]


def installed() -> List[Path]:
    """Where Python and installed packages live, which no project's data does."""
    named = [sys.prefix, sys.base_prefix, *sysconfig.get_paths().values(), site.getusersitepackages()]
    return [Path(p).resolve() for p in dict.fromkeys(named) if p]


def of_the_system(path: Path) -> bool:
    """Whether a path is nobody's data: the running system's own files, or anything in a folder of cached copies."""
    return f"{path}/".startswith(KERNEL) or any("cache" in part.lower() for part in path.parts[:-1])


class Inputs:
    """Notes and compares the inputs of one arm's cases."""

    def __init__(self, config: Config, targets: List[Any]):
        self.config, self.root, self.targets = config, config.root.resolve(), [t for t in targets if t is not None]
        self.code = [(self.root / p).resolve() for p in [*(p for p in own_code_paths(config) if not p.startswith(":(")), config.evaluation_dir]]
        self.passing = [*installed(), Path(tempfile.gettempdir()).resolve(), Path(__file__).resolve().parents[2], (self.root / ".git")]
        self.logs = {(self.root / p).resolve() for p in config.written_by_runs}
        self.beside = [p for name in config.python_path if not (p := (self.root / name).resolve()).is_relative_to(self.root) and p != Path(__file__).resolve().parents[3]]      # code kept beside the project, which its own commits don't show
        self.static: Optional[str] = None
        self.placed: Dict[str, Optional[Path]] = {}      # the file of each module met, or None for one that is not of the project: asked at every case, and there are hundreds

    def counts(self, path: Path) -> bool:
        """Whether a path read while a case ran is an input: not Python's own, not a temporary file, not a log or cache, and not measured code, which the commit covers."""
        if of_the_system(path) or path in self.logs or not path.exists() or path.name in (".esoi_cache", "__pycache__"):
            return False
        if not path.is_relative_to(self.root) and any(path.is_relative_to(p) for p in self.passing):
            return False
        if any(path.is_relative_to(p) for p in self.passing if p.is_relative_to(self.root)):
            return False
        if path.is_dir():
            return not any(path == p or path.is_relative_to(p) for p in self.code) and not any(path.glob("*.py"))
        return path.is_file() and path.suffix not in NOT_DATA

    def modules(self) -> List[Path]:
        """The files of the loaded modules that belong to the project or stand beside it, outside the measured code."""
        names = {name for module in [*sys.modules.values(), *project_modules()] if isinstance(name := getattr(module, "__file__", None), str)}
        for name in names - self.placed.keys():
            path = Path(name).resolve()
            mine = path.suffix == ".py" and "site-packages" not in path.parts and (path.is_relative_to(self.root) or any(path.is_relative_to(p) for p in self.beside)) and not any(
                path.is_relative_to(p) for p in [*self.code, *(p for p in self.passing if p != self.root and p.is_relative_to(self.root))])
            self.placed[name] = path if mine else None
        return [path for name in names if (path := self.placed[name]) is not None]

    def noted(self, seen: Seen) -> Dict[str, Any]:
        """The two parts to keep with a case's row: the digests of what it read, by path from the project's root, and what may vary with no digest."""
        chosen = {p for name in seen.chosen if name and (p := Path(name).resolve()).is_relative_to(self.root) and "site-packages" not in p.parts}
        files = sorted({p for name in seen.read - seen.written if self.counts(p := Path(name).resolve())} | set(self.modules()) | chosen)
        return {INPUTS: {os.path.relpath(p, self.root): digest_of(p) for p in files}, VARIES: seen.varies or self.varying(bool(files))}

    def varying(self, read_files: bool = True) -> str:
        """The first thing the arm's code uses that can differ the next time and that no digest shows, read from the code; files and databases are left out where they were seen."""
        if self.static is None:
            self.static = next((why for target in self.targets if (why := self.why_of(target))), "")
        return "" if read_files and self.static.startswith(("files", "a database")) else self.static

    def why_of(self, target: Any) -> str:
        import inspect
        from esoi.runtime.implementation_selection.settings import varying
        package = (self.config.package or "").split(".")[0]
        held = [v for v in vars(target).values() if getattr(v, "__module__", "").split(".")[0] == package and package] if inspect.ismodule(target) else [target]   # a wrapper: what it takes from the package
        for one in map(inspect.unwrap, held):
            if not (inspect.isfunction(one) or inspect.isclass(one)):
                continue
            try:
                why = varying(one)
            except Exception:   # code that can't be read says nothing here; what it opens is still seen while it runs
                continue
            if why.startswith(("the clock", "random numbers", "the network", "another program", "a database", "files")) or (
                    why.startswith("another package, ") and why.removeprefix("another package, ").split(" ")[0] not in (package, "esoi")):
                return why
        return ""

    def still_holds(self, kept: Dict[str, Any]) -> bool:
        """Whether a kept row still describes what the case would read now. A row from before inputs were noted holds only where the code reads nothing that varies."""
        paid = bool(kept.get("calls"))
        if INPUTS not in kept:
            why = self.varying(False)
            return not (why.startswith(("files", "a database")) if paid else why)
        if kept.get(VARIES) and not paid:
            return False
        held_files = ((Path(os.path.normpath(self.root / name)), held) for name, held in (kept.get(INPUTS) or {}).items())
        return all(digest_of(path) == held for path, held in held_files if not of_the_system(path))
