"""`docs/how-to/stop-using-esoi.md` says how to take out what somebody said: here its steps are done, in a project with git, and nothing of it is left."""
import json
import shutil
import subprocess

from esoi import __main__ as cli

SAID = "We want bread in the afternoon too. We could bake a second time at noon, as Oda told us the quillwort rule."
FORM = {"said": SAID, "answers": [
    {"about": "intent", "field": "name", "answer": "Bread in the afternoon", "origin": "stated", "words": "bread in the afternoon"},
    {"about": "intent", "field": "vision_statement", "answer": "There is fresh bread in the afternoon", "origin": "stated", "words": "We want bread in the afternoon too"},
    {"about": "solution", "answer": "Bake a second time at noon", "origin": "stated", "words": "bake a second time at noon, as Oda told us the quillwort rule",
     "new": {"name": "Bake twice a day", "purpose": "Bread is fresh twice"}}], "choose": ["Bake a second time at noon"], "reason": "Oda told us the quillwort rule"}


def holding(root):
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file() and b"quillwort" in path.read_bytes().lower())


def test_the_steps_of_the_page_leave_nothing_of_the_words(tmp_path, monkeypatch):
    def git(*words):
        return subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.org", *words], cwd=tmp_path, check=True, capture_output=True, text=True).stdout

    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("ESOI_ROOT", raising=False)
    assert cli.main(["init"]) == 0
    git("init", "-q")
    (tmp_path / "said.json").write_text(json.dumps(FORM), encoding="utf-8")
    assert cli.main(["answer", "--new", "--from", "said.json", "--apply"]) == 0
    (tmp_path / "said.json").unlink()
    git("add", ".")
    git("commit", "-qm", "One")
    held = holding(tmp_path)
    assert any(name.startswith("esoi/interactions/") for name in held) and "esoi/applied_solutions.csv" in held

    shutil.rmtree(tmp_path / "esoi" / "interactions")
    for name in held:
        if name.endswith(".csv"):
            path = tmp_path / name
            path.write_text(path.read_text(encoding="utf-8").replace("Oda told us the quillwort rule", "Taken out"), encoding="utf-8")
    cli.main(["check", "--write-docs"])
    assert holding(tmp_path) == [] and git("log", "--oneline", "-S", "quillwort")      # the files are clean, the old version isn't

    shutil.rmtree(tmp_path / ".git")
    git("init", "-q")
    git("add", ".")
    git("commit", "-qm", "Start again")
    assert not git("log", "--oneline", "-S", "quillwort") and cli.main(["check"]) == 0 and cli.main(["next"]) == 0
