"""Score a program on a problem's hidden inputs, without Docker: ``python score_program.py PROBLEM_FOLDER PROGRAM.cpp WORK_FOLDER [--time-share 0.25] [--workers 1]`` prints the result as JSON.
PROBLEM_FOLDER is an unpacked problem of ALE-Bench whose ``tools`` are built. The answers are judged by the contest's own programs."""
import argparse
import json
import os
import re
import signal
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

INPUTS = 50    # of the hidden inputs, the first: the same for every program
COMPILE = ["g++", "-std=gnu++20", "-O2", "-DONLINE_JUDGE", f"-I{Path(__file__).resolve().parent / 'include'}"]


def hidden_inputs(problem: Path, seeds: list[int]) -> list[Path]:
    """The hidden inputs, made once by the contest's own generator."""
    folder = problem / "hidden"
    if not folder.exists():
        (problem / "hidden-seeds.txt").write_text("".join(f"{s}\n" for s in seeds), encoding="utf-8")
        made = problem / f"hidden-{os.getpid()}"
        (made / "in").mkdir(parents=True)
        subprocess.run([problem / "tools/target/release/gen", problem / "hidden-seeds.txt"], cwd=made, check=True, capture_output=True)    # some take no folder, and all write to `in`
        if not folder.exists():
            (made / "in").rename(folder)
    return sorted(folder.glob("*.txt"))


def one_case(problem: Path, kind: str, program: Path, given: Path, out: Path, limit: float, memory: int) -> tuple[int, str, float]:
    """The score of one input (-1 when it doesn't count), why, and the seconds it took: the longer of the clock and the processor time, as the benchmark counts it."""
    tester = str(problem / "tools/target/release/tester")
    said_in = out.with_suffix(".err")
    late = threading.Event()
    with given.open() as stdin, out.open("w") as stdout, said_in.open("w") as stderr:
        started = time.monotonic()
        ran = subprocess.Popen([tester, str(program)] if kind == "reactive" else [str(program)], stdin=stdin, stdout=stdout, stderr=stderr, start_new_session=True)

        def stop() -> None:
            """End the program and what it started."""
            late.set()
            os.killpg(ran.pid, signal.SIGKILL)

        timer = threading.Timer(limit + 2, stop)
        timer.start()
        pid, status, used = os.wait4(ran.pid, 0)
        timer.cancel()
        ran.returncode = os.waitstatus_to_exitcode(status)
        took = max(time.monotonic() - started, used.ru_utime + used.ru_stime)
    if late.is_set() or took > limit:
        return -1, "too slow", took
    if ran.returncode:
        return -1, "stopped with an error", took
    if used.ru_maxrss * (1 if sys.platform == "darwin" else 1024) > memory:
        return -1, "too much memory", took
    said = said_in.read_text(errors="replace") if kind == "reactive" else subprocess.run([tester, str(given), str(out)], capture_output=True, text=True, errors="replace").stderr
    found = re.match(r"Score = (\d+)", (said.splitlines() or [""])[-1])
    return (int(found[1]), "", took) if found else (-1, "wrong answer", took)


def score(problem: Path, source: Path, work: Path, time_share: float = 1.0, workers: int = 1) -> dict:
    """What the program gets on each input."""
    data = json.loads((problem / "data.json").read_text(encoding="utf-8"))
    meta, limit = data["metadata"], data["constraints"]["time_limit"] * time_share
    seeds = data["seeds"]["private_lite"]
    work.mkdir(parents=True, exist_ok=True)
    program = work / "program"
    built = subprocess.run([*COMPILE, "-o", program, source], capture_output=True, text=True) if source.exists() else None
    if built is None or built.returncode:
        cases = [(-1, "doesn't build", 0.0)] * min(INPUTS, len(seeds))
    else:
        with ThreadPoolExecutor(workers) as pool:
            cases = list(pool.map(lambda given: one_case(problem, meta["problem_type"], program, given, work / given.name, limit, data["constraints"]["memory_limit"]), hidden_inputs(problem, seeds)[:INPUTS]))
    failed = [why for points, why, _ in cases if points < 0]
    return {"problem": problem.name, "score": sum(p for p, _, _ in cases if p > 0), "cases": len(cases),
            "failed": {why: failed.count(why) for why in sorted(set(failed))}, "slowest": round(max(t for _, _, t in cases), 2), "better": meta["score_type"], "each": [points for points, _, _ in cases]}


if __name__ == "__main__":
    ask = argparse.ArgumentParser()
    ask.add_argument("problem", type=Path), ask.add_argument("program", type=Path), ask.add_argument("work", type=Path)
    ask.add_argument("--time-share", type=float, default=1.0), ask.add_argument("--workers", type=int, default=1)
    given = ask.parse_args()
    print(json.dumps(score(given.problem.resolve(), given.program.resolve(), given.work.resolve(), given.time_share, given.workers)))
