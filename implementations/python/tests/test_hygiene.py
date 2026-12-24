"""The public-repository hygiene scan."""
import subprocess

import pytest

from esoi.structure.structure_check import hygiene


def texts(text):
    return [f.pattern for f in hygiene.scan_text(text)]


def test_real_looking_secrets_are_found_and_redacted():
    key = "sk-ant-" + "a1b2c3d4e5f6a7b8"
    found = hygiene.scan_text(f"token = {key}")
    assert [f.pattern for f in found] == ["anthropic-key"] and key not in str(found[0])
    assert texts("AKIA" + "ABCDEFGHIJKLMNOP") == ["aws-key"]
    assert texts("ghp_" + "a" * 36) == ["github-token"]
    assert texts("Authorization: Bearer " + "x" * 30) == ["bearer-token"]
    assert texts("id " + "0123456789abcdef" + "01234567") == ["object-id"]
    assert texts("see /home" + "/realperson/project/x.py") == ["machine-path"]
    assert texts("write to person" + "@company-name.org") == ["email"]


def test_placeholders_are_not_findings():
    assert texts("sk-ant-... and /home/user/x and name@example.org and 000000000000000000000000") == []
    assert texts("security@somewhere.org, noreply@somewhere.org") == []
    assert texts("commit 61d93e6e4eb09ae926b23ee704c91912cefbc331") == []
    assert texts("snake_case_identifier_that_is_quite_long_indeed_yes") == []


def test_allowances_extend_the_placeholders():
    allow = hygiene.Allowances(email_domains=["corp.test"], users=["ci"], mailboxes=["team"])
    assert hygiene.scan_text("a" + "@corp.test /home" + "/ci/x team" + "@other.org", allow=allow) == []


def test_a_private_key_block_with_a_body_is_found():
    body = "A" * 80
    assert texts(f"-----BEGIN RSA PRIVATE KEY-----\n{body}\n-----END RSA PRIVATE KEY-----") == ["private-key"]
    assert texts("-----BEGIN RSA PRIVATE KEY-----\nstub\n-----END RSA PRIVATE KEY-----") == []


def git(root, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=root, check=True, capture_output=True)


def test_scan_repo_staged_exclude_and_history(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "clean.txt").write_text("fine\n")
    (tmp_path / "leak.txt").write_text("path /home" + "/realperson/x\n")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "init")
    assert [f.path for f in hygiene.scan_repo(tmp_path)] == ["leak.txt"]
    assert hygiene.scan_repo(tmp_path, allow=hygiene.Allowances(exclude=["leak"])) == []
    (tmp_path / "leak.txt").write_text("gone\n")
    git(tmp_path, "commit", "-q", "-am", "remove")
    assert hygiene.scan_repo(tmp_path) == []
    assert any(f.pattern == "machine-path" for f in hygiene.scan_history(tmp_path))
    (tmp_path / "new.txt").write_text("a" + "@b-company.org\n")
    git(tmp_path, "add", "new.txt")
    assert [f.path for f in hygiene.scan_repo(tmp_path, staged=True)] == ["new.txt"]


def test_run_cli_exit_codes(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "a.txt").write_text("fine\n")
    git(tmp_path, "add", "-A")
    lines = []
    assert hygiene.run_cli(tmp_path, False, False, hygiene.Allowances(), lines.append) == 0 and lines[-1] == "hygiene scan: clean"
    assert any("quoted-password" in line and "--shapes" in line for line in lines) and any("no proof" in line and "gitleaks" in line for line in lines)
    (tmp_path / "b.txt").write_text("/home" + "/realperson/x\n")
    assert hygiene.run_cli(tmp_path, False, False, hygiene.Allowances(), lines.append) == 1


def test_a_repository_names_its_own_secret_shapes(tmp_path):
    secret = "acme_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3"
    own = hygiene.allowances_from({"patterns": {"acme-key": "acme_[A-Za-z0-9]{20,}"}})
    found = hygiene.scan_text(f"key = {secret}", allow=own)
    assert [f.pattern for f in found] == ["acme-key"]   # named once, not also as the generic api-key
    assert [f.pattern for f in hygiene.scan_text(f"key = {secret}")] == ["api-key"]
    assert hygiene.scan_text("acme_ is a prefix", allow=own) == []
    with pytest.raises(hygiene.HygieneError, match="acme"):
        hygiene.allowances_from({"patterns": {"acme": "("}})


