"""SECURITY.md says which commands run a project's own code. Here every command runs in a project whose code notes each time it runs, and the table has to name the same commands."""
import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from esoi.__main__ import build_parser

SECURITY = Path(__file__).resolve().parents[3] / "SECURITY.md"
MARK = "import pathlib\npathlib.Path({ran!r}).open('a').write({name!r} + '\\n')\n"
SOLUTION, WAY, INTENT, METRIC, COMPONENT = "greet-a-person", "greet", "demo", "greeting-pass-rate", "greet_a_person"
ADAPTER = """
from esoi.understanding.remote_copy_sync.remote_adapter import folder_adapter
factory = folder_adapter
"""
#: The words by which the table says that a command runs a file.
SAID = {"case_sources.py": ("case_sources.py", "what the project sets up"), "score.py": ("score.py",), "flow.py": ("flow.py",), "adapter.py": ("adapter",), "tools/other.py": ("the functions you name",),
        "tools/": ("plugins", "what the project sets up"), "lib/kit/": ("package you name",), "demo/": ("package", "implementations", "the functions you name")}
#: What to type for each command, one use after another. A new command has to be added here, with uses that reach what it does.
USES = {
    "init": ["init"], "skill": ["skill check", "skill install --project ."], "readmes": ["readmes"], "diagram": ["diagram"], "tracker": ["tracker build", "tracker check"],
    "problem-context": [f"problem-context {INTENT}"], "sheet-sync": ["sheet-sync check"], "remote": ["remote status"], "projects": ["projects init", "projects add .", "projects list", "projects index"],
    "spec": ["spec index", "spec find greeting", f"spec show {SOLUTION}", f"spec related {SOLUTION}", f"spec prompt {SOLUTION}"], "consider": [f"consider greeting --solution {SOLUTION}"], "find": ["find greeting"],
    "knowledge": ["knowledge list", "knowledge cards"], "docs": ["docs check"], "check": ["check"], "rules": ["rules"], "structure-quality": ["structure-quality"], "template": ["template check"],
    "specs": ["specs check", "specs sync", f"specs show {SOLUTION}", f"specs set {SOLUTION} limitations 'None yet' --by person", "specs pages", f"specs add {INTENT} problem 'Nobody is greeted' --apply"],
    "admit": [f"admit {SOLUTION} loudly --why 'It may be liked'"], "apply": [f"apply {SOLUTION}", f"apply {SOLUTION} --to {INTENT}"], "answer": ["answer", f"answer {INTENT} 'Greet everybody'"],
    "new": ["new solution wave --apply", f"new implementation {SOLUTION} loudly --apply", "new metric wave 'Whether it is seen' --apply"], "components": [f"components set package solutions {SOLUTION} --apply"],
    "why": [f"why {SOLUTION}"], "affects": [f"affects {SOLUTION}", f"affects {SOLUTION} --why 'It changed' --apply", "affects --tests"], "reviewed": [f"reviewed {SOLUTION} --of {METRIC} --why 'Nothing changes' --apply"],
    "interpret": ["interpret 'greet somebody' --person ana"], "session": [f"session status {SOLUTION}", "session answers --person ana"], "learn": ["learn", "learn flows"], "import": [f"import {INTENT} --from README.md --apply"], "retrofit": ["retrofit ."],
    "labels": [f"labels {COMPONENT}"], "feedback": [f"feedback {SOLUTION} --text 'Not like this' --by Ana"], "retire": [f"retire {SOLUTION}:shout --why 'Not liked' --apply"],
    "override": [f"override {SOLUTION} --implementation {WAY} --why 'It is liked' --by Ana --apply", f"override {SOLUTION} --lift --why 'It is not' --by Ana --apply"],
    "override-finding": [f"override-finding S20 {SOLUTION} --why 'It is liked' --by Ana --apply"], "flow": [f"flow new {INTENT}"], "disagree": [f"disagree {SOLUTION} purpose --answer 'Greet all' --by Ana --apply"],
    "metric": [f"metric compose {SOLUTION} --use structure-coverage:0.5,purpose-met:0.5 --apply"], "accept": [f"accept {INTENT} --why 'Good enough' --by Ana --apply"], "away": [f"away Ana --intent {INTENT} --until 2099-01-01 --why 'On leave' --apply"], "reply": ["reply --person ana --act a --choice b"],
    "pending": ["pending --person ana"], "defer": ["defer a --until 2099-01-01 --why later --person ana"], "focus": ["focus"], "rollback": [f"rollback {SOLUTION} --by Ana"],
    "run-flow": [f"run-flow {INTENT}"], "place": [f"place {INTENT} --solution {SOLUTION}"], "intent": ["intent add more --vision 'Greet more'"], "fields": ["fields migrate"], "migrate": ["migrate metrics"],
    "milestones": ["milestones migrate"], "version": ["version"], "evolvability": ["evolvability"], "parts": ["parts"], "hygiene": ["hygiene"],
    "compare": ["compare demo/greet.py:greet tools/other.py:greet --cases table.csv --expected label"], "run": [f"run {COMPONENT} --impl {WAY} --record"], "stale": ["stale --count", f"stale --explain {COMPONENT}"],
    "attest": [f"attest {COMPONENT} live --reason 'Only a comment changed'", f"attest {SOLUTION} live --result 3/4 --reason 'It went well' --higher-is-better"], "leaderboard": ["leaderboard"], "cascade": ["cascade"], "next": ["next", f"next {SOLUTION}"], "evidence": ["evidence list", "evidence rank"],
    "structure-fit": [f"structure-fit {SOLUTION}:{WAY}"], "evidence-table": ["evidence-table"], "cassette": ["cassette stats there"], "select": ["select", "select --promote"], "lock": ["lock"],
    "requirements": ["requirements"], "install": ["install"], "consumer": ["consumer check --registry used.csv --library kit"], "follow": ["follow --parent kit"],
}


