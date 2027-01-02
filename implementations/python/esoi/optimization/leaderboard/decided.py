"""Whether somebody already answered that another implementation is ahead of the one in use. ``answer`` is the one place that says so, for the check (S10, S33), ``esoi select --promote``, the leaderboard
and the cascade: a waiver excuses the finding for as long as it is written; a decision with a name and a reason (``esoi override``) excuses it while the results are the ones it was taken on, which
``rested_on`` writes beside it. Nothing excuses an implementation that failed a gate case or is below its stage's minimum."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, FrozenSet, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import ranking, results_log
from esoi.optimization.leaderboard.results_log import Row

ON = "decided on these results: "
NONE_YET = "decided before there was any result"
ONE = re.compile(r"([^\s,]+) ((?:score [\d.]+ \()?\d+/\d+(?: passed\))?)(?: on cases ([^\s,;]+))?")


@dataclass(frozen=True)
class Answer:
    """What somebody wrote about staying with the one in use. ``waiver`` is the ``(rule, path)`` of a waiver; ``changed`` says what is different since a decision, blank while it holds."""
    why: str
    by: str = ""
    on: str = ""
    waiver: Tuple[str, str] = ("", "")
    changed: str = ""

    def words(self, current: str) -> str:
        return f"{self.by} chose {current} on {self.on} (“{self.why}”)"

    def beside(self, solution_id: str, current: str) -> str:
        """The decision as it is said after the finding it answers, or that it no longer does and how to take it again."""
        if self.changed:
            return f"{self.words(current)}, and {self.changed}. To stay with {current} on these results: {keep_command(solution_id, current)}"
        return f"{self.words(current)}. This comes back when the results change"


def keep_command(solution_id: str, current: str) -> str:
    from esoi.optimization.leaderboard.way_in_use import choose_command
    return f"`{choose_command(solution_id, current)}`"


def measured(config, registry, solution_id: str) -> Tuple[bool, Dict[Tuple[str, str], Row]]:
    """Whether a program measures the solution, and the newest result of each implementation, by component and name."""
    from esoi.structure.intent_registry.registry import harness_arms
    from esoi.structure.intent_registry.tables import ids
    components = list(dict.fromkeys(c for m in registry.metrics if solution_id in ids(m.get("solution_ids", "")) for c, _ in harness_arms(config, m.get("command", ""))[:1]))
    held = results_log.held_results(config.results_path)
    return bool(components), {(c, impl): rows[-1] for c in components for impl, rows in held.get(c, {}).items() if rows}


def told(row: Row) -> Tuple[str, str, str]:
    """An implementation, its result and the cases it is on, as a decision names them."""
    passed = f"{row.get('passed') or 0}/{row.get('cases') or 0}"
    scored = str(row.get("balanced") or "").strip()
    return row.get("impl", ""), f"score {ranking.pass_rate(row):.4f} ({passed} passed)" if scored else passed, (row.get("cases_sha") or "").strip()


def rested_on(config, registry, solution_id: str) -> str:
    """What a decision taken now rests on, best first, to be written after its reason; blank where no program measures the solution."""
    by_program, rows = measured(config, registry, solution_id)
    if not by_program:
        return ""
    found = [told(row) for row in sorted(rows.values(), key=lambda r: (-ranking.pass_rate(r), r.get("impl", "")))]
    return ON + ", ".join(f"{impl} {result}" + (f" on cases {cases}" if cases else "") for impl, result, cases in found) if found else NONE_YET


def known_then(said: str) -> Optional[FrozenSet[Tuple[str, str, str]]]:
    """The results that ``selected_by`` says the decision was taken on, None when it says nothing about them (a decision written by an earlier version)."""
    if ON not in said:
        return frozenset() if NONE_YET in said else None
    return frozenset(ONE.findall(said.rpartition(ON)[2].partition(";")[0]))


def changed_since(config, registry, solution: Row, on: str, component: str, *pair: str) -> str:
    """How the results of the two differ from those the decision was taken on, blank when they don't."""
    known, rows = known_then(solution.get("selected_by") or ""), measured(config, registry, solution["solution_id"])[1]
    now = [row for impl in pair if (row := rows.get((component, impl)))]
    new = [row for row in now if (told(row) not in known if known is not None else (row.get("date") or "") > on)]
    return "the results have changed since: " + ", ".join(" ".join(told(row)[:2]) for row in new) if new else ""


ALTHOUGH = "although it "      # what a decision passed over, knowingly


def passes_over(config, registry, solution: Row, implementation: str) -> str:
    """Why the metric doesn't allow the implementation that a person is about to choose (a case that must pass and fails, or a minimum), blank where it does or nothing is measured."""
    from esoi.optimization.leaderboard.selected_implementation import same
    found = (may_not_be_used(config, registry, solution, component, impl) for component, impl in measured(config, registry, solution["solution_id"])[1] if same(impl, implementation))
    return next((why for why in found if why), "")


def not_kept(config, registry, solution_id: str, implementation: str) -> str:
    """What nobody could show later about the code that is chosen, because no commit holds it; blank where one does, or nothing measures it."""
    from esoi.optimization.leaderboard.selected_implementation import same
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import current_sha
    arm = next((one for one in measured(config, registry, solution_id)[1] if same(one[1], implementation)), None)
    sha = current_sha(config, *arm) if arm else ""
    if sha.startswith("unversioned:"):
        return f"No commit holds what {implementation} is today, so nobody can show later what was chosen. To keep it: `git init`, then add and commit the files"
    return f"{implementation} has changes that are not committed, so nobody can show later what was chosen: commit them too" if sha.endswith("-dirty") else ""


def may_not_be_used(config, registry, solution: Row, component: str, current: str) -> str:
    """The gate case or the minimum that the one in use fails, blank when it passes."""
    from esoi.optimization.leaderboard import stage_standings
    from esoi.optimization.promote_the_winner.interface import solution_stages
    row = measured(config, registry, solution["solution_id"])[1].get((component, current))
    return stage_standings.not_adoptable(solution_stages(config, registry, solution), {current: row}).get(current, "") if row else ""


def waived(registry, solution_id: str, winners: Sequence[str], rules: Tuple[str, ...]) -> Optional[Answer]:
    """The waiver that excuses that none of ``winners`` is selected: S33 for the solution, S10 for the implementations that are ahead of the one in use."""
    for w in registry.waivers:
        rule, path = w.get("rule", ""), w.get("path", "")
        named = path.partition(":")[2].split(",") if path.startswith(f"{solution_id}:") else []
        if rule in rules and (rule == "S33" and path == solution_id or rule == "S10" and set(winners) <= set(named)):
            return Answer(" ".join(w.get("reason", "").split()), waiver=(rule, path))
    return None


def answer(config, registry, solution: Row, component: str, current: str, winners: Sequence[str], rules: Tuple[str, ...] = ("S10", "S33")) -> Optional[Answer]:
    """What somebody wrote about none of ``winners``, the best first, replacing ``current``: a waiver of one of ``rules``, else the decision that stands. None when nobody did, or when a decision keeps one that may not be
    used."""
    from esoi.optimization.leaderboard import arm_selection
    from esoi.optimization.leaderboard.selected_implementation import standing_override
    sid = solution["solution_id"]
    if (found := waived(registry, sid, winners, rules)) is not None:
        return found
    held = standing_override(config, sid, arm_selection.chosen_name(solution, registry))
    if held is None or may_not_be_used(config, registry, solution, component, current):
        return None
    return Answer(held["why"], "a person" if held["by"] in ("", "person") else held["by"], held["on"], changed=changed_since(config, registry, solution, held["on"], component, current, *winners))
