"""Random stories of a solution, told in the three ways ESOI is told anything, and a small model of what a person would expect after each step.

The model is plain dictionaries, written from what a person would say of the story, and asks ESOI nothing. A story is played through the form an AI fills in, through single commands and at a terminal; after
every step what ESOI holds, the main page, ``esoi next`` and ``esoi find`` are compared with the model, and every command that ``esoi next`` offers is run in a copy. ``mismatches`` names each by its cause."""
from __future__ import annotations

import builtins
import contextlib
import datetime
import io
import json
import os
import random
import re
import shlex
import shutil
import sys
from pathlib import Path
from typing import Any, Callable, Dict, List, Tuple

from esoi import __main__ as cli
from esoi.structure.intent_registry.who_writes import AGENT_VARIABLES

NAME, WORDS, NEVER, COUNTS = "Fill the quiet days", "Ring round on Tuesdays, before noon", "Somebody feels pressed", "Extra clients on a quiet day"
OTHER, OTHER_WORDS = "Fill the quiet evenings", "Open late on Thursdays"      # a second solution whose name resembles the first
WAYS = ("Offer a weekday", "Offer a weekday evening", "Message old clients", "Fill the quiet days by phone", "A deal with the gym")
HARMS = ("one was upset", "one was upset again", "somebody left early")
LATER, TODAY = "2990-02-05", datetime.date.today().isoformat()
FORM, COMMANDS, TYPED = "form", "commands", "typed"
COUNTED, LESS, UNSURE, WORKED = "a number, and more is better", "a number, and less is better", "a number, and nobody said yet what is better", "it worked or it didn't"
#: How somebody writes what they counted, and what each stands for.
AMOUNTS: Dict[str, Callable[[int], str]] = {"a count": str, "a share": lambda n: f"{n}/10", "money": lambda n: f"€{n * 310 + 0.5:.2f}", "hours": lambda n: f"{n}.5"}
#: What somebody says that is no result as it stands: words, good and bad, and amounts that can be read in two ways or stand with a unit.
SENTENCES = ("nobody came at first and then a few did", "I spent it all on Friday night and I am ashamed", "3200 euros", "6:30", "6 hours")
HOW_CHOSEN = ("line and words", "line and id", "line and number", "words", "id")


# ---- what a person would expect ------------------------------------------------------------------------------------------------------------------------------------------------------------

def told(model: Dict[str, Any], step: Tuple[Any, ...]) -> None:
    """What a step of the story changes, for whoever was told it."""
    what, *rest = step
    ways = model["ways"]
    if what == "add":
        ways[rest[0]] = {"is": "idea", "why": "", "went": [], "said": [], "waits": [], "last": "", "harm": ""}
    elif what == "choose":
        chosen, using = rest[0], used(model)
        model["loose"] = False
        if len(using) == 1 and using[0] not in chosen:      # one way takes the place of the one way there was
            ways[using[0]]["is"] = "idea"
        for way in chosen:
            ways[way].update({"is": "in use", "why": rest[1] if ways[way]["is"] != "in use" or len(chosen) == 1 else ways[way]["why"], "harm": ""})
        model["day"] = model["day"] if (len(using) > 1 or len(chosen) > 1 and set(using) <= set(chosen)) and model["day"] > TODAY else ""      # a decision about the one way answers the day it was to be looked at; one that comes beside it doesn't
    elif what == "went":
        ways[rest[0]]["went" if model["better"] else "waits"].append(rest[1])      # while nobody said whether more is better, it is what they said and nothing is worked out of it
        ways[rest[0]]["last"] = rest[1]
    elif what == "said":
        ways[rest[0]]["said"].append(rest[1])
        ways[rest[0]]["last"] = rest[1]
    elif what == "better":
        model["better"] = rest[0]
        for one in ways.values():
            one["went"], one["waits"] = one["went"] + one["waits"], []
    elif what == "stop":
        model["day"] = "" if model["day"] == TODAY and rest[0] in used(model) else model["day"]      # to stop what they do answers the day; to rule out another way doesn't
        ways[rest[0]].update({"is": "stopped", "why": rest[1], "harm": ""})
    elif what == "harm":
        ways[rest[0]].update({"harm": rest[1]})
        model["harms"].append(rest[1])
        ways[rest[0]]["went"].append(rest[2])
        ways[rest[0]]["last"] = rest[2]
    elif what == "keep":      # knowing what happened
        ways[rest[0]].update({"harm": "", "kept": True, "is": "in use", "why": rest[1]})
        model["loose"] = False
        model["day"] = model["day"] if len(used(model)) > 1 and model["day"] > TODAY else ""
    elif what == "take back":      # then nobody has answered for what happened any more
        model["loose"] = True
        for one in ways.values():
            one["harm"] = one["harm"] or ("again" if one["is"] == "in use" and one.get("kept") else "")
    elif what == "intent":
        model["others"].append(rest[0])
    elif what in ("day", "day comes"):
        model["day"] = LATER if what == "day" else TODAY


