"""An answer in somebody's own words: kept, and said back as it was understood, with how to say it otherwise.

Some answers have something worked out from them: a day to look, once or often, what must not happen, whether two ways were tried alike. Whoever gave one can only trust it when they see what was made of
it, so every command that keeps such an answer prints ``said_back``. An answer that fits no form ESOI can take for sure is kept as it is, nothing is worked out from it, and what it can mean is asked, each with its command. ``esoi answer SOLUTION "ANSWER" --apply`` answers the question that is open, or the one the words begin with ("how often: every week"),
and an answer given again takes the place of the earlier one."""
from __future__ import annotations

import datetime
import re
from typing import Any, Callable, List, Mapping, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import asked_before_a_number, closed_answers, how_often, left_open, noted_by_hand, noted_standing
from esoi.terminal_text import failure, sentence
from esoi.understanding.solution_consideration import knowledge, look_again

UNDERSTOOD = "Understood: "
TAKE_BACK = "To take this note back:"
SAID_BY = "person: in their own words"


MEANINGS = {("never", "none"): "nothing is named that must not happen", ("never", "unknown"): "nobody can name it yet, so stop when something goes wrong for anyone, and note it", ("never", "named"): "a way that causes this is stopped until somebody decides, whatever its number",
            ("alike", "yes"): "both were tried under the same conditions", ("alike", "no"): "the conditions were not the same, so the numbers alone can't decide",
            ("alike", "unknown"): "nobody can say whether the conditions were the same, so the numbers alone can't decide", ("harm", "yes"): "it happened, and `esoi next` asks with which result",
            ("harm", "no"): "nothing of the kind happened", ("harm", "unknown"): "nobody can say whether it happened, so the numbers alone can't decide", ("separate", "yes"): "each was an event of its own",
            ("separate", "no"): "it is one event, noted several times", ("separate", "unknown"): "nobody can say, so it counts as one event"}


def meaning(key: str, said: str) -> str:
    """What was worked out from an answer to the question ``key``; blank where nothing was."""
    return how_often.understood(said) if key == "often" else MEANINGS.get((key, closed_answers.read(key, said).meaning), "") if key != "who" else ""


def said_back(solution_id: str, claim: str) -> List[str]:
    """What was understood of a claim and the command that says it otherwise; or, where it wasn't read, what it can mean. Empty when nothing is worked out from such a claim."""
    key, lead, said = noted_by_hand.question_of(claim)
    if not key:
        return day_said_back(claim)
    if key in ("who", "left", "done") or closed_answers.read(key, said).meaning == "skipped":
        return []
    way = lead.rpartition(" of ")[2].removesuffix(" was a separate event") if key in ("harm", "separate") else ""
    if found := meaning(key, said):
        return [f"{UNDERSTOOD}{found}. If not, say it otherwise:", "  " + asked_before_a_number.answer_command(solution_id, key, way)]
    return ["Your words are kept, and nothing is worked out from them, because ESOI can't tell for sure what they mean. Which is it?",
            *numbered(asked_before_a_number.choices(solution_id, key, said, way)), *([f"{closed_answers.OR_ELSE[key]}:", "  " + asked_before_a_number.answer_command(solution_id, key, way)] if key in closed_answers.OR_ELSE else [])]


def numbered(choices: Sequence[Mapping[str, str]]) -> List[str]:
    """Each thing to choose from with its number, and its command on a line of its own."""
    return [line for n, one in enumerate(choices, 1) for line in (f"{n} {one['label']}:", f"  {one['command']}")]


def day_said_back(text: str, command: Optional[Callable[[str], str]] = None) -> List[str]:
    """What day the words of a decision or of something known set to look again, and how to set one where they don't. ``command`` makes the command that says the same with other words for the day."""
    today, day = datetime.date.today(), look_again.day_to_look(text)
    if day and day > today:
        return [f"{UNDERSTOOD}`esoi next` reminds you on {closed_answers.in_words(day)}. For another day, write “Look again on” and the day"]
    if day:
        return [f"{closed_answers.in_words(day)} has come already, so nothing reminds you. For a day to come, end with “Look again on” and that day", *([f"  {command('DAY')}"] if command else [])]
    offered = [one for one in closed_answers.dates_in(text) if one > today]
    if not offered:
        return ["No day to look again is set, because none was read. Write it as in “Look again on 5 February 2027”"] if re.search(r"\blook again\b", text, re.I) else []
    out = ["No day to look again is set, because ESOI can't tell for sure which day is meant" + (", or whether one is" if not look_again.days_to_look(text) else "") + ". To be reminded, " + ("choose:" if command else "end with one of these:")]
    return out + (numbered([{"label": f"On {closed_answers.in_words(one)}", "command": command(closed_answers.in_words(one))} for one in offered]) if command else [f"  Look again on {closed_answers.in_words(one)}" for one in offered])


