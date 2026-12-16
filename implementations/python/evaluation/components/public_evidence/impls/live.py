"""Shared by the arms: rows from a case into ``esoi.optimization.when_metrics_are_run.public_evidence.evidence_records.Evidence``, and the output dicts the cases check."""
import datetime

from esoi.optimization.when_metrics_are_run.public_evidence import evidence_records
from esoi.optimization.when_metrics_are_run.public_evidence.grading_table import Params

# The cases state their own source weights, since they check the grading table and not a project's record: a source kind that always
# agreed with the cases weighs 1, one that agreed half the time 0.5, one that agreed a quarter of the time 0.25.
PARAMS = Params(kind={"independent_benchmark": 1.0, "replication": 1.0, "peer_reviewed": 1.0, "own_run": 1.0,
                      "maintainer_reported": 0.5, "community_report": 0.5, "vendor_reported": 0.25})

DEFAULT = dict(value="0.7", dimension="quality", measure="pass_rate", unit="fraction", better="higher", comparator="bench-1",
               source_kind="independent_benchmark", run_by_independent="yes", method_disclosed="yes", n="500",
               benchmark_status="live", date_published="2026-09-01", date_checked="2026-10-30", confounds="", note="")


def read(rows):
    filled = [dict(DEFAULT, source_url=f"https://example.org/{r['evidence_id']}", **{k: str(v) for k, v in r.items()}) for r in rows]
    found, problems = evidence_records.parse_rows(filled)
    assert not problems, problems
    return found


def today(args):
    return datetime.date.fromisoformat(args["today"])


def runner(estimate_fn, rank_fn):
    def run(kind, args):
        rows = read(args["rows"])
        if kind == "grade":
            got = estimate_fn(rows, today(args), PARAMS)
            key = lambda k: f"{k[0]}/{k[1]}"
            return {"grades": {key(k): e.grade for k, e in got.items()}, "flags": {key(k): list(e.flags) for k, e in got.items()},
                    "needs_own_run": {key(k): e.needs_own_run for k, e in got.items()}}
        got = rank_fn(rows, {d: 1 for d in args["dims"]}, PARAMS, today(args))
        return {"order": {d: [p.candidate for p in r.ordered] for d, r in got.dimensions.items()}}
    return run
