"""Run one session of one arm: ``python run_session.py WORK_FOLDER REQUEST_FILE LOG.jsonl MODEL COST_LIMIT``. The agent starts without skills, plugins, memory or instructions of the machine and without the web.
It runs on the plan the command line is signed in to; with an API key set it refuses, so that it never costs money by accident."""
import json
import os
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

TOOLS = "Bash,Read,Write,Edit"


def busy_below(top: int) -> int:
    """How many programs started by this one, directly or not, use most of a processor now."""
    rows = [line.split() for line in subprocess.run(["ps", "-Ao", "pid=,ppid=,pcpu="], capture_output=True, text=True).stdout.splitlines()]
    below = {str(top)}
    for _ in range(12):
        below |= {pid for pid, parent, _ in rows if parent in below}
    return sum(float(cpu) > 50 for pid, _, cpu in rows if pid in below and pid != str(top))


def session(work: Path, request: str, log: Path, model: str, cost_limit: str, settings: Path | None = None, timeout: int = 720) -> dict:
    """What the session cost and how it ended; everything it did is in the log."""
    if os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"):
        raise SystemExit("an API key is set: this would cost money. Unset it to use the plan")
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")} | {"DISABLE_AUTOUPDATER": "1"}
    command = ["claude", "-p", "--safe-mode", "--strict-mcp-config", "--no-session-persistence", "--model", model, "--tools", TOOLS, "--permission-mode", "bypassPermissions", "--max-budget-usd", cost_limit,
               *(["--settings", str(settings)] if settings else []), "--output-format", "stream-json", "--verbose", request]
    most, done, started = 0, threading.Event(), time.monotonic()
    with log.open("w") as out:
        ran = subprocess.Popen(["nice", "-n", "19", *command], cwd=work, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)

        def watch() -> None:
            """Note how many busy programs the session has at once."""
            nonlocal most
            while not done.wait(5):
                most = max(most, busy_below(ran.pid))

        threading.Thread(target=watch, daemon=True).start()
        try:
            code = ran.wait(timeout)
        except subprocess.TimeoutExpired:
            code = "timeout"
            os.killpg(ran.pid, signal.SIGTERM)
            time.sleep(3)
            try:
                os.killpg(ran.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):    # macOS says the second for a group that has ended
                pass
            ran.wait()
        done.set()
    said = [json.loads(line) for line in log.read_text(errors="replace").splitlines() if line.startswith("{")]
    end = next((d for d in reversed(said) if d.get("type") == "result"), {})
    return {"code": code, "failed": bool(end.get("is_error")) or not end and code != "timeout", "most_at_once": most, "ended": end.get("subtype"), "seconds_by_clock": round(time.monotonic() - started), "turns": end.get("num_turns"), "seconds": round(end.get("duration_ms", 0) / 1000), "cost": end.get("total_cost_usd"), "usage": {k: v for k, v in (end.get("usage") or {}).items() if k.endswith("tokens")}}


if __name__ == "__main__":
    work, request, log, model, limit = sys.argv[1:]
    print(json.dumps(session(Path(work), Path(request).read_text(encoding="utf-8"), Path(log), model, limit)))
