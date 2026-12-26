"""``esoi next`` as a person reads it: one plain question or step, one command, and what comes after it.

The full answer (``next_milestone``) holds everything an agent may need: every act, choice, finding and way in. A person who asks what to do next needs one thing, so
``step_of`` takes the act the full answer chose and says it in plain words, and ``lines`` prints it. Nothing is decided here and nothing is hidden: ``--all`` prints the whole answer.
"""
from __future__ import annotations

import dataclasses
import datetime
import json
import re
import shlex
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.terminal_text import amount, quoted, sentence
from esoi.structure.intent_registry.who_writes import who_writes
from esoi.structure.library_adoption import exact_fields as fields
from esoi.structure.library_adoption import options
from esoi.optimization.keep_metric_record import in_danger, where_this_is
from esoi.optimization.leaderboard import closed_answers, left_open, noted_by_hand, noted_standing, way_in_use
from esoi.structure.library_adoption import screen
from esoi.structure.library_adoption.screen import Piece

#: The first draft of an intent, one line each: the question, and what the next one asks for.
DRAFT = {"problem": ("What gets in the way of this now?", "how it is once this goes well"),
         "ideal": ("How is it once this goes well? What would you notice?", "one way to get there"),
         "solution": ("What is one way to get there?", "how you will tell that it works"),
         "metric": ("How will you tell that it works? Name one thing you can notice or count.", "ways to do it, to compare")}
#: What an answer is called once it is given, by the field it fills.
LABELS = {"Problem: Description + Name": "In the way", "Ideal: State Description + Name": "You would notice", "Solution: Description + Name": "One way", "Solution: Measures of Success; Metric: Purpose": "It works when"}
ASKED_FIRST = {"who": "Who it is for", "never": "Must not happen", "often": "How often"}      # what is asked before a way is tried
ONE_OF = {"problems": "problem", "ideals": "ideal", "solutions": "solution"}
ANSWER = "YOUR ANSWER"
ALL_DONE = "Nothing is left"
OPEN_FIRST = (("a name", "intent", "name"), ("what it is all for", "intent", "vision_statement"), ("what gets in the way", "problem", "description"), ("what they would notice once it goes well", "ideal", "state_description"),
              ("what to do", "application", "answer"), ("with what values", "application", "arguments"), ("who does it", "applied_solution", "operator"), ("how to tell that it works", "solution", "measures_of_success"))
ALL_AT_ONCE = (f"Hold it against everything that is open ({', '.join(f'{label} {fields.shown(fields.exact(entity, key))}' for label, entity, key in OPEN_FIRST)}) and fill in "
               "all it says or implies at once. `esoi answer` shows the form.")
#: The field each line of the first draft fills.
FILLS = {"problem": (("problem", "description"), ("problem", "name")), "ideal": (("ideal", "state_description"), ("ideal", "name")), "solution": (("solution", "description"), ("solution", "name")),
         "metric": (("solution", "measures_of_success"), ("metric", "purpose"))}


@dataclass(frozen=True)
class Ask:
    """One question of a step: the words that stand for its answer in the command, the question, the exact field the answer fills, and a word or two for what was answered. ``read`` turns what was typed
    into the words for each place in the command (and, for "", into what is shown as the answer), and is None for an answer that goes in as it is; it returns nothing for what it can't take for sure. A place
    that begins with "?" is none in the command: ``COMMAND`` stands for another command, ``NUMBER_NEXT`` for a number that is asked next, ``WHY`` for words behind a number. ``choices`` are what can be picked by number, and
    ``when`` says, from the answers so far, whether the question is asked at all. ``keeps`` gives the command that saves what was typed so far, for words that ``read`` couldn't take, and with no words for whoever stops here."""
    blank: str
    question: str
    field: str = ""
    label: str = ""
    read: Optional[Callable[[str], Dict[str, str]]] = dataclasses.field(default=None, compare=False)
    #: For a question that takes several answers, one a line: the words of the command that saves them all.
    several: Optional[Callable[[List[str]], List[str]]] = dataclasses.field(default=None, compare=False)
    choices: Tuple[str, ...] = ()
    keeps: Optional[Callable[[Mapping[str, str], str], List[str]]] = dataclasses.field(default=None, compare=False)
    when: Optional[Callable[[Mapping[str, str]], bool]] = dataclasses.field(default=None, compare=False)


COMMAND, NUMBER_NEXT, WHY = "?command", "?number", "?why"


def any_result(words: Sequence[str]) -> List[str]:
    """The words of a command in which what stands for any result is the ``pass`` that the answers to pick from fill in."""
    return [re.sub(r"(^|=)RESULT$", r"\1pass", word) for word in words]


