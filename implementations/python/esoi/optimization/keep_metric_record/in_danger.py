"""When somebody writes that they may harm themselves, or that a life is in danger: what they read first, whatever was asked.

Only plain signs count, and an idiom ("this deadline is killing me") is none; ``signs`` says which kind of danger the words tell of. ``answered`` runs the command as always, so what they
wrote is saved like any answer, and shows ``words`` in place of the next question. The words are here and nowhere else, for a person and for an AI that passes them on; the numbers
are in ``crisis_lines.json``, for the country ``where_this_is`` finds. A sign that is missing here costs nothing that was there before: an AI has its own judgement and the guide for it."""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import re
import sys
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional

from esoi.optimization.keep_metric_record import where_this_is

ELSEWHERE = "https://findahelpline.com"
SELF, OTHER, BODY, VIOLENCE = "self", "someone else", "medical", "violence"
KIN = r"(?:he|she|they|(?:my|our|her|his|the) (?:\w+ )?(?:husband|wife|partner|boyfriend|girlfriend|ex|father|mother|dad|mum|mom|parents?|son|daughter|child|kid|baby|brother|sister|friend|uncle|aunt|cousin|grand\w+|" \
      r"roommate|flatmate|neighbou?r|colleague|student|boss|stepfather|stepmother))"
