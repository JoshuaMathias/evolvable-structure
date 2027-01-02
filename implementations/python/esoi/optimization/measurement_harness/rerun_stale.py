"""Re-run the arms whose recorded result no longer counts and are worth their cost, and list the rest."""
from __future__ import annotations

import importlib
from dataclasses import dataclass, field, replace
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.optimization.leaderboard import gate_cases
from esoi.optimization.leaderboard.ranking import result_words
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import current_sha, other_scorer, shared_note, stale_reasons
from esoi.optimization.measurement_harness.case_loading import sample_args
from esoi.optimization.measurement_harness.component_folder import prepare_path
from esoi.optimization.measurement_harness.kept_answers import NotRescored, scorer_spends
from esoi.optimization.measurement_harness.run_component import run_component
from esoi.optimization.measurement_harness.run_errors import PendingNetwork, RunError, TierNotReached
from esoi.optimization.when_metrics_are_run.interface import paid_reason, run_guards, run_log
from esoi.structure.intent_registry.config import Config


def stale_arms(config: Config) -> List[Tuple[str, str]]:
    """Each selected arm of the registry, then every other recorded arm of its component that competes with it (an
    ablation or validity arm is no rival). A rival recorded on other cases or another sample is included: it is not compared until it is
    re-run on the selected arm's cases and sample."""
    from esoi.optimization.leaderboard import arm_kinds, arm_selection, noted_by_hand, results_log
    from esoi.optimization.leaderboard.archived import component_archived
    from esoi.structure.intent_registry.registry import load
    latest = results_log.latest_results(config.results_path)   # every arm, even one recorded only on named cases
    arms: List[Tuple[str, str]] = []
    registry = load(config)
    for row in registry.solutions:
        comp, impl = arm_selection.selected_arm(config, row, "", registry)
        if not comp or comp == noted_by_hand.component_of(row["solution_id"]):      # what a person noted is no run that can be made again
            continue
        for arm in [(comp, impl)] + [(comp, name) for name, r in sorted(latest.get(comp, {}).items())
                                 if not arm_kinds.is_ablation(r, config.evaluation)]:
            if arm not in arms and arm[1] not in component_archived(config, comp, registry):   # no run is expected of an archived implementation
                arms.append(arm)
    from esoi.structure.intent_registry.specify_from_code import declarations
    for (comp, name), _ in sorted(declarations.kept_ways(config).items()):      # added to a kept comparison and never measured
        if (comp, name) not in arms and name not in latest.get(comp, {}) and any(one == comp for one, _ in arms) and name not in component_archived(config, comp, registry):
            arms.append((comp, name))
    return arms


@dataclass(frozen=True)
class StaleArm:
    """One arm under review: its latest whole-run row (None when never measured), whether it is the selected arm, and the run flags of the selected arm's sample."""
    config: Config
    comp: str
    impl: str
    row: Optional[Dict[str, str]]
    is_selected: bool
    flags: List[str]


@dataclass(frozen=True)
class RerunPolicy:
    """What a ``--stale`` run does with an arm worth running: record the row, include paid arms, or only plan. ``ran`` holds the summary of each arm that ran."""
    record: bool
    include_paid: bool
    plan: bool
    ran: Dict[Tuple[str, str], Dict[str, Any]] = field(default_factory=dict)


def is_new(arm: StaleArm) -> bool:
    """Whether the arm was added to a kept comparison and has no result yet."""
    from esoi.structure.intent_registry.specify_from_code import declarations
    return arm.row is None and not arm.is_selected and (arm.comp, arm.impl) in declarations.kept_ways(arm.config)


