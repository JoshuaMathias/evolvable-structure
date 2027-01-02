"""Run one implementation of a solution over that solution's cases, and record the result with its provenance.

A component is a folder under the evaluation directory with a ``score.py`` (``score_case(fn, case)``, optionally
``aggregate(rows)`` for a headline, recorded as the row's ``details``, and ``load_cases()`` when the cases live elsewhere), ``cases.json`` (or
``cases.csv``) and ``impls/<name>.py`` exposing ``build(meter) -> fn``. The harness never imports a solution by
name, so a new implementation is one new function; ``--impl module:build`` also accepts one that lives outside
the repository. ``esoi run <component> --impl <name>`` drives it:

  * ``CallMeter`` counts every model call a run makes, so cost is checked against the harness, not guessed;
    ``--max-calls`` aborts a run that exceeds its budget (``BudgetExceeded``).
  * the plain command works the tier in hand one case at a time, in the order the recorded results of each case give, says why each is next and
    stops at the first failure (``case_choice``, ``when_metrics_are_run.tier_plan``). ``--record`` counts the first answer of each case on this version.
  * ``--only`` runs named cases (a pattern such as ``OVR-*`` names a set that is worked like a tier), ``--sample N`` runs N cases spread over the strata (the same cases every time;
    a smaller N is a prefix of a larger one, so a cheap first run is part of the bigger run).
  * cases of a tier are refused while an earlier stage of the metric has not passed for the implementation (``tier_order``).
  * ``--record`` appends the summary to the results log with ``git_sha`` (suffixed ``-dirty`` when the measured
    code has uncommitted changes) and ``cases_sha`` (a hash of the case files), the provenance the leaderboard
    and the check (rules S16, S20) rely on, and ``sample`` (``sample:N`` for ``--sample N``, ``only:ids`` for
    ``--only``, blank for the full set), so the leaderboard compares arms only on the same cases.
  * an implementation needs no ``impls/<name>.py`` wrapper when the code declares it (``@implementation`` in
    ``esoi.runtime.implementation_selection.declare``): the harness imports the module the specifications name, and calls the implementation with each case's
    ``args`` as keyword arguments (a ``score.py`` may define ``adapt(implementation, meter) -> fn`` to say otherwise).
    Wrapper files stay for baselines and reference arms, and for implementations that need the meter.
  * an arm that meters a deterministic stand-in for a model (it counts the calls the real model would make, with no
    tokens) declares ``SIMULATED = True``: its runs record model ``simulated`` and cost 0.0, it is never treated as paid,
    and the leaderboard compares it on calls.
  * ``esoi run --stale`` re-runs a stale arm on the sample its latest row used (``--full`` runs the whole set), and a
    rival on the selected arm's sample, so a re-record stays comparable.
"""
from __future__ import annotations

import argparse
import importlib
import inspect
import json
import time
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Dict, List, NamedTuple, Optional, Tuple

from esoi.terminal_text import amount, figure, sentence
from esoi.structure.intent_registry import intents, registry
from esoi.structure.intent_registry.interface import circumstances
from esoi.optimization.leaderboard import gate_cases, results_log
from esoi.optimization.leaderboard.case_identity import cases_now
from esoi.optimization.measurement_harness import balance, kept_answers
from esoi.optimization.measurement_harness.resource_metering.interface import cassette as cassettes
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import builds_on, stale_reason
from esoi.optimization.measurement_harness.arm_loading import counts_calls, each_use_counts, load_impl, spelled
from esoi.optimization.measurement_harness.resource_metering.interface import CallMeter
from esoi.optimization.measurement_harness.case_choice import SPEND_STOP, Choice, Request, choose, what_it_costs
from esoi.optimization.measurement_harness.case_loading import load_cases
from esoi.optimization.measurement_harness.check_guards import check_guards, written_reasons
from esoi.optimization.measurement_harness.tier_order import tier_order_notes
from esoi.optimization.measurement_harness.offline_guard import OfflineGuard, refuse_offline_network
from esoi.optimization.measurement_harness.per_case_log import write_per_case
from esoi.optimization.measurement_harness.record_result import record_result
from esoi.optimization.measurement_harness.record_slices import record_slices
from esoi.optimization.measurement_harness.run_arguments import Target, build_parser, failed_case_names
from esoi.optimization.measurement_harness.run_cases import Tools, run_cases
from esoi.optimization.measurement_harness.resource_metering.interface import case_costs, run_cost
from esoi.optimization.measurement_harness.run_errors import NoCases, RunError
from esoi.optimization.when_metrics_are_run.interface import SIMULATED_MODEL, declared_live, declares_simulated, impl_path, run_guards, run_log, tier_plan
from esoi.optimization.measurement_harness import foundation_parts
from esoi.runtime.implementation_selection import variants
from esoi.structure.intent_registry.config import Config


