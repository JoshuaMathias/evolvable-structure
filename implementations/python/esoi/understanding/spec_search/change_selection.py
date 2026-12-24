"""What applies to a change: whose solution it changes, the rules it has to hold, and the measures it is judged by. One answer, worked out from the files with no model.

It is asked twice with the same function, so nobody keeps a list: before writing, and its ``brief`` is handed over; and after, when the measures read the same rules. A file added on the way brings its own.

**Whose solution.** The closest record that names the file wins: an implementation whose ``artifacts`` list it, else the specifications kept beside it, else the component whose ``path`` covers it. A component
that serves more than ``NARROW`` solutions says which area a file is in and not whose it is, so the file counts as unowned.

**Which rules.** The standards whose ``Paths`` and ``When`` match the file (``standards_nav``), and those that a tag calls for (``understanding/risk_tags``): a rule that holds in many places, such as one of
a design or for whatever writes to people, is written once and reaches every file of each solution that has the tag. A standard can stand for many rules that are solutions of their own: its table has a ``Solution id`` and an
``Applies when`` column, and the rule is that solution's approach. ``Applies when`` holds ``always``, or code words in backticks, one of which the lines being written have to contain (the folder and file names count). Lines and not files: a long file
holds nearly every word, and a rule about something nobody touched is noise.

**Which measures.** The tags of those standards: the ``measuring_solution_ids`` column of ``tags.csv`` names the measuring solutions a tag calls for."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.structure.intent_registry.tables import general_of, nearest_first, stated
from esoi.understanding.risk_tags.interface import apply_tags, find_tags
from esoi.understanding.spec_search import standards_nav

Read = Callable[[str], str]
NARROW = 5                  # a component that serves more solutions than this names an area
ALWAYS = "always"
CODE_WORD = re.compile(r"[A-Za-z_][\w-]*")
REVIEW = re.compile(r"Review question:\s*(.+?\?)", re.S)


@dataclass(frozen=True)
class Owner:
    solution: str
    name: str
    purpose: str
    out_of_scope: str
    how: str                # which record says so


@dataclass(frozen=True)
class Rule:
    id: str                 # a solution id, or the id of a standard that is one rule
    rule: str
    question: str           # what a reviewer asks to see whether it holds
    because: str            # why it applies to this change
    file: str               # where the detail is


@dataclass(frozen=True)
class Selection:
    files: Tuple[str, ...]
    owners: Tuple[Owner, ...] = ()
    unowned: Tuple[str, ...] = ()
    rules: Tuple[Rule, ...] = ()
    measures: Tuple[str, ...] = ()

    def key(self) -> str:
        """Changes when what applies changes: a rating made under one key says nothing under another."""
        return hashlib.sha256(json.dumps([[(o.solution, o.purpose) for o in self.owners], [(r.id, r.rule) for r in self.rules], self.measures]).encode("utf-8")).hexdigest()[:16]

    def brief(self, limit: int = 0) -> str:
        """What whoever makes the change is told before they write. ``limit``: how many rules in full, 0 for all; the rest are named."""
        out = [f"YOU ARE CHANGING: {o.name} ({o.solution}). {o.purpose}" + (f" Not its job: {o.out_of_scope}" if o.out_of_scope else "") for o in self.owners]
        if self.unowned and self.rules:
            out.append(f"No record says whose solution this is: {', '.join(self.unowned[:3])}. Find it or name it before adding to it.")
        shown = self.rules[:limit] if limit else self.rules
        if shown:
            out.append("IT HAS TO HOLD THESE:\n" + "\n".join(f"- {r.id}: {r.rule}" for r in shown))
        if len(self.rules) > len(shown):
            out.append("and " + ", ".join(r.id for r in self.rules[len(shown):]))
        if self.measures:
            out.append(f"IT WILL BE JUDGED BY: {', '.join(self.measures)}, on the rules above.")
        return "\n".join(out)


def on_disk(root: Path) -> Read:
    return lambda path: (root / path).read_text(encoding="utf-8", errors="replace") if (root / path).is_file() else ""


def listed(cell: str) -> List[str]:
    return [part.strip() for part in (cell or "").split(";") if part.strip()]


@dataclass
class Records:
    """A project's specifications, read once for one selection."""
    solutions: Dict[str, Mapping[str, str]]
    artifacts: Dict[str, List[str]] = field(default_factory=dict)              # path or folder: the solutions whose implementation it is
    beside: Dict[str, List[str]] = field(default_factory=dict)                 # folder: the solutions specified in it
    components: List[Tuple[str, Tuple[str, ...], List[str]]] = field(default_factory=list)


def records(root: Path) -> Records:
    """Empty for a project that keeps no specifications."""
    from esoi.structure.intent_registry import config as config_module, intents, registry
    if not ((root / "esoi.toml").is_file() or (root / "esoi").is_dir()):
        return Records({})
    config = config_module.load(root)
    loaded = registry.load(config)
    found = Records({s["solution_id"]: s for s in loaded.every_solution()})
    for implementation in loaded.implementations:
        for artifact in listed(implementation.get("artifacts", "")):
            path = artifact.split("::")[0].split("#")[0].split(" ")[0].rstrip("/")
            if path:
                found.artifacts.setdefault(path, []).append(implementation.get("solution_id", ""))
    for _, folder in intents.folders(config):
        table = Path(folder) / "solutions.csv"
        if table.is_file() and Path(folder) != root / "esoi":
            with table.open(newline="", encoding="utf-8-sig") as handle:
                found.beside[Path(folder).relative_to(root).as_posix()] = [r["solution_id"] for r in csv.DictReader(handle) if r.get("solution_id")]
    found.components = [(c.get("component_id", ""), tuple(listed(c.get("path", ""))), listed(c.get("solutions", ""))) for c in loaded.components]
    return found


