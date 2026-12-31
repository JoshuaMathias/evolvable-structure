"""Say whether the code a recorded row measured changed since its commit, naming the changed file and who owns it."""
from __future__ import annotations

import fnmatch
from typing import Callable, Dict, List, Tuple

from esoi.structure.intent_registry import artifacts
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import attest, code_fingerprint, ownership_index, staleness, what_it_read
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import changed_since
from esoi.structure.intent_registry.config import Config


def code_changed_reason(config: Config, component: str, row: Dict[str, str]) -> str:
    """Why the code a row measured changed since its commit, naming the changed file and who owns it, or an empty string. The
    files that count are the ones the staleness rule says the arm measures (``esoi.optimization.when_metrics_are_run.know_what_a_result_measures.staleness``); under ``repo_wide`` any file
    of the measured folders. A commit that isn't known here is never "unchanged": the fingerprint in the row decides, or the reason says that it can't be compared."""
    sha = attest.covered_base(config, component, row.get("impl", ""), row["git_sha"])   # an attested range is not counted
    stored = attest.covered_fingerprint(config, component, row)
    ignores = rescore_ignores(config, component)
    own = measured(config, component, row.get("impl", "")) if ignores else (lambda path: False)
    if ownership_index.rule_for(config) == "repo_wide":
        read = what_it_read.changed(config, component, row.get("impl", ""), sha, sample=row.get("sample") or "")
        since = changed_since(config, sha)
        if since is None and not read:
            return code_fingerprint.judged_without_history(config, component, row.get("impl", ""), sha, stored)
        changed = [*read, *(p for p in since or [] if p not in read and not ignored(p, ignores, own))]
        return f"the measured code changed since its commit {sha} ({changed[0]}{' and others' if len(changed) > 1 else ''})" if changed else ""
    found = staleness.explain(config, component, row.get("impl", ""), sha, sample=row.get("sample") or "")
    if found is None:
        read = what_it_read.changed(config, component, row.get("impl", ""), sha, sample=row.get("sample") or "")
        return f"a file its cases read changed since its commit {sha} ({read[0]})" if read else code_fingerprint.judged_without_history(config, component, row.get("impl", ""), sha, stored)
    counts = [c for c in found["counts"] if c.endswith(what_it_read.WHY) or not ignored(c.split(", ", 1)[0], ignores, own)]
    if not counts:
        return ""
    rule, note = found["rule"][0], found["rule"][1]
    more = f" and {len(counts) - 1} more" if len(counts) > 1 else ""
    fallback = f"; {rule} rule, {note}" if note else f"; {rule} rule"
    return f"the measured code changed since its commit {sha} ({counts[0]}{more}{fallback})"


RESCORE_COLUMN = "rescore_ignores"
#: On metrics.csv: the file globs (joined by ``;``) whose changes never require rescoring this metric's results, the skill's "metrics may also
#: specify what implementation changes require rescoring and what do not". Every other change counts by the repository's staleness rule.
#: Results are a component's, so a file is ignored only when every metric that runs the component ignores it, and never when it is code being
#: measured (``measured``): the globs are for incidental files such as notes, comments-only prompts or fixtures outside the cases.
KNOWN: Dict[Tuple, List[str]] = {}


def rescore_ignores(config: Config, component: str) -> List[str]:
    """The globs every metric whose command runs ``component`` agrees need no rescoring (none when one of them lists none)."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.ownership_index import signature
    key = (str(config.root), component, signature(config))   # the specification files' state (metrics.csv among them), without walking the tree for it
    if key not in KNOWN:
        from esoi.structure.intent_registry.registry import harness_arms, load_shared
        from esoi.structure.intent_registry.tables import ids
        lists = [set(ids(m.get(RESCORE_COLUMN, ""))) for m in load_shared(config).metrics
                 if component in [c for c, _ in harness_arms(config, m.get("command", ""))]]
        KNOWN[key] = sorted(set.intersection(*lists)) if lists else []
    return KNOWN[key]


def measured(config: Config, component: str, impl: str) -> Callable[[str], bool]:
    """Whether a changed file is code the arm measures: a file any implementation specification of the component's solutions names (an arm often calls
    another implementation's code), or one the ``import_closure`` rule counts for the arm (its own files and what it imports, falling back to
    ownership). No metric may declare that such a change needs no rescoring."""
    from esoi.optimization.leaderboard.archived import owners_of
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import stale_scope
    from esoi.structure.intent_registry.registry import load_shared as load
    scope = stale_scope.scope_for(config, component, impl, "import_closure")
    loaded = load(config)
    owners = owners_of(config, loaded, component)
    named = {(artifacts.code_of(r)).split("::")[0].strip() for r in loaded.implementations if r.get("solution_id") in owners} - {""}
    return lambda path: path.strip() in named or stale_scope.judge(config, scope, path.strip())[0]


def ignored(path: str, globs: List[str], is_measured: Callable[[str], bool] = lambda path: False) -> bool:
    """Whether a changed file is one the metrics say needs no rescoring (never code the arm measures)."""
    path = path.strip()
    return any(fnmatch.fnmatch(path, g) for g in globs) and not is_measured(path)
