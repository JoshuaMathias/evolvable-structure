"""The standard tiers of cascading conditionals (the skill's principle 10), and a small read API another program gates work on.

Every stage of a metric's ``cascading_conditionals`` has a tier, written (``tier=``) or inferred (``stage_tiers``):

* Tier 1 needs no implementation: the intent owner's rating of its specification (``esoi.optimization.leaderboard.tier_one``).
* Tier 2: free, on the implementation (a unit test, a formal review, a syntax check, a policy). Tier 3: a real case end to end, mocking
  nothing relevant to the solution's purpose (a simulated user counts as real). Tier 4: a diverse set of 30 representative cases, or
  sufficient edge cases for a deterministic solution. Tiers 5 and up: as needed. Final: as objective as possible.
* Inferred, an idea stage is tier 1, a free stage (``real=no``) tier 2, a later free stage on the full set tier 4 (sufficient edge cases of a
  deterministic solution), a stage of fewer than ``REPRESENTATIVE`` sampled cases tier 3, any other stage tier 4; no stage's tier is below the
  one before it, and the last stage is ``final`` once an earlier stage is tier 4. A stage
  that only inherits its foundation's gate takes the tier before it unless it writes one. Written tiers never fall, and ``final`` is last.

A tier is a quality gate. A stage is passed when its result clears an absolute bar, ``gate=all-pass`` or ``min-pass-rate``, and meets every
other condition its gate states: ``competitive`` means no other implementation has a strictly better comparable result at the stage, and
``inherits`` means the foundation's stage passed. A stage that states no absolute bar is never passed, whatever its result, and the reason
says so: a cascade that should gate work writes one. Tier 1 is passed when the rating that counts clears the idea stage's
``min-pass-rate``, or, with none written, when the intent owner chose it explicitly (a rating of 1 in the owner role; the owner is usually
an AI acting for the intent). A person's rating overrides an AI's. Tier 1 is the owner's preference and is overridden only by a higher tier
that passed. A tier is passed when every stage of it passed, in order.

A run stopped by its stage's stop rule (``stops_on_failure``: by default at tier 4 while one implementation is under consideration) is
recorded apart (``results_log.is_stopped``) and is never a stage's result, so its stage is not passed.

The read API takes a solution id and an implementation (its arm name, or ``solution:arm`` as the specifications write it). The implementation must
be one of that solution's recorded implementations, and not archived (``records.is_archived``); otherwise nothing is allowed.
``passed_tier`` (the highest tier passed in order), ``tier_allowed`` (whether running tier N is allowed: every tier before it passed) and
``tier_status`` (both, for every implementation, with the reasons). Rescoring follows the metric run policy: a result whose implementation or
cases changed is stale and counts as not run, and it is rerun only when what it teaches is worth its cost."""
from __future__ import annotations

import datetime
import re
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from esoi.terminal_text import amount
from esoi.optimization.leaderboard import gate_cases, results_log
from esoi.optimization.leaderboard.cascade_stages import FINAL_TIER, Stage, load_stages

FINAL = 99                     # the number the final tier sorts as; written tiers are 1 to 98 below it
REPRESENTATIVE = 30            # the skill's tier 4: "a diverse set of 30 representative cases"
# What each tier's stage answers. Tiers 2 to 4 answer by measured results against the stage's bar, never by a number someone writes; a judged
# stage answers each question with a level of a defined scale and a reason (rating_scale), as tier 1 does.
TIER_QUESTIONS = {
    1: "How likely would the implementation achieve the purpose of this metric through implementing the solution?",
    2: "How likely is it that the implementation correctly implements its specification?",
    3: "How likely is it that the implementation works as intended?",
    4: "How likely does the implementation correctly handle a diverse set of cases?",
}


