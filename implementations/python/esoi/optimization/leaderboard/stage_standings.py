"""Where each implementation stands in a cascade: the stage a result belongs to, which results still count, the implementation the cascade chooses, and the next stage worth running."""
from __future__ import annotations

import datetime
import json
import math
import re
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable, Dict, FrozenSet, List, Mapping, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import arm_kinds, case_identity, gate_cases, held_out_parts, lead_requirement, provenance, ranking, stats, rival_pairing
from esoi.optimization.leaderboard.parent_confirmation.interface import Reading, peer_floor
from esoi.optimization.leaderboard import results_log
from esoi.optimization.leaderboard.results_log import Row
from esoi.optimization.leaderboard.held_out_parts import whole_row
from esoi.optimization.leaderboard.cascade_stages import Stage, load_stages
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.tables import ids, once_per_file

PEER_READING = Reading(lead_requirement.target, lead_requirement.counts, lead_requirement.PEER, stats.fisher_exact_two_sided)   # what the ``peer`` floor takes from ``lead_requirement`` and ``stats``

AI_JUDGED = ("ai", "both")   # ``by=`` of a stage an AI performs, alone or with a person
AI_JUDGES_NOTE = "; an AI judges this stage, and the p counts its cases as independent, which judgements by one model family are not"


def matches(stage: Stage, row: Row) -> bool:
    """Whether a results row is a result of this stage. The case set and the sample decide it, never whether the arm happened to call a
    model: a ``real=no`` stage takes only rows that called no model (it is the free stage), while a stage that allows a model also takes a
    row that called none, since an arm that needs no model has done everything that stage asks."""
    label = (row.get("sample") or "").strip()
    if stage.unrun:
        return False
    if stage.sample == "full" and label:
        return False
    if stage.sample == "sample" and not label.startswith("sample:"):
        return False
    if stage.sample.startswith(("sample:", "only:")) and label != stage.sample:
        return False
    return stage.real is not False or not ranking.is_sampled(row)   # a stage that allows a model also takes an arm that calls none


def stage_index(stages: List[Stage], row: Row) -> Optional[int]:
    """The first stage a row is a result of, or ``None`` when no stage claims it."""
    return next((i for i, stage in enumerate(stages) if matches(stage, row)), None)


def expiry(stage: Stage, row: Row, today: datetime.date, stale: Callable[[Row], str]) -> str:
    """Why a result no longer counts, or an empty string when it does."""
    if why := stale(row):
        return why
    if stage.max_age_days is not None:
        try:
            age = (today - datetime.date.fromisoformat((row.get("date") or "")[:10])).days
        except ValueError:
            return "its date is unreadable, so its age is unknown"
        if age > stage.max_age_days:
            return f"it is {age} days old, past the {stage.name} stage's maximum age"
    return ""


@dataclass
class Standing:
    """Where one implementation stands: its counting result per stage index (the pool of its repeated runs), and the results that expired."""
    impl: str
    rows: Dict[int, Row] = field(default_factory=dict)
    expired: Dict[int, Tuple[Row, str]] = field(default_factory=dict)
    others: Dict[int, List[Row]] = field(default_factory=dict)   # per stage index, the arm's counting results on other cases or samples than ``rows``, newest first (one pooled row per case set)

    @property
    def reached(self) -> int:
        """The latest stage with a counting result, or -1 when it has none."""
        return max(self.rows, default=-1)


def standings(stages: List[Stage], history: Dict[str, List[Row]], today: Optional[datetime.date],
              stale: Callable[[Row], str], eval_dir: Optional[Path] = None) -> Dict[str, Standing]:
    """A ``Standing`` per implementation from the results log history (``{impl: rows, oldest first}``). Ablation and
    validity arms are not candidates. Repeated runs of one arm at one stage are pooled (``pooled_row``): the stage's result is
    the arm's repeats on the same cases that still count, so noise between runs does not decide a ranking."""
    today = today or datetime.date.today()
    out: Dict[str, Standing] = {}
    for impl, rows in history.items():
        if not rows or arm_kinds.is_ablation(rows[-1], eval_dir):
            continue
        standing = Standing(impl)
        doubted = stale if len(results_log.counting(rows)) == len(rows) else (lambda row: row.get(results_log.OUTDATED) or stale(row))      # one that doesn't count today gives way to one that does
        for index, group in rows_per_stage(stages, rows).items():
            if why := expiry(stages[index], group[-1], today, doubted):
                standing.expired[index] = (group[-1], why)
            else:
                counting = [r for r in group if same_version(r, group[-1]) and not expiry(stages[index], r, today, doubted)]
                standing.rows[index] = pooled_row(counting)
                standing.others[index] = other_case_rows(stages[index], group, standing.rows[index], today, doubted)
        out[impl] = standing
    return out


def other_case_rows(stage: Stage, group: List[Row], latest: Row, today: datetime.date, stale: Callable[[Row], str]) -> List[Row]:
    """The arm's counting results at a stage that were scored on other cases or another sample than its ``latest`` one, newest first: one pooled row
    per case set (the repeats of the newest commit that still count), so a later run on a smaller sample never hides an earlier comparable run."""
    found: List[Row] = []
    for row in reversed(group):
        if case_identity.comparable(row, latest) or any(case_identity.comparable(row, r) for r in found) or expiry(stage, row, today, stale):
            continue
        same = [r for r in group if same_version(r, row) and not expiry(stage, r, today, stale)]
        found.append(pooled_row(same))
    return found


def comparable_rows(standing: Dict[str, "Standing"], at_latest: Dict[str, Row], latest: int, reference: Row) -> Tuple[Dict[str, Row], List[str]]:
    """``(rows, notes)``: the stage's rows with each arm whose latest result is not comparable to ``reference`` (``case_identity.largest_run``) taken on its most
    recent counting result at the stage that is (same cases, same digests, same sample, not expired), when it has one. Every decision reaches it through
    ``decide``, so ``choose``, ``esoi cascade``, ``esoi leaderboard`` and ``esoi select`` agree."""
    rows, notes = dict(at_latest), []
    for impl, found in sorted(at_latest.items()):
        if case_identity.comparable(found, reference):
            continue
        earlier = next((r for r in standing[impl].others.get(latest, []) if case_identity.comparable(r, reference)), None) if impl in standing else None
        if earlier is not None:
            rows[impl] = earlier
            notes.append(f"{impl} compared on its {(earlier.get('date') or '')[:10]} row on the same {int(float(earlier.get('cases') or 0))} cases")
    return rows, notes


