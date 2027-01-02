"""``esoi leaderboard [--strict]``: print the ranking per component, the verdict per solution and every challenger that should replace a selected implementation.

The leaderboard only ranks; switching the live implementation stays a deliberate decision. Only rows scored on the same cases are
compared (same ``cases_sha``, ``sample`` and case count); a rival that shares none is UNMEASURED or "not comparable". Rows with no
``cases_sha`` are flagged ``unverified``. Only whole-run rows decide the default verdict; ``only:`` and ``slice:`` rows are partial.
A component with an ``invariant.txt`` is listed apart, with its recorded run, and never ranked."""
from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Collection, Dict, List, Optional

from esoi.terminal_text import figure, sentence
from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry, harness_arms
from esoi.structure.intent_registry.specs import is_archived
from esoi.structure.intent_registry.tables import ids
from esoi.runtime.implementation_selection.variants import base_of
from esoi.optimization.leaderboard import gate_cases, noted_by_hand, noted_standing
from esoi.optimization.leaderboard.arm_kinds import arm_kind, guesses, invariant_reason
from esoi.optimization.leaderboard.held_out_parts import held_out_gap
from esoi.optimization.leaderboard.decided import keep_command
from esoi.optimization.leaderboard.declared_choice import declared_decision, rating_offer, replacement_words, unsure
from esoi.optimization.leaderboard.arm_selection import selected_impls
from esoi.optimization.leaderboard.case_identity import describe_cases, unverified
from esoi.optimization.leaderboard.ranking import cost_known, is_sampled, passed_over, rank, result_words, shown, tokens_label
from esoi.optimization.leaderboard.results_log import OUTDATED, Row, Rows, latest_by_impl, per_case_rows
from esoi.optimization.leaderboard.selection_line import preference
from esoi.optimization.leaderboard.rival_decisions import decisions, interval_label, replacing, standing_words, where_they_differ
from esoi.optimization.leaderboard.rival_pairing import incomparable_rivals, rival_pairs, scored_apart, stale_rivals
from esoi.optimization.leaderboard.score_drop import accepted, dropped
from esoi.optimization.leaderboard.scorer_history import by_another_scorer, noted, with_scorers
from esoi.optimization.leaderboard.settings_in_use import balance_unused
from esoi.optimization.leaderboard.stage_standings import counted_results
from esoi.optimization.leaderboard.switching_policy import policies
from esoi.optimization.leaderboard.tried_in_order import one_after_the_other
from esoi.optimization.leaderboard.verdict_labels import among_the_measured, declared_rows, failed_or, held_back, in_words, plain_rows, solution_verdicts, verdict_beside


DOES_NOT_COUNT = "  [doesn't count today]"


def say_outdated(report: Report, comp: Component, seen: Rows) -> None:
    """Print which results don't count today and why: those on more cases than the one shown, and the alternatives shown that no other line speaks of."""
    told = {comp.sel, *(impl for impl, _ in stale_rivals(report.config, comp.name, comp.rows, comp.sel, report.stale, comp.history))} if comp.sel and report.stale else set()
    for row in passed_over(comp.history):
        report.say(f"  = {row['impl']} {result_words(row)} on {describe_cases(row)} doesn't count today, so it is neither ranked nor compared: {row[OUTDATED]}")
    for impl, row in sorted(seen.items()):
        if row.get(OUTDATED) and impl not in told and not arm_kind(row, report.config.evaluation):
            report.say(f"  = {impl} {result_words(row)} doesn't count today: {row[OUTDATED]}")