@dataclass(frozen=True)
class Step:
    """What to do now (``says``), the one command that does it, and what comes after it. Where ``says`` holds more than one question, or words of theirs, ``asks`` and ``said`` give them one by one.
    ``outcome`` holds what is asked once somebody did it, and ``choices`` what an answer that couldn't be read can mean, each with its command."""
    says: str
    command: str
    after: str = ""
    asks: Tuple[Ask, ...] = ()
    said: str = ""
    outcome: Tuple[Ask, ...] = ()
    choices: Tuple[Mapping[str, str], ...] = ()

    def filled(self, answers: Mapping[str, str]) -> List[str]:
        """The words of the command with each answer in its place, for a call without a shell. An answer that is an option of its own stands at the end."""
        out = shlex.split(answers.get(COMMAND, self.command))
        out = any_result(out) if "pass" in answers else out
        for blank, text in answers.items():
            if blank.startswith("?"):
                continue
            if blank.startswith("--"):
                out.append(text)
                continue
            whole = blank in out
            out = [text if word == blank else word if whole else word[:-len(blank)] + text if word.endswith(f"={blank}") else word.replace(blank, text, 1) if " " in blank else word for word in out]
        if HAPPENED in out[1:] and out[(at := out.index(HAPPENED)) - 1] in ("--reason", "--said"):      # nobody said more than how it went
            out = [*out[:at - 1], *out[at + 1:]]
        if why := answers.get(WHY):      # said behind the number, so it goes with the words that are there
            at = next((n for n, word in enumerate(out) if word in ("--reason", "--said")), 0)
            out = [*out[:at + 1], f"{out[at + 1]}; {why}", *out[at + 2:]] if at else [*out, "--reason", why]
        return out

    def questions(self) -> Tuple[Ask, ...]:
        """Each question of the step, with its exact field apart from its words. None when its command waits for no words."""
        if self.asks or ANSWER not in self.command:
            return self.asks
        text, _, place = self.says.partition(" [")
        named = place.rstrip("]")
        return (Ask(ANSWER, text, f"[{named}]" if named else "", LABELS.get(named) or named.split(": ")[-1].split(",")[0].capitalize() or "Your answer"),)


def first_sentence(text: str) -> str:
    """The first sentence of a longer text, without what stands in brackets."""
    text, whole = " ".join((text or "").split()), None
    while text != whole:      # brackets inside brackets too
        whole, text = text, re.sub(r"\s*\([^()]*\)", "", text)
    return re.split(r"(?<=[.?!:;])\s", text, maxsplit=1)[0].rstrip(":;")


def draft_step(intent_id: str, kind: str, solution: str = "", material: int = 0) -> Step:
    """One line of the first draft: the question and the command that writes the answer."""
    question, after = DRAFT[kind]
    known = f" (Something in the {material} passages you brought in may already say it.)" if material else ""
    return Step(f"{question} One sentence is enough.{known} [{fields.fills(*FILLS[kind])}]", f'esoi specs add {intent_id} {kind} "{ANSWER}"' + (f" --solution {solution}" if solution else "") + " --apply", after)


def gather_step(intent_id: str, left: bool = False) -> Step:
    """What a person alone could do, all of it at once, so that they choose before anything is asked about one of them. One thing is no choice: it is what they will do. ``left``: they said that they know nothing."""
    if left:
        return Step("You don't know yet what could be done. Ask somebody who had the same what they did, and add that.", f'esoi answer {intent_id} --option "WHAT THEY DID" --apply', "you choose one, or do the one there is")
    question = "What could you do about it? One thing a line, as many as come to mind. An empty line ends the list."
    return Step(question, f'esoi answer {intent_id} --option "{ANSWER}" --apply', "you choose one", asks=(Ask(ANSWER, question, fields.shown(fields.exact("application", "answer")), "You could do",
                several=lambda texts: ["answer", intent_id, *(w for text in texts for w in ("--option", text)), *(["--choose", texts[0]] if len(texts) == 1 and not closed_answers.unknown(texts[0]) else []), "--apply"]),))


def entry_step(act: Dict[str, Any]) -> Step:
    return Step(act.get("question") or "What do you want to work on?", f'esoi next --prompt "{ANSWER}"', "a name for it", asks=(Ask(ANSWER, act.get("question") or "What do you want to work on?", label="On your mind"),))


HAPPENED = "WHAT HAPPENED"
BETTER = {"more": "--higher-is-better", "less": "--lower-is-better"}


def a_share(text: str) -> str:
    """The share that a result such as 8/10 is; blank for anything else."""
    found = closed_answers.read("went", text).meaning
    return found if found and found != "unknown" and noted_by_hand.read_result(found).kind == noted_by_hand.SHARE and not noted_by_hand.bare(found) else ""


def how_it_went(text: str, numbers: bool = True, more: Mapping[str, str] = {}, shares: bool = False) -> Dict[str, str]:
    """The result that one of the numbered answers or a plain one ("it worked", 8/10, 45) stands for; nothing for a sentence, whose meaning is theirs to say, or for "don't know". ``more``: what else can be picked, each with its command."""
    found = closed_answers.how_it_went(text, numbers, list(more))
    why = {HAPPENED: found.why} if found.why else {}
    if found.meaning in more:
        return {COMMAND: more[found.meaning], "": found.meaning}
    if found.meaning == "counted":
        return {NUMBER_NEXT: "yes", "": "", **why}
    if not found.meaning and shares and (result := a_share(text)):
        return {"pass": result, "": text}
    return {"pass": found.meaning, "": dict(closed_answers.WENT).get(found.meaning, text), **why} if found.meaning not in ("", "unknown") else {}