def rows_per_stage(stages: List[Stage], rows: List[Row]) -> Dict[int, List[Row]]:
    """Every row of an arm at each stage it is a result of, oldest first."""
    found: Dict[int, List[Row]] = {}
    for row in rows:
        if ranking.is_sampled(row) or ranking.is_simulated(row):   # a row that called a model, or a simulated one, is a result of the first stage that takes it
            if (index := stage_index(stages, row)) is not None:
                found.setdefault(index, []).append(row)
        else:                             # an arm that calls none is a result of every stage that takes its cases, so it meets the
            for index, stage in enumerate(stages):   # model arms at their stage and the comparison is on the same case set
                if matches(stage, row):
                    found.setdefault(index, []).append(row)
    return found


def same_version(row: Row, other: Row) -> bool:
    """Whether two rows are repeats of one arm: scored on the same cases and sample, on the same commit, and not on uncommitted code
    (a dirty tree names no one version of the code, so its rows are never pooled)."""
    return row is other or (same_code(row, other) and case_identity.comparable(row, other))


def same_code(row: Row, other: Row) -> bool:
    """Whether two rows describe one version of the code: the same commit, and not uncommitted code (the part of ``same_version`` that does not look at the cases,
    for rows of different stages)."""
    sha = (row.get("git_sha") or "").strip()
    return bool(sha) and not sha.endswith("-dirty") and sha == (other.get("git_sha") or "").strip()


POOLED_MEANS = ("model_calls", "tokens_in", "tokens_out", "cost_usd", "seconds")


def mean_of(rows: List[Row], key: str) -> str:
    """The mean of a numeric column over the rows, blank when a row does not record it (a blank cost stays unknown, never free)."""
    values = [float(r[key]) for r in rows if str(r.get(key) or "").strip()]
    return "" if len(values) < len(rows) else f"{sum(values) / len(values):.6g}"


REUSED = re.compile(r"\breused (\d+) case(?:s|\(s\))? already run for this implementation version")   # what a run notes in its details (``run_component.run_notes``)
TRIED_AGAIN = "failed and then passed on this version"      # what an earlier version noted


def tried_again(row: Row) -> bool:
    """Whether a result took passes from earlier runs and tried only the failures again. One that reused nothing was a whole run."""
    details = results_log.of_run(row, "details")
    return TRIED_AGAIN in details and REUSED.search(details) is not None


REPLAYED = re.compile(r"\breplayed \d+ model call(?:s|\(s\))? from the cassette")


def is_replay(row: Row) -> bool:
    """Whether a recorded run measured nothing again: every case was reused from an earlier run, or every model call was answered from a recording."""
    details = results_log.of_run(row, "details")
    reused = REUSED.search(details)
    every_case = reused is not None and int(reused.group(1)) >= int(float(results_log.of_run(row, "cases") or 0))
    return every_case or (REPLAYED.search(details) is not None and not float(row.get("model_calls") or 0))


def without_replays(rows: List[Row]) -> List[Row]:
    """The runs that hold evidence of their own, oldest first: a replay (``is_replay``) of a result already among them is left out. A replay whose counts no
    other run has is kept once, since it is then the only record of the run it repeats."""
    kept: List[Row] = []
    found = lambda row: (results_log.of_run(row, "passed"), results_log.of_run(row, "balanced"))      # noqa: E731
    for row in sorted(rows, key=is_replay):   # the runs that measured come first
        if not (is_replay(row) and any(found(r) == found(row) for r in kept)):
            kept.append(row)
    return [r for r in rows if any(r is k for k in kept)]


def with_case_runs(config, component: str, row: Row, cases: Optional[FrozenSet[str]] = None, older: bool = False) -> Row:
    """A pool of repeated runs with every outcome of each case (``case_runs``, see ``rival_decisions.case_runs``), read from the log of runs, so the runs of a case are
    aggregated within it. The row is returned as it is when it is one run, or when the log does not hold exactly the runs pooled: the case then
    has the outcome of the newest run. A reused outcome counts only where the case has no other. ``cases`` limits it to a part of the cases. An ``older`` result, which
    a run judged by another scorer followed, is read from the log too, or has no outcomes: the ones that are kept are the newer run's."""
    if int(float(row.get("runs") or 0)) < 2 and not older:
        return row
    row = {**row, "case_runs": "{}", "case_scores": "{}"} if older else row
    wanted = tuple(int(float(row.get(key) or row.get(single) or 1)) for key, single in (("runs", ""), ("cases_total", "cases"))) + (int(float(row.get("passed_total") or row.get("passed") or 0)),)
    runs = {at: [e for e in found if cases is None or e["case_id"] in cases] for at, found in recorded_runs(config, component, row).items()}
    fresh = [found for found in runs.values() if any(e.get("status") != "reused" for e in found)]
    listed = [e for found in fresh for e in found]
    if (len(fresh), len(listed), sum(e["ok"] == "1" for e in listed)) != wanted:
        return row
    outcomes: Dict[str, str] = {}
    for e in (e for e in listed if e.get("status") != "reused"):
        outcomes[e["case_id"]] = outcomes.get(e["case_id"], "") + ("1" if e["ok"] == "1" else "0")
    for e in listed:
        outcomes.setdefault(e["case_id"], "1" if e["ok"] == "1" else "0")
    found = dict(row, case_runs=json.dumps(outcomes))
    if str(row.get("balanced") or "").strip() and (scores := scores_of_runs(config, component, row, fresh)) and abs(sum(scores.values()) / len(scores) - float(row["balanced"])) < 0.0006:      # else the weights changed since
        found["case_scores"] = json.dumps(scores)
    return found


RESULT_KEY = ("component", "impl", "cases_sha", "git_sha", "sample")


def ended_cases(path: Path) -> Dict[tuple, List[Row]]:
    """The recorded cases of the runs that ended, by ``RESULT_KEY``."""
    from esoi.optimization.when_metrics_are_run import run_log
    entries = run_log.read(path)
    done = {e["run_id"] for e in entries if e["kind"] == "end" and e["status"] == "done"}
    found: Dict[tuple, List[Row]] = {}
    for e in entries:
        if e["kind"] == "case" and e["recorded"] == "yes" and e["run_id"] in done:
            found.setdefault(tuple((e.get(k) or "").strip() for k in RESULT_KEY), []).append(e)
    return found


