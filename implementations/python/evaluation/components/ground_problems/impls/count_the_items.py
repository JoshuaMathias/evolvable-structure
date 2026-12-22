"""The simplest reading: every line of a context is one signal and more lines mean a larger problem. It does not look at when, where or what was left over."""
ALTERNATIVE = True   # it does not drive the live package code, so S12 asks for the declaration


def build(meter):
    def ground(kind, args):
        counts = {p["problem_id"]: len([line for line in p.get("context", "").split("\n") if line.strip()]) for p in args["problems"]}
        return {"order": sorted(counts, key=lambda i: (-counts[i], i)), "states": {i: "current" if n else "assumed" for i, n in counts.items()},
                "occasions": counts, "asked": [], "unexplained": [], "score": 1.0 if args.get("gathered") else None}
    return ground
