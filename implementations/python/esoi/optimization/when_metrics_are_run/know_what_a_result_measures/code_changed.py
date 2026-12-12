"""Say whether the code a recorded row measured changed since its commit, naming the changed file and who owns it."""
from __future__ import annotations

import fnmatch
from typing import Dict, List, Tuple

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import attest, ownership_index, staleness
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import changed_since
from esoi.structure.intent_registry.config import Config


def code_changed_reason(config: Config, component: str, row: Dict[str, str]) -> str:
    """Why the code a row measured changed since its commit, naming the changed file and who owns it, or an empty string. The
    files that count are the ones the staleness rule says the arm measures (``esoi.optimization.when_metrics_are_run.know_what_a_result_measures.staleness``); under ``repo_wide`` any file
    of the measured folders."""
    sha = attest.covered_base(config, component, row.get("impl", ""), row["git_sha"])   # an attested range is not counted
    ignores = rescore_ignores(config, component)
    if ownership_index.rule_for(config) == "repo_wide":
        changed = [p for p in (changed_since(config, sha) or []) if not ignored(p, ignores)]
        return f"the measured code changed since its commit {sha} ({changed[0]}{' and others' if len(changed) > 1 else ''})" if changed else ""
    found = staleness.explain(config, component, row.get("impl", ""), sha)
    counts = [c for c in (found or {}).get("counts", []) if not ignored(c.split(", ", 1)[0], ignores)]
    if not counts:
        return ""
    rule, note = found["rule"][0], found["rule"][1]
    more = f" and {len(counts) - 1} more" if len(counts) > 1 else ""
    fallback = f"; {rule} rule, {note}" if note else f"; {rule} rule"
    return f"the measured code changed since its commit {sha} ({counts[0]}{more}{fallback})"


RESCORE_COLUMN = "rescore_ignores"
#: On metrics.csv: the file globs (joined by ``;``) whose changes never require rescoring this metric's results, the skill's "metrics may also
#: specify what implementation changes require rescoring and what do not". Every other change counts by the repository's staleness rule.
KNOWN: Dict[Tuple[str, str], List[str]] = {}


def rescore_ignores(config: Config, component: str) -> List[str]:
    """The globs every metric whose command runs ``component`` says need no rescoring (read once per process and component)."""
    key = (str(config.root), component)
    if key not in KNOWN:
        from esoi.structure.intent_registry.registry import harness_arms, load
        from esoi.structure.intent_registry.tables import ids
        KNOWN[key] = [g for m in load(config).metrics if component in [c for c, _ in harness_arms(config, m.get("command", ""))]
                      for g in ids(m.get(RESCORE_COLUMN, ""))]
    return KNOWN[key]


def ignored(path: str, globs: List[str]) -> bool:
    """Whether a changed file is one the metric says needs no rescoring."""
    return any(fnmatch.fnmatch(path.strip(), g) for g in globs)