def recorded_runs(config, component: str, row: Row) -> Dict[str, List[Row]]:
    """``{run id: its case entries}`` of the recorded runs that ended, in the log of runs, of the implementation, cases, version, sample and scorer of a result."""
    from esoi.optimization.when_metrics_are_run import run_log
    runs: Dict[str, List[Row]] = {}
    path = config.root / config.runs_log
    for e in once_per_file("ended cases", path, lambda: ended_cases(path)).get((component, *((row.get(k) or "").strip() for k in RESULT_KEY[1:])), []):
        if not row.get("scorer_fingerprint") or run_log.stored_row(e).get("scorer", "") == row["scorer_fingerprint"]:
            runs.setdefault(e["run_id"], []).append(e)
    return runs


def costs_and_times(config, row: Row, run: List[Row]) -> Tuple[List[Row], list, list]:
    """``(its cases, what each cost, how long each took)`` of a run in the log of runs."""
    from esoi.optimization.measurement_harness.resource_metering.interface import case_costs
    from esoi.optimization.when_metrics_are_run import run_log
    cases = [{**run_log.stored_row(e), "id": e["case_id"], "ok": e["ok"] == "1", "calls": int(e["calls"] or 0), **{k: float(e[k] or 0) for k in ("tokens_in", "tokens_out", "seconds", "cost_usd")}} for e in run]
    spent = {"model": row.get("model"), "model_calls": sum(r["calls"] for r in cases), **{k: math.fsum(r[k] for r in cases) for k in ("tokens_in", "tokens_out", "cost_usd")}}
    return cases, case_costs(config, spent, cases), [r["seconds"] for r in cases]


def scores_of_runs(config, component: str, row: Row, runs: List[List[Row]]) -> Dict[str, float]:
    """``{case id: its mean score}`` over runs in the log of runs, each case with its own cost and time (``balance.case_scores``); empty where they aren't known."""
    from esoi.optimization.measurement_harness import balance
    sums: Dict[str, float] = {}
    for run in runs:
        cases, costs, seconds = costs_and_times(config, row, run)
        scores = balance.case_scores(balance.credits_of(cases), costs, seconds, config.balance.get(component))
        if not scores:
            return {}
        for r, score in zip(cases, scores):
            sums[str(r["id"])] = sums.get(str(r["id"]), 0.0) + score / len(runs)
    return {c: round(score, 6) for c, score in sums.items()}


def made_of(table, row: Row, scores: List[float], costs: list, seconds: list) -> bool:
    """Whether an earlier version's score of a run rests on the same accuracy and the same weights as these scores of its cases: it scored the averages of the run as if they were one case."""
    from esoi.optimization.measurement_harness import balance
    rest = balance.case_scores([0.0] * len(scores), costs, seconds, table)
    average = balance.case_scores([0.0], [math.fsum(costs) / len(costs)], [float(row.get("seconds") or 0) / len(scores)], table)
    return abs((math.fsum(scores) - math.fsum(rest)) / len(scores) + average[0] - float(row["balanced"])) < 0.0006


def scored_by_case(config, component: str, row: Row) -> Row:
    """A result with the score it has when each case is scored with its own cost and time. One that an earlier version scored on the averages is worked out again from what was kept of its cases, or has
    ``not_known``: why it can't be, so that the two are never compared. What is worked out says so (``score_basis``), so it is worked out once however often it is asked."""
    from esoi.optimization.measurement_harness import balance
    table = config.balance.get(component)
    slice_of, whole = results_log.slice_id(row), results_log.as_whole(row)
    if row.get("not_known"):      # its line leaves a count blank (``results_log.blank_counts``)
        return row
    if tried_again(row):
        return {**row, "not_known": "cases that had failed were tried again until they passed, and an earlier version counted that. The first answers count"}
    if results_log.keeps_earlier_passes(row):
        return {**row, "not_known": "some of its passes are from earlier versions, which is enough for the tier and not for a comparison"}
    if row.get("score_basis") == balance.TOTAL_ONLY:
        return {**row, "not_known": f"the score isn't known: [balance.{component}] counts what each case cost and took, and only the total was kept"}
    if row.get("score_basis") or table is None or not str(row.get("balanced") or "").strip() or str(row.get("details") or "").startswith("DISQUALIFIED"):
        return row
    try:
        weights = balance.settings(table)["weights"]
    except ValueError as exc:
        return {**row, "not_known": f"the score isn't known: [balance.{component}] can't be used ({exc})"}
    if not (weights["cost"] or weights["time"]):      # both definitions are the same then
        return row
    kept = held_out_parts.run_rows(once_per_file("per-case rows", config.root / config.per_case, lambda: results_log.per_case_rows(config)), whole)
    if slice_of:
        kept = [r for r in kept if slice_of in ids(r.get("circumstances", ""))]
    names = {r["case_id"] for r in kept}
    fits = lambda found: len(found) == int(float(row.get("cases") or 0)) and sum(stats.passed(r.get("ok")) for r in found) == int(float(row.get("passed") or 0))      # noqa: E731
    timed = lambda found: not balance.rounding_matters(table) or all(float(r.get("seconds") or 0) for r in found)      # noqa: E731
    runs = [part for found in recorded_runs(config, component, whole).values() if fits(part := [e for e in found if not slice_of or e["case_id"] in names]) and timed(part)]
    scores: Dict[str, float] = {}
    if runs:
        run = min(reversed(runs), key=lambda found: abs(math.fsum(float(e["seconds"] or 0) for e in found) - float(row.get("seconds") or 0)))
        scores, (_, costs, seconds) = scores_of_runs(config, component, row, [run]), costs_and_times(config, row, run)
    elif (not weights["cost"] or (str(row.get("cost_usd") or "").strip() and not float(row["cost_usd"]))) and fits(kept) and timed(kept) and all(str(r.get("score") or "").strip() for r in kept):
        scores, costs, seconds = {r["case_id"]: float(r["score"]) for r in kept}, [0.0] * len(kept), [float(r.get("seconds") or 0) for r in kept]
    if scores and not made_of(table, row, list(scores.values()), [c or 0 for c in costs], seconds):
        scores = {}
    if not scores:
        return {**row, "not_known": f"the score isn't known: an earlier version worked it out on the averages of the run, [balance.{component}] counts each case, and what is kept of its cases doesn't give that score"}
    return {**row, "balanced": f"{math.fsum(scores.values()) / len(scores):.4f}", "case_scores": json.dumps(scores), "score_basis": balance.BY_CASE}


