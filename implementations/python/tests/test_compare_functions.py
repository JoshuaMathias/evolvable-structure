"""``esoi compare``: two functions of a person's own on their own table of examples, without a project and without a trace; and what ``--keep`` writes, which runs again when an example is added."""
import os
import subprocess
import sys

import pytest

CODE = '''"""Two ways to read a size."""


def by_word(text):
    if text == "broken":
        raise ValueError("can't read it")
    return {"small": "S", "medium": "M", "large": "L", "tiny": "S"}.get(text)


def by_letter(text):
    return text[:1].upper() if text[:1] in "sml" else ""


def by_two(text, unit):
    return text[:1].upper() + unit
'''
EXAMPLES = "text,size\nsmall,S\nmedium,M\nlarge,L\ntiny,S\nmiddling,M\nnone,\nsofa,\n"


class Folder:
    def __init__(self, root):
        self.root = root
        (root / "sizes.py").write_text(CODE, encoding="utf-8")
        (root / "examples.csv").write_text(EXAMPLES, encoding="utf-8")

    def esoi(self, *args):
        env = {k: v for k, v in os.environ.items() if k not in ("ESOI_ROOT", "PYTHONDONTWRITEBYTECODE")}
        done = subprocess.run([sys.executable, "-m", "esoi", *args], cwd=self.root, capture_output=True, text=True, env=env)
        assert "Traceback" not in done.stderr, done.stderr
        return done.returncode, done.stdout + done.stderr

    def compare(self, *more, functions=("sizes.py:by_word", "sizes.py:by_letter")):
        return self.esoi("compare", *functions, "--cases", "examples.csv", "--expected", "size", *more)

    def commit(self):
        for args in (["init", "-q"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "work"]):
            subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)


@pytest.fixture
def folder(tmp_path):
    return Folder(tmp_path)


def test_it_counts_right_wrong_and_empty_shows_every_difference_and_leaves_no_trace(folder):
    code, said = folder.compare()
    assert code == 0, said
    lines = [line.split() for line in said.splitlines()]
    assert ["right", "wrong", "empty"] in lines and ["by_word", "6", "0", "1"] in lines and ["by_letter", "5", "1", "1"] in lines, said
    assert "In 2 the size is empty: there, an empty answer is the right one" in said
    assert "They answer 3 of 7 differently" in said and all(word in said for word in ("tiny", "middling", "sofa")) and "medium " not in said.split("differently:")[1]
    assert "by_word does better on 2, by_letter on 1. by_word is ahead, but it may be chance" in said and "beat" not in said
    assert "--keep NAME" in said.splitlines()[-1]
    assert sorted(p.name for p in folder.root.rglob("*")) == ["examples.csv", "sizes.py"]      # not even bytecode


def test_a_clear_difference_is_said_as_sure_and_no_difference_as_none(folder):
    (folder.root / "examples.csv").write_text("text,size\n" + "".join(f"tiny,S\nsmall,S\n" for _ in range(8)), encoding="utf-8")
    code, said = folder.compare()
    assert code == 0 and "So by_word is better on examples like these" in said and "may be chance" not in said and "tiny (8)" in said
    code, said = folder.compare(functions=("sizes.py:by_word", "sizes.py:by_word"))
    assert "do equally well on every one of these examples" in said and "differently" not in said


def test_a_name_python_already_uses_is_refused_before_anything_is_written(folder):
    for name in ("sizes", "json"):
        code, said = folder.compare("--keep", name)
        assert code == 2 and f"--keep \"{name} compared\"" in said, said
    assert sorted(p.name for p in folder.root.rglob("*")) == ["examples.csv", "sizes.py"]


def test_kept_an_example_that_must_be_right_fails_the_run(folder):
    (folder.root / "examples.csv").write_text("text,size,gate\ntiny,S,\nmiddling,M,yes\nlarge,L,\n", encoding="utf-8")
    code, said = folder.compare("--keep", "size from text")
    assert code == 0 and "Kept as size-from-text" in said, said
    code, said = folder.esoi("run", "--stale", "--all")
    assert code == 1 and "middling" in said and "GATE FAILED" in said, said
    code, said = folder.esoi("leaderboard", "--strict")
    assert code == 1 and "GATE FAILED: middling" in said, said