def not_rerun_reason(arm: StaleArm, for_decision: bool, named: bool, run_all: bool) -> str:
    """Empty when running a stale arm is worth its cost now, else why ``--stale`` leaves it alone. A changed file, or changed cases,
    only informs: a row is re-run automatically when it has never been measured (a selected arm), when its metric's expiration has
    passed, when a pending decision or release depends on it (``for_decision``, the selected arm only), when a person names it
    (``--include``), or with ``--all``. One that is free and over in seconds never comes here (``Seconds``)."""
    config, component, row, selected = arm.config, arm.comp, arm.row, arm.is_selected
    if run_all or named:
        return ""
    if row is None and selected:
        return ""
    if is_new(arm):
        return f"it is new, and others of this comparison may cost money, so perhaps it does too: name it with --include {component}/{arm.impl}" if any(one.startswith(f"{component}/") for one in config.paid_arms) else ""
    if selected and stale_reasons.expired_reason(config, component, row):
        return ""
    if not selected:
        return "nothing depends on it (a rival is measured when a decision needs the comparison: name it with --include)"
    if for_decision:
        return ""
    return "no pending decision or release depends on it (run `esoi run --stale --for-decision` when one does, or name the arm with --include)"


def why_stale(arm: StaleArm, full: bool) -> str:
    """Why an arm's recorded result no longer counts (empty when it is current): a changed file, case or scorer, a different sample than the
    selected arm's, a sample when ``--full`` asks for the whole set, or an expiration that has passed."""
    config, comp, row = arm.config, arm.comp, arm.row
    return (stale_reasons.stale_reason(config, comp, row) or (other_scorer(config, comp, row) if row else "") or other_sample(arm)
            or (full_reason(config, comp, row) if full else "")
            or (stale_reasons.expired_reason(config, comp, row) if arm.is_selected else ""))   # an expiration the metric or project declares and that has passed


def full_reason(config: Config, comp: str, row: Optional[Dict[str, str]]) -> str:
    """Why a sampled row no longer counts when ``--full`` asks for the whole set."""
    return "it was scored on a sample and --full asks for the whole set" if row and sample_args(config, comp, row) else ""


def other_sample(arm: StaleArm) -> str:
    """Why a rival's row is not comparable: it was scored on another sample than the selected arm's."""
    flags = arm.flags
    if not arm.row or arm.is_selected:
        return ""
    wanted = sample_args(arm.config, arm.comp, arm.row)
    if wanted == flags:
        return ""
    return f"it was scored on a different sample ({' '.join(wanted) or 'full set'}) than the selected arm ({' '.join(flags) or 'full set'}), so it is not comparable"


QUICK = 60.0   # seconds: a measurement that took no longer is repeated by ``--all`` when only shared code changed, and all that ``--stale`` runs unasked take no longer together
ONE = 10.0     # seconds: what one of those that run unasked may take


def seconds_of(arm: StaleArm) -> float:
    """What the arm's last run took, or infinity when nobody knows."""
    try:
        return float((arm.row or {}).get("seconds") or "inf")
    except ValueError:
        return float("inf")


def quick_and_free(arm: StaleArm, limit: float = QUICK) -> bool:
    """Whether measuring an arm again costs nothing and is over soon, by its last run and by what its scorer uses."""
    return seconds_of(arm) <= limit and not paid_reason(arm.config, arm.comp, arm.impl, arm.row) and not scorer_spends(importlib.import_module(f"{arm.comp}.score"), False)


@dataclass
class Seconds:
    """What is left of the time that ``--stale`` spends on results nobody asked for by name."""
    left: float = QUICK

    def cover(self, arm: StaleArm) -> bool:
        """Whether the arm is simply run: free, over in seconds, and within what is left."""
        if not quick_and_free(arm, min(ONE, self.left)):
            return False
        self.left -= seconds_of(arm)
        return True


def measure_shared(arm: StaleArm, note: str, named: bool, run_all: bool, policy: RerunPolicy, say: Callable[[str], None]) -> str:
    """An arm whose result is current although code that it shares changed: said, and measured again only when a person named it, or with ``--all`` when that is quick and free."""
    if not note or not (named or (run_all and quick_and_free(arm))):
        say(f"{arm.comp}/{arm.impl}: current" + (f"; {note}" if note else ""))
        return "current"
    return run_arm(arm, note, policy, say, asked=named, shared=True)