def a_number(text: str, blank: str) -> Dict[str, str]:
    """The number that somebody typed, for its place in the command; nothing for anything else."""
    found = closed_answers.read("went", text).meaning
    return {blank: found} if found and found != "unknown" and found not in dict(closed_answers.WENT) else {}


def pick(choices: Sequence[Mapping[str, str]]) -> Callable[[str], Dict[str, str]]:
    """What a typed answer is where some are numbered: that number's command, or else the words as they are, where the step's own command takes words. One that is no number of the list, or says more than one, is asked again."""
    def read(text: str) -> Dict[str, str]:
        found = closed_answers.pick(text, [one["label"] for one in choices])
        if found.meaning == "unknown":
            left = next((one for one in choices if closed_answers.unknown(one["label"])), None)
            return {COMMAND: left["command"], "": left["label"]} if left else {ANSWER: text}
        command = choices[found.numbers[0] - 1]["command"] if len(found.numbers) == 1 else ""
        if command and found.why and "--meaning" in (words := shlex.split(command)):
            return {ANSWER: closed_answers.with_meaning(words[words.index("--meaning") + 1], found.why), "": choices[found.numbers[0] - 1]["label"]}
        if command:
            return {COMMAND: command, "": choices[found.numbers[0] - 1]["label"], **({WHY: found.why} if found.why else {})}
        return {} if re.fullmatch(r"[\d\s.,;&/+-]*", text) and not closed_answers.one_day(text) else {ANSWER: text}
    return read


def open_result(act: Mapping[str, Any]) -> Tuple[Ask, ...]:
    """What some words about how it went mean, and the number where something was counted."""
    if act["question"].endswith(left_open.NUMBER_ASKED):      # nothing to pick from: the number itself, or that nobody knows it
        noted, nobody = (one["command"] for one in act["choices"][-2:])
        return (Ask("NUMBER", act["question"], label=act["asks"], read=lambda text: {COMMAND: noted, "": text, **number} if (number := a_number(text, "NUMBER")) else {COMMAND: nobody} if closed_answers.unknown(text) else {}),)
    read = pick(act["choices"])

    def which(text: str) -> Dict[str, str]:
        found = read(text)
        number = a_number(text, "NUMBER")
        if (not found or ANSWER in found) and number:      # the number itself, in place of saying that something was counted
            counted = next((one["command"] for one in act["choices"] if "NUMBER" in one["command"].split()), "")
            return {COMMAND: counted, "": text, **number} if counted else {}
        return {} if ANSWER in found else {**found, NUMBER_NEXT: "yes"} if "NUMBER" in found.get(COMMAND, "").split() else found
    return (Ask(COMMAND, act["question"], label=act["asks"], read=which, choices=tuple(one["label"] for one in act["choices"])),
            Ask("NUMBER", "What was the number?", label="Result", read=lambda text: a_number(text, "NUMBER"), when=lambda answers: NUMBER_NEXT in answers))


def decide_way(act: Mapping[str, Any]) -> Tuple[Ask, ...]:
    """Which way from now on, why, and who says so, where that isn't known."""
    read = pick(act["choices"])

    def which(text: str) -> Dict[str, str]:
        found = read(text)
        return {**{key: said for key, said in found.items() if key != WHY}, **({way_in_use.REASON: found[WHY]} if WHY in found else {})} if COMMAND in found else {}
    return (Ask(COMMAND, act["question"], label="From now on", read=which, choices=tuple(one["label"] for one in act["choices"])),
            Ask(way_in_use.REASON, "Why?", label="Because", when=lambda answers: way_in_use.REASON not in answers),
            *([] if act["holder"]["name"] else [Ask("NAME", "Who decides this? Type a name.", label="Decided by")]))


HARM_ASKS = ((noted_standing.MAY_GO_ON, "Why may it go on, and what keeps it safe?", "Because"), (HAPPENED, "What happened?", "What happened"),
             (noted_by_hand.CHANGED, "What do you change so that it can't happen again?", "Changed"), ("NAME", "Who decides this? Type a name.", "Decided by"))


def decide_harm(act: Mapping[str, Any]) -> Tuple[Ask, ...]:
    """What becomes of a way in use that hurt somebody, and what the command of that answer still needs."""
    read = pick(act["choices"])
    return (Ask(COMMAND, act["question"], label="Decided", read=lambda text: found if COMMAND in (found := read(text)) else {}, choices=tuple(one["label"] for one in act["choices"])),
            *(Ask(blank, question, label=label, when=lambda answers, blank=blank: blank in answers.get(COMMAND, "")) for blank, question, label in HARM_ASKS))      # type: ignore[misc]


