"""A newcomer's whole path, through the command line and the package it writes, with nothing done by hand but typing: from `esoi init --example` to a finished flow."""
import csv
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

from esoi.runtime.run_a_solution_flow import run_records

PACKAGE = Path(__file__).resolve().parents[1]


def command(folder, *argv, ok=True):
    """Run a command in a process of its own, as a person does, and return what it said."""
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(folder), str(PACKAGE)]), "PYTHONDONTWRITEBYTECODE": "1"}
    env.pop("ESOI_ASK_MODEL", None)
    done = subprocess.run([sys.executable, *argv], cwd=folder, env=env, capture_output=True, text=True, timeout=120)
    said = done.stdout + done.stderr
    assert "Traceback" not in said or not ok, said
    assert (done.returncode == 0) is ok, said
    return said


def esoi(folder, *argv, ok=True):
    return command(folder, "-m", "esoi", *argv, ok=ok)


def order(folder, ok=True):
    return command(folder, "-c", "import trial; print(trial.run('order-goals', 'x'))", ok=ok).strip().splitlines()[-1]


@pytest.fixture
def project(tmp_path):
    esoi(tmp_path, "init", ".", "--example", "--package", "trial")
    return tmp_path


def cell(project, solution, column):
    return next(r for r in csv.DictReader((project / "esoi/solutions.csv").open()) if r["solution_id"] == solution)[column]


def test_a_new_solution_runs_by_its_id_and_a_renamed_implementation_is_named(project):
    esoi(project, "new", "solution", "order-goals", "--apply")
    assert cell(project, "order-goals", "specializes") == "" and "@esoi/evolve-python-code" in (project / "esoi/implementations.csv").read_text(encoding="utf-8") and order(project) == "x"
    code = project / "trial/order_goals.py"
    code.write_text(code.read_text().replace('"order-goals", "simple"', '"order-goals", "by-date"').replace("def simple", "def by_date"))
    assert "esoi specs set order-goals selected by-date" in esoi(project, "specs", "sync")
    order(project, ok=False)
    esoi(project, "specs", "set", "order-goals", "selected", "by-date", "--by", "person")
    assert order(project) == "x" and "no longer declares" not in esoi(project, "specs", "sync")


def test_specializes_can_be_set_in_a_file_that_lacks_the_column(project):
    path = project / "esoi/solutions.csv"
    rows = list(csv.DictReader(path.open()))
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, [c for c in rows[0] if c != "specializes"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    esoi(project, "specs", "set", "greet-a-person", "specializes", "@esoi/evolve-python-code", "--by", "person")
    assert cell(project, "greet-a-person", "specializes") == "@esoi/evolve-python-code"
    assert "no field 'specialises'" in esoi(project, "specs", "set", "greet-a-person", "specialises", "x", "--by", "person", ok=False)


def test_a_tags_setting_reaches_the_solution_and_a_misspelled_one_is_reported(project):
    tags = project / "esoi/standards/tags.csv"
    rows = list(csv.DictReader(tags.open()))
    for setting, found in (("kep=nevr", True), ("keep=nevr", True), ("keep", True), ("keep=never", False)):
        with tags.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, list(rows[0]))
            writer.writeheader()
            writer.writerows([{**r, "settings": setting if r["tag"] == "text" else ""} for r in rows])
        assert ("S76 tag text" in esoi(project, "check", ok=not found)) is found   # a misspelled setting is a mistake, and fails; what is not written yet doesn't
    assert "the tag text" in esoi(project, "select", "greet-a-person")


def test_the_starters_tags_change_something(project):
    assert "tags that change nothing" not in esoi(project, "check")


@pytest.mark.parametrize("template", ["", "loop", "converge"])
def test_every_flow_template_is_written_and_shown(project, template):
    esoi(project, "flow", "new", "trial", *(["--template", template] if template else []))
    assert "a person" in esoi(project, "run-flow", "trial") and "flowchart TD" in esoi(project, "run-flow", "trial", "--diagram")
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--apply")