def rerun_one(arm: StaleArm, why: str, named: bool, policy: RerunPolicy, say: Callable[[str], None]) -> str:
    """Run (or plan) one stale arm worth running. Returns ``paid`` or ``capped`` when it was skipped, ``failed`` when it could not
    start, else ``ran``."""
    config, comp, impl = arm.config, arm.comp, arm.impl
    paid = paid_reason(config, comp, impl, arm.row)
    if paid and not (policy.include_paid or named):
        say(f"{comp}/{impl}: stale, {why}; SKIPPED because it may spend money ({paid})")
        return "paid"
    capped = "" if named else run_guards.ceiling_reason(config, comp, impl, run_guards.sample_of(arm.flags), paid, stale_reasons.stale_reason)
    if capped:
        say(f"{comp}/{impl}: stale, {why}; SKIPPED, not worth running: {capped}")
        return "capped"
    return run_arm(arm, why, policy, say, asked=named or policy.include_paid)


def run_arm(arm: StaleArm, why: str, policy: RerunPolicy, say: Callable[[str], None], asked: bool = False, shared: bool = False) -> str:
    """Report and run (or plan) one stale arm that passed the guards (``asked``: a person asked for it by name or with the paid ones, so scoring again may cost money; ``shared``: only shared code changed, so no kept outcome is used): ``planned``, ``offline``, ``failed`` or ``ran``."""
    config, comp, impl, flags, record, plan = arm.config, arm.comp, arm.impl, arm.flags, policy.record, policy.plan
    say(f"{comp}/{impl}: {why}" if shared else f"{comp}/{impl}: stale, {why}")
    if plan:
        say(f"{comp}/{impl}: would run" + (f" ({' '.join(flags)})" if flags else ""))
        return "planned"
    score = importlib.import_module(f"{comp}.score")
    try:
        summary, _ = run_component(comp, score.score_case, ["--impl", impl] + flags + ["--max-calls", "0"] * (is_new(arm) and not asked) + (["--record"] if record else ["--keep-going"]) + ["--rescore"] * asked + ["--fresh"] * shared, config,
                      lambda text: None, guards=False)
    except PendingNetwork as exc:   # offline: informs, records nothing, is not a failure
        say(f"{comp}/{impl}: {exc}")
        return "offline"
    except NotRescored as exc:   # a scorer that may call a model: a person asks for it
        say(f"{comp}/{impl}: not run, {exc}")
        return "paid"
    except TierNotReached as exc:   # an earlier tier is measured first: informs, is not a failure
        say(f"{comp}/{impl}: not run, {exc}")
        return "capped"
    except RunError as exc:   # an arm that cannot start (an unknown variant key, a bad circumstance) fails once, loudly
        say(f"{comp}/{impl}: ERROR, {exc}")
        return "failed"
    if run_log.is_outage(summary) and is_new(arm) and not asked and "--max-calls 0" in str(summary["stopped"]):      # what it was kept from doing is no failure
        say(f"{comp}/{impl}: not measured yet, because it reaches another machine, and that may cost money. To measure it: `esoi run --stale --include {comp}/{impl}`")
        return "offline"
    if run_log.is_outage(summary):
        say(f"{comp}/{impl}: ERROR, {summary['stopped']}: this looks like an outage, so it is no result; run it again")
        return "failed"
    policy.ran[(comp, impl)] = summary
    before = f", {result_words(arm.row)} before" if arm.row and result_words(arm.row) != result_words(summary) else ""
    say(f"{comp}/{impl}: run" + (f" ({' '.join(flags)})" if flags else "") + (" and recorded" if record else ", not recorded (its code has changes that are not committed)") + f": {result_words(summary)}{before}")
    if kept := summary.get("cases_not_kept"):
        say(f"  {kept}. Commit them together with the result")
    return "ran"


def cost_words(arms: List[StaleArm]) -> str:
    """What running the arms takes, by their last runs."""
    known, paid = [s for a in arms if (s := seconds_of(a)) != float("inf")], [a for a in arms if paid_reason(a.config, a.comp, a.impl, a.row)]
    dollars = sum(float((a.row or {}).get("cost_usd") or 0) for a in paid)
    took = f"about {sum(known):.0f} seconds" if known else "an unknown time"
    unknown = any(str((a.row or {}).get("cost_usd") or "").strip() == "" for a in paid)
    price = f"an unknown cost{f' beside ${dollars:.2f}' if dollars else ''}" if unknown else f"${dollars:.2f}"
    return took + (f" and {price}, with --include-paid for {amount(len(paid), 'result')} that may spend money" if paid else ", and no money")


