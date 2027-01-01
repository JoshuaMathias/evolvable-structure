"""The pytest plugin that steps in when somebody starts all tests of a project: it runs the ones that matter now (``chosen_tests``) and says so in one line.

pytest loads it wherever ESOI is installed. It does nothing in a project without an ``esoi.toml``, in one that says ``[tests] choose = false``, or before Python 3.12. Tests that somebody names, by a file, a name or
``-k``, run as asked; ``--all-tests`` runs everything. During every run it notes what each test runs, which is what the next choice rests on."""
from __future__ import annotations

import os
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

from esoi.structure.intent_registry.review_the_impact_of_a_change import chosen_tests

TOOL = "esoi tests"


def settings(start: Path) -> Dict[str, Any]:
    """``[tests]`` of the nearest ``esoi.toml`` with the folder it is in as ``root``; nothing when there is none or the project says ``choose = false``."""
    for folder in (start, *start.parents):
        if (folder / "esoi.toml").is_file():
            try:
                found = tomllib.loads((folder / "esoi.toml").read_text(encoding="utf-8")).get("tests", {})
            except (OSError, ValueError):
                return {}
            return {**found, "root": folder.resolve()} if isinstance(found, dict) and found.get("choose", True) is True else {}
    return {}


def changed_since(root: Path, since: str) -> List[str]:
    """The files that differ from a commit, from the project's root, with those git doesn't hold yet."""
    out: Set[str] = set()
    for words in (["diff", "--name-only", "--no-renames", "--relative", "-z", since, "--"], ["ls-files", "--others", "--exclude-standard", "-z"]):
        done = subprocess.run(["git", *words], cwd=root, capture_output=True, text=True)
        out |= {one for one in done.stdout.split("\0") if one} if done.returncode == 0 else set()
    return sorted(out)


def starting_point(root: Path, named: str) -> str:
    """The commit changes are counted from: the one named, else the last release before this commit, else the commit itself."""
    done = subprocess.run(["git", "describe", "--tags", "--abbrev=0", "HEAD^"], cwd=root, capture_output=True, text=True)
    return named or (done.stdout.strip() if done.returncode == 0 else "") or "HEAD"


class Listener:
    """Notes the functions of the project that Python starts, and the files of it that are opened, while a test runs."""

    def __init__(self, root: Path):
        self.root = str(root) + os.sep
        self.ran: Optional[Set[str]] = None
        self.tool = next((n for n in (4, 3, 5) if sys.monitoring.get_tool(n) is None), None) if hasattr(sys, "monitoring") else None
        if self.tool is not None:
            events = sys.monitoring.events.PY_START
            sys.monitoring.use_tool_id(self.tool, TOOL)
            sys.monitoring.register_callback(self.tool, events, self.started)
            sys.monitoring.set_events(self.tool, events)
            sys.addaudithook(self.heard)

    def started(self, code, offset):
        if self.ran is not None and code.co_filename.startswith(self.root) and code.co_name != "<module>":
            self.ran.add(f"{code.co_filename[len(self.root):]}::{code.co_qualname}")
        return sys.monitoring.DISABLE      # once for each test: ``begin`` turns them all on again

    def heard(self, event, args):
        if self.ran is not None and event == "open" and isinstance(args[0], str) and args[0].startswith(self.root) and not args[0].endswith((".py", ".pyc")):
            self.ran.add(args[0][len(self.root):])

    def begin(self) -> None:
        self.ran = set()
        if self.tool is not None:
            sys.monitoring.restart_events()

    def end(self) -> Set[str]:
        ran, self.ran = self.ran or set(), None
        return {one for one in ran if not one.startswith(".esoi_cache")}

    def stop(self) -> None:
        if self.tool is not None and sys.monitoring.get_tool(self.tool) == TOOL:
            sys.monitoring.set_events(self.tool, 0)
            sys.monitoring.free_tool_id(self.tool)
            self.tool = None