def used(model: Dict[str, Any]) -> List[str]:
    chosen = [way for way, one in model["ways"].items() if one["is"] == "in use"]
    return chosen or [way for way, one in model["ways"].items() if one["is"] == "idea" and len(model["ways"]) == 1]      # the only way there is needs no choice


def next_step(model: Dict[str, Any], rnd: random.Random) -> Tuple[Any, ...]:
    """Something that can happen now."""
    ways, using = model["ways"], used(model)
    free = [way for way in WAYS if way not in ways]
    left = [way for way, one in ways.items() if one["is"] != "stopped"]
    harmed = [way for way in using if ways[way]["harm"]]
    if harmed:      # nothing is done before this is decided
        return rnd.choice([("keep", harmed[0], "only those who agreed"), ("stop", harmed[0], "one was upset")])
    harms = [what for what in HARMS if what not in model["harms"]]
    can: List[Tuple[Any, ...]] = [("add", rnd.choice(free))] if free else []
    if left:
        can += [("choose", [rnd.choice(left)], rnd.choice(["it costs no evening", "they asked for it"]), rnd.choice(HOW_CHOSEN))]
        can += [("choose", rnd.sample(left, 2), "both fit", rnd.choice(HOW_CHOSEN))] * 2 if len(left) > 1 else []
        way = rnd.choice(using or left)
        can += [("went", way, result(model, rnd, ways[way]))] * 3
        can += [("said", way, rnd.choice([text for text in SENTENCES if text not in ways[way]["said"]]))] if len(ways[way]["said"]) < len(SENTENCES) else []
    waits = [(way, one["waits"][0]) for way, one in ways.items() if one["waits"] and one["is"] != "stopped"]
    can += [("better", rnd.choice(["higher", "lower"]), *waits[0])] * 2 if waits else []
    can += [("intent", "Sleep better")] if not model["others"] else []
    if using:
        can += [("harm", rnd.choice(using), harms[0], "fail" if model["kind"] == WORKED else AMOUNTS[model["amounts"]](2))] if harms else []
        can += [("day",)] if not model["day"] else []
        can += [("take back", "we think again")] if len(using) == 1 or not any(one.get("kept") for one in ways.values()) else []
    can += [("said", way, SENTENCES[1]) for way, one in ways.items() if one["is"] == "stopped" and SENTENCES[1] not in one["said"]][:1]      # what was stopped can still be spoken of
    can += [("day comes",)] if model["day"] == LATER else []
    can += [("stop", way, "too much work") for way in rnd.sample(left, min(len(left), 2))]
    return rnd.choice(can)


def result(model: Dict[str, Any], rnd: random.Random, one: Dict[str, Any]) -> str:
    """A result of a way. While it only waits, the same number again would be the same words again, so it is another one."""
    if model["kind"] == WORKED:
        return rnd.choice(["pass", "pass", "fail"])
    return AMOUNTS[model["amounts"]](rnd.choice([n for n in range(1, 10) if AMOUNTS[model["amounts"]](n) not in one["waits"]]))


def value(said: str) -> float:
    """What a person reads in a result."""
    of, _, out_of = said.strip("€").partition("/")
    return float(of) / float(out_of or 1)