def outcome_of(act: Mapping[str, Any]) -> Tuple[Ask, ...]:
    """What is asked once somebody carried out what an act says: which way it was, where there are several, and how it went. Nothing on the day they said that they don't know."""
    if HAPPENED not in act.get("command", "") or "--crossed" in act["command"] or act.get("left_today"):
        return ()
    words = any_result(shlex.split(act["command"]))
    ways = list(act["ways"].items()) if isinstance(act.get("ways"), dict) else []
    which = words[3] if len(ways) > 1 else ""
    takes = act.get("takes", "")
    better, numbers = act.get("undirected", ""), "undirected" in act and not takes      # whether something may have been counted: only where nothing says yet what a result is
    place = "NUMBER" if any(word == "NUMBER" or word.endswith("=NUMBER") for word in words) else "pass"
    more = {"It is done, nothing more of it": f"esoi answer {act['intent']} \"done: {act['applied_id']}\" --apply"} if act.get("done_before") else {}

    def way(text: str) -> Dict[str, str]:
        found = closed_answers.pick(text, [name for _, name in ways])
        key = found.numbers[0] - 1 if len(found.numbers) == 1 else -1
        return {which: ways[key][0], "": ways[key][1], **({HAPPENED: found.why} if found.why else {})} if key >= 0 else {}

    def noted(answers: Mapping[str, str]) -> str:
        return answers.get("NUMBER") or answers.get("pass", "")

    def said(answers: Mapping[str, str], text: str) -> List[str]:
        """The command with what was typed as the result, which keeps it as what happened where it is none."""
        result = text or noted(answers) or answers.get(HAPPENED, "")
        about = f"How it went with {answers.get(which) if which else words[3]} on {datetime.date.today()}"
        if not result or not numbers and re.fullmatch(r"\d+", text):      # a number that the list doesn't have
            return []
        if which and which not in answers:
            return ["esoi", "answer", act["solution"], f"How it went with {left_open.ONE_OF_THEM} on {datetime.date.today()}: {text}", "--apply"] if text and not text.strip(" .").isdigit() else []      # a number that the list doesn't have is asked again
        if text and noted(answers):      # which way is better: only that nobody knows it can be kept
            return ["esoi", "answer", act["solution"], f"{about}: {closed_answers.with_meaning(text, '; '.join(filter(None, (noted(answers), answers.get(HAPPENED, '')))))}", "--apply"] if closed_answers.unknown(text) else []
        out = [answers.get(word, word) if word == which else result if word == place else f"{word[:-len(place)]}{result}" if word.endswith(f"={place}") else word for word in words]
        out = [f"{act['applied_id']}={word}" if out[n - 1] == "--went" and "=" not in words[n] else word for n, word in enumerate(out)]
        at = next(n for n, word in enumerate(words) if word == HAPPENED)
        why = answers.get(HAPPENED, "") if result != answers.get(HAPPENED) else ""
        return [*out[:at - 1], *([out[at - 1], why] if why else []), *out[at + 1:], *([answers["--better"]] if "--better" in answers else [])]
    done = next(iter(more.values()), "")
    went = [Ask(place, left_open.NUMBER_ASKED + (" Or type done, if nothing more of it is left to do." if done else ""), label="Result", read=lambda text: {COMMAND: done} if done and text.lower().strip(" .") == "done" else a_number(text, place), keeps=said)] if place == "NUMBER" else [
        Ask("pass", f"{'If you did it again, how' if more else 'How'} did it go? Type the number you counted ({act['counts']}), a result such as 8/10, or in words: it went well, it didn't go well, in between." + (" Or type done, if nothing more of it is left to do." if done else ""), label="How it went", keeps=said,
            read=lambda text: {COMMAND: done} if done and text.lower().strip(" .") == "done" else a_number(text, "pass") or how_it_went("" if text.strip(" .").isdigit() else text))] if numbers and act.get("counts") else [      # a list with numbers would take a small count for a choice
        Ask("pass", ("If you did it again, how did it go? Type a number" if more else "How did it go? Type a number") + (", or a result such as 8/10 or 45." if numbers else ", or a result such as 8/10." if takes and "undirected" in act else "."), label="How it went", read=lambda text: how_it_went(text, numbers, more, bool(takes)), keeps=said,
            choices=tuple(label for _, label in closed_answers.WENT) + ((closed_answers.COUNTED,) if numbers else ()) + tuple(more)),
        Ask("pass", "What was the number?", label="Result", read=lambda text: a_number(text, "pass"), when=lambda answers: NUMBER_NEXT in answers and "pass" not in answers, keeps=said)]
    return (*([Ask(which, "Which one did you do? Type its number.", label="What you did", read=way, choices=tuple(name for _, name in ways), keeps=said)] if which else []), *went,
            *([Ask("--better", f"Which is better, more of this or less of it? {better}. Type more or less.", label="Better is", read=lambda text: {"--better": BETTER[text.lower().strip(' .')]} if text.lower().strip(" .") in BETTER else {},
                   when=lambda answers: noted(answers) not in dict(closed_answers.WENT) and COMMAND not in answers, keeps=said)] if better else []),
            Ask(HAPPENED, "What happened?", label="What happened", when=lambda answers: noted(answers) == "fail" and HAPPENED not in answers and COMMAND not in answers, keeps=said))      # what to change follows from it


