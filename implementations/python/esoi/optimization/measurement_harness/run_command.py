"""The `esoi run` command line: run one component's arm, or re-run what is stale."""
from __future__ import annotations

import importlib
from typing import Callable, List

from esoi.terminal_text import failure
from esoi.optimization.leaderboard import gate_cases
from esoi.optimization.measurement_harness.agent_trial import agent_trial, asks_for_trial
from esoi.optimization.measurement_harness.component_folder import discover_components, prepare_path
from esoi.optimization.measurement_harness.rerun_stale import rerun_stale
from esoi.optimization.measurement_harness.run_component import run_component
from esoi.optimization.measurement_harness.run_errors import NothingDue, PendingNetwork, RunError, SetupError, TierNotReached
from esoi.optimization.when_metrics_are_run.interface import run_log
from esoi.structure.intent_registry.config import Config


def run_cli(argv: List[str], config: Config, say: Callable[[str], None] = print) -> int:
    """``esoi run <component> --impl <name> [flags]``, or ``esoi run --stale`` to re-run what is stale."""
    prepare_path(config)
    if argv and argv[0] == "--stale":
        include = [argv[i + 1] for i, word in enumerate(argv[:-1]) if word == "--include"]
        from esoi.structure.intent_registry import intents
        with intents.session():   # the specification folders are found once for the whole listing
            return rerun_stale(config, say, record="--no-record" not in argv, include_paid="--include-paid" in argv,
                               include=include, full="--full" in argv, plan="--plan" in argv, run_all="--all" in argv,
                               for_decision="--for-decision" in argv)
    components = discover_components(config)
    if argv and not argv[0].startswith("-") and (lacking := what_is_missing(config, argv[0], components)):
        say(failure(f"{lacking}"))
        return 2
    if not argv or argv[0] not in components:
        say("usage: esoi run <component> --impl <name> [--only IDS|PATTERN | --failed] [--sample N] [--max-calls N] [--cassette DIR [--cassette-only]] [--keep-going REASON] [--fallback] [--fresh] [--record] [--differs WHAT] [--force REASON]  |  esoi run <component> --impl <name> --brief [--scenario ID] | --submit FILE (an arm an agent carries out)  |  esoi run --stale [--plan] [--full] [--for-decision | --all] [--include-paid | --include COMPONENT/IMPL]")
        say("Components: " + (", ".join(components) or "none found under " + config.evaluation_dir))
        return 2
    score = importlib.import_module(f"{argv[0]}.score")
    if "--impl" not in argv and not any(a.startswith("--impl=") for a in argv):   # no implementation named: the selected one runs, and what it is said plainly
        from esoi.optimization.leaderboard.selected_implementation import for_component
        from esoi.optimization.measurement_harness.arm_loading import load_impl
        chosen = for_component(config, argv[0])
        if chosen and chosen["id"]:
            ran, note = chosen["id"], ""
            try:
                load_impl(ran, argv[0], config)
                stub = config.evaluation / argv[0] / "impls" / f"{ran}.py"
                if stub.is_file() and "NotImplementedError(\"write the " in stub.read_text(encoding="utf-8"):   # the stub `esoi new implementation` wrote is no code yet
                    raise ImportError("a stub")
            except Exception:
                if "--fallback" not in argv:   # the owner's choice has no code: running another would silently ignore it
                    how = (f"its code is only the stub in {chosen['stub']}: write it there" if chosen.get("stub") else f"add code: `esoi new implementation {chosen.get('solution', 'SOLUTION')} {chosen['id']} --apply`")
                    say(failure(f"The selected implementation {chosen['id']} has no code. To make it run, {how}; `--fallback` runs {chosen['runs'] or chosen['declared'] or 'the declared one'} instead"))
                    return 2
                ran = chosen["runs"] or chosen["declared"] or chosen["id"]
                note = f"selected {chosen['id']} has no code; ran {ran} instead (--fallback, logged: silent fallbacks target 0)"
                from esoi.runtime.run_a_solution_flow import run_records
                run_records.record_fallback(chosen.get("solution", ""), chosen["id"], ran, config.root)
            argv = [a for a in argv if a != "--fallback"]
            say(note or f"No --impl given: running the selected implementation, {ran} ({chosen['source']})")
            argv = [argv[0], "--impl", ran] + argv[1:]
    try:
        if asks_for_trial(argv[1:]):   # an arm an agent carries out: its brief, or the agent's result
            return agent_trial(argv[0], argv[1:], config, say)
        outcome = run_component(argv[0], score.score_case, argv[1:], config, say)
        record_failed_cases(config, argv, outcome)
        if run_log.is_outage(outcome[0]) or gate_cases.failed_ids(outcome[0]):   # nothing was measured, or a case that must pass failed: a script must not go on
            return 1
    except (NothingDue, PendingNetwork) as exc:   # informs; it is not a failure
        say(f"{exc}")
        return 0
    except TierNotReached as exc:   # refused before anything ran: not a failure of the solution
        say(failure(f"{exc}"))
        return 2
    except SetupError as exc:   # a file of the measurement, not the implementation: no failure to recover from
        say(failure(f"{exc}"))
        return 2
    except RunError as exc:
        record_run_failure(config, argv, exc)
        say(failure(f"{exc}"))
        return 2
    except ModuleNotFoundError as exc:
        record_run_failure(config, argv, exc)   # an implementation folder that is not there yet: say what to add, not a traceback
        name = exc.name or ""
        if name.startswith(argv[0] + ".") or name == argv[0]:
            impl = argv[argv.index("--impl") + 1] if "--impl" in argv and argv.index("--impl") + 1 < len(argv) else "NAME"
            say(f"{argv[0]} has no code for the implementation {impl!r} yet ({name} is missing): add {config.evaluation_dir}/{argv[0]}/impls/{impl}.py with a `build(meter)` that returns a function of (kind, args), "
                f"or declare it in the code with `@implementation` and run `esoi specs sync`")
            return 2
        raise
    except BrokenPipeError:
        raise   # the reader of the output went away: not a failure of the solution
    except Exception as exc:   # an arm that crashed: a plain line and a failure record, so `esoi next SOLUTION` returns the recovery
        record_run_failure(config, argv, exc)
        say(failure(f"{argv[0]} stopped on {type(exc).__name__}: {exc}. It is recorded as a failure of the solution it measures: `esoi next SOLUTION_ID` offers retry, see the failure, or roll back the change"))
        return 2
    return 0


