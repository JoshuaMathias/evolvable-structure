"""How the recorded result of one implementation is put in the cells of a table: its pass rate with the 95% Wilson interval, its cost for each passing case, its seconds for each case, and what others
measured for it, labelled public and never mixed into our numbers. Nothing here calls a model or the network."""
from __future__ import annotations

import re
import statistics
from typing import Dict, List, Optional

from esoi.optimization.when_metrics_are_run.public_evidence import evidence_grading, evidence_records
from esoi.optimization.leaderboard import stats, held_out_parts, ranking
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry
from esoi.runtime.implementation_selection.variants import base_of

Row = Dict[str, str]


def cell(text: str) -> str:
    return re.sub(r"\s+", " ", str(text)).replace("|", "/").strip()


def cost_label(row: Row) -> str:
    if row.get("not_known"):
        return "not known"
    if ranking.passes(row) <= 0:
        return "no passing case"
    per = ranking.cost_per_passing(row)
    if per is None:
        return "unknown (no price recorded)"
    return f"${per[1]:.4g}" if per[0] == "usd" else f"{per[1]:.3g} model calls (no price)"


def seconds_mean(row: Row) -> str:
    try:
        seconds, cases = float(row.get("seconds") or ""), int(float(row.get("cases") or 0))
    except ValueError:
        return "not recorded"
    return f"{seconds / cases:.3g} (mean)" if cases else "not recorded"


def seconds_label(row: Row, per_case: Optional[List[Row]]) -> str:
    """Median seconds per case when the per-case log holds exactly this run, else the total over the cases, labelled mean."""
    if held_out_parts.case_outcomes(per_case, row) is None:
        return seconds_mean(row)
    times = []
    for r in held_out_parts.run_rows(per_case or [], row):
        try:
            times.append(float(r.get("seconds") or ""))
        except ValueError:
            return seconds_mean(row)
    return f"{statistics.median(times):.3g} (median)" if times else seconds_mean(row)


def rate_label(row: Row) -> str:
    passed, cases = ranking.passes(row), int(float(row.get("cases") or 0))
    if not cases or row.get("not_known"):
        return "not known" if row.get("not_known") else "no cases"
    low, high = stats.wilson_interval(passed, cases)
    return f"{passed / cases:.1%} ({low:.1%} to {high:.1%}), {passed}/{cases}"


def public_label(config: Config, registry: Registry, graded: Dict, solution_id: str, impl: str) -> str:
    keys = evidence_records.implementation_candidates(config, registry, solution_id).get(base_of(impl), "")
    found = evidence_grading.lines_for_implementation(graded, keys) if keys else []
    return "; ".join(f"public, grade {e.grade}: {e.line()}" for e in found) or "none recorded"