def metric_said_back(solution_id: str, words: str) -> List[str]:
    """Which way counts as better, where the words of a metric say it or where it is a share, and how to say it otherwise."""
    direction = noted_standing.direction_of(words, [noted_by_hand.Try("", "", noted_by_hand.read_result("8/10"), "8/10")])[0] if words else ""
    other = {"lower": "higher", "higher": "lower"}.get(direction, "")
    return [f"{UNDERSTOOD}{'less' if direction == 'lower' else 'more'} of it is better. If not, say it otherwise:", f"  esoi new metric {solution_id} --{other}-is-better --apply"] if direction else []


def open_question(config: Any, solution_id: str) -> Tuple[str, str]:
    """``(the question, the words an answer to it is kept under)`` that `esoi next` asks about a solution now; blanks when none is open."""
    from esoi.optimization.keep_metric_record import specify_acts
    if act := specify_acts.question_before_trying(config, solution_id):
        return act["question"], noted_by_hand.ASKED[act["asks"]]
    return asked_of_the_notes(config, solution_id)


def asked_of_the_notes(config: Any, solution_id: str) -> Tuple[str, str]:
    """The same for what is asked about results that were noted."""
    found = noted_standing.comparison(config, solution_id)
    asks = next((v.asks for v in (found.verdict, *(s.verdict for s in found.standings)) if v and v.asks and v.asks.claim), None) if found else None
    return (asks.question, asks.claim) if asks else ("", "")


def lead_for(config: Any, solution_id: str, key: str, given: str) -> str:
    """The words under which an answer to ``key`` is kept: the full ones of the question that is open, or of the answer it corrects."""
    if key in noted_by_hand.ASKED:
        return noted_by_hand.ASKED[key]
    if key in ("went", "left", "done"):
        return given
    lead = asked_of_the_notes(config, solution_id)[1]
    before = [words for words, _, _ in noted_by_hand.said_about(config, solution_id, key)]
    asked = [words for words in [lead, *reversed(before)] if noted_by_hand.question_of(words + ": x")[0] == key]
    named = given.rpartition(" with ")[2] if " with " in given else ""
    return next((words for words in asked if not named or asked_before_a_number.about(words, named)), "")


def keep(config: Any, solution_id: str, claim: str, source: str = SAID_BY, add_to: bool = False) -> Tuple[str, List[str]]:
    """Keep an answer, and mark the earlier ones to the same question as replaced by it: ``(its id, the answers it replaced)``. With ``add_to`` they stay beside it."""
    key, lead, said = noted_by_hand.question_of(claim)
    before = [] if add_to else [row for row in knowledge.rows(config) if solution_id in knowledge.ids(row.get("solution_ids", "")) and (row.get("status") or "active") == "active" and row.get("claim") != knowledge.one_line(claim)
                                and noted_by_hand.question_of(row.get("claim") or "")[0] == key and (key in (*noted_by_hand.ASKED, "alike") or noted_by_hand.question_of(row["claim"])[1] == lead)]
    ident, _ = knowledge.add(config, {"claim": claim, "kind": "best guess", "source": source, "solution_ids": [solution_id]})
    knowledge.supersede(config, {row["knowledge_id"]: ident for row in before})
    if closed_answers.read(key, said).meaning != "skipped" if key else True:      # what was left out is no answer to show on a page
        knowledge.link(config, solution_id, ident)
    knowledge.unlink(config, solution_id, [row["knowledge_id"] for row in before])
    return ident, [noted_by_hand.question_of(row["claim"])[2] for row in before]


def run_cli(config: Any, solution_id: str, text: str, apply: bool, say: Callable[[str], None] = print, fail: Optional[Callable[[str], None]] = None, means: str = "") -> int:
    """``esoi answer SOLUTION "ANSWER" [--apply]``: 0 when it is kept or shown, 2 when no question is open for it. With ``means`` the words name a question, and the answer it has is kept with this meaning."""
    fail = fail or say
    if means:
        return keep_meaning(config, solution_id, text, means, apply, say, fail)
    key, given, said = noted_by_hand.question_of(text)
    question, lead = open_question(config, solution_id)
    if not text.strip():
        say(f"{question}\n  {asked_before_a_number.answer_command(solution_id)}" if question else f"No question is open for {solution_id}. What comes next:\n  esoi next {solution_id}")
        return 0
    if key and not said:
        fail(failure("Nothing was kept: the answer is missing after the question"))
        return 2
    lead, said = (lead_for(config, solution_id, key, given), said) if key else (lead, " ".join(text.split()))
    if key == "went" and apply:
        return keep_how_it_went(config, solution_id, f"{lead}: {said}", say)
    if not lead:
        fail(failure(f"No question like this is open for {solution_id}, so nothing was kept. What comes next:\n  esoi next {solution_id}"))
        return 2
    claim = f"{lead}: {said}"
    replaced = keep(config, solution_id, claim)[1] if apply else []
    say(f"{'Kept' if apply else 'Would keep'}: {sentence(said)} ({lead[:1].lower()}{lead[1:]})" + (f", in place of “{'; '.join(replaced)}”" if replaced else ""))
    for line in said_back(solution_id, claim):
        say(line)
    say("Next: `esoi next`" if apply else "Nothing is kept yet: add --apply")
    return 0