def say_left_over(left: List[StaleArm], skipped: List[str], policy: RerunPolicy, say: Callable[[str], None]) -> None:
    """The closing lines: what was run, what was not with its cost, and how to run the paid arms that were skipped."""
    if policy.ran:
        took = round(sum(float(s.get("seconds") or 0) for s in policy.ran.values()))
        say(f"Ran {amount(len(policy.ran), 'result')} in {amount(took, 'second') if took else 'less than a second'}")
    if left:
        say(f"{amount(len(left), 'result')} not re-run. To run {'it' if len(left) == 1 else 'them'}: `esoi run --stale --all`, which takes {cost_words(left)} (`--for-decision` for those in use, `--include COMPONENT/IMPL` for one)")
    if skipped:
        say(f"Skipped {amount(len(skipped), 'paid arm')}; stage and budget them first (see the metric run policy), then run each with "
            "`esoi run <component> --impl <name> --max-calls N --record`, or "
            f"`esoi run --stale --include {' --include '.join(skipped)}`")


def gates_in_use(policy: RerunPolicy, latest: Dict[str, Dict[str, Dict[str, str]]], in_use: List[Tuple[str, str]], say: Callable[[str], None]) -> int:
    """How many selected arms failed a gate case in the result they have now, each said."""
    broken = {arm: failed for arm in in_use if (failed := gate_cases.failed_ids(policy.ran.get(arm) or latest.get(arm[0], {}).get(arm[1]) or {}))}
    for (comp, impl), failed in broken.items():
        say(f"GATE FAILED: {', '.join(failed)}, by {comp}/{impl}, which is in use (exit code 1). `esoi select --promote` says whether another may take its place")
    return len(broken)


def drops_in_use(config: Config, policy: RerunPolicy, registry: Any, say: Callable[[str], None]) -> int:
    """How many selected arms that ran now score lower than they did on the same cases by more than chance, each said; a smaller drop is said too, with what fails on it."""
    from esoi.optimization.leaderboard import arm_selection, decided, results_log, score_drop
    from esoi.optimization.leaderboard.scorer_history import with_scorers
    if not policy.ran:
        return 0
    history, per_case, count = with_scorers(config, results_log.all_results(config.results_path)), results_log.per_case_rows(config), 0
    for solution in registry.solutions:
        comp, impl = arm_selection.selected_arm(config, solution, "", registry)
        found = score_drop.dropped(history.get(comp, {}), impl, per_case) if (comp, impl) in policy.ran else None
        if found is None or score_drop.accepted(config, solution, found):
            continue
        count += found.beyond_chance
        say(f"{'DROPPED' if found.beyond_chance else 'Lower'}: {comp}/{impl}, which is in use. {found.text()}. " + (
            f"Exit code 1. To stay with it as it is now: {decided.keep_command(solution['solution_id'], impl)}" if found.beyond_chance else
            "This command lets it pass. `esoi leaderboard --no-drop` ends with 1 on any drop, and a case marked `gate` has to pass every time"))
    return count


def waiting_label(why: str) -> str:
    """How a stale row that is not re-run is described: the changed code, or the stale reason."""
    prefix = "the measured code changed since"
    return "measured code changed since " + why.split(" changed since ", 1)[-1] if why.startswith(prefix) else f"stale, {why}"


