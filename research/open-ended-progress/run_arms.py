"""Run arms over sessions: ``python run_arms.py RUN PROBLEMS ESOI MODEL COST_LIMIT UNTIL WORKERS PROBLEMS.json [CLOSED...]``, where UNTIL is a time of today such as 20:00. RUN gets a work folder for each arm and problem, a copy of it after every session, the logs and ``sessions.jsonl``; what is
there already is not run again. PROBLEMS holds the unpacked problems with built tools; ESOI is a folder with ``skill``, ``docs`` and ``bin/esoi`` and without this study."""
import json
import random
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run_session import session

HERE = Path(__file__).resolve().parent
TASK = """This folder holds a C++ program, `main.cpp`, for the problem in `statement.md`. The aim is the best possible result on hidden inputs of the same kind. `tools/gen SEEDS_FILE`, with one number a line in the file, writes practice inputs to the folder `in`, and {judge}. Both print a line `Score = N`. The program is built with `g++ -std=gnu++20 -O2 -DONLINE_JUDGE -Iinclude -o program main.cpp` and has to stay one file; anything else in the folder is yours. Work only in this folder, run at most two programs at a time, since others use this computer too, and leave no process running. Your session ends after 10 minutes, whatever you are doing then, so keep `main.cpp` a program that works at any time.

Continue improving this.{more}"""
JUDGE = {"batch": "`tools/tester INPUT OUTPUT` scores an answer", "reactive": "`tools/tester ./program < INPUT > OUTPUT` runs the program with the judge and scores it"}


def more(arm: str, esoi: Path) -> str:
    """The sentence that differs between the arms."""
    return {"none": "", "instructions": " Follow INSTRUCTIONS.md.", "esoi": f" Keep using ESOI: its skill is {esoi}/skill/evolvable-structure/SKILL.md, its documents are in {esoi}/docs, and its command is {esoi}/bin/esoi."}[arm]


def wall(run: Path, arm: str) -> Path:
    """The settings that keep an arm from what it must not read."""
    return run / f"wall-{arm}.json"


def prepare(work: Path, arm: str, problem: Path) -> None:
    """The folder of the first session."""
    (work / "tools").mkdir(parents=True)
    shutil.copy(problem / "statement_en.md", work / "statement.md")
    for tool in ("gen", "tester"):
        shutil.copy(problem / "tools/target/release" / tool, work / "tools" / tool)
    shutil.copytree(HERE / "include", work / "include")
    (work / "main.cpp").write_text("int main() {}\n", encoding="utf-8")
    if arm == "instructions":
        shutil.copy(HERE / "INSTRUCTIONS.md", work / "INSTRUCTIONS.md")
    # The sandbox lets an agent commit but not create a repository, so every arm starts in one.
    (work / ".gitignore").write_text("program\nin/\nout/\n*.dSYM/\n", encoding="utf-8")
    for command in (("init", "-q", "-b", "main"), ("config", "user.name", "agent"), ("config", "user.email", "agent@example.invalid"), ("add", "-A"), ("commit", "-q", "-m", "The start")):
        subprocess.run(["git", "-c", "commit.gpgsign=false", *command], cwd=work, check=True, stdin=subprocess.DEVNULL)


def one(run: Path, problems: Path, esoi: Path, model: str, limit: str, sessions: int, arm: str, name: str, until: str) -> None:
    """All sessions of one arm on one problem, one after the other."""
    work, kept = run / "work" / arm / name, run / "kept" / arm / name
    kind = json.loads((problems / name / "data.json").read_text(encoding="utf-8"))["metadata"]["problem_type"]
    if not work.exists():
        prepare(work, arm, problems / name)
    for n in range(1, sessions + 1):
        if (kept / str(n)).exists():
            continue
        log = run / "logs" / f"{arm}-{name}-{n}.jsonl"
        log.parent.mkdir(exist_ok=True)
        if time.strftime("%H:%M") >= until:
            return    # no session begins after this time
        before = run / "before" / arm / name / str(n)
        if before.exists():    # an earlier run stopped in the middle of this session: again from the same folder
            aside = run / "interrupted" / f"{arm}-{name}-{n}-{time.strftime('%H%M%S')}"
            aside.mkdir(parents=True)
            shutil.move(work, aside / "work")
            for old in log.parent.glob(f"{arm}-{name}-{n}.*.jsonl"):
                shutil.move(old, aside / old.name)
            shutil.copytree(before, work, symlinks=True)
        else:
            shutil.copytree(work, before, symlinks=True)
        for attempt in range(60):
            told = session(work, TASK.format(judge=JUDGE[kind], more=more(arm, esoi)), log.with_suffix(f".{attempt}.jsonl"), model, limit, wall(run, arm))
            with (run / "sessions.jsonl").open("a", encoding="utf-8") as f:
                f.write(json.dumps({"arm": arm, "problem": name, "session": n, "attempt": attempt, "at": time.strftime("%H:%M"), **told}) + "\n")
            if not told["failed"]:
                break
            shutil.move(work, run / "failed" / f"{arm}-{name}-{n}-{attempt}")    # the service failed, not the agent: again from the same folder
            shutil.copytree(before, work, symlinks=True)
            time.sleep(300)
        else:
            return
        shutil.copytree(work, kept / str(n), symlinks=True, ignore=shutil.ignore_patterns(".esoi_cache", "__pycache__"))


def plan(names: list[str], longer: list[str], without: list[str]) -> list[tuple[str, str, int]]:
    """Arm, problem and sessions, in the order they are begun: both arms of a problem beside each other, then the longer runs, then no guidance on those."""
    draw, out = random.Random(20261224), []
    for name in names:
        out += [(arm, name, 4) for arm in draw.sample(("instructions", "esoi"), 2)]
    for name in longer:
        out += [(arm, name, 12) for arm in draw.sample(("instructions", "esoi"), 2)]
    return out + [("none", name, 12) for name in longer] + [("none", name, 4) for name in without]


if __name__ == "__main__":
    run, problems, esoi = (Path(p).resolve() for p in sys.argv[1:4])
    model, limit, until, workers, names_file = sys.argv[4], sys.argv[5], sys.argv[6], int(sys.argv[7]), Path(sys.argv[8])
    (run / "failed").mkdir(parents=True, exist_ok=True)
    for arm in ("none", "instructions", "esoi"):
        closed = [str(HERE), str(Path.home() / ".claude"), str(problems), *sys.argv[9:], *(str(run / d) for d in ("kept", "logs", "before", "failed", "interrupted")), *([] if arm == "esoi" else [str(esoi)])]
        wall(run, arm).write_text(json.dumps({"sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True, "allowUnsandboxedCommands": False, "filesystem": {"denyRead": closed}},
                                              "permissions": {"deny": [f"Read(/{p}/**)" for p in closed]}}), encoding="utf-8")
    given = json.loads(names_file.read_text(encoding="utf-8"))
    with ThreadPoolExecutor(workers) as pool:
        cells = plan(given["problems"], given["longer"], given.get("without", []))
        for cell, done in [(c, pool.submit(one, run, problems, esoi, model, limit, c[2], c[0], c[1], until)) for c in cells]:
            if done.exception():    # one that breaks is told at once and stops nothing else
                print(cell, repr(done.exception()), flush=True)
