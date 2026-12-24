"""Score one program run with and without ESOI against its declarative ``expect`` (see ``esoi.optimization.measurement_harness.scripted_check.expect``); ``aggregate`` reports pass counts per
kind and, for each case, what ESOI adds to one call and how many times as long the program takes, so a recorded result says how much and not only whether it was little enough."""
from esoi.optimization.measurement_harness.scripted_check import expect


def score_case(fn, case):
    found = {}

    def measured(kind, args):
        found.update(fn(kind, args))
        return found
    return {**expect.score_kind_case(measured, case), "id": case["id"], "found": found}


def aggregate(rows):
    times = {row["id"]: f"+{row['found']['added_microseconds']:.1f}us x{row['found']['times_as_long']:.2f}" for row in rows if row["found"]}
    return {"passed": expect.aggregate_by_kind(rows), **times}
