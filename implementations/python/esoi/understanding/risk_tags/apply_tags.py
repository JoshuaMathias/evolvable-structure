"""What a tag's row calls for."""
from __future__ import annotations

from typing import Iterator, Mapping, Sequence, Tuple

from esoi.understanding.spec_search.standards_nav import Tag


def settings_called_for(tags: Sequence[str], table: Mapping[str, Tag]) -> Iterator[Tuple[str, str, str]]:
    """``(tag, setting, value)`` for each ``setting=value`` in the rows of the tags."""
    for tag in tags:
        for said in table[tag].settings if tag in table else ():
            name, _, value = said.partition("=")
            if value.strip():
                yield tag, name.strip(), value.strip()