NAME_LENGTH = 8      # words: what they said first is short enough to be the name too


def prompt_step(act: Dict[str, Any], begun: bool) -> Step:
    """After the entry question was answered: the closest thing that exists, when the words point at one, else something new."""
    said = act.get("input", {}).get("top_of_mind", "")
    if act.get("route") in ("notice-first", "too-much"):   # nothing to name yet: they don't know what they want, or it is too much at once
        return Step(act["question"], act["command"], "")
    if act["kind"] == "entry-routed":   # nothing came to mind: begin with the whole
        return Step("That is fine. What are the main areas of your life, such as health, work and family?",
                    'esoi intent design "MY LIFE" --vision "HOW IT IS WHEN IT GOES WELL" --areas "Health;Work;Family" --apply', "one area to begin with")
    if danger := in_danger.signs(said):      # what they wrote last told of danger: how they are now comes before any name for it
        return Step(in_danger.afterwards(danger, who_writes() == "ai", where_this_is.country()), f'esoi next --prompt "{ANSWER}"', "")
    chosen = next((c for c in act.get("choices", []) if c["id"] == act.get("chosen")), None)
    if chosen and chosen["id"] != "new-intention" and (begun or act.get("holder", {}).get("type") == "ai"):
        return Step(f'You said: "{said}". The closest to it: {chosen["name"]}.', chosen["command"], "")
    if who_writes() == "ai":      # whoever reads the words can fill in everything they say at once; a person alone is asked one question at a time
        return Step(f'They said: "{said.rstrip(".")}." {ALL_AT_ONCE}', "esoi answer --from FILE --apply", "Its owner is shown what was understood, all together, and asked only what is still open")
    short = said.rstrip(" .!") if len(said.split()) <= NAME_LENGTH else ""
    name, vision = quoted(short) if short else '"SHORT NAME"', Ask("HOW IT IS ONCE IT GOES WELL", "How is it once it goes well?", fields.shown(fields.exact("intent", "vision_statement")), "Once it goes well")
    if short:
        return Step(f'You said: "{said}". Next: Say how it is once it goes well [{fields.fills(("intent", "vision_statement"))}].', f'esoi intent add {name} --vision "HOW IT IS ONCE IT GOES WELL" --apply', "what gets in the way", asks=(vision,), said=said)
    return Step(f'You said: "{said}". Next: Give it a short name [{fields.fills(("intent", "name"))}], and say how it is once it goes well [{fields.fills(("intent", "vision_statement"))}].', 'esoi intent add "SHORT NAME" --vision "HOW IT IS ONCE IT GOES WELL" --apply', "what gets in the way",
                asks=(Ask("SHORT NAME", "What is a short name for it?", fields.shown(fields.exact("intent", "name")), "Name"), vision), said=said)


def field_step(act: Dict[str, Any], intent_id: str) -> Step:
    """One empty field of a specification: the question its template asks."""
    if act.get("spec_kind") == "intent":
        return Step(f"What is {intent_id} for? Say it as something already true, in one sentence. [{fields.fills(('intent', 'vision_statement'))}]", act["command"].replace("YOUR TEXT", ANSWER), "what gets in the way")
    choices = act.get("candidates") or []
    if choices:
        kind = act["field"].removesuffix("_ids").replace("_", " ")
        one = len(choices) == 1
        return Step(f'The {act["spec_kind"]} "{act.get("spec_name") or act["spec_id"]}" goes with a {kind}.' + ("" if one else f" Which one: {', '.join(choices)}?"),
                    act["command"].replace(" ID --by", f" {choices[0]} --by") if one else act["command"], remaining_of(act))
    question = act.get("question", "").split(" Note:")[0]
    place = f" [{fields.fills((act['spec_kind'], act['field']))}]" if (act["spec_kind"], act.get("field")) in fields.template() else ""
    return Step(f'About the {act["spec_kind"]} "{act.get("spec_name") or act["spec_id"]}": {question}{place}', act["command"].replace("YOUR TEXT", ANSWER), remaining_of(act))


def remaining_of(act: Dict[str, Any]) -> str:
    left = int(act.get("remaining") or 1) - 1
    return f"{amount(left, 'more detail')} of the same {act.get('spec_kind', 'solution')}, which can wait until they matter" if left > 0 else ""