def owning(held: Records, path: str) -> Tuple[List[str], str]:
    """``(solution ids, which record says so)``, from the closest record that names the file; ``([], why)`` when none does."""
    above = [path, *(p.as_posix() for p in Path(path).parents if p.as_posix() != ".")]
    for name in above:
        if name in held.artifacts:
            return list(dict.fromkeys(held.artifacts[name])), "its implementation names the file"
    for folder in above[1:]:
        if len(held.beside.get(folder, ())) in range(1, NARROW + 1):
            return held.beside[folder], f"specified beside it in {folder}"
    narrow = sorted((c for c in held.components if standards_nav.matches(path, c[1])), key=lambda c: len(c[2]))
    if narrow and 1 <= len(narrow[0][2]) <= NARROW:
        return narrow[0][2], f"component {narrow[0][0]}"
    return [], f"only the area {narrow[0][0]} covers it" if narrow else "no record names it"


def general(held: Records, solution: str) -> List[Mapping[str, str]]:
    """The specification of a solution and of each solution of this repository it specializes or applies as an approach, the nearest first; none for a file no solution owns."""
    found = nearest_first(solution, lambda one: general_of(held.solutions.get(one, {})))
    return [stated(held.solutions[one]) for one in found if one in held.solutions]    # as written, so that a tag is said to come from where it is


def routes(text: str) -> List[Tuple[List[str], str]]:
    """The rows of a standard's routing table as ``(solution ids, applies when)``: the table whose header has ``Solution id`` and ``Applies when``."""
    out: List[Tuple[List[str], str]] = []
    where: Optional[Tuple[int, int]] = None
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else []
        if not cells:
            where = None
        elif {"solution id", "applies when"} <= {c.lower() for c in cells}:
            names = [c.lower() for c in cells]
            where = names.index("solution id"), names.index("applies when")
        elif where and len(cells) > max(where) and not set(cells[0]) <= set("-: "):
            out.append((re.findall(r"`([\w-]+)`", cells[where[0]]), cells[where[1]]))
    return out


def met(condition: str, words: set) -> str:
    """Why a condition holds, or ``""``."""
    if condition.strip().lower().startswith(ALWAYS):
        return ALWAYS
    return next((f"it has {w}" for w in re.findall(r"`([^`]+)`", condition) if w in words), "")


def as_rule(held: Records, solution: str, because: str, file: str) -> Optional[Rule]:
    spec = held.solutions.get(solution)
    if spec is None:
        return None
    found = REVIEW.search(spec.get("usage_notes") or "")
    return Rule(solution, (spec.get("approach") or "").strip(), found.group(1).strip() if found else "", because, file)


def written(root: Path, base: str = "HEAD", staged: bool = False) -> Read:
    """Reads the lines a change adds to a file: against ``base``, in the index or on disk. The whole text of a file ``base`` does not have."""
    from esoi.understanding.spec_search.standards_check import added_lines, git

    def read(path: str) -> str:
        found = added_lines(git(root, "diff", *(["--cached"] if staged else []), base, "-U0", "--no-color", "--", path)).get(path)
        if found is not None:
            return "\n".join(found.values())
        return "" if git(root, "ls-tree", "--name-only", base, "--", path) else on_disk(root)(path)      # unchanged, or not known to git yet
    return read


def select(root: Path, files: Sequence[str], read: Optional[Read] = None) -> Selection:
    """What applies to a change of ``files`` (paths from ``root``). ``read`` gives the lines being written to a file, by default those on disk that the last commit does not have. A file nobody has
    written to yet meets what its path and ``always`` bring."""
    root = Path(root).resolve()
    read, held = read or written(root), records(root)
    tags, standards = standards_nav.load_tags(root), standards_nav.load(root)
    owners: Dict[str, Owner] = {}
    rules: Dict[str, Rule] = {}
    measures: Dict[str, None] = {}
    unowned = []
    for path in files:
        solutions, how = owning(held, path)
        for solution in solutions:
            spec = held.solutions.get(solution, {})
            owners.setdefault(solution, Owner(solution, spec.get("name", ""), spec.get("purpose", ""), spec.get("out_of_scope", ""), how))
        if not solutions:
            unowned.append(path)
        content = read(path)
        words = set(CODE_WORD.findall(content)) | set(re.split(r"[/.]", path))
        called = apply_tags([one for solution in solutions or [""] for one in find_tags(general(held, solution), {path: content}, tags)], tags, standards)
        measures.update(dict.fromkeys(called.measures))
        by_tag = {standard.id: because for standard, because in called.rules}
        for standard in (s for s in standards if s.id in by_tag or standards_nav.applies(s, path, content, None)):
            for tag in standard.tags:
                measures.update(dict.fromkeys(tags[tag].measures if tag in tags else ()))
            routed = routes((root / standard.file).read_text(encoding="utf-8"))
            for solution, because in [(s, met(when, words)) for ids, when in routed for s in ids]:
                rule = as_rule(held, solution, because, standard.file) if because else None
                if rule:
                    rules.setdefault(rule.id, rule)
            if not routed:
                rules.setdefault(standard.id, Rule(standard.id, standard.rule, "", by_tag.get(standard.id, "its path"), standard.file))
    return Selection(tuple(files), tuple(owners.values()), tuple(unowned), tuple(rules.values()), tuple(measures))
