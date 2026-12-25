"""What ``esoi check`` says about tags: information, never a problem."""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Mapping, Sequence

from esoi.structure.intent_registry.tables import general_of, nearest_first, stated as own
from esoi.understanding.risk_tags.find_tags import stated
from esoi.understanding.spec_search import standards_nav


def without_effect(root: Path, solutions: Sequence[Mapping[str, str]]) -> List[str]:
    """The tags solutions have that change nothing: no standard has them, and their row names no setting and no measuring solution."""
    acting = {tag for standard in standards_nav.load(root) for tag in standard.tags} | {tag.tag for tag in standards_nav.load_tags(root).values() if tag.measures or tag.settings}
    return sorted({tag for row in solutions for tag in stated(row)} - acting)


def repeated(solutions: Sequence[Mapping[str, str]]) -> Dict[str, List[str]]:
    """``{solution id: tags}`` written on a solution although one it specializes, or an approach it applies, already has them."""
    rows = {row.get("solution_id", ""): own(row) for row in solutions}
    out: Dict[str, List[str]] = {}
    for solution_id, row in rows.items():
        above = list(nearest_first(solution_id, lambda one: general_of(rows.get(one, {}))))[1:]
        again = sorted(set(stated(row)) & {tag for one in above for tag in stated(rows.get(one, {}))})
        if again:
            out[solution_id] = again
    return out


def information(root: Path, solutions: Sequence[Mapping[str, str]]) -> List[str]:
    idle, again = without_effect(root, solutions), [f"{sid}: {', '.join(tags)}" for sid, tags in repeated(solutions).items()]
    out = [f"Info: tags that change nothing: {', '.join(idle)} (give each a standard, a setting or a measuring solution in tags.csv, or drop it)"] if idle else []
    return out + ([f"Info: tags a general solution already brings: {'; '.join(again)} (drop them from the narrower one)"] if again else [])
