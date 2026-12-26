"""Score one case. A person of a round passes when ESOI didn't fail with them, by ``rule.py``: the share of people who pass is the metric. The older rating passes at 0.75, the level that means likely; it is a second number
and decides nothing. Both bars were set before anyone looked."""
from collections import Counter

from would_they_use_it.interface import value

LIKELY = 0.75


def score_case(fn, case):
    out = fn(case["kind"], case["args"])
    if case["kind"] == "whole":
        return dict(ok=not out["broken"], got="one run" if not out["broken"] else "mixed", note="; ".join(out["broken"]) or "ok")
    if case["kind"] == "known":
        done = out["of"] - len(out["open"])
        return dict(ok=not out["open"] and not out["failing"], got=f"{done} of {out['of']} checked again", note="; ".join(out["failing"]) or f"{out['tests']} by a test, {done - out['tests']} otherwise; open: {', '.join(out['open']) or 'none'}")
    if case["kind"] == "fewer":
        return dict(ok=out["fewer_new"], got="fewer" if out["fewer_new"] else "not fewer", note=f"round {out['number']}: {out['new_each']} new findings a person over all hundred")
    if case["kind"] == "seat":
        return dict(ok=out["passed"], got="passes" if out["passed"] else "fails", change=out["change"], new=out["new"], round=out["round"], note=f"{out['id']}: {out['why']} ({out['change']} to change)")
    got = value(out["ratings"])
    return dict(ok=got >= LIKELY, got=f"{got:.3f}", value=got, decision=out["decision"], stops=out["stops"], note=f"{out['decision']}: {out['feedback']}" if out["decision"] else "their usual way")


def round_headline(rows):
    """The share of people with whom it doesn't fail, with its interval, and beside it what the round brought. All rows of a gate come from one round."""
    one = rows[0]["round"]
    return {"round": one["number"], "version": one["version"], "gate": "passed" if one["passed"] else "missed", "does_not_fail": one["held"], "of": one["people"], "share": one["share"], "low": one["low"], "high": one["high"],
            "new_each": one["new_each"], "to_change": one["change"], "judges_agree": f"{one['agree']}/{one['findings']}", "hidden_met": f"{one['hidden_met']}/{one['hidden']}"}


def aggregate(rows):
    if seats := [row for row in rows if "round" in row]:
        return round_headline(seats)
    asked = [row for row in rows if "value" in row]
    if not asked:
        return {}
    said = {"likely": sum(row["ok"] for row in asked), "of": len(asked), "average": round(sum(row["value"] for row in asked) / len(asked), 3), "lowest": min(row["value"] for row in asked)}
    decided = Counter(row["decision"] for row in asked if row["decision"])
    return {**said, **{name.replace(" ", "_"): count for name, count in sorted(decided.items())}, **({"with_something_that_stops_them": sum(bool(row["stops"]) for row in asked)} if decided else {})}