def milestone_step(entry: Dict[str, Any], subject: str) -> Step:
    """A milestone and the next measurement toward it."""
    act = entry["act"]
    aim = (entry.get("sentence") or "no words yet").rstrip(".")
    command = {"migrate": "esoi milestones migrate --apply", "mark-met": f"esoi next --met {entry.get('id') or 'MILESTONE_ID'} YYYY-MM-DD"}.get(act.get("kind"), "") or act.get("command") or f"esoi next {entry.get('id') or f'{subject} --all'}".replace("  ", " ")
    todo = {"migrate": "give its milestones ids, so progress can be kept", "mark-met": "note that it is reached", "translate": "say what would measure it",
            "run": f"measure {act.get('implementation') or 'it'}", "rate": "rate how likely it is to work"}.get(act.get("kind"), "see how to measure it")
    left = int(entry.get("total") or 0) - int(entry.get("position") or 0)
    by = f" (by {entry['target_text']})" if entry.get("target_text") else ""
    return Step(f"{entry.get('solution_name') or entry.get('solution_id')}, the next milestone: {aim}{by}. Now: {todo}.", command, f"{amount(left, 'more aim')} of the same solution" if left > 0 else "")


def act_step(act: Dict[str, Any], subject: str, begun: bool) -> Step:
    """The plain step of one act, whatever its kind: the known ones in their own words, any other by its first sentence and its first command."""
    kind = act.get("kind", "")
    intent_id = act.get("intent") or subject
    if kind == "entry":
        return entry_step(act)
    if kind in ("interpret-request", "entry-routed"):
        return prompt_step(act, begun)
    if kind == "choose-intent" and act.get("asks"):
        return Step(act["question"], act["command"], "what gets worse if it is late, then one of them with the reason" if act["asks"] == "wait" else "one of them, with the reason")
    if kind == "choose-intent":
        return Step(act["question"] + " " + ", ".join(f"{c['id']} ({c['name']})" for c in act["candidates"]), "esoi next ID", "")
    if kind in ("specify-first-type", "specify-next-type", "propose-one-liners") and who_writes() == "ai":      # the whole of it in one go, from whatever its owner says
        material = len(act.get("existing_material", []))
        asks = f"There are {material} passages about {subject} already. " if material else f"Ask the owner of {subject}, unless they said it already: What is on your mind about it? Anything goes: what gets in the way, how you would like it to be, what you might do. "
        return Step(asks + ALL_AT_ONCE, f"esoi answer {subject} --from FILE --apply", "its owner is shown what was understood, all together")
    if act.get("alone") and act["parameters"]["specification_type"] == "solutions":
        return gather_step(subject, bool(act.get("left")))
    if kind in ("specify-first-type", "specify-next-type", "propose-one-liners"):
        return draft_step(subject, ONE_OF.get(act["parameters"]["specification_type"], "problem"), material=len(act.get("existing_material", [])))
    if kind in options.STEP_OF:
        return Step(act["question"], act["command"], act["after"], outcome=outcome_of(act) if kind == "carry-out" else ())
    if kind == "form-metric":
        return draft_step(intent_id, "metric", act["solution"])
    if kind == "add-alternative":
        if act.get("asks") == way_in_use.ASKS:
            return Step(act["question"], act["command"], act["after"], choices=tuple(act["choices"]), asks=decide_way(act))
        if act.get("choices") and act["asks"] == "How it went":
            return Step(act["question"], act["command"], act["after"], choices=tuple(act["choices"]), asks=open_result(act))
        if act.get("choices"):
            return Step(act["question"], act["command"], act["after"], choices=tuple(act["choices"]), asks=(Ask(ANSWER, act["question"], label=ASKED_FIRST.get(act["asks"], act["asks"]), read=pick(act["choices"]), choices=tuple(one["label"] for one in act["choices"])),))
        if f'--crossed "{HAPPENED}"' in act["command"]:
            return Step(act["question"], act["command"], act["after"], asks=(Ask(HAPPENED, "What happened?", label="What happened"),))
        return Step(act["question"], act["command"], act["after"], asks=(Ask(ANSWER, act["question"], label=ASKED_FIRST.get(act.get("asks", ""), act.get("asks") or "A way to do it")),) if ANSWER in act["command"] else (),
                    outcome=outcome_of(act))
    if kind == "specify-field":
        return field_step(act, subject)
    if kind == "specify-loop-complete":
        rest = act.get("remaining", [])
        return Step(f"Everything {subject} needs to begin is written." + (f" {rest[0]['solution']} still has no {rest[0]['missing']}." if rest else " Try it, and note how it goes."),
                    rest[0]["command"] if rest else f"esoi next {subject} --all", "")
    if kind == "place-intent":
        found = tuple({"label": f"Yes, {c['name']}", "command": c["command"]} for c in act["choices"] or [{"name": act["next_step"]["say"].lower(), "command": act["next_step"]["command"]}]) + (act["none"],)
        return Step(act["question"], found[0]["command"], choices=found, asks=(Ask(COMMAND, act["question"], label="It helps with", read=pick(found), choices=tuple(c["label"] for c in found)),))
    choices = [c for c in act.get("choices", []) if isinstance(c, dict) and c.get("command")]
    if kind == "harm-in-use":      # each of the answers it asks for, with its command
        return Step(act["question"], act["command"], choices=tuple(choices), asks=decide_harm(act))
    says = act.get("question") or sentence(first_sentence(act.get("text", "")))
    command = act.get("command") or (choices[0]["command"] if choices else "") or (act.get("next_step") or {}).get("command", "")
    return Step(says, command.replace("YOUR TEXT", ANSWER) or f"esoi next {subject} --all", "other choices, listed with `--all`" if len(choices) > 1 else "")


