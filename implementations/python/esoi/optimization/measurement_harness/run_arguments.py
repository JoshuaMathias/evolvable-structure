"""The command line of ``esoi run <component>`` and the choice of which cases it runs."""
from __future__ import annotations

import argparse
import fnmatch
from dataclasses import dataclass
from typing import Any, Dict, List

from esoi.optimization.measurement_harness.case_loading import stratified_sample
from esoi.optimization.measurement_harness.run_errors import RunError
from esoi.optimization.when_metrics_are_run.interface import failed_cases
from esoi.structure.intent_registry.config import Config


def build_parser(component: str) -> argparse.ArgumentParser:
    """The argument parser of one component's run."""
    ap = argparse.ArgumentParser(prog=f"esoi run {component}", description=f"Evaluate the {component} component on its own.")
    ap.add_argument("--impl", required=True, help="Implementation name (impls/<name>.py) or module:build (left out, `esoi run COMPONENT` runs the selected one: see `esoi select`)")
    ap.add_argument("--only", default=None, help="Comma-separated case ids, run once each; a pattern ('OVR-*') names a set of cases, taken in order like a tier")
    ap.add_argument("--failed", action="store_true",
                    help="Run only the cases whose latest run (of this implementation, on these cases) failed; cannot be combined with --only or --sample")
    ap.add_argument("--fallback", action="store_true", help="With no --impl, when the selected implementation has no code (or only the stub `esoi new implementation` wrote), run the one the code declares instead of refusing")
    ap.add_argument("--keep-going", nargs="?", const="", default=None, metavar="REASON",
                    help="Survey: run every case past its failures, to see all the kinds of failure at once. A run that may spend money needs the reason, no failure waiting to be fixed, and a few passing cases")
    ap.add_argument("--fresh", action="store_true",
                    help="Run every case again: with --record, another independent run beside the one there is")
    ap.add_argument("--rescore", action="store_true",
                    help="After the scorer changed: score the kept answers again, and run the cases whose answers are not kept, although that may cost money (what costs nothing is done without this flag)")
    ap.add_argument("--sample", type=int, default=None, metavar="N",
                    help="Run N cases spread over the strata (same cases every time; N=3 is a prefix of N=10)")
    ap.add_argument("--max-calls", type=int, default=None, help="Stop before more model calls than this. An implementation that doesn't count its calls counts as one call each time it is used")
    ap.add_argument("--cassette", default=None, metavar="DIR",
                    help="Record every wrapped model call in DIR and replay a call it already holds without calling the model (default: [harness] cassette, else off)")
    ap.add_argument("--cassette-only", action="store_true",
                    help="With a cassette, error on a call it does not hold: proves a variant that should be free is free")
    ap.add_argument("--out", default=None, help="Results json path (default: a temporary folder)")
    ap.add_argument("--record", action="store_true", help="Write the result, each case with its first answer on this version; only cases that have none are run")
    ap.add_argument("--force", default=None, action="append", metavar="GUARD: ANSWER",
                    help="Run although a guard refuses, by answering that guard's question (the refusal asks it); once for each guard; the answer is recorded in details")
    ap.add_argument("--differs", default=None, metavar="WHAT",
                    help='Run although a public result exists, saying what differs: "harness: ...", "prompt: ...", "settings", "corpus" or "metric"')
    return ap


def build_stale_parser() -> argparse.ArgumentParser:
    """The argument parser of ``esoi run --stale``."""
    ap = argparse.ArgumentParser(prog="esoi run --stale", allow_abbrev=False, description="Measure again what is no longer current: what is free and takes seconds is run, and for the rest it says what running it takes.")
    ap.add_argument("--stale", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--plan", action="store_true", help="Say what would run and why, and run nothing")
    which = ap.add_mutually_exclusive_group()
    which.add_argument("--all", action="store_true", help="Run every one that costs no money, however long it takes")
    which.add_argument("--for-decision", action="store_true", help="Run those a decision or a release rests on")
    ap.add_argument("--full", action="store_true", help="Run every case, not the sample the latest result used")
    ap.add_argument("--include", action="append", default=[], metavar="COMPONENT/IMPL", help="Run this one too, even if it costs money (can be repeated)")
    ap.add_argument("--include-paid", action="store_true", help="Run also those that may cost money")
    ap.add_argument("--no-record", action="store_true", help="Show the results without keeping them")
    return ap


def run_help() -> str:
    """The help of ``esoi run``: its two forms, one after the other. It needs no project."""
    return (build_parser("COMPONENT").format_help() + "\nWhere a person or an AI agent carries a way out: --brief [--scenario ID] prints what to do, and --submit FILE takes the result.\n\n"
            + build_stale_parser().format_help() + "\nIt ends with 0 when the run is done, 1 when a case that must pass failed or nothing could be measured, and 2 when it could not begin.")


@dataclass(frozen=True)
class Target:
    """What is being run: the configuration, the component, the implementation and the digest of the cases."""
    config: Config
    component: str
    impl: str
    cases_sha: str


def failed_case_names(args: argparse.Namespace, target: Target) -> str:
    """The cases that failed last time, comma-joined, for ``--failed``; raises ``RunError`` when none are logged or other cases were named."""
    if args.only or args.sample is not None:
        raise RunError("--failed already names the cases to run (the ones that failed last); drop --only or --sample")
    failing = failed_cases(target.config.root / target.config.runs_log, target.component, target.impl, target.cases_sha)
    if not failing:
        raise RunError(f"no failing case is logged for {target.impl} on these cases, so there is nothing to rerun "
                       f"(the log is {target.config.runs_log}); run it without --failed")
    return ",".join(failing)


def matches_any(case_id: str, names: List[str]) -> bool:
    return any(case_id == n or ("*" in n and fnmatch.fnmatchcase(case_id, n)) for n in names)


def narrow_cases(args: argparse.Namespace, component: str, cases: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """The cases ``--only`` names (ids or patterns), then the ``--sample`` spread over them."""
    if args.only:
        names = [c.strip() for c in args.only.split(",")]
        cases = [c for c in cases if matches_any(str(c["id"]), names)]
        if not cases:
            raise RunError(f"--only {args.only!r} matches no case of {component}")
    if args.sample is not None:
        if args.sample < 1:
            raise RunError("--sample needs a number of cases of at least 1")
        cases = stratified_sample(cases, args.sample)
    return cases