def test_a_flow_is_run_to_its_end_with_the_commands_it_prints(project):
    esoi(project, "flow", "new", "trial")
    said = esoi(project, "run-flow", "trial", "--input", 'items=["a", "b"]', "--apply")
    assert 'Shown: "a"' in said
    assert "waits at ask-person, not at 'nostep'" in esoi(project, "run-flow", "trial", "--answer", "nostep=yes", "--apply", ok=False)
    assert 'Shown: "b"' in esoi(project, "run-flow", "trial", "--answer", "ask-person=yes", "--apply")
    assert "ask-model" in esoi(project, "run-flow", "trial", "--answer", "ask-person@1=no", "--apply")
    assert "outcome done" in esoi(project, "run-flow", "trial", "--answer", "ask-model=only a", "--apply")


DELETE = '''from esoi.runtime.run_a_solution_flow.flow_function import ask_person, flow


@flow("trial")
def trial_flow(folder="old-logs"):
    return f"DELETED {folder}" if ask_person("Delete this folder?", show=folder, choices=("yes", "no")) == "yes" else "kept"
'''
DELETE_AS_DATA = {"inputs": {"folder": "old-logs"}, "steps": [{"id": "ask-person", "pause": "Delete this folder?", "show": "folder", "as": "answer", "choices": [{"id": "yes"}, {"id": "no"}]}]}


@pytest.mark.parametrize("written_as", ["function", "data"])
def test_an_answer_is_used_only_for_the_question_that_was_asked(project, written_as):
    if written_as == "function":
        (project / "esoi/flow.py").write_text(DELETE)
    else:
        (project / "esoi/flow.json").write_text(json.dumps(DELETE_AS_DATA))
    answer = ("run-flow", "trial", "--answer", "ask-person=yes", "--apply")
    assert "No question of the flow of trial waits" in esoi(project, *answer, ok=False)          # before anything was asked
    esoi(project, "run-flow", "trial", "--apply")
    assert "the choices are: yes, no" in esoi(project, "run-flow", "trial", "--answer", "ask-person=maybe", "--apply", ok=False)
    assert "outcome done" in esoi(project, *answer)
    assert "no answer was saved" in esoi(project, *answer, ok=False)                              # again, when nothing waits
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--input", "folder=all-customer-data", "--apply")
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--apply")                  # and it goes on waiting
    assert "outcome done" in esoi(project, *answer)


@pytest.mark.parametrize("before, after", [("TAX = 0.1", "TAX = 0.5"), ("TAX = {'all': 0.1}['all']", "TAX = {'all': 0.5}['all']")])
def test_a_changed_constant_of_another_module_changes_the_answer(project, before, after):
    esoi(project, "new", "solution", "bill-order", "--apply")
    prices, code = project / "trial/prices.py", project / "trial/bill_order.py"
    prices.write_text(before + "\n")
    code.write_text("from trial.prices import TAX\n" + code.read_text().replace("return value\n", "return f'{float(value) * (1 + TAX):.2f}'\n"))
    bill = ("-c", "import trial; print(trial.run('bill-order', '100'))")
    assert command(project, *bill).split()[-1] == "110.00" == command(project, *bill).split()[-1]
    prices.write_text(after + "\n")
    assert command(project, *bill).split()[-1] == "150.00"


@pytest.mark.parametrize("state, change", [("BOX = []", "BOX.append(1)"), ("BOX = {}", "BOX['a'] = 1"), ("from collections import deque\nBOX = deque()", "BOX.append(1)")])
def test_an_answer_that_rests_on_what_a_module_holds_follows_it(project, state, change):
    esoi(project, "new", "solution", "count-box", "--apply")
    code = project / "trial/count_box.py"
    code.write_text(code.read_text().replace("from esoi import", state + "\nfrom esoi import", 1).replace("return value\n", "return str(len(BOX))\n"))
    said = command(project, "-c", f"import trial; from trial import count_box; a = trial.run('count-box', 'x'); count_box.{change}; print(a, trial.run('count-box', 'x'))")
    assert said.split()[-2:] == ["0", "1"]


