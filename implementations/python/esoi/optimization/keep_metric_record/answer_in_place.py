"""``esoi next`` for a person at a terminal: the question is asked, answered where it stands, saved, and the next one follows.

Nothing is decided or written here. Which question comes next is what ``next_milestone`` finds, and an answer is put where it belongs in the command the step names, which then runs as if it had been
typed. A step whose command waits for no words is printed with it, as ``esoi next --once`` does, and ends the round. "Skip" passes over a question until tomorrow and goes on with the next one; Enter on an
empty line passes over it and ends the round; Ctrl-C and Ctrl-D only end it."""
from __future__ import annotations

import contextlib
import io
import re
import shutil
import sys
from dataclasses import replace
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.optimization.keep_metric_record import in_danger, next_step, specify_acts
from esoi.optimization.leaderboard import closed_answers, left_open
from esoi.optimization.keep_metric_record.understood import TAKE_BACK, UNDERSTOOD
from esoi.structure.intent_registry.who_writes import who_writes
from esoi.structure.library_adoption import screen
from esoi.structure.library_adoption.screen import Piece
from esoi.terminal_text import amount

HINT = "Type skip to pass over a question, or press Enter to stop. All is saved."
Act = Dict[str, Any]


def possible() -> bool:
    """Whether a person is there to answer."""
    return sys.stdin.isatty() and sys.stdout.isatty() and who_writes() == "person"


# ---- what can be typed at a screen that asks for more than one text ------------------------------------------------------------------------------------------------------------------------

def choice(act: Act, text: str) -> List[str]:
    """Their choice, and why where they say it: "2, because I can start tonight". Words that aren't plainly one of the options go to ``esoi answer`` as they are, which keeps them and asks what they mean."""
    if text.lower() == "all":
        return ["--options"]
    new = act.get("unclear", "")
    found = closed_answers.pick(text, [o["value"] for o in act.get("options", [])] + ([new] if new else []))
    if new and (found.numbers == [len(act["options"]) + 1] or text.lower() == "new"):
        return ["--option", new, "--choose", new, "--apply"]
    if found.numbers:
        return [*(word for n in found.numbers for word in ("--choose", str(n))), *(["--because", found.why] if found.why else []), "--apply"]
    return ["--choose", text, "--apply"]


def checked(act: Act, text: str) -> List[str]:
    out: List[str] = []
    for part in re.split(r"[;,]\s*(?=\d+\s*[:=]|(?:drop|cut)\s|all good)", text):
        if closed_answers.plain(part) in ("all good", "all right", "yes"):
            out += ["--keep", "all"]
        elif m := re.fullmatch(r"(?:drop|cut)\s+(\w+)", part.strip(), re.IGNORECASE):
            out += ["--cut", m[1].upper()]
        elif m := re.fullmatch(r"(\d+)\s*[:=]\s*(.+)", part.strip()):
            out += ["--answer", f"{m[1]}={m[2]}"]
        else:
            return []
    return [*out, "--apply"]


LOOKED_BACK = ("It was the right choice, and I'll do it again with what I learned", "It was the wrong choice")


def looked_back(act: Act, text: str) -> List[str]:
    if m := re.fullmatch(r"(wrong|learned)\s*:\s*(.+)", text, re.IGNORECASE):
        return [f"--{m[1].lower()}", m[2], "--apply"]
    found = closed_answers.pick(text, LOOKED_BACK)
    if found.meaning == "unknown":
        return ["--learned", text, "--apply"]
    flag = {1: "--learned", 2: "--wrong"}.get(found.numbers[0]) if len(found.numbers) == 1 else ""
    happened = next((p["text"].strip('"') for p in act.get("screen", ()) if p.get("label") == "What happened"), "")      # what they said about it stands for why it was wrong, and for what to know next time, where they don't say more
    return [flag, found.why or happened or "it didn't work", "--apply"] if flag else []


