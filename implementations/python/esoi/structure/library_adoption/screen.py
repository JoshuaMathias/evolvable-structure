"""How a screen of the ``esoi`` command looks. A screen is a list of pieces that say what they are (a heading, a question, an answer, something that is done or failed, a command to copy); this module alone
knows how each is shown.

A person at a terminal gets it styled: the exact field at the right edge, or on the line beneath in a narrow window, text wrapped to the window, a sign before what is asked, done or
wrong, and a few of the terminal's own 16 colours, so that light and dark themes both work. What a person has to read or do is the most visible and never dim; only what can be skipped is dim. A pipe, a file, an AI agent, ``NO_COLOR`` and a terminal that can't do it get the same words as plain lines. No meaning rests on colour alone. Standard library only."""
from __future__ import annotations

import contextlib
import os
import re
import shutil
import sys
import unicodedata
from dataclasses import asdict, dataclass, replace
from typing import Any, Dict, Iterable, Iterator, List, Mapping, Optional, Sequence, Tuple

WIDEST, ROOM, IN_TABLE = 100, 34, 16      # columns: a line is never longer, and text beside a field keeps at least this much, in a table less
BOLD, DIM, ITALIC, ACCENT, GREEN, YELLOW, RED = "1", "2", "3", "36", "32", "33", "31"
#: What each kind of piece looks like. Whoever builds a screen names the kind and never a look.
LOOKS = {"header": (BOLD,), "heading": (BOLD,), "title": (BOLD,), "group": (BOLD,), "question": (BOLD,), "answer": (BOLD,), "row": (), "words": (ITALIC,), "suggestion": (), "command": (ACCENT,), "note": (DIM,),
         "done": (), "look": (), "failed": ()}
#: The sign before a piece, with its colour. The words beside it say the same.
SIGNS = {"question": ("?", ACCENT), "done": ("✓", GREEN), "look": ("!", YELLOW), "failed": ("✗", RED)}
#: Each sign for a terminal whose encoding doesn't have it.
SIMPLE = {"◆": "*", "✓": "v", "✗": "x", "›": ">", "●": "#", "○": ".", "·": "-", "│": "|", "─": "-", "…": "."}
STYLED_ONLY = ("header",)      # what only a styled screen shows
SPACE = {"heading": 2, "title": 1, "group": 1}      # empty lines before it: one more part of the screen begins
NUMBERED, LABELS, TIGHT, SHORT = 3, 34, 19, 10      # columns a number takes, the most the labels of a table take, what short labels take, and the most a label beneath an option takes in a column of its own


@dataclass(frozen=True)
class Piece:
    """One line of a screen: what it ``is`` (``LOOKS``), its text, what the text is (``label``, in a column of ``column``), the exact field it fills, its number or letter, how far in it stands,
    whether an empty line stands before it, and a word that sets it apart from the ones beside it (``mark``). Of a ``header`` the text is the name of what the screen is about, and the number and the label
    are the step it is at, and the column is how many steps there are. ``short`` is a shorter label for a styled screen, and what is ``only`` for "plain" is left out there."""
    is_: str
    text: str
    field: str = ""
    label: str = ""
    column: int = 0
    number: str = ""
    indent: int = 0
    group: bool = False
    mark: str = ""
    short: str = ""
    only: str = ""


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
    for empty, p in spaced(p for p in pieces if p.is_ not in STYLED_ONLY):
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
    if columns(text) <= first:
        return [text]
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


def in_sentence_case(text: str) -> str:
    """A heading that is told apart by capitals in plain text, as it reads where its look does that: ``NEXT, OUT OF 3 OPTIONS`` is ``Next, out of 3 options``."""
    return re.sub(r"(^|[.?!] )([a-z])", lambda m: m[1] + m[2].upper(), text.lower()) if text.isupper() else text