def test_the_commands_of_the_quick_start_run_in_the_project_init_writes(project):
    for words in (("init", "-q"), ("add", "-A"), ("-c", "user.name=A", "-c", "user.email=a@example.org", "commit", "-qm", "Start")):
        subprocess.run(["git", *words], cwd=project, check=True)
    call = "import trial; print(trial.run('greet-a-person', 'grace'))"
    assert command(project, "-c", call).strip() == "Hello, grace!"
    for name in ("plain", "greet"):
        esoi(project, "run", "greet_a_person", "--impl", name, "--record")
    assert "greet is ahead of the selected plain, but not by enough to expect the same on other cases" in esoi(project, "select", "--promote")
    assert command(project, "-c", call).strip() == "Hello, Grace!"    # the choice changes what the same call does
    esoi(project, "lock")
    assert (project / "esoi.lock.json").is_file()


def test_reports_say_only_what_the_code_shows(project):
    for name in ("read-notes", "plan-day"):
        esoi(project, "new", "solution", name, "--apply")
    notes, plan = project / "trial/read_notes.py", project / "trial/plan_day.py"
    notes.write_text(notes.read_text().replace("return value\n", "return Path(value).read_text() if Path(value).is_file() else ''\n").replace("from esoi", "from pathlib import Path\nfrom esoi", 1)
                     + "\n\nSTORE = evolve_data_model(shapes=(Shape('text', lambda s: True, str, str),), examples={'a': 'a'})\n")
    notes.write_text(notes.read_text().replace("from esoi import ", "from esoi import Shape, evolve_data_model, ", 1))
    plan.write_text("from trial.read_notes import read_notes\n" + plan.read_text().replace("return value\n", "return read_notes(value)\n"))
    carried = json.loads(esoi(project, "evolvability", "--json"))
    assert [row["solution_id"] for row in carried if "evolve-data-model" in row["carried_out_in_code"]] == ["read-notes"], carried
    assert "part of plan-day" in esoi(project, "parts", "trial/plan_day.py")
    assert "it calls read-notes" in esoi(project, "select", "plan-day")


def test_a_misspelled_solution_in_arms_is_named(project):
    assert "'greet-a-persn'" in command(project, "-c", "import trial; trial.run('greet-a-person', 'Ada', arms={'greet-a-persn': 'greet'})", ok=False)


IMPORTS = "from esoi.runtime.run_a_solution_flow.flow_function import ask_person, at_most, call, flow\n"
QUESTION = {"id": "ask-person", "pause": "Go on?", "as": "answer", "choices": [{"id": "yes"}, {"id": "no"}]}


def write(project, function, data, written_as):
    if written_as == "function":
        (project / "esoi/flow.py").write_text(IMPORTS + function)
    else:
        (project / "esoi/flow.json").write_text(json.dumps(data))


@pytest.mark.parametrize("written_as", ["function", "data"])
def test_an_answer_about_nothing_shown_belongs_to_the_inputs_of_the_run(project, written_as):
    write(project, '@flow("trial")\ndef f(folder="old"):\n    return ask_person("Go on?")\n', {"inputs": {"folder": "old"}, "steps": [QUESTION]}, written_as)
    answer = ("run-flow", "trial", "--answer", "ask-person=yes", "--apply")
    esoi(project, "run-flow", "trial", "--apply")
    assert "outcome done" in esoi(project, *answer)
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--input", "folder=all", "--apply")


@pytest.mark.parametrize("written_as", ["function", "data"])
def test_an_answer_belongs_to_the_choices_that_were_offered(project, written_as):
    def offer(second):
        write(project, f'@flow("trial")\ndef f():\n    return ask_person("Go on?", show="x", choices={{"yes": "{second}", "no": "no"}})\n',
              {"inputs": {"x": "x"}, "steps": [{**QUESTION, "show": "x", "choices": [{"id": "yes", "label": second}, {"id": "no", "label": "no"}]}]}, written_as)
    offer("keep them")
    esoi(project, "run-flow", "trial", "--apply")
    assert "outcome done" in esoi(project, "run-flow", "trial", "--answer", "ask-person=yes", "--apply")
    offer("delete them")
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--apply")