#: For each such step: the question, what can be typed, what an answer is called once it is given, and what it is in ``esoi answer``.
REPLIES: Dict[str, Tuple[str, str, str, Callable[[Act, str], List[str]]]] = {
    "choose-option": ("Which is better than the best other thing you could do now, and why?", 'Type its number and why, such as "2, because I can start tonight". Or say what else you could do.{more}', "To do", choice),
    "keep-applied": ("Is all of this right?", 'Type "all good", or correct one: {example}', "Confirmed", checked),
    "look-back": ("Was it the right choice?", 'Type "1," and what to know next time, or "2," and why it was the wrong choice.', "Looked back", looked_back)}
REPLIES["answer-application-question"] = REPLIES["keep-applied"]
NOT_UNDERSTOOD = "I didn't understand that. "
LATER = "When you have done it, run this again. It asks how it went:"


def screen_of(act: Act) -> List[Piece]:
    """The screen of a step without the commands that answer it (one that adds something new answers nothing, so it stays), and without what is asked about it afterwards."""
    pieces = [p for p in screen.of_data(act["screen"]) if (p.is_ != "command" or p.text.startswith("esoi new ")) and not p.text.endswith(("TO REPLY, TYPE", "SAY HOW IT WENT")) and p.label != "If it was the wrong choice"]
    return [replace(p, label="It works when", column=pieces[1].column) if p.label == "How to tell that it works" else p for p in pieces]


def example(act: Act) -> str:
    m = next((m for p in act["screen"] if (m := re.match(r"Change (\d+)(?: and drop (\w+))?", p.get("label", "")))), None)
    return f"{m[1] if m else 1}: your own answer" + (f". Or drop one: drop {m[2]}" if m and m[2] else "")


def settled_by(act: Act, label: str, text: str, words: List[str]) -> List[Tuple[str, str]]:
    """What an answer settled, each thing behind its name."""
    pieces = screen.of_data(act["screen"])
    if act["kind"] == "choose-option":
        if words[0] == "--option":
            return [(label, words[1])]
        picked = [act["options"][int(word) - 1]["value"] for flag, word in zip(words, words[1:]) if flag == "--choose" and word.isdigit()]
        return [(label, one) for one in picked] + ([("Because", words[words.index("--because") + 1])] if "--because" in words else []) if picked else [("You said", text)]
    if act["kind"] == "look-back":
        return [("Wrong choice" if words[0] == "--wrong" else "Learned", words[1])]
    if label != "Confirmed":
        return [(label, text)]
    named = {p.number: p.short or p.text for p in pieces if p.is_ == "question"}
    changed = dict(word.split("=", 1) for flag, word in zip(words, words[1:]) if flag == "--answer")
    dropped = [next((p.text.split(": ", 1)[1] for p in pieces if p.text.startswith(f"About {word}: ")), word) for flag, word in zip(words, words[1:]) if flag == "--cut"]
    kept = sum(p.is_ == "question" and q.label == "Answer:" and p.number not in changed for p, q in zip(pieces, pieces[1:])) if "--keep" in words else 0
    return [(named.get(n, n), said) for n, said in changed.items()] + [("Dropped", one) for one in dropped] + [(label, amount(kept, "answer"))] * bool(kept)


