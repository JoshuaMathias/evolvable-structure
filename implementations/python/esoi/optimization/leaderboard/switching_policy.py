"""How one solution is judged: the project and solution switching requirements (alpha, minimum cases, required stage, required significance) and the holdout fraction."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from esoi.optimization.leaderboard import stats
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry, first_arm, read_rows
from esoi.structure.intent_registry.tables import ids
from esoi.optimization.leaderboard.results_log import Row


ALPHA = stats.ALPHA


@dataclass(frozen=True)
class Policy:
    """How one solution is judged. The default: a rival with a higher result on the authoritative metric replaces the selected arm,
    and the verdict says whether that lead is significant (two-sided paired test, ``alpha`` 0.05 spent by look number at the pair (``stats.spending_alpha``), Holm across rivals) or a best guess.
    A project or a solution may opt into a stricter policy: ``require_significance`` (the selected arm stays until a rival is
    significantly better), a lower ``alpha``, a minimum number of shared cases (``min_cases``) and a cascade stage that must have been
    reached (``require_stage``, applied when promoting). ``origin`` says which level (``project`` or ``solution``) set each
    requirement, so a verdict can name it."""
    alpha: float = ALPHA
    min_cases: int = 0
    require_stage: str = ""
    require_significance: bool = False
    origin: Tuple[Tuple[str, str], ...] = ()
    sufficient_tier: str = ""   # the tier (a stage name, a number or "final") an end user states as sufficient for switching to the best implementation
    holdout: float = 0.0   # [selection] holdout: the share of each case set kept out of the choice; claims are computed on it alone
    unread: str = ""   # why nothing is chosen by the metric: the list of its stages has a mistake

    def source(self, key: str) -> str:
        return dict(self.origin).get(key, "configuration")


SETTING_KEYS = ("sufficient_tier",)   # a setting that changes which result decides, not how strictly the decision is judged
STRICTER_KEYS = ("alpha", "min_cases", "require_stage", "require_significance")


def policy_for(config: Config, solution_id: str, component: str = "", per_case: Optional[List[Row]] = None) -> Policy:
    """The solution's policy from ``[switching]`` (the project) and ``[switching.<solution id>]`` (the solution, which overrides the
    project) in the configuration. One that is less strict than ESOI is refused when the configuration is read. ``component`` and ``per_case`` are accepted for older callers and unused."""
    table = getattr(config, "switching", {}) or {}
    project = {k: v for k, v in table.items() if k in STRICTER_KEYS + SETTING_KEYS}
    solution = table.get(solution_id, {}) if isinstance(table.get(solution_id), dict) else {}
    chosen, origin = {}, []
    for level, found in (("project", project), ("solution", solution)):
        for key, value in found.items():
            if key in STRICTER_KEYS + SETTING_KEYS:
                chosen[key] = value
                origin.append((key, level))
    return Policy(alpha=float(chosen.get("alpha", ALPHA)), min_cases=int(chosen.get("min_cases", 0)),
                  require_stage=str(chosen.get("require_stage", "")), sufficient_tier=str(chosen.get("sufficient_tier", "")),
                  require_significance=bool(chosen.get("require_significance", False)), origin=tuple(origin),
                  holdout=holdout_fraction(config), unread=unread_stages(config, solution_id))


def unread_stages(config: Config, solution_id: str) -> str:
    """Why nothing can be chosen by a solution's metric: the first of its metrics that lists stages lists them with a mistake. What the owner asked for there can't be followed, and is not left out."""
    from esoi.optimization.leaderboard.cascade_stages import load_stages
    solution = next((r for r in read_rows(config, "solutions.csv") if r.get("solution_id") == solution_id), {})
    by_id = {m.get("metric_id", ""): m for m in read_rows(config, "metrics.csv")} if solution else {}
    for metric in (by_id[mid] for mid in ids(solution.get("metric_ids", "")) if mid in by_id and not ids(by_id[mid].get("measures_metric_ids", ""))):
        stages, errors = load_stages(config, metric)
        if stages or errors:
            return f"the stages {metric['metric_id']} is measured in can't be read, so nothing is chosen by it: {'; '.join(errors)}" if errors else ""
    return ""


DEFAULT_SWITCHING_TIER = "4"   # the template's "Tier 4 by default" for a metric's `switching_tier` (only relevant once an implementation ran on a higher tier)
TIER_WORDS = re.compile(r"^\s*tier[\s_-]*(\d+|final)\s*$", re.I)


def switching_tier_text(metric) -> str:
    """The sufficient tier a metric's ``switching_tier`` states, as ``sufficient_stage`` reads it: ``Tier 4`` and ``tier-3`` become ``4`` and ``3``; a bare number,
    ``final`` or a stage name stays as written; empty when the metric states none."""
    text = str((metric or {}).get("switching_tier", "") or "").strip()
    found = TIER_WORDS.match(text)
    return found.group(1).lower() if found else text


def sufficient_tier_for(config: Config, solution_ids, metric=None) -> str:
    """The ``sufficient_tier`` stated for a solution (``[switching.<solution id>]``, else the project's ``[switching]``), the first of ``solution_ids`` that has one;
    otherwise the ``switching_tier`` of the ``metric`` given (the template's default for the solution; the configuration always overrides it);
    empty when none states it (the latest tier ever run then decides, as always). A consumer repository states its own in its own ``esoi.toml``."""
    for solution_id in ([solution_ids] if isinstance(solution_ids, str) else solution_ids):
        if found := policy_for(config, solution_id).sufficient_tier:
            return found
    return policy_for(config, "").sufficient_tier or switching_tier_text(metric)


def holdout_fraction(config: Config) -> float:
    """``[selection] holdout``: the share of the cases kept out of the choice (0, the default, keeps no case out: every claim is on the cases the choice used)."""
    return float(config.selection.get("holdout", 0)) if isinstance(getattr(config, "selection", None), dict) else 0.0


def policies(config: Config, registry: Registry, per_case: Optional[List[Row]]) -> Dict[str, Policy]:
    """``{component: Policy}`` for every evaluated solution."""
    out: Dict[str, Policy] = {}
    for row in registry.solutions:
        component, _ = first_arm(config, row.get("metric_command", ""))
        if component:
            out.setdefault(component, policy_for(config, row["solution_id"], component, per_case))
    return out
