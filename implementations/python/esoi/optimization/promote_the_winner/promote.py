"""Promote the implementation that the solution's own metric says is best.

``esoi select --promote`` reads the leaderboard's verdict for every evaluated solution. Where a rival clearly beats the
selected implementation (the same cases, the same sample, by the rule of ``leaderboard.decisions``: a significant one-sided paired
test where per-case rows exist for both arms, else a best guess where the solution allows it), it either

* switches the solution's ``selected`` in the specifications to the winner (the metric's command lists the arms to measure and is never
  rewritten: the choice lives in ``selected``), and writes the
  evidence into ``selected_by``, a column added when it is missing (the date of each results row,
  the commit, the cases hash, the pass counts), when the
  solution's ``promotion`` cell is empty or says ``automatic`` (selection follows the metric: no person decides); or
* (a solution with no `selected` yet gets its first choice the same way: the arm with the highest result on the latest stage
  that has one, or a blocked proposal naming the arms when the best are tied)
* prints the exact proposal (the same edits) for a person to apply, only when the solution opted out by naming another value
  in the cell (``proposal`` is the word; ``--apply`` then applies it).

Two things leave the choice to a person whatever ``promotion`` says. An implementation a person chose (``esoi override``) stays until a person lifts that: a rival is
only proposed, with the recorded reason. And results noted by hand never select, however clear they are: the proposal shows them, says how sure they are, that the gap may come from when
each way was used (``leaderboard.noted_standing``), and the one command by which a named person decides (``Proposal.decide``), which ``--apply`` does not stand in for.

Humans need only review metrics: the proposal and the evidence are the metric's, not an implementation to read. It never
promotes on a row without a ``cases_sha``, on rows of different cases, on a result that is stale (uncommitted code, or
code that changed since the commit), on a selection table that still holds its own default (two copies would
disagree), or on a solution that is not an evaluated one.
"""
from __future__ import annotations

import datetime
import dataclasses
import os
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional

from esoi.terminal_text import failure
from esoi.structure.intent_registry import artifacts
from esoi.structure.library_adoption import screen
from esoi.optimization.leaderboard import arm_selection, case_identity, gate_cases, noted_by_hand, noted_for_a_person, noted_standing, ranking, results_log, rival_decisions, structure_tie, switching_policy, cascade_stages
from esoi.optimization.leaderboard import tiers
from esoi.optimization.leaderboard.scorer_history import with_scorers
from esoi.optimization.promote_the_winner import changed_cases
from esoi.optimization.leaderboard.way_in_use import choose_command
from esoi.optimization.leaderboard.ways_side_by_side import stop_command
from esoi.optimization.leaderboard.interface import held_out_parts, rival_pairing, stage_standings
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specify_from_code.declarations import intent_folder
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import NOT_COMPARABLE, stale_reason
from esoi.structure.intent_registry.registry import Registry
from esoi.runtime.implementation_selection.select import load_table
from esoi.structure.intent_registry.rowedit import edit_row
from esoi.structure.intent_registry.who_writes import agent_variable
from esoi.structure.intent_registry.specs import is_archived
from esoi.structure.intent_registry.tables import ids, read_csv

AUTOMATIC = "automatic"
PROPOSAL = "proposal"   # the value a solution names in `promotion` to opt out: its winner is only proposed to a person
Row = Dict[str, str]


def is_automatic(solution: Row) -> bool:
    """Whether the metric alone may promote the solution's winner: the ``promotion`` cell is empty (the default) or ``automatic``;
    any other value (``proposal``) is an opt-out that leaves the switch to a person."""
    return (solution.get("promotion") or "").strip().lower() in ("", AUTOMATIC)


@dataclass
class Proposal:
    """One solution's promotion: what would change, why, and whether it may be applied without a person."""
    solution_id: str
    status: str                      # promote | propose | blocked | held (asked for with ``explain``: ahead, but not by a result or a lead that counts yet)
    current: str = ""
    winner: str = ""
    reason: str = ""
    selected: str = ""               # the new `selected` cell
    selected_by: str = ""            # the evidence written beside it
    edits: List[str] = field(default_factory=list)
    name: str = ""                   # the winning implementation's name in the specifications
    decide: str = ""                 # the command by which a person decides, when only a person may: ``--apply`` then writes nothing
    showed: str = ""   # what each alternative showed, when results noted by hand can propose none
    by_sign: str = ""  # for something done one time, the alternative that the person's own sign points to
    offer: str = ""   # how a rating of structure could settle a near tie
    how: str = ""            # how the winner stands to the one in use, no surer than it is
    failing: bool = False   # the one in use failed a gate case, or is below its stage's minimum, and nothing may take its place
    unsure: bool = False     # the winner is only ahead by what may be chance, so nothing is wrong while it isn't adopted
    shown: List[str] = field(default_factory=list)   # the results noted by hand that it rests on, as lines to print


@dataclass(frozen=True)
class Subject:
    """The solution being promoted and everything its proposal reads: specifications, the component's arms and rows, the incumbent."""
    config: Config
    registry: Registry
    solution: Row
    component: str
    current: str
    arms: Dict[str, List[Row]]
    per_case: Dict
    stale: Callable
    today: str
    table: Dict

    def stale_reason(self, row: Row) -> str:
        """Why a result row does not count (uncommitted or changed code), else ``""``."""
        return self.stale(self.config, self.component, row, True)


def spec_name(implementations: List[Row], sid: str, winner: str) -> str:
    """The name the specifications give the winning arm: a harness arm ``lexical_index`` is the specification ``solution:lexical-index`` when the two
    differ only in dashes, underscores or case; the arm's own name when no specification matches."""
    def key(text: str) -> str:
        return text.strip().lower().replace("-", "_")
    for row in implementations:
        implementation_id = row.get("implementation_id") or ""
        if implementation_id.startswith(f"{sid}:") and key(implementation_id.split(":", 1)[1]) == key(winner):
            return implementation_id.split(":", 1)[1]
    return winner


