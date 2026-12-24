"""Check what was built: ``python check_programs.py FOLDER [OUT.json]`` reads ``FOLDER/ARM/PROJECT/step-N`` (the program as it was after each step), asks it what ``projects.json`` holds, and counts
the lines that differ between steps. What a program keeps is carried from step to step in a folder its builder never sees. Runs the programs it is given: only for ones built for this comparison."""
from __future__ import annotations

import difflib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List

HERE = Path(__file__).resolve().parent
SKIP = {"__pycache__", ".git", ".esoi", ".pytest_cache"}


def holds(want: Dict[str, Any], got: Any) -> bool:
    """Whether the answer holds what is wanted; an error is the whole answer."""
    if not isinstance(got, dict):
        return False
    if "error" in want:
        return got == want

    def at(path: str) -> Any:
        if path == "ids" and "people" in got:
            return [one.get("id") for one in got["people"]]
        value: Any = got
        for part in path.split("."):
            value = value.get(part) if isinstance(value, dict) else None
        return value
    return all(at(path) == value for path, value in want.items())


def ask(program: Path, request: Dict[str, Any], data: str, python: str) -> Any:
    try:
        done = subprocess.run([python, "app.py"], cwd=program, input=json.dumps(request), capture_output=True, text=True, timeout=60, env={**os.environ, "DATA_DIR": data, "PYTHONDONTWRITEBYTECODE": "1"})
        return json.loads(done.stdout)
    except (ValueError, subprocess.TimeoutExpired):
        return None


def code(program: Path) -> Dict[str, List[str]]:
    """The program's own Python, without tests and without what a tool generates."""
    out = {}
    for path in sorted(program.rglob("*.py")):
        name = path.relative_to(program)
        if not SKIP & set(name.parts) and "test" not in str(name).lower():
            out[str(name)] = path.read_text(encoding="utf-8").splitlines()
    return out


def changed(before: Dict[str, List[str]], after: Dict[str, List[str]]) -> Dict[str, int]:
    """Lines that existed and were removed or rewritten, lines added, and files that existed and changed."""
    lines = {"rewritten": 0, "added": 0, "files_changed": 0}
    for name in sorted({*before, *after}):
        diff = [line for line in difflib.unified_diff(before.get(name, []), after.get(name, []), n=0, lineterm="") if line[:3] not in ("---", "+++")]
        lines["rewritten"] += sum(line.startswith("-") for line in diff)
        lines["added"] += sum(line.startswith("+") for line in diff)
        lines["files_changed"] += bool(diff) and name in before
    return lines


def measure(folder: Path, project: Dict[str, Any], python: str) -> List[Dict[str, Any]]:
    rows, before = [], {}
    with tempfile.TemporaryDirectory() as data:
        for step in range(len(project["steps"])):
            program = folder / f"step-{step}"
            if not program.is_dir():
                break
            failed = {"earlier": [], "new": []}
            asked = {"earlier": [c for held in project["steps"][:step] for c in held["checks"] if c.get("until", 99) > step], "new": project["steps"][step]["checks"]}
            for kind, checks in asked.items():
                for one in checks:
                    got = ask(program, one["request"], data, python)
                    if not holds(one["answer"], got):
                        failed[kind].append({"name": one["name"], "want": one["answer"], "got": got})
            now = code(program)
            rows.append({"step": step, "of": sum(map(len, asked.values())), "failed": failed, "lines": sum(map(len, now.values())), **changed(before, now)})
            before = now
    return rows


def main(folder: Path, python: str) -> Dict[str, Any]:
    projects = {one["id"]: one for one in json.loads((HERE / "projects.json").read_text(encoding="utf-8"))}
    return {arm.name: {one.name: measure(one, projects[one.name.split("-")[0]], python) for one in sorted(arm.iterdir()) if one.name.split("-")[0] in projects} for arm in sorted(folder.iterdir()) if arm.is_dir()}


if __name__ == "__main__":
    found = main(Path(sys.argv[1]), os.environ.get("PROGRAM_PYTHON", sys.executable))
    for arm, built in found.items():
        for name, rows in built.items():
            print(arm, name, " ".join(f"{r['of'] - len(r['failed']['new']) - len(r['failed']['earlier'])}/{r['of']}" for r in rows), "| rewritten", sum(r["rewritten"] for r in rows), "| lines", rows[-1]["lines"] if rows else 0)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(found, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
