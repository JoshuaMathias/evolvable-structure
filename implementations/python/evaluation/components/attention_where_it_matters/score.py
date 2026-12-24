"""Score one perspective: the likelihood its judge gives that the help does what it is for passes at 0.75, the level that means likely. The bar was set before anyone judged."""
from attention_where_it_matters.interface import value

LIKELY = 0.75


def score_case(fn, case):
    out = fn(case["kind"], case["args"])
    if case["kind"] == "limits":
        return dict(ok=not out["broken"], got=f"{out['of'] - len(out['broken'])} of {out['of']}", note="; ".join(out["broken"][:5]) or "ok")
    got = value(out["ratings"])
    return dict(ok=got >= LIKELY, got=f"{got:.3f}", value=got, earlier=out["earlier_guide"], note=(out["feedback"] or out["ratings"].get("worst", "")) + (" [help given with an earlier guide]" if out["earlier_guide"] else ""))


def aggregate(rows):
    values = [row["value"] for row in rows if "value" in row]
    if not values:
        return {}
    said = {"likely": sum(row["ok"] for row in rows if "value" in row), "of": len(values), "average": round(sum(values) / len(values), 3), "lowest": min(values)}
    earlier = sum(bool(row.get("earlier")) for row in rows)
    return {**said, "with_an_earlier_guide": earlier} if earlier else said