#: The measuring solution that holds each tier's defaults and guidance, with the question it asks in plain words (its application question). Every tier from 6 up to the final one shares one.
TIER_SOLUTIONS = {
    1: ("measure-idea-quality", "Is it worth trying?"),
    2: ("measure-artifact-quality", "Is the implementation itself high quality?"),
    3: ("measure-primary-use", "Does it work for its primary use case?"),
    4: ("measure-diverse-perspectives", "Does it hold for people and situations that differ?"),
    5: ("measure-comprehensive-perspectives", "Is any kind of use or any point of view left out?"),
    6: ("measure-scaled-robustness", "Does it keep holding at a larger scale?"),
    FINAL: ("measure-reality", "What happens when people really rely on it?"),
}


#: What passing each tier shows, for somebody who has never heard of tiers.
IN_PLAIN_WORDS = {1: "it looks better", 2: "it was checked and does what it says, without being used", 3: "it worked once in real use", 4: "it held up in many different cases",
                  5: "it held up across the whole range of cases"}


def in_plain_words(tier) -> str:
    """What is shown once a tier is passed, in plain words; the value itself when it is no tier."""
    try:
        return IN_PLAIN_WORDS.get(min(number(tier), 5), str(tier))
    except ValueError:
        return str(tier)


def label(tier: Optional[int]) -> str:
    """``"Final"`` for the final tier, else the number (blank for no tier). The written cell value stays lowercase
    (``tier=final``, ``FINAL_TIER``); this is the display form."""
    return "" if tier is None else "Final" if tier == FINAL else str(tier)


def number(tier) -> int:
    """A tier given as a number, a digit string or ``"final"``, as the number it sorts by."""
    return FINAL if str(tier).strip().lower() == FINAL_TIER else int(tier)


def question(tier: Optional[int]) -> str:
    """The question the skill says a tier answers (blank for tiers 5 and up and the final tier, which it leaves to the metric)."""
    return TIER_QUESTIONS.get(tier or 0, "")


def solution_of(tier: Optional[int]) -> Tuple[str, str]:
    """The measuring solution of a tier and the question it asks in plain words (two blanks for no tier)."""
    return ("", "") if not tier else TIER_SOLUTIONS[tier if tier == FINAL else min(tier, 6)]


def base_tier(stage: Stage) -> int:
    """The tier a stage's kind suggests when none is written."""
    if stage.idea:
        return 1
    if stage.real is False:
        return 2
    found = re.fullmatch(r"sample:(\d+)", stage.sample or "")
    return 3 if found and int(found.group(1)) < REPRESENTATIVE else 4


def stage_tiers(stages: Sequence[Stage]) -> List[Optional[int]]:
    """The tier of each stage, written or inferred (see the module docstring). Public evidence has no tier."""
    found: List[Optional[int]] = []
    previous = 0
    for stage in stages:
        if stage.tier:
            tier = number(stage.tier)
        elif stage.public:
            found.append(None)
            continue
        elif stage.unrun and not stage.idea:   # a stage that only inherits the foundation's gate
            tier = max(previous, 1)
        elif stage.real is False and stage.sample in ("", "full") and previous >= 2:   # a later free full set: edge-case coverage of a deterministic solution
            tier = max(4, previous)
        else:
            tier = max(base_tier(stage), previous)
        found.append(tier)
        previous = tier
    last = max((i for i, t in enumerate(found) if t is not None), default=None)
    if last is not None and not stages[last].tier and found[last] == 4 and 4 in found[:last]:
        found[last] = FINAL
    return found


def stops_on_failure(stage: Stage, tier: Optional[int], considered: int = 1):
    """After how many failing cases a recorded run of this stage stops (``False`` when it runs every case), ``considered`` being how many
    implementations of the solution are under consideration (recorded and not archived)."""
    stop = stage.stop or ("failure-if-one" if tier == 4 else "never")
    if stop.startswith("failures:"):
        return int(stop.split(":", 1)[1])
    return 1 if stop == "failure" or (stop == "failure-if-one" and considered <= 1) else False


def has_bar(stage: Stage) -> bool:
    """Whether a stage states an absolute bar a result must clear (``all-pass`` or ``min-pass-rate``)."""
    return stage.gate == "all-pass" or stage.min_pass_rate is not None


