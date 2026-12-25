"""Score one scenario in two stages, one number. Discovery: the walker found, through `spec show`, `spec related` and `next`, a command for every step (its pass verdict). Execution: the commands it
named (`checks`) are run in a fresh copy of the start state and their effect is verified (exit 0, no traceback, the expected text). A case passes only when both hold; the reason of the stage that
failed is shown. A fail verdict or no submission fails the case at discovery."""
NO_REUSE = True   # the stored trials change between runs without the cases or the code changing: every run scores them as they are stored
RUNS_WHOLE_SET = True   # a discovery failure at one scenario must not end the run: every scenario is walked and scored

import os
import shlex
from pathlib import Path
import subprocess
import sys


READ_COMMANDS = {"next", "find", "why", "leaderboard", "cascade", "learn", "pending", "affects", "explain", "version", "tracker-show", "diagram"}
WRITES = ("--apply", "--confirm", "--correct", "--write-docs", "--promote", "--snapshot", "--record", "--answer", "--force")


def read_only(args):
    """Whether a command (its words after `esoi`, without --config) only reads: a harness rule, so a walker's own `--config <repository>` on a reading command is the fresh copy and nothing else is."""
    words = [a for a in args if not a.startswith("-")]
    head = words[0] if words else ""
    if any(a in WRITES or a.split("=")[0] in WRITES for a in args):
        return False
    if head in READ_COMMANDS:
        return True
    if head == "spec":
        return (words[1] if len(words) > 1 else "") in ("show", "related", "prompt", "find", "intent", "index", "search")
    if head in ("labels", "select", "check", "run-flow", "disagree", "flow"):
        return head != "flow" or "--help" in args
    if head == "docs":
        return (words[1] if len(words) > 1 else "") == "check"
    if head == "place":
        return "--show" in args
    return False


def execute(case, checks):
    """``(ok, reason)`` of running a walker's checks in a fresh copy of the case's start state."""
    from structure_completeness import fixtures
    if not checks:
        return False, "execution: the pass names no `checks` (the working commands and the text each must print), so nothing was run"
    kind = case.get("start") or "repo"
    where = fixtures.build(kind)   # always a fresh copy: never the repository, never a path the walker named
    repo = fixtures.REPO.resolve()
    for check in checks:
        words = shlex.split(check["command"])
        while words and words[0] != "esoi" and "esoi" in words:
            words = words[words.index("esoi"):]
        if not words or words[0] != "esoi":
            return False, f"execution: `{check['command']}` is not an esoi command"
        args = words[1:]
        if "--config" in args:   # the walker's own folder is replaced by the fresh copy; the repository is refused
            i = args.index("--config")
            named = args[i + 1] if i + 1 < len(args) else ""
            if named != "FRESH":
                try:
                    inside = Path(named).resolve() == repo or repo in Path(named).resolve().parents
                except OSError:
                    inside = False
                if inside and not read_only(args[:i] + args[i + 2:]):   # a command that only reads may name the repository: it is run in the fresh copy all the same
                    return False, f"execution: `{check['command']}` names the repository as --config and is not read-only; a check runs in a fresh copy of the start state (write `--config FRESH`, or leave --config out)"
            args = args[:i] + args[i + 2:]
        args = [str(where) if a == "FRESH" else a.replace("FRESH", str(where)) if "FRESH" in a else a for a in args]
        cmd = [sys.executable, "-m", "esoi", "--config", str(where)] + args
        env = dict(os.environ, PYTHONPATH=os.pathsep.join(filter(None, [os.environ.get("PYTHONPATH", ""), os.getcwd()])))
        try:
            ran = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=where, env=env)
        except subprocess.TimeoutExpired:
            return False, f"execution: `{check['command']}` did not finish in 120 seconds"
        text = ran.stdout + ran.stderr
        if "Traceback" in text:
            return False, f"execution: `{check['command']}` ended in a traceback"
        if ran.returncode not in (0,):
            return False, f"execution: `{check['command']}` exited {ran.returncode}: {text.strip()[:160]}"
        if check["expect"].lower() not in text.lower():      # a printed line starts with a capital, wherever a check was written before that
            return False, f"execution: `{check['command']}` did not print {check['expect']!r}; it printed: {text.strip()[:160]}"
    return True, f"{len(checks)} command(s) ran in a fresh copy and printed what was expected"


def score_case(fn, case):
    result = fn(case)
    if result is None:
        return dict(ok=False, got="not walked", note=f"no trial result submitted for {case['id']}; run the brief, walk it, then --submit")
    from structure_completeness.impls.blind_agent_walk import trial_problems
    if wrong := trial_problems(result, [str(case["id"])]):
        return dict(ok=False, got="invalid trial", note="; ".join(wrong))
    if result["verdict"] == "pass":
        ok, why = execute(case, result.get("checks") or [])
        if ok:
            return dict(ok=True, got="pass", note=f"discovery: every step has a handler, nothing ambiguous or contradictory; {why}")
        return dict(ok=False, got="fail (execution)", note=why)
    return dict(ok=False, got=f"fail ({result['kind']})", note=f"discovery: step: {result['failing_step']} | doc: {result['doc_section']} | "
                f"missing: {result['missing_handler']} | fix: {result['suggested_fix']}")


def aggregate(rows):
    """The scenarios passed, failed and not yet walked, and the kinds of failure (discovery: missing, ambiguous, contradictory; execution)."""
    walked = [r for r in rows if r.get("got") != "not walked"]
    kinds = {}
    for r in walked:
        if not r["ok"]:
            kind = r["got"][6:-1] if r["got"].startswith("fail (") else "invalid"
            kinds[kind] = kinds.get(kind, 0) + 1
    return {"passed": sum(bool(r["ok"]) for r in rows), "failed": len(walked) - sum(bool(r["ok"]) for r in rows),
            "not_walked": len(rows) - len(walked), **{f"fail_{k}": v for k, v in sorted(kinds.items())}}