def cassette_folder(config: Config, given: Optional[str]) -> Optional[Path]:
    """The cassette folder: ``--cassette``, else ``[harness] cassette`` (relative to the repository root), else None (off)."""
    chosen = given or (config.harness.get("cassette") if isinstance(config.harness, dict) else "") or ""
    if not chosen:
        return None
    path = Path(str(chosen)).expanduser()
    return path if path.is_absolute() else (config.root / path if not given else Path(str(chosen)))


def details_text(headline: Any, limit: int = 300) -> str:
    """The recorded ``details`` cell for a component's ``aggregate(rows)``: a mapping becomes ``key=value`` pairs joined by
    ``; `` (secondary numbers such as nDCG next to the pass count), anything else its text; clipped to ``limit``."""
    if isinstance(headline, dict):
        text = "; ".join(f"{key}={value}" for key, value in headline.items())
    else:
        text = "" if headline is None else str(headline)
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def make_meter(config: Config, component: str, impl: str, args: argparse.Namespace) -> Tuple[CallMeter, Optional[OfflineGuard]]:
    """The call meter of a run, with its offline guard (None when the arm is declared live) and its cassette, if any."""
    meter = CallMeter(args.max_calls)
    none_allowed = args.max_calls == 0 and not counts_calls(config, component, impl)      # nobody can count what it calls, so what could be a call is refused
    guard = None if declared_live(config, component, impl, args.max_calls) and not none_allowed else OfflineGuard(meter, none_allowed)
    meter.offline = guard is not None
    chosen = cassette_folder(config, args.cassette)
    if args.cassette_only and not chosen:
        raise RunError("--cassette-only needs a cassette: pass --cassette DIR or set [harness] cassette in the configuration")
    if chosen:
        try:
            meter.cassette = cassettes.Cassette(chosen, only=args.cassette_only)
        except ValueError as exc:
            raise RunError(str(exc)) from exc
    meter.access = config.balance.get(component)
    return meter, guard


@dataclass(frozen=True)
class Run:
    """The run being driven: what it measures, how it was asked for, the cases chosen and the foundations it composes."""
    config: Config
    component: str
    impl: str
    args: argparse.Namespace
    say: Callable[[str], None]
    sample: str
    builds: list
    circs: Any
    cases: List[Dict[str, Any]]
    stops: object = False    # a recorded run's stop rule: False (run every case), or after how many failing cases it stops (its stage's stop rule)
    stop_why: str = ""
    choice: Optional[Choice] = None


def build_summary(run: Run, rows: List[Dict[str, Any]], reused: Dict[str, Any], own_at: Tuple, meter: CallMeter) -> Dict[str, Any]:
    """The run's summary row: counts, spend (own plus reused) and the model."""
    config, component, impl = run.config, run.component, run.impl
    held = [r for r, c in zip(rows, run.cases) if c.get("heldout")]
    return dict(component=component, impl=impl, cases=len(rows), passed=sum(bool(r["ok"]) for r in rows),
                dev=f"{sum(bool(r['ok']) for r in rows if r not in held)}/{len(rows) - len(held)}",
                heldout=f"{sum(bool(r['ok']) for r in held)}/{len(held)}",
                model_calls=own_at[0] + reused["calls"], tokens_in=own_at[1] + reused["tokens_in"],
                tokens_out=own_at[2] + reused["tokens_out"],
                cli_reported_cost_usd=round(own_at[3] + reused["cost"], 12),
                seconds=round(sum(float(r.get("seconds") or 0) for r in rows), 7),      # of the cases themselves, also of those that an earlier run measured
                model=SIMULATED_MODEL if declares_simulated(impl_path(config, component, variants.base_of(impl))) else meter.model,
                sample=run.sample, **gate_cases.fields(load_cases(component, config), run.cases, rows))