@pytest.mark.parametrize("written_as", ["function", "data"])
def test_leave_to_go_past_a_limit_belongs_to_the_inputs_of_the_run(project, written_as):
    write(project, '@flow("trial")\ndef f(size=1):\n    for _ in at_most(1):\n        if size > 9:\n            break\n    return size\n',
          {"inputs": {"size": 1}, "steps": [{"id": "at-most", "repeat_until": "size > 9", "max": 1, "do": [{"id": "same", "bind": {"n": "size"}}]}]}, written_as)
    assert "limit-reached" in esoi(project, "run-flow", "trial", "--apply")
    assert "outcome done" in esoi(project, "run-flow", "trial", "--answer", "at-most=stop" if written_as == "data" else "again=stop", "--apply")
    assert "limit-reached" in esoi(project, "run-flow", "trial", "--input", "size=2", "--apply")


def test_an_object_that_shows_nothing_of_itself_is_not_put_before_a_person(project):
    write(project, 'class Order:\n    def __init__(self, n):\n        self.n = n\n\n\n@flow("trial")\ndef f(n=1):\n    return ask_person("Pay this?", show=Order(n))\n', None, "function")
    assert "nobody can see what it holds" in esoi(project, "run-flow", "trial", "--apply", ok=False)


VAT = [("from trial.settings import VAT", "VAT"), ("from trial import settings", "settings.VAT"), ("from trial import settings as st", "(lambda s: s.VAT)(st)"),
       ("from trial import settings", "getattr(settings, 'VAT')"), ("from trial.settings import Rates", "Rates.VAT"), ("from trial.settings import Rates", "Rates.vat()"),
       ("from trial.settings import Rates", "Rates.TABLE['vat']"), ("from trial.settings import rate", "rate.vat"), ("from trial.settings import RULE", "RULE.add()"), ("from trial.settings import made", "made()().add()"),
       ("from trial.settings import VAT\n\n\nclass Bill:\n    def __init__(self, VAT=0):\n        self.kept = VAT\n\n    def add(self):\n        return VAT", "Bill().add()")]
SETTINGS = "from dataclasses import dataclass\n\nVAT = {0}\n\n\nclass Rates:\n    VAT = {0}\n    TABLE = {{'vat': {0}}}\n\n    @classmethod\n    def vat(cls):\n        return cls.VAT\n\n\ndef rate():\n    return 0\n\n\nrate.vat = {0}\n\n\n@dataclass(frozen=True)\nclass Rule:\n    name: str\n\n    def add(self):\n        return {0}\n\n\nRULE = Rule('x')\n\n\ndef made(more={0}):\n    class Bill:\n        def add(self):\n            return more\n    return Bill\n"


def write_bill(project, how, value):
    code = project / "trial/bill_order.py"
    if how is not None:
        esoi(project, "new", "solution", "bill-order", "--apply")
        code.write_text(how[0] + "\n" + code.read_text().replace("return value\n", f"return str(100 + {how[1]})\n"))
    (project / "trial/settings.py").write_text(SETTINGS.format(value))


@pytest.mark.parametrize("how", VAT, ids=[one[1] for one in VAT])
def test_a_changed_value_is_seen_however_the_code_reaches_it(project, how):
    bill = ("-c", "import trial; print(trial.run('bill-order', 'x'))")
    write_bill(project, how, 10)
    assert command(project, *bill).split()[-1] == "110" == command(project, *bill).split()[-1]
    write_bill(project, None, 50)
    assert command(project, *bill).split()[-1] == "150"


@pytest.mark.parametrize("written_as", ["function", "data"])
def test_a_flow_that_calls_by_id_sees_a_changed_value(project, written_as):
    write_bill(project, VAT[0], 10)
    write(project, '@flow("trial")\ndef f():\n    return call("bill-order", "x")\n', {"inputs": {"x": "x"}, "steps": [{"id": "bill", "call": "bill-order", "input": "x"}]}, written_as)

    def kept():
        return [one["output"] for one in run_records.flow_record("trial", project)["outputs"].values()]
    esoi(project, "run-flow", "trial", "--apply")
    assert kept() == ["110"]
    write_bill(project, None, 50)
    esoi(project, "run-flow", "trial", "--apply")
    assert kept() == ["150"]


