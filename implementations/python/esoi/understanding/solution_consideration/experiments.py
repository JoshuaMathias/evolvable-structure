"""Experiment specifications: the scope of an intent's current focused exploration (docs/reference/experiments-in-esoi.md).

An experiment is the research direction: its research question, scope, owners and period. It fixes certain things for that period,
like a trial period before reevaluating: what is held fixed is not reopened until the reevaluation time, and is reopened then. It
lives at the intent, in ``experiments.csv`` beside the intent's other specifications (an intent with no such file is valid), and may bear
on many solutions, problems, ideals, metrics or milestones, or on none. An investigation specification (``investigations.csv``) is one piece
of information gathering carried out to answer a question (a review of sources, a trial, an observation, an interview), inside an
experiment or on its own; it names its experiment in ``experiment_id``, and the list of those rows is ``investigation_ids``.

Everything here is advice: an incomplete or odd specification is listed, never failed. Standard library only; no model call.

Columns: ``experiment_id``, ``intent_id``, ``name``, ``research_question`` (the question or way of thinking explored; an investigation's
own ``question`` is a sub-question of it or the same question), ``owners`` (whose attention it is for, people or roles; empty
when it is one's own), ``status`` (planned, running, reevaluating, ended), ``starts_on``,
``reevaluate_time`` (a date, or a date and minute), ``reevaluate_condition`` (a condition, instead of or beside the time), ``held_fixed`` (the choices not re-decided
for the period, ``;`` separated, each ``subject = choice`` or free text), ``in_scope``, ``outside_scope`` (for now), ``links`` (``kind:id``
entries, kind one of ``LINK_KINDS``), ``investigation_ids``, ``learned``, ``changed`` (``kind:specification id`` entries: knowledge, structure,
priorities, milestones), ``decision`` (continue, change, end), ``next_experiment_id``.
"""
from __future__ import annotations

import datetime
from typing import Dict, List, Mapping, Optional, Tuple

from esoi.terminal_text import amount, plural
from esoi.structure.intent_registry import days, intents
from esoi.structure.intent_registry.tables import read_csv

FILE = "experiments.csv"
COLUMNS = ["experiment_id", "intent_id", "name", "research_question", "owners", "priority", "status", "starts_on", "reevaluate_time", "reevaluate_condition", "held_fixed",
           "in_scope", "outside_scope", "links", "investigation_ids", "learned", "changed", "decision", "next_experiment_id"]
STATUSES = ("planned", "running", "reevaluating", "ended")
DECISIONS = ("continue", "change", "end")
LINK_KINDS = ("solution", "problem", "ideal", "metric", "milestone", "implementation", "knowledge")
CHANGED_KINDS = ("knowledge", "problem", "ideal", "solution", "implementation", "metric", "milestone", "priority", "stage", "selection",
                 "waiver", "decision", "document")
NEEDS = ("intent_id", "name", "research_question", "status", "starts_on", "in_scope")
SEP = ";"


def as_date(text: str) -> Optional[datetime.date]:
    try:
        return datetime.date.fromisoformat((text or "").strip()[:10])
    except ValueError:
        return None


def parts(cell: str) -> List[str]:
    return [p.strip() for p in (cell or "").split(SEP) if p.strip()]


def rows(config) -> List[Dict[str, str]]:
    """Every row of every ``experiments.csv`` in the specification folders."""
    return [r for _, folder in intents.folders(config) for r in read_csv(folder / FILE)]


def running(config, intent_id: str = "", owners: str = "") -> List[Dict[str, str]]:
    """The experiments that are running (or being reevaluated), optionally of one intent or one person: where attention goes now."""
    found = [r for r in rows(config) if (r.get("status") or "").strip() in ("running", "reevaluating")
             and (not intent_id or r.get("intent_id") == intent_id) and (not owners or (r.get("owners") or "").strip() == owners)]
    return sorted(found, key=lambda r: (to_int(r.get("priority", "")) or 10 ** 6, r.get("experiment_id", "")))


def due(config, on: Optional[datetime.date] = None) -> List[Dict[str, str]]:
    """Running experiments whose reevaluation time is today or past: what an AI prompts a reevaluation of."""
    return [r for r in rows(config) if is_due(r, on)]


