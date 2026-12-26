"""``esoi next`` for a person at a terminal: the question is asked, answered where it stands, saved, and the next one follows.

Nothing is decided or written here. Which question comes next is what ``next_milestone`` finds, and an answer is put where it belongs in the command the step names, which then runs as if it had been
typed. A step whose command waits for no words is printed with it, as ``esoi next --once`` does, and ends the round. Enter on an empty line ends it too, and so do Ctrl-C and Ctrl-D."""
from __future__ import annotations

import contextlib
import io
import re
import shutil
import sys
from dataclasses import replace
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.optimization.keep_metric_record import in_danger, next_step
from esoi.optimization.keep_metric_record.understood import TAKE_BACK, UNDERSTOOD
from esoi.structure.intent_registry.who_writes import who_writes
from esoi.structure.library_adoption import screen
from esoi.structure.library_adoption.applied import PACKAGE
from esoi.structure.library_adoption.screen import Piece
from esoi.terminal_text import amount

HINT = "Press Enter on an empty line to stop. Everything is saved as you go."
YES = ("all good", "all", "yes", "y", "ok", "okay", "good", "right")
Act = Dict[str, Any]


def possible() -> bool:
    """Whether a person is there to answer."""
    return sys.stdin.isatty() and sys.stdout.isatty() and who_writes() == "person"


# ---- what can be typed at a screen that asks for more than one text ------------------------------------------------------------------------------------------------------------------------

def choice(act: Act, text: str) -> List[str]:
    """Their choice, and why where they say it: "2, because I can start tonight". A number that begins something of their own ("2 glasses of water") is no choice of the second."""
    if text.lower() == "all":
        return ["--options"]
    m = re.fullmatch(r"(\d+)(?:\s*[,;:.-]+\s*|\s+(?=because\b|since\b|as\b))(?!\s*\d+\s*(?:,|$))(?:because\s+)?(.*)", text, re.IGNORECASE | re.DOTALL)
    return ["--choose", m[1], *(["--because", m[2]] if m[2] else []), "--apply"] if m else ["--choose", text, "--apply"]


def checked(act: Act, text: str) -> List[str]:
    out: List[str] = []
    for part in re.split(r"[;,]\s*(?=\d+\s*[:=]|(?:drop|cut)\s|all good)", text):
        if part.strip().lower() in YES:
            out += ["--keep", "all"]
        elif m := re.fullmatch(r"(?:drop|cut)\s+(\w+)", part.strip(), re.IGNORECASE):
            out += ["--cut", m[1].upper()]
        elif m := re.fullmatch(r"(\d+)\s*[:=]\s*(.+)", part.strip()):
            out += ["--answer", f"{m[1]}={m[2]}"]
        else:
            return []
    return [*out, "--apply"]


def done_by(act: Act, text: str) -> List[str]:
    known = next((c["solution"] for c in act.get("candidates", []) if text.lower() in (c["name"].lower(), c["solution"].lower())), "")
    return ["--does-it", known or text, "--apply"]


def looked_back(act: Act, text: str) -> List[str]:
    m = re.fullmatch(r"(wrong|learned)\s*:\s*(.+)", text, re.IGNORECASE)
    return [f"--{m[1].lower()}", m[2], "--apply"] if m else []