def header(p: Piece, width: int) -> List[str]:
    """``ESOI`` and the name of what the screen is about, at the right the step it is at, and a thin line beneath. What doesn't fit is left out from the right."""
    at, steps, name = int(p.number or 0), p.column, p.text
    step = f"Step {at} of {steps} · {p.label}" if at else ""
    dots = "  " + "●" * at + "○" * (steps - at) if at else ""
    room = width - columns("◆ ESOI  ") - 2
    dots = dots if columns(step + dots + name) <= room else ""
    step = step if columns(step + name) <= room or columns(name) > room // 2 else step.split(" · ")[0]
    step = step if columns(step) < room else ""
    room -= columns(step + dots)
    if columns(name) > room:
        name = name[:max(room - 1, 1)].rstrip() + "…"
    left = columns("◆ ESOI  " + name)
    return [look("◆ ESOI", (BOLD, ACCENT)) + "  " + look(name, LOOKS["header"]) + " " * (width - left - columns(step + dots)) + look(step + dots, (DIM,)), look("─" * width, (DIM,))]


def styled_spaces(pieces: Sequence[Piece]) -> Iterator[Tuple[int, Piece]]:
    """The empty lines of a styled screen: one before each part, each option and the notes at the end."""
    before: Optional[Piece] = None
    for empty, p in spaced(pieces):
        apart = p.is_ in ("answer", "question") and p.number.strip() or p.is_ == "note" and before is not None and before.is_ != "note" or before is not None and before.is_ in ("header", "heading") or before is not None and before.is_ == "words" and p.is_ == "question"
        yield int(p.is_ == "header") if before is None else 1 if empty or apart else 0, p
        before = p


def fields_beside(pieces: Sequence[Piece], width: int) -> List[bool]:
    """Whether the exact field stands at the right edge, for each piece. It is the same for every row of a table and for all that stands outside of tables: in a narrow window it stands beneath."""
    tables, n = [], 0
    for before, p in zip([None, *pieces], pieces):
        n += before is not None and (before.column, before.indent) != (p.column, p.indent)
        tables.append(n if p.column and p.indent < 3 else -1)
    room = [width - p.indent - (p.column if t >= 0 or p.column <= SHORT else 0) - NUMBERED * bool(p.number) - columns(p.field) - 2 for t, p in zip(tables, pieces)]
    crowded = {t for t, left, p in zip(tables, room, pieces) if p.field and left < (ROOM if t < 0 else IN_TABLE)}
    return [bool(p.field) and t not in crowded for t, p in zip(tables, pieces)]


