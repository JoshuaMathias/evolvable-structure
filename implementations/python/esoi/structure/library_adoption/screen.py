"""How a screen of ``esoi next``, ``esoi answer`` and ``esoi apply`` looks. A screen is a list of pieces that say what they are (a title, a heading, the words somebody said, a suggestion); this module alone knows
how each is shown.

A person at a terminal gets it styled: the exact field at the right edge, or on the line beneath in a narrow window, text wrapped to the window, and a few of the terminal's own 16 colours, so that light and
dark themes both work. A pipe, a file, an AI agent, ``NO_COLOR`` and a terminal that can't do it get the same words as plain lines. No meaning rests on colour alone. Standard library only."""
from __future__ import annotations

import os
import re
import shutil
import sys
import unicodedata
from dataclasses import asdict, dataclass, replace
from typing import Any, Dict, Iterable, Iterator, List, Mapping, Optional, Sequence, Tuple

WIDEST, ROOM = 100, 34      # columns: a line is never longer, and text beside a field keeps at least this much
BOLD, DIM, ITALIC, ACCENT, SECOND = "1", "2", "3", "36", "35"
#: What each kind of piece looks like. Whoever builds a screen names the kind and never a look.
LOOKS = {"heading": (BOLD, ACCENT), "title": (BOLD,), "group": (BOLD,), "question": (), "answer": (BOLD,), "row": (), "words": (DIM, ITALIC), "suggestion": (SECOND,), "command": (DIM,), "note": ()}
SPACE = {"heading": 2, "title": 1, "group": 1}      # empty lines before it: one more part of the screen begins
NUMBERED, LABELS = 3, 34      # columns a number takes, and the most the labels of a table take


@dataclass(frozen=True)
class Piece:
    """One line of a screen: what it ``is`` (``LOOKS``), its text, what the text is (``label``, in a column of ``column``), the exact field it fills, its number or letter, how far in it stands, and
    whether an empty line stands before it."""
    is_: str
    text: str
    field: str = ""
    label: str = ""
    column: int = 0
    number: str = ""
    indent: int = 0
    group: bool = False


def table(rows: Sequence[Piece], indent: int = 2) -> List[Piece]:
    """Rows whose texts stand under each other, behind their labels."""
    column = min(max((columns(r.label) for r in rows), default=0), LABELS) + 3
    return [replace(r, column=column, indent=indent) for r in rows]


def as_data(pieces: Iterable[Piece]) -> List[Dict[str, Any]]:
    return [{k.rstrip("_"): v for k, v in asdict(p).items() if v or k in ("is_", "text")} for p in pieces]


def of_data(pieces: Iterable[Mapping[str, Any]]) -> List[Piece]:
    return [Piece(**{("is_" if k == "is" else k): v for k, v in p.items()}) for p in pieces]


def spaced(pieces: Iterable[Piece]) -> Iterator[Tuple[int, Piece]]:
    """Each piece with the empty lines before it."""
    before = ""
    for n, p in enumerate(pieces):
        yield 0 if not n else 1 if before == "heading" or n == 1 and p.is_ == "heading" else max(SPACE.get(p.is_, 0), int(p.group)), p
        before = p.is_


def plain(pieces: Iterable[Piece]) -> List[str]:
    """One line for each piece, however long, with nothing but its words."""
    out: List[str] = []
    for empty, p in spaced(pieces):
        lead = " " * p.indent + (p.label.ljust(p.column - 1) + " " if p.column else "") + (p.number.ljust(NUMBERED - 1) + " " if p.number else "")
        out += [*[""] * empty, lead + " ".join(t for t in (p.text, p.field) if t)]
    return [line.rstrip() for line in out]


def styled(environ: Optional[Mapping[str, str]] = None, stream: Any = None) -> bool:
    """Whether a person is looking at a terminal that can show it."""
    from esoi.structure.intent_registry.who_writes import who_writes
    env, stream = os.environ if environ is None else environ, sys.stdout if stream is None else stream
    return bool(getattr(stream, "isatty", lambda: False)()) and not env.get("NO_COLOR") and env.get("TERM", "") not in ("", "dumb") and who_writes(env) == "person"


def columns(text: str) -> int:
    """How many columns a text takes: a wide character takes two, an accent on its own none."""
    return sum(0 if unicodedata.combining(c) else 2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def wrapped(text: str, first: int, rest: int) -> List[str]:
    """The text in lines of at most ``first`` and then ``rest`` columns, broken between words; a word that is longer than a line is broken inside."""
    lines, line, room = [], "", first
    for word in text.split():
        while columns(word) > rest and columns(word) > room - (columns(line) + 1 if line else 0):
            if line:
                lines, line, room = [*lines, line], "", rest
            cut = next(n for n in range(len(word), 0, -1) if columns(word[:n]) <= room)
            lines, word, room = [*lines, word[:cut]], word[cut:], rest
        if line and columns(line) + 1 + columns(word) > room:
            lines, line, room = [*lines, line], word, rest
        else:
            line = f"{line} {word}" if line else word
    return [*lines, line] if line or not lines else lines


def look(text: str, codes: Sequence[str]) -> str:
    return f"\033[{';'.join(codes)}m{text}\033[0m" if codes and text else text


def rendered(pieces: Iterable[Piece], width: int = 0) -> List[str]:
    """The screen for a person at a terminal ``width`` columns wide."""
    width = min(width or shutil.get_terminal_size((80, 24)).columns, WIDEST)
    out: List[str] = []
    for empty, p in spaced(pieces):
        out += [""] * empty
        codes, lead = LOOKS[p.is_], " " * p.indent
        start, text_at = lead, p.indent + p.column + (NUMBERED if p.number else 0)
        if p.column and columns(p.label) >= p.column:      # a label that is longer than its column stands above the text
            out += [lead + part for part in wrapped(p.label, width - p.indent, width - p.indent)]
            start += " " * p.column
        elif p.column:
            start += p.label + " " * (p.column - columns(p.label))
        start += (look(p.number, (BOLD,)) if p.number.strip() else p.number) + " " * (NUMBERED - columns(p.number)) if p.number else ""
        room, field = width - text_at, columns(p.field)
        beside = bool(field) and room - field - 2 >= ROOM
        room -= field + 2 if beside else 0
        after = 0 if p.column or p.number or p.is_ in ("heading", "title", "group", "note") else 2
        parts = wrapped(p.text, room, room - after)
        for n, part in enumerate(parts):
            out.append((start if not n else " " * (text_at + after)) + look(part, codes))
            if beside and not n:
                out[-1] += " " * (width - text_at - columns(part) - field) + look(p.field, (DIM,))
        if field and not beside:
            out += [" " * text_at + look(f, (DIM,)) for f in wrapped(p.field, width - text_at, width - text_at)]
    return out


def lines(pieces: Sequence[Piece]) -> List[str]:
    """What is printed here and now: styled for a person at a terminal, else plain."""
    return rendered(pieces) if styled() else plain(pieces)


CODES = re.compile(r"\033\[[0-9;]*m")


def without_codes(text: str) -> str:
    return CODES.sub("", text)