def named_in_the_table():
    """``{command: the project code it runs}``, as the table of SECURITY.md says it."""
    text = SECURITY.read_text(encoding="utf-8").partition("What the other commands run:")[2].partition("\n\n|")[2].partition("\n\n")[0]
    found = {}
    for row in text.splitlines()[2:]:
        said = re.sub(r"\([^)]*\)|, (also|when|after) .*", "", row.split("|")[1])
        for words in re.findall(r"`([^`]+)`", said):
            name = words.removeprefix("esoi ").split()[0]
            found[name] = found.get(name, "") + row.split("|")[2]
    return found


def commands():
    held = next(a for a in build_parser()._actions if isinstance(a, argparse._SubParsersAction))
    return {name for name in held.choices if held.choices[name].prog.endswith(f" {name}")} - {"records"}      # `records` is the old word for `specs`


def test_the_table_names_every_command_that_runs_the_projects_code(repo, tmp_path):
    def mark(rel, text=""):
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(MARK.format(ran="RAN", name=rel).replace("'RAN'", "__import__('os').environ['ESOI_TEST_RAN']") + (text or path.read_text()))
    for rel, text in (("demo/__init__.py", ""), ("demo/greet.py", ""), (f"evaluation/components/{COMPONENT}/score.py", ""), ("tools/plug.py", "RULES = []\n"), ("tools/table.py", "SELECTION = {}\n"),
                      ("tools/vouch.py", "def verify(config, row):\n    return True, ''\n"), ("tools/adapter.py", ADAPTER), ("tools/other.py", "def greet(name):\n    return name\n"), ("lib/kit/__init__.py", "def greet(name):\n    return name\n"), (f"evaluation/components/{COMPONENT}/case_sources.py", "def publish():\n    pass\n"),
                      ("esoi/flow.py", f"from esoi.runtime.run_a_solution_flow.flow_function import flow\n\n\n@flow('{INTENT}')\ndef go():\n    return 1\n")):
        mark(rel, text)
    toml = repo / "esoi.toml"
    toml.write_text('plugins = ["tools/plug.py"]\nselection = "tools/table.py:SELECTION"\n' + toml.read_text() + '\n[remote]\nadapter = "tools.adapter:factory"\n[remote.options]\nfolder = "there"\n[tier_one]\nverifier = "tools.vouch:verify"\n')
    (repo / "table.csv").write_text("name,label\nAda,\"Hello, Ada!\"\nBo,\"Hello, Bo!\"\n")
    (repo / "used.csv").write_text("integration_id,module,symbol,kind,selected_by,metric,tests,status,gap,action,lib_solution_id,lib_port,lib_symbol\none,kit,greet,call,,,,live,,,,,kit:greet\n")
    (repo / ".esoi_cache").mkdir(exist_ok=True)
    (repo / ".esoi_cache/failures.json").write_text(json.dumps([{"solution": SOLUTION, "implementation": WAY, "inputs_hash": "", "error": "ValueError", "when": "2026-12-01T00:00:00", "where": "", "resolved": ""}]))
    for words in (["init", "-q"], ["add", "."], ["-c", "user.name=a", "-c", "user.email=a@b.c", "commit", "-q", "-m", "Start"]):
        subprocess.run(["git", *words], cwd=repo, check=True)
    results = repo / "evaluation/components/results.csv"      # results of a commit that is there, as `esoi attest` needs them
    results.write_text(results.read_text().replace("scaffold", subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=repo, capture_output=True, text=True).stdout.strip()))
    with (repo / f"evaluation/components/{COMPONENT}/impls/live.py").open("a") as file:
        file.write("# only a comment\n")
    subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@b.c", "commit", "-q", "-am", "Say more"], cwd=repo, check=True)

    def what_ran(command):
        place, ran = tmp_path / f"in-{command}", tmp_path / f"{command}.txt"
        shutil.copytree(repo, place)
        env = {k: v for k, v in os.environ.items() if k != "ESOI_REUSE_DIR"} | {"ESOI_TEST_RAN": str(ran), "ESOI_HOME": str(tmp_path / "home"), "PYTHONPATH": os.pathsep.join([str(place), str(place / "lib"), os.environ.get("PYTHONPATH", "")])}
        said = [subprocess.run([sys.executable, "-m", "esoi", *shlex.split(use)], cwd=place, env=env, capture_output=True, text=True, timeout=300)
                for use in USES[command]]
        return command, set(ran.read_text().split("\n")) - {""} if ran.exists() else set(), [(d.returncode, (d.stdout + d.stderr)[-300:]) for d in said]
    assert set(USES) == commands(), "every command needs an example of its use here, so that this test sees whether it runs the project's code"
    with ThreadPoolExecutor(8) as pool:
        found = list(pool.map(what_ran, USES))
    named = named_in_the_table()
    unsaid = {(command, file) for command, files, _ in found for file in files if not any(word in named.get(command, "") for word in next(words for part, words in SAID.items() if part in file))}
    assert unsaid == set(), "SECURITY.md has to say that the command runs this"
    assert set(named) == {command for command, files, _ in found if files}, "SECURITY.md names a command that ran nothing here"
