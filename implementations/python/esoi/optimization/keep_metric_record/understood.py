"""An answer in somebody's own words: kept, and said back as it was understood, with how to say it otherwise.

Some answers have something worked out from them: a day to look, once or often, what must not happen, whether two ways were tried alike. Whoever gave one can only trust it when they see what was made of
it, so every command that keeps such an answer prints ``said_back``. ``esoi answer SOLUTION "ANSWER" --apply`` answers the question that is open, or the one the words begin with ("how often: every week"),
and an answer given again takes the place of the earlier one."""
from __future__ import annotations

from typing import Any, Callable, List, Optional, Tuple

from esoi.optimization.leaderboard import asked_before_a_number, how_often, noted_by_hand, noted_standing
from esoi.terminal_text import failure, sentence
from esoi.understanding.solution_consideration import knowledge, look_again

UNDERSTOOD = "Understood: "
TAKE_BACK = "To take this note back:"
SAID_BY = "person: in their own words"


def meaning(key: str, said: str) -> str:
    """What was worked out from an answer to the question ``key``; blank where it is only kept as it is."""
    if key == "who" or said.strip().lower() in noted_by_hand.SKIPPED:
        return ""
    if key == "often":
        return how_often.understood(said)
    if key == "never":
        return "nothing is named that must not happen" if noted_by_hand.says_nothing(said) else "a way that causes this is stopped until somebody decides, whatever its number"
    if key == "alike":
        return "both were tried under the same conditions" if asked_before_a_number.is_yes(said) else "nobody can say whether the conditions were the same, so the numbers alone can't decide" if asked_before_a_number.UNSURE.search(said) else \
            "the conditions were not the same, so the numbers alone can't decide"
    if key == "harm":
        return "nothing of the kind happened" if asked_before_a_number.is_no(said) else "it isn't ruled out that it happened, so say with which result"
    if key == "separate":
        return "it is one event, noted several times" if asked_before_a_number.one_event(said) else "each was an event of its own"
    return ""


def said_back(solution_id: str, claim: str) -> List[str]:
    """The line that says what was understood of a claim, and the command that says it otherwise; empty when nothing was worked out from it."""
    key, lead, said = noted_by_hand.question_of(claim)
    if key:
        found = meaning(key, said)
        way = lead.rpartition(" of ")[2].removesuffix(" was a separate event") if key in ("harm", "separate") else ""
        return [f"{UNDERSTOOD}{found}. If not, say it otherwise:", "  " + asked_before_a_number.answer_command(solution_id, key, way)] if found else []
    return day_said_back(claim)


def day_said_back(text: str) -> List[str]:
    """What day was found in the words of a decision or of something known, and how to give another."""
    if day := look_again.day_to_look(text):
        return [f"{UNDERSTOOD}`esoi next` reminds you on {how_often.in_words(day)}. For another day, write “look again on” and the day"]
    if day := look_again.written_day(text):
        return [f"{UNDERSTOOD}{how_often.in_words(day)} is part of the reason, and no day to look again. To be reminded, write “look again on” and the day"]
    return []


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
    knowledge.link(config, solution_id, ident)
    return ident, [noted_by_hand.question_of(row["claim"])[2] for row in before]


def run_cli(config: Any, solution_id: str, text: str, apply: bool, say: Callable[[str], None] = print, fail: Optional[Callable[[str], None]] = None) -> int:
    """``esoi answer SOLUTION "ANSWER" [--apply]``: 0 when it is kept or shown, 2 when no question is open for it."""
    fail = fail or say
    key, given, said = noted_by_hand.question_of(text)
    question, lead = open_question(config, solution_id)
    if not text.strip():
        say(f"{question}\n  {asked_before_a_number.answer_command(solution_id)}" if question else f"No question is open for {solution_id}. What comes next:\n  esoi next {solution_id}")
        return 0
    lead, said = (lead_for(config, solution_id, key, given), said) if key else (lead, " ".join(text.split()))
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
