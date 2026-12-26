"""What git knows about a commit and the files changed since it, asked once: one process answers every question about objects, and the comparison of two commits,
is kept between runs (``kept_facts``). Only the files changed since the last commit are compared each time."""
from __future__ import annotations

import re
import subprocess
from contextlib import suppress
from pathlib import Path
from typing import Dict, List, NamedTuple, Optional, Sequence, Tuple

from esoi.structure.intent_registry import kept_facts
from esoi.structure.intent_registry.tables import HOLDING_SNAPSHOT, once_per_snapshot

FULL_HISTORY = "a CI checkout with fetch-depth: 0, or `git fetch --unshallow`"   # how to get what a shallow clone lacks: every message about it says this
NOT_COMPARABLE = "it can't be compared with the code as it is now"                # how every message begins about a result nobody can judge here
ABSENT = "000000"
UNMERGED = "unmerged"
JUDGED_BY_GIT = ("160000", UNMERGED)   # modes of a path (a submodule, a conflict) whose comparison is left to one plain ``git diff``


class Side(NamedTuple):
    """A path at one side of a comparison: its mode (``ABSENT`` when it isn't there) and the id of its content (all zeros when git doesn't know it yet)."""
    mode: str
    blob: str


class Objects:
    """One ``git cat-file --batch`` process of a repository."""

    def __init__(self, root: Path):
        self.process = subprocess.Popen(["git", "cat-file", "--batch"], cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)

    def ask(self, name: str) -> Optional[Tuple[str, bytes]]:
        """``(object id, content)`` of what ``name`` names; None when there is no such object."""
        if "\n" in name or self.process.stdin is None or self.process.stdout is None:
            return None
        self.process.stdin.write(name.encode() + b"\n")
        self.process.stdin.flush()
        head = self.process.stdout.readline().split()
        if len(head) != 3 or not head[2].isdigit() or head[1] not in (b"blob", b"commit", b"tree", b"tag"):   # "<name> missing", "<name> ambiguous", or the process ended
            return None
        content = self.process.stdout.read(int(head[2]))
        self.process.stdout.read(1)
        return head[0].decode(), content

    def __del__(self) -> None:
        for pipe in (self.process.stdin, self.process.stdout):
            if pipe is not None:
                with suppress(OSError):   # the process has ended already
                    pipe.close()
        self.process.wait()


def object_of(root: Path, name: str) -> Optional[Tuple[str, bytes]]:
    """``(object id, content)`` of ``<commit>``, ``<commit>:<path>`` or an id; None when git has no such object or can't be run."""
    def ask() -> Optional[Tuple[str, bytes]]:
        try:
            return once_per_snapshot(("git objects", str(root)), lambda: Objects(root)).ask(name)
        except (OSError, ValueError):
            return None
    return once_per_snapshot(("git object", str(root), name), ask) if name.endswith("^{commit}") else ask()


def compared(root: Path, args: Sequence[str]) -> Optional[Dict[str, Tuple[Side, Side]]]:
    """``{path: (before, after)}`` of ``git diff --raw`` with these arguments; None when git can't answer."""
    done = subprocess.run(["git", "diff", "--raw", "--no-renames", "--abbrev=64", "-z", *args], cwd=root, capture_output=True)
    if done.returncode:
        return None
    parts = done.stdout.decode("utf-8", errors="surrogateescape").split("\0")
    out: Dict[str, Tuple[Side, Side]] = {}
    for head, path in zip(parts[::2], parts[1::2]):
        before, after, old, new, status = head[1:].split(" ")
        out[path] = (Side(UNMERGED if status == "U" or path in out else before, old), Side(after, new))
    return out


def left_to_git(found: Optional[Dict[str, Tuple[Side, Side]]]) -> bool:
    """Whether a comparison failed or holds a path only git itself can judge."""
    return found is None or any(side.mode in JUDGED_BY_GIT for pair in found.values() for side in pair)