class Round:
    """The questions of one ``esoi next``. ``run`` is the command line itself, called with the words of a command."""

    def __init__(self, config: Any, subject: str, run: Callable[[List[str]], int], config_path: Optional[str] = None) -> None:
        with contextlib.suppress(ImportError):      # with it the arrow keys work in an answer
            import readline  # noqa: F401
        self.config, self.subject, self.run = config, subject, run
        self.before = ["--config", config_path] if config_path else []
        self.about = subject      # what the open question belongs to
        self.at: Any = None      # the step whose head was printed last
        self.printed = 0      # how many lines the open question takes
        self.passes = False      # whether they passed over the question and go on
        self.ended = False      # whether the terminal was closed, which says nothing about the question
        self.stopped = False      # whether what they wrote comes before every other question
        self.understood: List[Tuple[str, str]] = []      # what was understood of an answer, and the command that says it otherwise
        self.apart = False      # whether an empty line comes before the next question

    def show(self, *pieces: Piece) -> None:
        lines = screen.lines(pieces) if pieces else [""]
        print("\n".join(lines))
        self.printed += len(lines)

    def typed(self, skips: bool = True) -> str:
        """What was typed, or an empty text to pass over the question, and to stop where it wasn't "skip". Without ``skips`` that word is an answer of its own."""
        self.passes = False
        try:
            text = input(screen.prompt()).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            self.ended = True
            return ""
        self.printed += 1 + (screen.columns(text) + 2) // max(shutil.get_terminal_size((80, 24)).columns, 20)
        self.passes = skips and text.lower().strip(" .") == "skip"
        return "" if self.passes else text

    def passed_over(self, act: Act) -> bool:
        """Keep that the question was passed over. True when they go on with the next one."""
        if not self.ended:
            left_open.pass_over(self.config, *left_open.asked_of(act, self.about))
        return self.passes

    def several(self) -> List[str]:
        """What is typed one a line, until an empty line."""
        texts: List[str] = []
        while text := self.typed():
            texts.append(text)
            if in_danger.signs(text):      # the list can wait
                break
        return texts

    def saved(self, words: List[str]) -> bool:
        """Run the command with the answer in it. What it says is not repeated; what went wrong is said in one line."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = self.run([*self.before, *words])
            except SystemExit as stopped:
                code = stopped.code or 0
        if code:
            said = [line for line in (err.getvalue() or out.getvalue()).splitlines() if line.strip()] or ["That could not be saved"]
            usage = said[0].startswith("usage")
            self.show(Piece("failed", re.sub(r"^esoi [a-z -]*: error: ", "", said[-1] if usage else said[0])), *(Piece("command", line.strip(), indent=4) if line.startswith("  ") else Piece("row", line, indent=2) for line in ([] if usage else said[1:])))
        else:
            said = out.getvalue().splitlines()
            self.understood += [(found[0], "") for found in re.finditer(rf"{left_open.GO_ON}[^;\n]+", out.getvalue())]
            self.understood += [(line, said[n + 1].strip() if n + 1 < len(said) and said[n + 1].startswith("  ") else "") for n, line in enumerate(said) if line.startswith(UNDERSTOOD)]
            self.understood += [(TAKE_BACK, m[1]) for m in re.finditer(r"To take it back: `([^`]+)`", out.getvalue())]
        if not code and any(in_danger.signs(word) for word in words):      # it is saved, and what comes first stands in place of the next question
            print("\n" + out.getvalue().rstrip())
            self.stopped = True
        return not code

    def settled(self, answers: List[Tuple[str, str]], again: bool = False) -> None:
        """What was answered, in a line each, in place of the question where it is still in sight."""
        if screen.styled():      # elsewhere what was typed stands there already
            screen.take_back(0 if again else self.printed)
            self.show(*(Piece("done", text, label=label, column=20) for label, text in answers))
        for line, command in self.understood:      # what was worked out from it, and how to say it otherwise
            self.show(Piece("row", line, indent=2), *([Piece("command", command.replace("YOUR ANSWER", "…"), indent=4)] if command else []))
        self.understood = []

    def ask(self, act: Act, step: next_step.Step, questions: Tuple[next_step.Ask, ...]) -> bool:
        """Every question of a step in turn, then its command. False when they stop."""
        while True:
            answers, given = {}, []
            if len(questions) == 1 and questions[0].several:
                self.show(*([Piece("row", "")] if self.apart else []), *next_step.asked(questions[0]))
                self.apart = True
                texts = self.several()
                if not texts:
                    return self.passed_over(act)
                if self.saved(questions[0].several(texts)):
                    if self.stopped:
                        return False
                    self.settled([(questions[0].label, text) for text in texts])
                    return True
                continue
            for ask in questions:
                if ask.when and not ask.when(answers):
                    continue
                if self.apart:
                    self.show()
                self.apart = True
                self.show(*next_step.asked(ask))
                while text := self.typed(act.get("asks") not in specify_acts.QUESTIONS):
                    if found := ask.read(text) if ask.read else {ask.blank: text}:
                        break
                    if ask.keeps and (words := ask.keeps(answers, text)):      # it is in a file before anything is asked about it
                        if not self.saved(words[1:]):
                            continue
                        self.settled([*given, (ask.label, text)])
                        return not self.stopped
                    self.show(Piece("look", NOT_UNDERSTOOD + (f"Type a number from 1 to {len(ask.choices)}, or say it otherwise" if ask.choices else next_step.asked(ask)[-1].text)))
                else:
                    if ask.keeps and (words := ask.keeps(answers, "")) and self.saved(words[1:]):      # they stop here, and what they typed so far is kept
                        self.settled(given)
                    return self.passed_over(act)
                if shown := found.pop("", text):
                    given.append((ask.label, shown))
                given += [("What happened", said) for blank, said in found.items() if blank in (next_step.HAPPENED, next_step.WHY) and ask.blank != blank]
                answers.update(found)
            if self.saved(step.filled(answers)[1:]):
                if self.stopped:
                    return False
                self.settled(given)
                return True

    def reply(self, act: Act) -> bool:
        """An answer to a screen that shows several things at once. False when they stop."""
        question, how, label, read = REPLIES[act["kind"]]
        pieces = screen_of(act)
        how = how.format(example=example(act), more=" Type all to see every option." if len(act.get("options", [])) > sum(p.is_ == "answer" and bool(p.number) for p in pieces) else "")
        self.show(*pieces, Piece("question", question, group=True), Piece("row", how, indent=2))
        while text := self.typed():
            words = read(act, text)
            if not words:
                self.show(Piece("look", NOT_UNDERSTOOD + how))
            elif words == ["--options"]:
                self.show()
                self.run([*self.before, "answer", act["intent"], *words])
                self.show()
            elif self.saved(["answer", act["intent"], *words]):
                if self.stopped:
                    return False
                self.settled(settled_by(act, label, text, words), again=True)
                return True
        return self.passed_over(act)

    def go(self) -> int:
        from esoi.optimization.keep_metric_record import next_milestone
        from esoi.structure.intent_registry import intents
        last: Optional[next_step.Step] = None
        while True:
            found: List[Any] = []
            with intents.session():
                code = next_milestone.run_cli(self.config, self.subject, brief=True, show=lambda *step: found.append(step))
                if found and next_step.nothing_left(found[0][0]) and left_open.ask_again(self.config):      # only what they passed over is left
                    found.clear()
                    code = next_milestone.run_cli(self.config, self.subject, brief=True, show=lambda *step: found.append(step))
            if not found:
                return code
            result, subject, begun = found[0]
            self.about = subject
            act, step = result.get("act") or {}, next_step.step_of(result, subject, begun)
            if act.get("kind") == "apply-option" and self.saved(["answer", act["intent"], "--does-it", act["items"][0]["value"], "--apply"]):
                continue      # what they chose is a solution of its own: whether another one does it too is nothing to ask a person alone
            head, *rest = next_step.pieces_of(result, subject, begun, screen.name_here(self.config, subject) or "ESOI")
            replies, first = act.get("kind") in REPLIES, self.at is None
            goes_on = step != last and (replies or bool(step.questions()) or bool(step.outcome) and first)
            if first:      # a day that has come speaks once, before the first question
                for one in result.get("look_again", []):
                    self.show(Piece("look", one["text"]), *(Piece("command", command, indent=2) for command in one["commands"]))
                if result.get("only_the_day"):      # what is still to write down waits until it is answered
                    return 0
            if head.label != self.at:
                self.show(head, *([Piece("note", HINT)] if first and goes_on else []))
                self.at, self.apart = head.label, False
            if not self.apart or replies or not goes_on:
                self.show()
            if step.outcome and step != last:      # something to do away from here: how it went is asked when they come back
                self.show(*(screen_of(act) if act.get("screen") else next_step.step_pieces(step)))
                self.show()
                self.apart = False
                if not goes_on:
                    self.show(Piece("title", LATER), Piece("command", "esoi next", indent=2))
                    return 0
            elif not goes_on:      # nothing to type here: what to do, and its command
                self.show(*rest)
                return 0
            last, self.printed = step, 0
            if not (self.reply(act) if replies else self.ask(act, step, step.questions() or step.outcome)):
                if self.stopped:
                    return 0
                print()
                self.show(Piece("note", "To go on, any time: esoi next"))
                return 0