def chosen_name(subject: Subject, arm: str) -> str:
    """The name of the implementation that a measured arm is: the one whose name it has or whose artifacts list its run command, else the arm's own."""
    rows, sid = subject.registry.implementations, subject.solution["solution_id"]
    return arm_selection.implementation_of_arm(rows, sid, subject.component, arm) or spec_name(rows, sid, arm)


def new_selected(subject: Subject, winner: str) -> str:
    """The ``selected`` cell for the winner, in the style the old one is written in (a path, ``solution:name``, a name), named as the
    specifications name it. A path is kept only when it says which implementation is meant: for a file that holds several of the solution's, the name is written."""
    config, registry, component = subject.config, subject.registry, subject.component
    old = (subject.solution.get("selected") or "").strip()
    sid = subject.solution["solution_id"]
    arm, winner = winner, chosen_name(subject, winner)
    if "/" in old.split("::")[0]:
        spec = next((r for r in registry.implementations if r.get("implementation_id") == f"{sid}:{winner}"), {})
        path = (artifacts.code_of(spec)).strip()
        if path and sum(artifacts.code_of(r).strip().split("::")[0] == path.split("::")[0] for r in registry.implementations if r.get("solution_id") == sid) > 1:
            return winner
        guess = f"{config.evaluation_dir}/{component}/impls/{arm}.py"
        return path or (guess if (config.root / guess).is_file() else "")
    return f"{sid}:{winner}" if old.startswith(f"{sid}:") else winner


def evidence(own: Row, rival: Row, current: str, winner: str, today: str, why: str = "", sure: bool = True) -> str:
    sample = f", sample {rival['sample']}" if (rival.get("sample") or "").strip() else ""
    return (f"promoted {today} by esoi select --promote on the solution's own metric: {winner} {'beat' if sure else 'was chosen over'} {current} on the same cases "
            f"(cases_sha {rival.get('cases_sha', '')}{sample}); {winner} {ranking.result_words(rival)} "
            f"run {rival.get('date', '')} at {rival.get('git_sha', '')}; {current} {ranking.result_words(own)} "
            f"run {own.get('date', '')} at {own.get('git_sha', '')}" + (f"; rule: {why}" if why else ""))


def cascade_evidence(own: Row, rival: Row, current: str, winner: str, today: str, why: str = "", sure: bool = True) -> str:
    return (f"promoted {today} by esoi select --promote on the solution's metric cascade: {winner} is chosen over {current} by the "
            f"latest stage run; at their latest shared stage (cases_sha {rival.get('cases_sha', '')}) {winner} "
            f"{ranking.result_words(rival)} run {rival.get('date', '')} at {rival.get('git_sha', '')}; "
            f"{current} {ranking.result_words(own)} run {own.get('date', '')} at {own.get('git_sha', '')}" + (f"; rule: {why}" if why else ""))


def solution_stages(config: Config, registry: Registry, solution: Row) -> List[cascade_stages.Stage]:
    """The cascade stages of the first of the solution's metrics that has a readable cascade, else none."""
    by_id = {m.get("metric_id", ""): m for m in registry.metrics}
    for metric_id in ids(solution.get("metric_ids", "")):
        found, errors = cascade_stages.load_stages(config, by_id.get(metric_id, {}))
        if found and not errors:
            return found
    return []


def latest_rows(subject: Subject, stages: List[cascade_stages.Stage]):
    """``(rows per arm at the latest counting stage, that stage or None, why there are none)``."""
    config, arms = subject.config, subject.arms
    if not stages:
        rows = {impl: rs[-1] for impl, rs in arms.items() if rs and not subject.stale_reason(rs[-1])}
        return rows, None, ("" if rows else "no counting result yet (run `esoi run` on committed code)")
    standing = stage_standings.standings(stages, arms, None, subject.stale_reason, config.evaluation)
    counting = {impl: st for impl, st in standing.items() if st.rows}
    if not counting:
        return {}, None, "no stage has a counting result yet (run `esoi run` on committed code, or `esoi run --stale`)"
    latest = max(st.reached for st in counting.values())
    return {impl: st.rows[latest] for impl, st in counting.items() if latest in st.rows}, stages[latest], ""


def first_choice(subject: Subject) -> Proposal:
    """The proposal for a solution whose ``selected`` is empty: the arm with the highest result on the latest cascade stage
    that has a counting result, when it is the only such arm or no other arm there is within the noise of it. Equal results are a
    tie, which the metric cannot break: the proposal is blocked and names the arms, so a person (or the project's tie rule)
    decides. The winning arm must also meet the gate of the stage it was chosen at."""
    config = subject.config
    proposal = Proposal(subject.solution["solution_id"], "blocked", "", "")
    rows, stage, none_reason = latest_rows(subject, solution_stages(config, subject.registry, subject.solution))
    if none_reason:
        proposal.reason = none_reason
        return proposal
    kept_out = {impl: why for impl, row in rows.items() if (why := gate_cases.why_unconfirmed(row) or (stage_standings.gate_met(stage, row, None, config.evaluation)[1] if stage else ""))}
    if len(kept_out) < len(rows):   # the best of those that may be selected
        rows = {impl: row for impl, row in rows.items() if impl not in kept_out}
    winner_name = rival_decisions.best_guess(rows, config.evaluation)[0]
    ranked = ranking.rank(case_identity.comparable_with(rows, case_identity.largest_run(rows)))
    where = stage.name if stage else "the results log"
    if winner_name is None:   # exactly equal estimates, or nothing to choose from: the metric cannot break it
        proposal.reason = (f"a tie at {where}: " + ", ".join(f"{r['impl']} {ranking.result_words(r)}" for r in ranked)
                           + "; the metric cannot break it (best guess on the point estimate), so no arm is selected")
        return proposal
    leader = rows[winner_name]
    if winner_name in kept_out:
        proposal.reason = f"{leader['impl']} leads at {where} but cannot be selected: {kept_out[winner_name]}"
        return proposal
    return first_selection(subject, proposal, leader, ranked, where)