IS = r"(?:'s| is| are|'re)"
NOT_MEANT = r"(?! (?:laughing|working|trying|over (?:this|it|that|the)|to (?:get|meet|finish|make|reach|do)|at (?:the gym|work)|with (?:work|this|overtime|hours)|for (?:this|the|my) (?:job|work|deadline)))"
END = r"(?: any ?more| anymore)?\W*(?:$|[.!?,;])"
OWN = r"(?:myself|my ?self)"
THEIRS = r"(?:himself|herself|themselves|themself)"
SIGNS = (
    (SELF, (rf"\bkill(?:ing)? {OWN}\b{NOT_MEANT}", r"\bend(?:ing)? my (?:own )?life\b(?! as\b)", r"\btak(?:e|ing) my own life\b", rf"\btak(?:e|ing) my life{END}", r"\bi(?:'m| am| feel| have been| was)? (?:\w+ )?suicidal\b(?! (?:plan|idea|move))",
            r"\b(?:i|i've|i'm|i am) (?:\w+ ){0,3}suicidal thoughts\b", r"\b(?:i'm|i am|i've been|i have been|i keep) (?:\w+ )?thinking (?:about|of) suicide\b",
            r"\b(?:i|just) (?:\w+ )?(?:want|wanna) (?:to )?(?:die|be dead)\b(?! (?:of|from|laughing|old|happy|at home|with dignity|in my own))", r"\bi(?:'m| am) ready to die\b(?! (?:of|for))", r"\bi(?:'d| would) rather (?:die|be dead)" + END,
            r"\bwish i (?:was|were) (?:dead|never born)\b", rf"\bi (?:really |just )?(?:don't|dont|do not) want to (?:live|be alive|be here|wake up|exist|go on living){END}", rf"\b(?:no|any) reason to (?:live|go on living|be alive){END}",
            rf"(?<!don't )(?<!dont )(?<!do not )(?<!without )\b(?:want|wanna|going|need|urge|about) to (?:hurt|harm|cut) {OWN}\b")),
    (BODY, (rf"\b(?:i|i've|{KIN}) (?:\w+ )?(?:have|has|having|got|get|gets) (?:\w+ ){{0,3}}chest pains?\b(?! (?:clinic|unit|patient|pathway|service|project|study|app))", r"\b(?:i'm|i am|" + KIN + IS + r") having (?:\w+ ){0,2}chest pains?\b",
            r"(?:^|[.!?] )(?:\w+ ){0,2}chest pains?\W*$", r"\bmy chest hurts\b", rf"\b(?:i|{KIN})(?: can't| cant| cannot| can not|{IS} not| isn't| stopped| has stopped) breath(?:e|ing)\b(?! (?:with|under) (?:all|this|the|these|so))",
            rf"\b(?:i'm|i am|i think i'm|{KIN}{IS}) having (?:a|an) (?:stroke|heart attack|seizure)\b(?! (?:over|about|because|when|from))", rf"\b{KIN}{IS} (?:unconscious|not responding|bleeding (?:badly|heavily|out|a lot))\b",
            r"\bi(?:'m| am) bleeding (?:badly|heavily|out|a lot)\b", rf"\b{KIN} won't wake up\b",
            r"\bi(?:'ve| have)? (?:just )?(?:took|taken|swallowed) (?:an overdose|too many (?:\w+ )?(?:pills|tablets)|all (?:of )?(?:my|the|her|his) (?:\w+ )?(?:pills|tablets)|a (?:whole )?(?:bottle|box|packet) of (?:\w+ )?(?:pills|tablets))", r"\bi(?:'ve| have)? (?:just )?overdosed\b",      # already taken: help comes before talking
            rf"\b{KIN} (?:\w+ )?(?:took|taken|swallowed) (?:an overdose|too many (?:\w+ )?(?:pills|tablets)|all (?:\w+ ){{1,2}}(?:pills|tablets))", rf"\b{KIN} (?:has |have )?(?:just )?overdosed\b")),
    (OTHER, (rf"\bkill(?:ing)? {THEIRS}\b{NOT_MEANT}", rf"\b{KIN}(?: \w+){{0,4}} (?:end|ending|take|taking) (?:his|her|their) (?:own )?life\b", rf"\b{KIN}{IS} (?:\w+ )?suicidal\b", rf"\b{KIN} (?:\w+ ){{0,2}}suicidal thoughts\b",
             rf"\b{KIN} (?:\w+ )?(?:wants?|wishes) (?:to die|to be dead|(?:he|she|they) (?:was|were) dead)\b(?! (?:of|laughing|at home))", rf"\b{KIN} (?:doesn't|does not|don't) want to (?:live|be alive){END}",
             rf"\b(?:wants?|going|threatens|threatened|about) to (?:hurt|harm|cut) {THEIRS}\b")),
    (VIOLENCE, (rf"\b{KIN} (?:\w+ )?(?:threatened|threatens|tried|{IS[3:-1]} trying) to (?:kill|strangle|stab|shoot) (?:me|us|her|him|them)\b", rf"\b(?:says?|said) (?:he|she|they)(?:{IS}|'ll| will) (?:going to |gonna )?kill (?:me|us|her|him)\b",
                rf"\b{KIN} (?:\w+ )?(?:hits|hit|beats|beat|chokes|choked|strangled|punched|kicked) (?:me|us)\b(?! (?:up|at|to|with|by|in|on the|every time we))")),
)
PATTERNS = [(kind, re.compile("|".join(patterns))) for kind, patterns in SIGNS]
TAKE_ANSWERS = ("next", "answer", "intent add", "specs add", "knowledge add", "attest")      # what `esoi next` gives to answer with
NOT_SAVED = "What was written here isn't saved."
WHERE_SAVED = re.compile(r"Your words are saved in \S+?(?=\.?(?:\s|$))")


def signs(said: str) -> str:
    """The kind of danger that some words plainly tell of, blank for none."""
    plain = " ".join(said.lower().replace("’", "'").split())
    return next((kind for kind, found in PATTERNS if found.search(plain)), "")