class Totals(NamedTuple):
    """What a run passed, out of how many, and what it cost."""
    passed: int
    total: int
    cost: Any


def score_summary(run: Run, summary: Dict[str, Any], parts: list, rows: list) -> Totals:
    """Add the balanced score (blended with the foundation's parts when there are any); returns the run's totals."""
    config, component, builds = run.config, run.component, run.builds
    cost, table = run_cost(config, summary, summary["model"]), config.balance.get(component)
    summary.update(foundation_parts.blend(config, summary, cost, parts, builds, table, rows) if parts else
                   balance.balanced(balance.credits_of(rows), case_costs(config, summary, rows), [r["seconds"] for r in rows], table))
    if "balanced" in summary:
        summary.update(score_basis=balance.BY_CASE, slowest_case=max(r["seconds"] for r in rows) if rows else "")
    elif table:
        summary["score_basis"] = balance.TOTAL_ONLY
    return Totals(summary["passed"], summary["cases"], run_cost(config, summary, summary["model"]) if parts else cost)


def say_totals(run: Run, summary: Dict[str, Any], totals: Totals, parts: list, rows: list) -> None:
    """Print the run's headline line and the notes that explain how to read it."""
    say, component, (passed, total, cost) = run.say, run.component, totals
    say(f"\nComponent {component} / {run.args.impl}: {passed}/{total} passed (dev {summary['dev']}, held-out "
        f"{summary['heldout']}), {summary['model_calls']} model calls, {summary['tokens_in']} in / {summary['tokens_out']} out tokens, "
        f"cost {'$' + figure(cost) if cost != '' else 'unknown (no price for the model in `prices`)'}, {figure(summary['seconds'])}s")
    if parts:   # the composed headline weights each part by its share, so its counts are not the raw ones that dev and held-out add up
        raw = foundation_parts.sum_ratio([summary["dev"], summary["heldout"]])
        say(f"Note: {passed}/{total} is the share-weighted equivalent (accuracy times cases); the raw counts are {raw} cases passed, "
            f"dev {summary['dev']} and held-out {summary['heldout']}. A score over several repositories is {foundation_parts.UNCHECKED}")
    if not summary["model_calls"] and cost not in ("", 0, 0.0):
        say(f"Note: no model was called, so the ${figure(cost)} is not money spent: it is the charge the arm's meter priced from the configuration "
            f"(store size, selected context size, source reads), which the balanced score weighs as cost")
    if failed := gate_cases.failed_ids(summary):   # a gate case fails the run whatever the pass rate
        say(gate_cases.in_plain_words(failed))
    elif missing := gate_cases.not_run(summary):
        say(f"Note: only {missing[0]} of {missing[1]} gate cases were run, so the gates are not shown to hold; an arm is promoted only on a run of every gate case")
    if "balanced" in summary:
        priced = f"${figure(summary['cost_per_case'])}/case (${figure(cost)} in all)" if summary["cost_per_case"] != "" else "cost unknown"
        say(f"Balanced score {summary['balanced']}, the mean of its cases: accuracy {summary['accuracy']}, {priced}, {figure(summary['seconds_per_case'])}s/case "
            f"(slowest {figure(summary['slowest_case'])}s); weights and budgets: [balance.{component}] in the configuration")
    elif component in run.config.balance:
        say(f"No balanced score: what each case cost{' or took' if parts else ''} isn't known, only the total, and [balance.{component}] counts it case by case")
    elif (found := balance.grades(rows)) and component not in run.config.balance and any(g != bool(r["ok"]) for g, r in zip(found, rows)):
        say(f"Note: each case has a score of its own, {sum(found) / len(found):.4g} on average, and only pass or fail decides yet. To decide by the scores, write in esoi.toml, then run each implementation again:")
        say(balance.by_score(component))