def is_due(row: Mapping[str, str], on: Optional[datetime.date] = None) -> bool:
    day = as_date(row.get("reevaluate_time", ""))
    return (row.get("status") or "").strip() == "running" and day is not None and day <= (on or datetime.date.today())


def reevaluate_act(config, intent_id: str, whole_tree: bool = False, on: Optional[datetime.date] = None) -> Optional[Dict[str, object]]:
    """The act for an experiment past the day its owners set to look at it again: of one intent, or (``whole_tree``) of any. None when none is."""
    found = [r for r in due(config, on) if whole_tree or r.get("intent_id") == intent_id]
    if not found:
        return None
    row = found[0]
    ident = (row.get("experiment_id") or "").strip()
    file = next(folder / FILE for _, folder in intents.folders(config) if any(r.get("experiment_id") == ident for r in read_csv(folder / FILE))).relative_to(config.root).as_posix()
    text = (f"The experiment “{(row.get('name') or ident).strip()}” was to be looked at again on {row.get('reevaluate_time', '').strip()}. Its question: {' '.join((row.get('research_question') or '').split())} "
            f"What was learned, and does it continue, change or end? Write it in the row {ident} of {file}: `learned`, `decision`, and a new `reevaluate_time` if it goes on, or `status` ended."
            + (f" (After it: {amount(len(found) - 1, 'more experiment')}.)" if len(found) > 1 else ""))
    return {"kind": "reevaluate-experiment", "scope": row.get("intent_id", ""), "experiment": ident, "file": file, "command": "", "holder": {"type": "", "name": ""}, "question": text, "text": text}


def commitments(row: Mapping[str, str]) -> Dict[str, str]:
    """``{subject: choice}`` of the held-fixed entries written ``subject = choice``."""
    out = {}
    for entry in parts(row.get("held_fixed", "")):
        subject, eq, choice = entry.partition("=")
        if eq and subject.strip() and choice.strip():
            out[subject.strip().lower()] = choice.strip().lower()
    return out


def to_int(text: str) -> Optional[int]:
    try:
        return int((text or "").strip())
    except ValueError:
        return None


def row_problems(row: Mapping[str, str]) -> List[str]:
    out = [f"has no {c}" for c in NEEDS if not (row.get(c) or "").strip()]
    status = (row.get("status") or "").strip()
    if status and status not in STATUSES:
        out.append(f"status {status!r} is not one of {', '.join(STATUSES)}")
    if status in ("running", "planned") and not ((row.get("reevaluate_time") or "").strip() or (row.get("reevaluate_condition") or "").strip()):
        out.append("names no reevaluate_time or reevaluate_condition: a trial period ends in a reevaluation")
    if status == "running" and not (row.get("held_fixed") or "").strip():
        out.append("holds nothing fixed (held_fixed); say what is not re-decided for the period, or that nothing is")
    if status in ("reevaluating", "ended"):
        out += [f"is {status} but has no {c}" for c in ("learned", "decision") if not (row.get(c) or "").strip()]
    if (row.get("decision") or "").strip() and (row.get("decision") or "").strip() not in DECISIONS:
        out.append(f"decision {row.get('decision')!r} is not one of {', '.join(DECISIONS)}")
    for entry in parts(row.get("links", "")):
        if entry.partition(":")[0].strip() not in LINK_KINDS or not entry.partition(":")[2].strip():
            out.append(f"link {entry!r} reads `kind:id`, kind one of {', '.join(LINK_KINDS)}")
    for entry in parts(row.get("changed", "")):
        if entry.partition(":")[0].strip() not in CHANGED_KINDS or not entry.partition(":")[2].strip():
            out.append(f"changed entry {entry!r} reads `kind:specification id`, kind one of {', '.join(CHANGED_KINDS)}")
    if (row.get("priority") or "").strip() and (to_int(row.get("priority", "")) or 0) < 1:
        out.append("priority is a whole number from 1 (first)")
    start, end = as_date(row.get("starts_on", "")), as_date(row.get("reevaluate_time", ""))
    if start and end and end < start:
        out.append("reevaluate_time is before starts_on")
    if wrong := days.wrong_day(row):
        out.append(wrong)
    return out