def test_outside_git_the_folder_is_walked_and_staged_or_history_say_why(tmp_path):
    (tmp_path / "leak.txt").write_text("/home" + "/realperson/x\n")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "skipped.txt").write_text("/home" + "/realperson/y\n")
    assert [f.path for f in hygiene.scan_repo(tmp_path)] == ["leak.txt"]
    lines = []
    assert hygiene.run_cli(tmp_path, False, False, hygiene.Allowances(), lines.append) == 1
    assert hygiene.run_cli(tmp_path, True, False, hygiene.Allowances(), lines.append) == 2 and "not a git checkout" in lines[-1]
    assert hygiene.run_cli(tmp_path, False, True, hygiene.Allowances(), lines.append) == 2 and "--history" in lines[-1]


def test_accepted_commits_cover_only_the_reviewed_commits_in_history(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "leak.txt").write_text("path /home" + "/realperson/x\n")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "first")
    first = subprocess.run(["git", "rev-parse", "HEAD"], cwd=tmp_path, capture_output=True, text=True).stdout.strip()
    accepted = hygiene.allowances_from({"accepted_commits": [first[:8]]})
    assert hygiene.scan_history(tmp_path, accepted) == []
    assert hygiene.scan_history(tmp_path, hygiene.allowances_from({"accepted_commits": [first[:5]]}))   # too short to name one commit
    (tmp_path / "later.txt").write_text("path /home" + "/otherperson/y\n")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "second")
    assert [f.snippet for f in hygiene.scan_history(tmp_path, accepted) if f.pattern == "machine-path"]   # a new commit is still scanned


LETTERS = "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8s9T0"   # 40 characters; every token below is put together when the test runs


def private_key(kind="RSA "):
    body = "\n".join((LETTERS * 2)[at:at + 64] for at in range(12))
    return f"-----BEGIN {kind}PRIVATE" + f" KEY-----\n{body}\n-----END {kind}PRIVATE" + " KEY-----\n"


def commit(root, message, *paths):
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", message)


@pytest.mark.parametrize("text, shape", [
    ("sk_" + "live_" + LETTERS[:24], "stripe-key"),
    ("github_" + "pat_" + LETTERS[:22] + "_" + LETTERS, "github-token"),
    ("gh" + "p_" + LETTERS[:36], "github-token"),
    ("xo" + "xb-123456789012-123456789012-" + LETTERS[:24], "slack-token"),
    ("AI" + "za" + LETTERS[:35], "google-key"),
    ("AS" + "IA" + "ABCDEFGHIJKLMNOP", "aws-key"),
    ("aws_secret_access_" + "key = " + LETTERS, "aws-secret-key"),
    ('"SecretAccess' + 'Key": "' + LETTERS + '"', "aws-secret-key"),
    ("sk-" + "proj-" + LETTERS[:20] + "_" + LETTERS[:20], "openai-key"),
    ("db_pass" + "word = 'hunter2hunter'", "quoted-password"),
    ('"pass' + 'word": "' + LETTERS[:12] + '"', "quoted-password"),
])
def test_common_token_shapes_are_found_once_and_redacted(text, shape):
    found = hygiene.scan_text(text)
    assert [f.pattern for f in found] == [shape] and text not in str(found[0])


@pytest.mark.parametrize("text", [
    "password = os.environ['DB_1']", "password: 'your-password-1'", 'password = "${DB_PASS1}"', 'password="<password1>"', 'password = "required"',
    'password = "a sentence with 2 numbers"', "secret_key = settings.key", "xoxb-your-token-goes-right-here", "sk_" + "test_" + LETTERS[:24], "AIza and sk_live_ are prefixes",
    "AK" + "IAIOSFODNN7" + "EXAMPLE",
])
def test_talk_about_secrets_is_not_a_finding(text):
    assert texts(text) == []