@dataclass
class TierStatus:
    """Where one implementation stands on a solution's tiers."""
    impl: str
    metric_id: str = ""
    passed: Optional[int] = None            # the highest tier every stage of which passed, in order, or None
    next_tier: Optional[int] = None         # the first tier not passed, or None when every tier passed
    why: str = ""                           # why the next tier is not passed
    stages: List[Tuple[str, Optional[int], str]] = field(default_factory=list)   # (stage, tier, "passed" or why not)
    reached: int = 0                        # the index of the first stage not passed (the number of stages when all passed)
    left_out: List[str] = field(default_factory=list)   # each case taken out of the metric and whose judgement took it out (case_corrections)

    @property
    def passed_label(self) -> str:
        return label(self.passed)


@dataclass
class Cascade:
    """One solution's cascade and everything a walk through it reads."""
    config: object
    loaded: object
    solution_id: str
    metric: Dict[str, str]
    stages: List[Stage]
    tiers: List[Optional[int]]
    component: str
    standing: Dict
    stopped: Dict[str, List[Dict[str, str]]]
    inherited: Optional[Callable] = None


def bar_passed(c: Cascade, arm: str, index: int) -> Tuple[bool, str]:
    """Whether the arm's counting result at a run stage clears the stage's bar and its other conditions."""
    from esoi.optimization.leaderboard import case_identity, ranking, stage_standings
    stage = c.stages[index]
    mine = c.standing.get(arm)
    row = mine.rows.get(index) if mine else None
    if row is None:
        if any(stage_standings.matches(stage, r) for r in c.stopped.get(arm, [])):
            return False, "its run stopped at the first failing case (the stage's stop rule)"
        return False, f"expired: {mine.expired[index][1]}" if mine and index in mine.expired else "not run"
    if failed := gate_cases.why_failed(row):   # a gate case fails the stage whatever its bar and its pass rate
        return False, failed
    if not has_bar(stage):
        return False, "the stage states no absolute bar (gate=all-pass or min-pass-rate), so no result passes it"
    rate = ranking.accuracy(row)
    if stage.gate == "all-pass" and rate < 1:
        return False, results_log.if_counted(row, "not every case passed")
    if stage.min_pass_rate is not None and rate < stage.min_pass_rate:
        return False, results_log.if_counted(row, f"its pass rate {rate:.2f} is below the stage's minimum of {stage.min_pass_rate:g}")
    if stage.gate == "competitive":
        rivals = [s.rows[index] for name, s in c.standing.items() if name != arm and index in s.rows
                  and case_identity.comparable(s.rows[index], row)]
        better = [r for r in rivals if ranking.higher(r, row)]
        if better:
            return False, f"{better[0]['impl']} has a better result at this stage"
    return True, ""


def stage_passed(c: Cascade, arm: str, index: int) -> Tuple[bool, str]:
    """Whether one stage other than the idea stage is passed for the arm, and if not, why."""
    stage = c.stages[index]
    if stage.inherited:
        if c.inherited is None:
            return False, "its foundation's gate cannot be read"
        met, why = c.inherited(stage)
        if not met:
            return False, f"the foundation's {stage.inherits} stage has not passed ({why})"
        if stage.unrun:
            return True, ""
    return bar_passed(c, arm, index)