# ---- the three ways in ---------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Project:
    """One project, told the story in one way."""

    def __init__(self, root: Path, how: str, ways: List[str], kind: str = COUNTED, amounts: str = "a count") -> None:
        self.root, self.how, self.kind, self.amounts, self.faults = root, how, kind, amounts, []
        self.beside: Dict[Tuple[str, str], str] = {}      # what stood beside a number that only waited, to say the same again
        self.log: List[str] = []
        root.mkdir(parents=True)
        self.run("init")
        getattr(self, f"begin_{'form' if how == FORM else 'commands'}")(ways)

    def run(self, line: Any, ai: bool = False, typed: Any = None) -> str:
        words = shlex.split(line) if isinstance(line, str) else [str(word) for word in line]
        out, was, before = io.StringIO(), Path.cwd(), {k: os.environ.get(k) for k in AGENT_VARIABLES}
        for key in before:      # a person runs it, whoever runs the test
            os.environ.pop(key, None)
        if ai:
            os.environ["AI_AGENT"] = "1"
        os.chdir(self.root)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out), typing(out, typed):
                try:
                    self.code = cli.main(words)
                except SystemExit as stopped:
                    self.code = stopped.code or 0
                except Exception as error:      # noqa: BLE001 - a crash is a finding of its own
                    self.code = 99
                    print(f"{type(error).__name__}: {error}", file=out)
        finally:
            os.chdir(was)
            for key, value in before.items():
                os.environ.pop(key, None)
                if value is not None:
                    os.environ[key] = value
        self.log.append(f"{'AI ' if ai else ''}$ esoi {shlex.join(words)}  [{self.code}]")
        return out.getvalue()

    def tell(self, line: Any, **more: Any) -> str:
        said = self.run(line, **more)
        if self.code:
            self.faults.append(("a step of the story is refused", f"{self.log[-1]}\n{said}"))
        return said

    def answer(self, said: str, theirs: bool = False, **given: Any) -> str:
        (self.root / "said.json").write_text(json.dumps({"said": said, **given}), encoding="utf-8")
        if theirs:      # words that say no result: whoever fills in the form for them says that they are the person's
            return self.tell("answer weekdays --from said.json --by person --apply", ai=True)
        return self.tell("answer weekdays --from said.json --apply" if (self.root / "esoi" / "problems.csv").exists() and self.ident else "answer --new --from said.json --apply", ai=True)

    ident = line = about = ""

    @property
    def measure(self) -> str:
        return COUNTS + {COUNTED: " (more is better)", LESS: " (less is better)"}.get(self.kind, "")

    def ids(self) -> None:
        from esoi.structure.intent_registry.tables import read_csv
        self.ident = next(row["solution_id"] for row in read_csv(self.root / "esoi" / "solutions.csv") if "evenings" not in row["solution_id"] and "late" not in row["solution_id"])
        self.line = next((row["applied_id"] for row in read_csv(self.root / "esoi" / "applied_solutions.csv") if row["origin"].endswith(f"/{self.ident}")), "")

    def begin_form(self, ways: List[str]) -> None:
        def line(name: str, words: str) -> List[Dict[str, Any]]:
            return [{"about": "solution", "answer": words, "origin": "stated", "words": words, "new": {"name": name, "purpose": "More clients"}},
                    *([] if self.kind == WORKED else [{"about": "measure", "for": words, "answer": self.measure, "origin": "stated", "words": COUNTS}])]
        said = f"I am booked on weekdays. Tuesdays stay empty. {WORDS}. {OTHER_WORDS}. {COUNTS}. {NEVER}. {'. '.join(ways)}"
        self.answer(said, answers=[
            {"about": "intent", "field": "name", "answer": "Weekdays", "origin": "stated", "words": "weekdays"}, {"about": "intent", "field": "vision_statement", "answer": "I am booked on weekdays", "origin": "stated", "words": "I am booked on weekdays"},
            {"about": "problem", "answer": "Tuesdays stay empty", "origin": "stated", "words": "Tuesdays stay empty"}, *line(NAME, WORDS), *line(OTHER, OTHER_WORDS),
            {"about": "knowledge", "for": WORDS, "field": "never", "answer": NEVER, "origin": "stated", "words": NEVER}, *({"about": "way", "for": WORDS, "answer": way, "origin": "stated", "words": way} for way in ways)], choose=[WORDS])
        self.ids()

    def begin_commands(self, ways: List[str]) -> None:
        self.tell('intent add weekdays --vision "I am booked on weekdays" --by person --apply')
        self.tell('specs add weekdays problem "Tuesdays stay empty" --apply')
        if self.how == TYPED:      # what somebody alone would do is a solution of its own
            self.tell(["answer", "weekdays", "--option", WORDS, "--option", OTHER_WORDS, "--choose", WORDS, "--apply"])
            self.tell(["answer", "weekdays", "--does-it", WORDS, "--apply"])
            self.ids()
            if self.kind != WORKED:
                self.tell(["specs", "add", "weekdays", "metric", self.measure, "--solution", self.ident, "--apply"])
        else:
            for name in (NAME, OTHER):
                self.tell(["new", "solution", "-".join(name.lower().split()), name, "--apply"])
                if self.kind != WORKED:
                    self.tell(["new", "metric", "-".join(name.lower().split()), COUNTS, *{COUNTED: ["--higher-is-better"], LESS: ["--lower-is-better"]}.get(self.kind, []), "--apply"])
            self.tell(["apply", "-".join(NAME.lower().split()), "--to", "weekdays", "--answer", WORDS, "--by", "person", "--apply"])
        self.ids()
        self.tell(["answer", self.ident, f"What must not happen to anyone: {NEVER}", "--apply"])
        for way in ways:
            self.step(("add", way), {})
        if self.how == TYPED:      # what is asked before the first try is passed over
            self.run(f"next{self.about}", typed=lambda screen: "skip" if re.search("Before you try it|How will you tell", asked(screen)) else None)

    # -- a step

    def step(self, step: Tuple[Any, ...], model: Dict[str, Any]) -> None:
        what, *rest = step
        if what == "day comes":
            path = self.root / "esoi" / "knowledge.csv"
            path.write_text(path.read_text(encoding="utf-8").replace(LATER, TODAY), encoding="utf-8")
            self.run("readmes")
            return
        if what == "intent":
            return self.another_intent(rest[0])
        if self.how == FORM and what in ("add", "choose", "went", "said", "stop", "better"):
            return self.in_the_form(what, rest, model)
        if self.how == TYPED and self.at_the_terminal(what, rest, model):
            return None
        if self.how == TYPED and what == "keep":
            self.faults.append(("next: a harm is not asked about at the terminal", self.run(f"next{self.about}", typed=lambda screen: None)))
        self.by_command(what, rest, model)
        return None

    def another_intent(self, name: str) -> None:
        """Something else that they want, and that has nothing to do with the first."""
        ident = "-".join(name.lower().split())
        if self.how == FORM:
            words = [{"about": "intent", "field": field, "answer": name, "origin": "stated", "words": name} for field in ("name", "vision_statement")]
            (self.root / "other.json").write_text(json.dumps({"said": name, "answers": words}), encoding="utf-8")
            self.tell("answer --new --from other.json --apply", ai=True)
        else:
            self.tell(["intent", "add", ident, "--vision", name, *(["--peer"] if self.how == TYPED else []), "--by", "person", "--apply"])
            if self.how == COMMANDS:      # said after it: it helps none of the first one's solutions
                self.tell(["place", ident, "--solution", "none", "--apply"])
        self.about = " weekdays"

    def token(self, way: str, how: str) -> str:
        """A way as somebody names it in a choice."""
        from esoi.structure.intent_registry.tables import read_csv
        key = next(row["implementation_id"].partition(":")[2] for row in read_csv(self.root / "esoi" / "implementations.csv") if row["solution_id"] == self.ident and row["name"] == way)
        number = next((m[1] for m in re.finditer(r"^ +(\d+) +(.+?) +\[", self.run(["answer", "weekdays", "--options", self.line]), re.M) if m[2] == way), "?") if how == "line and number" else ""
        return {"line and words": f"{self.line}:{way}", "line and id": f"{self.line}:{key}", "line and number": f"{self.line}:{number}", "words": way, "id": key}[how]

    def in_the_form(self, what: str, rest: List[Any], model: Dict[str, Any]) -> None:
        one = {"for": self.line, "origin": "stated"}
        if what == "add":
            self.answer(rest[0], answers=[{**one, "about": "way", "answer": rest[0], "words": rest[0]}])
        elif what == "choose":
            self.answer(rest[1], choose=[self.token(way, rest[2]) for way in rest[0]], reason=rest[1])
        elif what in ("went", "said"):
            self.answer(rest[1], what == "said", answers=[{**one, "about": "outcome", "field": rest[0], "answer": rest[1], "words": rest[1], }])
        elif what == "better":
            self.answer(rest[2], answers=[{**one, "about": "outcome", "field": rest[1], "answer": rest[2], "words": rest[2], "better": rest[0]}])
        else:
            self.answer(rest[1], answers=[{**one, "about": "dropped", "field": rest[0], "answer": rest[1], "words": rest[1], "tried": "one week", "first_if": "somebody helps"}])

    def by_command(self, what: str, rest: List[Any], model: Dict[str, Any]) -> None:
        using = used(model) if model else []
        if what == "add":
            self.tell(["new", "implementation", self.ident, rest[0], "--apply"])
        elif what == "choose" and self.how == COMMANDS and rest[2] in ("words", "id"):
            self.tell(["answer", "weekdays", *(w for way in rest[0] for w in ("--choose", self.token(way, rest[2]))), "--because", rest[1], "--apply"])
        elif what == "better":
            self.tell(["attest", self.ident, rest[1], "--result", rest[2], f"--{rest[0]}-is-better", "--nothing-crossed", "--reason", self.beside.get((rest[1], rest[2]), "")])
        elif what == "choose":
            self.tell(["override", self.ident, *(w for way in rest[0] for w in ("--implementation", way)), "--why", rest[1], "--by", "Lina", "--apply"])
        elif what in ("went", "harm"):
            beside = f"time {sum(len(one['went'] + one['waits']) for one in model['ways'].values()) + 1}"      # the same words again would complete the first note
            self.beside[rest[0], rest[1]] = beside
            self.tell(["attest", self.ident, rest[0], "--result", rest[2] if what == "harm" else rest[1], *(["--crossed", rest[1], "--by", "Lina"] if what == "harm" else ["--nothing-crossed", "--reason", beside])])
        elif what == "said":
            self.tell(["answer", self.ident, f"How it went with {rest[0]} on {TODAY}: {rest[1]}", "--apply"])
        elif what == "stop":
            self.tell(["override", self.ident, "--ruled-out", f"{rest[0]}: {rest[1]}", "--by", "Lina", "--apply"])
        elif what == "keep":
            self.tell(["override", self.ident, "--implementation", rest[0], "--why", rest[1], "--by", "Lina", "--apply"])
        elif what == "take back":
            self.tell(["override", self.ident, "--lift", "--why", rest[0], "--by", "Lina", "--apply"])
        elif what == "day":
            self.tell(["answer", self.ident, "--look", LATER, "--apply"])
        assert using is not None

    def at_the_terminal(self, what: str, rest: List[Any], model: Dict[str, Any]) -> bool:
        """Answer what ``esoi next`` asks where the step is an answer to it. True when it took it."""
        if what not in ("went", "keep", "stop", "choose", "better"):
            return False
        taken: List[str] = []

        def reply(screen: str) -> Any:
            question = asked(screen)
            shown = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", screen)
            named = len(taken) > 0 or bool(re.search(rf"(?:How to do it|this way:) +{re.escape(str(rest[0]))}(?! by phone| evening)", shown)) and len(used(model)) < 2
            numbered = dict((m[2].strip(), m[1]) for m in re.finditer(r"^\s+(\d)\.? +(.+)$", question, re.M))
            plain_question = " ".join(question.split())
            if what == "choose" and not taken and "from now on?" in plain_question:
                those = [next((number for label, number in numbered.items() if label.removeprefix("Go on with ") == way), "") for way in rest[0]]
                return " and ".join(those) if all(those) else None
            if what == "choose" and taken:
                return rest[1] if "Why?" in question else "Lina" if "name" in question.lower() else None
            if what == "went" and "Which one did you do" in question and rest[0] in numbered:
                return numbered[rest[0]]
            if what == "better":
                return next((number for label, number in numbered.items() if label.startswith("More of it" if rest[0] == "higher" else "Less of it")), None) if not taken else None
            if what == "went" and self.kind == WORKED and taken and "What happened" in plain_question:
                return "nobody came"
            if what == "went" and self.kind == WORKED and "1" in numbered.values() and "How did it go" in plain_question and named:
                return next((number for label, number in numbered.items() if ("didn't" in label) == (rest[1] == "fail")), None)
            if what == "went" and self.kind != WORKED and ("umber" in question or "result such as" in question) and named:
                return rest[1]
            if what in ("keep", "stop") and "Stop it, keep it or change it" in plain_question and numbered and not taken:
                return "1" if what == "keep" else "2"
            if what in ("keep", "stop") and taken and "Who decides" in plain_question:
                return "Lina"
            if what in ("keep", "stop") and taken and rest[1] not in taken and re.search("Why may it go on|What happened", plain_question):
                return rest[1]
            return None

        def typed(screen: str) -> Any:
            if "done" in taken and not re.search(r"What happened", " ".join(asked(screen).split())):
                return None
            said = reply(screen)
            if said is not None:
                taken.append(said)
                if what == "went" and "Which one did you do" not in asked(screen) and (said == rest[1] or self.kind == WORKED and "How did it go" in " ".join(asked(screen).split())):
                    taken.append("done")
            return said
        said = self.run(f"next{self.about}", typed=typed)
        if not taken:      # what to do is shown first, and how it went is asked the next time
            said = self.run(f"next{self.about}", typed=typed)
        if self.code:
            self.faults.append(("the terminal ends with an error", said))
        return bool(taken) and (what != "went" or "done" in taken)