def test_history_finds_a_key_of_many_lines_that_was_deleted_later(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "id_rsa").write_text(private_key())
    (tmp_path / "caf\u00e9.txt").write_bytes("caf\u00e9 ".encode("latin-1") + ("gh" + "p_" + LETTERS[:36]).encode())   # not UTF-8, in name and text
    assert {f.pattern for f in hygiene.scan_repo(tmp_path)} == {"private-key", "github-token"}
    commit(tmp_path, "one")
    (tmp_path / "id_rsa").unlink()
    (tmp_path / "caf\u00e9.txt").unlink()
    (tmp_path / "other.txt").write_text("fine\n")
    commit(tmp_path, "two")
    assert hygiene.scan_repo(tmp_path) == []
    assert sorted((f.path.split(":")[1], f.pattern) for f in hygiene.scan_history(tmp_path)) == [("caf\u00e9.txt", "github-token"), ("id_rsa", "private-key")]


def test_two_files_of_one_commit_are_not_read_as_one(tmp_path):
    git(tmp_path, "init", "-q")
    head, tail = private_key().split("\n", 1)
    (tmp_path / "a.txt").write_text(head + "\n")
    (tmp_path / "b.txt").write_text(tail)
    commit(tmp_path, "one")
    assert hygiene.scan_history(tmp_path) == []


def test_history_reads_messages_merges_and_lines_that_look_like_a_patch(tmp_path):
    git(tmp_path, "init", "-q", "-b", "main")
    token = "gh" + "p_" + LETTERS[:36]
    (tmp_path / "a.txt").write_text("one\n")
    commit(tmp_path, f"first\n\ndiff --git a/x b/x\n+++ b/x\ncommit 1234567\n{token}")
    git(tmp_path, "checkout", "-q", "-b", "side")
    (tmp_path / "a.txt").write_text("side\n")
    commit(tmp_path, "side")
    git(tmp_path, "checkout", "-q", "main")
    (tmp_path / "a.txt").write_text("main\n")
    commit(tmp_path, "main")
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "merge", "-q", "side"], cwd=tmp_path, capture_output=True)
    (tmp_path / "a.txt").write_text(f"both\n{token}\n")   # written while resolving the merge, in neither parent
    commit(tmp_path, "merged")
    (tmp_path / "a.txt").write_text(f"both\n++ b/{token}\n")
    commit(tmp_path, "last")
    assert [f.path.split(":")[1] for f in hygiene.scan_history(tmp_path)] == ["a.txt", "a.txt", "message"]


def test_a_big_file_is_scanned_in_parts_and_a_key_across_two_parts_is_found_once(tmp_path, monkeypatch):
    monkeypatch.setattr(hygiene, "PART_BYTES", 5000)
    lines = ["insert into t values (1);"] * 190
    (tmp_path / "big.sql").write_text("\n".join(lines) + "\n" + private_key() + "\n".join(lines * 3) + "\n" + "gh" + "p_" + LETTERS[:36] + "\n")
    assert [(f.pattern, f.line) for f in hygiene.scan_repo(tmp_path)] == [("private-key", 191), ("github-token", 191 + 14 + 570)]


def test_files_that_are_not_scanned_are_counted_and_named(tmp_path, monkeypatch):
    git(tmp_path, "init", "-q")
    (tmp_path / "picture.bin").write_bytes(b"\x00\x01\xff" * 50)
    (tmp_path / "vendored").mkdir()
    (tmp_path / "vendored" / "a.txt").write_text("fine\n")
    monkeypatch.setattr(hygiene, "MAX_BYTES", 1000)
    (tmp_path / "huge.txt").write_text("fine\n" * 1000)
    commit(tmp_path, "one")
    lines = []
    assert hygiene.run_cli(tmp_path, False, True, hygiene.Allowances(exclude=["vendored/"]), lines.append) == 0
    assert lines[-1] == "hygiene scan: clean, 4 files not scanned"
    named = "\n".join(line for line in lines if line.startswith("not scanned"))
    assert "picture.bin (not text)" in named and "huge.txt (over" in named and "vendored/a.txt (excluded" in named and ":picture.bin (not text)" in named


def test_the_shapes_are_listed_with_the_repositorys_own():
    lines = []
    own = hygiene.allowances_from({"patterns": {"acme-key": "acme_[A-Za-z0-9]{20,}"}})
    assert hygiene.say_shapes(own, lines.append) == 0
    assert {line.split(":")[0] for line in lines} == {*hygiene.PATTERNS, *hygiene.BLOCK_PATTERNS, "acme-key"}