#: For each such step: the question, what can be typed, what an answer is called once it is given, and what it is in ``esoi answer``.
REPLIES: Dict[str, Tuple[str, str, str, Callable[[Act, str], List[str]]]] = {
    "choose-option": ("Which is better than the best other thing you could do now, and why?", 'Type its number and why, such as "2, because I can start tonight". Or say something else in your own words.{more}', "To do", choice),
    "keep-applied": ("Is all of this right?", 'Type "all good", or correct one: {example}', "Confirmed", checked),
    "apply-option": ("Which one does it?", "Type the name of one above, or say what something new is for, so that others could use it too.", "Done by", done_by),
    "look-back": ("What do you take from it?", 'Type "learned:" and what to know next time, or "wrong:" and why it was the wrong choice.', "Looked back", looked_back)}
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
        return [(label, next((p.text for p in pieces if p.is_ == "answer" and p.number == words[1]), words[1])), *([("Because", words[3])] if words[2] == "--because" else [])]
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
        self.at: Any = None      # the step whose head was printed last
        self.printed = 0      # how many lines the open question takes
        self.stopped = False      # whether what they wrote comes before every other question
        self.understood: List[Tuple[str, str]] = []      # what was understood of an answer, and the command that says it otherwise
        self.apart = False      # whether an empty line comes before the next question

    def show(self, *pieces: Piece) -> None:
        lines = screen.lines(pieces) if pieces else [""]
        print("\n".join(lines))
        self.printed += len(lines)

    def typed(self) -> str:
        """What was typed, or an empty text to stop."""
        try:
            text = input(screen.prompt()).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return ""
        self.printed += 1 + (screen.columns(text) + 2) // max(shutil.get_terminal_size((80, 24)).columns, 20)
        return text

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

    def ask(self, step: next_step.Step, questions: Tuple[next_step.Ask, ...]) -> bool:
        """Every question of a step in turn, then its command. False when they stop."""
        while True:
            answers, given = {}, []
            if len(questions) == 1 and questions[0].several:
                self.show(*([Piece("row", "")] if self.apart else []), *next_step.asked(questions[0]))
                self.apart = True
                texts = self.several()
                if not texts or self.saved(questions[0].several(texts)):
                    if self.stopped:
                        return False
                    self.settled([(questions[0].label, text) for text in texts])
                    return bool(texts)
                continue
            for ask in questions:
                if ask.when and not ask.when(answers):
                    continue
                if self.apart:
                    self.show()
                self.apart = True
                self.show(*next_step.asked(ask))
                while text := self.typed():
                    if found := ask.read(text) if ask.read else {ask.blank: text}:
                        break
                    if ask.keeps:      # their words are kept, and what they mean is asked
                        answers[ask.keeps] = "; ".join(filter(None, [answers.get(ask.keeps, ""), text]))
                        self.show(Piece("look", f"Kept as what happened: “{text}”. Which of these is it? Type its number" + "".join(f"{', ' if n > 1 else ': '}{n} {label}" for n, label in enumerate(ask.choices, 1))))
                        continue
                    self.show(Piece("look", NOT_UNDERSTOOD + (f"Type a number from 1 to {len(ask.choices)}, or say it otherwise" if ask.choices else next_step.asked(ask)[-1].text)))
                else:
                    return False
                if shown := found.pop("", text):
                    given.append((ask.label, shown))
                if ask.keeps in answers:
                    given.append(("What happened", answers[ask.keeps]))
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
        return False

    def go(self) -> int:
        from esoi.optimization.keep_metric_record import next_milestone
        from esoi.structure.intent_registry import intents
        last: Optional[next_step.Step] = None
        while True:
            found: List[Any] = []
            with intents.session():
                code = next_milestone.run_cli(self.config, self.subject, brief=True, show=lambda *step: found.append(step))
            if not found:
                return code
            result, subject, begun = found[0]
            act, step = result.get("act") or {}, next_step.step_of(result, subject, begun)
            near = [c for c in act.get("candidates", []) if not c["solution"].startswith(f"@{PACKAGE}/")]      # what ESOI itself is made of does nothing of theirs
            if act.get("kind") == "apply-option" and not near and self.saved(["answer", act["intent"], "--does-it", act["items"][0]["value"], "--apply"]):
                continue      # nothing that exists does it, so what they chose is a solution of its own, and there is nothing to ask
            head, *rest = next_step.pieces_of(result, subject, begun, screen.name_here(self.config, subject) or "ESOI")
            replies, first = act.get("kind") in REPLIES, self.at is None
            goes_on = step != last and (replies or bool(step.questions()) or bool(step.outcome) and first)
            if first:      # a day that has come speaks once, before the first question
                for one in result.get("look_again", []):
                    self.show(Piece("look", one["text"]), *(Piece("command", command, indent=2) for command in one["commands"]))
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
            if not (self.reply(act) if replies else self.ask(step, step.questions() or step.outcome)):
                if self.stopped:
                    return 0
                print()
                self.show(Piece("note", "To go on, any time: esoi next"))
                return 0