def first_selection(subject: Subject, proposal: Proposal, leader: Row, ranked: List[Row], where: str) -> Proposal:
    """Fill the proposal of a first selection: the winner, its evidence, the edits and whether a person must apply them."""
    solution, today = subject.solution, subject.today
    sid = solution["solution_id"]
    proposal.winner, proposal.status = leader["impl"], "propose"
    proposal.selected, proposal.name = new_selected(subject, proposal.winner), chosen_name(subject, proposal.winner)
    others = ", ".join(f"{r['impl']} {ranking.result_words(r)}" for r in ranked[1:]) or "no other arm has a result"
    proposal.selected_by = (f"selected {today} by esoi select --promote as a best guess (no incumbent to test against) on the solution's metric: {proposal.winner} "
                            f"{ranking.result_words(leader)} at {where} (cases_sha {leader.get('cases_sha', '')}, "
                            f"run {leader.get('date', '')} at {leader.get('git_sha', '')}); {others}")
    proposal.edits = [f"solutions.csv {sid}: selected '' -> {proposal.selected!r}", f"Evidence: {proposal.selected_by}"]
    automatic = is_automatic(solution)
    proposal.reason = ("selection follows the metric (the solution's `promotion` is automatic or empty)" if automatic
                       else "the solution's `promotion` is `proposal`: a person applies this (esoi select --promote --apply)")
    if automatic:
        proposal.status = "promote"
    return proposal


def stage_missing(subject: Subject, winner: str, need: str, origin: str) -> str:
    """Why a switch to ``winner`` waits for the cascade stage ``need`` that the project or solution requires, or ``""`` when the
    winner has a counting result at that stage or a later one."""
    found = solution_stages(subject.config, subject.registry, subject.solution)
    if not found:
        return f"the {origin} requires stage {need}, but the solution's metric has no cascading conditionals"
    names = [st.name for st in found]
    if need not in names:
        return f"the {origin} requires stage {need}, which the metric's cascading conditionals do not list"
    standing = stage_standings.standings(found, subject.arms, None, subject.stale_reason, subject.config.evaluation)
    if winner in standing and any(i >= names.index(need) for i in standing[winner].rows):
        return ""
    return f"the {origin} requires a result at stage {need} before switching, and {winner} has none yet; run it there"


@dataclass
class Choice:
    """A rival the metric picked over the selected implementation: the pair of rows to compare and how it was picked."""
    winner: str
    pair: Optional[tuple]
    via_cascade: bool
    claim_policy: switching_policy.Policy
    fraction: float
    asked: bool = False   # the project itself says that the lead is enough, or that the one in use may not be used
    why: str = ""   # the lead requirement's phrase when the cascade's stage declares one
    unfit: str = ""   # why the one in use may not be used by its own metric, whatever the lead
    offer: str = ""   # how a rating of structure could settle it, when the lead is a near tie


def pick_rows(arms: Dict[str, List[Row]], per_case: Dict, fraction: float) -> Dict[str, List[Row]]:
    """The arms' rows on the selection part (the held-out share kept out), only the arms that have any."""
    if not fraction:
        return {impl: rs for impl, rs in arms.items() if rs}
    parts = {impl: [part for r in rs if (part := held_out_parts.part_row(per_case, r, fraction, False)) is not None] for impl, rs in arms.items()}
    return {impl: rs for impl, rs in parts.items() if rs}


def cascade_choice(subject: Subject, via: tuple, pick_policy: switching_policy.Policy,
                   claim_policy: switching_policy.Policy) -> Optional[Choice]:
    """The cascade's leader as a choice, when switching to it takes a shown (or allowed guessed) gain."""
    winner, pair, decision = via
    if winner is None:
        return None
    if pair is not None and not decision.required and subject.current not in decision.barred:   # a cascade names the leader at its latest stage; switching still takes a shown (or allowed guessed) gain
        current = subject.current                      # (a stage with a lead requirement has already asked for its own lead, and may pick a cheaper arm)
        shown = rival_decisions.decisions({current: pair[0], winner: pair[1]}, current, subject.config.evaluation, None, subject.per_case, pick_policy)
        if not any(d.outcome == "rival" and d.switch for d in shown):
            return None
    return Choice(winner, pair, True, claim_policy, claim_policy.holdout, decision.required or subject.current in decision.barred, decision.why,
                  decision.barred.get(subject.current, ""), structure_tie.what_to_rate(decision))


def pick_winner(subject: Subject, claim_policy: switching_policy.Policy) -> Optional[Choice]:
    """The rival that clearly beats ``current`` (by the cascade's latest stage, else the paired decision), or None."""
    config, current, per_case = subject.config, subject.current, subject.per_case
    fraction = claim_policy.holdout
    pick_policy = dataclasses.replace(claim_policy, holdout=0.0)   # the leader is chosen on the selection part; claims use the held-out part
    pick_arms = pick_rows(subject.arms, per_case, fraction)
    if current not in pick_arms:
        return None
    rows = {impl: rs[-1] for impl, rs in pick_arms.items()}
    via = stage_standings.solution_choice(config, subject.registry, subject.solution, subject.component, current, pick_arms, subject.stale)
    if via is not None:   # the metric has cascading conditionals: the latest stage run decides (esoi.optimization.leaderboard.stage_standings)
        return cascade_choice(subject, via, pick_policy, claim_policy)
    beaten = rival_decisions.challengers(rows, current, config.evaluation, pick_arms, per_case, pick_policy)
    if not beaten:
        return None
    winner = ranking.rank({r["impl"]: r for r in beaten})[0]["impl"]
    pair = next(((own, rival) for own, rival in rival_pairing.rival_pairs(rows, current, config.evaluation, pick_arms)[0]
                 if rival["impl"] == winner), None)
    return Choice(winner, pair, False, claim_policy, fraction)