def rerun_stale(config: Config, say: Callable[[str], None] = print, record: bool = True, include_paid: bool = False,
                include: Optional[List[str]] = None, full: bool = False, plan: bool = False, run_all: bool = False,
                for_decision: bool = False) -> int:
    """Report every selected implementation, and every rival recorded beside it, whose recorded result no longer counts, and run
    and record only those worth running (``not_rerun_reason``): a changed file or changed cases is information, not an order.

    What is free and over in seconds is simply run (``Seconds``). By default another stale row is re-run when it has never been measured (a selected arm), when its metric's expiration has passed
    (never unless a metric or the project declares one), or when a pending decision or release depends on it (``for_decision``, the
    selected arm only) or a person names it (``include``). A rival, and any row nothing depends on, is listed as not re-run. Returns 1 when an arm could not run, or one in use fails a gate case.
    ``run_all`` is the old behaviour: re-run every stale arm, and measure again, where that is quick and free, a current one whose shared code changed. Each plan line says which file changed and which component owns it,
    and why the row is or is not re-run.

    Each run uses the sample of the selected arm's newest whole-run row (an ``only:`` or ``slice:`` row is never the row
    staleness is judged on), so a re-record stays comparable with its rivals; ``full`` runs the whole set instead.

    An arm that may spend money (``paid_reason``) is never run by default: it is listed as skipped with the command that
    runs it. ``include_paid`` runs them all, ``include`` (``component/impl`` names) only those.
    The recorded rows are the only progress: every run appends its row when it finishes, so a killed re-record loses just the
    arm in flight and the next ``--stale`` starts at it, skipping what is already current. ``plan`` lists each arm with its
    decision (current, would run, not re-run, skipped as paid or capped) and runs nothing."""
    from esoi.optimization.leaderboard import arm_selection, results_log
    from esoi.structure.intent_registry import intents
    from esoi.structure.intent_registry.registry import load
    prepare_path(config)
    latest = results_log.latest_results(config.results_path, whole=True)   # staleness is judged on the newest whole run, not an only: row
    registry = load(config)
    selected_arms = {arm_selection.selected_arm(config, r, "", registry) for r in registry.solutions}
    skipped: List[str] = []
    left: List[StaleArm] = []
    seconds, policy = Seconds(), RerunPolicy(record, include_paid, plan)
    failed = 0
    target: Dict[str, List[str]] = {}   # component -> run flags of its selected arm's sample
    judged: List[Tuple[StaleArm, str, str]] = []
    with intents.one_state(config):      # nothing runs yet, so what many reasons rest on is worked out once
        for comp, impl in stale_arms(config):
            row = latest.get(comp, {}).get(impl)
            if comp not in target:   # stale_arms lists the selected arm of a component first
                target[comp] = [] if full else sample_args(config, comp, row)
            arm = StaleArm(config, comp, impl, row, (comp, impl) in selected_arms, target[comp])
            why = why_stale(arm, full)
            judged.append((arm, why, "" if why else shared_note(config, comp, row)))
    ran = False
    for arm, why, shared in judged:
        comp, impl = arm.comp, arm.impl
        why = why_stale(arm, full) if ran else why   # a run may have changed what this result builds on
        named = f"{comp}/{impl}" in (include or ())   # a person named this arm: that is the decision the guard asks for
        if not why:
            outcome = measure_shared(arm, shared, named, run_all, policy, say)
            skipped += [f"{comp}/{impl}"] * (outcome == "paid")
            failed, ran = failed + (outcome == "failed"), ran or outcome == "ran"
            continue
        waiting, how = not_rerun_reason(arm, for_decision, named, run_all), policy
        if waiting and not is_new(arm) and seconds.cover(arm):   # a result of uncommitted code would be stale at once, so it is shown and not recorded
            waiting, how = "", replace(policy, record=record and not current_sha(config, comp, impl).endswith("-dirty"))
        if waiting:
            say(f"{comp}/{impl}: {waiting_label(why)}; not re-run: {waiting}")
            left.append(arm)
            continue
        outcome = rerun_one(arm, why, named, how, say)
        skipped += [f"{comp}/{impl}"] * (outcome == "paid")
        failed += outcome == "failed"
        ran = ran or outcome == "ran"
    say_left_over(left, skipped, policy, say)
    broken = 0 if plan else gates_in_use(policy, latest, [(a.comp, a.impl) for a, _, _ in judged if a.is_selected], say)
    fell = 0 if plan or not record else drops_in_use(config, policy, registry, say)
    return 1 if failed or broken or fell else 0