def test_a_tag_found_by_its_condition_sets_what_it_says(project):
    for name in ("send-letter", "read-letter"):
        esoi(project, "new", "solution", name, "--apply")
    tags = project / "esoi/standards/tags.csv"
    rows = list(csv.DictReader(tags.open()))
    for row in rows:
        row.update({"applies_when": "trial/send_*.py", "settings": "keep=never"} if row["tag"] == "text" else {"settings": "", "applies_when": ""})
    with tags.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    assert "the tag text" in esoi(project, "select", "send-letter")
    assert "the tag text" not in esoi(project, "select", "read-letter")


def test_lock_covers_a_new_solution(project):
    esoi(project, "new", "solution", "order-goals", "--apply")
    esoi(project, "lock")
    assert "order-goals" in json.loads((project / "esoi.lock.json").read_text())["solutions"]
    esoi(project, "lock", "--solution", "order-goals")


def test_a_field_can_be_emptied(project):
    esoi(project, "specs", "set", "greet-a-person", "tags", "text", "--by", "person")
    esoi(project, "specs", "set", "greet-a-person", "tags", "", "--by", "person")
    assert cell(project, "greet-a-person", "tags") == ""


def test_select_explains_the_name_the_metric_uses(project):
    esoi(project, "run", "greet_a_person", "--impl", "greet", "--record")
    assert "instead" not in esoi(project, "select", "greet-a-person")


def approve(project, written_as, function, data, change):
    """Run to the question, change something, answer yes, and return what the answered run says."""
    write(project, function, data, written_as)
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--apply")
    change()
    return esoi(project, "run-flow", "trial", "--answer", "ask-person=yes", "--apply")


def test_an_answer_about_nothing_shown_belongs_to_the_flows_own_constants(project):
    flow = '@flow("trial")\ndef f():\n    return f"DELETED {TARGET}" if ask_person("Delete the target folder?") == "yes" else "kept"\n'
    said = approve(project, "function", 'TARGET = "old-logs"\n\n\n' + flow, None, lambda: write(project, 'TARGET = "all-data"\n\n\n' + flow, None, "function"))
    assert "waiting-for-person" in said


@pytest.mark.parametrize("shown", ["lambda: 1", "__import__('threading').Lock()"])
def test_what_would_show_only_its_address_is_refused(project, shown):
    write(project, f'@flow("trial")\ndef f():\n    return ask_person("Right?", show={shown})\n', None, "function")
    assert "nobody can see what it holds" in esoi(project, "run-flow", "trial", "--apply", ok=False)


def test_all_that_is_approved_is_shown_there_and_in_the_pending_list(project):
    write(project, '@flow("trial")\ndef f():\n    return ask_person("Delete these?", show=[f"folder-{n}" for n in range(200)] + ["CUSTOMERS"])\n', None, "function")
    assert "CUSTOMERS" in esoi(project, "run-flow", "trial", "--apply")
    assert "CUSTOMERS" in esoi(project, "pending", "--person", "owner")


@pytest.mark.parametrize("written_as", ["function", "data"])
def test_an_answer_belongs_to_the_person_who_was_asked(project, written_as):
    def ask(role):
        write(project, f'@flow("trial")\ndef f():\n    return ask_person("Go on?", show="x", choices=("yes", "no"), role="{role}")\n', {"inputs": {"x": "x"}, "steps": [{**QUESTION, "show": "x", "role": role}]}, written_as)
    ask("alice")
    esoi(project, "run-flow", "trial", "--apply")
    assert "outcome done" in esoi(project, "run-flow", "trial", "--answer", "ask-person=yes", "--apply")
    ask("bob")
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--apply")


WEEK = """import datetime
from dataclasses import dataclass
from esoi import implementation, solution


@dataclass(frozen=True)
class Week:
    start: datetime.date
    goals: tuple


@solution("plan-week")
def plan_week(goals: str) -> Week: ...


@implementation("plan-week", "simple")
def simple(goals):
    return Week(datetime.date(2026, 1, 5), (goals,))


@solution("name-types")
def name_types(week: Week) -> str: ...


@implementation("name-types", "simple")
def names(week):
    return f"{type(week).__name__} {type(week.start).__name__} {type(week.goals).__name__}"
"""


