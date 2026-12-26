"""The interface of KnowWhatAResultMeasures: the modules other units use to ask whether a recorded result still describes the code, and which foundations it builds on.

The solution itself (``know-what-a-result-measures``, with its three staleness rules as arms) is declared in ``staleness``. Importing this module runs nothing."""
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import builds_on, code_provenance, stale_reasons
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.builds_on import Foundation, declared, declared_arms, identity as builds_on_identity, load_config, problems
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.stale_reasons import defect_reason, stale_reason
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_provenance import code_shas, current_sha, external_code_paths
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.git_changes import FULL_HISTORY, NOT_COMPARABLE
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.ownership_index import RULES
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.code_fingerprint import recorded_fingerprint
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.staleness import count_stale, explain_cli
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.scorer_fingerprint import SCORER_CHANGED, other_scorer, scorer_at, scorer_now
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.shared_code import files_named, measure_again, shared_changes, shared_note
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.versions import VersionCheck
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.attest import NoteWords, note, run_cli as attest_run_cli

__all__ = ["FULL_HISTORY", "Foundation", "NOT_COMPARABLE", "recorded_fingerprint", "SCORER_CHANGED", "files_named", "measure_again", "shared_changes", "shared_note", "other_scorer", "scorer_at", "scorer_now", "NoteWords", "VersionCheck", "defect_reason", "RULES", "attest_run_cli", "builds_on", "builds_on_identity", "code_provenance", "code_shas", "count_stale", "current_sha", "declared", "declared_arms", "explain_cli", "external_code_paths", "load_config", "note", "problems", "stale_reason", "stale_reasons"]
