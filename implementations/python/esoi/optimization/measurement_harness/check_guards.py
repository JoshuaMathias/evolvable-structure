"""Refuse a run that cannot inform a decision (a capped arm, a public result) unless it says why it runs anyway."""
from __future__ import annotations

import argparse
from typing import Callable, List

from esoi.optimization.leaderboard import results_log
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
from esoi.optimization.measurement_harness.run_errors import RunError
from esoi.optimization.when_metrics_are_run import force_questions
from esoi.optimization.when_metrics_are_run.interface import paid_reason, ceiling_reason, check_differs, public_reason
from esoi.runtime.implementation_selection import variants
from esoi.structure.intent_registry.config import Config


def capped_reason(config: Config, component: str, impl: str, sample: str) -> str:
    """Why the run would pass the ceiling on what the arm may spend, or an empty string."""
    latest = results_log.latest_results(config.results_path).get(component, {}).get(impl)
    paid = paid_reason(config, component, variants.base_of(impl), latest)
    return ceiling_reason(config, component, impl, sample, paid, stale_reason)


def written_reasons(args: argparse.Namespace) -> tuple:
    """``(forced, differs)``; one that is not written as it has to be is a ``RunError``."""
    try:
        return force_questions.answers(args.force), check_differs(args.differs) if args.differs is not None else ""
    except ValueError as exc:
        raise RunError(str(exc)) from exc


def guard_findings(config: Config, component: str, impl: str, sample: str, args: argparse.Namespace) -> tuple:
    """``(forced, differs, ceiling reason, public reason, public lines)``; an unreadable flag is a ``RunError``."""
    forced, differs = written_reasons(args)
    try:
        capped = capped_reason(config, component, impl, sample)
        public, lines = public_reason(config, component, impl)
    except ValueError as exc:
        raise RunError(str(exc)) from exc
    return forced, differs, capped, public, lines


def check_guards(config: Config, component: str, impl: str, sample: str, args: argparse.Namespace,
                 say: Callable[[str], None]) -> List[str]:
    """Refuse (``RunError``) a run that cannot inform a decision, unless it says why it runs anyway; the notes to record in
    ``details`` are returned. The ceiling guard and the public-first guard are in ``esoi.optimization.when_metrics_are_run.run_guards``."""
    forced, differs, capped, public, lines = guard_findings(config, component, impl, sample, args)
    notes: List[str] = []
    for line in lines:
        say(f"Public result: {line}")
    over = forced.get("run-past-the-ceiling", "")
    settle(capped, over, f"`{impl}` is not run: {capped}. {force_questions.ask('run-past-the-ceiling')}", f"forced past ceiling: {over}", notes)
    despite = forced.get("run-despite-a-public-result", "")
    if public and not (differs or despite):
        raise RunError(f"`{impl}` is not run: {public}. {force_questions.ask('run-despite-a-public-result')}")
    notes += [f"differs from public: {differs}" if differs else f"forced past public result: {despite}"] if public else []
    return notes


def settle(reason: str, forced: str, refusal: str, note: str, notes: List[str]) -> None:
    """Refuse a run a guard stopped unless it was forced; a forced one leaves its note."""
    if reason and not forced:
        raise RunError(refusal)
    if reason:
        notes.append(note)