def block_reason(subject: Subject, choice: Choice, own: Row, rival: Row) -> str:
    """Why the switch cannot be promoted now (a result does not count, a required stage is missing, a table default), else ``""``."""
    winner, policy = choice.winner, choice.claim_policy
    why = next((f"{name}: {text}" for name, row in ((subject.current, own), (winner, rival))
                if (text := "its row has no cases_sha" if case_identity.unverified(row) else subject.stale_reason(row))), "")
    if why:
        return f"a result does not count ({why}). {measure_again(subject, winner)}"
    if unconfirmed := gate_cases.why_unconfirmed(rival):   # a failed gate case blocks whatever the pass rate; a gate not run is not shown to hold
        return f"{winner} cannot be promoted: {unconfirmed}"
    need = policy.require_stage
    waits = stage_missing(subject, winner, need, policy.source("require_stage")) if need else ""
    if waits:
        return waits
    if (subject.table.get(subject.solution["solution_id"]) or {}).get("default"):
        return ("its selection table entry holds its own default; delete that `default` so the specifications' "
                "`selected` is the only copy, then promote")
    return ""


def measure_again(subject: Subject, winner: str) -> str:
    """What to do when a result of the two doesn't count yet, with the commands to paste."""
    config, sid = subject.config, subject.solution["solution_id"]
    if not (config.root / config.evaluation_dir / subject.component / "score.py").is_file():   # nothing to run: somebody wrote the results in
        return f"These results were written in by hand, without a scorer. Next: `esoi attest {sid} WAY --result PASSED/TOTAL --each-separate` for each way, and then a person chooses"
    runs = " and ".join(f"`esoi run {subject.component} --impl {impl} --record`" for impl in (subject.current, winner) if impl)
    return f"Next: commit the code, then {runs}, then `esoi select --promote {subject.solution['solution_id']}`"


def not_callable(subject: Subject, winner: str) -> str:
    """Why a call could not run the winner, or an empty string. A solution whose code declares implementations runs only those; one with no code has no call to serve."""
    from esoi.runtime.implementation_selection import selection_cascade, selection_registry, variants
    config, sid = subject.config, subject.solution["solution_id"]
    name = selection_registry.key(variants.base_of(chosen_name(subject, winner)))
    if name in selection_cascade.names(sid, here(config)):   # the specifications list its code, so the project's code needn't be loaded to know
        return ""
    declared = declared_names(config, sid)
    if not declared or name in declared:
        return ""
    if arm_selection.measures_the_package(config, subject.component, winner):
        return (f"{winner} measures whatever a call runs at the time, so it is no implementation to switch to. "
                f"Next: measure each by its own name, `esoi run {subject.component} --impl NAME --record` (declared: {', '.join(sorted(declared))})")
    return (f"a call can't run {winner}: the code declares {', '.join(sorted(declared))} and not {winner}, which is only measured. "
            f"Next: put `@implementation(\"{sid}\", \"{name}\")` on its code in the package, then `esoi specs sync`, then `esoi select --promote {sid}`")


def here(config: Config) -> Dict[str, str]:
    """The environment of a call made in this project."""
    from esoi.runtime.implementation_selection.selection_registry import ROOT_ENV
    return dict(os.environ, **{ROOT_ENV: str(config.root)})


def declared_names(config: Config, solution_id: str) -> List[str]:
    """The implementations the project's code declares for the solution, none when it has no code that can be loaded."""
    from esoi.runtime.implementation_selection import selection_cascade
    try:
        return list(selection_cascade.load_declared(config, solution_id))
    except Exception:   # the project's own code runs on import: what it raises means only that nothing is declared here
        return []


def chosen_on_text(own: Row, rival: Row, current: str, winner: str, fraction: float) -> str:
    """The sentence naming the selection part a winner was chosen on, when a held-out share was kept out."""
    if not fraction:
        return ""
    return (f"chosen on the selection part ({own.get('cases')} cases, a held-out share of {fraction:g} kept out): {winner} "
            f"{rival.get('passed')}/{rival.get('cases')}, {current} {own.get('passed')}/{own.get('cases')}")


def claim_evidence(subject: Subject, choice: Choice, own: Row, rival: Row, chosen_on: str):
    """The pair of rows and the rule text the evidence rests on, and whether the lead is sure; with a held-out share, the held-out claim's rows."""
    arms = subject.arms
    decided = next((d for d in rival_decisions.decisions({impl: rs[-1] for impl, rs in arms.items()}, subject.current, subject.config.evaluation,
                                                         arms, subject.per_case, choice.claim_policy) if d.rival == choice.winner), None)
    if choice.fraction and decided is not None:   # the evidence names the held-out numbers the claim rests on
        own, rival = decided.own, decided.other
    reason = f"{decided.rule}: {decided.text}" if decided else ""
    if choice.fraction:
        reason = f"{chosen_on}; its claim is the held-out result, {reason}"
    return own, rival, reason, bool(decided and decided.significant)


