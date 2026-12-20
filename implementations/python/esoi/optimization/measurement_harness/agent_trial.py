"""``esoi run COMPONENT --impl NAME --brief [--scenario ID]`` and ``--submit FILE``: the two extra calls of an arm that an agent carries out
(a walk, a trial) and not code. The arm's module defines ``brief(case_or_None, cases, config) -> str`` and ``submit(path, cases, config) -> (case id or None, message)``;
a submission is also scored at once as the one case it covers (an unrecorded run, so `esoi next` sees that part done), and a plain run then scores what was submitted and ``--record`` logs it like any other arm, so the leaderboard and the cascade read it."""
from __future__ import annotations

import argparse
import importlib
from typing import Callable, List

from esoi.optimization.measurement_harness.case_loading import load_cases
from esoi.optimization.measurement_harness.run_errors import RunError
from esoi.structure.intent_registry.config import Config

FLAGS = ("--brief", "--submit")


def asks_for_trial(argv: List[str]) -> bool:
    """Whether the command line is a brief or a submission and not a run."""
    return any(word in FLAGS or word.startswith("--submit=") for word in argv)


def carries_brief(config: Config, component: str, arm: str) -> bool:
    """Whether the arm is one an agent carries out: its module defines ``brief`` and ``submit``."""
    from esoi.optimization.measurement_harness.component_folder import prepare_path
    prepare_path(config)
    try:
        module = importlib.import_module(f"{component}.impls.{arm}")
    except ImportError:
        return False
    return hasattr(module, "brief") and hasattr(module, "submit")


def agent_trial(component: str, argv: List[str], config: Config, say: Callable[[str], None]) -> int:
    """Print an arm's brief, or validate and store its submission; 0 when it worked, 2 when the submission is rejected."""
    ap = argparse.ArgumentParser(prog=f"esoi run {component}")
    ap.add_argument("--impl", required=True)
    ap.add_argument("--brief", action="store_true", help="print what an agent needs to carry out the arm")
    ap.add_argument("--scenario", default=None, metavar="ID[,ID]", help="with --brief: the case (or comma-separated cases) to brief (default: the list of cases)")
    ap.add_argument("--submit", default=None, metavar="FILE", help="validate the agent's result file and store it")
    args = ap.parse_args(argv)
    try:
        arm = importlib.import_module(f"{component}.impls.{args.impl}")
    except ModuleNotFoundError as exc:
        raise RunError(f"{component} has no implementation {args.impl!r} to brief or submit to") from exc
    if not (hasattr(arm, "brief") and hasattr(arm, "submit")):
        raise RunError(f"{args.impl} is code, not an agent's walk: it defines no brief and submit")
    cases = load_cases(component, config)
    if args.submit:
        case_id, message = arm.submit(args.submit, cases, config)
        say(message)
        if case_id:   # the part this submission covers is scored now, unrecorded, so the run log (and `esoi next`) shows it done
            from esoi.optimization.measurement_harness.run_component import run_component
            score = importlib.import_module(f"{component}.score")
            run_component(component, score.score_case, ["--impl", args.impl, "--only", case_id, "--fresh"], config, lambda *_: None, guards=False)
        return 0 if case_id else 2
    chosen: List = [None]
    if args.scenario:
        chosen = []
        for wanted in args.scenario.split(","):
            case = next((c for c in cases if str(c["id"]) == wanted.strip()), None)
            if case is None:
                raise RunError(f"{component} has no case {wanted!r}; known: {', '.join(str(c['id']) for c in cases)}")
            chosen.append(case)
    say(("\n\n---\n\n").join(arm.brief(case, cases, config) for case in chosen))
    return 0