def keep_case_runs(config, component: str, standing: Dict[str, "Standing"], per_case: Optional[List[Row]] = None) -> None:
    """Give every pooled result of the standings its per-case outcomes (``with_case_runs``), limited to the cases of ``per_case`` when it is given (a part)."""
    for impl, s in standing.items():
        cases = None if per_case is None else frozenset(r["case_id"] for r in per_case if r.get("component") == component and r.get("impl") == impl)
        s.rows = {i: with_case_runs(config, component, row, cases) for i, row in s.rows.items()}
        s.others = {i: [with_case_runs(config, component, row, cases) for row in rows] for i, rows in s.others.items()}


def counted_results(config, stale: Optional[Callable] = None) -> Dict[str, Dict[str, List[Row]]]:
    """Every result as each command that decides or shows a decision reads it: the repeated runs of one version of the code as one result, and each that doesn't count today marked (``pooled_history``)."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    if not (results := results_log.all_results(config.results_path)):
        return {}
    with intents.one_state(config):
        return {c: counted_history(config, c, found, stale or stale_reason) for c, found in results.items()}


def counted_history(config, component: str, history: Dict[str, List[Row]], stale: Callable, cases: Optional[Callable[[str], FrozenSet[str]]] = None) -> Dict[str, List[Row]]:
    """``pooled_history`` of one component by the one rule for what counts, ``stale`` (``stale_reasons.stale_reason``): runs are pooled unless a row is malformed or of other cases, and what doesn't count
    for any reason, changed or uncommitted code among them, is marked."""
    return pooled_history(history, lambda row: stale(config, component, row, False), config, lambda row: stale(config, component, row, True), cases)


def slice_history(config, component: str, circumstance: str, stale: Callable) -> Dict[str, List[Row]]:
    """The results of one circumstance's cases, each read as a whole run of them: the same runs, pooled and marked by the same rule, as for all the cases (``counted_history``)."""
    log = once_per_snapshot(("per-case log", str(config.root / config.per_case)), lambda: results_log.per_case_rows(config))
    found = results_log.slice_results(config.results_path).get(component, {}).get(circumstance, {})
    rows = {impl: [results_log.as_whole(scored_by_case(config, component, r)) for r in rs] for impl, rs in found.items()}
    cases: Dict[str, set] = {}
    for r in log:
        if r.get("component") == component and circumstance in ids(r.get("circumstances", "")):
            cases.setdefault(r.get("impl", ""), set()).add(r["case_id"])
    return counted_history(config, component, rows, stale, lambda impl: frozenset(cases.get(impl, ())))


def pooled_history(history: Dict[str, List[Row]], stale: Callable[[Row], str], config=None, outdated: Optional[Callable[[Row], str]] = None,
                   cases: Optional[Callable[[str], FrozenSet[str]]] = None) -> Dict[str, List[Row]]:
    """A results history (``{impl: rows, oldest first}``) with each arm's repeated runs on the same cases and sample read as one result: the
    rows that still count (``stale`` says why a row does not) and share a ``cases_key``, a commit and a scorer (``same_version``) become one ``pooled_row``
    placed where the newest of them stood; a row that no longer counts stays as it is, so an old run of other code never joins a pool.
    Named cases and slices are not pooled. With ``config`` a pool also carries the outcomes of each case (``with_case_runs``), which the paired test reads; ``cases`` says which ones of an implementation
    where the rows are of a part. ``outdated`` says of a row why it doesn't count today, which is then noted on it (``results_log.OUTDATED``). Both questions are asked of the rows as they were recorded."""
    out: Dict[str, List[Row]] = {}
    for impl, recorded in history.items():
        rows = recorded if config is None else [scored_by_case(config, row.get("component", ""), row) for row in recorded]
        part = None if cases is None else cases(impl)
        groups: Dict[tuple, List[int]] = {}
        for position, row in enumerate(rows):
            sha = (row.get("git_sha") or "").strip()
            if sha and not sha.endswith("-dirty") and not results_log.is_partial(row):
                groups.setdefault((case_identity.cases_key(row), sha, row.get("code_shas") or "", row.get("scorer_fingerprint") or ""), []).append(position)
        groups = {key: [i for i in members if not stale(recorded[i])] for key, members in groups.items() if len(members) > 1}      # a single run needs no question
        merged = {members[-1]: pooled_row([rows[i] for i in members]) for members in groups.values() if len(members) > 1}
        if config is not None:
            merged = {i: with_case_runs(config, row.get("component", ""), row, part) for i, row in merged.items()}
            latest = {case_identity.cases_key(row): row for row in rows}
            merged.update({i: with_case_runs(config, row.get("component", ""), merged.get(i, row), part, older=True) for i, row in enumerate(rows)
                           if not results_log.is_partial(row) and case_identity.scorers_differ(row, latest[case_identity.cases_key(row)])})
        dropped = {i for members in groups.values() if len(members) > 1 for i in members[:-1]}
        kept = {i: merged.get(i, row) for i, row in enumerate(rows) if i not in dropped}
        why = {} if outdated is None else {i: outdated(recorded[i]) for i, row in kept.items() if not results_log.is_partial(row)}
        out[impl] = [{**row, results_log.OUTDATED: why[i]} if why.get(i) else row for i, row in kept.items()]
    return out


