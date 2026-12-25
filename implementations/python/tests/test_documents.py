"""What the documents say about the program is held to the program: one test for each kind of statement, over every page, so that the next slip is caught before a reader meets it."""
from __future__ import annotations

import argparse
import ast
import contextlib
import csv
import hashlib
import importlib
import io
import json
import re
import shlex
import subprocess
import sys
import textwrap
import tomllib
import warnings
from functools import cache
from pathlib import Path

import esoi
from esoi.__main__ import build_parser
from esoi.standards.the_standard import docs

ROOT = Path(__file__).resolve().parents[3]
PACKAGE = Path(esoi.__file__).parent
COMMAND = (sys.executable, "-m", "esoi")
TRACKED = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")[:-1]
OF_THE_READER = ("proj/", "demo/", "src/", "mypackage/", ".esoi/", ".esoi_cache/", ".github/workflows/check.yml", "esoi/evidence.csv", "esoi/flow.json",
                 "evaluation/components/test_components.py", "evaluation/components/keep_more/")     # files a page tells about in the reader's own project
FROM_THE_SKILL = ("skill/", "implementations/python/esoi/data/skill/", "docs/reference/templates/", "docs/explanation/from-the-skill.md", "docs/reference/field-examples.md")
OLD_NAMES = "docs/how-to/migrate-from-0.x.md"     # its left column names what no longer exists
STUDIES = ("docs/explanation/what-is-esoi.md", "research/README.md")
ENTRANCES = ("docs/how-to/apply-by-hand.md", "docs/how-to/choose-what-comes-first.md", "docs/how-to/start-with-one-team.md", "docs/how-to/help-someone-see-what-to-do-next.md", "docs/how-to/work-for-somebody.md")


@cache
def read(page: str) -> str:
    return (ROOT / page).read_text(encoding="utf-8")


def pages() -> list[str]:
    """Every page a person is sent to; the copies of the skill are written elsewhere, and what a release said then stays as it was."""
    named = {"README.md", "CONTRIBUTING.md", "SECURITY.md", "CLAUDE.md", "implementations/python/README.md"}
    return [p for p in TRACKED if p.endswith(".md") and (p in named or p.startswith(("docs/", "research/", "examples/", "implementations/python/docs/"))) and (ROOT / p).is_file()]


def fences(text: str, *languages: str) -> list[str]:
    return [body for language, body in re.findall(r"^ *```(\w*)[^\n]*\n(.*?)^ *```", text, re.S | re.M) if language in languages]


def prose(text: str) -> str:
    return re.sub(r"^ *```.*?^ *```", "", text, flags=re.S | re.M)


def resolves(name: str) -> bool:
    """Whether a dotted name leads to a module or something in it."""
    parts = name.split(".")
    for end in range(len(parts), 0, -1):
        try:
            found = importlib.import_module(".".join(parts[:end]))
        except ImportError:
            continue
        for part in parts[end:]:
            if not hasattr(found, part):
                return False
            found = getattr(found, part)
        return True
    return False


@cache
def commands() -> argparse.ArgumentParser:
    return build_parser()


def options_of(words: list[str]) -> tuple[str, set[str]]:
    """``(what is wrong with the command itself, the options it knows)``; the options of a command within a command count when it is named."""
    choices = next(a for a in commands()._actions if a.dest == "cmd").choices
    if words[0] not in choices:
        return f"there is no command {words[0]}", set()
    known = {option for action in choices[words[0]]._actions for option in action.option_strings}
    for action in choices[words[0]]._actions:
        for name, inner in (action.choices.items() if isinstance(action.choices, dict) else ()):
            if name in words:
                known |= {option for a in inner._actions for option in a.option_strings}
    return "", known