def add_component_headline(summary: Dict[str, Any], score: Any, rows: list, component: str, say: Callable[[str], None]) -> None:
    """The component's own headline (``aggregate``) and its hard fail (``disqualify``), when its scorer defines them."""
    if hasattr(score, "aggregate"):
        headline = score.aggregate(rows)
        say(f"Component {component}: {headline}")
        summary["details"] = details_text(headline)
    if hasattr(score, "disqualify") and (barred := score.disqualify(rows)):   # a hard fail: the run records a zero balanced score, so it cannot rank
        summary["balanced"] = 0.0
        summary["details"] = f"DISQUALIFIED {barred}; {summary.get('details', '')}".strip("; ")
        say(f"Component {component}: DISQUALIFIED, {barred}")


def run_notes(meter: CallMeter, reused: Dict[str, Any], parts: list, builds: list) -> List[str]:
    """The notes a run adds to its details: refused calls, replays, reused cases, foundation parts and source reads."""
    notes: List[str] = []
    if meter.attempted:
        notes.append(f"offline guard refused {amount(meter.attempted, 'attempted model call')} (metered {meter.calls}); declare the arm live (PAID = True) to call a model")
    if meter.calls_replayed:
        notes.append(f"replayed {amount(meter.calls_replayed, 'model call')} from the cassette (replayed cost: {meter.replayed_tokens_in} in / "
                     f"{meter.replayed_tokens_out} out tokens, ${figure(meter.replayed_cost_usd)}, {figure(meter.replayed_seconds)}s; "
                     "not part of this row's spend)")
    if here := reused["cases"] - reused["kept"]:
        notes.append(f"reused {amount(here, 'case')} already run for this implementation version")
    if reused["kept"]:
        notes.append(f"{results_log.KEPT} {amount(reused['kept'], 'case')}, not run on this one")
    if reused["rescored"]:
        notes.append(f"scored {amount(reused['rescored'], 'kept answer')} again after the scorer changed, without running the implementation")
    notes.extend(foundation_parts.note_for(p, next(f.share for f in builds if f.name == p.name)) for p in parts)
    if meter.reads.calls or meter.reads.records:
        notes.append(f"source reads: {meter.reads.records} records, {meter.reads.bytes} bytes, {meter.reads.calls} calls")
    return notes


def record_run(run: Run, summary: Dict[str, Any], rows: list, parts: list) -> None:
    """Append the summary to the results log, with the derived slices and the foundation's per-case outcomes."""
    config, component, circs, say = run.config, run.component, run.circs, run.say
    cases = run.cases[:len(rows)]
    record_result(summary, config)
    if kept := summary.get("cases_not_kept"):
        run.say(f"Note: {kept}. Commit them together with this result, or nobody can find later what was measured")
    say(f"Recorded in {config.results}, with {Path(config.per_case).name} and {Path(config.runs_log).name} beside it")
    if summary.get("stopped"):   # a stopped run is never evidence: no slice or per-case rows that a paired test or ranking would read
        return
    if not summary["sample"].startswith("only:"):
        for part in record_slices(config, component, circs, summary, cases, rows):
            say(f"Recorded {part['sample']}: {part['passed']}/{part['cases']} (derived from this run)")
    if parts:   # the foundation's per-case outcomes join the consumer's log, so the paired test sees every case the number rests on
        key = dict(component=component, impl=summary["impl"], cases_sha=cases_now(config, component),
                   circumstances_sha=circumstances.digest(circs) if circs else "", sample=summary["sample"])
        joined = [dict(key, case_id=f"{p.name}:{r['case_id']}", heldout="", ok=r["ok"], calls=r.get("calls", 0), tokens_in=0,
                       tokens_out=0, seconds=r.get("seconds", 0), cost_usd=r.get("cost_usd", ""), circumstances="", score=score)
                  for p in parts for r, score in zip(p.per_case, foundation_parts.scores_of(config, component, p))]
        if joined:
            write_per_case(config, joined)