def format_rows(rows: Rows, sel: Optional[str], eval_dir: Optional[Path] = None) -> List[str]:
    lines = []
    for r in rank(rows):
        mark = "*" if r["impl"] == sel else " "
        flag = "  [unverified: no cases_sha, recorded before provenance]" if unverified(r) else ""
        kind = arm_kind(r, eval_dir)
        tag = f"  [{kind.upper()}]" if kind else ""
        held = f" (held-out {r['heldout']})" if (r.get("heldout") or "0/0") != "0/0" else ""
        spent = f" calls={r.get('model_calls', '')} tokens={tokens_label(r)} cost={'$' + figure(r['cost_usd']) if cost_known(r) else 'unknown'}" if is_sampled(r) or not cost_known(r) or float(r["cost_usd"]) else ""
        slowest = f" slowest case={figure(r['slowest_case'])}s" if r.get("slowest_case") else ""
        lines.append(f"  {mark} {r['impl']:<20} {result_words(r)}{'' if (r.get('balanced') or '').strip() else interval_label(r)}{held}{spent}{slowest}  {r.get('date', '')}{tag}{flag}{DOES_NOT_COUNT * bool(r.get(OUTDATED))}")
        if failed := gate_cases.failed_ids(r):   # named by id: the run fails whatever its pass rate
            lines.append(f"      GATE FAILED: {', '.join(failed)}. It may not be adopted, whatever its result")
        gap = held_out_gap(r)
        if gap is not None and gap.lower_than_chance:
            lines.append(f"      HELD-OUT LOWER: {gap.text()}")
        if (r.get("details") or "").strip():
            lines.append(f"      Per-case reasons: {r['details'].strip()}")
    return lines


def has_arm_or_result(row: Row, measured: set) -> bool:
    """Whether an implementation specification has code, a sub-intent that holds its specification, or a result of any component."""
    impl_id = row.get("implementation_id", "")
    return bool((artifacts.code_of(row)).strip() or (row.get("sub_intent") or "").strip()
                or impl_id.split(":", 1)[-1] in measured or impl_id in measured)


def not_measured_yet(config: Config, component: str, rows: Rows) -> str:
    """The ways that somebody added to a kept comparison and that have no result yet, blank where there are none."""
    from esoi.structure.intent_registry.specify_from_code import declarations
    names = sorted(name for comp, name in declarations.kept_ways(config) if comp == component and name not in rows)
    return f"  Not measured yet, so not compared: {', '.join(names)}. `esoi run --stale` measures {'it' if len(names) == 1 else 'them'}" if names else ""


def only_the_score_tells(rows: Rows) -> str:
    """What a reader has to know where every case of every result passed although the scores are lower than the best there is: "45/45 passed" is not "all right" there."""
    scored = [row for row in rows.values() if str(row.get("balanced") or "").strip()]
    return "  Every case counts as passed here, because the scorer sets no limit, so only the score tells how good each one is" if scored and len(scored) == len(rows) and all(
        row["passed"] == row["cases"] and float(row["balanced"]) < 1 for row in scored) else ""


def unmeasured_candidates(registry: Registry, history: Dict[str, Dict[str, List[Row]]]) -> List[str]:
    """What the leaderboard would otherwise leave out: implementations recorded with no code (an empty ``filepath``, no sub-intent
    that holds their specification) and no result of any component. Each is a rival nobody could run yet, named with its solution."""
    measured = {impl for impls in history.values() for impl in impls}
    found = [f"  NOT MEASURED  {row.get('solution_id', '')}: {row.get('name') or row.get('implementation_id', '').split(':', 1)[-1]} "
             f"({row.get('implementation_id', '')}) has no arm yet, so no result"
             for row in registry.implementations if row.get("solution_id") not in registry.retired and not is_archived(row) and not has_arm_or_result(row, measured)]
    return (["\nCandidates with no arm yet (recorded, so they are not forgotten; note how one went with `esoi attest SOLUTION NAME --result RESULT`, "
             "or, if it is code, declare it and run `esoi specs sync`)"] + found) if found else []


@dataclass(frozen=True)
class Report:
    """How a leaderboard run prints: the configuration, whether flags count against it, the printer and the stale and attestation checks."""
    config: Config
    strict: bool
    say: Callable[[str], None]
    stale: Optional[Callable[[Config, str, Row, bool], str]]
    attested: Optional[Callable[[Config, str, str, str], str]]
    registry: object = None
    no_drop: bool = False
    asked: Dict[str, Any] = field(default_factory=dict)   # what `esoi select --promote` says of each solution (``selection_line.proposals``)


