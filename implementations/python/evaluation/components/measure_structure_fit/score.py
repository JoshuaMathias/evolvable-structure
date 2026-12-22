"""Score one case: the verdict is right, a question named in ``fails`` finds the fault (below the floor or n/a), and one named in ``holds`` does not. An arm that asks no separate questions is scored on its verdict."""
from esoi.optimization.measurement_harness.scripted_check import expect

FLOOR = 0.75


def score_case(fn, case):
    try:
        out = fn(case["kind"], case["args"])
    except Exception as error:
        if type(error).__name__ == "BudgetExceeded":
            raise
        return dict(ok=False, got=case["kind"], note=f"raised {type(error).__name__}: {error}")
    wrong = [] if out["passes"] == case["expect"]["passes"] else [f"passes is {out['passes']}"]
    for expected, areas in ((False, case["expect"].get("fails", [])), (True, case["expect"].get("holds", []))):
        wrong += [f"{area} is {out[area]}" for area in areas if out.get(area) is not None and (out[area] != "n/a" and out[area] >= FLOOR) != expected]
    return dict(ok=not wrong, got=case["kind"], note="; ".join(wrong) or "ok")


def aggregate(rows):
    return expect.aggregate_by_kind(rows)