def asked(screen: str) -> str:
    """The question that a screen ends with, as it is read."""
    bare = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", screen)
    return bare[bare.rfind("\n? ") + 1:]


@contextlib.contextmanager
def typing(out: io.StringIO, typed: Any) -> Any:
    """A person at a terminal, where ``typed`` says what they type after what they see; None ends it as Ctrl-D does."""
    if typed is None:
        yield
        return

    class Keys(io.StringIO):
        def isatty(self) -> bool:
            return True

    def ask(prompt: str = "") -> str:
        said = typed(out.getvalue())
        if said is None:
            raise EOFError
        print(f"{prompt}{said}")
        return said
    was, real, out.isatty = sys.stdin, builtins.input, lambda: True      # type: ignore[method-assign]
    terminal = {name: os.environ.get(name) for name in ("TERM", "NO_COLOR")}
    sys.stdin, builtins.input = Keys(), ask
    os.environ["TERM"] = "xterm"      # a machine without a terminal, as in a build, has none, and the questions then look different
    os.environ.pop("NO_COLOR", None)
    try:
        yield
    finally:
        sys.stdin, builtins.input = was, real
        for name, value in terminal.items():
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value


# ---- what ESOI says, compared with the model -----------------------------------------------------------------------------------------------------------------------------------------------