@dataclass(frozen=True)
class Component:
    """One component's standing: its latest rows, the selected arm, the results and per-case logs and the switching policy."""
    name: str
    rows: Dict[str, Row]
    sel: Optional[str]
    history: Dict[str, List[Row]]
    per_case: List[Row]
    policy: object
    cannot_tell: str = ""   # why a rival's lead recommends nothing: a result whose code can't be compared with the code here


def say_attested(report: Report, comp: Component) -> None:
    """Print the rows that are current by attestation."""
    for impl, r in sorted(comp.rows.items()):
        if (said := report.attested(report.config, comp.name, impl, r.get("git_sha", ""))) and not report.stale(report.config, comp.name, r, True):
            report.say(f"  = {impl}: {said}")


def say_comparisons(report: Report, comp: Component) -> None:
    """Print each comparison of the selected arm with a rival that was made on other rows than the latest ones."""
    rows, sel, seen = comp.rows, comp.sel, shown(comp.history)
    for own, rival in rival_pairs(rows, sel, report.config.evaluation, comp.history)[0]:
        if own is not seen.get(sel) or rival is not seen.get(rival["impl"]):
            report.say(f"  = compared on {describe_cases(own)}: {sel} {result_words(own)} ({own.get('date', '')}) "
                       f"against {rival['impl']} {result_words(rival)} ({rival.get('date', '')})"
                       + (f"; {why}, so earlier ones by one scorer are compared" if (why := scored_apart(rows.get(sel), rows.get(rival["impl"], rival))) else ""))
        if differ := where_they_differ(comp.per_case, own, rival, report.config.per_case):
            report.say(f"  Where they differ: {differ}")


def command_missing(config: Config, registry, component: str) -> str:
    """Why the results of a component are not compared although a solution of that name is there: its metric's ``command`` is empty, so nothing says which of them is selected. Blank otherwise."""
    owner = next((r for r in registry.every_solution() if r.get("solution_id", "").replace("-", "_") == component), None) if registry else None
    metric = next((m for m in registry.metrics if owner and owner["solution_id"] in ids(m.get("solution_ids", "")) and not (m.get("command") or "").strip()), None) if owner else None
    if metric is None:
        return ""
    name = (owner.get("selected") or "").strip().rpartition(":")[2] or "NAME"
    return (f"not compared yet, because the `command` of {metric['metric_id']} is empty, so nothing says that these are the results of {owner['solution_id']}. "
            f"Next: `esoi specs set {metric['metric_id']} command \"esoi run {component} --impl {name}\"`")


def carried_out_by_people(config: Config, component: str) -> bool:
    """Whether the results of a component were written into the table: no program that could score them is there."""
    return not (config.evaluation / component / "score.py").exists()