def tell_raised(run: Run, summary: Dict[str, Any], rows: List[Dict[str, Any]], stopped: str) -> List[str]:
    """Tell the cases that stopped on an error from those that answered wrongly: the note a recorded row keeps. A run in which every case did so measured nothing: it is marked as stopped,
    so it is kept in the log and never counts as a result, and no other implementation is chosen because of it."""
    errors = [error for row in rows if (error := run_log.raised(row))]
    if not errors:
        return []
    kind = f"{errors[0]}"[:160]
    if len(errors) < len(rows) or (stopped and not run.args.record):
        run.say(f"Note: {len(errors)} of {amount(len(rows), 'case')} raised an error instead of answering (first: {kind})")
        return [f"{len(errors)} of {amount(len(rows), 'case')} raised an error, not a wrong answer (first: {kind})"]
    summary["stopped"] = f"{run_log.EVERY_CASE_RAISED} (first: {kind})"
    run.say(f"{run_log.EVERY_CASE_RAISED} (first: {kind}). This looks like an outage, not wrong answers: it is no result of {run.impl}, and no other implementation is chosen because of it. "
            "Run again once what stopped it is back (or mend the code, if the error is the code's own)")
    return []   # the `stopped` cell says it


def finish_run(run: Run, summary: Dict[str, Any], rows: list, notes: list, stopped: str) -> None:
    """Fold the notes into the details, write ``--out`` and say how a stopped run is continued."""
    args, config, say = run.args, run.config, run.say
    if notes:
        summary["details"] = run_guards.note_details(summary.get("details", ""), notes)
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(dict(summary=summary, rows=rows), indent=1), encoding="utf-8")
        say(f"Results: {out}")
    if stopped and args.record and not summary.get("stopped"):
        summary["stopped"] = f"{stopped} after {len(rows)} of {amount(len(run.cases), 'case')}, by {run.stop_why}"
        say(f"{sentence(stopped)}, by {run.stop_why}: recorded as a stopped run, which is never a stage's result (its stage is not passed); fix it "
            "and run without --record, which takes the failing case first")
    elif stopped and not args.record:
        say(f"{sentence(stopped)}: fix it, then run the same command again, which takes the failing case first; every case run is saved in {config.runs_log}")
    elif run.choice and run.choice.queued:
        say(f"{sentence(str(run.choice.tier))}: {run.choice.plan.describe()}. Run the same command for what is next, or add --record to write the result of a settled tier")


def open_run(component: str, argv: List[str], config: Config, say: Callable[[str], None], guards: bool):
    """Read the command line and choose the cases: ``(args, choice, circumstances, implementation, cases digest)``."""
    args = build_parser(component).parse_args(argv)
    written_reasons(args)    # a mistyped flag is said before anything is decided or read
    cases = load_cases(component, config)
    if not cases:
        raise NoCases(f"{component} has no cases: what they are read from is empty. Nothing was measured")
    try:
        circs = circumstances.for_component(config, component)   # an unreadable circumstance fails here, before any model call
        circumstances.check_fields(circs, cases)
    except ValueError as exc:
        raise RunError(str(exc)) from exc
    args.impl = spelled(config, component, args.impl)
    impl = args.impl if ":" in args.impl else variants.canonical(args.impl)   # one spelling of a variant in every specification
    refuse_offline_network(config, component, impl)
    target = Target(config, component, impl, cases_now(config, component))
    if args.failed:
        args.only = failed_case_names(args, target)
    score = importlib.import_module(f"{component}.score")
    plannable = not (getattr(score, "RUNS_WHOLE_SET", False) or getattr(score, "NO_REUSE", False))   # such a scorer measures a whole set, or stored results, every time
    choice = choose(Request(target, args, cases, plannable, guards, say))
    args.queued = choice.queued or bool(choice.tier)
    ids = [str(c["id"]) for c in choice.cases]
    say(f"Component {component}: {amount(len(ids), 'case')}, implementation {args.impl}, model-call budget {args.max_calls if args.max_calls is not None else 'none'}: "
        f"{', '.join(ids[:12])}{' ...' if len(ids) > 12 else ''}")
    return args, choice, circs, impl, target.cases_sha