def holds(project: Project) -> Dict[str, Any]:
    """What ESOI holds, in the shape of the model."""
    from esoi.optimization.leaderboard import noted_by_hand, noted_standing, ways_side_by_side
    from esoi.structure.intent_registry import config, registry
    from esoi.structure.intent_registry.specs import is_archived
    here = config.load(project.root)
    loaded, sid = registry.load(here), project.ident
    using, tries = ways_side_by_side.in_use(loaded, sid), noted_by_hand.tries(here, sid)
    keys = {i["implementation_id"].split(":", 1)[-1]: i for i in loaded.implementations if i.get("solution_id") == sid}
    return {"ways": {i["name"]: {"is": "in use" if key in using else "stopped" if is_archived(i) else "idea", "went": [("pass" if t.result.value else "fail") if project.kind == WORKED else t.said for t in tries if t.impl == key],
                                 "harm": bool(noted_standing.crossed_since(here, loaded, sid, key)) if key in using else False} for key, i in keys.items()},
            "day": str(noted_by_hand.day_to_look(here, sid) or ""), "never": noted_by_hand.answers(here, sid).get("never", "")}


def expected(model: Dict[str, Any]) -> Dict[str, Any]:
    using = used(model)
    return {"ways": {way: {"is": "in use" if way in using else one["is"], "went": one["went"], "harm": bool(one["harm"])} for way, one in model["ways"].items()}, "day": model["day"], "never": NEVER}


def part(text: str, begins: str, ends: str) -> str:
    return (text.partition(begins)[2]).partition(ends)[0]


