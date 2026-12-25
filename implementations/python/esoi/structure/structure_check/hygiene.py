"""Public-repo hygiene scan: find secrets, real machine paths, object ids and real addresses of known shapes in text.

A repository that is open source must hold nothing private. ``scan_text`` finds the patterns in one text,
``scan_repo`` walks the files git knows about (tracked, or untracked and not ignored), ``scan_history`` reads what
each commit ever added to each file, joined, so a key that spans lines is found too, and the module runs as a command
that exits 1 on any finding:

    esoi hygiene [--root .] [--staged] [--history]
    esoi hygiene --shapes      the shapes that are looked for (``checked_shapes`` in code)

A clean scan is no proof: only the listed shapes are looked for, and a secret of any other shape (a password in a sentence, a
bare random string, a file in an archive) is not seen. A dedicated scanner such as gitleaks knows many more. A file that is not
text, can't be read or is over ``MAX_BYTES`` is not scanned, and the verdict gives the number of those files and their names.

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

import os
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Optional, Sequence, Tuple

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry.tables import SKIP_DIRS

PLACEHOLDER_USERS = {"user", "you", "me", "name", "username", "someone", "example", "runner", "alice", "bob", "foo"}
ALLOWED_EMAIL_DOMAINS = ("localhost", "invalid", "test", "users.noreply.github.com")
PLACEHOLDER_DOMAIN_LABELS = {"example", "domain", "your-workspace", "your-org", "yourorg", "company", "x", "y", "z"}
ROLE_MAILBOXES = {"security", "conduct", "opensource", "noreply", "no-reply", "support", "info", "contact", "admin"}
PART_BYTES = 2_000_000      # a larger file is scanned in parts of about this size
MAX_BYTES = 200_000_000     # a file over this is not scanned, and is reported
OVERLAP_LINES = 200         # lines read again at the start of the next part, so a key across two parts is found
NAMES_SHOWN = 20
PLACEHOLDER_VALUE = re.compile(r"example|placeholder|changeme|change-me|password|passwd|redacted|dummy|sample|your[-_ ]|<|\{|\$|%[(s]|\.\.\.|\*\*|xxx", re.IGNORECASE)

# Each shape: what it is, in words a person reads, and the pattern.
SHAPES: Dict[str, Tuple[str, str]] = {
    "anthropic-key": ("Anthropic API key (sk-ant-)", r"sk-ant-[A-Za-z0-9_-]{10,}"),
    "openai-key": ("OpenAI API key (sk-, sk-proj-)", r"\bsk-(?:[A-Za-z0-9]{32,}|(?:proj|svcacct|admin)-[A-Za-z0-9_-]{32,})"),
    "stripe-key": ("Stripe live secret or restricted key (sk_live_, rk_live_; test keys are not reported)", r"\b[sr]k_live_[A-Za-z0-9]{16,}"),
    "api-key": ("a short lower-case prefix, an underscore and 24 or more letters and digits", r"(?<![\w/.=-])[a-z]{2,8}_[A-Za-z0-9]{24,}"),
    "aws-key": ("AWS access key id (AKIA, ASIA)", r"\bA(?:KIA|SIA)[0-9A-Z]{16}\b"),
    "aws-secret-key": ("AWS secret access key, where its name (secret key, secret access key) stands before it",
                       r"(?i:secret_?-?(?:access_?-?)?key)[\"']?\s*(?:=>|[:=])\s*[\"']?([A-Za-z0-9/+]{40})(?![A-Za-z0-9/+=])"),
    "github-token": ("GitHub token (ghp_, gho_, ghu_, ghs_, ghr_, github_pat_)", r"\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{40,}"),
    "slack-token": ("Slack token (xoxb-, xoxp- and the like, xapp-)", r"\b(?:xox[abeoprs]|xapp)-(?=[A-Za-z-]*[0-9])[A-Za-z0-9-]{20,}"),
    "google-key": ("Google API key (AIza)", r"\bAIza[A-Za-z0-9_-]{35}(?![A-Za-z0-9_-])"),
    "bearer-token": ("an Authorization bearer token of 24 or more characters", r"\bBearer\s+[A-Za-z0-9._~+/=-]{24,}"),
    "quoted-password": ("a quoted value of 8 or more characters with a letter and a digit, no space, set to a name that ends in password, passwd, passphrase or pwd",
                        r"(?i:password|passwd|passphrase|pwd)[\"']?\s*(?:=>|:=|[:=])\s*([\"'])((?=[^\"'\s]*[A-Za-z])(?=[^\"'\s]*[0-9])[^\"'\s]{8,200})\1"),
    "machine-path": ("a path in a real person's home folder", r"(?:/home/|/Users/)([A-Za-z0-9_.-]+)/|C:\\Users\\([A-Za-z0-9_.-]+)\\"),
    "object-id": ("a database object id (24 hexadecimal characters)", r"(?<![0-9A-Za-z_])[0-9a-f]{24}(?![0-9A-Za-z_])"),
    "email": ("a real email address", r"(?<![\w.+\\-])([A-Za-z0-9][A-Za-z0-9._%+-]*)@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,6})\b"),
}
# Shapes that span lines: a private key block with a real-length body (a header over a stub body is a fixture).
BLOCK_SHAPES: Dict[str, Tuple[str, str]] = {
    "private-key": ("a private key block (PEM, OpenSSH or PGP) with a body",
                    r"-----BEGIN [A-Z ]*PRIVATE KEY(?: BLOCK)?-----(?:\s|\\n)*(?:[A-Za-z-]+: [^\n]{0,200}\n)*(?:[A-Za-z0-9+/=]|\s|\\n){64,}-----END"),
}
PATTERNS: Dict[str, "re.Pattern[str]"] = {name: re.compile(source) for name, (_, source) in SHAPES.items()}
BLOCK_PATTERNS: Dict[str, "re.Pattern[str]"] = {name: re.compile(source) for name, (_, source) in BLOCK_SHAPES.items()}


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
class Unscanned:
    """A file the scan did not read, and why."""
    path: str
    why: str

    def __str__(self) -> str:
        return f"{self.path} ({self.why})"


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
    if pattern in ("aws-key", "aws-secret-key"):
        return "EXAMPLE" in match.group(0)   # the keys of Amazon's own documentation
    if pattern == "quoted-password":
        return bool(PLACEHOLDER_VALUE.search(match.group(2)))
    if pattern == "api-key":
        text = match.group(0)
        return not (any(c.isdigit() for c in text) and any(c.isalpha() for c in text.split("_", 1)[1]))
    return False


def line_findings(line: str, number: int, path: str, allow: Allowances) -> List[Finding]:
    """Every non-placeholder hit on one line."""
    found: List[Finding] = []
    named = [m.span() for rx in (*allow.patterns.values(), PATTERNS["github-token"]) for m in rx.finditer(line)]
    for name, rx in {**PATTERNS, **allow.patterns}.items():
        for match in rx.finditer(line):
            if reported(name, match, named, allow):
                found.append(Finding(path, number, name, redact(match.group(0))))
    return found


def reported(name: str, match, named: list, allow: Allowances) -> bool:
    """Whether a hit is a finding: not already named by the repository's own pattern or as a GitHub token, and not a placeholder."""
    if name == "api-key" and any(a < match.end() and match.start() < b for a, b in named):
        return False   # another pattern already names this secret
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
    cmd = ["git", "-c", "core.fsmonitor=false", "diff", "--cached", "--name-only", "--relative", "--diff-filter=ACMR", "-z"] if staged else \
        ["git", "-c", "core.fsmonitor=false", "ls-files", "--cached", "--others", "--exclude-standard", "-z"]   # -z: a name with an accent is not quoted
    try:
        done = subprocess.run(cmd, cwd=root, capture_output=True)
    except OSError:
        done = None
    if done is None or done.returncode != 0:
        if staged:
            raise HygieneError(f"{root} is not a git checkout (or git is missing), so there is nothing staged to scan; "
                               "run without --staged to scan the folder")
        return sorted(p for p in Path(root).rglob("*") if p.is_file() and not (set(p.relative_to(root).parts) & SKIP_DIRS))
    return sorted(p for p in (root / f for f in {os.fsdecode(name) for name in done.stdout.split(b"\0") if name}) if p.is_file())