def judge_choice(subject: Subject, choice: Choice) -> Proposal:
    """The proposal for a chosen rival: blocked with a reason, or the edits and evidence of the switch."""
    solution, current, today = subject.solution, subject.current, subject.today
    sid, winner, fraction = solution["solution_id"], choice.winner, choice.fraction
    proposal = Proposal(sid, "blocked", current, winner)
    if choice.pair is None:   # the cascade named the winner without the current one: its result is out of date, or the two never ran on the same cases
        recorded = {impl: subject.arms[impl][-1] for impl in (current, winner) if subject.arms.get(impl)}
        old = "; ".join(f"{impl}: {why}" for impl, row in recorded.items() if (why := subject.stale_reason(row)))
        if old:
            return Proposal(sid, "held", current, "", f"{current} stays: a result does not count any more ({old}), so the two can't be compared. {measure_again(subject, winner)}")
        if len(recorded) == 2 and (apart := rival_pairing.scored_apart(recorded[current], recorded[winner])):
            return Proposal(sid, "held", current, "", f"{current} stays: {apart}. {measure_again(subject, winner)}")
        proposal.reason = "no run of the two on the same cases and sample"
        return proposal
    if reason := written_reason_to_stay(subject.registry, sid, winner):
        return Proposal(sid, "held", current, "", f"{current} stays, for the reason written in waivers.csv: {reason} Remove that waiver once it no longer holds, and {winner} is promoted")
    own, rival = choice.pair
    chosen_on = chosen_on_text(own, rival, current, winner, fraction)
    own, rival = held_out_parts.whole_row(own), held_out_parts.whole_row(rival)
    claimed_own, claimed_rival, reason, sure = claim_evidence(subject, choice, own, rival, chosen_on)
    proposal.unsure = not (sure or choice.asked or gate_cases.why_failed(own))
    blocked = block_reason(subject, choice, own, rival)
    if blocked:
        proposal.reason = blocked
        return proposal
    selected = new_selected(subject, winner)
    if not selected:
        proposal.reason = f"no implementation specification or impls file of {winner} to point `selected` at"
        return proposal
    proposal.selected, proposal.name = selected, chosen_name(subject, winner)
    own, rival = claimed_own, claimed_rival
    proposal.how = (f"{winner} is to replace the selected {current}, because {'' if fails.startswith('its') else 'it '}{fails}" if (fails := gate_cases.why_failed(own) or choice.unfit) else f"{winner} beats the selected {current}" if sure
                    else f"{winner} is ahead of the selected {current}, but it may be chance")
    reason = "; ".join(x for x in (reason, choice.why) if x)
    proposal.selected_by = (cascade_evidence if choice.via_cascade else evidence)(own, rival, current, winner, today, reason, sure)
    proposal.offer = choice.offer
    return left_by_changed_cases(subject, finish_switch(proposal, solution, selected), rival)


def written_reason_to_stay(registry: Registry, solution_id: str, winner: str) -> str:
    """Why the waivers excuse that the winner isn't selected (rule S10 for this winner, S33 for the solution), blank when none does: what somebody wrote down is not switched over."""
    excused = {("S10", f"{solution_id}:{winner}"), ("S33", solution_id)}
    return next((reason for w in registry.waivers if (w.get("rule", ""), w.get("path", "")) in excused and (reason := " ".join(w.get("reason", "").split()))), "")


def left_by_changed_cases(subject: Subject, proposal: Proposal, rival: Row) -> Proposal:
    """The proposal with what changed in its cases since the two were last compared: which cases went and came, and what the earlier ones said. A switch that only holds because
    cases were taken out or changed is a person's to make, since whoever changes the cases could otherwise choose the winner."""
    found = changed_cases.since_last(subject.config, subject.component, proposal.current, proposal.winner, rival.get("cases_sha", ""))
    if found is None:
        return proposal
    proposal.selected_by += f"; {found.words}"
    proposal.edits[-1] = f"Evidence: {proposal.selected_by}"
    if found.rests_on_removed:
        proposal.status, proposal.decide = "propose", choose_command(proposal.solution_id, proposal.name or proposal.winner)
        proposal.reason = f"{found.words}. {proposal.winner} is ahead only without the cases that were taken out or changed, so a person decides whether that was right"
    return proposal


def finish_switch(proposal: Proposal, solution: Row, selected: str) -> Proposal:
    """The edits of a switch and whether the solution lets it be applied without a person."""
    sid = solution["solution_id"]
    proposal.edits = [f"solutions.csv {sid}: selected {solution.get('selected', '')!r} -> {selected!r}", f"Evidence: {proposal.selected_by}"]
    proposal.status = "promote" if is_automatic(solution) else "propose"
    proposal.reason = ("selection follows the metric (the solution's `promotion` is automatic or empty)" if proposal.status == "promote"
                       else "the solution's `promotion` is `proposal`: a person applies this")
    return proposal


BY_HAND = "results noted by hand never choose by themselves"


def lift_command(solution_id: str) -> str:
    """The command by which a named person ends an override."""
    return f'esoi override {solution_id} --lift --why "YOUR REASON" --by NAME --apply'


def noted_choice(subject: Subject, found: noted_standing.Comparison) -> Proposal:
    """What the results noted by hand lead to: a proposal for a person with everything to weigh, or (``held``) why nothing changes. They never select: which way was used when is a person's to know."""
    sid, current = subject.solution["solution_id"], subject.current
    ways = [(r.get("implementation_id") or "").split(":", 1)[-1] for r in subject.registry.implementations if r.get("solution_id") == sid and not is_archived(r)]
    proposal = Proposal(sid, "held", current, found.proposed, shown=found.lines(current, reasons=True), showed=found.showed(ways))
    reasons = "; ".join(found.reasons)
    if found.using:
        proposal.reason = f"{' and '.join(found.using)} stay in use. To stop one:\n" + "\n".join(f"  {stop_command(sid, way, found.using)}" for way in found.using)
        return proposal
    if found.ahead and found.ahead == current:
        proposal.reason = f"{current} stays selected"
        return proposal
    if not found.proposed and current and current not in found.crossed and current not in found.short:
        proposal.reason = f"{current} stays selected: {found.verdict.text}"
        return proposal
    if found.proposed:
        proposal.name = chosen_name(subject, found.proposed)
    proposal.by_sign = found.ahead if found.verdict.once else ""
    proposal.status, proposal.decide = "propose", choose_command(sid, proposal.name or proposal.by_sign or "NAME")
    proposal.reason = reasons or (BY_HAND if found.proposed else found.verdict.text)
    return proposal


def held_by_a_person(config: Config, registry: Registry, solution: Row, proposal: Proposal) -> Proposal:
    """The proposal with a person's override respected: while it holds, a rival is only proposed, with the recorded reason."""
    from esoi.optimization.leaderboard.selected_implementation import if_the_count_is_wrong, standing_override
    sid = solution["solution_id"]
    held = standing_override(config, sid, arm_selection.chosen_name(solution, registry)) if proposal.current and proposal.winner and proposal.winner != proposal.current else None
    if held is None or proposal.status not in ("promote", "propose"):
        return proposal
    who = "a person" if held["by"] in ("", "person") else held["by"]
    chosen = f"{who} chose {proposal.current} (“{held['why']}”), and that holds until a person lifts it"
    proposal.reason = chosen + (f"; also: {proposal.reason}" if proposal.decide else "") + (f". {correct}" if (correct := if_the_count_is_wrong(registry, sid)) else "")
    proposal.status, proposal.decide = "propose", choose_command(sid, proposal.name or proposal.winner)
    return proposal