def tier_one_passed(c: Cascade, arm: str, index: int) -> Tuple[bool, str]:
    """Tier 1: the judgement that counts (a person's over an AI's, the newest within each) is the owner's explicit choice, or a rating that passes
    (no n/a, none below the floor, on balance at least the pass level); else a higher tier that passed overrides it. Where a person is required (``by=human`` on the stage, or ``[tier_one] owner =
    "human"``), only a person's decision in the owner role counts, and no result stands in for it."""
    from esoi.optimization.leaderboard import provenance, rating_scale, tier_one
    stage = c.stages[index]
    person = stage.by == "human" or provenance.person_required(c.config)   # the gate needs a person's decision, not an AI's
    if stage.by == "human":
        provenance.checked(c.config, "by=human on a tier 1 stage")
    metric_id = c.metric.get("metric_id", "")
    found, why = tier_one.judgement(c.config, metric_id, arm, c.loaded, person)
    if found is not None and found.get("decision") == tier_one.CHOOSE:
        dissent = tier_one.blind_dissent(c.config, metric_id, arm, c.loaded, found)
        if not dissent:
            return True, f"the owner chose it ({provenance.judge_of(found)}: {found.get('note', '')})"
        found, why = None, f"held: {dissent[1]}"   # as on the rating path, only a higher tier that passed overrides a held tier 1
    if found is not None:
        if person and not provenance.decides(c.config, found, person)[0]:
            why = "a person's decision in the owner role is required, and the rating that counts is not one"
        else:
            met, why = rating_scale.passes(tier_one.scale_of(c.config, c.metric), tier_one.answers_of(c.config, c.metric, found))
            dissent = tier_one.blind_dissent(c.config, metric_id, arm, c.loaded) if met else None
            if dissent:
                met, why = False, f"held: {dissent[1]}"
            if met:
                return True, ""
    if person:   # a required person's decision is not stood in for by results
        return False, why
    higher = next((i for i in range(index + 1, len(c.stages)) if c.tiers[i] and c.tiers[i] > 1 and not c.stages[i].unrun
                   and stage_passed(c, arm, i)[0]), None)
    if higher is not None:
        return True, f"overridden by {c.stages[higher].name} (tier {label(c.tiers[higher])}), which passed"
    return False, why


def validity(config, solution_id: str, today: Optional[datetime.date] = None) -> Tuple[Optional[float], int]:
    """``(Spearman's rho, implementations compared)`` between each implementation's tier 1 score and the highest tier above tier 1 it went on to
    pass, over the implementations that ran above tier 1 (one the gate kept back would be scored by the gate itself): whether tier 1 predicted
    what the built implementations showed (predictive validity). ``None`` below three such implementations, or with no variation: then tier 1's
    validity is untested for this solution, and under a gate that runs only what tier 1 passed it stays restricted to those."""
    from esoi.optimization.leaderboard import tier_one
    c, _ = load_cascade(config, solution_id, today)
    if c is None:
        return None, 0
    metric_id = c.metric.get("metric_id", "")
    scores: List[float] = []
    reached: List[float] = []
    for arm in sorted({(r.get("implementation_id") or "").rsplit(":", 1)[-1].strip() for r in c.loaded.implementations
                       if r.get("solution_id") == solution_id}):
        rating, _ = tier_one.counted(config, metric_id, arm, c.loaded)
        mine = c.standing.get(arm)
        ran_above = mine is not None and any(c.tiers[i] and c.tiers[i] > 1 for i in list(mine.rows) + list(mine.expired))
        if rating is None or resolve(c.loaded, solution_id, arm)[1] or not ran_above:
            continue   # an implementation the tier 1 gate kept from running says nothing about whether tier 1 predicted its results
        status = status_of(c, arm)
        above = [t for name, t, how in status.stages if t and t > 1 and how.startswith("passed")]
        scores.append(float(rating.get("score") or 0))
        reached.append(float(max(above, default=1)))
    from esoi.optimization.leaderboard.rating_scale import spearman
    return spearman(scores, reached), len(scores)


def walk(c: Cascade, arm: str) -> TierStatus:
    """Follow one implementation through the stages in order, stopping at the first stage not passed."""
    status = TierStatus(arm, c.metric.get("metric_id", ""))
    passed: List[int] = []
    for index, (stage, tier) in enumerate(zip(c.stages, c.tiers)):
        if tier is None:
            continue
        met, why = tier_one_passed(c, arm, index) if stage.idea else stage_passed(c, arm, index)
        status.stages.append((stage.name, tier, ("passed" + (f", {why}" if why else "")) if met else why))
        if not met:
            status.next_tier, status.why, status.reached = tier, f"{stage.name} (tier {label(tier)}): {why}", index
            status.passed = max((t for t in passed if t < tier), default=None)
            return status
        passed.append(tier)
    status.passed, status.reached = max(passed, default=None), len(c.stages)
    return status