def what_is_missing(config: Config, name: str, components: List[str]) -> str:
    """Why a component or solution that is named can't be run yet, and the command or file that completes it; empty when it can, or when nothing here has that name."""
    from esoi.structure.intent_registry.registry import load
    from esoi.structure.intent_registry.specs_edit import is_coded
    component = name.replace("-", "_")
    solution = next((r["solution_id"] for r in load(config).every_solution() if r.get("solution_id", "").replace("-", "_") == component), "")
    folder = f"{config.evaluation_dir}/{component}"
    held = next((f for f in ("cases.json", "cases.csv") if (config.root / folder / f).is_file()), "")
    if name in components:
        if held == "cases.csv" and "def load_cases" not in (config.root / folder / "score.py").read_text(encoding="utf-8") and len((config.root / folder / held).read_text(encoding="utf-8").split()) < 2:
            return f"{folder}/{held} has no cases yet, only its header: add one line for each case"
        return ""
    if component in components:
        return f"the component of {solution or name} is named {component}: `esoi run {component} --impl NAME`"
    if (config.root / folder).is_dir():
        lacks = [f"{folder}/score.py (how a case is scored)"] + ([] if held else [f"{folder}/cases.json (the cases)"])
        return f"{component} can't run yet: missing {' and '.join(lacks)}" + (f". `esoi new metric {solution} \"WHAT IT MEASURES\" --apply` writes what is missing" if solution and is_coded(config, solution) else "")
    if solution and not is_coded(config, solution):
        return (f"no code is declared for {solution}, so there is nothing to run. If people carry it out, note how each try went: `esoi attest {solution} ALTERNATIVE --result pass`"
                + (f". If it is code, `esoi new solution {solution} --apply` writes where it goes, with cases" if config.package_dir else ""))
    if solution:
        return f"{solution} has no cases to run yet: `esoi new metric {solution} \"WHAT IT MEASURES\" --apply` writes the first one and its scorer"
    return ""


def record_failed_cases(config, argv: list, outcome) -> None:
    """A run of the selected implementation that fails cases against its metric is a failure of the solution it measures, as an error is; a run that passes every case closes the earlier failures."""
    try:
        rows = outcome[1] if isinstance(outcome, tuple) and len(outcome) > 1 else []
        if not rows or "--only" in argv:
            return
        from esoi.runtime.run_a_solution_flow import run_records
        from esoi.structure.intent_registry.registry import harness_arms, load
        impl = argv[argv.index("--impl") + 1] if "--impl" in argv and argv.index("--impl") + 1 < len(argv) else ""
        failed = [r.get("id") for r in rows if not r.get("ok")]
        raised = [error for r in rows if (error := run_log.raised(r))]   # an error in the implementation's code
        from esoi.optimization.leaderboard.selected_implementation import selected_implementation
        for row in load(config).every_solution():
            if any(comp == argv[0] for comp, _ in harness_arms(config, row.get("metric_command", ""))):
                chosen = selected_implementation(config, row["solution_id"]) or {}
                selected = impl in (chosen.get("id"), chosen.get("arm"))
                if raised or (failed and selected):   # failing cases of an implementation that is not selected are a metric result, not a failure to recover from; an error always is
                    if raised:   # "raised RuntimeError: boom": the error keeps its own name and message, said once
                        kind, _, message = raised[0].partition(": ")
                        error: BaseException = type(kind or "RuntimeError", (Exception,), {})(message or kind)
                    else:
                        error = RuntimeError(f"{len(failed)} of {len(rows)} cases failed ({', '.join(map(str, failed[:5]))})")
                    run_records.record_failure(row["solution_id"], impl, list(argv[1:]), error, config.root, f"esoi run {argv[0]}")
                else:
                    run_records.resolve_failures(row["solution_id"], config.root, impl)
    except Exception:
        pass


def record_run_failure(config, argv: list, error: BaseException) -> None:
    """A failed run of a measured component is a failure of the solutions it measures (``.esoi_cache/failures.json``), not only a failed flow step."""
    try:
        from esoi.runtime.run_a_solution_flow import run_records
        from esoi.structure.intent_registry.registry import harness_arms, load
        impl = argv[argv.index("--impl") + 1] if "--impl" in argv and argv.index("--impl") + 1 < len(argv) else ""
        for row in load(config).every_solution():
            if any(comp == argv[0] for comp, _ in harness_arms(config, row.get("metric_command", ""))):
                run_records.record_failure(row["solution_id"], impl, list(argv[1:]), error, config.root, f"esoi run {argv[0]}")
    except Exception:
        pass