def say_component(report: Report, comp: Component) -> int:
    """Print one component's verdict, rows, comparisons and flags; returns how many flags count against a strict run."""
    config, say, sel, rows = report.config, report.say, comp.sel, comp.rows
    label, detail = "UNMEASURED", "" if sel else "no selected implementation: " + among_the_measured(rows, config.evaluation, comp.history, comp.per_case, comp.policy)
    if not sel and (unread := command_missing(config, report.registry, comp.name)):
        detail = unread
    stale = (lambda row: report.stale(config, comp.name, row, False)) if report.stale else None
    declared = declared_decision(config, report.registry, comp.name, comp.history, sel, stale) if sel else None
    if sel:
        label, detail = verdict_beside(declared, rows, sel, config.evaluation, comp.history, comp.per_case, comp.policy)
    if label == "LOSS" and report.stale:
        found = declared_rows(declared, sel) if declared is not None else plain_rows(rows, sel, config.evaluation, comp.history, comp.per_case, comp.policy)
        told = held_back(config, comp.name, label, detail, sel, *found)
        comp = replace(comp, cannot_tell=told[1] if told[0] != label else "")
        label, detail = told
    label, detail = failed_or(label, detail, rows.get(sel), declared)
    from esoi.optimization.leaderboard.selected_implementation import for_component, unchosen
    from esoi.optimization.measurement_harness.run_component import says_less
    official = for_component(config, comp.name)   # the one selection every command names; `sel` stays the arm this verdict compares against
    called = official["id"] if official and official["id"] else (sel or "none recorded")
    nobody = bool(official) and unchosen(official)      # a WIN or a LOSS is then that of the one the others are compared with, which nobody chose
    chosen = f"nothing is selected yet; compared with {sel}, the first its metric names" if nobody and sel else f"selected: {called}{'; measured as ' + sel if sel and called != sel else ''}"
    say(f"Component {comp.name} ({chosen}) {in_words(label, detail)}: {detail}")
    if scored_by_amount(config, comp.name) and (less := says_less(config, comp.name)):
        say(f"  ? {less}")
    seen = shown(comp.history)
    for line in format_rows(seen, sel, config.evaluation):
        say(line)
    for line in filter(None, (only_the_score_tells(seen), not_measured_yet(config, comp.name, rows))):
        say(line)
    if newer := [f"{impl} {result_words(r)} on {describe_cases(r)}" for impl, r in sorted(rows.items()) if impl in seen and r.get("cases") != seen[impl].get("cases")]:
        say(f"  = newer, and on fewer cases: {'; '.join(newer)}")
    say_outdated(report, comp, seen)
    if typed := sorted(guesses(config, comp.name) & {base_of(impl) for impl in rows}):
        say(f"  {'A guess' if len(typed) == 1 else 'Guesses'}, not {'a measurement' if len(typed) == 1 else 'measurements'}: {', '.join(typed)}. {'Its' if len(typed) == 1 else 'Their'} answers were typed in, so this says what somebody expects, and a real try decides")
    if unused := balance_unused(config, comp.name, rows):
        say(f"  {unused}")
    if report.stale and report.attested:
        say_attested(report, comp)
    if not sel:
        return 0
    say_comparisons(report, comp)
    if carried_out_by_people(config, comp.name) and (order := one_after_the_other({impl: [(r.get("date", ""), r.get("details", "")) for r in found] for impl, found in comp.history.items()})):
        say(f"  {order}")
    if not comp.cannot_tell and (offer := rating_offer(config, report.registry, comp.name, comp.history, sel, stale)):
        say(f"  {offer[0].upper()}{offer[1:]}")
    flagged = say_drop(report, comp, (official or {}).get("solution", "")) + say_own_age(report, comp) + say_scorers(report, comp) + say_shared(report, comp)
    asked = report.asked.get((official or {}).get("solution", ""))
    waits = asked is not None and (asked.status in ("held", "blocked") or asked.settled)
    flagged += say_flags(report, comp, declared, waits, official) + int(waits and asked.status == "blocked" and not asked.unsure)
    if asked is not None and (said := preference(asked)):
        say(f"  {sentence(said)}")
    return flagged + int(report.strict and label == "FAILED")


def say_drop(report: Report, comp: Component, solution_id: str = "") -> int:
    """Print that the selected arm scores lower than it did on the same cases. It counts against a strict run only when chance doesn't explain it, since a metric that a model judges or that
    varies by itself moves between two runs of the same code; with ``no_drop`` any drop counts."""
    found = dropped(comp.history, comp.sel or "", comp.per_case)
    if found is None:
        return 0
    solution = next((r for r in report.registry.solutions if r.get("solution_id") == solution_id), None) if report.registry else None
    if solution and (who := accepted(report.config, solution, found)):
        report.say(f"  ~ {found.text()}; {who}")
        return 0
    counted = report.strict and (report.no_drop or found.beyond_chance)
    report.say(f"  ~ {found.text()}" + (f". To stay with it as it is now: {keep_command(solution['solution_id'], comp.sel)}" if counted and solution else "; --strict lets it pass, --no-drop doesn't" if report.strict and not counted else ""))
    return int(counted)


def say_own_age(report: Report, comp: Component) -> int:
    """Print that the selected arm's own result no longer describes the code, or that nobody can tell; the verdict rests on it as much as on a rival's."""
    row = comp.rows.get(comp.sel or "")
    why = report.stale(report.config, comp.name, row, True) if report.stale and row is not None else ""
    if not why:
        return 0
    report.say(f"  ~ {comp.sel} is selected, but {why}; run it on the current code before trusting the verdict (`esoi run {comp.name} --impl {comp.sel} --record`)")
    return int(report.strict)


