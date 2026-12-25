"""Time the first inputs again: ``python first_launch.py RUN PROBLEMS``. macOS holds up a program the first time it is started after being built. The first four inputs of every program were started at that moment, four at a time,
so a program that uses nearly all its time was counted as late on them. This starts every program once without counting it, scores those same four inputs again and keeps all others as they were. It does so for every program
of every arm, whether it was late or not, and writes to ``scored-again`` beside the first scores."""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from score_program import hidden_inputs, one_case

FIRST = 4    # as many as were started at once


def again(run: Path, problems: Path, scored: Path) -> None:
    """One program: its first inputs once more, after a start that isn't counted."""
    out = run / "scored-again" / scored.name
    if out.exists():
        return
    kept = json.loads(scored.read_text(encoding="utf-8"))
    problem, work = problems / kept["problem"], run / "scoring" / scored.stem
    data = json.loads((problem / "data.json").read_text(encoding="utf-8"))
    meta, limits = data["metadata"], data["constraints"]
    if not (work / "program").exists():
        out.write_text(json.dumps(kept), encoding="utf-8")
        return
    inputs = hidden_inputs(problem, data["seeds"]["private_lite"])[:FIRST]

    def one(given: Path) -> tuple[int, str, float]:
        return one_case(problem, meta["problem_type"], work / "program", given, work / given.name, limits["time_limit"], limits["memory_limit"])

    before = one(inputs[0])
    with ThreadPoolExecutor(FIRST) as pool:
        cases = list(pool.map(one, inputs))
    kept["each"][:FIRST] = [points for points, _, _ in cases]
    late = sum(points < 0 for points in kept["each"])
    kept["failed"] = {"an answer that doesn't count": late} if late else {}
    kept["score"] = sum(p for p in kept["each"] if p > 0)
    kept["first_inputs"] = [{"why": why, "seconds": round(took, 3)} for _, why, took in cases]
    kept["uncounted_start_seconds"], kept["time_limit"] = round(before[2], 3), limits["time_limit"]
    out.write_text(json.dumps(kept), encoding="utf-8")


if __name__ == "__main__":
    run, problems = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    (run / "scored-again").mkdir(exist_ok=True)
    for scored in sorted((run / "scored").glob("*.json"), key=lambda p: (not p.stem.endswith("-4"), p.name)):
        again(run, problems, scored)
