"""Keep each screen's rating beside what it was a rating of, and say whether a change may go in.

A project keeps one folder of screens. ``<id>.json`` is a screen as its maker states it: ``person``, ``purpose`` and ``opened_by`` (the brief), ``rules``, ``files`` (the files that draw it, as path patterns;
``<file>.json#a.b`` is one part of a file of words) and how to take its pictures. ``ratings/<id>.json`` is written by whoever ran the rating. ``settings.json`` says what counts as drawing in this project:

* ``draws``: a pattern; a line of code that matches it changes what is seen. Only those lines are compared, so a change of logic alone needs no new rating;
* ``redraws``: how many such lines a change to a file no screen covers may touch before that file has to be covered. A new file that draws has to be covered from the start.

A rating counts while the brief and every line that draws are what they were when it was given. No model is called here, so a commit hook can ask it. Standard library and git only."""
from __future__ import annotations

import collections
import hashlib
import json
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.understanding.spec_search.standards_nav import matches

Read = Callable[[str], str]          # a path in the repository to its text, "" when it is not there
SETTINGS, RATINGS = "settings.json", "ratings"
BRIEF = ("person", "purpose", "opened_by", "rules")


@dataclass(frozen=True)
class Screen:
    id: str
    stated: Mapping[str, Any]
    rating: Optional[Mapping[str, Any]] = None

    @property
    def files(self) -> Tuple[str, ...]:
        return tuple(self.stated.get("files") or ())

    def covers(self, path: str) -> bool:
        return matches(path, tuple(f.split("#")[0] for f in self.files))


@dataclass(frozen=True)
class Folder:
    """The screens of one project, as they are in the working tree."""
    root: Path
    path: str
    draws: "re.Pattern[str]"
    redraws: int
    screens: Tuple[Screen, ...] = field(default_factory=tuple)


def git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ""


def reader(root: Path, at: Optional[str]) -> Read:
    """Reads a file as it is at a commit, in the index (``""``), or in the working tree (``None``)."""
    if at is None:
        return lambda path: (root / path).read_text(encoding="utf-8", errors="replace") if (root / path).is_file() else ""
    return lambda path: git(root, "show", f"{at}:{path}")


