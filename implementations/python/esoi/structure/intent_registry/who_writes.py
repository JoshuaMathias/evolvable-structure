"""Who runs a command, a person or an AI agent, worked out from the environment: the one list of the variables that agents set in the shells they start.

A command that records who worded a field (``esoi specs set``, ``specs apply``, ``retire`` and the others with ``--by``) starts from ``who_writes()``, so what an AI
writes is not marked as a person's. ``--by person`` still says that the words are a person's. A variable counts only when an agent sets it itself: one a
person sets for their own shell (such as ``CODEX_HOME``), or an editor sets for every terminal, says nothing. Standard library only.
"""
from __future__ import annotations

import contextlib
import contextvars
import os
import re
from typing import Iterator, Mapping, Optional

#: Set by the agent in every command it runs: any agent (``AI_AGENT``), Claude Code, Codex, Cursor's agent, Gemini, OpenCode, Augment and Cline.
AGENT_VARIABLES = ("AI_AGENT", "CLAUDECODE", "CODEX", "CODEX_CI", "CODEX_SANDBOX", "CODEX_THREAD_ID", "CURSOR_AGENT", "GEMINI_CLI", "OPENCODE", "AUGMENT_AGENT", "CLINE_ACTIVE")
OFF = ("", "0", "false", "no")
TYPED: contextvars.ContextVar[bool] = contextvars.ContextVar("a person typed the words", default=False)


@contextlib.contextmanager
def typed_by_a_person() -> Iterator[None]:
    """While words are carried out that a person typed themselves, such as on their page of a session: whoever runs the command, they are the person's."""
    held = TYPED.set(True)
    try:
        yield
    finally:
        TYPED.reset(held)


def agent_variable(environ: Optional[Mapping[str, str]] = None) -> str:
    """The first variable that says an AI agent runs this command, or an empty string."""
    if environ is None and TYPED.get():
        return ""
    env = os.environ if environ is None else environ
    return next((name for name in AGENT_VARIABLES if env.get(name, "").strip().lower() not in OFF), "")


def who_writes(environ: Optional[Mapping[str, str]] = None) -> str:
    """``ai`` when an AI agent runs this command, else ``person``."""
    return "ai" if agent_variable(environ) else "person"


def written_by(by: str = "") -> str:
    """The source of words that are kept: whose they are and who wrote them down. What an AI agent writes is never called a person's own words, with or without ``by``."""
    name = by.strip() if by.strip().lower() not in ("", "ai", "person") else ""
    if agent_variable() or by.strip().lower() == "ai":
        return f"written down by an AI agent{f' for {name}' if name else ''}"
    return f"person: {f'{name}, ' if name else ''}in their own words"


AI_NAMES = re.compile(r"^(an? |the )?(ai|agent|assistant|bot|claude|codex|(chat)?gpt|gemini|copilot|cursor|opencode|cline|augment|llm|model)\b", re.IGNORECASE)


def not_a_person(by: str, environ: Optional[Mapping[str, str]] = None) -> str:
    """Why ``by`` can't stand as the person who decided, or an empty string: it is blank or ``ai``, or an AI agent runs the command and gives no person's name (a name such as
    ``Claude`` is refused only then, because people have it too). A name isn't checked further: what it says is the word of whoever runs the command."""
    said = (by or "").strip()
    if said.lower() in ("", "ai"):
        return "an AI agent runs this command, and it is a person's to decide: ask them, then pass --by NAME, the name of the person who decided" if agent_variable(environ) else "pass --by NAME, a person's name"
    if agent_variable(environ) and AI_NAMES.match(said):
        return f"{said!r} names an AI agent, which can't decide for a person: ask them, then pass --by NAME, the name of the person who decided"
    return ""
