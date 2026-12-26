"""Random stories of somebody who has several options and may not want to decide, told in the three ways of ``stories``, and a small model of what they would expect to find after each step.

The model is plain dictionaries and asks ESOI nothing: which options there are, what was chosen, whether they said not now and until when, and whether what an AI suggested was taken."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

from stories import COMMANDS, FORM, LATER, TODAY, TYPED, Project, asked, part

INTENT, NAME, VISION, PROBLEM = "where-to-live", "Where to live", "I am at peace with where I live", "My mother wants me to move back home"
OPTIONS = ("Move back home", "Come for one weekend a month", "Nothing until spring", "Ask my brother to go", "Look for a room nearby")
HOW_CHOSEN = ("number", "words", "id")


def told(model: Dict[str, Any], step: Tuple[Any, ...]) -> None:
    what, *rest = step
    if what == "option":
        model["options"].append(rest[0])
    elif what == "choose":
        model.update({"chosen": rest[0], "not now": None})
    elif what == "not now":
        model["not now"] = rest[0]
    elif what == "day comes":
        model["not now"] = TODAY
    elif what == "again":
        model["chosen"] = ""
    elif what == "right":
        model["draft"] = False
    elif what == "intent":
        model["others"].append(rest[0])


def next_step(model: Dict[str, Any], rnd: random.Random) -> Tuple[Any, ...]:
    can: List[Tuple[Any, ...]] = [("option", rnd.choice([o for o in OPTIONS if o not in model["options"]]))] if len(model["options"]) < len(OPTIONS) else []
    if not model["chosen"]:
        can += [("choose", rnd.choice(model["options"]), rnd.choice(HOW_CHOSEN)), ("not now", ""), ("not now", LATER)]
    else:
        can += [("again", "I looked at it once more"), ("choose", rnd.choice(model["options"]), rnd.choice(HOW_CHOSEN))]
    can += [("day comes",)] * 2 if model["not now"] == LATER else []
    can += [("right",)] if model["draft"] else []
    can += [("intent", "Sleep better")] if not model["others"] else []
    return rnd.choice(can)


class Place(Project):
    """One project of somebody who has not decided."""

    def __init__(self, root: Path, how: str, options: List[str]) -> None:
        self.root, self.how, self.faults, self.log = root, how, [], []
        root.mkdir(parents=True)
        self.run("init")
        self.ident = INTENT
        if how == FORM:
            stated = [{"about": "intent", "field": "name", "answer": NAME, "origin": "stated", "words": NAME}, {"about": "problem", "answer": PROBLEM, "origin": "stated", "words": PROBLEM}]
            self.reply(f"{NAME}. {PROBLEM}. {'. '.join(options)}", "--new", answers=[*stated, {"about": "intent", "field": "vision_statement", "answer": VISION, "origin": "suggested"}],
                       options=[{"answer": one, "origin": "stated", "words": one} for one in options])
        else:
            self.tell(["intent", "add", INTENT, "--vision", VISION, "--by", "person", "--apply"])
            self.tell(["specs", "add", INTENT, "problem", PROBLEM, "--apply"])
            self.tell(["answer", INTENT, *(word for one in options for word in ("--option", one)), "--apply"])

    def reply(self, said: str, whom: str = INTENT, **given: Any) -> str:
        (self.root / "said.json").write_text(json.dumps({"said": said, **given}), encoding="utf-8")
        return self.tell(f"answer {whom} --from said.json --apply", ai=True)

    def token(self, option: str, how: str) -> str:
        found = re.findall(r"^ +(\d+) +(.+?) +\[", self.run(["answer", INTENT, "--options"]), re.M)
        return option if how == "words" else next((n for n, words in found if words == option), "?") if how == "number" else "-".join(option.lower().split())

    def step(self, step: Tuple[Any, ...], model: Dict[str, Any]) -> None:
        what, *rest = step
        if what == "intent":
            return self.another_intent(rest[0])
        if what == "day comes":
            path = self.root / "esoi" / "knowledge.csv"
            path.write_text(path.read_text(encoding="utf-8").replace(LATER, TODAY), encoding="utf-8")
            self.run("readmes")
            return None
        if what == "right":
            return (self.reply("All good", keep="all") if self.how == FORM else None) and None
        if what == "not now":
            rest = [f"not before {rest[0]}" if rest[0] else "not now"]
        if self.how == TYPED and what in ("choose", "not now") and self.at_the_terminal(what, rest, model):
            return None
        if what == "option":
            self.reply(rest[0], options=[{"answer": rest[0], "origin": "stated", "words": rest[0]}]) if self.how == FORM else self.tell(["answer", INTENT, "--option", rest[0], "--apply"])
        elif what == "again":
            self.reply(rest[0], choice={"was": "again", "why": rest[0]}) if self.how == FORM else self.tell(["answer", INTENT, "--again", rest[0], "--apply"])
        else:
            token = self.token(*rest) if what == "choose" else rest[0]
            self.reply(f"I say {token}", choose=[token]) if self.how == FORM else self.tell(["answer", INTENT, "--choose", token, "--apply"])
        return None

    def at_the_terminal(self, what: str, rest: List[Any], model: Dict[str, Any]) -> bool:
        taken: List[str] = []

        def typed(screen: str) -> Any:
            if taken or "Which is better than the best other thing" not in " ".join(asked(screen).split()):
                return None
            bare = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", screen)
            number = {m[2].strip(): m[1] for m in re.finditer(r"^ *(\d) +(.+?)(?:  +\[.*)?$", bare, re.M)}
            said = rest[0] if what == "not now" or rest[1] == "words" else number.get(rest[0])
            taken.extend([said] if said else [])
            return said
        said = self.run(f"next {INTENT}", typed=typed)
        if self.code:
            self.faults.append(("the terminal ends with an error", said))
        return bool(taken)


def compared(project: Place, model: Dict[str, Any]) -> List[Tuple[str, str]]:
    out: List[Tuple[str, str]] = []

    def wrong(cause: str, detail: Any = "") -> None:
        out.append((cause, str(detail)))
    page = (project.root / "esoi" / "README.md").read_text(encoding="utf-8")
    applies, waits = part(page, "## What it applies", "\n## "), model["not now"]
    shown = re.findall(r"^- \*\*\[?(.+?)(?:\]\(.*?\))?\*\*.*((?:\n  .*)*)", applies, re.M)
    if sorted(words for words, _ in shown) != sorted(model["options"]):
        wrong("page: the options", f"{shown}\n{model['options']}")
    for words, under in shown:
        if ("Not chosen" in under) != (words != model["chosen"]):
            wrong("page: what was chosen", f"{words}: {under}, chosen: {model['chosen']}")
    if ("is left open" in applies) != (waits is not None) or bool(waits) != (f"left open until {waits}" in applies):
        wrong("page: that they don't decide now", f"{waits}\n{applies}")
    if ("a draft" in page) != (model["draft"] and project.how == FORM):
        wrong("page: what was only suggested", page)
    for ai in (False, True):
        said = project.run(f"next {INTENT} --once", ai=ai)
        who = "AI" if ai else "person"
        if project.code:
            wrong("next: an error", said)
        still = waits is not None and waits != TODAY
        if ("NOT NOW, YOU SAID" in said) != still:
            wrong(f"next: not now ({who})", f"{waits}\n{said}")
        if still and (any(one not in said for one in model["options"]) or "?" in said or (LATER in said) != (waits == LATER)):
            wrong(f"next: what waits ({who})", said)
        if model["chosen"] and waits is None and model["chosen"] not in said and not model["draft"]:
            wrong(f"next: what was chosen ({who})", said)
        if not model["chosen"] and not still and len(model["options"]) > 1 and any(one not in said for one in model["options"][:1]) and "PLEASE CHECK" not in said:
            wrong(f"next: the options ({who})", said)
    for name in model["others"]:
        if f"[{name}]" not in part(page, "## Beside it", "\n## ") and f"[{'-'.join(name.lower().split())}]" not in part(page, "## Beside it", "\n## "):
            wrong("page: an intent of its own is not beside it", page)
    return out


def play(root: Path, seed: int, steps: int, inputs: Tuple[str, ...] = (FORM, COMMANDS, TYPED)) -> Tuple[int, List[Tuple[str, str]]]:
    """One story, told in each way: how many steps it had, and every mismatch as ``(cause, the story up to there and what was seen)``."""
    rnd = random.Random(seed)
    first = rnd.sample(OPTIONS, rnd.randint(2, 3))
    model: Dict[str, Any] = {"options": list(first), "chosen": "", "not now": None, "draft": True, "others": []}
    projects = [Place(root / f"u{seed}-{how}", how, first) for how in inputs]
    story: List[Any] = [("begin", first)]
    found: List[Tuple[str, str]] = []
    for n in range(steps + 1):
        if n:
            step = next_step(model, rnd)
            for project in projects:
                project.step(step, model)
            told(model, step)
            story.append(step)
        for project in projects:
            found += [(cause, f"seed {seed}, {project.how}, after {story}\n{detail}") for cause, detail in [*project.faults, *compared(project, model)]]
            project.faults = []
    return steps + 1, found
