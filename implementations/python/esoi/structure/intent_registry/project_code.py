"""Whether a project's own code may run, and what of the environment it gets.

Most commands read a project's files as text. Some import its code: a rule plugin, a selection table, a component's ``case_sources.py``, the entry
examples of rule S37. ``withheld_from(root)`` refuses all of that for a block, so a project you don't trust can be checked (``esoi check --no-code``):

* each place that would load project code asks ``withhold(what)`` first, and skips the part when the answer is True;
* an import that finds a file below the project's root is refused, whoever asks for it (the library and the running Python are not part of the project,
  also when they are installed inside it);
* variables that look like credentials are taken out of the environment, and git is told to start no file system monitor and no hook of the project.

``not_run()`` lists what was skipped, so a result never looks more complete than it is. ``without_credentials`` is the environment for a child process
that runs project code. It is not a sandbox: that code still has the user's files and network.
"""
from __future__ import annotations

import contextlib
import importlib.machinery
import os
import re
import sys
from pathlib import Path
from typing import Dict, Iterator, List, Mapping, Optional

LIBRARY = Path(__file__).resolve().parents[2]   # the esoi package folder
CREDENTIAL_NAME = re.compile(r"API_?KEY|ACCESS_?KEY|PRIVATE_?KEY|TOKEN|SECRET|PASSW|PASSPHRASE|CREDENTIAL|(?:^|_)(?:KEY|PAT|AUTH|DSN|COOKIE)(?:_|$)", re.IGNORECASE)
CREDENTIAL_VALUE = re.compile(r"^[a-z][a-z0-9+.-]*://[^/\s@]*:[^/\s@]+@", re.IGNORECASE)   # an address that carries a password, as DATABASE_URL does
GIT_SETTINGS = {"core.fsmonitor": "false", "core.hooksPath": os.devnull}   # settings of a repository that name a program git would start


class ProjectCodeWithheld(ImportError):
    """An import that would run the project's own code while it is withheld."""


def without_credentials(environ: Mapping[str, str]) -> Dict[str, str]:
    """``environ`` without the variables that look like a credential, by their name or by a password inside an address."""
    return {name: value for name, value in environ.items() if not (CREDENTIAL_NAME.search(name) or CREDENTIAL_VALUE.match(value))}


class Withheld:
    """The import finder in place while a project's code is withheld, and the list of what was skipped."""

    def __init__(self, root: Path):
        self.root = Path(root).resolve()
        self.outside = [LIBRARY, Path(sys.prefix).resolve(), Path(sys.base_prefix).resolve()]
        self.skipped: List[str] = []

    def skip(self, what: str) -> None:
        if what not in self.skipped:
            self.skipped.append(what)

    def holds(self, origin: str) -> bool:
        """Whether a module's file is the project's own."""
        path = Path(origin).resolve()
        return path.is_relative_to(self.root) and not any(path.is_relative_to(folder) for folder in self.outside)

    def find_spec(self, name: str, path=None, target=None):
        """Refuse a module found below the project's root, and leave every other one to the usual finders."""
        found = importlib.machinery.PathFinder.find_spec(name, path)
        if found is not None and found.origin and self.holds(found.origin):
            self.skip(f"the project's module {name}")
            raise ProjectCodeWithheld(f"{name} is the project's own code, which --no-code does not run")
        return None


class Current:
    """The guard in place in this process, if any (one for all threads, since a check uses several)."""
    guard: Optional[Withheld] = None


def withhold(what: str) -> bool:
    """Whether project code must not run now; ``what`` is then listed as skipped."""
    if Current.guard is None:
        return False
    Current.guard.skip(what)
    return True


def active() -> bool:
    return Current.guard is not None


def not_run() -> List[str]:
    """What was skipped so far, in order; empty when nothing is withheld."""
    return list(Current.guard.skipped) if Current.guard else []


def guarded_environment(environ: Mapping[str, str]) -> Dict[str, str]:
    """``environ`` without credentials, and with the git settings that would start a project's program turned off."""
    env = without_credentials(environ)
    count = int(env.get("GIT_CONFIG_COUNT") or 0)
    for at, (name, value) in enumerate(GIT_SETTINGS.items(), count):
        env.update({f"GIT_CONFIG_KEY_{at}": name, f"GIT_CONFIG_VALUE_{at}": value})
    env["GIT_CONFIG_COUNT"] = str(count + len(GIT_SETTINGS))
    return env


@contextlib.contextmanager
def withheld_from(root: Path) -> Iterator[Withheld]:
    """Run nothing of the project at ``root`` for the block; the environment and the import system are as before after it."""
    guard, before, saved = Withheld(root), Current.guard, dict(os.environ)
    wanted = guarded_environment(saved)
    for name in set(saved) - set(wanted):
        del os.environ[name]
    os.environ.update(wanted)
    sys.meta_path.insert(0, guard)
    Current.guard = guard
    try:
        yield guard
    finally:
        Current.guard = before
        sys.meta_path.remove(guard)
        os.environ.clear()
        os.environ.update(saved)
