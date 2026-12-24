"""One small program in two forms, plain functions and solutions, timed in a process of its own (see ``run_with_and_without_esoi.interface``)."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

PROGRAM = '''
import time
from esoi import implementation, solution

def work(n, microseconds):
    if microseconds:
        until = time.perf_counter() + microseconds / 1e6
        while time.perf_counter() < until:
            pass
    return n + 1

@solution("add-one")
def add_one(n, microseconds): ...

@implementation("add-one", "plain")
def plain(n, microseconds):
    return work(n, microseconds)

@solution("count-up")
def count_up(calls, microseconds): ...

@implementation("count-up", "by-one")
def by_one(calls, microseconds):
    n = 0
    for _ in range(calls):
        n = add_one(n, microseconds)
    return n

@solution("next-number", kind="event", example=1)
def next_number(n): ...

@implementation("next-number", "added")
def added(n):
    return n + 1

def next_plainly(calls, microseconds):
    for _ in range(calls):
        answer = added(1)
    return answer

def count_up_plainly(calls, microseconds):
    n = 0
    for _ in range(calls):
        n = plain(n, microseconds)
    return n
'''

TIME = '''
import json, sys, time
began = time.perf_counter()
import esoi
from esoi import solution
started = time.perf_counter() - began
BEFORE
from overheadworld import program
from pathlib import Path
calls, work, how, kept = json.loads(sys.argv[1])
if how == "assembled":
    from esoi.runtime.assemble_by_name.interface import Assembler, AssemblyConfig
    root = Path(program.__file__).parent
    with_esoi = Assembler("overheadworld", root, modules=("overheadworld.program",)).assemble(
        AssemblyConfig(solutions=("count-up",), selections={"count-up": "by-one", "add-one": "plain"}))["count-up"]
else:
    with_esoi = program.by_one

without_esoi = program.count_up_plainly
if how == "run":
    from esoi.runtime.assemble_by_name.interface import Assembler
    from esoi.runtime.assemble_by_name.entry import runner
    root = Path(program.__file__).parent
    run = runner(Assembler("overheadworld", root, modules=("overheadworld.program",), records=root.parent))
    without_esoi = program.next_plainly
    if kept:
        from esoi.runtime.reuse_outputs import reuse
        for n in range(kept):
            reuse.record("another-solution", n, {}, "1", n)
    def with_esoi(calls, microseconds):
        for _ in range(calls):
            answer = run("next-number", 1)
        return answer

def shortest(*forms):
    """Each form's answer and shortest time. The forms take turns, so a busy moment of the computer falls on both, and the shortest time is the least disturbed one."""
    best = [None] * len(forms)
    for _ in range(15):
        for at, run in enumerate(forms):
            t = time.perf_counter()
            answer = run(calls, work)
            took = time.perf_counter() - t
            best[at] = (answer, took if best[at] is None else min(best[at][1], took))
    return best
with_esoi(1, 0)
(one, without), (other, using) = shortest(without_esoi, with_esoi)
print("RESULT " + json.dumps({"same_answer": one == other, "added_microseconds": round((using - without) / calls * 1e6, 3), "times_as_long": round(using / without, 3), "start_milliseconds": round(started * 1000, 1)}))
'''


def runner(library, before=""):
    """The comparison of a program with and without ``library``, with ``before`` run first in the timed process (a baseline uses it to undo what is measured)."""
    def compare(kind, args):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root / "overheadworld").mkdir()
            (root / "esoi").mkdir()
            (root / "esoi.toml").write_text('package = "overheadworld"\n')
            (root / "esoi/intent.csv").write_text("intent_id,name\noverheadworld,Count\n")
            (root / "esoi/solutions.csv").write_text("solution_id,name,selected\nadd-one,Add one,plain\ncount-up,Count up,by-one\nnext-number,Next number,added\n")
            (root / "esoi/implementations.csv").write_text("implementation_id,solution_id,name,artifacts\nadd-one:plain,add-one,Plain,overheadworld/program.py\n"
                                                           "count-up:by-one,count-up,By one,overheadworld/program.py\nnext-number:added,next-number,Added,overheadworld/program.py\n")
            (root / "overheadworld/__init__.py").write_text("")
            (root / "overheadworld/program.py").write_text(PROGRAM)
            env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(root), str(Path(library.__file__).resolve().parents[1])]), "ESOI_REUSE_DIR": str(root / "cache")}
            done = subprocess.run([sys.executable, "-c", TIME.replace("BEFORE", before), json.dumps([args["calls"], args["work"], args["how"], args.get("kept", 0)])], cwd=root, env=env, capture_output=True, text=True, timeout=120)
            found = [line for line in done.stdout.splitlines() if line.startswith("RESULT ")]
            if not found:
                raise RuntimeError(done.stderr[-1500:])
            return json.loads(found[-1][7:])
    return compare
