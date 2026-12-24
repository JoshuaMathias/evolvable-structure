"""Where a tag can be read from: a specification, those of what it specializes or applies as an approach, or the files."""
from __future__ import annotations

import re
from typing import Iterator, List, Mapping, Sequence

from esoi.structure.intent_registry.fields import parse_tags
from esoi.structure.intent_registry.tables import is_approach
from esoi.understanding.risk_tags.interface import Found
from esoi.understanding.spec_search.standards_nav import Tag, matches


def has_word(text: str, word: str) -> bool:
    """Whether the text has the word, or the dotted name, standing by itself."""
    return re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", text) is not None


def stated(row: Mapping[str, str]) -> List[str]:
    """The tag names of a solution's own ``tags`` cell; one that can't be read gives none here."""
    try:
        return [str(one["tag"]) for one in parse_tags(row.get("tags"))]
    except ValueError:
        return []


def inherited(specifications: Sequence[Mapping[str, str]]) -> Iterator[Found]:
    return (Found(tag, f"it {'applies' if is_approach(row) else 'specializes'} {row.get('solution_id', '')}, which has it") for row in specifications for tag in stated(row))


def shown_by(files: Mapping[str, str], table: Mapping[str, Tag]) -> Iterator[Found]:
    """The tags a file shows: a condition in backticks is a word in its text, any other is a pattern its path matches."""
    for path, text in files.items():
        for tag in table.values():
            for condition in tag.applies_when:
                word = condition.strip("`")
                if has_word(text, word) if condition.startswith("`") else matches(path, (condition,)):
                    yield Found(tag.tag, f"{path} has {word}" if condition.startswith("`") else f"{path} is one of {condition}")