def pooled_row(rows: List[Row]) -> Row:
    """One result for an arm from its repeated runs on the same cases: the newest row, with ``runs`` the number pooled, the pass counts
    summed (``passed_total`` of ``cases_total``, which ranking reads when the rows carry no balanced score), the balanced score and
    the per-run figures (model calls, tokens, cost, seconds) averaged, so a pooled arm is ranked in the same units as an arm run once
    and ``cases`` still identifies the case set. One row is returned as it is: a single run is a pool of one. A replayed run adds nothing
    (``without_replays``), and a pool steadies a rate without adding cases: every test counts each case once (``rival_decisions.pass_counts``)."""
    if tried_again(rows[-1]):      # what is kept of each case is that run's
        return rows[-1]
    rows = without_replays([r for r in rows if not tried_again(r)])
    if str(rows[-1].get("balanced") or "").strip():      # runs without a score, or whose score isn't known, are not pooled with it
        rows = [r for r in rows if str(r.get("balanced") or "").strip() and not r.get("not_known")] or rows
    if len(rows) < 2:
        return rows[-1]
    pooled = dict(rows[-1])
    pooled["runs"] = str(len(rows))
    pooled["passed_total"] = str(sum(ranking.passes(r) for r in rows))
    pooled["cases_total"] = str(sum(int(float(r.get("cases") or 0)) for r in rows))
    for key in POOLED_MEANS:
        pooled[key] = mean_of(rows, key)
    balanced = [r.get("balanced") for r in rows]
    pooled["balanced"] = f"{sum(float(b) for b in balanced) / len(rows):.6g}" if all(str(b or "").strip() for b in balanced) else ""
    pooled.update(gate_cases.union(rows))   # a gate case any pooled run failed fails the pool
    return pooled


@dataclass
class Decision:
    winner: str = ""
    stage: int = -1                  # the latest stage any counting result exists for
    leader: str = ""                 # the best result at that stage
    kept: List[str] = field(default_factory=list)   # the selected arm, kept until it is measured at `stage` (it led an earlier stage the leader shares and has no result here)
    notes: List[str] = field(default_factory=list)
    why: str = ""                    # the short phrase saying why the winner stands, when the deciding stage declares a lead requirement
    required: bool = False           # the deciding stage declares a lead requirement, so a winner below the leader on the point estimate is meant
    contenders: List[str] = field(default_factory=list)   # arms whose lead the leader did not show, best first
    sufficient: str = ""             # the name of the stage the end user stated as sufficient for switching, when it decided (results at a later stage existed but did not decide)
    challengers: List[str] = field(default_factory=list)   # arms that lead the leader at an earlier shared stage but have no result at `stage`, best first: reported, never chosen, until run there
    challenger_stages: Dict[str, str] = field(default_factory=dict)   # for each challenger, the name of the earlier stage it leads at
    parent_results: Dict[str, List[str]] = field(default_factory=dict)   # for each leader (winner, leader, contenders) when the stage ``requires`` a parent: its parent result as text, or the missing row named
    compared: Dict[str, Row] = field(default_factory=dict)   # the results at ``stage`` the choice was made among
    evidence: lead_requirement.Evidence = field(default_factory=lead_requirement.Evidence, repr=False, compare=False)   # what the leads among them are tested on
    unrated: List[str] = field(default_factory=list)   # the implementation ids of a near tie that have no structure fit rating yet: rating them settles it
    unnamed: List[str] = field(default_factory=list)   # those of a near tie that no specification names, each as ``<component> --impl <arm>``
    barred: Dict[str, str] = field(default_factory=dict)   # the arms that may not be adopted at ``stage``, whatever their result, each with why: a failed gate case, or less than the stage's minimum
    direction: str = ""              # where the next work goes, when a near tie is settled and it is not the arm in use


def led_earlier(counting: Dict[str, "Standing"], latest: int, leader: str, impl: str) -> Optional[Tuple[int, Row]]:
    """``(stage index, result)`` of ``impl`` at the latest earlier stage it shares with ``leader`` (on the same cases) when it beats the leader's there, else ``None``.
    An arm that has a result at ``latest`` is decided there, so it has none to show."""
    s = counting.get(impl)
    if s is None or impl == leader or latest in s.rows:
        return None
    shared = [i for i in s.rows if i < latest and i in counting[leader].rows and case_identity.comparable(s.rows[i], counting[leader].rows[i])]
    return (max(shared), s.rows[max(shared)]) if shared and ranking.higher(s.rows[max(shared)], counting[leader].rows[max(shared)]) else None


def kept_until_measured(counting: Dict[str, "Standing"], latest: int, leader: str, incumbent: str) -> Dict[str, Row]:
    """``{incumbent: its earlier result}`` when the selected arm scored higher than the leader at an earlier stage they share and has not itself been run at the
    latest stage: it is kept until it is measured there. Only the selected arm is kept so; an archived arm is not under consideration, so it is never in ``counting``."""
    found = led_earlier(counting, latest, leader, incumbent) if incumbent else None
    return {incumbent: found[1]} if found else {}


def challengers_to_measure(counting: Dict[str, "Standing"], latest: int, leader: str, winner: str) -> Dict[str, int]:
    """The arms, best earlier result first, that led the leader at an earlier shared stage and have no result at the latest one, apart from the arm chosen: not
    chosen over it, reported as challengers whose next stage is worth running."""
    found = {impl: hit for impl in counting if impl != winner and (hit := led_earlier(counting, latest, leader, impl)) is not None}
    order = [r["impl"] for r in ranking.rank({impl: hit[1] for impl, hit in found.items()})] if found else []
    return {impl: found[impl][0] for impl in order}


def sufficient_stage(stages: List[Stage], wanted: str) -> Optional[int]:
    """The index of the stage a ``sufficient_tier`` setting names: a stage name, a tier number or ``final`` (the first stage of that tier). ``None`` when nothing
    is stated; an unknown stage or tier raises ``ValueError`` listing the choices, so a typo fails where it is read."""
    from esoi.optimization.leaderboard import tiers
    text = str(wanted if wanted is not None else "").strip()
    if not text:
        return None
    if (index := next((i for i, s in enumerate(stages) if s.name == text and not s.unrun), None)) is not None:
        return index
    try:
        number = tiers.number(text)
    except ValueError:
        number = None
    found = tiers.stage_tiers(stages)
    index = next((i for i, t in enumerate(found) if number is not None and t == number and not stages[i].unrun), None)
    if index is None:
        raise ValueError(f"sufficient_tier {text!r} is neither a stage nor a tier of this cascade; stages: "
                         + ", ".join(f"{s.name} (tier {tiers.label(t)})" for s, t in zip(stages, found) if t is not None and not s.unrun))
    return index


