"""A function loaded from its file, apart from every other one: ``function_at("old/wards.py", "by_rules")``.

Python keeps one module per name, so of ``old/wards.py`` and ``new/wards.py`` the second import would return the first, and so would the helpers that lie beside each. Here each file has a world of its own: the
modules it imported from the project, its import path, its working folder and its environment variables. They are in place while one of its functions runs, and out of the way otherwise. What Python and
installed packages provide is shared. Nothing keeps a function from ending the process at once (``os._exit``)."""
from __future__ import annotations

import contextlib
import functools
import importlib
import importlib.util
import os
import re
import site
import sys
import sysconfig
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional

NEVER_ANOTHER = ("esoi", "__main__")      # modules that are running, whatever lies beside the file


def shared_places() -> List[Path]:
    """Where Python, installed packages and this package live."""
    named = [sys.prefix, sys.base_prefix, *sysconfig.get_paths().values(), site.getusersitepackages(), str(Path(__file__).parents[2])]
    return [Path(p).resolve() for p in dict.fromkeys(named) if p]


def files_of(module: Any) -> List[str]:
    """The file of a module, or the folders of one that is only a folder."""
    name = getattr(module, "__file__", None)
    return [name] if isinstance(name, str) else [p for p in getattr(module, "__path__", None) or [] if isinstance(p, str)]


class World:
    """What one file, and what it imports, sees of Python."""

    def __init__(self, folder: Path):
        self.folder, self.shared = folder, shared_places()
        self.modules: Dict[str, Any] = {}
        self.path: Optional[List[str]] = None
        self.place, self.environ = "", {}
        self.names = {p.stem for p in folder.glob("*.py")} | {p.parent.name for p in folder.glob("*/__init__.py")}
        self.names -= set(NEVER_ANOTHER)

    def own(self, module: Any) -> bool:
        """Whether a module comes from the project, and not from Python or an installed package."""
        found = files_of(module)
        return bool(found) and not any(Path(found[0]).resolve().is_relative_to(p) for p in self.shared)

    @contextlib.contextmanager
    def entered(self) -> Iterator[None]:
        """This world in place of the one outside, which comes back afterwards."""
        before, path, place, environ = dict(sys.modules), list(sys.path), os.getcwd(), dict(os.environ)
        for name in [n for n in sys.modules if n.partition(".")[0] in self.names]:
            del sys.modules[name]
        sys.modules.update(self.modules)
        sys.path[:] = self.path or [str(self.folder), *path, place]
        if self.path is not None:
            back_to(self.place, self.environ)
        importlib.invalidate_caches()
        try:
            yield
        finally:
            for name, module in list(sys.modules.items()):
                if before.get(name) is not module and (name in self.modules or self.own(module)):
                    self.modules[name] = module
                    del sys.modules[name]
            sys.modules.update(before)
            self.path, self.place, self.environ = list(sys.path), os.getcwd(), dict(os.environ)
            sys.path[:] = path
            back_to(place, environ)


def back_to(place: str, environ: Dict[str, str]) -> None:
    """Set the working folder and the environment variables, where they differ."""
    if os.getcwd() != place:
        os.chdir(place)
    if dict(os.environ) != environ:
        os.environ.clear()
        os.environ.update(environ)


class Loaded:
    """One file that was loaded, in its own world."""

    def __init__(self, file: Path):
        inside = []      # the packages the file lies in, whose code may be imported from it by their names
        folder = file.parent
        while (folder / "__init__.py").is_file():
            inside.insert(0, folder.name)
            folder = folder.parent
        self.world = World(folder)
        name = ".".join([*inside, re.sub(r"\W", "_", file.stem)])
        with self.world.entered():
            if inside:
                importlib.import_module(".".join(inside))
            spec = importlib.util.spec_from_file_location(name, file)
            self.module = sys.modules[name] = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(self.module)
            self.module = sys.modules.get(name, self.module)


LOADED: Dict[Path, Loaded] = {}


def project_modules() -> List[Any]:
    """Every module of a project that was loaded this way."""
    return [module for loaded in LOADED.values() for module in loaded.world.modules.values()]


def function_at(file: Any, name: str) -> Optional[Callable]:
    """The function ``name`` of a Python file, which runs in the world of that file; None when the file has none. Whatever the file raises while it is loaded is raised."""
    path = Path(file).resolve()
    if path not in LOADED:
        LOADED[path] = Loaded(path)
    loaded = LOADED[path]
    found = getattr(loaded.module, name, None)
    if not callable(found):
        return None

    @functools.wraps(found, updated=())
    def runs(*args: Any, **named: Any) -> Any:
        with loaded.world.entered():
            return found(*args, **named)
    return runs