def solution_cascade(config, loaded, solution_id: str) -> Tuple[Optional[Dict[str, str]], List[Stage], str]:
    """``(metric, stages, why none)``: the solution's authoritative metric when it names one (refused when that has no readable cascade), else its
    first linked metric with a readable cascade, a metric's metric left out."""
    from esoi.structure.intent_registry.tables import ids
    solution = next((s for s in loaded.solutions + loaded.specifications if s.get("solution_id") == solution_id), None)
    if solution is None:
        return None, [], f"no solution {solution_id!r} in the specifications"
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    authoritative = (solution.get("authoritative_metric_id") or "").strip()
    if authoritative:   # the solution names the metric that decides: it alone gates, or nothing does
        stages, errors = load_stages(config, by_id.get(authoritative, {}))
        if authoritative in by_id and stages and not errors:
            return by_id[authoritative], stages, ""
        return None, [], f"{solution_id}'s authoritative metric {authoritative} has no readable cascading conditionals"
    linked = ids(solution.get("metric_ids", "")) + [m["metric_id"] for m in loaded.metrics if solution_id in ids(m.get("solution_ids", ""))]
    for metric_id in dict.fromkeys(linked):
        if ids(by_id.get(metric_id, {}).get("measures_metric_ids", "")):
            continue   # a metric's metric evaluates metrics, not the solution's implementations
        stages, errors = load_stages(config, by_id.get(metric_id, {}))
        if stages and not errors:
            return by_id[metric_id], stages, ""
    return None, [], f"{solution_id} has no metric with readable cascading conditionals"


def resolve(loaded, solution_id: str, impl: str) -> Tuple[str, str]:
    """``(arm, why refused)``: the arm ``impl`` names if it is a recorded, unarchived implementation of the solution (a variant ``base@k=v``
    counts as its base's), else a reason. A ``solution:`` prefix must name this solution."""
    from esoi.runtime.implementation_selection import variants
    from esoi.structure.intent_registry.specs import is_archived
    prefix, _, arm = (impl or "").strip().rpartition(":")
    if prefix and prefix != solution_id:
        return "", f"{impl} is not an implementation of {solution_id} (its prefix names {prefix})"
    records = {(r.get("implementation_id") or "").rsplit(":", 1)[-1].strip(): r for r in loaded.implementations if r.get("solution_id") == solution_id}
    found = records.get(arm) or records.get(variants.base_of(arm))
    if not arm or found is None:
        return "", f"{arm or impl!r} is not a recorded implementation of {solution_id}"
    if is_archived(found):
        return "", f"{arm} is archived, so no metric runs are expected of it"
    return arm, ""


STALE_KEYS = ("impl", "git_sha", "cases_sha", "sample", "builds_on", "code_shas", "code_fingerprint")   # what a row's staleness depends on (stale_reasons.stale_reason)


KNOWN_STALE: Dict[Tuple, str] = {}   # (project root, the tree's state, component, row key) -> why the row is stale, for this process


