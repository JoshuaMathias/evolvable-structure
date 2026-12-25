"""Run the README's first example that calls ``<package>.run(``, offline and from an installed wheel (rule S37)."""
from __future__ import annotations

import contextlib
import doctest
import io
import json
import os
import re as regex
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

from esoi.runtime.assemble_by_name import entry_trace
from esoi.runtime.assemble_by_name.entry_outcome import pending_outcome
from esoi.runtime.assemble_by_name.entry_types import Pending
from esoi.runtime.assemble_by_name.offline_guard import offline_guard
from esoi.runtime.assemble_by_name.project_runner import project_runner
from esoi.structure.intent_registry import config as config_module


def readme_block(root: Path) -> Tuple[str, str, List[str]]:
    """``(block text, entry name, problems)``: the first ``pycon`` or ``python`` block with ``>>>`` lines that calls the entry."""
    cfg = config_module.load(root / "esoi.toml")
    name = "esoi.run" if cfg.package == "esoi" else f"{cfg.package}.run"
    readme = root / "README.md"
    if not readme.is_file():
        return "", name, ["README.md: missing"]
    blocks = regex.findall(r"```(?:python|pycon)\n(.*?)```", readme.read_text(encoding="utf-8"), flags=regex.S)
    block = next((b for b in blocks if ">>>" in b and f"{name}(" in b), None)
    if block is None:
        return "", name, [f"README.md: no fenced example with >>> lines that calls {name}(...)"]
    return block, name, []


def run_block(block: str, label: str = "README.md", guard: bool = True) -> Dict[str, List[str]]:
    """Run a doctest-style block in this process, offline. Each ``>>>`` line's printed output must match the lines under it. An
    example that raises ``Pending`` whose reasons are only keys or installs is pending (its shown output is proven by the
    installed stage, not here), and so is every example after it. Any other mismatch or error is a problem. ``guard`` blocks the
    network and programs for the rest of this process, so only a process meant to exit after reporting passes True."""
    if guard:
        offline_guard()
    checker = doctest.OutputChecker()
    flags = doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE
    examples = doctest.DocTestParser().get_examples(block)
    names: Dict[str, Any] = {}
    problems: List[str] = []
    pending: List[str] = []
    for index, example in enumerate(examples):
        raised, output = run_example(example, names, label)
        if isinstance(raised, Pending) and raised.reasons and pending_outcome(raised.reasons) in ("pending-key", "pending-install", "pending-network"):
            pending.append(f"{label}: `{example.source.strip()}` is pending ({'; '.join(raised.lines)[:200]})")
            pending += [f"{label}: `{rest.source.strip()}` pending after it" for rest in examples[index + 1:]]
            break
        problem = example_problem(example, raised, output, label, (checker, flags))
        if problem:
            problems.append(problem)
            break
    return {"problems": problems, "pending": pending}


def run_example(example: Any, names: Dict[str, Any], label: str) -> Tuple[Optional[BaseException], str]:
    """Execute one example; ``(what it raised or None, what it printed)``. The example's own failure is the finding."""
    buffer = io.StringIO()
    raised: Optional[BaseException] = None
    with contextlib.redirect_stdout(buffer):
        try:
            exec(compile(example.source, label, "single"), names)
        except BaseException as error:   # noqa: BLE001
            raised = error
    return raised, buffer.getvalue()


def example_problem(example: Any, raised: Optional[BaseException], output: str, label: str, check: Tuple[Any, int]) -> Optional[str]:
    """The problem one example shows (its output or error is not the one written under it), or None when it matches."""
    checker, flags = check
    shown = f"{label}: `{example.source.strip()}`"
    if raised is None:
        if example.exc_msg is not None:
            return f"{shown} was shown raising an error, but it returned"
        if not checker.check_output(example.want, output, flags):
            return f"{shown} prints {output.strip()!r}, not {example.want.strip()!r}"
        return None
    text = "".join(traceback.format_exception_only(type(raised), raised))
    if example.exc_msg is not None and checker.check_output(example.exc_msg, text, flags):
        return None
    return f"{shown} raised {type(raised).__name__}: {str(raised)[:200]}"