def advice(config, on: Optional[datetime.date] = None) -> List[Tuple[str, str]]:
    """``(key, advice)`` for specification gaps, a reevaluation due, investigations that do not exist, and running experiments of one person that
    fix different choices for the same subject."""
    from esoi.understanding.solution_consideration import investigations
    on = on or datetime.date.today()
    every = rows(config)
    known_investigations = {(r.get("investigation_id") or "").strip() for r in investigations.rows(config)}
    out: List[Tuple[str, str]] = []
    for row in every:
        key = (row.get("experiment_id") or "").strip() or "(no id)"
        out += [(key, p) for p in row_problems(row)]
        out += [(key, f"names investigation {rid}, which has no row in investigations.csv") for rid in parts(row.get("investigation_ids", ""))
                if rid not in known_investigations]
    out += [((r.get("experiment_id") or "").strip(), f"reevaluation was due {r.get('reevaluate_time')}; prompt the reevaluation (what was learned, "
            "what it changed, continue, change or end)") for r in due(config, on)]
    for intent_id in sorted({(r.get("intent_id") or "").strip() for r in every}):
        ranks = [(to_int(r.get("priority", "")), (r.get("experiment_id") or "").strip()) for r in running(config, intent_id)]
        for rank in sorted({n for n, _ in ranks if n}):
            same = [i for n, i in ranks if n == rank]
            if len(same) > 1:
                out.append((same[0], f"shares priority {rank} with {plural('running experiment', same[1:])} {', '.join(same[1:])}: the order is what directs attention first"))
    live = [r for r in every if (r.get("status") or "").strip() in ("running", "reevaluating") and (r.get("owners") or "").strip()]
    for n, first in enumerate(live):
        for second in live[n + 1:]:
            if (first.get("owners") or "").strip() != (second.get("owners") or "").strip():
                continue
            a, b = commitments(first), commitments(second)
            for subject in sorted(set(a) & set(b)):
                if a[subject] != b[subject]:
                    out.append(((first.get("experiment_id") or "").strip(),
                                f"fixes {subject} as {a[subject]!r} while running experiment {second.get('experiment_id')} of the same person fixes it as {b[subject]!r}"))
    return out


def notes(config, on: Optional[datetime.date] = None) -> List[str]:
    """The advice as lines for ``esoi check``'s notes; never a failure."""
    return [f"note: experiment {key}: {text}" for key, text in advice(config, on)]


def running_lines(config, intent_id: str, level: str = "##", whole_tree: bool = False) -> List[str]:
    """The lines at the top of an intent's page: its running experiments in priority order, one line each with the reevaluation date (a page that said "overdue" would be out of date the day after it was
    written, with nothing changed; ``esoi next`` and ``esoi check`` say it).
    Nothing when it has none. With ``whole_tree`` (the repository's top page) the running experiments of every intent follow, each
    intent's in its own priority order, the top intent's first and then the sub-intents in tree order, each line naming its intent."""
    found = [(intent_id, running(config, intent_id))]
    if whole_tree:
        found += [(i.intent_id, running(config, i.intent_id)) for i in intents.discover(config) if i.intent_id != intent_id]
    lines = []
    for owner, experiments in found:
        for row in experiments:
            date = (row.get("reevaluate_time") or "").strip() or (row.get("reevaluate_condition") or "").strip() or "no reevaluation set"
            where = f" (intent `{owner}`)" if owner != intent_id else ""
            lines.append(f"{len(lines) + 1}. `{row.get('experiment_id', '')}`{where} {row.get('name', '')}: "
                         f"{' '.join((row.get('research_question') or '').split())} (reevaluate {date}{'; overdue after that day' if as_date(date) else ''})")
    return [f"{level} Running experiments", ""] + lines + [""] if lines else []


def readme_lines(config, intent_id: str, level: str = "##") -> List[str]:
    """The lines an intent's page shows: each experiment with its status, focus, period and what is held fixed."""
    lines = []
    for row in rows(config):
        if (row.get("intent_id") or "").strip() != intent_id:
            continue
        period = f"from {row.get('starts_on', '')}" + (f", reevaluate {row.get('reevaluate_time')}" if (row.get("reevaluate_time") or "").strip() else "")
        fixed = f" Held fixed: {'; '.join(parts(row.get('held_fixed', '')))}." if (row.get("held_fixed") or "").strip() else ""
        lines.append(f"- `{row.get('experiment_id', '')}` ({row.get('status', '')}, {period}): {' '.join((row.get('research_question') or '').split())}{fixed}")
    return [f"{level} Experiments", ""] + lines + [""] if lines else []