def tree_state(config) -> str:
    """The repository's state as staleness sees it: HEAD, the full content of every change against it, every untracked file's content, and the
    results log. Any edit, a second edit to a file already changed included, changes it. A project whose staleness also reads other
    repositories (``code_paths`` outside it) or foundations (``builds_on``) gets no state, so nothing is remembered beyond one decision.
    Untracked files and the logs count by size and modification time, which every write changes, so reading them stays cheap."""
    import hashlib
    import subprocess
    from pathlib import Path
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import is_external
    if getattr(config, "builds_on", None) or any(is_external(config, str(p)) for p in (getattr(config, "code_paths", None) or [])):
        return ""
    try:
        run = lambda *args: subprocess.run(["git", *args], cwd=config.root, capture_output=True, timeout=60).stdout
        digest = hashlib.sha256(run("rev-parse", "HEAD") + run("diff", "HEAD", "--binary"))
        for name in sorted(run("ls-files", "--others", "--exclude-standard", "-z").split(b"\0")):
            if name:
                path = Path(config.root) / name.decode()
                info = path.stat() if path.is_file() else None
                digest.update(name + (f":{info.st_mtime_ns}:{info.st_size}".encode() if info else b""))
        for logged in (Path(config.results_path), Path(config.root) / config.per_case):
            if logged.exists():
                info = logged.stat()
                digest.update(f"{logged}:{info.st_mtime_ns}:{info.st_size}".encode())
    except (OSError, subprocess.SubprocessError):
        return ""
    return digest.hexdigest()


def remembered(stale: Callable[[Dict[str, str]], str], config=None, component: str = "") -> Callable[[Dict[str, str]], str]:
    """``stale`` asked once per distinct arm, commit, case set and sample, and remembered for the process while the repository's state is the
    same (``tree_state``): each answer walks the specifications and git, and a gate asks many times while nothing changes. Without a readable state
    nothing is remembered beyond this call."""
    state = tree_state(config) if config is not None else ""
    local: Dict[Tuple, str] = {}

    def ask(row: Dict[str, str]) -> str:
        key = tuple((row.get(k) or "") for k in STALE_KEYS)
        if state and any(k[:2] != (str(config.root), state) for k in list(KNOWN_STALE)[:1]):
            KNOWN_STALE.clear()   # the repository moved on: only answers for its current state are kept
        store, full = (KNOWN_STALE, (str(config.root), state, component) + key) if state else (local, key)
        if full not in store:
            store[full] = stale(row)
        return store[full]
    return ask


def load_cascade(config, solution_id: str, today: Optional[datetime.date], loaded=None) -> Tuple[Optional[Cascade], str]:
    """The solution's cascade with its results read, or a reason there is none."""
    from esoi.optimization.leaderboard import cascade_report, inherited_gate, stage_standings
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    metric, stages, why = solution_cascade(config, loaded, solution_id)
    if metric is None:
        return None, why
    return cascade_of(config, loaded, solution_id, metric, stages, today), ""


def cascade_of(config, loaded, solution_id: str, metric: Dict[str, str], stages: List[Stage], today: Optional[datetime.date] = None,
               component: str = "") -> Cascade:
    """The cascade of a given metric of a solution with its results read (``load_cascade`` for the metric that decides; a milestone may name another).
    ``component`` names which of the metric command's components is read (default: the first)."""
    from esoi.optimization.leaderboard import cascade_report, inherited_gate, stage_standings
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    component = component or cascade_report.metric_arm(config, loaded, metric, [solution_id])[0]
    history = results_log.all_results(config.results_path).get(component, {}) if component else {}
    stopped = results_log.all_results(config.results_path, stopped=True).get(component, {}) if component else {}
    standing = stage_standings.standings(stages, history, today, remembered(lambda row: stale_reason(config, component, row, True), config, component),
                                         config.evaluation)
    return Cascade(config, loaded, solution_id, metric, stages, stage_tiers(stages), component, standing, stopped)


def status_of(c: Cascade, arm: str) -> TierStatus:
    status = walked(c, arm)
    if c.component:
        from esoi.optimization.measurement_harness import case_corrections
        from esoi.optimization.leaderboard.provenance import stage_requires_person
        rows = case_corrections.read(c.config.evaluation / c.component)
        status.left_out = case_corrections.left_out(rows, c.config, stage_requires_person(c.config, c.component)) if rows else []
    return status


def walked(c: Cascade, arm: str) -> TierStatus:
    if c.inherited is None and any(s.inherited for s in c.stages):
        from esoi.optimization.leaderboard import inherited_gate
        c.inherited = inherited_gate.inherited_gate(c.config, c.component, arm)
        try:
            return walk(c, arm)
        finally:
            c.inherited = None
    return walk(c, arm)


