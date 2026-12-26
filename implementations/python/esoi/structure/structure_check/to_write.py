"""Tell what is only not written yet from what is wrong, for the report of ``esoi check``.

A project that has just begun has nothing wrong with it: a field nobody has filled, a problem no solution answers yet, a result nobody has recorded. Those lines are a
draft, ``to write``. Everything else (a name that points at nothing, two rows with one id, a file under the wrong header) stays a failure. A project whose specifications are
meant to be complete says so with ``complete = true`` under ``[records]`` in esoi.toml, and ``esoi check --strict`` says it for one run (a CI step): then every line fails.

The rules themselves are not changed: ``check.check`` returns every line, and only the report divides them.
"""
from __future__ import annotations

import re
from typing import List, Tuple

from esoi.structure.intent_registry.config import Config

#: The findings that wait for words or a first run, never for a correction. Each is matched whole, so a finding nobody listed here is a failure.
TO_WRITE = tuple(re.compile(pattern) for pattern in (
    r"^S26 R1 \S+\.csv: no specifications$",
    r"^S26 R2 .+: template fields? not filled: .+$",
    r"^S26 R2 .+: command is empty$",
    r"^S26 R3 .+: (no solution addresses this problem|no ideal opposes this problem|opposes no problem|addresses no problem|has no ideal|has no metric|measures no solution)$",
    r"^S28 .+: template fields? not filled: .+$",
    r"^S28 .+: holds 0 rows; .+$",
    r"^S20 .+: `(problem_ids|ideal_ids|metric_ids|selected)` is empty \(.+$",
    r"^S70 .+: it does not bind the required parameter .+$",
    r"^S24 .+, which has no row in the results log .+$",
))
#: A page the tools write themselves, older than what it is made from. A page a person edited is another matter: applying the edit is theirs to do.
PAGES = re.compile(r"^(S8|S17) .+: (missing|out of date)\b.*$")


def is_complete(config: Config, strict: bool = False) -> bool:
    """Whether every specification is meant to be written: this run (``strict``), or always (``[records] complete = true``)."""
    return strict or bool(config.records.get("complete", False))


def divided(bad: List[str], complete: bool) -> Tuple[List[str], List[str], List[str]]:
    """``(failures, to write, pages to write again)``. With ``complete`` everything is a failure; a page only waits while something else is still to be written."""
    waiting = [] if complete else [line for line in bad if any(p.match(line) for p in TO_WRITE)]
    pages = [line for line in bad if PAGES.match(line)] if waiting else []
    held = set(waiting) | set(pages)
    return [line for line in bad if line not in held], waiting, pages


SHOWN_THERE = {"gather-options": "What else could be done is open", "compare-options": "Options wait to be compared", "choose-option": "Several options wait for a choice", "apply-option": "What was chosen needs a solution that does it",
               "keep-applied": "Answers wait for the owner's yes", "answer-application-question": "A question about what to do waits for its answer", "carry-out": "Something is ready to be done", "choose-later": "Several options wait until somebody knows which is better",
               "look-back": "Something didn't work, and what follows from it is open"}


def next_words(config: Config) -> List[str]:
    """The next thing to write, as one question and the command that answers it."""
    from esoi.optimization.keep_metric_record import next_milestone
    act = next_milestone.next_priority(config).get("act") or {}
    if act.get("kind") == "all-done":
        return []
    if act.get("kind") in SHOWN_THERE:      # a screen of its own, too long for one line here
        return [f"{SHOWN_THERE[act['kind']]}: `esoi next`"]
    said: List[str] = []
    next_milestone.run_cli(config, say=said.append, brief=True)
    return [line for line in said[:-1] if "the day set to look again" not in line]   # without the line about what comes after, and the days `esoi check` says itself