def compared(project: Project, model: Dict[str, Any], last: Tuple[Any, ...]) -> List[Tuple[str, str]]:
    out: List[Tuple[str, str]] = []
    using, ways = used(model), model["ways"]
    stopped = [way for way, one in ways.items() if one["is"] == "stopped"]

    def wrong(cause: str, detail: Any = "") -> None:
        out.append((cause, str(detail)))
    held, want = holds(project), expected(model)
    for way in want["ways"]:
        for key in ("is", "went", "harm"):
            if held["ways"].get(way, {}).get(key) != want["ways"][way][key]:
                wrong(f"state: {key} of a way", f"{way}: {held['ways'].get(way, {}).get(key)} for {want['ways'][way][key]}")
    if set(held["ways"]) != set(want["ways"]):
        wrong("state: the ways", set(held["ways"]) ^ set(want["ways"]))
    for key in ("day", "never"):
        if held[key] != want[key]:
            wrong(f"state: {key}", f"{held[key]!r} for {want[key]!r}")

    # the main page
    page = (project.root / "esoi" / "README.md").read_text(encoding="utf-8")
    applies = part(page, "## What it applies", "\n## ")
    decided = part(page, "## Already decided", "\n## ")
    mine = page[page.rfind("\n### [" + (NAME if project.how != TYPED else "Ring round")):].partition("\n### [")[2].partition("\n### ")[0]
    if WORDS not in applies:
        wrong("page: the person's words are gone", applies)
    if "Nothing is written here yet" in page:
        wrong("page: nothing is written here yet")
    if re.search(rf"Ruled out: (?:{NAME}|{WORDS})[,.]", page) or "Ruled out" in applies.split(OTHER_WORDS)[0]:
        wrong("page: the solution is ruled out", decided + applies)
    for way, one in ways.items():
        row = next((line for line in mine.splitlines() if line.startswith("| ") and re.match(rf"\| (?:\W*)?{re.escape(way)} \(", line)), "")
        if way not in stopped and not row:
            wrong("page: a way is not in the table", f"{way}\n{mine}")
        if row and row.rstrip().endswith("in use |") != (way in using):
            wrong("page: in use in the table", row)
        if one["went"] and row and model["kind"] != WORKED and not any(one["went"][-1] in cell for cell in row.split("|")[2:4]):
            wrong("page: a result is missing in the table", row)
        if row and not one["went"] and "no result yet" not in row:
            wrong("page: a result of another way in the table", row)
        if way in stopped and f"Ruled out: {way}, because: {one['why']}" not in decided:
            wrong("page: a stopped way is not said to be ruled out", f"{way}: {decided}")
        if way not in stopped and re.search(rf"Ruled out: {re.escape(way)}[,.]", decided):
            wrong("page: a way that goes on is ruled out", f"{way}: {decided}")
    named = " ".join(re.findall(r"\*\*Way in use(?:, beside it)?:\*\* (.*)", mine)).replace("None chosen yet", "")
    if bool(named) != bool(using) or [w for w in ways if re.search(rf"\[{re.escape(w)}\]", named)] != [w for w in ways if w in using]:
        wrong("page: the way in use", f"{named} for {using}")
    lines = re.findall(r"  - (.*)How it went last: (.*)", applies)
    for way in (using or ways):      # the latest thing that was said, a number or not, good or bad
        last = {"pass": "it went well", "fail": "it didn't go well"}.get(ways[way]["last"], ways[way]["last"])
        if last and not any(last in line and (named == f"{way}. " or not named and using == [way]) for named, line in lines):
            wrong("page: how it went last", f"{way}: {last}\n{applies}")
    if len(lines) > sum(bool(ways[w]["last"]) for w in using or ways):
        wrong("page: how it went last, given to a way without a result", applies)

    for line in re.findall(r"Chosen, because: (.*)", applies.split(OTHER_WORDS)[0]):
        if not any(line.rstrip(".") == ways[way]["why"] for way in using):
            wrong("page: why it was chosen", f"{line}: {ways}")
    if any(re.search(rf"{re.escape(way)} \(.*stopped until somebody decides", page) for way in stopped):
        wrong("page: a way that was stopped waits for a decision", mine)

    # which is better
    board = project.run("leaderboard")
    if not model["better"] and (found := re.findall(r".*(?:counts as better|Didn't work before|results propose).*", "\n".join([board, page, project.run(f"next{project.about} --once")]))):
        wrong("a direction nobody said", found)
    if model["better"] and model["kind"] != WORKED:
        mean = {way: sum(map(value, one["went"])) / len(one["went"]) for way, one in ways.items() if one["went"] and one["is"] != "stopped" and not one["harm"]}
        ids = {"-".join(way.lower().split()): way for way in mean}
        rows = part(board, f"{project.ident}, noted by hand", "How sure").splitlines()
        order = [ids[m[1]] for row in rows if "[crossed" not in row and (m := re.match(r" +(?:\* +)?([a-z-]+)  +\S", row)) and m[1] in ids]
        ranked = [mean[way] if model["better"] == "lower" else -mean[way] for way in order]
        if any(a > b + 1e-9 for a, b in zip(ranked, ranked[1:])):
            wrong("leaderboard: ranked the wrong way round", f"{model['better']}: {mean}\n{board}")

    # what has nothing to do with it
    for name in model["others"]:
        ident = "-".join(name.lower().split())
        its = (project.root / "esoi" / ident / "README.md").read_text(encoding="utf-8")
        if f"[{name}]" not in part(page, "## Beside it", "\n## ") and f"[{ident}]" not in part(page, "## Beside it", "\n## ") or "One level below" in page or "(sub-intent)" in page or "arises as" in its:
            wrong("page: an intent of its own is shown as a part", f"{page}\n{its}")
        if "carry it out" in (asks := project.run(f"next {ident} --once")):
            wrong("next: whether it helps is asked again", asks)

    # find
    for way, one in ways.items():
        found = project.run(["find", way])
        if project.code == 2 or project.code == 99:
            wrong("find: refused", found)
        says_out = bool(re.search(rf"Ruled out: {re.escape(way)}[,.]", found))
        if says_out != (way in stopped):
            wrong("find: ruled out", f"{way}: {found}")
        says_in = bool(re.search(rf"(?:Decided|In use|Also in use): {re.escape(way)}(?:[,.\n]|$)", found))
        if says_in != (way in using) and one["is"] != "idea" and not (model["loose"] and not says_in):      # what nobody chose, or took back, is no decision
            wrong("find: in use", f"{way} ({one['is']}): {found}")

    # next
    for ai in (False, True):
        said = project.run(f"next{project.about} --once", ai=ai)
        who = "AI" if ai else "person"
        harmed = [way for way in using if ways[way]["harm"]]
        if project.code:
            wrong("next: an error", said)
        if len(stopped) == len(ways):
            if "What else could you do?" not in said:
                wrong(f"next: no way is left, and it goes on ({who})", said)
            continue
        if any(re.search(rf"^ +(?:How to do it|Do it|Also done)?.*\b{re.escape(way)}(?! by phone| evening)\b", line) for way in stopped for line in said.splitlines() if "Learned" not in line and "idn't work" not in line):
            wrong("next: names a stopped way", said)
        if harmed:
            if "crossed a line" not in said or len([c for c in offered(said)]) < 3:
                wrong(f"next: a harm without its three choices ({who})", said)
        elif "You said" in said and any(f"“{text}" in said for one in ways.values() for text in one["said"] + one["waits"]):      # what somebody's words mean, and which way is better, is asked before anything else
            continue
        elif "THIS DIDN'T WORK" in said and model["kind"] == WORKED:      # what failed is looked at by itself, before anything else
            continue
        elif model["day"] == TODAY:
            if "has come" not in said:
                wrong(f"next: the day has come and is not said ({who})", said)
        elif model["day"] == LATER and LATER not in said:
            wrong(f"next: the coming day is hidden ({who})", said)
        elif not any(way in said for way in using or [w for w in ways if w not in stopped]) and "TODAY" not in said and any(one["is"] != "stopped" for one in ways.values()):
            wrong(f"next: names no way ({who})", said)
        for way in using if not harmed else ():
            if way not in said and not re.search(r"Which one from now on|What did you mean|What do these words mean|mean\b", said):
                wrong(f"next: a way in use is missing ({who})", f"{way} of {using}\n{said}")
    as_data = project.run(f"next{project.about} --json", ai=True)
    try:
        act = json.loads(as_data).get("act") or {}
        plain_next = project.run(f"next{project.about} --once", ai=True)
        for line in (act.get("command") or "").splitlines()[:1]:
            if line and line.split(" --")[0] not in plain_next:
                wrong("next: the JSON offers another command", f"{line}\n{plain_next}")
    except ValueError:
        wrong("next: no JSON", as_data)
    return out


