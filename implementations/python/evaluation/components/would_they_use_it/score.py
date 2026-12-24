"""Score one perspective: the likelihood its reviewer gives that they would use it and be better off passes at 0.75, the level that means likely. The bar was set before anyone looked."""
from collections import Counter

from would_they_use_it.interface import value

LIKELY = 0.75


def score_case(fn, case):
    out = fn(case["kind"], case["args"])
    if case["kind"] == "whole":
        return dict(ok=not out["broken"], got="one run" if not out["broken"] else "mixed", note="; ".join(out["broken"]) or "ok")
    got = value(out["ratings"])
    return dict(ok=got >= LIKELY, got=f"{got:.3f}", value=got, decision=out["decision"], stops=out["stops"], note=f"{out['decision']}: {out['feedback']}" if out["decision"] else "their usual way")


def aggregate(rows):
    asked = [row for row in rows if "value" in row]
    if not asked:
        return {}
    said = {"likely": sum(row["ok"] for row in asked), "of": len(asked), "average": round(sum(row["value"] for row in asked) / len(asked), 3), "lowest": min(row["value"] for row in asked)}
    decided = Counter(row["decision"] for row in asked if row["decision"])
    return {**said, **{name.replace(" ", "_"): count for name, count in sorted(decided.items())}, **({"with_something_that_stops_them": sum(bool(row["stops"]) for row in asked)} if decided else {})}