def wrong_with(command: str) -> str:
    """What a reader who types this command would be told, or nothing. In a page a command may be a pattern (`[--json]`, `a|b`), so only its names are held to the program."""
    plain = re.sub(r'"[^"]*"' + r"|'[^']*'", "TEXT", command.replace("\\|", "|")).split(";")[0]
    words = re.findall(r"[^\s\[\]|(),:]+", plain)[1:]
    if not words or not re.fullmatch(r"[a-z][a-z-]*", words[0]) or words[0] == "run":     # what follows `esoi run` belongs to the harness
        return ""
    problem, known = options_of(words)
    return problem or next((f"esoi {words[0]} has no option {word}" for word in (w.split("=")[0].rstrip(".") for w in words) if word.startswith("--") and word not in known), "")


def commands_in(text: str):
    """Every command of `esoi` in a page: a line of a block to type, or in backticks."""
    for block in fences(text, "bash", "sh", "", "text"):
        for line in block.replace("\\\n", " ").splitlines():
            yield from (part for part in re.split(r" && | \| ", re.split(r"\s+#", line.strip().removeprefix("$ "))[0]) if part.startswith("esoi "))
    yield from (part for span in re.findall(r"`(esoi [^`]+)`", prose(text)) for part in re.split(r" && ", span) if part.startswith("esoi "))


def test_every_command_and_option_in_a_page_exists():
    wrong = sorted({f"{page}: `{command}`: {said}" for page in pages() for command in commands_in(read(page)) if (said := wrong_with(command))})
    assert not wrong, "\n".join(wrong)


def test_every_command_to_copy_is_understood_as_it_stands():
    """A block to type has to work with what it says, so every argument is read, and none that is required is missing."""
    wrong = []
    for page in pages():
        for block in fences(read(page), "bash", "sh"):
            for line in block.replace("\\\n", " ").splitlines():
                for part in re.split(r" && | \| ", re.split(r"\s+#", line.strip())[0]):
                    if not part.startswith("esoi ") or re.search(r"\[|\.\.\.", part) or part.split()[1] == "run":
                        continue
                    said = io.StringIO()
                    try:
                        with contextlib.redirect_stderr(said), contextlib.redirect_stdout(said):
                            commands().parse_args(shlex.split(part)[1:])
                    except SystemExit as stop:
                        if stop.code:
                            wrong.append(f"{page}: {part}: {said.getvalue().strip().splitlines()[-1]}")
    assert not wrong, "\n".join(wrong)


def test_every_code_example_can_be_read_and_imports_what_exists():
    wrong = []
    for page in pages():
        for block in fences(read(page), "python"):
            try:
                tree = ast.parse(textwrap.dedent(block))
            except SyntaxError as error:
                wrong.append(f"{page}: {error}")
                continue
            names = [f"{node.module}.{a.name}" for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and (node.module or "").split(".")[0] == "esoi" for a in node.names]
            wrong += [f"{page}: {name} can't be imported" for name in names if not resolves(name)]
    assert not wrong, "\n".join(wrong)


def test_every_name_of_the_package_in_a_page_exists():
    wrong = []
    for page in pages():
        if page == OLD_NAMES:
            continue
        for name in set(re.findall(r"`(esoi(?:\.\w+)+)[`(]", prose(read(page)))):
            if not name.endswith((".toml", ".json", ".csv", ".md", ".py", ".lock", ".git")) and not resolves(name):
                wrong.append(f"{page}: {name}")
    assert not wrong, "\n".join(wrong)


def test_every_file_a_page_names_is_there():
    """A path may begin at the repository, the page, or any folder in between: it has to end one that exists."""
    ends = {"/".join(parts[i:]) for parts in (p.split("/") for p in TRACKED) for i in range(len(parts))}
    wrong = [f"{page}: {name}" for page in pages() for name in sorted(set(re.findall(r"`([\w./-]+/[\w.-]+\.(?:md|py|csv|json|toml|yml|js|svg|txt|sha256))`", prose(read(page)))))
             if name.removeprefix("./") not in ends and not (ROOT / page).parent.joinpath(name).exists() and not name.startswith(OF_THE_READER)]
    assert not wrong, "\n".join(wrong)