def say_scorers(report: Report, comp: Component) -> int:
    """Print the implementations whose latest result another version of the scorer gave than the one here now, and how to score them again. It counts against a strict run when a result itself notes its
    scorer; what only the history says, of a result from before that was noted, informs."""
    if report.stale is None:   # without git only the cases are compared
        return 0
    arms = [comp.sel or "", *(impl for impl, row in sorted(comp.rows.items()) if impl != comp.sel and not arm_kind(row, report.config.evaluation))]
    older = [(arm, row) for arm, row in by_another_scorer(report.config, comp.name, comp.history, arms)
             if not report.stale(report.config, comp.name, row, True)]   # a result that counts no more for its code or cases is told already
    if not older:
        return 0
    counted = report.strict and any(noted(row) for _, row in older)
    report.say(f"  ~ the scorer (score.py, or code that it uses) changed since {', '.join(arm for arm, _ in older)} {'was' if len(older) == 1 else 'were'} scored; score again before trusting the verdict: "
               + ", ".join(f"`esoi run {comp.name} --impl {arm} --record`" for arm, _ in older))
    return int(counted)


def say_shared(report: Report, comp: Component) -> int:
    """Print which shared code changed since current results were scored. It never counts: the change reaches every implementation that uses the code."""
    if report.stale is None:
        return 0
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import files_named, measure_again, shared_changes
    found = {impl: files for impl, row in sorted(comp.rows.items())
             if not arm_kind(row, report.config.evaluation) and (files := shared_changes(report.config, comp.name, row)) and not report.stale(report.config, comp.name, row, True)}
    if found:
        files = sorted({path for paths in found.values() for path in paths})
        report.say(f"  = {files_named(files)}, which several implementations use, changed since {', '.join(found)} {'was' if len(found) == 1 else 'were'} scored, so the numbers may have moved; measure again: "
                   + ", ".join(measure_again(comp.name, impl) for impl in found))
    return 0


def cascade_challengers(config: Config, registry, comp: Component, stale) -> tuple:
    """``(challenger arms, lines)`` from the cascade of the first metric of the component that has one: the arms that lead at an earlier tier and are not yet
    measured at the latest tier run. The plain comparison does not flag them as replacing the selected arm: the cascade keeps the selected arm until they are."""
    if registry is None or not comp.sel:
        return set(), []
    from esoi.optimization.leaderboard import cascade_stages
    from esoi.optimization.leaderboard.cascade_report import challenger_lines
    from esoi.optimization.leaderboard.stage_standings import decision_for
    from esoi.optimization.leaderboard.switching_policy import sufficient_tier_for
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry.registry import harness_arms
    from esoi.structure.intent_registry.tables import ids
    check = (lambda row: stale(config, comp.name, row, False)) if stale else (lambda row: stale_reason(config, comp.name, row, False))
    for metric in registry.metrics:
        arms = harness_arms(config, metric.get("command", ""))
        if not arms or arms[0][0] != comp.name or ids(metric.get("measures_metric_ids", "")):
            continue
        stages, errors = cascade_stages.load_stages(config, metric)
        if errors or len(stages) < 2:
            continue
        standing, decision = decision_for(config, comp.name, stages, comp.history, check, None, comp.sel,
                                          sufficient=sufficient_tier_for(config, ids(metric.get("solution_ids", "")), metric))
        return set(decision.challengers), challenger_lines(stages, standing, decision) if decision.challengers else []
    return set(), []


def scored_by_amount(config: Config, component: str) -> bool:
    """Whether the scores that are compared are ones score.py gives, where more is better, and not only counts of cases that passed."""
    score = config.evaluation / component / "score.py"
    return bool(config.balance.get(component)) and score.is_file() and bool(re.search(r"""["']score["']|\bscore\s*=""", score.read_text(encoding="utf-8")))