def ruled_out(subject: Subject, policy: switching_policy.Policy) -> Optional[Proposal]:
    """What the gate cases and a stage's minimum keep from being promoted: the one in use fails them and nothing may take its place, or the one that is ahead fails them. None otherwise."""
    sid, current = subject.solution["solution_id"], subject.current
    rows = {impl: rs[-1] for impl, rs in subject.arms.items() if rs}
    via = stage_standings.solution_choice(subject.config, subject.registry, subject.solution, subject.component, current, subject.arms, subject.stale)
    barred = dict(via[2].barred) if via is not None else {}
    if current in rows and (why := barred.pop(current, "") or gate_cases.why_failed(rows[current])):
        return Proposal(sid, "held", current, "", f"{current} is in use although {why if why.startswith('its') else 'it ' + why}, and nothing measured on the same cases may take its place", failing=True)
    found = [d for d in rival_decisions.decisions(rows, current, subject.config.evaluation, subject.arms, subject.per_case, policy) if d.outcome == "rival"] if current in rows else []
    ahead = ranking.rank({d.rival: d.other for d in found if d.barred or d.rival in barred})
    if not ahead:
        return None
    name = ahead[0]["impl"]
    return Proposal(sid, "held", current, name, f"it may not be adopted, whatever its result: {barred.get(name) or next(d.barred for d in found if d.rival == name)}")


def held_back(subject: Subject, policy: switching_policy.Policy) -> Optional[Proposal]:
    """The implementation that is ahead without being promoted, and why: it failed a gate, its results don't count yet (uncommitted or changed code), the lead isn't what the project asks for, or a
    rating could settle a near tie. None when there is nothing to say."""
    sid = subject.solution["solution_id"]
    if (out := ruled_out(subject, policy)) is not None:
        return out
    seen = dataclasses.replace(subject, stale=lambda config, component, row, strict: subject.stale(config, component, row, False))   # every result as if its code were committed
    if (choice := pick_winner(seen, policy)) is not None:
        rows = choice.pair or tuple(rs[-1] for impl, rs in subject.arms.items() if impl in (subject.current, choice.winner))
        why = "; ".join(f"{row.get('impl', '')}: {text}" for row in rows if (text := subject.stale_reason(row))) or "the results of the code as it was last committed don't show it"
        ahead = "" if NOT_COMPARABLE in why else choice.winner   # nobody can tell whether the numbers are of this code, so none is said to be preferred
        return Proposal(sid, "held", subject.current, ahead, f"a result does not count yet ({why}). {measure_again(subject, choice.winner)}")
    asks_less = dataclasses.replace(policy, alpha=switching_policy.ALPHA, min_cases=0, require_significance=False)
    if (choice := pick_winner(seen, asks_less)) is not None:
        rows = {impl: rs[-1] for impl, rs in subject.arms.items() if rs}
        found = next((d.text for d in rival_decisions.decisions(rows, subject.current, subject.config.evaluation, subject.arms, subject.per_case, policy) if d.rival == choice.winner), "")
        return Proposal(sid, "held", subject.current, choice.winner, f"{found or 'its lead is smaller than the project asks for'}. Next: record both on more cases, or change what `[switching]` in esoi.toml asks for")
    via = stage_standings.solution_choice(subject.config, subject.registry, subject.solution, subject.component, subject.current, subject.arms, seen.stale)
    offer = structure_tie.what_to_rate(via[2]) if via is not None else ""
    return Proposal(sid, "held", subject.current, "", offer) if offer else None


def propose(config: Config, registry: Registry, today: Optional[str] = None,
            stale: Callable = stale_reason, explain: bool = False, component: str = "", solution: str = "") -> List[Proposal]:
    """A proposal for each evaluated solution a rival clearly beats, in specification order; only ``solution``, or those measured by ``component``, when given. With ``explain`` also what is ahead and
    held back (status ``held``), with why. Every command that speaks of a promotion asks here, so none announces what another refuses."""
    with intents.one_state(config):   # it only reads, and every solution asks much the same of the specifications and of git
        return proposals_of(config, registry, today, stale, explain, component, solution)


def proposals_of(config: Config, registry: Registry, today: Optional[str], stale: Callable, explain: bool, component: str, solution: str) -> List[Proposal]:
    """``propose``, on the project as it is when it is asked."""
    asked, asked_solution = component, solution
    today = today or datetime.date.today().isoformat()
    history = with_scorers(config, results_log.all_results(config.results_path))
    per_case = results_log.per_case_rows(config)
    chosen = switching_policy.policies(config, registry, per_case)
    out: List[Proposal] = []
    try:
        table = load_table(config.selection_table, config.root) if config.selection_table else {}
    except Exception:
        table = {}
    for solution in registry.solutions + [r for r in registry.specifications if r.get("solution_id") not in registry.retired and noted_by_hand.joined(config, r.get("solution_id", ""))]:   # a solution no program measures follows what people noted
        component, current = arm_selection.selected_arm(config, solution, "", registry)
        if not component or (asked and component != asked) or (asked_solution and solution["solution_id"] != asked_solution):
            continue
        arms = stage_standings.pooled_history(history.get(component, {}), tiers.remembered(lambda row: stale(config, component, row, True), config, component), config)
        subject = Subject(config, registry, solution, component, current, arms, per_case, stale, today, table)
        noted = noted_standing.comparison(config, solution["solution_id"], registry) if component == noted_by_hand.component_of(solution["solution_id"]) else None
        if noted is not None:   # what people noted: the numbers choose only where they can, else a person does
            found = held_by_a_person(config, registry, solution, noted_choice(subject, noted))
            if found.status in ("promote", "propose") and found.winner and (why := not_callable(subject, found.winner)):
                found.status, found.reason, found.decide = "blocked", why, ""
            if found.status != "held" or explain:
                out.append(found)
            continue
        if not (solution.get("selected") or "").strip():   # nothing selected yet: the metric makes the first choice, or names a tie
            out.append(first_choice(subject))
            if out[-1].winner and (why := not_callable(subject, out[-1].winner)):
                out[-1].status, out[-1].reason = "blocked", why
            continue
        policy = chosen.get(component) or switching_policy.Policy()
        choice = pick_winner(subject, policy)
        if choice is not None:
            out.append(held_by_a_person(config, registry, solution, judge_choice(subject, choice)))
            if out[-1].status in ("promote", "propose") and (why := not_callable(subject, choice.winner)):
                out[-1].status, out[-1].reason, out[-1].decide = "blocked", why, ""
        elif explain and (held := held_back(subject, policy)) is not None:
            out.append(held)
    return out