def anchors(page: Path) -> set[str]:
    heads = (re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", head) for head in re.findall(r"^#+ (.*)$", prose(page.read_text(encoding="utf-8")), re.M))
    return {re.sub(r"[^\w\- ]", "", head.strip().lower()).replace(" ", "-") for head in heads}


def test_every_link_leads_to_a_file_and_a_section():
    wrong = [problem for page in pages() for problem in docs.unresolved_links(ROOT, page)]
    for page in pages():
        for target, section in re.findall(r"\]\(([^)\s#]*)#([^)\s]+)\)", prose(read(page))):
            path = (ROOT / page).parent / target if target else ROOT / page
            if "://" not in target and path.suffix == ".md" and path.is_file() and section not in anchors(path):
                wrong.append(f"{page}: {target}#{section}: there is no such section")
    assert not wrong, "\n".join(wrong)


def test_every_page_names_the_python_the_package_needs():
    needs = tomllib.loads(read("implementations/python/pyproject.toml"))["project"]["requires-python"].removeprefix(">=")
    wrong = [f"{page}: Python {named}, the package needs {needs}" for page in pages() + ["skill/evolvable-structure/python_tools.md"]
             for named in re.findall(r"needs (?:only )?Python (3\.\d+)|(?:^|\. |: )Python (3\.\d+) or later", read(page), re.M) for named in named if named and named != needs]
    assert not wrong, "\n".join(wrong)


def functions(code: str) -> dict[str, str]:
    """The body of each function, without its docstring."""
    return {n.name: ast.unparse(ast.Module([b for b in n.body if not (isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant))], [])) for n in ast.parse(code).body if isinstance(n, ast.FunctionDef)}


def test_the_example_of_the_readme_is_the_one_that_init_writes_and_scores_what_it_says(tmp_path):
    readme = read("README.md")
    shown = next(block for block in fences(readme, "python") if "greet-a-person" in block)
    subprocess.run([*COMMAND, "init", "--example", "--package", "shop"], cwd=tmp_path, check=True, capture_output=True)
    written = functions((tmp_path / "shop/greet.py").read_text(encoding="utf-8"))
    assert {name: body for name, body in functions(shown).items() if name != "greet"} == {name: written[name] for name in ("plain", "standard_greeting")}
    cases = json.loads((tmp_path / "evaluation/components/greet_a_person/cases.json").read_text(encoding="utf-8"))
    for arm, name in (("plain", "plain"), ("greet", "standard_greeting")):
        space: dict = {}
        exec(f"def way(name):\n{textwrap.indent(written[name], '    ')}", space)
        passed = sum(space["way"](case["args"]["name"]) == case["expect"]["eq"]["text"] for case in cases)
        assert re.search(rf"--impl {arm} --record +# {passed} of {len(cases)}\b", readme), f"{arm} passes {passed} of {len(cases)}"


def rows(page: str) -> dict[str, str]:
    """Each study of a page's table by its name, with its links written from the repository's root."""
    rooted = re.sub(r"\]\(([^)\s]+)\)", lambda m: f"]({((ROOT / page).parent / m[1]).resolve().relative_to(ROOT)})", read(page))
    return {m[1]: line for line in rooted.splitlines() if (m := re.match(r"\| \[([^\]]+)\]\((?:research|implementations)/", line))}


def test_every_finished_study_stands_on_every_page_that_says_what_is_shown():
    """One table, the same in both places; the README has each study's result in the table's words. A folder with a report is a finished study."""
    first, second = (rows(page) for page in STUDIES)
    assert first == second
    reports = {p for p in TRACKED if re.fullmatch(r"research/[^/]+/report\.md", p)}
    assert not [p for p in reports if not any(f"]({p})" in row for row in first.values())]
    for name, row in first.items():
        result = re.search(r"\*\*(.+?)\*\*", row.split("|")[3])[1].rstrip(".")
        assert f"[{name}]" in read("README.md") or "open-ended-progress/report.md" in row, f"the README doesn't name {name}"
        assert result in read("README.md"), f"the README doesn't say: {result}"


