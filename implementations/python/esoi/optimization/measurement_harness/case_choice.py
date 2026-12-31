"""Choose what one run covers: the next cases of the tier in work (the plain command), or every case once when a run is recorded, named or asked for whole.

The order and the reasons come from ``when_metrics_are_run.tier_plan``. This module reads the command line, finds the tier, and refuses a whole
run that may spend money while there is something to fix first."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Tuple

from esoi.terminal_text import amount, figure, sentence
from esoi.optimization.leaderboard import results_log
from esoi.optimization.measurement_harness.arm_loading import arm_targets
from esoi.optimization.measurement_harness.case_loading import sample_label
from esoi.optimization.measurement_harness.run_arguments import Target, narrow_cases
from esoi.optimization.measurement_harness.run_errors import NothingDue, RunError
from esoi.optimization.measurement_harness.seen_inputs import Inputs
from esoi.optimization.when_metrics_are_run import force_questions
from esoi.optimization.when_metrics_are_run.interface import paid_reason, run_log, tier_plan
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import VersionCheck, code_provenance, scorer_at, scorer_now
from esoi.runtime.implementation_selection import variants
from esoi.structure.intent_registry import intents

Case = Dict[str, Any]
SPEND_STOP = "the default for a run that may spend: a failure is fixed before more is spent (`--keep-going \"reason\"` surveys every case)"


@dataclass
class Choice:
    """The cases of one run and how they are run. ``queued``: the plan hands out one case at a time and hears each result."""
    cases: List[Case]
    sample: str
    plan: tier_plan.TierPlan
    version: VersionCheck
    run_id: str
    spends: bool
    queued: bool = False
    tier: str = ""
    notes: List[str] = field(default_factory=list)
    inputs: Any = None   # what the arm's cases read besides their input (``seen_inputs.Inputs``)
    scorers: Any = None  # which kept outcomes the scorer of today gave (``Scorers``)

    @property
    def to_run(self) -> Any:
        return self.plan if self.queued else self.cases

    def ran(self, rows: List[Dict[str, Any]]) -> List[Case]:
        """The case of each row, in the order the rows came."""
        return [self.plan.cases[str(r["id"])] for r in rows] if self.queued else self.cases


@dataclass(frozen=True)
class Request:
    """What was asked: the target, the parsed flags, the component's cases, whether its scorer takes a plan, and whether the guards apply."""
    target: Target
    args: argparse.Namespace
    cases: List[Case]
    plannable: bool
    guards: bool
    say: Callable[[str], None]

    @property
    def queued(self) -> bool:
        """Whether this is the plain command: nothing asks for a recorded, named, repeated or whole run."""
        args = self.args
        whole = args.record or args.fresh or args.failed or args.keep_going is not None or args.force is not None
        return self.guards and self.plannable and not whole and (not args.only or "*" in args.only)


class Scorers:
    """Whether a kept outcome was given by the scorer as it is now."""

    def __init__(self, target: Target):
        self.target = target
        with intents.one_state(target.config):
            self.now = scorer_now(target.config, target.component)
        self.then: Dict[str, str] = {}   # version -> the scorer's fingerprint at its commit

    def same(self, kept: Dict[str, Any]) -> bool:
        """An outcome from before the scorer was noted is asked of the history; when that can't tell either, of a commit this clone lacks, it is not the same. Where no git is, the version is a digest of the
        scorer too."""
        if not self.now or kept.get("scorer"):
            return (kept.get("scorer") or self.now) == self.now
        version = str(kept.get("version") or "").split(";")[0].split("#")[0]
        if version.startswith("unversioned:") or not version:
            return True
        if version not in self.then:
            with intents.one_state(self.target.config):
                self.then[version] = scorer_at(self.target.config, self.target.component, version)
        return self.then[version] == self.now


def may_spend(target: Target, args: argparse.Namespace) -> bool:
    """Whether the run may spend money: it was given a call budget, or the arm is known to call a model."""
    latest = results_log.latest_results(target.config.results_path).get(target.component, {}).get(target.impl)
    return args.max_calls is not None or bool(paid_reason(target.config, target.component, variants.base_of(target.impl), latest))


def what_it_costs(target: Target, cases: int) -> str:
    """What running so many cases again is likely to cost, by the newest result."""
    row = results_log.latest_results(target.config.results_path).get(target.component, {}).get(target.impl) or {}
    held = float(row.get("cases") or 0)
    if not held:
        return "nobody knows yet what a run of it costs"
    cost, calls = [float(row.get(key) or 0) * cases / held for key in ("cost_usd", "model_calls")]
    likely = f"about ${figure(cost)}" if cost else f"about {amount(round(calls), 'model call')}, whose price isn't known" if calls else "nothing"
    return f"{likely}, by the last result"


def choose(request: Request) -> Choice:
    """The cases this run covers, in the order the recorded results of each one give. Choosing only reads the project, and asks the same of
    it for every case, so it is judged as one state: the specification folders are found once, not once a case."""
    with intents.one_state(request.target.config):
        return chosen(request)


