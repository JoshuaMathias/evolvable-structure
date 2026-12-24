"""A specification file that is gone while others still point at what it held.

When ``solutions.csv`` is deleted (or left empty by a broken write), every table that names one of its rows looks wrong too, so one accident reads as dozens of
problems, and writing the rows anew from the code would keep the accident: the code knows an id and a file, not the problems, the metric or the selection. ``lost``
finds the file itself, so ``esoi check`` names it first and ``esoi specs sync`` refuses to write over the gap.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Set

from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import ids, read_csv

HOLDS = {"problems.csv": "problem_id", "ideals.csv": "ideal_id", "solutions.csv": "solution_id", "metrics.csv": "metric_id"}
#: Which column of which other file names a row of the file.
NAMED_BY = {"problems.csv": (("ideals.csv", "problem_ids"), ("solutions.csv", "problem_ids")),
            "ideals.csv": (("problems.csv", "ideal_ids"), ("solutions.csv", "ideal_ids")),
            "solutions.csv": (("problems.csv", "solution_ids"), ("ideals.csv", "solution_ids"), ("implementations.csv", "solution_id"), ("metrics.csv", "solution_ids")),
            "metrics.csv": (("solutions.csv", "metric_ids"),)}


@dataclass(frozen=True)
class LostFile:
    path: str                # repository-relative
    missing: bool            # not there at all, else there and empty
    named: tuple             # the ids other files still name

    @property
    def restore(self) -> str:
        return f"restore it from version control (with git: `git restore {self.path}`)"

    @property
    def line(self) -> str:
        shown = ", ".join(self.named[:3]) + (f" and {len(self.named) - 3} more" if len(self.named) > 3 else "")
        return f"{self.path}: the file is {'missing' if self.missing else 'empty'}, and other files still refer to what it held ({shown}); {self.restore}"


def gone(path: Path) -> bool:
    """Whether the file is not there or holds nothing, not even its first line (a file with only its first line is a table nobody has filled yet)."""
    return not path.is_file() or not path.read_text(encoding="utf-8", errors="replace").strip()


def lost(config: Config) -> List[LostFile]:
    """The specification files that are missing or empty while a file of the same folder names a row found nowhere in the project."""
    if not config.intent_mode:
        return []
    folders = [folder for _, folder in intents.folders(config)]
    open_ = [(folder, name) for folder in folders for name in HOLDS if gone(folder / name) and any(not gone(folder / other) for other, _ in NAMED_BY[name])]
    if not open_:
        return []
    known: Dict[str, Set[str]] = {name: {r.get(key, "") for folder in folders if not gone(folder / name) for r in read_csv(folder / name)} for name, key in HOLDS.items()}
    from esoi.structure.intent_registry import registry
    known["solutions.csv"] |= {r.get("solution_id", "") for r in registry.load(config).every_solution()}   # an adopted solution lives in a library, not in a file here
    out: List[LostFile] = []
    for folder, name in open_:
        named = list(dict.fromkeys(i for other, column in NAMED_BY[name] if not gone(folder / other) for r in read_csv(folder / other)
                                   for i in ids(r.get(column, "") or "") if i not in known[name] and not i.startswith("@")))
        if named:
            out.append(LostFile((folder / name).relative_to(config.root).as_posix(), not (folder / name).is_file(), tuple(named)))
    return out
