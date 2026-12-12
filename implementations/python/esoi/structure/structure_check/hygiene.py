"""Public-repo hygiene scan: find secrets, real machine paths, object ids and real addresses in text.

A repository that is open source must hold nothing private. ``scan_text`` finds the patterns in one text,
``scan_repo`` walks the files git knows about (tracked, or untracked and not ignored), ``scan_history`` reads every
line ever added in the git history, and the module runs as a command that exits 1 on any finding:

    esoi hygiene [--root .] [--staged] [--history]

Placeholders are not findings (``sk-ant-...``, ``/home/user/``, ``name@example.org``, a 40-hex commit id), so
documentation can show the SHAPE of a secret. Findings print the pattern name and a redacted snippet, never the
whole secret. A secret already committed must be rotated, not just removed: ``--history`` finds it.

The ``[hygiene]`` table of the configuration adds to the allowances: ``allow_email_domains``, ``allow_mailboxes``,
``allow_users`` (placeholder user names in paths), ``exclude`` (path prefixes not scanned) and ``accepted_commits`` (commits
already pushed whose ``--history`` findings a person reviewed and accepted, since pushed history is not rewritten: each an
abbreviated hash of at least 7 characters; a new commit is never covered, so a new leak is still found). Its ``patterns`` table
adds a repository's own secret shapes under their own names, so a finding says what kind of secret it is:

    [hygiene.patterns]
    acme-key = "acme_(?:live|test)_[A-Za-z0-9]{20,}"

Outside a git checkout the folder is walked (skipping caches and virtual environments); ``--staged`` and ``--history``
need git and say so.
"""
from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

from esoi.structure.intent_registry.tables import SKIP_DIRS

PLACEHOLDER_USERS = {"user", "you", "me", "name", "username", "someone", "example", "runner", "alice", "bob", "foo"}
ALLOWED_EMAIL_DOMAINS = ("localhost", "invalid", "test", "users.noreply.github.com")
PLACEHOLDER_DOMAIN_LABELS = {"example", "domain", "your-workspace", "your-org", "yourorg", "company", "x", "y", "z"}
ROLE_MAILBOXES = {"security", "conduct", "opensource", "noreply", "no-reply", "support", "info", "contact", "admin"}
MAX_BYTES = 2_000_000

PATTERNS: Dict[str, "re.Pattern[str]"] = {
    "anthropic-key": re.compile(r"sk-ant-[A-Za-z0-9_-]{10,}"),
    "openai-key": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{32,}"),
    "api-key": re.compile(r"(?<![\w/.=-])[a-z]{2,8}_[A-Za-z0-9]{24,}"),
    "aws-key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "github-token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    "bearer-token": re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{24,}"),
    "machine-path": re.compile(r"(?:/home/|/Users/)([A-Za-z0-9_.-]+)/|C:\\Users\\([A-Za-z0-9_.-]+)\\"),
    "object-id": re.compile(r"(?<![0-9A-Za-z_])[0-9a-f]{24}(?![0-9A-Za-z_])"),
    "email": re.compile(r"(?<![\w.+\\-])([A-Za-z0-9][A-Za-z0-9._%+-]*)@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,6})\b"),
}
# Patterns that span lines: a private key block with a real-length body (a header over a stub body is a fixture).
BLOCK_PATTERNS: Dict[str, "re.Pattern[str]"] = {
    "private-key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----(?:[A-Za-z0-9+/=]|\s|\\n){64,}-----END"),
}


@dataclass(frozen=True)
class Finding:
    """One hit: where, which pattern, and a redacted snippet."""
    path: str
    line: int
    pattern: str
    snippet: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.pattern}: {self.snippet}"


@dataclass(frozen=True)
class Allowances:
    """What counts as a placeholder, on top of the built-in lists."""
    email_domains: Sequence[str] = ()
    mailboxes: Sequence[str] = ()
    users: Sequence[str] = ()
    exclude: Sequence[str] = ()
    patterns: Dict[str, "re.Pattern[str]"] = field(default_factory=dict)   # the repository's own secret shapes, by name
    commits: Sequence[str] = ()   # accepted_commits: reviewed findings in history that cannot be rewritten


class HygieneError(RuntimeError):
    """The scan cannot run as asked (not a git checkout for ``--staged`` or ``--history``, a bad pattern)."""


def redact(hit: str) -> str:
    """Keep the first few characters so a human can find it, hide the rest."""
    return hit[:6] + "..." if len(hit) > 9 else hit


def email_placeholder(match: "re.Match[str]", allow: Allowances) -> bool:
    """Whether an email hit is a role mailbox, a placeholder domain or an allowed domain."""
    local, domain = match.group(1).lower(), match.group(2).lower()
    if local in ROLE_MAILBOXES | set(allow.mailboxes) or any(label in PLACEHOLDER_DOMAIN_LABELS for label in domain.split(".")):
        return True
    return any(domain == d or domain.endswith("." + d) for d in (*ALLOWED_EMAIL_DOMAINS, *allow.email_domains))


def is_placeholder(pattern: str, match: "re.Match[str]", allow: Allowances = Allowances()) -> bool:
    """Whether a pattern hit is a documented placeholder rather than the real thing."""
    if pattern == "machine-path":
        return (match.group(1) or match.group(2) or "").lower() in PLACEHOLDER_USERS | set(allow.users)
    if pattern == "email":
        return email_placeholder(match, allow)
    if pattern == "object-id":
        return len(set(match.group(0))) <= 3   # 000000000000000000000000 and similar fillers
    if pattern == "api-key":
        text = match.group(0)
        return not (any(c.isdigit() for c in text) and any(c.isalpha() for c in text.split("_", 1)[1]))
    return False