def after_run(config: Config, component: str) -> List[str]:
    """What the metric of ``component`` says once a run is recorded: a near tie that a rating could settle, a promotion to make with its command, or why the one ahead is held back."""
    from esoi.structure.intent_registry import registry as registry_module
    lines = structure_tie.after_run(config, component)
    for p in propose(config, registry_module.load(config), explain=True, component=component):
        if p.status in ("promote", "propose"):
            over = f" to {p.current}, which is in use" if p.current else ""
            lines.append(f"{p.solution_id}: the metric prefers {p.winner}{over}. " + (f"{p.reason}. To switch anyway, a person runs `{p.decide}`" if p.decide else
                                                                                       f"Next: `esoi select --promote {p.solution_id}{' --apply' if p.status == 'propose' else ''}`"))
        elif p.winner and p.current:
            lines.append(f"{p.solution_id}: {p.winner} is ahead of {p.current}, and is not promoted: {p.reason}")
        elif p.failing:
            lines.append(f"{p.solution_id}: {p.reason}")
    return lines


def apply(config: Config, registry: Registry, proposal: Proposal) -> None:
    """Write a proposal's edits to the specifications of the intent folders that hold the rows."""
    solution = next(r for r in registry.solutions + registry.specifications if r["solution_id"] == proposal.solution_id)
    folder = next((f for _, f in intents.folders(config) if any(r.get("solution_id") == proposal.solution_id
                                                                 for r in read_csv(f / "solutions.csv"))),
                  intent_folder(config, solution.get("intent_id") or None))
    edit_row(folder, "solutions.csv", "solution_id", proposal.solution_id, {"selected": proposal.selected, "selected_by": proposal.selected_by})   # who or what chose, when and why, always beside the choice


def call_runs(config: Config, solution_id: str):
    """The choice a new call of the solution makes now, with its code loaded; raises when the call could not run."""
    from esoi.runtime.implementation_selection import declare, selection_cascade
    selection_cascade.forget(config.root)
    found = selection_cascade.choose(solution_id, None, here(config))
    declare.resolve(solution_id, None, here(config))
    return found


def confirm(config: Config, registry: Registry, p: Proposal, say: Callable[[str], None]) -> bool:
    """Check that a call runs the implementation just selected, and say so. When it can't, the selection is put back as it was and nothing is promoted."""
    from esoi.runtime.implementation_selection import selection_cascade
    from esoi.runtime.implementation_selection.selection_registry import key
    if not declared_names(config, p.solution_id):
        return True   # no code declares it, so there is no call to check
    before = next(r for r in registry.solutions + registry.specifications if r["solution_id"] == p.solution_id)
    wanted = key(p.name or p.winner)
    try:
        found = call_runs(config, p.solution_id)
        if found.name == wanted:
            say(f"  Checked: a call of {p.solution_id} now runs {found.name}")
            from esoi.optimization.leaderboard.selected_implementation import RESTART
            say(f"  {RESTART}")
            return True
        if found.layer != "project":
            say(f"  Note: a call still runs {found.name} here, because the {found.layer} layer ({found.source}) comes before the specifications; change it there to run {wanted}")
            return True
        why = f"a call would still run {found.name}"
    except Exception as error:   # the project's own code is loaded here, and any error it raises means a call can't run it
        why = f"a call can't run {wanted} ({type(error).__name__}: {error})"
    apply(config, registry, dataclasses.replace(p, selected=before.get("selected", ""), selected_by=before.get("selected_by", "")))
    selection_cascade.forget(config.root)
    say(f"  Not promoted: {why}, so `selected` is put back to {before.get('selected', '') or '(empty)'}")
    return False


def show_and_apply(config: Config, registry: Registry, p: Proposal, dry_run: bool, apply_proposals: bool, say: Callable[[str], None]) -> int:
    """Print a proposal's edits and apply it when the policy (or ``--apply``) allows; returns 1 when applied, else 0."""
    if p.decide:
        say(f"  Not selected: {p.reason}")
        say(f"  A person decides: `{p.decide}`")
        if "until a person lifts it" in p.reason:
            say(f"  Or end that choice{'' if p.shown else ', so that the results decide again'}: `{lift_command(p.solution_id)}`")
        return 0
    for edit in p.edits:
        say(f"  {edit}")
    if apply_proposals and p.status == "propose" and not dry_run and agent_variable():   # `promotion` leaves this to a person, and an AI agent isn't one
        say(f"  Not applied: `promotion` leaves this to a person, and an AI agent runs this command. A person decides: `{choose_command(p.solution_id, p.name or p.winner)}`")
        return 0
    if (p.status == "promote" or (apply_proposals and p.status == "propose")) and not dry_run:
        apply(config, registry, p)
        if not confirm(config, registry, p, say):
            return 0
        if p.current:   # the failed cases of the one it replaces are answered by replacing it, so `esoi next` doesn't ask to recover from them
            from esoi.runtime.run_a_solution_flow import run_records
            run_records.resolve_failures(p.solution_id, config.root, p.current)
        say(f"  {'Promoted' if p.status == 'promote' else 'Applied'} ({p.reason})")
        from esoi.optimization.leaderboard.selected_implementation import selected_implementation
        if (found := selected_implementation(config, p.solution_id)) and found["measured"]:
            say(f"  Your own code calls the function: change it there to the one of {p.winner}")
        return 1
    say(f"  Proposal only ({'dry run' if dry_run else p.reason})")
    return 0