def tier_status(config, solution_id: str, impl: str = "", today: Optional[datetime.date] = None, loaded=None) -> Dict[str, TierStatus]:
    """``{arm: TierStatus}`` for ``impl``, or for every recorded, unarchived implementation of the solution. Empty when the solution has no
    cascade or ``impl`` is refused (``tier_allowed`` gives the reason)."""
    c, why = load_cascade(config, solution_id, today, loaded)
    if c is None:
        return {}
    if impl:
        arm, refused = resolve(c.loaded, solution_id, impl)
        return {} if refused else {arm: status_of(c, arm)}
    arms = sorted({(r.get("implementation_id") or "").rsplit(":", 1)[-1].strip() for r in c.loaded.implementations if r.get("solution_id") == solution_id})
    return {arm: status_of(c, arm) for arm in arms if arm and not resolve(c.loaded, solution_id, arm)[1]}


def passed_tier(config, solution_id: str, impl: str, today: Optional[datetime.date] = None) -> Optional[int]:
    """The highest tier the implementation passed on the solution's cascade, in order (``FINAL`` for the final tier), or ``None`` (also for an
    implementation that is not a recorded, unarchived one of the solution, and for a configuration the tiers cannot be read under)."""
    try:
        provenance_ready(config)
        found = tier_status(config, solution_id, impl, today)
    except ValueError:
        return None
    return next(iter(found.values())).passed if found else None


def tier_allowed(config, solution_id: str, tier, impl: str, today: Optional[datetime.date] = None) -> Tuple[bool, str]:
    """See ``tier_decision``; a configuration the tiers cannot be read under (``[tier_one]`` asking for a person with no verifier) is refused."""
    try:
        provenance_ready(config)
        return tier_decision(config, solution_id, tier, impl, today)
    except ValueError as exc:
        return False, str(exc)


def tier_decision(config, solution_id: str, tier, impl: str, today: Optional[datetime.date] = None) -> Tuple[bool, str]:
    """``(allowed, why)``: whether running tier ``tier`` (a number or ``"final"``) for the implementation is allowed: it is a recorded,
    unarchived implementation of the solution, the cascade has that tier, and every stage before the tier's first stage passed. Anything else
    is refused. When several stages share the tier, gate each later one with ``stage_allowed``."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = registry_module.load(config)
    c, why = load_cascade(config, solution_id, today, loaded)
    if c is None:
        return False, why
    arm, refused = resolve(loaded, solution_id, impl)
    if refused:
        return False, refused
    try:
        wanted = number(tier)
    except ValueError:
        return False, f"{tier!r} is not a tier (a whole number or final)"
    if wanted not in c.tiers:
        return False, f"{c.metric['metric_id']} has no stage of tier {label(wanted)} (its tiers: {', '.join(label(t) for t in c.tiers if t is not None)})"
    return allowed_at(c, arm, c.tiers.index(wanted), f"tier {label(wanted)}")


def allowed_at(c: Cascade, arm: str, index: int, what: str) -> Tuple[bool, str]:
    """Whether every stage before ``index`` passed for the arm, in order."""
    if not any(t is not None for t in c.tiers[:index]):
        return True, f"{what} is the first stage"
    status = status_of(c, arm)
    if status.reached >= index:
        return True, f"every stage before {what} passed"
    return False, f"{what} waits until every stage before it passes; stopped at {status.why}"


def stage_allowed(config, solution_id: str, stage_name: str, impl: str, today: Optional[datetime.date] = None) -> Tuple[bool, str]:
    """See ``stage_decision``; a configuration the tiers cannot be read under is refused with the reason."""
    try:
        provenance_ready(config)
        return stage_decision(config, solution_id, stage_name, impl, today)
    except ValueError as exc:
        return False, str(exc)


def provenance_ready(config) -> None:
    """Load the configured verifier and owner rule before any decision, so a misconfiguration is refused whatever the ratings are."""
    from esoi.optimization.leaderboard import provenance
    provenance.verifier(config)
    provenance.person_required(config)


def stage_decision(config, solution_id: str, stage_name: str, impl: str, today: Optional[datetime.date] = None) -> Tuple[bool, str]:
    """``(allowed, why)``: whether running the named stage for the implementation is allowed: every stage before it passed, so stages that share a
    tier (one case, then ten) gate each other in order. The same refusals as ``tier_allowed``."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = registry_module.load(config)
    c, why = load_cascade(config, solution_id, today, loaded)
    if c is None:
        return False, why
    arm, refused = resolve(loaded, solution_id, impl)
    if refused:
        return False, refused
    names = [s.name for s in c.stages]
    if stage_name not in names:
        return False, f"{c.metric['metric_id']} has no stage {stage_name!r} (its stages: {', '.join(names)})"
    return allowed_at(c, arm, names.index(stage_name), f"stage {stage_name}")