def parts_of(path: Path) -> Iterator[Tuple[int, str]]:
    """``(number of the first line, text)`` for a file in parts of whole lines, each starting with the last lines of the one before."""
    first, kept = 1, []
    with path.open("rb") as handle:
        while lines := handle.readlines(PART_BYTES):
            yield first, b"".join(kept + lines).decode("utf-8", errors="replace")
            held = kept + lines
            kept = held[-OVERLAP_LINES:]
            while kept and sum(map(len, kept)) >= PART_BYTES:   # very long lines: fewer of them are read again
                kept = kept[1:]
            first += len(held) - len(kept)


def scan_file(path: Path, rel: str, allow: Allowances) -> List[Finding]:
    """Every finding in one text file. A character that is not UTF-8 is read as a mark, so the rest of the file is still scanned."""
    found: List[Finding] = []
    earlier: set = set()   # a finding in the lines two parts share counts once
    for first, text in parts_of(path):
        mine = [Finding(f.path, f.line + first - 1, f.pattern, f.snippet) for f in scan_text(text, rel, allow)]
        found += [f for f in mine if f not in earlier]
        earlier = set(mine)
    return found


def why_unscanned(path: Path) -> str:
    """Why a file cannot be scanned as text, or an empty string."""
    try:
        size = path.stat().st_size
        with path.open("rb") as handle:
            start = handle.read(8000)
    except OSError as error:
        return f"cannot be read: {error.strerror or type(error).__name__}"
    if b"\0" in start:
        return "not text"
    return f"over {MAX_BYTES // 1_000_000} MB" if size > MAX_BYTES else ""