def nothing_left(result: Dict[str, Any]) -> bool:
    """Whether a full answer holds nothing more to do."""
    return (result.get("act") or {}).get("kind", "specify-loop-complete") == "specify-loop-complete" and not (result.get("milestone") or result.get("next"))


def step_of(result: Dict[str, Any], subject: str, begun: bool) -> Step:
    """The one step of a full answer: its act, else its next milestone, else that nothing is left."""
    act = result.get("act")
    found = result.get("milestone") or next(iter(result.get("next") or []), None)
    if act and (result["kind"] != "intent" or not found or act.get("kind") not in ("specify-first-type", "specify-next-type")):
        return act_step(act, subject, begun)
    if isinstance(found, dict) and found.get("act"):
        return milestone_step(found, subject)
    return Step(f"{ALL_DONE} to do for {subject}: every aim written for it is met.", f"esoi next {subject} --all", "")


#: What else can be done, in the words of a person, by the id ``next_milestone`` gives each line. A line whose id is not here concerns ESOI's own tables: it is counted, and ``--rules`` shows it.
ALSO = {"decide": "To choose another way yourself, and say why", "override-selection": "To choose another way yourself, and say why", "results": "To see the results so far",
        "import-material": "To bring in a document you already have", "field-conflict": "Two owners answered differently; to see it", "way-conflict": "Two owners chose different ways; to see who chose what", "owner-conflict": "Two owners answered differently; to see each answer",
        "recheck-dependents": "Something you changed has others that depend on it; to note that you looked at them", "label-cases": "To look through the cases and correct them",
        "run-flow": "To go through the steps written for it", "command": "To carry it out", "fix-S8": "The pages are older than your last change; to write them again"}
OWN_TEXT = ("waiting", "recover-first")   # what stops everything else, said as it is
PLAIN_COMMANDS = {"fix-S8": "esoi check --write-docs"}


def everything(result: Dict[str, Any], subject: str, begun: bool) -> List[str]:
    """``--all`` in plain words, for a project that people carry out: the step, the other choices, the next milestone of each solution, and what else can be done, each with its command."""
    step = step_of(result, subject, begun)
    act = result.get("act") or {}
    says = sentence(act["text"]) if act.get("kind") in ("owners-disagree", "owner-unavailable", "review-after-change", "waiting-for-person") and act.get("text") else step.says
    out = [says] + ([f"  {step.command}"] if says == step.says else []) + ([f"After that: {step.after}."] if step.after and "--all" not in step.after else [])
    for choice in [*act.get("choices", []), act.get("none")]:
        if isinstance(choice, dict) and choice.get("command") and choice["command"] != step.command:
            out += [f"Or: {choice.get('label') or choice.get('text') or choice.get('name') or choice.get('id')}", f"  {choice['command']}"]
    aims = [milestone_step(e, subject) for e in [*(result.get("next") or []), result.get("milestone")] if isinstance(e, dict) and e.get("act")]
    for aim in (a for a in aims if a.says != step.says):
        out += [aim.says, f"  {aim.command}"]
    also = [i for i in result.get("also") or [] if act.get("kind") != "owners-disagree" or i["id"] not in ("field-conflict", "owner-conflict", "way-conflict")]   # said above already
    for item in also:
        if item["id"] in ALSO:
            out += [f"{ALSO[item['id']]}:", f"  {PLAIN_COMMANDS.get(item['id'], item['command'])}"]
        elif item["id"] in OWN_TEXT:
            out.append(sentence(item["text"]))
    hidden = sum(item["id"] not in ALSO and item["id"] not in OWN_TEXT for item in also)
    if hidden:
        out.append(f"{amount(hidden, 'more note')} about how the specifications fit together, none needed now: `esoi next{' ' + subject if subject else ''} --all --rules`.")
    return out


def header(result: Dict[str, Any], name: str) -> Piece:
    """What the screen is about, and the step of the whole way it is at, where it is at one."""
    at = options.STEPS.get(options.STEP_OF.get((result.get("act") or {}).get("kind", ""), 0))
    return Piece("header", name, label=at.name if at else "", number=str(at.number) if at else "", column=len(options.STEPS))


def asked(ask: Ask) -> List[Piece]:
    """One question as a person at a terminal sees it: what is asked, and beneath it what helps to answer."""
    question, more = (m[1], m[2]) if (m := re.match(r"(.*\?)\s+(.+)$", ask.question)) else (ask.question, "")
    return [Piece("question", question, ask.field), *([Piece("row", more, indent=2)] if more else []), *(Piece("row", f"{n} {label}", indent=2) for n, label in enumerate(ask.choices, 1))]