def component_stages(config, component: str, loaded) -> Tuple[Optional[Dict[str, str]], List[Stage]]:
    """``(metric, stages)`` of the first metric whose command runs the component and whose cascade can be read, or ``(None, [])``."""
    from esoi.structure.intent_registry import registry as registry_module
    for metric in loaded.metrics:
        if component in [c for c, _ in registry_module.harness_arms(config, metric.get("command", ""))]:
            stages, errors = load_stages(config, metric)
            if stages and not errors:
                return metric, stages
    return None, []


def tiers_to_run(config, component: str, live: bool, loaded=None) -> List[Tuple[str, str]]:
    """``[(what the tier is called, its sample label)]`` in order: the tiers of the component's metric that an arm carries out by running cases
    (``live``: it may call a model, so a stage that allows none is not its). A sample label is blank for every case."""
    from esoi.structure.intent_registry import registry as registry_module
    metric, stages = component_stages(config, component, loaded or registry_module.load(config))
    found: List[Tuple[str, str]] = []
    for stage, tier in zip(stages, stage_tiers(stages)):
        if stage.unrun or stage.sample == "sample" or (live and stage.real is False):
            continue
        found.append((f"tier {label(tier)} ({stage.name})", "" if stage.sample == "full" else stage.sample))
    return found


def run_stop_rule(config, component: str, impl: str, sample: str, loaded=None) -> Tuple[bool, str]:
    """``(stops, why)``: whether a recorded run of ``impl`` on ``component`` with this sample stops at its first failing case, by the stop rule of
    the stage it is a run of (the first stage ``stage_standings.matches`` gives it, the arm's model use known from ``paid_gating.declared_live``),
    on the first metric whose command runs the component. Implementations under consideration are counted for the metric's
    solution as ``solution_cascade`` finds it. A run that does not stop has a ``why`` only where the metric says so itself: ``stop=never``, or
    the final tier."""
    from esoi.optimization.leaderboard import stage_standings
    from esoi.optimization.leaderboard.archived import considered
    from esoi.optimization.when_metrics_are_run.paid_gating import declared_live
    from esoi.structure.intent_registry import registry as registry_module
    loaded = loaded or registry_module.load(config)
    metric, stages = component_stages(config, component, loaded)
    if metric is None:
        return False, ""
    probe = dict(sample=sample, model_calls="1" if declared_live(config, component, impl, None) else "0", model="")
    index = stage_standings.stage_index(stages, probe)
    if index is None:
        return False, ""
    tier = stage_tiers(stages)[index]
    owner = next((s["solution_id"] for s in loaded.solutions + loaded.specifications
                  if solution_cascade(config, loaded, s["solution_id"])[0] is metric), "")
    count = considered(config, owner, loaded) if owner else 1
    rule = f"the stop rule of {metric['metric_id']}'s {stages[index].name} stage (tier {label(tier)}, {amount(count, 'implementation')} under consideration)"
    after = stops_on_failure(stages[index], tier, count)
    return after, rule if after or stages[index].stop == "never" or tier == FINAL else ""