def test_the_results_of_the_studies_are_the_recorded_ones():
    told = "\n".join(rows(STUDIES[0]).values())
    contest = json.loads(read("research/open-ended-progress/results.json"))["as_first_scored"]["main"]
    share, low, high = (round(100 * (0.5 + x)) for x in (contest["mean"], *contest["interval"]))
    assert f"on {share}% of the test cases" in told and f"interval {low}% to {high}%" in told
    kept = json.loads(read("research/carrying-an-instruction/results.json"))
    work = kept["worth_later"]
    assert f"{work['won']} of {work['cases']} preferred the work with ESOI, {work['lost']} the work without it**, {work['tied']} were undecided" in told
    with (ROOT / "implementations/python/evaluation/components/results.csv").open(encoding="utf-8", newline="") as file:
        latest = {(r["component"], r["impl"]): dict(part.split("=") for part in re.findall(r"\w+=[\d.]+", " ".join(r.values()))) for r in csv.DictReader(file) if r["sample"] == "sample:30"}
    advice, alone = latest["attention_where_it_matters", "applying_esoi"], latest["attention_where_it_matters", "same_ai_alone"]
    assert f"{advice['likely']} of {advice['of']} were likely to be helped with our guide, {alone['likely']} of {alone['of']} without it" in told
    ours, usual = latest["would_they_use_it", "esoi_as_published"], latest["would_they_use_it", "their_usual_way"]
    assert ours["likely"] == "0" and f"None of {ours['of']} AI skeptics" in told and f"{ours['try']} would try it" in told
    assert f"{usual['likely']} were content" in told and f"{ours['not_for_me']} said that ESOI isn't for them, and {ours['no']} that" in told
    cost = kept["costs"]
    money, time = (round(100 * (cost["esoi"][key] / cost["alone"][key] - 1)) for key in ("list_price_each", "minutes_each"))
    said = re.search(r"cost about (\d+)% more money and took (\d+)% more time", read("docs/how-to/install-the-skill.md"))
    assert said and abs(int(said[1]) - money) <= 5 and abs(int(said[2]) - time) <= 1


def test_a_study_that_is_said_to_be_frozen_has_its_hashes_and_they_hold():
    """A plan names its hash file only where the file is, or says that it isn't frozen. The last hash given for a file is the one that holds."""
    for page in (p for p in TRACKED if p.startswith("research/") and p.endswith("/protocol.md")):
        kept = (ROOT / page).with_name("protocol.sha256")
        if not kept.is_file():
            assert "protocol.sha256" not in read(page) or "isn't frozen yet" in read(page), f"{page}: names a hash that isn't there"
            assert not (ROOT / page).with_name("report.md").is_file(), f"{page}: finished, and its plan has no hash"
            continue
        said = re.search(r"([0-9a-f]{64}) {2}protocol\.md", kept.read_text(encoding="utf-8"))
        assert said and said[1] == hashlib.sha256((ROOT / page).read_bytes()).hexdigest(), f"{page} was changed after it was frozen"


def test_where_esoi_stops_is_said_the_same_at_every_entrance():
    """The words are in one place, `what-is-esoi.md`; every page on which people begin has them, before the first thing they are asked to do."""
    limits = re.search(r"^## Where ESOI stops\n\n(.+)$", read(STUDIES[0]), re.M)[1]
    for subject in ("crisis", "health", "decides", "consent", "ethics review", "private names", "worth wanting", "hope"):
        assert subject in limits, subject
    for page in ENTRANCES:
        assert limits in read(page).split("\n## ")[0], f"{page}: put the paragraph of `Where ESOI stops` before the first section"
    for page in ("README.md", "docs/README.md", "implementations/python/README.md"):
        assert "explanation/what-is-esoi.md#where-esoi-stops)" in read(page), f"{page}: link to `Where ESOI stops`"
    skill = "\n".join(read(p) for p in TRACKED if p.startswith("skill/evolvable-structure/") and p.endswith(".md") and not p.endswith("/SKILL.md"))
    if limits not in skill:
        warnings.warn("the skill's own files don't say where ESOI stops yet: the text goes into the author's skill, and `esoi skill sync` copies it", stacklevel=1)