def step_pieces(step: Step) -> List[Piece]:
    """A step as a person at a terminal sees it: their own words first, then each question on a line of its own."""
    questions = step.questions()
    said = [Piece("words", f'"{step.said}"', label="You said:", column=10)] if step.said else []
    if questions:
        return said + [p for ask in questions for p in asked(ask)]
    if step.says.endswith("?"):
        return [Piece("question", step.says)]
    first, _, more = step.says.partition(". ")
    return [Piece("done" if first.startswith(ALL_DONE) else "title", first + "." * bool(more)), *([Piece("row", more, group=True)] if more else [])]


def lines(result: Dict[str, Any], subject: str, begun: bool, name: str = "", saved: str = "") -> List[str]:
    return screen.lines(pieces_of(result, subject, begun, name, saved)) if name or (result.get("act") or {}).get("kind") in options.STEP_OF else screen.plain(pieces_of(result, subject, begun, name, saved))


def pieces_of(result: Dict[str, Any], subject: str, begun: bool, name: str = "", saved: str = "") -> List[Piece]:
    """What is printed: the step, its command, and one line on what comes after and where the rest is. ``name`` is what the screen is about, and ``saved`` says where their words are kept."""
    step = step_of(result, subject, begun)
    everything = "`esoi next" + (f" {subject}" if subject else "") + " --all`"
    after = step.after[:1].upper() + step.after[1:]
    top = [header(result, name)] if name else []
    if (result.get("act") or {}).get("kind") in options.STEP_OF:      # they say themselves who it is for
        act = result["act"]
        whom = act["holder"]["name"] if act["kind"] != "carry-out" and who_writes() != "person" else ""      # a person who reads it needs no telling that it is for them
        return [*top, *([Piece("note", f"For {whom}:")] if whom else []), *screen.of_data(act["screen"]), *([Piece("command", step.command, indent=2, group=True)] if step.command and not any(p["is"] == "command" for p in act["screen"]) else []),
                             *([Piece("note", f"After that: {after}" + ("" if name else " (`esoi next`)."), group=any(p["is"] == "command" for p in act["screen"]))] if after else [])]
    if (result.get("act") or {}).get("screen") and name:
        shown = result["act"]["screen"]
        return [*top, *screen.of_data(shown), Piece("command", step.command, indent=2, group=True), *([Piece("note", f"After that: {after}")] if after else []), Piece("note", f"Everything else: {everything.strip('`')}")]
    does = result.get("operator") or (result.get("milestone") or next(iter(result.get("next") or []), None) or {}).get("operator", "")
    who = [Piece("note", f"Normally done by {does}.")] if does else []
    if name:
        ends = [f"After that: {after}"] * bool(after) + [f"Everything else: {everything.strip('`')}"] + [saved] * bool(saved)
        return [*top, *step_pieces(step), Piece("command", step.command, indent=2, group=True), *who, *(Piece("note", end) for end in ends)]
    picks = [p for n, one in enumerate(step.choices, 1) for p in (Piece("title", f"{n} {one['label']}:", group=n == 1), Piece("command", one["command"], indent=2))]
    return [Piece("question", step.says), *picks, *([] if any(one["command"] == step.command for one in step.choices) else [*([Piece("title", "Or in other words:")] if picks else []), Piece("command", step.command, indent=2, group=not picks)]), *who,
                         Piece("note", (f"After that: {after} (`esoi next`). " if after else "") + f"Everything else: {everything}." + (f" {saved}" if saved else ""))]


def say_also_id(config, ident: str, as_json: bool, say) -> None:
    """``esoi next label-cases`` (and the other ids of an `Also` line): the components the id applies to, each with its exact command."""
    items: List[Dict[str, str]] = []
    folder = config.evaluation
    components = sorted(p.name for p in folder.iterdir() if p.is_dir() and ((p / "cases.json").is_file() or (p / "cases.csv").is_file())) if folder.is_dir() else []
    if ident == "label-cases":
        text = "Labelling the cases: a person looks at each case's expected answer and corrects the labels that are wrong; the components with cases are listed with the command for each."
        items = [{"id": c, "command": f"esoi labels {c}"} for c in components]
    elif ident == "results":
        text = "The recorded results of each component with cases, per implementation."
        items = [{"id": c, "command": "esoi leaderboard"} for c in components]
    elif ident == "override-selection":
        text = "An owner chooses another implementation than the metric selected, with the reason recorded (a dry run first)."
        items = [{"id": "SOLUTION_ID", "command": "esoi override SOLUTION_ID --implementation NAME --why TEXT --apply"}]
    else:
        text = "A specification changed by a person has others that depend on it: review them, and say why."
        items = [{"id": "SPEC_ID", "command": "esoi affects SPEC_ID --why TEXT --apply"}]
    if as_json:
        say(json.dumps({"kind": "also", "id": ident, "text": text, "choices": items}, indent=1))
        return
    say(text)
    for item in items:
        say(f"- {item['id']}: `{item['command']}`")
    if not items:
        say("(no component has cases here: `esoi specs add INTENT metric ...` scaffolds a cases file)")
