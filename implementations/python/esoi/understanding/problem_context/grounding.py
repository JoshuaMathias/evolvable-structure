"""How a set of problems stands against the real signals gathered for it: what each problem rests on, the order the signals support, and what no problem explains.

It reads and reports; the owner decides. A problem with no signal reads as ``assumed`` and lowers nothing, since a foreseen problem is a good problem, and an item
is never asked for. What the number rewards is accounting for what was gathered: the share of the gathered signals that a problem's context holds or that were
set aside with a reason. With nothing gathered there is no number. Standard library only; no model is called.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence

from esoi.terminal_text import amount
from esoi.understanding.problem_context import signals as S

#: A problem whose newest signal is older than this is asked about, never failed (``[problem_context] stale_after_days`` in ``esoi.toml``).
STALE_AFTER_DAYS = 180
ASSUMED, UNTRACEABLE, PAST, CURRENT = "assumed", "untraceable", "past", "current"
STANDING = {CURRENT: 0, PAST: 1, UNTRACEABLE: 2, ASSUMED: 3}


@dataclass(frozen=True)
class Gathered:
    """A signal gathered before the problems were decided: the problems it was placed on, or why it was set aside. Neither means no problem explains it."""
    signal: S.Signal
    problem_ids: Sequence[str] = ()
    set_aside: str = ""


@dataclass
class ProblemGrounding:
    """What one problem rests on."""
    problem_id: str
    name: str
    state: str
    items: int = 0
    occasions: int = 0
    sources: List[str] = field(default_factory=list)
    first: str = ""
    last: str = ""
    days_since: Optional[int] = None
    questions: List[str] = field(default_factory=list)

    def as_dict(self) -> Dict[str, Any]:
        return dict(self.__dict__)


def texts_of(items: Iterable[S.Signal]) -> List[str]:
    return [S.squash(i.text).casefold() for i in items]


def ground_problem(row: Mapping[str, str], today: date, stale_after_days: int = STALE_AFTER_DAYS, background: str = "") -> ProblemGrounding:
    """The standing of one problem. Occasions are counted, not items, so several reports of one event, or one item written twice, count once."""
    items = S.parse(row.get(S.FIELD, ""))
    traceable = [i for i in items if i.traceable and i.first <= today]
    out = ProblemGrounding(row.get("problem_id", ""), S.squash(row.get("name") or row.get("description") or ""), ASSUMED, len(items))
    if not items:
        return out
    out.state = UNTRACEABLE
    distinct = {S.squash(i.text).casefold(): i for i in reversed(traceable)}.values()
    out.occasions = len({i.occasion for i in distinct})
    out.sources = sorted({i.source for i in traceable}, key=str.casefold)
    if traceable:
        newest = min(max(i.last for i in traceable), today)
        out.first, out.last = min(i.first for i in traceable).isoformat(), newest.isoformat()
        out.days_since = (today - newest).days
        out.state = PAST if out.days_since > stale_after_days else CURRENT
    from_background = [i for i in items if i.source.casefold() == S.BACKGROUND]
    loose = [i for i in items if not i.traceable and i not in from_background]
    if loose:
        out.questions.append(f"{amount(len(loose), 'item')} without a date or a source ({loose[0].text[:60]!r}): when was it seen, and where?")
    if any(i.first and i.first > today for i in items):
        out.questions.append("an item is dated after today: is it a signal, or a guess?")
    if len(set(texts_of(items))) < len(items):
        out.questions.append("the same item is written more than once")
    for quote in S.missing_quotes(items, background):
        out.questions.append(f"the intent's background does not hold the quote {quote[:60]!r}")
    if out.state == PAST:
        out.questions.append(f"Nothing new for {out.days_since} days: was it solved, or did people stop reporting it?")
    return out


def rank(problems: Iterable[ProblemGrounding]) -> List[ProblemGrounding]:
    """The order the signals support: current before past, then more separate occasions, more separate sources, the newest. It informs significance and never sets it."""
    return sorted(problems, key=lambda p: (STANDING[p.state], -p.occasions, -len(p.sources), p.days_since if p.days_since is not None else 0, p.problem_id))


def ground_set(problems: Sequence[Mapping[str, str]], gathered: Sequence[Gathered] = (), *, today: Optional[date] = None,
               stale_after_days: int = STALE_AFTER_DAYS, background: str = "") -> Dict[str, Any]:
    """The whole set: ``problems`` in the order their signals support, ``unexplained`` signals, and ``score`` (0 to 1: the share of gathered signals accounted
    for; None when none were gathered). A gathered signal counts as placed when a problem it names exists, or a problem's context holds its text."""
    today = today or date.today()
    ranked = rank(ground_problem(row, today, stale_after_days, background) for row in problems)
    known = {row.get("problem_id", "") for row in problems}
    held = {text for row in problems for text in texts_of(S.parse(row.get(S.FIELD, "")))}
    placed = [g for g in gathered if known & set(g.problem_ids) or S.squash(g.signal.text).casefold() in held]
    aside = [g for g in gathered if g not in placed and g.set_aside.strip()]
    unexplained = [g.signal for g in gathered if g not in placed and g not in aside]
    return {"problems": [p.as_dict() for p in ranked],
            "states": {state: sum(p.state == state for p in ranked) for state in STANDING},
            "gathered": len(gathered), "placed": len(placed), "set_aside": len(aside),
            "unexplained": [S.render([s]) for s in unexplained],
            "score": round((len(placed) + len(aside)) / len(gathered), 4) if gathered else None}


def read_gathered(path: Path) -> List[Gathered]:
    """The signals of a CSV with the columns ``when``, ``source``, ``text`` and, once decided, ``problem_ids`` (joined by ``;``) or ``set_aside`` (the reason)."""
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if rows and "text" not in rows[0]:
        raise ValueError(f"{path}: the columns are when, source, text, and problem_ids or set_aside")
    return [Gathered(S.Signal(S.squash(r.get("when") or ""), S.squash(r.get("source") or ""), S.squash(r["text"])),
                     tuple(i.strip() for i in (r.get("problem_ids") or "").split(";") if i.strip()), S.squash(r.get("set_aside") or ""))
            for r in rows if S.squash(r.get("text") or "")]


def lines(name: str, report: Mapping[str, Any]) -> List[str]:
    """The report for a person to read."""
    states = report["states"]
    out = [f"{name}: {amount(len(report['problems']), 'problem')}, {states[CURRENT]} with recent signals, {states[PAST]} with only old ones, "
           f"{states[UNTRACEABLE]} with items that cannot be traced, {states[ASSUMED]} assumed (no signal recorded)"]
    for p in report["problems"]:
        if p["state"] == ASSUMED:
            continue
        seen = f"{amount(p['occasions'], 'occasion')} from {amount(len(p['sources']), 'source')}, {p['first']} to {p['last']}" if p["last"] else f"{amount(p['items'], 'item')}"
        out.append(f"  {p['name'] or p['problem_id']} ({p['problem_id']}): {seen}")
        out += [f"    Ask: {q}" for q in p["questions"]]
    if report["gathered"]:
        out.append(f"  Gathered signals accounted for: {report['placed']} in a problem, {report['set_aside']} set aside, {len(report['unexplained'])} no problem explains")
        out += [f"    A missing problem? {line}" for line in report["unexplained"]]
    return out