def rendered(pieces: Iterable[Piece], width: int = 0) -> List[str]:
    """The screen for a person at a terminal ``width`` columns wide."""
    width = min(width or shutil.get_terminal_size((80, 24)).columns, WIDEST)
    out: List[str] = []
    screen = [replace(p, label=p.short, column=TIGHT) if p.short and p.column else p for p in pieces if p.only != "plain"]
    for (empty, p), beside in zip(styled_spaces(screen), fields_beside(screen, width)):
        out += [""] * empty
        if p.is_ == "header":
            out += header(p, width)
            continue
        numbered = bool(p.number.strip())
        beneath = not numbered and p.indent > 2 and bool(p.label)      # it belongs to the numbered line above it
        codes = () if numbered and p.is_ == "question" else LOOKS[p.is_]      # of a numbered question, the answer is what stands out
        text = in_sentence_case(p.text) if p.is_ == "heading" else p.text
        lead, label, column = " " * p.indent, p.label, p.column
        if beneath:
            lead = "  " + look("│", (DIM,)) + " " * (p.indent - 3)
            if column > SHORT:      # a label that is longer than a word or two begins the text
                column = 0
        if p.is_ == "command" and label:      # a command stands on a line of its own, so that the whole line can be copied
            out += [lead + label.rstrip(":")]
            lead, label, column = lead + "  ", "", 0
        sign, colour = SIGNS.get(p.is_, ("", "")) if not numbered and (not p.label or p.is_ == "done") else ("", "")
        at = columns(without_codes(lead)) + column + (NUMBERED if p.number else 2 if sign else 0)
        start = lead
        if sign and label:      # what is settled: its sign, what it is, and the words
            start, at = start + look(sign, (BOLD, colour)) + " ", at - (0 if column else 2)
        if column and columns(label) >= column:      # a label that is longer than its column stands above the text
            out += [lead + look(part, (DIM,)) for part in wrapped(label, width - p.indent, width - p.indent)]
            start += " " * column
        elif column:
            start += look(label, (DIM,)) + " " * (column - columns(label))
        start += look(p.number, (BOLD, ACCENT) if numbered else ()) + " " * (NUMBERED - columns(p.number)) if p.number else look(sign, (BOLD, colour)) + " " if sign and not label else ""
        first = label + " " if label and not column else ""      # a label within the text
        room, field, mark = width - at, columns(p.field), f"  {p.mark}" if p.mark else ""
        room -= field + 2 if beside else 0
        parts = [text] if p.is_ == "command" else wrapped(first + text, room - columns(mark), room)      # a command is never broken, so that it can be copied; the terminal folds it
        for n, part in enumerate(parts):
            shown = look(first.rstrip(), (DIM,)) + look(part[len(first) - 1:], codes) if first and not n else look(part, codes)
            out.append((start if not n else (lead if beneath else "") + " " * (at - (columns(without_codes(lead)) if beneath else 0))) + shown)
            if not n:
                out[-1] += look(mark, (GREEN,) if numbered and p.is_ == "answer" and not p.column else (DIM,))
            if beside and not n:
                out[-1] += " " * (width - at - columns(part + mark) - field) + look(p.field, (DIM,))
        if field and not beside:
            out += [(lead if beneath else "") + " " * (at - (columns(without_codes(lead)) if beneath else 0)) + look(f, (DIM,)) for f in wrapped(p.field, width - at, width - at)]
    return [line.rstrip() for line in out]


def shown(line: str, stream: Any = None) -> str:
    """The line with the signs its terminal can show."""
    encoding = getattr(sys.stdout if stream is None else stream, "encoding", "") or "ascii"
    try:
        "".join(SIMPLE).encode(encoding)
    except (UnicodeEncodeError, LookupError):
        return line.translate(str.maketrans(SIMPLE))
    return line


def name_here(config: Any, subject: str = "") -> str:
    """What a screen is about: the name of the intent ``subject`` or of the project's first one, else the folder. Empty where nobody sees a styled screen."""
    if not styled():
        return ""
    from esoi.structure.intent_registry import intents
    found = [i for i in intents.discover(config) if i.intent_id]
    one = next((i for i in found if i.intent_id == subject), found[0] if found else None)
    return (one.row.get("name") or one.intent_id) if one else config.root.name


def lines(pieces: Sequence[Piece]) -> List[str]:
    """What is printed here and now: styled for a person at a terminal, else plain."""
    return [shown(line) for line in rendered(pieces)] if styled() else plain(pieces)


def prompt() -> str:
    """What stands before the words a person types. Its codes are marked, so that the line editor doesn't count them as columns."""
    sign = "\001\033[1;36m\002" + shown("›") + "\001\033[0m\002 " if styled() else "> "
    return sign if "readline" in sys.modules else sign.replace("\001", "").replace("\002", "")


def take_back(lines: int) -> None:
    """Remove the last lines from the screen, where it shows styles and all of them are still in sight."""
    if styled() and 0 < lines < shutil.get_terminal_size((80, 24)).lines:
        sys.stdout.write(f"\033[{lines}F\033[J")
        sys.stdout.flush()


CODES = re.compile(r"\033\[[0-9;]*m")


def without_codes(text: str) -> str:
    return CODES.sub("", text)