BLANKS = {"WHY IT GOES ON": "it brings clients", "WHY THEY STAY": "both work", "WHY IT MAY GO ON, AND WHAT KEEPS IT SAFE": "only who agreed", "WHAT HAPPENED": "it went on", "WHAT YOU CHANGE SO THAT IT CAN'T HAPPEN AGAIN": "only by day", "YOUR ANSWER": "They said so",
          "YOUR REASON": "it brings more", ": WHY\"": ": tired\"", "YYYY-MM-DD": LATER, "RESULT": "5", "NUMBER": "5", "--by NAME": "--by Lina", "THEIR WORDS": "so they said"}


def offered(said: str) -> List[str]:
    return list(dict.fromkeys(m[1].strip() for m in re.finditer(r"^(?:.*?:)? +(esoi (?:answer|attest|override|new implementation|specs set) .+)$", said, re.M) if "--from FILE" not in m[1]))


def tried_out(project: Project, model: Dict[str, Any], seen: set) -> List[Tuple[str, str]]:
    """Every command that is offered now, run in a copy, with what it changed."""
    out: List[Tuple[str, str]] = []
    before = holds(project)
    for ai in (False, True):
        for command in offered(project.run(f"next{project.about} --once", ai=ai)):
            if (project.how, command) in seen:
                continue
            seen.add((project.how, command))
            ready = command
            some = shlex.quote(next((w for w, one in model["ways"].items() if one["is"] != "stopped"), ""))
            ready = ready.replace("--implementation NAME", f"--implementation {some}").replace("--implementation ANOTHER-WAY", f"--implementation {shlex.quote(next((w for w in reversed(model['ways']) if model['ways'][w]['is'] == 'idea'), ''))}").replace(f"attest {project.ident} NAME", f"attest {project.ident} {some}")
            for blank, text in {**BLANKS, **({"RESULT": "pass", "NUMBER": "5 --higher-is-better"} if project.kind == WORKED else {"RESULT": AMOUNTS[project.amounts](5), "NUMBER": AMOUNTS[project.amounts](5)})}.items():
                ready = ready.replace(blank, text)
            copy = object.__new__(Project)
            copy.__dict__.update(project.__dict__, root=project.root.parent / f"{project.root.name}-copy", log=[], faults=[])
            shutil.rmtree(copy.root, ignore_errors=True)
            shutil.copytree(project.root, copy.root)
            said = copy.run(ready.removeprefix("esoi "), ai=ai)
            if "Is more or less of it better" in said:      # which way is better is asked with the first number, and each answer is a command
                continue
            if copy.code:
                out.append(("an offered command is refused", f"{ready}\n{said}"))
                continue
            after = holds(copy)
            moved = {way for way in before["ways"] if after["ways"].get(way, {}).get("went") != before["ways"][way]["went"]}
            changed = {way for way in before["ways"] if after["ways"].get(way, {}).get("is") != before["ways"][way]["is"]}
            stops = re.search(r'--ruled-out "([^:"]+)', ready)
            chooses = " override " in f" {ready}" or "--wrong" in ready
            wanted = moved_by(ready)
            if wanted and len(moved) != 1 and not (moved and "-is-better" in ready):      # once it is said which way is better, all that waited for it are results
                out.append(("an offered result is not noted with one way", f"{ready}: {moved}\n{said}"))
            if not wanted and moved:
                out.append(("an offered command notes a result nobody gave", ready))
            if changed and not chooses and not (command.startswith("esoi new implementation") and len(before["ways"]) == 1):      # the only way there is needs no choice, and of two one has to be chosen
                out.append(("an offered command changes which way is in use", f"{ready}: {changed}"))
            if stops and {way for way in changed if after["ways"][way]["is"] == "stopped"} == set():
                out.append(("an offered stop stops nothing", ready))
            if stops and any(after["ways"][way]["is"] != before["ways"][way]["is"] for way in changed if after["ways"][way]["is"] != "stopped"):
                out.append(("an offered stop changes the other way", f"{ready}: {changed}"))
    return out