def foundations_to_compose(config: Config, component: str, choice: Choice, say: Callable[[str], None]) -> list:
    """The foundations whose parts the run composes: only a run that takes every case, once each, composes them."""
    declared = builds_on.declared(config, component)
    whole = not choice.queued or not (choice.plan.settled() or choice.plan.unsolved())
    if declared and (choice.sample or not whole):
        say("Note: a run of part of the set scores the consumer's own cases only; the foundation parts are not composed")
        return []
    return declared


def stop_rule(config: Config, component: str, impl: str, args: argparse.Namespace, choice: Choice, guards: bool, score: Any) -> Tuple[Any, str]:
    """``(stops, why)``: after how many failing cases the run stops, or ``False``. A run stops at its first failure, to be fixed, unless a survey was
    asked for, the scorer measures a whole set, or it is a recorded measurement whose stage runs every case."""
    if args.keep_going is not None or getattr(score, "RUNS_WHOLE_SET", False):
        return False, ""
    if not args.record:
        return True, ""
    from esoi.optimization.leaderboard.tiers import run_stop_rule
    stops, why = run_stop_rule(config, component, impl, choice.sample)
    if guards and choice.spends and not stops and not why:   # the metric itself does not ask for every case
        return True, SPEND_STOP
    return stops, why


def passed_later(choice: Choice, rows: List[Dict[str, Any]]) -> str:
    """What to say of cases that count as failed and have passed since on this version."""
    later = [str(r["id"]) for r in rows if not r["ok"] and any(o.ok and choice.version.is_current(o.version) for o in choice.plan.history.get(str(r["id"]), []))]
    return f"Counted as failed, although a later try on this version passed: {tier_plan.named(later)}. Only the first answer of each case counts, or a way that varies would look better than it is" if later else ""


def answered_after_errors(config: Config, choice: Choice, component: str, impl: str, cases_sha: str, rows: List[Dict[str, Any]]) -> List[str]:
    """The note on cases that raised an error on this version before they answered: an outage, or a way that is tried until it answers. Nobody but a person can tell which."""
    digests = {str(c["id"]): tier_plan.case_digest(c) for c in choice.cases}
    answered = {str(r["id"]) for r in rows if not run_log.raised(r)}
    found = [cid for cid in run_log.errors_before(config.root / config.runs_log, component, impl, cases_sha, choice.version.is_current, digests) if cid in answered]
    return [f"{amount(len(found), 'case')} raised an error on this version before answering ({tier_plan.named(found)}): was it an outage, or does this way often fail"] if found else []


def nothing_new(run: Run, summary: Dict[str, Any], reused: Dict[str, Any]) -> str:
    """What to say in place of recording a result that is there already: every case has its answer on this version, and the newest result holds them. Blank otherwise."""
    config, component = run.config, run.component
    row = results_log.latest_results(config.results_path, whole=not run.sample.startswith("only:")).get(component, {}).get(run.impl)
    if run.builds or reused["kept"] or reused["cases"] < len(run.cases) or row is None or (row.get("sample") or "").strip() != run.sample or stale_reason(config, component, row, False):
        return ""
    if any(abs(float(row.get(key) or 0) - float(summary.get(key) or 0)) > 1e-6 for key in ("cases", "passed", "balanced")) or bool(row.get("balanced")) != ("balanced" in summary):
        return ""
    again = f'--fresh --force "repeat-settled-cases: ANSWER"`: {what_it_costs(Target(config, component, run.impl, ""), len(run.cases))}' if run.choice.spends else "--fresh`"
    return f"Nothing new to record: each case has its answer on this version, and the result is there already ({row['passed']}/{row['cases']}, {row['date']}). Another independent run: the same command with `{again}"