def nothing_to_promote(config: Config, registry: Registry, solution_id: str) -> str:
    """Why there is no proposal, as it is: nothing chosen, nothing noted or measured, or no rival that is ahead."""
    rows = [r for r in registry.every_solution() if solution_id in ("", r.get("solution_id"))]
    results = with_scorers(config, results_log.all_results(config.results_path))
    ways = [(r.get("implementation_id") or "").split(":", 1)[-1] for r in registry.implementations if r.get("solution_id") == solution_id and not is_archived(r)]
    noted = f"Note how a try went: `esoi attest {solution_id or 'SOLUTION'} {ways[0] if ways else 'WAY'} --result RESULT --reason \"WHAT HAPPENED\"`" + (", or record a run: `esoi run COMPONENT --impl NAME --record`" if config.has_code else "")
    own = {solution_id.replace("-", "_"), noted_by_hand.component_of(solution_id),
           *(c for m in registry.metrics if solution_id in ids(m.get("solution_ids", "")) for c, _ in arm_selection.harness_arms(config, m.get("command", "")))} if solution_id else set(results)
    if not any(results.get(c) for c in own) and not any((r.get("selected") or "").strip() for r in rows):
        return f"Nothing is noted or measured yet{f' for {solution_id}' if solution_id else ''}, and nothing is chosen. {noted}"
    older = [] if not solution_id else [f"{impl}: {why}" for c in sorted(own) for impl, rs in results.get(c, {}).items() if rs and (why := stale_reason(config, c, rs[-1]))]
    aged = f"\nNot every result is of the code as it is now ({'; '.join(older)}). To measure again: `esoi run --stale`" if older else ""
    return ("No rival clearly beats a selected implementation: nothing to promote" if any((r.get("selected") or "").strip() for r in rows) else "Nothing is chosen yet, and no result is clearly ahead: nothing to promote") + aged


def run_cli(config: Config, solution_id: str = "", dry_run: bool = False, apply_proposals: bool = False, say: Callable[[str], None] = print) -> int:
    """Print each proposal; apply those the policy allows, and say why what is ahead is not promoted and what to do. Exit 1 when what is in use fails its gate, or a rival wins and nothing could be applied. A lead that
    may be chance and a choice which hand-noted results leave to a person are answers, not failures (exit 0)."""
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.understanding.review_tracker.interface import tracker
    registry = registry_module.load(config)
    if solution_id and solution_id not in {r.get("solution_id") for r in registry.every_solution()}:
        say(failure(f"{solution_id!r} is not a solution here; the solutions are: {', '.join(r['solution_id'] for r in registry.every_solution()[:12]) or 'none yet'}"))
        return 2
    proposals = [p for p in propose(config, registry, explain=True) if not solution_id or p.solution_id == solution_id]
    if solution_id and screen.styled() and len(proposals) == 1 and proposals[0].shown:      # results noted by hand never select, so all there is to print is what a person decides by
        p, found = proposals[0], noted_standing.comparison(config, solution_id, registry)
        title = noted_for_a_person.titles(registry, solution_id)
        holds = noted_for_a_person.with_names(p.reason, title).rstrip(".") + ". To choose another:" if p.status == "held" or p.current else ""
        for line in noted_for_a_person.to_decide(found, title, p.decide or choose_command(solution_id, "NAME"), holds):
            say(line)
        return 0
    if not proposals:
        say(nothing_to_promote(config, registry, solution_id))
        return 0
    if not solution_id and all(p.shown and p.status == "held" for p in proposals):
        say("Nothing to promote: what is selected is ahead on the results noted by hand, or they can't tell")
        return 0
    applied, failing, left = 0, False, False
    for p in (p for p in proposals if p.status == "held"):
        if p.shown:
            if solution_id:   # asked for by name: show the comparison although nothing changes
                for line in p.shown + [f"  {p.reason}"]:
                    say(line)
            continue
        say(f"{p.solution_id}: {p.winner} is ahead of the selected {p.current}\n  Not promoted: {p.reason}" if p.winner else f"{p.solution_id}: {p.reason}")
        failing |= p.failing
    proposals = [p for p in proposals if p.status != "held"]
    for p in proposals:
        for line in p.shown:
            say(line)
        if p.shown:
            say(f"{p.solution_id}: " + (f"proposed: {p.winner}" + (f" in place of {p.current}" if p.current else "") if p.winner else f"by your own sign, {p.by_sign}. What each showed: {p.showed}" if p.by_sign else f"nothing is proposed. What each showed: {p.showed}"))
        else:
            say(f"{p.solution_id}: {p.how or f'{p.winner} is ahead of the selected {p.current}'}" if p.current else
                f"{p.solution_id}: first selection" + (f" {p.winner}" if p.winner else ""))
        if p.status == "blocked":
            say(f"  Not promoted: {p.reason}")
            left |= not p.unsure
            continue
        done = show_and_apply(config, registry, p, dry_run, apply_proposals, say)
        applied += done
        asked = not dry_run and (p.status == "promote" or apply_proposals)      # it was to be applied, and wasn't
        left |= not done and not (p.shown and p.decide) and (asked or not p.unsure)
        if p.offer:
            say(f"  {p.offer[0].upper()}{p.offer[1:]}")
    if applied:
        loaded = registry_module.load(config)
        tracker.write(config, loaded, say=lambda text: None)
        say("Rebuilt the review tracker; commit the specifications, then `esoi run --stale` so the new selection has a current row")
    return int(left or failing)
