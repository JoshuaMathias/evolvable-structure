"""The items of an Interface field (parameters, inputs, outputs, effects): a list of name and value, written ``name (description)`` and separated by commas.

A person may write the field as free text; the parser accepts it unchanged (``parse`` returns ``None`` for it), and AI converts it to items. A description is
whatever stands in the parentheses, so it may hold commas and nested parentheses. Items may also stand on lines of their own. Standard library only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Optional

FIELDS = ("parameters", "inputs", "outputs", "effects")
ITEM = re.compile(r"^([a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)*)(?:\s*\((.*)\))?$", re.S)   # ``self.energy`` names one part of an object


@dataclass(frozen=True)
class Item:
    """One interface item: a snake_case name, or a part of an object written ``object.part``, and its description (empty when the item is only a name)."""
    name: str
    description: str = ""

    def text(self) -> str:
        return f"{self.name} ({self.description})" if self.description else self.name


def pieces(text: str) -> Optional[List[str]]:
    """The pieces of a cell split at commas and line breaks outside parentheses; ``None`` when the parentheses do not balance."""
    out: List[str] = []
    depth, start = 0, 0
    for i, ch in enumerate(text):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth < 0:
                return None
        elif ch in ",\n" and depth == 0:
            out.append(text[start:i])
            start = i + 1
    if depth != 0:
        return None
    out.append(text[start:])
    return [p.strip() for p in out if p.strip()]


def parse(text: str) -> Optional[List[Item]]:
    """The items of an Interface field written as ``name (description)`` separated by commas; ``None`` when the text is free text (kept as written),
    and an empty list for an empty cell."""
    if not (text or "").strip() or text.strip().rstrip(".").lower() in ("none", "nothing", "n/a"):
        return []
    parts = pieces(text.strip())
    if not parts:
        return None
    found: List[Item] = []
    for part in parts:
        m = ITEM.match(" ".join(part.split()))
        if not m:
            return None
        found.append(Item(m.group(1), (m.group(2) or "").strip()))
    return found


def render(items: List[Item]) -> str:
    """The cell for a list of items: ``name (description)`` separated by commas."""
    return ", ".join(i.text() for i in items)


def names(text: str) -> List[str]:
    """The item names of a cell; empty for free text."""
    return [i.name for i in parse(text) or []]


def snake(text: str) -> str:
    """A snake_case name from words."""
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def returned_names(source: str) -> List[str]:
    """The names a Python source gives to what it returns in a report: the keys of its dictionaries, written out or set one by one."""
    import ast
    found: List[str] = []
    for node in ast.walk(ast.parse(source)):
        keys = node.keys if isinstance(node, ast.Dict) else [node.slice] if isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Store) else []
        found += [k.value for k in keys if isinstance(k, ast.Constant) and isinstance(k.value, str)]
    return found


def cells(row: Dict[str, str]) -> Dict[str, Optional[List[Item]]]:
    """The parsed interface cells of a solution row, by field."""
    return {f: parse(row.get(f, "")) for f in FIELDS}