def effective_sufficient(stages: List[Stage], wanted: str) -> Optional[int]:
    """The index of the stage switching is decided at: the caller's stated ``sufficient_tier`` (``sufficient_stage``; ``latest`` means the latest stage run
    decides), else the stage the metric's own list marks ``sufficient=yes``, else the template's default, tier 4 when a higher tier exists
    (``default_sufficient``), else ``None`` (the latest stage run decides). A caller's statement always overrides the metric's default."""
    if str(wanted or "").strip().lower() == "latest":
        return None   # stated explicitly: the latest stage run decides, with no default
    stated = sufficient_stage(stages, wanted)
    if stated is not None:
        return stated
    marked = next((i for i, s in enumerate(stages) if s.sufficient), None)
    return marked if marked is not None else default_sufficient(stages)


def default_sufficient(stages: List[Stage]) -> Optional[int]:
    """The template's default switching tier when nothing states one: the first stage of tier 4 (Joshua's SKILL.md, 2026-12-15: "Tier 4 by
    default (only relevant if any implementation has been run on a higher tier)"). ``None`` when the cascade has no tier 4 stage or no stage
    above it, where the default changes nothing."""
    from esoi.optimization.leaderboard import tiers
    found = tiers.stage_tiers(stages)
    index = next((i for i, t in enumerate(found) if t == 4 and not stages[i].unrun), None)
    if index is None or not any(t is not None and t > 4 for t in found[index + 1:]):
        return None
    return index


def superseded_by_higher(stages: List[Stage], counting: Dict[str, "Standing"], candidates: List[str], sufficient: int, latest: int) -> Tuple[List[str], List[str]]:
    """``(remaining candidates, notes)``: where a stage above the sufficient one holds a result of the same version of the code as the sufficient stage's result for two
    or more candidates (``same_code``), that stage's results supersede, the higher ranked of them keeping its place and the others dropping out. The highest stage decides first."""
    remaining, notes = list(candidates), []
    for index in range(latest, sufficient, -1):
        shared = {impl: counting[impl].rows[index] for impl in remaining if index in counting[impl].rows and sufficient in counting[impl].rows
                  and same_code(counting[impl].rows[index], counting[impl].rows[sufficient])}
        if len(shared) < 2:
            continue
        comparable = case_identity.comparable_with(shared, case_identity.largest_run(shared))
        if len(comparable) < 2:
            continue
        top = ranking.rank(comparable)[0]["impl"]
        lost = sorted(set(comparable) - {top})
        remaining = [impl for impl in remaining if impl not in lost]
        notes.append(f"{stages[index].name} has results for the same versions of {', '.join(sorted(comparable))}, so they supersede "
                     f"{stages[sufficient].name}: {top} ranks above {', '.join(lost)}")
    return remaining, notes


def part_rows(parts: Optional[Dict[str, Dict[str, "Standing"]]], names: List[str], stage: int) -> Dict[str, Dict[str, Row]]:
    """``{part: {impl: its pooled row at the stage}}`` for the named parts of the cases, from each part's standings."""
    return {name: {impl: s.rows[stage] for impl, s in (parts or {}).get(name, {}).items() if stage in s.rows} for name in names}


def decision_for(config, component: str, stages: List[Stage], history: Dict[str, List[Row]], stale: Callable[[Row], str],
                 today: Optional[datetime.date] = None, incumbent: str = "",
                 others_stale: Optional[Callable[[str], Callable[[Row], str]]] = None, sufficient: str = "") -> Tuple[Dict[str, "Standing"], Decision]:
    """``(standings, decision)`` of a metric's cascade over a component's results history: the one entry the check (S10, S33), ``esoi cascade``,
    the leaderboard and ``esoi select`` all use. When a stage names parts in ``lead-on``, each part's rows are the derived slice rows of the
    circumstance of that name, read as whole runs and pooled the same way. A stage that ``requires`` other components reads their results from the
    same log, their rows judged by ``others_stale(component)`` (default: the staleness test of that component). ``incumbent`` is the selected arm.
    ``sufficient`` is the end user's ``sufficient_tier`` (a stage name or tier, see ``sufficient_stage``); an unknown one raises ``ValueError`` at once."""
    sufficient_index = effective_sufficient(stages, sufficient)
    from esoi.optimization.leaderboard.archived import component_baseline, without_archived
    history = without_archived(config, history, component=component)   # an archived implementation is no longer under consideration
    baseline = component_baseline(config, component)   # a baseline stays in the standing (comparable) but never decides the winner
    standing = standings(stages, history, today, stale, config.evaluation)
    others: Dict[str, Dict[str, Standing]] = {}
    for name in sorted({n for s in stages for n in s.requirement.required_components}):
        if name == component:
            others[name] = standing
            continue
        if others_stale is None:
            from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
            judge = lambda row, c=name: stale_reason(config, c, row, True)
        else:
            judge = others_stale(name)
        others[name] = standings(stages, results_log.all_results(config.results_path).get(name, {}), today, judge, config.evaluation)
    log = once_per_file("per-case rows", config.root / config.per_case, lambda: results_log.per_case_rows(config))
    evidence = lead_requirement.Evidence(log, history)
    keep_case_runs(config, component, standing)
    names = sorted({n for s in stages for n in s.requirement.part_names})
    parts: Dict[str, Dict[str, Standing]] = {}
    if names:
        for name in names:
            parts[name] = standings(stages, slice_history(config, component, name, lambda config, component, row, strict: stale(row)), today, stale, config.evaluation)
            keep_case_runs(config, component, parts[name], evidence.of_part(name).per_case)
    from esoi.optimization.leaderboard import structure_tie
    decision = decide(stages, standing, config.evaluation, incumbent, parts, others, sufficient_index, baseline, evidence)
    decision = structure_tie.settled(config, component, stages, standing, decision, incumbent)
    if new := [s.name for i, s in enumerate(stages) if (s.by in ("human", "both") or s.requirement.requires) and any(i in found.rows for found in standing.values())]:
        said = f"what {' and '.join(new)} decides (a stage that a person judges, or that asks for other results) is {provenance.UNCHECKED}"
        decision = replace(decision, notes=decision.notes + [said]) if not decision.why else replace(decision, why=f"{decision.why}; {said}")
    return standing, decision