def measure_run(run: Run, tools: Tools) -> tuple:
    """Run the cases (and the foundation part) under the guard and the log; ``(rows, reused, stopped, own spend, parts)``.
    What was scored stays in the log when the run is stopped or crashes."""
    meter, guard, log = tools.meter, tools.guard, tools.log
    parts: list = []
    if guard:
        guard.start()
    try:
        rows, reused, stopped = run_cases(run.choice.to_run, tools, run.say, run.stops)
        own_at = (meter.calls, meter.tokens_in, meter.tokens_out, meter.cost_usd)   # the consumer's own spend, before the foundation part
        if run.builds and not stopped:   # the foundation's part: reused when current, else run through the foundation's own scorer
            parts = foundation_parts.measure(run.config, run.component, run.impl,
                                          foundation_parts.Consumer(tools.fn, getattr(tools.score, "foundation_fn", None), meter, run.say))
    except BaseException as exc:   # Ctrl-C, a spent call budget or a crash
        log.end(f"stopped: {type(exc).__name__}")
        raise
    finally:
        if guard:
            guard.stop()
    return rows, reused, stopped, own_at, parts


def says_less(config: Config, component: str) -> str:
    """What is open where the metric of a component says that less of it is better: a score says that 1 is best, and nobody can tell which of the two score.py meant. Blank where they agree."""
    from esoi.optimization.leaderboard import closed_answers, noted_by_hand
    for metric in registry.load(config).metrics:
        words = noted_by_hand.words_of(metric)
        if closed_answers.better(words) == "lower" and component in [found for found, _ in registry.harness_arms(config, metric.get("command", ""))]:
            return (f"The metric says that less is better ({closed_answers.without_better(words)}), and score.py gives scores, of which 1 is best. {balance.AS_A_SCORE}. "
                    f"Once score.py does that, say so: `esoi new metric {metric.get('solution_ids', '').split(';')[0]} --higher-is-better --apply`")
    return ""


def run_component(component: str, scorer: Callable, argv: List[str], config: Config,
                  say: Callable[[str], None] = print, guards: bool = True) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """Drive one implementation over a component's cases; print each case; optionally record. Returns (summary, rows)."""
    args, choice, circs, impl, cases_sha = open_run(component, argv, config, say, guards)
    runs_path = config.root / config.runs_log
    notes = choice.notes + (check_guards(config, component, impl, choice.sample, args, say) if guards else [])
    notes += tier_order_notes(config, component, impl, choice.cases, load_cases(component, config), choice.sample, args, say)
    meter, guard = make_meter(config, component, impl, args)
    fn = load_impl(impl, component, config)(meter)
    if guard is None and inspect.isroutine(fn) and not counts_calls(config, component, impl):
        fn = each_use_counts(fn, meter)
        say(f"{impl} doesn't count the model calls it makes, so each time it is used counts as one, however many it makes inside, and what it costs isn't known")
    score = importlib.import_module(f"{component}.score")
    builds = foundations_to_compose(config, component, choice, say)
    with intents.one_state(config):    # only reads: asking whether each recorded version still holds
        reuse = rows_to_reuse(config, component, impl, cases_sha, args, choice, score)
    target = Target(config, component, impl, cases_sha)
    with intents.one_state(config):
        before = scored_before(target, args, choice, score)
    again, told = kept_answers.to_score_again(target, before, score, choice.spends, args.rescore)
    if told:
        say(told)
    version = choice.version
    log = run_log.RunLog(runs_path, dict(component=component, impl=impl, cases_sha=cases_sha, git_sha=version.current.split(";")[0].split("#")[0],
                                         sample=choice.sample, recorded="yes" if args.record else "no"), choice.run_id, version.current,
                         {str(c["id"]): tier_plan.case_digest(c) for c in choice.cases}, choice.scorers.now)
    log.begin("; ".join([run_log.FRESH] * args.fresh + choice.notes))
    stops, stop_why = stop_rule(config, component, impl, args, choice, guards, score)
    run = Run(config, component, impl, args, say, choice.sample, builds, circs, choice.cases, stops, stop_why, choice)
    tools = Tools(scorer, fn, score, meter, guard, log, reuse, choice.plan.heard if choice.queued else (lambda row: None), choice.inputs, again,
                  lambda case_id, heard: kept_answers.keep(config, component, impl, case_id, choice.run_id, heard), says_less(config, component))
    rows, reused, stopped, own_at, parts = measure_run(run, tools)
    run = replace(run, cases=choice.ran(rows))
    log.end("done" if not stopped else stopped.replace("stopped at", "stopped: at"))
    summary = build_summary(run, rows, reused, own_at, meter)
    totals = score_summary(run, summary, parts, rows)
    say_totals(run, summary, totals, parts, rows)
    add_component_headline(summary, score, rows, component, say)
    notes += tell_raised(run, summary, rows, stopped)
    if args.record and (said := nothing_new(run, summary, reused)):
        say(said)
        return summary, rows
    if args.record and not args.fresh and (said := passed_later(choice, rows)):
        say(said)
    for said in (failed := answered_after_errors(config, choice, component, impl, cases_sha, rows) if args.record else []):
        say(f"Note: {said}?")
    finish_run(run, summary, rows, notes + failed + run_notes(meter, reused, parts, builds), stopped)
    if args.record:
        record_run(run, summary, rows, parts)
        if not summary.get("stopped"):
            from esoi.optimization.promote_the_winner.interface import after_run
            from esoi.understanding.review_tracker import results_sheet
            for line in after_run(config, component) + results_sheet.after_run(config, component):
                say(line)
    return summary, rows