def say_flags(report: Report, comp: Component, declared=None, waits: bool = False, official: Optional[Dict[str, str]] = None) -> int:
    """Print the rivals that are not comparable, the challengers (unless the one that is ahead ``waits``: then the line after these says why it is not adopted) and the stale rivals; returns how many count
    against a strict run."""
    from esoi.optimization.leaderboard.selected_implementation import unchosen
    config, say, strict, rows, sel = report.config, report.say, report.strict, comp.rows, comp.sel
    flagged = 0
    for impl, why in incomparable_rivals(rows, sel, config.evaluation, comp.history):
        apart = scored_apart(rows.get(sel), rows[impl])
        flagged += 1 if strict and (not apart or noted(rows[impl]) and noted(rows[sel])) else 0
        owner = next((r["solution_id"] for r in getattr(report.registry, "solutions", []) if comp.name in [c for c, _ in harness_arms(config, r.get("metric_command", ""))]), "SOLUTION")
        say(f"  ? {impl} is not comparable with {sel}: {why}; " + ("score both with the scorer as it is now" if apart else
            "re-run both on the same sample (`esoi run --stale` re-runs a rival on the selected arm's sample)" if not carried_out_by_people(config, comp.name) else
            f"if each way was tried with different people, note each group instead: `esoi attest {owner} {impl} --result {rows[impl]['passed']}/{rows[impl]['cases']} --each-separate`, and the same for {sel}"))
    if comp.cannot_tell:   # a lead nobody can check here recommends nothing; the stale lines say what to do
        say(f"  ? {comp.cannot_tell[0].upper()}{comp.cannot_tell[1:]}")
    elif declared is not None and not (waits and declared.winner != sel):   # the metric's stage says what lead a challenger needs: its decision replaces the plain comparison
        say(f"  Why {declared.winner} stands: {declared.why}" if declared.winner == sel else f"  ! {replacement_words(declared, sel, comp.policy)}")
        flagged += int(declared.winner != sel and not unsure(declared, sel, comp.policy))
    waiting = cascade_challengers(config, report.registry, comp, report.stale)   # arms that lead an earlier tier and are not yet measured at the latest
    for line in waiting[1]:
        say(f"  ? {line}")
    ahead = [] if declared is not None or comp.cannot_tell else [d for d in replacing(decisions(rows, sel, config.evaluation, comp.history, comp.per_case, comp.policy)) if d.rival not in waiting[0]]
    if ahead and not waits:   # the best of them, which is the one that is promoted
        flagged += int(not ahead[0].unsure)
        say(f"  ! {standing_words(ahead[0], sel, not (official and unchosen(official)))}")
    for impl, why in (stale_rivals(config, comp.name, rows, sel, report.stale, comp.history) if report.stale else []):
        flagged += 1 if strict else 0
        say(f"  ~ {impl} is a rival the verdict on {sel} rests on, but {why}; re-run it on the current code "
            "before trusting the verdict")
    return flagged


def say_solutions(config: Config, registry: Registry, results: Dict, history: Dict, per_case: List[Row], say: Callable[[str], None], prefers: Dict[str, str], told: Collection[str] = ()) -> None:
    """Print the verdict of each solution, by name and id; what the comparison of a component in ``told`` has already said is not said again."""
    if not registry.solutions:   # no program measures anything here: what people noted is already said above
        return
    say("\nBy solution, as Name (id); commands take the id (WIN = ahead of every rival; LOSS = another is ahead of it; AHEAD and BEHIND = the same, and not sure; TIE = no rival is shown better, so it stays; "
        "GATE FAILED or BELOW MINIMUM = it may not be used by its own metric, and no other may take its place; UNMEASURED = no rival was compared)")
    called = {r.get("solution_id", ""): " ".join((r.get("name") or "").split()) for r in registry.every_solution()}
    from esoi.optimization.leaderboard import selection_line
    for sid, v in sorted(solution_verdicts(config, registry.solutions, results, history, registry, per_case).items()):
        reason = f"  Kept because: {v['selected_by']}" if v["verdict"] == "TIE" else ""
        title = f"{called[sid]} ({sid})" if called.get(sid) and called[sid].lower() != sid.lower() else sid
        say(f"  {in_words(v['verdict'], str(v['detail'])):<10} {title}" + ("" if v["component"] in told else f": {v['detail']}") + reason)
        if chosen_line := selection_line.line(config, sid, registry):
            say(f"             {chosen_line}")
            if sid in prefers and v["component"] not in told:
                say(f"             {prefers[sid]}")