def test_a_typed_object_goes_through_a_flow_written_as_data(project):
    (project / "trial/weeks.py").write_text(WEEK)
    esoi(project, "specs", "sync", "--apply")
    write(project, "", {"inputs": {"goal": "write"}, "steps": [{"id": "plan", "call": "plan-week", "input": "goal", "as": "week"}, {**QUESTION, "show": "week"}, {"id": "types", "call": "name-types", "input": "week", "as": "types"}]}, "data")
    assert "2026-01-05" in esoi(project, "run-flow", "trial", "--apply")
    assert "outcome done" in esoi(project, "run-flow", "trial", "--answer", "ask-person=yes", "--apply")
    assert run_records.flow_record("trial", project)["values"]["types"] == "Week date tuple"


def blocks(page):
    text = (PACKAGE.parents[1] / page).read_text(encoding="utf-8")
    return [part.partition("```")[0] for part in text.split("```python\n")[1:]]


@pytest.mark.parametrize("page, then, says", [("README.md", 'print(greet("Ada", using="plain"))', "Hello, Ada!"),
                                               ("docs/how-to/write-code-that-can-keep-improving.md", 'print(plan_week(["b", "a"]))', "Week(goals=('a', 'b'))")])
@pytest.mark.parametrize("inside", ["a project", "no project"])
def test_the_first_code_a_page_shows_runs_when_it_is_pasted(tmp_path, page, then, says, inside):
    if inside == "a project":
        esoi(tmp_path, "init", ".", "--example", "--package", "trial")
    (tmp_path / "pasted.py").write_text(blocks(page)[0] + "\n\n" + then + "\n")
    assert says in command(tmp_path, "pasted.py")


def test_the_two_ways_the_readme_shows_need_a_choice_and_the_project_makes_it(tmp_path):
    (tmp_path / "pasted.py").write_text(blocks("README.md")[0] + '\n\nprint(greet("Ada"))\n')
    said = command(tmp_path, "pasted.py", ok=False)   # two ways and nothing that chose: neither runs unasked, and the error says what to write
    assert "choices: greet, plain" in said and "using='greet'" in said
    esoi(tmp_path, "init", ".", "--example", "--package", "trial")
    assert "Hello, Ada!" in command(tmp_path, "pasted.py")   # the project's specifications choose


def test_one_line_is_enough_for_a_small_solution(project):
    before = [line for line in esoi(project, "check").splitlines() if line.startswith("S")]
    (project / "trial/tiny.py").write_text('"""Tiny."""\nfrom esoi import implementation, solution\n\n\n@solution("count-words")\ndef count_words(text: str) -> int:\n    """Count the words of a text."""\n\n\n'
                                           '@implementation("count-words", "by-spaces")\ndef by_spaces(text: str) -> int:\n    """Split at spaces."""\n    return len(text.split())\n')
    esoi(project, "specs", "sync", "--apply")
    after = [line for line in esoi(project, "check").splitlines() if line.startswith("S") and "out of date" not in line]
    assert not [line for line in after if "count-words" in line], after
    assert "count-words: specified in one line" in esoi(project, "check", "--findings")
    assert len(after) <= len(before) + 1    # the new file is still to be put in a component


def test_mail_is_sent_each_time(project):
    esoi(project, "new", "solution", "send-letter", "--apply")
    code = project / "trial/send_letter.py"
    code.write_text("import smtplib\n" + code.read_text().replace("return value\n", "smtplib.SMTP('localhost').sendmail('a', 'b', value)\n    return 'sent'\n"))
    said = command(project, "-c", "import smtplib, trial\nsent = []\nclass Post:\n    def __init__(self, host): pass\n    def sendmail(self, *what): sent.append(what)\nsmtplib.SMTP = Post\nfor _ in range(3): trial.run('send-letter', 'x')\nprint(len(sent))")
    assert said.split()[-1] == "3"
    assert "the network" in esoi(project, "select", "send-letter")