def chosen(request: Request) -> Choice:
    target, args = request.target, request.args
    run_id = run_log.new_run_id()
    version = VersionCheck(target.config, target.component, target.impl, code_provenance.current_sha(target.config, target.component, target.impl), run_id)
    digests = {str(c["id"]): tier_plan.case_digest(c) for c in request.cases}
    inputs = Inputs(target.config, arm_targets(target.config, target.component, target.impl))
    scorers = Scorers(target)
    history = run_log.case_history(run_log.read(target.config.root / target.config.runs_log), target.component, target.impl, target.cases_sha, digests, lambda kept: inputs.still_holds(kept) and scorers.same(kept))
    spends = may_spend(target, args)

    def planned(cases: List[Case]) -> tier_plan.TierPlan:
        return tier_plan.TierPlan(cases, history, version.current, version.is_current, request.say, recheck=version.committed or not spends)

    if request.queued:
        name, cases, sample, plan = tier_in_work(request, spends, planned)
        if plan.next_due():
            request.say(sentence(f"{name}: {plan.describe()}. It runs in that order and stops at the first failure, to be fixed"))
            return Choice(cases, sample, plan, version, run_id, spends, queued=True, tier=name, inputs=inputs, scorers=scorers)
        if plan.all_due():
            raise NothingDue(f"{sentence(name)}: {plan.describe()}. The passes on earlier versions are rechecked once the code is committed, since a result on "
                             "uncommitted code cannot be told apart from the next edit")
        request.say(sentence(f"{name}: every case is settled, so nothing is run again; `--record` writes the result, each case with its first answer on this version, or the pass it was confirmed with"))
        return Choice(plan.ordered(), sample, plan, version, run_id, spends, tier=name, inputs=inputs, scorers=scorers)
    cases = narrow_cases(args, target.component, request.cases)
    plan = planned(cases)
    if args.fresh and spends:
        request.say(f"--fresh runs {amount(len(cases), 'case')} again: {what_it_costs(target, len(cases))}")
    notes = whole_run_notes(args, plan, spends) if request.guards else []
    return Choice(plan.ordered() if request.guards else cases, sample_label(args, cases, len(request.cases)), plan, version, run_id, spends, notes=notes, inputs=inputs, scorers=scorers)


def tier_in_work(request: Request, spends: bool, planned: Callable[[List[Case]], tier_plan.TierPlan]) -> Tuple[str, List[Case], str, tier_plan.TierPlan]:
    """``(name, cases, sample label, plan)`` of the first tier with a case due, or of the last one when all are settled. Cases named by
    ``--sample`` or an ``--only`` pattern are the tier instead."""
    from esoi.optimization.leaderboard.tiers import tiers_to_run
    args, component, whole = request.args, request.target.component, request.cases
    named = args.only or args.sample is not None
    listed = [("the cases named", "")] if named else tiers_to_run(request.target.config, component, spends) or [("every case", "")]
    for place, (name, label) in enumerate(listed, 1):
        scope = args
        if label:
            kind, _, value = label.partition(":")
            scope = argparse.Namespace(only=value if kind == "only" else None, sample=int(value) if kind == "sample" else None)
        cases = narrow_cases(scope, component, whole)
        plan = planned(cases)
        if plan.all_due() or place == len(listed):
            break
        request.say(sentence(f"{name}: settled, {amount(len(cases), 'case')}"))
    return name, cases, sample_label(scope, cases, len(whole)), plan


def whole_run_notes(args: argparse.Namespace, plan: tier_plan.TierPlan, spends: bool) -> List[str]:
    """Refuse (``RunError``) a run of many cases that may spend money while it would teach less than a fix; else the notes to record. A run that
    cannot spend is never refused here, and neither is a run of named cases that stops at its first failure."""
    asked = args.keep_going is not None
    if not spends or len(plan.cases) < 2 or args.failed:
        return []
    try:
        forced = force_questions.answers(args.force)
    except ValueError as exc:
        raise RunError(str(exc)) from exc
    reason = " ".join(str(args.keep_going or "").split())
    if asked and not reason:
        raise RunError("--keep-going needs a reason here, because the run may spend money and going past a failure delays its fix: "
                       "--keep-going \"why all the failures are needed at once\". Without it, the run stops at the first failure")
    if args.fresh and not (args.only or args.cassette or args.cassette_only or reason or "repeat-settled-cases" in forced):   # a cassette replays what it holds at no cost
        raise RunError(f"--fresh repeats cases already settled on this version, and the run may spend money: leave --fresh out. {force_questions.ask('repeat-settled-cases')}")
    refused = ""
    if asked:
        refused = tier_plan.survey_refused(plan)
    elif args.record and not args.only and (known := plan.unsolved()) and (args.fresh or any(not any(plan.is_current(o.version) for o in found) for found in plan.history.values())):
        refused = f"{amount(len(known), 'case')} failed and are not solved yet ({tier_plan.named(known)})"
    if refused and "run-past-unsolved-failures" not in forced:
        raise RunError(f"The whole set is not run: {refused}. Run the same command without --record, --keep-going or --fresh: it takes the cases in order. "
                       f"{force_questions.ask('run-past-unsolved-failures')}")
    return [f"survey past failures: {reason}"] if asked else []
