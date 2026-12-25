"""Which Python package of a project holds its code, for a project whose configuration names none yet: esoi reads what code declares only in the package ``esoi.toml`` names."""
from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specify_from_code import declarations
from esoi.structure.intent_registry.tables import SKIP_DIRS

NOT_THE_PACKAGE = SKIP_DIRS | {"tests", "test", "docs", "examples", "evaluation", "scripts"}


def packages(root: Path) -> List[Tuple[str, str]]:
    """``(name, folder)`` of each Python package at the top of the project or in ``src/``."""
    found = []
    for base in ("", "src/"):
        if (root / base).is_dir():
            found += [(at.name, base + at.name) for at in sorted((root / base).iterdir()) if at.name not in NOT_THE_PACKAGE and (at / "__init__.py").is_file()]
    return found


def package_setting(root: Path, name: str) -> str:
    """The lines of ``esoi.toml`` that name the package ``name``, with its folder when that is not the name itself."""
    folder = next((folder for found, folder in packages(root) if found == name), name)
    return f'package = "{name}"' + (f'\npackage_dir = "{folder}"' if folder != name else "")


def declares(root: Path, folder: str) -> str:
    """The first file of a package that declares a solution or an implementation, or empty."""
    for path in sorted((root / folder).rglob("*.py")):
        if SKIP_DIRS & set(path.relative_to(root).parts):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if "esoi" not in text or not any(word in text for word in ("solution(", "implementation(", "register(")):
            continue
        out = declarations.Declared()
        declarations.scan_file(path.relative_to(root).as_posix(), text, out)
        if out.solutions or out.implementations:
            return path.relative_to(root).as_posix()
    return ""


def not_read_yet(config: Config) -> str:
    """The note for a project whose code declares solutions that esoi can't see, because the configuration names no package; empty otherwise."""
    return how_to_name_it(config, only_declared=True)


def how_to_name_it(config: Config, only_declared: bool = False) -> str:
    """What to add to ``esoi.toml`` when the project has a Python package and the configuration names none; empty otherwise. ``only_declared``: only when its
    code declares something, which esoi can't see yet."""
    if config.has_code:
        return ""
    for name, folder in packages(config.root):
        file = declares(config.root, folder)
        if file or not only_declared:
            setting = package_setting(config.root, name).replace("\n", "\n  ")
            why = f"The code in {file} declares solutions that esoi doesn't read yet." if file else "If it is code, esoi has to know your package."
            return f"{why} Add this to esoi.toml, above any [table], then run `esoi specs sync`:\n  {setting}"
    return ""