def scored_before(target: Target, args: argparse.Namespace, choice: Choice, score: Any) -> Dict[str, Dict[str, Any]]:
    """The outcome of each case that this version of the implementation has and that would hold had the scorer not changed since."""
    if args.fresh or getattr(score, "NO_REUSE", False) or (args.only and "*" not in args.only and not choice.queued) or not choice.version.committed:
        return {}
    digests = {str(c["id"]): tier_plan.case_digest(c) for c in choice.cases}
    version = choice.version
    return run_log.reusable(target.config.root / target.config.runs_log, target.component, target.impl, target.cases_sha, version.current.split(";")[0].split("#")[0], version.is_current, digests,
                            lambda kept: not choice.scorers.same(kept) and choice.inputs.still_holds(kept), args.record)


def rows_to_reuse(config: Config, component: str, impl: str, cases_sha: str, args: argparse.Namespace, choice: Choice, score: Any) -> Dict[str, Dict[str, Any]]:
    """The rows this version already has for the cases, so they are not run again: none for ``--fresh``, for named cases (asked for by name to be
    run), in the plain command (it takes only cases that are due) or for a scorer that reads stored results (``NO_REUSE``). Where a run costs something, a case confirmed on earlier versions keeps its pass (``kept``); where it is free, it is run. A recorded
    run takes the first answer of each case, passed or failed. In any other a case that still needs a pass is run again: what made it fail may have been mended where no version shows it."""
    survey = args.keep_going is not None and choice.spends
    if args.fresh or choice.queued or getattr(score, "NO_REUSE", False) or (args.only and "*" not in args.only and not survey):
        return {}
    version = choice.version
    digests = {str(c["id"]): tier_plan.case_digest(c) for c in choice.cases}
    found = run_log.reusable(config.root / config.runs_log, component, impl, cases_sha, version.current.split(";")[0].split("#")[0], version.is_current, digests,
                             lambda kept: choice.inputs.still_holds(kept) and choice.scorers.same(kept), args.record)
    if confirmed := [cid for cid in choice.plan.confirmed() if choice.spends and cid not in found]:      # not paid for again: the latest pass stands
        found.update({cid: {**row, "kept": True} for cid, row in run_log.reusable(config.root / config.runs_log, component, impl, cases_sha, version.current.split(";")[0].split("#")[0], lambda v: True,
                                                                {cid: digests[cid] for cid in confirmed}, choice.scorers.same).items() if row["ok"]})
    settled = set(found if args.record else choice.plan.settled())
    timed = balance.rounding_matters(config.balance.get(component))      # an earlier esoi wrote a short time down as 0.0
    return {cid: row for cid, row in found.items() if cid in settled and not (timed and not float(row.get("seconds") or 0))}