#: What a line that a command prints is, by how it begins, where nobody built it from pieces.
BEGINS = ((re.compile(r"Structure check: FAIL|S\d+ |\[\S+ *\] FAIL|\[\S+ *\] ERROR|Hygiene scan: FAIL"), "failed"),
          (re.compile(r"Structure check: ok|\[\S+ *\] PASS|Hygiene scan: clean|Selected implementation of|(Started|Made|Wrote|Written|Kept|Recorded|Added|Moved|Applied|Retired|Rebuilt|Installed|Removed|Renamed|Imported|Closed|Rolled back|Lifted|"
                      r"Accepted|Noted|Confirmed|Answered|Taken back|Promoted) "), "done"),
          (re.compile(r"Warning|\S+ is already an ESOI project|Would |Dry run|A dry run|Nothing is written yet|To write: |Stale: |CONFLICT "), "look"),
          (re.compile(r"(Note|Info|Advice|For later|Pages|To do|Held back|After that|Everything else)\b"), "note"),
          (re.compile(r" +(esoi|git|pip|python3?|mkdir|cd|echo) \S"), "command"))
QUIET = re.compile(r"Next: \S+, because ")      # said between results, so nothing stands before it
DATA = re.compile(r"^\s*[{\[|#<]|\",\"|`$|\",$")      # a table, JSON, CSV or a page, which is never broken
SCORE = re.compile(r"Component \S+ / \S+: (\d+)/(\d+) passed")


def piece_of(line: str, error: bool = False) -> Optional[Piece]:
    """A printed line as a piece, or None when it is to be left as it is."""
    score = SCORE.match(line)
    kind = "note" if QUIET.match(line) else ("done" if score[1] == score[2] else "failed") if score else next((k for begins, k in BEGINS if begins.match(line)), "failed" if error and line[:1].strip() and not line.startswith(("usage", "esoi", "Running")) else "")
    return Piece(kind, line.strip(), indent=len(line) - len(line.lstrip())) if kind else None


class Dressed:
    """A person's terminal, on which the lines that a command prints are shown with the look of what they are. Lines that have a look already, and all that nobody would take for one, pass unchanged."""

    def __init__(self, stream: Any, error: bool = False) -> None:
        self.stream, self.error, self.begun, self.before = stream, error, "", ""      # ``error``: the first line is what went wrong

    def write(self, text: str) -> int:
        *whole, self.begun = (self.begun + text).split("\n")
        for line in whole:
            self.stream.write(self.apart(line) + self.dressed(line) + "\n")
        return len(text)

    def apart(self, line: str) -> str:
        """An empty line before the result a check ends with, and before the notes."""
        ends, now, then = line.startswith("Structure check: "), piece_of(line), piece_of(self.before)
        return "\n" if self.before.strip() and not QUIET.match(line) and (ends or now and now.is_ == "note" and (not then or then.is_ != "note")) else ""

    def dressed(self, line: str) -> str:
        found = None if CODES.search(line) or not line.strip() else piece_of(line, self.error)
        self.before, self.error = line, self.error and not line.strip()
        if not found and not CODES.search(line) and columns(line) > shutil.get_terminal_size((80, 24)).columns and len(line.split()) > 3 and not DATA.search(line):      # broken between words, under its own start
            found = Piece("row", line.strip(), indent=len(line) - len(line.lstrip()))
        if not found:
            return line
        kept = re.sub(r"(?<=\S) {2,}", lambda m: "\0" * len(m[0]), found.text)      # what stands in columns stays there when the line is folded
        return "\n".join(shown(part.replace("\0", " "), self.stream) for part in rendered([replace(found, text=kept)]))

    def flush(self) -> None:
        if self.begun:      # a line that waits for more, such as a question
            self.stream.write(self.begun)
            self.begun = ""
        self.stream.flush()

    def __getattr__(self, name: str) -> Any:
        return getattr(self.stream, name)


@contextlib.contextmanager
def dressed() -> Iterator[None]:
    """While a command runs for a person at a terminal, what it prints is ``Dressed``. Nothing changes for a pipe, an AI agent or a plain terminal."""
    out, err = sys.stdout, sys.stderr
    try:
        sys.stdout, sys.stderr = Dressed(out) if styled(stream=out) else out, Dressed(err, error=True) if styled(stream=err) else err
        yield
    finally:
        for stream in (sys.stdout, sys.stderr):
            stream.flush()
        sys.stdout, sys.stderr = out, err