def decide(stages: List[Stage], standing: Dict[str, Standing], eval_dir: Optional[Path] = None, incumbent: str = "",
           parts: Optional[Dict[str, Dict[str, "Standing"]]] = None, others: Optional[Dict[str, Dict[str, "Standing"]]] = None,
           sufficient: Optional[int] = None, baseline: FrozenSet[str] = frozenset(),
           evidence: lead_requirement.Evidence = lead_requirement.Evidence()) -> Decision:
    """The implementation downstream users take (see the module docstring). When the stage the choice rests on declares a lead requirement
    (``lead_requirement``), the leader replaces the others only with the lead it asks for; arms it has no shown lead over are contenders, which the
    stage's tie-break orders, and with no tie-break the ``incumbent`` (the selected arm) stays when it is one. ``parts`` holds the standings of each
    named part of the cases and ``others`` those of the other components a stage ``requires`` (an arm lacking them is not selectable). A stage with no
    requirement decides as before. ``sufficient`` is the index of the stage the end user stated as sufficient for switching: when a later stage has results
    but at least one arm has a counting result at the sufficient stage, the choice is decided there (arms with a result there compete, later stages having been run on
    the selected arm alone does not stop a switch), except that a later stage's results for the same versions of two or more of those arms supersede
    (``superseded_by_higher``). Without it, or when no later stage has results, the latest stage decides as always. ``baseline`` names the arms
    (``archived.component_baseline``) that stay in the standings (so they are still shown and compared) but never become the ``leader`` or the
    ``winner``: a workaround is never chosen or kept as a challenger to run further, so it never appears as a reason to run anything more.
    ``evidence`` is the per-case log and the histories a required lead is tested on; without it the test is unpaired and says so."""
    counting = {impl: s for impl, s in standing.items() if s.rows}
    if not counting:
        return Decision(notes=["no stage has a counting result, so nothing is chosen by the metric"])
    selectable = {impl: s for impl, s in counting.items() if impl not in baseline} or counting
    latest = max(s.reached for s in counting.values())
    highest, notes, used = latest, [], False
    if sufficient is not None and sufficient < latest and any(sufficient in s.rows for s in counting.values()):
        latest, used = sufficient, True
    at_latest = {impl: s.rows[latest] for impl, s in counting.items() if latest in s.rows}
    requirement = stages[latest].requirement
    if requirement.requires:   # an arm without the results another component asks for is not selectable (``peer_floor.unmet``)
        found = {c: {impl: s.rows[latest] for impl, s in (others or {}).get(c, {}).items() if latest in s.rows} for c in requirement.required_components}
        blocked = {impl: why for impl in sorted(at_latest) if (why := peer_floor.unmet(requirement.requires, impl, found, requirement.alpha, PEER_READING))}
        notes += [f"{impl} is not selectable at {stages[latest].name}: {why}" for impl, why in blocked.items()]
        counting = {impl: s for impl, s in counting.items() if impl not in blocked}
        selectable = {impl: s for impl, s in selectable.items() if impl not in blocked}
        at_latest = {impl: row for impl, row in at_latest.items() if impl not in blocked}
        if not at_latest:
            return Decision(stage=latest, notes=notes + [f"no arm meets what the {stages[latest].name} stage requires"], required=True)
    gated = {impl: why for impl, row in sorted(at_latest.items()) if (why := gate_cases.why_failed(row) or below_minimum(stages[latest], row))}   # this bars the arm whatever its result
    if gated:
        notes += [f"{impl} is not selectable at {stages[latest].name}: {why}" for impl, why in gated.items()]
        counting = {impl: s for impl, s in counting.items() if impl not in gated}
        selectable = {impl: s for impl, s in selectable.items() if impl not in gated}
        compared = list(at_latest.values())
        at_latest = {impl: row for impl, row in at_latest.items() if impl not in gated}
        if not at_latest:
            return Decision(stage=latest, notes=notes + [f"no arm passes every gate case at {stages[latest].name}" if any(map(gate_cases.why_failed, compared)) else f"no arm reaches the minimum of {stages[latest].name}"], required=True, barred=gated)
    reference = case_identity.largest_run(at_latest)
    at_latest, reused = comparable_rows(counting, at_latest, latest, reference)
    notes += reused
    notes += [f"{impl} was scored at {stages[latest].name} {f'by {rival_pairing.SCORED_APART}' if case_identity.scorers_differ(r, reference) else 'on other cases or a different sample'} than {reference['impl']}, "
              "so it is not compared" for impl, r in sorted(at_latest.items()) if not case_identity.comparable(r, reference)]
    selectable_latest = {impl: row for impl, row in at_latest.items() if impl in selectable} or at_latest   # a baseline never decides, even alone
    comparable_selectable = case_identity.comparable_with(selectable_latest, reference)
    ranked = ranking.rank(comparable_selectable)
    leader = ranked[0]["impl"]
    choice = lead_requirement.Choice(leader)
    if requirement.declared:
        choice = lead_requirement.choose(requirement, comparable_selectable, leader, incumbent, part_rows(parts, requirement.part_names, latest), evidence)
        if choice.why and stages[latest].by in AI_JUDGED and requirement.tests_significance:
            choice.why += AI_JUDGES_NOTE
    held = kept_until_measured(selectable, latest, leader, incumbent)
    winner = next(iter(held), choice.winner)
    if used:
        notes.append(f"decided at {stages[latest].name}, the tier stated as sufficient for switching, though {stages[highest].name} has results too")
        names = [impl for impl in ranking_order(at_latest, reference) if impl != winner and impl in selectable]
        kept, extra = superseded_by_higher(stages, selectable, [winner] + names, latest, highest)
        notes += extra
        comparable_selectable = {impl: row for impl, row in comparable_selectable.items() if impl in kept or impl not in [winner] + names}
        if kept and kept[0] != winner and not held:
            winner = kept[0]
    if held:
        notes.append(f"{winner} stays chosen, kept until measured at {stages[latest].name}: it scored higher than {leader} at an earlier stage and has not been run "
                     f"at {stages[latest].name} (the tier worth running on it next)")
    taken: Dict[str, List[str]] = {}
    if requirement.requires:   # the parent result is the leaders' result at this stage; a missing one is named and never a pass (``peer_floor.parent_results``)
        for impl in dict.fromkeys([winner, leader] + list(choice.contenders)):
            results = peer_floor.parent_results(requirement.requires, impl, found, PEER_READING)
            taken[impl] = [r.text() for r in results]
            notes += [f"{impl}: parent result {r.text()}" if not r.missing else f"{impl}: {r.text()}" for r in results]
    challengers = challengers_to_measure(selectable, latest, leader, winner)
    notes += [f"{impl} leads {leader} at {stages[at].name} and is not yet measured at {stages[latest].name}, so {winner} stays until it is; "
              f"run it at {stages[latest].name} to settle which is better" for impl, at in challengers.items()]
    return Decision(winner, latest, leader, sorted(held), notes, "" if held else choice.why, requirement.declared, choice.contenders,
                    stages[latest].name if used else "", list(challengers), {impl: stages[at].name for impl, at in challengers.items()}, taken, compared=comparable_selectable,
                    evidence=evidence, barred=gated)