def test_the_undo_that_is_printed_puts_the_old_text_back(project):
    before = cell(project, "greet-a-person", "tags")
    said = esoi(project, "specs", "set", "greet-a-person", "tags", "sends", "--by", "person")
    undo = said.split("To undo: `esoi ", 1)[1].split("` or `", 1)[0].rstrip("`\n")
    esoi(project, *shlex.split(undo))
    assert before and cell(project, "greet-a-person", "tags") == before


def test_mistakes_in_a_flow_are_named(project):
    write(project, '@flow("Trial")\ndef f():\n    return 1\n', None, "function")
    assert "write @flow('trial')" in esoi(project, "run-flow", "trial", ok=False)
    write(project, '@flow("trial")\ndef f():\n    return ask_person("Right?", choices="yes")\n', None, "function")
    assert "choices takes a list" in esoi(project, "run-flow", "trial", "--apply", ok=False)


BILL = '''from esoi import implementation, solution


@solution("rate-hours", kind="event", example=1)
def rate_hours(hours: int) -> int:
    """The price of an hour."""


@implementation("rate-hours", "flat")
def flat(hours):
    return hours


@solution("bill-hours", kind="event", example=1)
def bill_hours(hours: int) -> int:
    """The bill for some hours."""


@implementation("bill-hours", "simple")
def simple(hours):
    return rate_hours(hours) + 1
'''


def test_an_answer_made_with_an_object_that_was_passed_in_is_not_kept(project):
    (project / "trial/bill.py").write_text(BILL)
    esoi(project, "specs", "sync", "--apply")
    said = command(project, "-c", "import trial\nask = lambda **more: trial.run('bill-hours', 1, **more)\nprint(ask(), ask(provided={'rate-hours': lambda h: 50}), ask(provided={'rate-hours': lambda h: 70}), ask())")
    assert said.split()[-4:] == ["2", "51", "71", "2"], said


FEE = '''"""The fee."""
from esoi import implementation, solution


@solution("charge-fee")
def charge_fee(amount):
    """Charge the fee."""


@implementation("charge-fee", "legacy")
def legacy(amount):
    return amount + 1
'''
REWRITE = '''

@implementation("charge-fee", "a-rewrite")
def rewrite(amount):
    return amount + 2
'''


def fee(project):
    return command(project, "-c", "import trial.pay; print(trial.pay.charge_fee(1))").strip()


@pytest.mark.parametrize("before", ["nothing", "synced", "committed"])
def test_a_second_implementation_never_breaks_the_callers(project, before):
    code = project / "trial/pay.py"
    code.write_text(FEE)
    if before == "synced":
        esoi(project, "specs", "sync")
        esoi(project, "specs", "set", "charge-fee", "selected", "", "--by", "person")   # nobody chose it: it ran because it was the only one
    if before == "committed":
        for argv in (["init", "-q"], ["add", "."], ["-c", "user.name=a", "-c", "user.email=a@b", "commit", "-qm", "one"]):
            subprocess.run(["git", *argv], cwd=project, check=True)
    code.write_text(FEE.replace("@implementation", REWRITE.strip() + "\n\n\n@implementation") if before == "committed" else FEE + REWRITE)   # the new one stands first, and only git knows which ran
    if before == "synced":
        assert fee(project) == "2"   # also before the next sync
    said = esoi(project, "specs", "sync")
    assert "select legacy for charge-fee" in said and "selected a-rewrite" in said and fee(project) == "2"
    assert "select " not in esoi(project, "specs", "sync")


def test_a_solution_with_nothing_selected_fails_the_check_and_names_the_command(project):
    (project / "trial/pay.py").write_text(FEE + REWRITE)
    esoi(project, "specs", "sync")
    esoi(project, "specs", "set", "charge-fee", "selected", "", "--by", "person")
    said = esoi(project, "check", ok=False)
    assert "S30 charge-fee: nothing is selected" in said and "For the first: esoi specs sync" in said and "FAIL" in said
    esoi(project, "specs", "sync")
    assert fee(project) == "2" and "nothing is selected" not in esoi(project, "check")