def installed_readme(root: Path, block: str) -> List[str]:
    """Build the project's wheel (``pip wheel --no-deps --no-build-isolation``), install it into a temporary virtual environment
    that sees the system packages, and run the README block there from a temporary folder with the project root off the path."""
    cfg = config_module.load(root / "esoi.toml")
    folders = [root / p for p in (cfg.python_path or ["."])]
    home = next((f for f in [root, *folders] if (f / "pyproject.toml").is_file()), None)
    if home is None:
        return ["README.md: installed stage: no pyproject.toml to build a wheel from"]
    with tempfile.TemporaryDirectory() as scratch:
        scratch_path = Path(scratch)
        wheel = build_wheel(home, scratch_path)
        if isinstance(wheel, str):
            return [wheel]
        python, failed = install_wheel(wheel, scratch_path)
        if failed:
            return [failed]
        (scratch_path / "block.txt").write_text(block, encoding="utf-8")
        return run_installed(python, scratch_path, root, folders, cfg.package)


def build_wheel(home: Path, scratch_path: Path) -> Union[Path, str]:
    """The wheel built from a copy of the project (so the folder never gets build/ or egg-info litter), or the problem line."""
    source = scratch_path / "source"
    shutil.copytree(home, source, ignore=shutil.ignore_patterns("build", "*.egg-info", "__pycache__", ".esoi_cache", ".git"))
    done = subprocess.run([sys.executable, "-m", "pip", "wheel", "--no-deps", "--no-build-isolation", "--wheel-dir",
                           str(scratch_path / "dist"), str(source)], capture_output=True, text=True, timeout=600)
    wheels = sorted((scratch_path / "dist").glob("*.whl"))
    if done.returncode or not wheels:
        return f"README.md: installed stage: the wheel did not build: {(done.stderr or done.stdout)[-300:]}"
    return wheels[0]


def install_wheel(wheel: Path, scratch_path: Path) -> Tuple[Path, str]:
    """``(python, "")`` of a fresh virtual environment with the wheel installed, or ``(python, the problem line)``."""
    env_dir = scratch_path / "venv"
    subprocess.run([sys.executable, "-m", "venv", "--system-site-packages", str(env_dir)], check=True, capture_output=True, timeout=600)
    python = env_dir / "bin" / "python"
    clean = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}   # a path entry must not make pip think it is installed
    installed = subprocess.run([str(python), "-m", "pip", "install", "--no-deps", "--no-index", "--ignore-installed", str(wheel)],
                               capture_output=True, text=True, timeout=600, env=clean)
    return python, (f"README.md: installed stage: the wheel did not install: {installed.stderr[-300:]}" if installed.returncode else "")


def run_installed(python: Path, scratch_path: Path, root: Path, folders: List[Path], package: str) -> List[str]:
    """Run the README block with the installed wheel's python from an empty folder, the project root off the path."""
    drop = {str(Path(p).resolve()) for p in [root, *folders]}
    kept = [p for p in os.environ.get("PYTHONPATH", "").split(os.pathsep) if p and str(Path(p).resolve()) not in drop]
    library = str(Path(__file__).resolve().parents[3])
    if package != "esoi" and library not in kept:
        kept.append(library)   # the library that runs this check; esoi's own wheel supplies itself
    work = scratch_path / "cwd"
    work.mkdir()
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(kept), ESOI_IN_ENTRY_CHECK="1")
    ran = subprocess.run([str(python), "-m", "esoi.runtime.assemble_by_name.entry_cli", "--readme-block", str(scratch_path / "block.txt"), "--json"],
                         cwd=work, env=env, capture_output=True, text=True, timeout=600)
    try:
        found = json.loads(ran.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return [f"README.md: installed stage did not report: {(ran.stderr or ran.stdout)[-300:]}"]
    return [f"installed: {line}" for line in found.get("problems", [])]


def readme_check(root: Path, installed: bool = False, trace: bool = False) -> Dict[str, Any]:
    """The README example, offline (and from an installed wheel when ``installed``): ``{"problems": [...], "pending": [...]}``, with what it rests on (``entry_trace``) as ``used`` and
    ``loading`` when ``trace`` asks for it and Python can tell."""
    block, name, bad = readme_block(root)
    if bad:
        return {"problems": bad, "pending": []}
    if installed:
        return {"problems": installed_readme(root, block), "pending": []}
    cfg = config_module.load(root / "esoi.toml")
    traced = trace and entry_trace.start(root, root / (cfg.package_dir or "."))
    project_runner(root)
    os.environ["ESOI_IN_ENTRY_CHECK"] = "1"
    if not traced:
        return run_block(block)
    try:
        with entry_trace.recording() as record:
            found: Dict[str, Any] = dict(run_block(block))
        entry_trace.note_decorated()
        return {**found, "used": entry_trace.rested_on(record), "loading": entry_trace.loaded()}
    finally:
        entry_trace.stop()