def ranking_order(at_latest: Dict[str, Row], reference: Row) -> List[str]:
    """The arms scored on the same cases as ``reference``, best first."""
    return [r["impl"] for r in ranking.rank(case_identity.comparable_with(at_latest, reference))]


def below_minimum(stage: Stage, row: Row) -> str:
    """Why a result misses the share of cases that the stage asks for at least, or an empty string."""
    return results_log.if_counted(row, f"its pass rate is below the stage's minimum of {stage.min_pass_rate:g}") if stage.min_pass_rate is not None and ranking.accuracy(whole_row(row)) < stage.min_pass_rate else ""


def not_adoptable(stages: Sequence[Stage], rows: Mapping[str, Row]) -> Dict[str, str]:
    """The implementations that may not be adopted whatever their result, each with why: a gate case failed or was not run, or the result is below its stage's minimum."""
    at = {impl: stage_index(stages, row) for impl, row in rows.items()}
    return {impl: why for impl, row in rows.items() if (why := gate_cases.why_unconfirmed(row) or ("" if at[impl] is None else below_minimum(stages[at[impl]], row)))}


def gate_met(stage: Stage, row: Row, selected_row: Optional[Row], eval_dir: Optional[Path] = None) -> Tuple[bool, str]:
    """Whether a result at this stage earns the next stage, and if not, why. A failed gate case (``gate_cases``) fails it whatever the stage's gate."""
    if failed := gate_cases.why_failed(row):
        return False, failed
    if stage.gate == "all-pass" and ranking.accuracy(row) < 1:
        return False, results_log.if_counted(row, "not every case passed")
    if stage.gate == "competitive" and selected_row is not None and ranking.higher(selected_row, row):
        return False, f"{selected_row['impl']} has a better result at this stage"
    low = below_minimum(stage, row)
    return not low, low


def next_stage(stages: List[Stage], mine: Standing, selected: Optional[Standing] = None,
               eval_dir: Optional[Path] = None,
               inherited: Optional[Callable[[Stage], Tuple[bool, str]]] = None) -> Tuple[Optional[int], str]:
    """``(stage index, why)`` for the first stage with no counting result, once every earlier stage's gate is met; else
    ``(None, why nothing is next)``. A stage never run is ``not run``, never an estimate."""
    for index, stage in enumerate(stages):
        if stage.inherited and inherited is not None and not (foundation := inherited(stage))[0]:   # the foundation's gate, checked first and never re-proved here
            return None, f"stopped before {stage.name}: the foundation's {stage.inherits} stage has not passed ({foundation[1]})"
        if stage.unrun:
            continue
        row = mine.rows.get(index)
        if row is None:
            return index, f"expired: {mine.expired[index][1]}" if index in mine.expired else "not run"
        met, why = gate_met(stage, row, rival_row(selected, mine, index), eval_dir)
        if not met:
            return None, f"stopped after {stage.name}: {why}"
    return None, "every stage has a counting result"


def rival_row(selected: Optional["Standing"], mine: "Standing", index: int) -> Optional[Row]:
    """The selected arm's row at the stage, when the arm being asked about is another arm."""
    return selected.rows.get(index) if selected and selected.impl != mine.impl else None


def shared_pair(stages: List[Stage], standing: Dict[str, Standing], first: str, second: str) -> Optional[Tuple[Row, Row]]:
    """The two implementations' rows at the latest stage both have a counting result for, scored on the same cases and
    sample, or ``None`` when they share none."""
    a, b = standing.get(first), standing.get(second)
    if a is None or b is None:
        return None
    common = [i for i in a.rows if i in b.rows and case_identity.comparable(a.rows[i], b.rows[i])]
    return (a.rows[max(common)], b.rows[max(common)]) if common else None


def solution_choice(config, registry, solution: Row, component: str, current: str, history: Dict[str, List[Row]],
                    stale: Callable, today: Optional[datetime.date] = None) -> Optional[tuple]:
    """What the cascade says about a solution's selected arm ``current``, or ``None`` when no linked metric has a readable
    cascade with counting results (the plain comparison then applies). ``(None, None, decision)`` means the selected arm stays;
    otherwise ``(winner, (current's row, winner's row) at their latest shared stage or None, the Decision)``. ``stale`` is
    ``stale_reasons.stale_reason``."""
    from esoi.structure.intent_registry.tables import ids
    by_id = {m.get("metric_id", ""): m for m in registry.metrics}
    stages: List[Stage] = []
    chosen_metric: dict = {}
    for metric_id in ids(solution.get("metric_ids", "")):
        if ids(by_id.get(metric_id, {}).get("measures_metric_ids", "")):
            continue   # a metric's metric evaluates metrics, not the solution's implementations
        found, errors = load_stages(config, by_id.get(metric_id, {}))
        if found and not errors:
            stages, chosen_metric = found, by_id.get(metric_id, {})
            break
    if not stages:
        return None
    from esoi.optimization.leaderboard import switching_policy
    standing, decision = decision_for(config, component, stages, history, lambda row: stale(config, component, row, True), today, current,
                                      sufficient=switching_policy.sufficient_tier_for(config, solution.get("solution_id", ""), chosen_metric))
    if not decision.winner:
        return (None, None, decision) if decision.barred else None
    if decision.winner == current:
        return None, None, decision
    return decision.winner, shared_pair(stages, standing, current, decision.winner), decision