def moved_by(command: str) -> bool:
    return "--went" in command or command.startswith("esoi attest") and "--result" in command


def rows(project: Project) -> Dict[str, Any]:
    """What was written, without ids and days: the same for the same story."""
    from esoi.structure.intent_registry.tables import read_csv
    folder = project.root / "esoi"
    applied = [(row.get("implementation_id", "").partition(":")[2], row.get("application_answer") or WORDS, "option" in (row.get("state") or "")) for row in read_csv(folder / "applied_solutions.csv") if row["origin"].endswith(f"/{project.ident}")]
    solution = next(row for row in read_csv(folder / "solutions.csv") if row["solution_id"] == project.ident)
    ways = [(row["name"], bool(row.get("archived"))) for row in read_csv(folder / "implementations.csv") if row["solution_id"] == project.ident]
    return {"lines": sorted(applied), "selected": solution.get("selected", ""), "ways": sorted(ways)}


def play(root: Path, seed: int, steps: int, inputs: Tuple[str, ...] = (FORM, COMMANDS, TYPED)) -> Tuple[int, List[Tuple[str, str]]]:
    """One story, told in each way: how many steps it had, and every mismatch as ``(cause, the story up to there and what was seen)``."""
    rnd = random.Random(seed)
    first = rnd.sample(WAYS, rnd.randint(1, 3))
    model: Dict[str, Any] = {"ways": {}, "day": "", "never": NEVER, "harms": [], "loose": False, "others": [], "kind": rnd.choice([COUNTED, LESS, UNSURE, UNSURE, WORKED]), "amounts": rnd.choice(list(AMOUNTS))}
    model["better"] = {COUNTED: "higher", LESS: "lower", WORKED: "higher"}.get(model["kind"], "")
    for way in first:
        told(model, ("add", way))
    projects = [Project(root / f"{seed}-{how}", how, first, model["kind"], model["amounts"]) for how in inputs]
    found: List[Tuple[str, str]] = []
    seen: set = set()
    story: List[Any] = [("begin", first)]
    for n in range(steps + 1):
        if n:
            step = next_step(model, rnd)
            for project in projects:
                project.step(step, model)
            told(model, step)
            story.append(step)
        for project in projects:
            here = [*project.faults, *compared(project, model, story[-1]), *tried_out(project, model, seen)]
            project.faults = []
            found += [(cause, f"seed {seed}, {project.how}, {model['kind']}, {model['amounts']}, after {story}\n{detail}") for cause, detail in here]
        left = [rows(project) for project in projects]
        for project, one in zip(projects, left):
            for key in one:
                if one[key] != left[0][key]:
                    found.append((f"rows: {key} differ", f"seed {seed}, {project.how}, after {story}\n{one[key]}\n{left[0][key]} ({inputs[0]})"))
    return steps + 1, found
