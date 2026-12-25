"""Start states of the scenarios, as data: ``KINDS`` names each fixture and what it is. ``build(kind)`` makes a fresh folder under the temp location
(``ESOI_FIXTURE_DIR`` when set) with an ``esoi.toml``, so the real ``esoi`` commands run there; ``repo`` is this repository itself and builds nothing."""
import atexit
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KINDS = {
    "repo": "this repository itself, with its own intent and its specifications",
    "empty": "a folder with esoi configured and no intent at all: a person who has stated nothing yet",
    "intent-only": "a folder with one intent (a name and a vision) and no problems, ideals, solutions, implementations or metrics",
    "scaffold": "a small populated intent made by `esoi init --example`: one solution, two implementations, one metric, no recorded result",
    "scaffold-run": "the scaffold with both implementations run and recorded, so the leaderboard shows one ahead of the other",
}
INTENT_HEADER = "intent_id,name,vision_statement,opportunities,owner,background,solution_coherence,solution_diagram,implements\n"


def esoi(folder: Path, *args: str) -> None:
    subprocess.run([sys.executable, "-m", "esoi", *args], cwd=folder, check=True, capture_output=True, text=True)


REPO = Path(__file__).resolve().parents[5]   # this repository: a check never runs against it


def fresh_folder(name: str) -> Path:
    """A new folder in the temp location, removed when this program ends: a copy of the repository is about two thousand files, and a hundred left behind fill a machine's temp disk.
    In ``ESOI_FIXTURE_DIR`` it stays, since whoever names a place wants to look at it."""
    place = os.environ.get("ESOI_FIXTURE_DIR") or None
    folder = Path(tempfile.mkdtemp(prefix=f"esoi-{name}-", dir=place))
    if place is None:
        atexit.register(shutil.rmtree, folder, ignore_errors=True)
    return folder


def copy_of_repo() -> Path:
    """A fresh copy of what the repository's own commands read (its specifications, configuration, docs and evaluation folder), so a check that writes changes the copy, never the repository."""
    folder = fresh_folder("repo-copy")
    skip = shutil.ignore_patterns(".git", "__pycache__", ".esoi_cache", "node_modules", "*.pyc", "trials", "tests")
    for rel in ("esoi", "docs", "implementations/python/esoi", "implementations/python/evaluation"):
        shutil.copytree(REPO / rel, folder / rel, ignore=skip)
    for name in ("esoi.toml", "README.md"):
        if (REPO / name).is_file():
            shutil.copy2(REPO / name, folder / name)
    return folder


def build(kind: str) -> Path:
    """A new folder holding the start state ``kind``; raises ``ValueError`` for an unknown kind."""
    if kind not in KINDS:
        raise ValueError(f"unknown start state {kind!r}; known: {', '.join(KINDS)}")
    if kind == "repo":
        return copy_of_repo()
    folder = fresh_folder(kind)
    if kind in ("empty", "intent-only"):
        (folder / "esoi").mkdir()
        (folder / "esoi.toml").write_text('package = "fixture"\nrecords.template_version = 12\n', encoding="utf-8")
        row = "fixture,My project,A project whose owner wants to design it well.,,,,,,\n" if kind == "intent-only" else ""
        (folder / "esoi" / "intent.csv").write_text(INTENT_HEADER + row, encoding="utf-8")
    else:
        esoi(folder, "init", ".", "--example", "--package", "fixture")
        if kind == "scaffold-run":
            for arm in ("live", "shout"):
                esoi(folder, "run", "greet_a_person", "--impl", arm, "--record", "--keep-going")
    return folder