def load(root: Path, path: str, read: Optional[Read] = None) -> Folder:
    """The folder as ``read`` sees it (the working tree by default). A commit is judged by the records that go in with it, so the hook reads the index."""
    read = read or reader(root, None)
    settings = json.loads(read(f"{path}/{SETTINGS}") or "{}")
    names = {p.stem for p in (root / path).glob("*.json")} - {Path(SETTINGS).stem}
    screens = []
    for name in sorted(names):
        stated = read(f"{path}/{name}.json")
        if stated:
            rating = read(f"{path}/{RATINGS}/{name}.json")
            screens.append(Screen(name, json.loads(stated), json.loads(rating) if rating else None))
    return Folder(root, path, re.compile(settings.get("draws") or r"\S"), int(settings.get("redraws", 1)), tuple(screens))


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def drawing(folder: Folder, path: str, text: str) -> List[str]:
    """The lines of a file that change what is seen, without their indentation. Every line of a file of words counts."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines if path.endswith(".json") else [line for line in lines if folder.draws.search(line)]


def part(text: str, key: str) -> str:
    """One part of a JSON file, by its dotted key, as text that does not change with formatting."""
    try:
        value = json.loads(text)
        for step in key.split(".") if key else []:
            value = value[step]
    except (ValueError, KeyError, TypeError):
        return ""
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def drawn(folder: Folder, screen: Screen, read: Read, paths: Sequence[str]) -> Dict[str, str]:
    """``{file or part of a file: digest of what it draws}`` for the files of a screen, of those in ``paths``."""
    out: Dict[str, str] = {}
    for pattern in screen.files:
        name, _, key = pattern.partition("#")
        for path in sorted(p for p in paths if matches(p, (name,))):
            text = read(path)
            if key:
                out[pattern] = digest(part(text, key))
            elif text:
                out[path] = digest("\n".join(drawing(folder, path, text)))
    return out


def brief_of(screen: Screen) -> str:
    return digest(json.dumps({k: screen.stated.get(k) or "" for k in BRIEF}, sort_keys=True))


def listing(root: Path) -> List[str]:
    return git(root, "ls-files", "--cached", "--others", "--exclude-standard").splitlines()


def keep(folder: Folder, screen: Screen, found: Mapping[str, Any], pictures: Mapping[str, str], **about: Any) -> Path:
    """Write the rating of a screen as it now is in the working tree. ``pictures``: ``{label: digest}`` of what was looked at. ``about``: the model, the date, the readings."""
    target = folder.root / folder.path / RATINGS / f"{screen.id}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    kept = {**about, "brief": brief_of(screen), "drawn": drawn(folder, screen, reader(folder.root, None), listing(folder.root)), "pictures": dict(pictures), **found}
    target.write_text(json.dumps(kept, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return target


def standing(folder: Folder, screen: Screen, read: Read, paths: Sequence[str]) -> str:
    """``""`` when a current rating passes the screen, else why not, for those of its files that are in ``paths``."""
    if screen.rating is None:
        return "has never been rated"
    if screen.rating.get("brief") != brief_of(screen):
        return "was rated against another brief"
    held = screen.rating.get("drawn") or {}
    moved = [name for name, now in drawn(folder, screen, read, paths).items() if held.get(name) != now]
    if moved:
        return f"was rated before this change to {', '.join(moved[:3])}{' and others' if len(moved) > 3 else ''}"
    if not screen.rating.get("passed"):
        return f"was refused: {'; '.join(screen.rating.get('mend') or [])[:400] or screen.rating.get('why', '')}"
    return ""


def redrawn(folder: Folder, path: str, before: str, after: str) -> int:
    """How many lines that draw were added or taken away."""
    old, new = (collections.Counter(drawing(folder, path, text)) for text in (before, after))
    return sum(((old - new) + (new - old)).values())


def findings(folder: Folder, changed: Sequence[str], before: Read, after: Read) -> List[Tuple[str, str]]:
    """``(file, what is missing)`` for each changed file whose screen has no current passing rating, or that draws a new design no screen covers. One finding for each screen. ``changed`` holds the
    files under the folder's care; a file that is removed, or whose drawing did not change, asks for nothing."""
    out: List[Tuple[str, str]] = []
    told = set()
    for path in changed:
        was, now = before(path), after(path)
        lines = redrawn(folder, path, was, now) if now else 0
        if not lines:
            continue
        owners = [s for s in folder.screens if s.covers(path)]
        for screen in owners:
            parts = [f for f in screen.files if f.split("#")[0] == path and "#" in f]
            if parts and all(part(was, p.partition("#")[2]) == part(now, p.partition("#")[2]) for p in parts):
                continue
            why = "" if screen.id in told else standing(folder, screen, after, [path])
            if why:
                told.add(screen.id)
                out.append((path, f"the screen {screen.id} {why}"))
        if not owners and not path.endswith(".json") and (not was or lines >= folder.redraws):
            out.append((path, f"it {'is new and draws' if not was else f'redraws {lines} lines'}, and no screen in {folder.path} covers it"))
    return out


def between(root: Path, path: str, scope: Sequence[str], base: str, at: Optional[str] = "") -> List[Tuple[str, str]]:
    """The findings of everything that changed from ``base`` to ``at`` (the index by default, ``HEAD`` for a release, ``None`` for the working tree), in the files ``scope`` names."""
    against = [] if at is None else ["--cached"] if at == "" else [at]
    names = git(root, "diff", "--name-only", "--diff-filter=ACMR", *([against[0], base] if at == "" else [base, *against])).splitlines()
    if at is None:
        names += [n for n in git(root, "ls-files", "--others", "--exclude-standard").splitlines() if n not in names]
    changed = [n for n in names if matches(n, tuple(scope))]
    return findings(load(root, path, reader(root, at)), changed, reader(root, base), reader(root, at)) if changed else []


def outstanding(root: Path, path: str, scope: Sequence[str]) -> List[Tuple[str, str]]:
    """The tracked list: ``(screen or file, what is missing)`` for every screen with no current passing rating now, and every new design no screen covers, since the commit that brought the folder in.
    Derived from the records and the history, so nothing has to be kept up by hand and nothing is blocked to keep it true."""
    began = git(root, "log", "--diff-filter=A", "--format=%H", "-1", "HEAD", "--", f"{path}/{SETTINGS}").strip()
    folder, paths = load(root, path), listing(root)
    out = [(f"screen {s.id}", why) for s in folder.screens if (why := standing(folder, s, reader(root, None), paths))]
    return out + [(file, why) for file, why in between(root, path, scope, began or "HEAD", None) if not why.startswith("the screen ")]
