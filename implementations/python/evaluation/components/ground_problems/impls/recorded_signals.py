"""CURRENT: the live reader, ``esoi.understanding.problem_context``: separate occasions, traceable items, and signals no problem explains. Zero model calls."""
from datetime import date

from esoi.understanding.problem_context.interface import Gathered, Signal, ground_set


def gathered_of(row):
    return Gathered(Signal(row.get("when", ""), row.get("source", ""), row["text"]), row.get("problem_ids", []), row.get("set_aside", ""))


def build(meter):
    def ground(kind, args):
        report = ground_set(args["problems"], [gathered_of(r) for r in args.get("gathered", [])], today=date.fromisoformat(args["today"]),
                            background=args.get("background", ""))
        problems = report["problems"]
        texts = {s["text"] for s in args.get("gathered", [])}
        return {"order": [p["problem_id"] for p in problems], "states": {p["problem_id"]: p["state"] for p in problems},
                "occasions": {p["problem_id"]: p["occasions"] for p in problems}, "asked": sorted(p["problem_id"] for p in problems if p["questions"]),
                "unexplained": sorted(t for t in texts if any(line.endswith(t) for line in report["unexplained"])), "score": report["score"]}
    return ground