def test_every_prompt_to_paste_guards_other_people():
    """A prompt is a quotation that follows an invitation to paste it."""
    found = [(page, said, quote) for page in pages() for said, quote in re.findall(r"^(Paste [^\n]*)\n\n((?:>[^\n]*\n)+)", read(page), re.M)]
    assert found
    for page, said, quote in found:
        assert "names left out" in said, f"{page}: say to leave names out before the prompt"
        assert "danger" in quote and "who has to decide" in quote, f"{page}: the prompt has to say what comes before the task"


def test_no_page_repeats_a_word_by_mistake():
    """Slips in the text of the author's skill are named and don't fail: only its author changes it, and the copies follow."""
    slips = {page: sorted({m[0] for m in re.finditer(r"(?<![-\w])([A-Za-z]{2,}) \1s?(?![-\w=])", re.sub(r"`[^`]*`|\"[^\"\n]*\"", "", prose(read(page))))})
             for page in TRACKED if page.endswith(".md") and page.startswith(("docs/", "README", "research/", "examples/", "skill/", "CONTRIBUTING", "implementations/python/esoi/data/skill/")) and (ROOT / page).is_file()}
    ours = {page: said for page, said in slips.items() if said and not page.startswith(FROM_THE_SKILL)}
    assert not ours, ours
    theirs = sorted({word for page, said in slips.items() if page.startswith(FROM_THE_SKILL) for word in said})
    if theirs:
        warnings.warn(f"doubled words in the text of the skill, for its author to correct in SKILL.md: {', '.join(theirs)}", stacklevel=1)


FRACTIONS = {"half": 1 / 2, "a third": 1 / 3, "two thirds": 2 / 3, "a quarter": 1 / 4, "three quarters": 3 / 4, "a fifth": 1 / 5, "two fifths": 2 / 5, "three fifths": 3 / 5, "four fifths": 4 / 5}


def test_a_fraction_in_the_reason_for_a_weight_is_one_of_the_weights():
    seen = 0
    for path in sorted(PACKAGE.rglob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            text = node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else ""
            if "weights because: " not in text:
                continue
            reason = re.split(r"; |\n", text.split("weights because: ")[1])[0]
            weights = {float(w) for w in re.findall(r"\? = (\d?\.\d+)", text)}
            for words in re.findall(r"\bcarr(?:y|ies) (" + "|".join(FRACTIONS) + r")\b", reason):
                seen += 1
                assert FRACTIONS[words] in weights, f"{path.relative_to(ROOT)}:{node.lineno}: the reason says {words}, the weights are {sorted(weights)}"
    assert seen


def test_the_changelog_says_what_changed_in_a_few_lines():
    news = read("CHANGELOG.md").split("\n## ")[1]
    assert news.startswith("Unreleased")
    long = [line[:80] for line in news.splitlines() if len(line) > 700 and not line.lstrip().startswith("|")]
    assert not long, f"say each change in at most 700 characters, and leave the reasons to the commit: {long}"


def test_nothing_is_published_before_the_tests_and_the_checks_passed():
    """What ESOI recommends to others holds for its own release. A failing step ends the job, so the order is what counts."""
    job = read(".github/workflows/publish.yml")
    steps = [job.find(step) for step in ("python -m pytest implementations/python/tests", "esoi check", "esoi hygiene", "gh-action-pypi-publish")]
    assert -1 not in steps and steps == sorted(steps), "test, check and scan before the upload"
    assert "continue-on-error" not in job and "|| true" not in job