def scan_repo(root: Path, paths: Optional[Iterable[Path]] = None, staged: bool = False,
              allow: Allowances = Allowances(), unscanned: Optional[List[Unscanned]] = None) -> List[Finding]:
    """Scan ``paths`` (default: every file git knows about under ``root``). Each file that was not read is added to ``unscanned``."""
    findings: List[Finding] = []
    skipped = unscanned if unscanned is not None else []
    for path in (list(paths) if paths is not None else repo_files(root, staged)):
        rel = str(path.relative_to(root))
        why = "excluded in the configuration" if any(rel.startswith(prefix) for prefix in allow.exclude) else why_unscanned(path)
        if why:
            skipped.append(Unscanned(rel, why))
        else:
            findings.extend(scan_file(path, rel, allow))
    return findings


MARK = "\0"   # starts the line that names a commit, and is alone on the line after its message: no line of a patch or a message can hold it
HISTORY = ["git", "-c", "core.quotepath=off", "-c", "core.fsmonitor=false", "log", "--all", "-p", "-c", "--no-color", "--no-ext-diff", "--no-textconv",
           "--src-prefix=a/", "--dst-prefix=b/", "--format=%x00%H%n%an <%ae>%n%cn <%ce>%n%B%x00"]


def history_lines(root: Path) -> Iterator[str]:
    """The lines of the patch of every commit on any branch (a merge shows what it changed itself), with its people and message, read as git writes them."""
    problem = f"{root} is not a git checkout with history (or git is missing), so --history has nothing to scan"
    try:
        process = subprocess.Popen(HISTORY, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except OSError as error:
        raise HygieneError(problem) from error
    with process:
        for line in process.stdout:
            yield line.decode("utf-8", errors="replace").rstrip("\n")
    if process.returncode:
        raise HygieneError(problem)


def patch_path(line: str) -> str:
    """The file a ``+++ b/...`` line names (git quotes a name that holds a quote or a tab)."""
    return line[4:].strip('"').removeprefix("b/").rstrip("\t")


def added_texts(lines: Iterable[str], skipped: List[Unscanned]) -> Iterator[Tuple[str, str, str]]:
    """``(commit, file or "message", text)`` for what each commit added to each file, its lines joined, and for its people and message."""
    commit, path, held = "", "", []
    width = 0   # the columns of + and - before a line of a hunk: one, or one for each parent of a merge; 0 outside a hunk
    for line in lines:
        if line.startswith(MARK) or (path != "message" and line.startswith("diff --")):   # a line of a hunk starts with +, - or a space
            yield commit, path, "\n".join(held)
            held, width, path = [], 0, ""
            if line.strip(MARK):
                commit, path = (line[1:].strip(), "message") if line.startswith(MARK) else (commit, "")
        elif path == "message":
            held.append(line)
        elif line.startswith("@@"):
            width = len(line) - len(line.lstrip("@")) - 1
        elif width and "+" in line[:width]:
            held.append(line[width:])
        elif not width and line.startswith("+++ "):
            path = patch_path(line)
        elif not width and line.startswith("Binary files "):
            skipped.append(Unscanned(f"{commit[:10]}:{line[13:].removesuffix(' differ').split(' and ')[-1].removeprefix('b/')}", "not text"))
    yield commit, path, "\n".join(held)


def scan_history(root: Path, allow: Allowances = Allowances(), unscanned: Optional[List[Unscanned]] = None) -> List[Finding]:
    """Everything any commit on any branch added, file by file so a key that spans lines is found, plus commit authors and messages.
    A finding's line counts the lines the commit added to that file. A file git holds as binary is added to ``unscanned``."""
    findings: List[Finding] = []
    skipped = unscanned if unscanned is not None else []
    for commit, path, text in added_texts(history_lines(root), skipped):
        if text and not any(len(c) >= 7 and commit.startswith(c) for c in allow.commits):
            findings.extend(Finding(f"{commit[:10]}:{path}", f.line, f.pattern, f.snippet) for f in scan_text(text, path, allow))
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


def checked_shapes(allow: Allowances = Allowances()) -> Dict[str, str]:
    """Each shape the scan looks for, by name, with what it is in words; the repository's own patterns last."""
    built_in = {name: words for name, (words, _) in {**SHAPES, **BLOCK_SHAPES}.items()}
    return {**built_in, **{name: "this repository's own pattern" for name in allow.patterns}}


def say_shapes(allow: Allowances, say=print) -> int:
    """``esoi hygiene --shapes``: one line per shape."""
    for name, words in checked_shapes(allow).items():
        say(f"{name}: {words}")
    return 0


def unscanned_lines(unscanned: Sequence[Unscanned]) -> List[str]:
    """The names of the files that were not scanned, at most ``NAMES_SHOWN`` of them."""
    more = len(unscanned) - NAMES_SHOWN
    return [f"not scanned: {one}" for one in unscanned[:NAMES_SHOWN]] + ([f"not scanned: and {more} more"] if more > 0 else [])


def run_cli(root: Path, staged: bool, history: bool, allow: Allowances, say=print) -> int:
    """Scan, print each finding, what was not scanned and what was looked for, then the verdict: 1 on any finding, 2 when it cannot run."""
    unscanned: List[Unscanned] = []
    try:
        findings = scan_repo(root.resolve(), staged=staged, allow=allow, unscanned=unscanned)
        if history:
            findings += scan_history(root.resolve(), allow, unscanned)
    except HygieneError as exc:
        say(failure(f"{exc}"))
        return 2
    for finding in findings:
        say(str(finding))
    for line in unscanned_lines(unscanned):
        say(line)
    say(f"Looked for: {', '.join(checked_shapes(allow))} (`esoi hygiene --shapes` describes each)")
    say("A clean scan is no proof that nothing private is here: a dedicated scanner such as gitleaks knows many more shapes")
    verdict = f"FAIL, {amount(len(findings), 'finding')}" if findings else "clean"
    say(f"Hygiene scan: {verdict}" + (f", {len(unscanned)} file{'s' if len(unscanned) > 1 else ''} not scanned" if unscanned else ""))
    return 1 if findings else 0