def differs_from_head(root: Path, commit: str, head: str, paths: Sequence[str]) -> Optional[Dict[str, Side]]:
    """``{path: what the commit holds}`` for each path that is another at HEAD (both by their full ids); None when git has to judge. One answer is kept for each commit; when HEAD
    has moved it is corrected for the files changed between the two, so a new commit in the repository costs one comparison instead of one for each recorded result."""
    def work_out() -> Dict[str, object]:
        found = compared(root, [commit, head, "--", *paths])
        return {"head": head, "files": None if found is None or left_to_git(found) else {path: list(old) for path, (old, _) in found.items()}}

    def brought_to_head(held: Dict[str, object]) -> Dict[str, object]:
        if held["head"] == head:
            return held
        files, since = held["files"], str(held["head"])
        moved = once_per_snapshot(("between heads", str(root), since, head, tuple(paths)), lambda: compared(root, [since, head, "--", *paths]))
        if not isinstance(files, dict) or moved is None or left_to_git(moved):
            return work_out()
        now = dict(files)
        for path, (old, new) in moved.items():
            if path not in now:   # the commit has what the older HEAD had
                now[path] = list(old)
            elif now[path] == list(new):
                del now[path]
        return {"head": head, "files": now}
    held = kept_facts.kept("files of a commit that differ from HEAD", commit, work_out, [__file__], list(paths), renewed=brought_to_head)
    return None if held["files"] is None else {path: Side(*one) for path, one in held["files"].items()}


def content_id(root: Path, path: str) -> str:
    """The id git gives the content a file has now ('' when it can't say). ``path`` starts at the top of the repository, as git writes it."""
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=root, capture_output=True, text=True).stdout.strip()
    done = subprocess.run(["git", "hash-object", "--", path], cwd=top or root, capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 else ""


def is_shallow(root: Path) -> bool:
    return once_per_snapshot(("shallow clone", str(root)), lambda: subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=root, capture_output=True, text=True).stdout.strip() == "true")


def cannot_compare(root: Path, commit: str) -> str:
    """Why nobody can tell here whether the code changed since a commit this clone doesn't hold, and what to do about it."""
    if not re.fullmatch(r"[0-9a-f]{4,64}", commit):
        return f"{NOT_COMPARABLE}: {commit!r} is not the name of a commit, so run it again"
    if is_shallow(root):
        return f"{NOT_COMPARABLE}: its commit {commit} is not in this shallow clone, so get the full history ({FULL_HISTORY})"
    return f"{NOT_COMPARABLE}: its commit {commit} is not known here (a squash or a rebase replaces commits), so fetch the branch that has it, or run it again"


def changed_since(root: Path, commit: str, paths: Sequence[str]) -> Optional[List[str]]:
    """The tracked files under ``paths`` that differ between a commit and the working tree, a rename under both names, in git's order; None when the commit isn't
    known here. Within a snapshot it is the comparison of the commit with HEAD, corrected for the files changed since HEAD."""
    here = object_of(root, f"{commit}^{{commit}}") if HOLDING_SNAPSHOT[0] else None
    head = object_of(root, "HEAD^{commit}") if here else None
    listed = differs_from_head(root, here[0], head[0], paths) if here and head else None
    now = once_per_snapshot(("changed since HEAD", str(root), tuple(paths)), lambda: compared(root, ["HEAD", "--", *paths])) if listed is not None else None
    if listed is None or now is None or left_to_git(now):
        found = compared(root, [commit, "--", *paths])
        return None if found is None else list(found)
    names = {path for path in listed if path not in now}
    for path, (_, new) in now.items():
        if path not in listed or listed[path].mode != new.mode:   # the commit has what HEAD has, and that changed; or it has none, or another kind of file
            names.add(path)
        elif new.mode != ABSENT:
            blob = new.blob if new.blob.strip("0") else once_per_snapshot(("content id", str(root), path), lambda path=path: content_id(root, path))
            if blob != listed[path].blob:
                names.add(path)
    return sorted(names, key=lambda path: path.encode("utf-8", errors="surrogateescape"))