def keep_how_it_went(config: Any, owner: str, claim: str, say: Callable[[str], None]) -> int:
    """Words about how it went, kept, with what they can mean, or, where nobody knows, how to go on."""
    way, day, words = left_open.said_of(claim)
    left_open.keep_words(config, owner, way, day, words)
    if left_open.nobody_knows(words):
        say(f"Kept: nobody can say how it went on {day}")
        say(left_open.GO_ON + ("the number is kept; from now on note whether it went well, and what happened" if left_open.is_a_number(closed_answers.words_of(words)) else NOT_KNOWN))
        return 0
    from esoi.structure.intent_registry import registry
    loaded = registry.load(config)
    titles = {i["implementation_id"].split(":", 1)[-1]: i.get("name") or i["implementation_id"] for i in loaded.implementations if i.get("solution_id") == owner}
    metric = noted_standing.words_of((noted_standing.metrics_of(loaded, owner) or [{}])[0])
    for line in left_open.kept_lines(left_open.act(left_open.Waiting(owner, way, day, words), titles, metric), words):
        say(line)
    return 0


NOT_KNOWN = "do it once more when you can, and look for one thing you would notice"


def keep_meaning(config: Any, solution_id: str, question: str, means: str, apply: bool, say: Callable[[str], None], fail: Callable[[str], None]) -> int:
    """``esoi answer SOLUTION "QUESTION" --meaning "WHAT IT MEANS" [--apply]``: what a person, or an AI that can read, says an answer means, kept in front of the words that were given."""
    key, given, _ = noted_by_hand.question_of(question.strip().rstrip(":") + ": x")
    lead = lead_for(config, solution_id, key, given) if key else ""
    held = [said for words, said, _ in noted_by_hand.said_about(config, solution_id, key) if words == lead or key in noted_by_hand.ASKED] if lead else []
    if key == "went" and held and closed_answers.unknown(means):
        if apply:
            return keep_how_it_went(config, solution_id, f"{lead}: {closed_answers.with_meaning(means, closed_answers.words_of(held[-1]))}", say)
        say(f"Would keep: nobody can say how it went ({lead[:1].lower()}{lead[1:]})")
        return 0
    unread = [one for one in held if one and not closed_answers.read(key, one).meaning]
    if not held:
        fail(failure(f"No answer to this question is kept for {solution_id}, so there is nothing to give a meaning. To answer it:\n  {asked_before_a_number.answer_command(solution_id, key if key in noted_by_hand.ASKED else '')}"))
        return 2
    said = closed_answers.with_meaning(" ".join(means.split()), closed_answers.words_of((unread or held)[-1]))
    if not closed_answers.read(key, said).meaning:
        fail(failure(f"“{means}” can't be read either. One of these can:\n" + "\n".join(numbered(asked_before_a_number.choices(solution_id, key, said, given.rpartition(' with ')[2] if ' with ' in given else "")))))
        return 2
    if apply and key == "never":      # several things can be kept that must not happen: the others stay
        ident = keep(config, solution_id, f"{lead}: {said}", add_to=True)[0]
        knowledge.supersede(config, {row["knowledge_id"]: ident for row in knowledge.rows(config) if solution_id in knowledge.ids(row.get("solution_ids", "")) and (row.get("status") or "active") == "active"
                                     and row["knowledge_id"] != ident and noted_by_hand.question_of(row.get("claim") or "")[2] == (unread or held)[-1] and noted_by_hand.question_of(row["claim"])[0] == key})
    elif apply:
        keep(config, solution_id, f"{lead}: {said}")
    say(f"{'Kept' if apply else 'Would keep'}: {sentence(said)} ({lead[:1].lower()}{lead[1:]})")
    for line in said_back(solution_id, f"{lead}: {said}"):
        say(line)
    say("Next: `esoi next`" if apply else "Nothing is kept yet: add --apply")
    return 0
