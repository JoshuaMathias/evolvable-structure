"""Score one program taken through its changes: it passes when every hidden check held at every step; ``aggregate`` reports the share of steps, which decides, and what the changes cost."""
from change_with_and_without_esoi.interface import whole

STEPS = 6


def score_case(fn, case):
    rows = fn(case["kind"], case["args"])["rows"]
    good = whole(rows)
    lost = [f"step {row['step']}: {one['name']}" for row in rows for kind in ("new", "earlier") for one in row["failed"][kind]]
    return dict(ok=good == STEPS, got=f"{good} of {STEPS} steps", good=good, rewritten=sum(row["rewritten"] for row in rows), lines=rows[-1]["lines"], real=case["kind"] == "changed", note="; ".join(lost[:4]) or "every check held")


def aggregate(rows):
    real = [row for row in rows if row.get("real")]
    if not real:
        return {}
    return {"steps_that_held": f"{sum(row['good'] for row in real)}/{STEPS * len(real)}", "rewritten_lines": round(sum(row["rewritten"] for row in real) / len(real), 1), "lines_in_the_end": round(sum(row["lines"] for row in real) / len(real), 1)}