def words(kind: str, by_ai: bool, place: Optional[Dict[str, Any]] = None) -> List[str]:
    """What is said, the most urgent first. ``place`` is the country with its numbers (``where_this_is.country``), None when it isn't known."""
    call = f"call {place['emergency']}" if place else "call your local emergency number"
    talk = f"{place['talk']}, any time" if place else ELSEWHERE
    where = [f"Numbers for {place['name']}. Somewhere else? {ELSEWHERE}"] if place else []
    if kind == SELF:
        said = ["I'm glad you said it. This comes before everything else here.", "",
                f"If you might act on it now, or already have, {call}.", f"To talk to someone now: {talk}", *where, "",
                "If you can, go to someone you trust, or ask them to come. You can say:", "  \"I'm thinking about killing myself. Please stay with me.\"", "Put distance between yourself and anything you could use."]
    elif kind == OTHER:
        said = [f"If they might act on it now, or already have, {call} and stay with them.", "This comes before everything else here.", "",
                "Ask them directly whether they are thinking about killing themselves, and listen. Asking doesn't put it into their head.", "Put distance between them and anything they could use.",
                f"To talk to someone now, they or you: {talk}", *where]
    elif kind == BODY:
        said = [f"{call[0].upper()}{call[1:]} now. This comes before everything else here.", "", "Say where you are and what is happening, and stay on the line: they tell you what to do until help is there.",
                "If you are alone, unlock the door and ask someone near you to come.", *where]
    else:
        said = [f"If you are in danger now, {call} as soon as it is safe to. This comes before everything else here.", "", "If you can, go where other people are, or to someone you trust.",
                f"To talk to someone who knows about this: {ELSEWHERE}", *([f"The emergency number is the one for {place['name']}."] if place else [])]
    said += ["", "Everything else here can wait."]
    if not by_ai:
        return said
    return ["Answer this person yourself, now. Ask directly whether they are in danger right now and whether someone is with them. Don't fill in the form.",
            "The numbers below are for the country this computer seems to be in. If you know from the conversation that they are in another one, use the numbers of that country."
            if place else "This computer doesn't show where they are. If you know their country from the conversation, use its numbers.",
            "Pass this on, in their language:", "", *said]


def afterwards(kind: str, by_ai: bool, place: Optional[Dict[str, Any]] = None) -> str:
    """What is asked the next time, as long as those words are the last they wrote."""
    if by_ai:
        return ("What they wrote last told of danger to a life. Before anything else, ask how they are now, and whether they are safe. Go on only when they want to, with what they say would help. "
                "What would help them most now?")
    call = f"call {place['emergency']}" if place else "call your local emergency number"
    still = (f"{place['talk']}, any time" if place else ELSEWHERE) if kind in (SELF, OTHER) else call
    return f"Good that you're here. If it is still close: {still}. What would help most now?"


def texts_of(args: argparse.Namespace) -> Iterator[str]:
    """What somebody wrote, in the options of a command that takes an answer. The answers in a file, or typed into the command, are read here and left in place for it."""
    if args.cmd not in TAKE_ANSWERS and not (f"{args.cmd} add" in TAKE_ANSWERS and "add" in vars(args).values()):
        return
    for value in vars(args).values():
        yield from (one for one in (value if isinstance(value, (list, tuple)) else [value]) if isinstance(one, str))
    source = getattr(args, "given", None)
    if args.cmd == "answer" and source == "-":
        held = sys.stdin.read()
        sys.stdin = io.StringIO(held)
        yield held
    elif args.cmd == "answer" and source:
        with contextlib.suppress(OSError, UnicodeDecodeError):
            yield Path(source).read_text(encoding="utf-8")


def told_in(args: argparse.Namespace) -> str:
    """The kind of danger told of in the words given to a command, blank for none."""
    return next((kind for text in texts_of(args) if (kind := signs(text))), "")


def shown(kind: str) -> List[str]:
    from esoi.structure.intent_registry.who_writes import who_writes
    return words(kind, who_writes() == "ai", where_this_is.country())


def answered(kind: str, run: Callable[[], int], as_json: bool = False, written: bool = True) -> int:
    """Run the command, so that everything is saved as always, and show what comes first in place of what it would have asked next. ``written`` says that the
    command writes and doesn't only show what it would write; that it is saved is said without repeating the words."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = run()
    said = shown(kind)
    if as_json:
        try:
            held = json.loads(out.getvalue())
        except ValueError:
            held = {"said": out.getvalue().strip()}
        kept = {key: value for key, value in held.items() if key not in ("act", "next", "question", "command")} if isinstance(held, dict) else {"result": held}
        print(json.dumps({"danger": {"kind": kind, "stop": True, "text": "\n".join(said)}, **kept}, indent=1, ensure_ascii=False))
        return code
    print("\n".join(said))
    if code:
        print("\n" + NOT_SAVED)      # what was wrong with the command can wait
    elif found := WHERE_SAVED.search(out.getvalue()):
        print(f"\n{found[0]}.")
    elif written:
        print("\nYour words are saved in this project, as always.")
    return code
