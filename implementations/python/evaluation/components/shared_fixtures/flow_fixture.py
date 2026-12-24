"""A throwaway project with a few solutions and one flow, written either as data or as a function, that is run, answered and changed by a case (see ``run_a_solution_flow.interface``)."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SOLUTIONS = '''
import os
from dataclasses import dataclass
from esoi import implementation, solution


def worked(name):    # the test counts work in a file, which the solutions are declared not to depend on
    with open(os.environ["FLOW_WORK_LOG"], "a") as log:
        log.write(name + "\\n")


@dataclass(frozen=True)
class Week:
    days: tuple


@solution("order-goals")
def order_goals(goals): ...

@implementation("order-goals", "ORDERING")
def ordering(goals):
    return sorted(goals, reverse=REVERSED)

@solution("plan-week", keep="always")
def plan_week(goals): ...

@implementation("plan-week", "simple")
def simple(goals):
    worked("plan-week")
    return ", ".join(order_goals(goals))

@solution("prepare", keep="always")
def prepare(goal): ...

@implementation("prepare", "simple")
def prepare_simple(goal):
    worked("prepare " + goal)
    return goal + " ready"

@solution("typed-week", keep="always")
def typed_week(goals): ...

@implementation("typed-week", "simple")
def typed(goals):
    worked("typed-week")
    return Week(tuple(goals))

@solution("first-day", keep="always")
def first_day(week): ...

@implementation("first-day", "simple")
def first(week):
    worked("first-day")
    return week.days[0]

@solution("open-calendar", keep="always")    # opening it again does no harm
def open_calendar(goals): ...

@implementation("open-calendar", "simple")
def opened(goals):
    worked("open-calendar")
    return open(os.devnull)    # something open can't be written down

@solution("read-calendar")
def read_calendar(calendar): ...

@implementation("read-calendar", "simple")
def read(calendar):
    return "free" if not calendar.read() else "busy"

@solution("read-weather", keep="never")
def read_weather(goals): ...

@implementation("read-weather", "simple")
def weather(goals):
    worked("read-weather")
    return "sunny"

@solution("plan-outside")
def plan_outside(goals): ...

@implementation("plan-outside", "simple")
def outside(goals):
    return read_weather(goals) + " walk"

@solution("fail-once", keep="always")
def fail_once(goals): ...

@implementation("fail-once", "simple")
def failing(goals):
    worked("fail-once")
    if BROKEN:
        raise ValueError("no goals today")
    return "fine"
'''

PLAN = {"id": "plan", "call": "plan-week", "input": "goals", "as": "week"}
ASK = {"id": "ask", "pause": "Is this week right?", "show": "week", "choices": [{"id": "yes"}, {"id": "no"}], "as": "answer"}
EACH = {"id": "each", "for_each": "goals", "as": "goal", "do": [{"id": "prepare", "call": "prepare", "input": "goal"}]}
HEAD = "from flowworld.solutions import {names}\nfrom esoi.runtime.run_a_solution_flow.flow_function import ask_person, at_most, flow, keep\nimport uuid\n\n\n@flow(\"flowworld\")\ndef the_flow(goals={goals}):\n"

# each flow, written both ways
FLOWS = {
    "plan-and-ask": ([PLAN, ASK], '''
    week = plan_week(goals)
    ask_person("Is this week right?", show=week, choices=("yes", "no"))
    return week'''),
    "prepare-first": ([EACH, PLAN, ASK], '''
    for goal in goals:
        prepare(goal)
    week = plan_week(goals)
    ask_person("Is this week right?", show=week, choices=("yes", "no"))
    return week'''),
    "prepare-each": ([EACH, PLAN], '''
    for goal in goals:
        prepare(goal)
    week = plan_week(goals)
    return week'''),
    "until-right": ([{"id": "start", "bind": {"answer": "'no'"}},
                     {"id": "again", "repeat_until": "answer == 'yes'", "max": 2, "do": [ PLAN, ASK]}], '''
    for attempt in at_most(2):
        week = plan_week(goals)
        if ask_person("Is this week right?", show=week, choices=("yes", "no")) == "yes":
            break
    return week'''),
    "typed": ([{"id": "typed", "call": "typed-week", "input": "goals", "as": "week"}, {"id": "ask", "pause": "Go on?", "choices": [{"id": "yes"}], "as": "answer"},
               {"id": "first", "call": "first-day", "input": "week", "as": "week"}], '''
    week = typed_week(goals)
    ask_person("Go on?", choices=("yes",))
    week = first_day(week)
    return week'''),
    "ask-with-a-code": ([{"id": "make", "call": "read-weather", "input": "goals", "as": "code"}, {"id": "ask", "pause": "Go on?", "show": "code", "choices": [{"id": "yes"}], "as": "answer"}, {"id": "end", "bind": {"week": "'finished'"}}], '''
    code = keep(uuid.uuid4).hex
    ask_person("Go on?", show=code, choices=("yes",))
    return "finished"'''),
    "plan-by-weather": ([{"id": "plan", "call": "plan-outside", "input": "goals", "as": "week"}, {"id": "ask", "pause": "Go on?", "choices": [{"id": "yes"}], "as": "answer"}], '''
    week = plan_outside(goals)
    ask_person("Go on?", choices=("yes",))
    return week'''),
    "open-then-ask": ([{"id": "open", "call": "open-calendar", "input": "goals", "as": "calendar"}, {"id": "ask", "pause": "Go on?", "show": "goals", "choices": [{"id": "yes"}], "as": "answer"},
                       {"id": "read", "call": "read-calendar", "input": "calendar", "as": "week"}], '''
    calendar = open_calendar(goals)
    ask_person("Go on?", show=goals, choices=("yes",))
    return read_calendar(calendar)'''),
    "open-then-ask-blindly": ([{"id": "open", "call": "open-calendar", "input": "goals", "as": "calendar"}, {"id": "ask", "pause": "Go on?", "choices": [{"id": "yes"}], "as": "answer"}], '''
    calendar = open_calendar(goals)
    ask_person("Go on?", choices=("yes",))
    return "asked"'''),
    "plan-then-fail": ([PLAN, {"id": "fail", "call": "fail-once", "input": "goals", "as": "week"}], '''
    week = plan_week(goals)
    week = fail_once(goals)
    return week'''),
    "ask-only-when-many": ([PLAN, {"id": "many", "if": "len(goals) > 2", "then": [ASK], "else": []}], '''
    week = plan_week(goals)
    if len(goals) > 2:
        ask_person("Is this week right?", show=week, choices=("yes", "no"))
    return week'''),
}

RUN = '''
import json, sys
from pathlib import Path
from esoi.structure.intent_registry import config as config_module
from esoi.runtime.run_a_solution_flow import run_records
import importlib
asked = json.loads(sys.argv[1])
flow_run = importlib.import_module(asked["runs"])
found = config_module.load(Path.cwd())
config = found[0] if isinstance(found, tuple) else found
said = []
flow_run.run_flow(config, "flowworld", apply=not asked.get("show"), budget=asked.get("budget"), answers=asked.get("answers"), say=lambda line: said.append(str(line)))
flow, error = flow_run.flow_of(config, "flowworld")
print("RESULT " + json.dumps({"record": run_records.flow_record("flowworld", config.root) if not asked.get("show") else {}, "said": said, "error": error,
    "shown": [s["call"] for s in flow_run.all_steps((flow or {}).get("steps") or []) if "call" in s]}, default=str))
'''


def written_as_data(name, goals):
    return "flow.json", json.dumps({"inputs": {"goals": goals}, "steps": FLOWS[name][0]})


def written_as_function(name, goals):
    body = FLOWS[name][1]
    names = [n for n in ("plan_week", "prepare", "typed_week", "first_day", "fail_once", "open_calendar", "read_calendar", "plan_outside") if f"{n}(" in body]
    return "flow.py", HEAD.format(names=", ".join(names or ["plan_week"]), goals=repr(goals)) + body.strip("\n") + "\n"


def runner(write, runs):
    """The implementation that writes its flows with ``write`` and runs them with the module ``runs``."""
    def run(kind, args):
        with tempfile.TemporaryDirectory() as folder:
            return Project(Path(folder).resolve(), write, args["flow"], args.get("goals") or ["write", "rest"], runs.__name__).act(args["acts"])
    return run


class Project:
    def __init__(self, root, write, flow, goals, runs="esoi.runtime.run_a_solution_flow.flow_run"):
        self.runs = runs
        self.root, self.write, self.flow, self.goals = root, write, flow, goals
        self.code = {"ORDERING": "ordering", "REVERSED": "False", "BROKEN": "True"}
        (root / "flowworld").mkdir()
        (root / "esoi").mkdir()
        (root / "esoi.toml").write_text('package = "flowworld"\nrecords.template_version = 15\n')
        (root / "esoi/intent.csv").write_text("intent_id,name,vision_statement\nflowworld,Good weeks,Every week is a good one.\n")
        chosen = {"order-goals": "ordering", **dict.fromkeys(("plan-week", "prepare", "typed-week", "first-day", "fail-once", "open-calendar", "read-calendar", "read-weather", "plan-outside"), "simple")}
        (root / "esoi/solutions.csv").write_text("solution_id,name,selected\n" + "".join(f"{sid},{sid},{name}\n" for sid, name in chosen.items()))
        (root / "esoi/implementations.csv").write_text("implementation_id,solution_id,name,artifacts\n" + "".join(f"{sid}:{name},{sid},{name},flowworld/solutions.py\n" for sid, name in chosen.items()))
        (root / "flowworld/__init__.py").write_text("from pathlib import Path\nfrom esoi.runtime.assemble_by_name.assemble import Assembler\nfrom esoi.runtime.assemble_by_name.entry import runner\n\n"
                                                    "run = runner(Assembler('flowworld', Path(__file__).parent, modules=('flowworld.solutions',), records=Path(__file__).resolve().parents[1]))\n")
        (root / "work").write_text("")
        self.last, self.outcomes, self.shown = {}, [], []
        self.save()

    def save(self):
        text = SOLUTIONS
        for name, value in self.code.items():
            text = text.replace(name, value)
        (self.root / "flowworld/solutions.py").write_text(text)
        for old in ("flow.json", "flow.py"):
            (self.root / "esoi" / old).unlink(missing_ok=True)
        name, text = self.write(self.flow, self.goals)
        (self.root / "esoi" / name).write_text(text)

    def python(self, asked):
        import esoi
        env = {**os.environ, "FLOW_WORK_LOG": str(self.root / "work"), "ESOI_REUSE_DIR": str(self.root / "cache"), "PYTHONDONTWRITEBYTECODE": "1",
               "PYTHONPATH": os.pathsep.join([str(self.root), str(Path(esoi.__file__).resolve().parents[1])]), "ESOI_ASK_MODEL": ""}
        done = subprocess.run([sys.executable, "-c", RUN, json.dumps({**asked, "runs": self.runs})], cwd=self.root, env=env, capture_output=True, text=True, timeout=120)
        found = [line for line in done.stdout.splitlines() if line.startswith("RESULT ")]
        if not found:
            raise RuntimeError(done.stderr[-1500:] or done.stdout[-1500:])
        return json.loads(found[-1][7:])

    def act(self, acts):
        for act in acts:
            (what, value), = act.items()
            if what in ("run", "answer"):
                answers = {self.last["record"]["pause"]["step"]: value} if what == "answer" else None
                self.last = self.python({"answers": answers, "budget": value if what == "run" and value else None})
                self.outcomes.append(self.last["record"].get("outcome") or self.last["error"])
                self.shown = self.last["shown"]
            elif what == "show":
                self.shown = self.python({"show": True})["shown"]
            else:
                if what == "edit":
                    self.flow = value
                elif what == "goals":
                    self.goals = value
                elif what == "replace":
                    self.code.update(value)
                self.save()
        record = self.last.get("record") or {}
        worked = (self.root / "work").read_text().split("\n")[:-1]
        values = record.get("values") or {}
        pause = record.get("pause") or {}
        return {"outcomes": self.outcomes, "worked": worked, "question": [pause["question"], pause.get("shown")] if pause else [], "result": values.get("result", values.get("week")),
                "shown": sorted(set(self.shown)), "unshown": sorted({w.split()[0] for w in worked} - set(self.shown)), "why": record.get("why", "")}