class Chooser:
    """One run of pytest in a project that chooses its tests."""

    def __init__(self, config, found: Dict[str, Any]):
        self.config, self.root = config, found["root"]
        self.seconds = float(found.get("seconds", chosen_tests.SECONDS))
        self.given = getattr(config, "workerinput", None)      # a process of pytest-xdist: the first process decides for all
        self.listener = Listener(self.root)
        self.new: Dict[str, chosen_tests.Seen] = {}
        self.said = ""
        self.everything = config.getoption("--all-tests") or bool(config.option.keyword or config.option.markexpr or getattr(config.option, "cov_source", None)) or any("::" in str(a) for a in config.args)
        self.changed = self.given["esoi_changed"] if self.given and "esoi_changed" in self.given else None if self.everything else \
            changed_since(self.root, starting_point(self.root, config.getoption("--changed-since")))

    def name(self, item) -> str:
        """The test's id with its file counted from the project's root, whatever folder pytest was started in."""
        file, _, rest = item.nodeid.partition("::")
        try:
            file = item.path.resolve().relative_to(self.root).as_posix()
        except ValueError:
            pass
        return f"{file}::{rest}"

    def pytest_configure_node(self, node) -> None:
        node.workerinput["esoi_changed"] = self.changed

    def pytest_collection_modifyitems(self, config, items) -> None:
        named_files = [a for a in config.args if Path(str(a)).is_file()]
        seen = chosen_tests.load(self.root)
        names = {self.name(item): item for item in items}
        files = {name.partition("::")[0] for name in names}
        few = named_files and len(files) * 2 < len({t.partition("::")[0] for t in seen} | files | self.test_files())
        if self.everything or self.changed is None or few or chosen_tests.expected_seconds(names, seen) <= self.seconds:
            return
        picked = chosen_tests.choose(list(names), seen, self.changed, self.seconds)
        kept = set(picked.tests)
        config.hook.pytest_deselected(items=[item for name, item in names.items() if name not in kept])
        items[:] = [item for name, item in names.items() if name in kept]
        self.said = (f"ESOI ran {len(kept)} of {len(names)} tests: {picked.changed} for what changed or failed, {picked.unseen} not seen yet, {picked.others} spread over everything else. "
                     f"`--all-tests` runs all of them, about {chosen_tests.expected_seconds(names, seen) / 60:.0f} minutes of tests."
                     + (f" No test was seen to run {', '.join(picked.unreached[:3])}{' and others' if len(picked.unreached) > 3 else ''}." if picked.unreached else ""))

    def test_files(self) -> Set[str]:
        """The test files beside the ones that were named, so that naming nearly all of them counts as starting all."""
        folders = {Path(str(a)).resolve().parent for a in self.config.args if Path(str(a)).is_file()}
        return {path.relative_to(self.root).as_posix() for folder in folders if self.root in folder.parents for path in folder.glob("test_*.py")}

    def pytest_terminal_summary(self, terminalreporter) -> None:
        if self.said:
            terminalreporter.write_line(self.said)

    def pytest_runtest_logstart(self, nodeid, location) -> None:
        if self.listener and not self.controls():
            self.listener.begin()

    def pytest_runtest_makereport(self, item, call) -> None:
        if not self.listener or self.controls():
            return
        name = self.name(item)
        one = self.new.setdefault(name, chosen_tests.Seen(0.0))
        one.seconds += call.duration
        one.passed = one.passed and (call.excinfo is None or call.excinfo.typename in ("Skipped", "XFailed"))
        if call.when == "teardown":
            one.ran = self.listener.end()

    def controls(self) -> bool:
        """Whether this process only hands the tests to others (pytest-xdist)."""
        return self.given is None and bool(getattr(self.config.option, "dist", "no") != "no" and getattr(self.config.option, "tx", None))

    def pytest_testnodedown(self, node, error) -> None:
        self.said = self.said or (getattr(node, "workeroutput", None) or {}).get("esoi_said", "")
        for name, (seconds, ran, passed) in (getattr(node, "workeroutput", None) or {}).get("esoi_ran", {}).items():
            self.new[name] = chosen_tests.Seen(seconds, set(ran), passed)

    def pytest_sessionfinish(self, session) -> None:
        if self.listener:
            self.listener.stop()
        if self.given is not None:
            self.config.workeroutput["esoi_said"] = self.said
            self.config.workeroutput["esoi_ran"] = {n: [s.seconds, sorted(s.ran), s.passed] for n, s in self.new.items()}
        elif self.new and self.listener:
            chosen_tests.save(self.root, {**chosen_tests.load(self.root), **self.new})


def pytest_addoption(parser) -> None:
    group = parser.getgroup("esoi", "ESOI: the tests that matter now, in place of all")
    group.addoption("--all-tests", action="store_true", default=False, help="Run every test, also where the project lets ESOI choose")
    group.addoption("--changed-since", default="", metavar="COMMIT", help="Choose by what changed since this commit (default: the last release)")


def pytest_configure(config) -> None:
    found = settings(Path(str(config.rootpath)).resolve()) if sys.version_info >= (3, 12) else {}    # before that nobody can say what a test ran
    if found and not config.option.collectonly:
        chooser = Chooser(config, found)
        if not config.pluginmanager.hasplugin("xdist"):
            for name in ("pytest_configure_node", "pytest_testnodedown"):
                setattr(chooser, name, None)
        config.pluginmanager.register(chooser, "esoi-chosen-tests")