def say_complementary(config: Config, apart: Dict[str, Dict[str, Row]], selected: Dict[str, str], say: Callable[[str], None]) -> None:
    """Print the arms that are not alternatives, each with its recorded run."""
    if not apart:
        return
    say("\nComplementary arms (not alternatives; listed with their recorded run, never ranked)")
    for component, rows in sorted(apart.items()):
        say(f"{component}: {invariant_reason(component, config.evaluation)}")
        for line in format_rows(rows, selected.get(component), config.evaluation):
            say(line)


def board(config: Config, registry: Registry, strict: bool = False, say: Callable[[str], None] = print,
          stale: Optional[Callable[[Config, str, Row, bool], str]] = None,
          attested: Optional[Callable[[Config, str, str, str], str]] = None, no_drop: bool = False) -> int:
    """Print the leaderboard. ``attested`` (``attest.note``) says, for a row, ``current by attestation (reason)`` or ''. Returns 1 when ``strict`` and a challenger should replace a selected implementation, one failed a gate case, a verdict
    rests on a result recorded before the measured code changed or that can't be compared with the code here (``stale`` is ``stale_reasons.stale_reason``; without it
    only the cases are compared), or a selected implementation dropped by more than chance. ``no_drop`` is ``strict`` and more: any drop counts."""
    strict = strict or no_drop
    history = with_scorers(config, counted_results(config, stale or (lambda *asked: "")))
    live = {c for r in registry.solutions for c, _ in harness_arms(config, r.get("metric_command", ""))}
    aside = {c: r["solution_id"] for r in registry.every_solution() if r.get("solution_id") in registry.retired
             for c in [noted_by_hand.component_of(r["solution_id"]), *(c for c, _ in harness_arms(config, r.get("metric_command", "")))] if c not in live and c in history}
    history = {c: impls for c, impls in history.items() if c not in aside}
    results = latest_by_impl(history)
    selected = selected_impls(config, registry.solutions, registry)
    per_case = per_case_rows(config)
    chosen = policies(config, registry, per_case)
    apart = {c: rows for c, rows in results.items() if invariant_reason(c, config.evaluation)}
    from esoi.optimization.leaderboard import selection_line
    asked = selection_line.proposals(config, registry) if results else {}
    prefers = {sid: said for sid, p in asked.items() if (said := preference(p))}
    report = Report(config, strict, say, stale, attested, registry, no_drop, asked)
    flagged, told = 0, []
    by_hand = {noted_by_hand.component_of(r.get("solution_id", "")): r.get("solution_id", "") for r in registry.every_solution()}
    for component, rows in sorted(results.items()):
        if component in by_hand and all(noted_by_hand.is_noted(r) for r in rows.values()):   # its own plain comparison: no calls, tokens or commits stand behind it
            for line in noted_standing.report(config, by_hand[component], registry) + [f"  {selection_line.line(config, by_hand[component], registry)}"]:
                say(line)
            if undecided := selection_line.preferences(config, registry, by_hand[component]).get(by_hand[component]):
                say(f"  {undecided}")
        elif component not in apart:
            told.append(component)
            flagged += say_component(report, Component(component, rows, selected.get(component), history[component], per_case, chosen.get(component)))
    say_solutions(config, registry, results, history, per_case, say, prefers, told)
    for line in unmeasured_candidates(registry, history):
        say(line)
    if aside:
        say(f"Retired, so not ranked: {', '.join(sorted(set(aside.values())))} (the results stay in {config.results})")
    if not results and not aside:
        say("No results to rank yet. `esoi next` says what to do first.")
    say_complementary(config, apart, selected, say)
    return 1 if flagged and strict else 0
