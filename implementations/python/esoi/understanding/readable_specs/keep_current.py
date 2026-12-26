"""The generated pages of a project that people carry out follow every write: ``following(config)`` goes around a command, and when a specification or a noted result is other than before, the pages that
show them are written again. So a new solution is on the page at once, and a remark that was taken back is gone from it, whichever command wrote it.

Only for a project without a package of code, so also for one that keeps a comparison of functions: its pages are few and written in a moment. One with a package writes them with ``esoi check --write-docs`` before a commit, as ``esoi check`` says. A page that a
person wrote or edited is never overwritten, and a project that has no generated page gets none."""
from __future__ import annotations

import contextlib
from pathlib import Path
from typing import Any, Dict, Iterator, Tuple

from esoi.structure.intent_registry import intents
from esoi.understanding.readable_specs import readme
from esoi.understanding.readable_specs.readme_view import GENERATED_NOTES




def state_of(config: Any) -> Dict[str, Tuple[int, int]]:
    """The date and size of every file the pages are written from."""
    files = [path for _, folder in intents.folders(config) for path in Path(folder).glob("*.csv")] + [Path(config.results_path)]
    return {str(p): (info.st_mtime_ns, info.st_size) for p in files if p.is_file() and (info := p.stat())}


def is_generated(path: Path) -> bool:
    return path.is_file() and path.read_text(encoding="utf-8").rstrip().endswith(GENERATED_NOTES)


def refresh(config: Any) -> None:
    """Write again each page that differs from what the specifications say now."""
    from esoi.structure.intent_registry import registry
    from esoi.understanding.specification_correction.interface import record_sync
    with intents.session():
        loaded = registry.load(config)
        for path, text in readme.pages(config, loaded):
            if (not path.exists() or is_generated(path)) and (not path.exists() or path.read_text(encoding="utf-8") != text):
                path.write_text(text, encoding="utf-8")
    record_sync.sync(config, lambda: registry.load(config), "write", say=lambda text: None)


@contextlib.contextmanager
def following(config: Any) -> Iterator[None]:
    """Around one command: the pages follow what it wrote, also when it was stopped halfway."""
    if config is None or config.package or config.package_dir or not config.intent_mode or not is_generated(config.structure / readme.FILE):
        yield
        return
    before = state_of(config)
    try:
        yield
    finally:
        if state_of(config) != before:
            with contextlib.suppress(OSError, ValueError, KeyError):   # specifications left unreadable are said by the command and by `esoi check`, not by a page
                refresh(config)
