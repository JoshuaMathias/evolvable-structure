"""Words for a person at a terminal, put right in one place: a count with its noun, a sentence that begins with a capital, and an error. The rule they follow is ``esoi/standards/terminal-output.md``;
how a whole screen looks is ``esoi.structure.library_adoption.screen``."""
from __future__ import annotations

import re
from decimal import Decimal
from typing import Any

WITHOUT_CODE = "For a plan without code, a page is enough:\n  https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/how-to/apply-by-hand.md"


class Failed(str):
    """The text of an error, so that whoever passes text on can tell it from a result."""


def plural(noun: str, n: Any = 2) -> str:
    """The noun as it goes with ``n`` (a number, or a list that is counted): ``file`` or ``files``, ``query`` or ``queries``."""
    n = n if isinstance(n, (int, float)) else int(n) if isinstance(n, str) else len(n)
    if n == 1:
        return noun
    if re.search(r"[^aeiou]y$", noun):
        return noun[:-1] + "ies"
    return noun + ("es" if re.search(r"(s|x|ch|sh)$", noun) else "s")


def word(text: str) -> str:
    """A name, a number or a result as it stands in a command: bare where a shell takes it as it is, and quoted everywhere else."""
    return text if re.fullmatch(r"[\w.,:/%+@€£-]+", text) else quoted(text)


def quoted(text: str) -> str:
    """Words as they stand in a command, so that every shell hands them on unchanged. Whatever a person said goes through here or ``word`` before it is offered in one."""
    return f'"{text}"' if not re.search(r'["$`\\!]', text) else "'" + text.replace("'", "'\"'\"'") + "'"


def amount(n: Any, noun: str) -> str:
    """A count with its noun: ``1 file``, ``2 files``."""
    return f"{n} {plural(noun, n)}"


def figure(value: Any) -> str:
    """A measured amount for a person, to four figures and written out: 0.000013 and not 1.3e-05 or 0.0."""
    return format(Decimal(f"{float(value):.4g}"), "f")


def sentence(text: Any) -> str:
    """The text with a capital at its start, unless it starts with something that is written exactly so: a command, a path, an id with a hyphen, a field."""
    text = str(text)
    return text[:1].upper() + text[1:] if re.match(r"[a-z][a-z']*([ ,:;]|\.( |$))", text) and not re.match(r"(esoi|git|pip) ", text) else text


def failure(text: Any) -> Failed:
    """What went wrong and what to do about it, for the error stream."""
    return Failed(sentence(text))