def test_what_an_empty_answer_is_worth_decides_and_is_shown(folder):
    (folder.root / "examples.csv").write_text("text,size\nsofa,X\nstool,X\nmiddling,M\n", encoding="utf-8")
    code, said = folder.compare("--empty", "0.6")
    assert code == 0 and "score" in said and "0.600" in said and "0.333" in said and "an empty one 0.6" in said and "by_word is ahead" in said
    assert folder.compare("--empty", "2")[0] == 2


def test_an_error_in_a_function_counts_as_wrong_and_is_shown(folder):
    (folder.root / "examples.csv").write_text("text,size\nbroken,B\nsmall,S\n", encoding="utf-8")
    code, said = folder.compare()
    assert code == 0 and "ValueError: can't read it" in said and ["by_word", "1", "1", "0"] in [line.split() for line in said.splitlines()]


@pytest.mark.parametrize("functions, more, words", [
    (("sizes.py:by_word", "sizes.py:nothing"), (), "sizes.py has no function nothing"),
    (("nowhere.py:by_word",), (), "no file nowhere.py"),
    (("by_word",), (), "is not FILE.py:FUNCTION"),
    (("sizes.py:by_word",), ("--expected", "colour"), "has no column 'colour'; it has text, size"),
    (("sizes.py:by_word",), ("--cases", "nowhere.csv"), "no file nowhere.csv"),
    (("sizes.py:by_two",), (), "say which columns to give it"),
])
def test_what_is_missing_is_named_and_the_command_ends_with_2(folder, functions, more, words):
    code, said = folder.compare(*more, functions=functions)
    assert code == 2 and words in said, said


def test_the_columns_can_be_named_and_a_line_with_too_many_cells_is_refused(folder):
    (folder.root / "examples.csv").write_text("name,measure,size\nsmall,cm,Scm\nlarge,in,Lin\n", encoding="utf-8")
    code, said = folder.compare("--input", "name,measure", functions=("sizes.py:by_two",))
    assert code == 0 and ["by_two", "2", "0", "0"] in [line.split() for line in said.splitlines()], said
    (folder.root / "examples.csv").write_text("text,size\nsmall, rather,S\n", encoding="utf-8")
    code, said = folder.compare()
    assert code == 2 and "examples.csv, line 2" in said and "more cells than the header" in said


@pytest.mark.parametrize("empty", [(), ("--empty", "0.5")])
def test_kept_it_is_measured_again_when_an_example_is_added(folder, empty):
    folder.commit()
    code, said = folder.compare(*empty, "--keep", "size from text")
    assert code == 0 and "Kept as size-from-text, with by_word as the one in use" in said, said
    scorer = folder.root / "evaluation" / "components" / "size_from_text" / "score.py"
    assert len(scorer.read_text().splitlines()) == 7
    folder.commit()
    assert not subprocess.run(["git", "ls-files", ".esoi_cache"], cwd=folder.root, capture_output=True, text=True).stdout
    code, said = folder.esoi("leaderboard")
    assert code == 0 and "by-word is ahead of by-letter, but it may be chance" in said and "your own code calls it, and ESOI measures it" in said, said
    assert ("score 0.9" in said) == bool(empty)      # the number that decides is the number shown
    with open(folder.root / "examples.csv", "a", encoding="utf-8") as examples:
        examples.write("" .join(f"{word},{word[0].upper()}\n" for word in ("shorty", "mid", "lengthy")))
    code, said = folder.esoi("run", "--stale")
    assert code == 0 and "size_from_text/by-word: run and recorded" in said and "Ran 2 results in" in said, said
    assert "8/10" in said and "6/10" in said and "6/7" in said
    code, said = folder.esoi("select", "--promote", "size-from-text")
    assert code == 0 and "Your own code calls the function: change it there to the one of by-letter" in said, said
    assert folder.esoi("check")[0] == 0
    code, said = folder.compare("--keep", "size from text")
    assert code == 2 and "is there already" in said