def line_findings(line: str, number: int, path: str, allow: Allowances) -> List[Finding]:
    """Every non-placeholder hit on one line."""
    found: List[Finding] = []
    named = [m.span() for rx in allow.patterns.values() for m in rx.finditer(line)]
    for name, rx in {**PATTERNS, **allow.patterns}.items():
        for match in rx.finditer(line):
            if reported(name, match, named, allow):
                found.append(Finding(path, number, name, redact(match.group(0))))
    return found


def reported(name: str, match, named: list, allow: Allowances) -> bool:
    """Whether a hit is a finding: not already named by the repository's own pattern, and not a placeholder."""
    if name == "api-key" and any(a < match.end() and match.start() < b for a, b in named):
        return False   # the repository's own pattern already names this secret
    return name in allow.patterns or not is_placeholder(name, match, allow)


def scan_text(text: str, path: str = "<text>", allow: Allowances = Allowances()) -> List[Finding]:
    """Every non-placeholder hit in ``text``, one Finding per hit."""
    found: List[Finding] = []
    for number, line in enumerate(text.splitlines(), 1):
        found += line_findings(line, number, path, allow)
    for name, rx in BLOCK_PATTERNS.items():
        for match in rx.finditer(text):
            found.append(Finding(path, text.count("\n", 0, match.start()) + 1, name, redact(match.group(0))))
    return found


def repo_files(root: Path, staged: bool = False) -> List[Path]:
    """Files git knows about under ``root``: the staged ones, or tracked plus untracked-not-ignored."""
    cmd = ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"] if staged else \
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"]
    try:
        done = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    except OSError:
        done = None
    if done is None or done.returncode != 0:
        if staged:
            raise HygieneError(f"{root} is not a git checkout (or git is missing), so there is nothing staged to scan; "
                               "run without --staged to scan the folder")
        return sorted(p for p in Path(root).rglob("*") if p.is_file() and not (set(p.relative_to(root).parts) & SKIP_DIRS))
    return sorted(p for p in (root / f for f in set(done.stdout.splitlines())) if p.is_file())


def scan_repo(root: Path, paths: Optional[Iterable[Path]] = None, staged: bool = False,
              allow: Allowances = Allowances()) -> List[Finding]:
    """Scan ``paths`` (default: every file git knows about under ``root``); binary and huge files are skipped."""
    findings: List[Finding] = []
    for path in (list(paths) if paths is not None else repo_files(root, staged)):
        rel = str(path.relative_to(root))
        if any(rel.startswith(prefix) for prefix in allow.exclude):
            continue
        try:
            if path.stat().st_size > MAX_BYTES:
                continue
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        findings.extend(scan_text(text, rel, allow))
    return findings


def history_text(root: Path) -> str:
    """The patch text of every commit on any branch, with its author and message."""
    try:
        done = subprocess.run(["git", "log", "--all", "-p", "--no-color", "--format=commit %H%n%an <%ae>%n%B"], cwd=root,
                              capture_output=True, text=True)
    except OSError:
        done = None
    if done is None or done.returncode != 0:
        raise HygieneError(f"{root} is not a git checkout with history (or git is missing), so --history has nothing "
                           "to scan")
    return done.stdout


def scan_history(root: Path, allow: Allowances = Allowances()) -> List[Finding]:
    """Every line added by any commit on any branch, plus commit authors and messages."""
    out = history_text(root)
    findings: List[Finding] = []
    commit, path, skip = "", "", False
    for line in out.splitlines():
        if line.startswith("commit "):
            full = line.split(" ", 1)[1].strip()
            commit, path = full[:10], "message"
            skip = any(len(c) >= 7 and full.startswith(c) for c in allow.commits)
        elif skip:
            continue
        elif line.startswith("+++ b/"):
            path = line[6:]
        elif line.startswith("+") and not line.startswith("+++"):
            findings.extend(Finding(f"{commit}:{path}", f.line, f.pattern, f.snippet) for f in scan_text(line[1:], path, allow))
        elif path == "message" or line.startswith(("Author", "Co-Authored")):
            findings.extend(Finding(f"{commit}:{path}", f.line, f.pattern, f.snippet) for f in scan_text(line, path, allow))
    return findings


def allowances_from(table: Dict) -> Allowances:
    patterns: Dict[str, "re.Pattern[str]"] = {}
    for name, source in (table.get("patterns") or {}).items():
        try:
            patterns[name] = re.compile(source)
        except (re.error, TypeError) as exc:
            raise HygieneError(f"[hygiene.patterns] {name!r} is not a regular expression ({exc})") from exc
    return Allowances(table.get("allow_email_domains", ()), table.get("allow_mailboxes", ()),
                      table.get("allow_users", ()), table.get("exclude", ()), patterns, table.get("accepted_commits", ()))


def run_cli(root: Path, staged: bool, history: bool, allow: Allowances, say=print) -> int:
    try:
        findings = scan_repo(root.resolve(), staged=staged, allow=allow)
        if history:
            findings += scan_history(root.resolve(), allow)
    except HygieneError as exc:
        say(f"esoi hygiene: {exc}")
        return 2
    for finding in findings:
        say(str(finding))
    say(f"hygiene scan: {'FAIL, ' + str(len(findings)) + ' finding(s)' if findings else 'clean'}")
    return 1 if findings else 0
