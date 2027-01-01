"""An answer about a solution: kept as it was said, and what is made of it said back, with how to say it otherwise.

What is compared, reminded of or ruled out rests on exact answers only (``closed_answers``): one of a list, a day, yes or no. Whoever gave one sees what is made of it (``said_back``). Any other words are
kept as they are, nothing is worked out from them, and the list is shown, each line with its command. ``esoi answer SOLUTION "ANSWER" --apply`` answers the question that is open, or the one the words begin with ("how often: every week"),
and an answer given again takes the place of the earlier one, unless it is a sentence where one of a list stands already."""
from __future__ import annotations

import datetime
from typing import Any, Callable, List, Mapping, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import asked_before_a_number, closed_answers, left_open, noted_by_hand, noted_standing
from esoi.structure.intent_registry.who_writes import written_by
from esoi.terminal_text import failure, sentence
from esoi.understanding.solution_consideration import knowledge

UNDERSTOOD = "Understood: "
TAKE_BACK = "To take this note back:"


MEANINGS = {("never", "none"): "nothing is named that must not happen", ("never", "unknown"): "nobody can name it yet, so stop when something goes wrong for anyone, and note it", ("never", "named"): "a way that causes this is stopped until somebody decides, whatever its number",
            ("alike", "yes"): "both were tried under the same conditions", ("alike", "no"): "the conditions were not the same, so the numbers alone can't decide",
            ("alike", "unknown"): "nobody can say whether the conditions were the same, so the numbers alone can't decide", ("harm", "yes"): "it happened, and `esoi next` asks with which result",
            ("harm", "sometime"): "it happened, on a day nobody can name, so no result is blamed for it and a person has to decide", ("harm", "no"): "nothing of the kind happened", ("harm", "unknown"): "nobody can say whether it happened, so the numbers alone can't decide", ("separate", "yes"): "each was an event of its own",
            ("separate", "no"): "it is one event, noted several times", ("separate", "unknown"): "nobody can say, so it counts as one event"}


def pace_in_words(said: str) -> str:
    """What is made of how often something can be tried, by the list; blank for other words."""
    pace = closed_answers.pace(said)
    return "" if not pace else "it is done one time" if pace == closed_answers.ONCE else f"it can be tried {pace}"


def meaning(key: str, said: str) -> str:
    """What was worked out from an answer to the question ``key``; blank where nothing was."""
    if key in ("often", "look"):
        return pace_in_words(said) if closed_answers.pace(said) else day_said_back(closed_answers.one_day(said))
    return MEANINGS.get((key, closed_answers.read(key, said).meaning), "")


def said_back(solution_id: str, claim: str) -> List[str]:
    """What is made of an answer and the command that says it otherwise; or, for words where one of a list is needed, the list. Empty when nothing is made of such an answer."""
    key, lead, said = noted_by_hand.question_of(claim)
    if key in ("", "who", "left", "done") or closed_answers.read(key, said).meaning in ("skipped", "unknown") and key != "never":
        return []
    way = lead.rpartition(" of ")[2].removesuffix(" was a separate event") if key in ("harm", "separate") else ""
    if found := meaning(key, said):
        return [f"{UNDERSTOOD}{found}. If not, say it otherwise:", f"  esoi answer {solution_id} --look YYYY-MM-DD --apply" if closed_answers.one_day(said) else "  " + asked_before_a_number.answer_command(solution_id, key, way)]
    if key == "look":
        return ["Your words are kept, and no day is set: give it as YYYY-MM-DD:", f"  esoi answer {solution_id} --look YYYY-MM-DD --apply"]
    return ["Your words are kept, and nothing is worked out from them. Which is it?", *numbered(asked_before_a_number.choices(solution_id, key, way)),
            *(["For a day on which you look:", f"  esoi answer {solution_id} --look YYYY-MM-DD --apply"] if key == "often" else [])]


def numbered(choices: Sequence[Mapping[str, str]]) -> List[str]:
    """Each thing to choose from with its number, and its command on a line of its own."""
    return [line for n, one in enumerate(choices, 1) for line in (f"{n} {one['label']}:", f"  {one['command']}")]


def day_said_back(day: Optional[datetime.date]) -> str:
    """What a day to look does and doesn't do; blank for none."""
    if day is None:
        return ""
    if day <= datetime.date.today():
        return f"{closed_answers.in_words(day)} has come already"
    return f"when you type `esoi next` on {closed_answers.in_words(day)} or later, it begins with this. Nothing reaches you by itself, so set an alarm on your phone"


def set_day(config: Any, solution_id: str, day: str, by: str = "") -> None:
    """The one day that is open for a solution, in place of an earlier one; with no ``day`` the earlier one is closed."""
    if day:
        keep(config, solution_id, f"{noted_by_hand.ASKED['look']}: {day}", by)
        return
    if noted_by_hand.day_to_look(config, solution_id):
        keep(config, solution_id, f"{noted_by_hand.ASKED['look']}: skip", by)


def metric_said_back(solution_id: str, words: str, intent_id: str = "INTENT", metric_id: str = "") -> List[str]:
    """Which way of a metric is better, and that one sign ranks the ways, with what to do where the words hold two."""
    direction = closed_answers.better(words)
    other = {"lower": "higher", "higher": "lower"}.get(direction, "")
    return [*([f"{UNDERSTOOD}{'less' if direction == 'lower' else 'more'} of it is better. If not, say it otherwise:", f"  esoi new metric {solution_id} --{other}-is-better --apply"] if direction else []),
            "One sign ranks the ways, by the one result noted each time. If these words hold two, say which one decides:", f'  esoi specs set {metric_id or "metric-" + solution_id} purpose "THE ONE THAT DECIDES"',
            "And keep the other as what must not happen, or as a metric of its own:", f'  esoi answer {solution_id} "must not happen: THE OTHER" --apply', f'  esoi specs add {intent_id} metric "THE OTHER" --solution {solution_id} --apply']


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


def keep(config: Any, solution_id: str, claim: str, by: str = "", add_to: bool = False) -> Tuple[str, List[str]]:
    """Keep an answer, and mark the earlier ones to the same question as replaced by it: ``(its id, the answers it replaced)``. With ``add_to`` they stay beside it, and so does
    one of the list where the new answer is a sentence. ``by`` is who gives it, a name or ``ai``: the source says who wrote it down."""
    key, lead, said = noted_by_hand.question_of(claim)
    if key == "often" and closed_answers.one_day(said):      # a day answers when they look, and leaves how often it can be tried as it is
        key, lead, claim = "look", noted_by_hand.ASKED["look"], f"{noted_by_hand.ASKED['look']}: {said.strip()}"
    add_to = add_to or key == "done" or key == "often" and not closed_answers.read(key, said).meaning and bool(closed_answers.pace(noted_by_hand.answers(config, solution_id).get("often", "")))
    before = [] if add_to else [row for row in knowledge.rows(config) if solution_id in knowledge.ids(row.get("solution_ids", "")) and (row.get("status") or "active") == "active" and row.get("claim") != knowledge.one_line(claim)
                                and noted_by_hand.question_of(row.get("claim") or "")[0] == key and (key in (*noted_by_hand.ASKED, "alike") or noted_by_hand.question_of(row["claim"])[1] == lead)]
    ident, _ = knowledge.add(config, {"claim": claim, "kind": "best guess", "source": written_by(by), "solution_ids": [solution_id]})
    knowledge.supersede(config, {row["knowledge_id"]: ident for row in before})
    if closed_answers.read(key, said).meaning != "skipped" if key else True:      # what was left out is no answer to show on a page
        knowledge.link(config, solution_id, ident)
    knowledge.unlink(config, solution_id, [row["knowledge_id"] for row in before])
    return ident, [noted_by_hand.question_of(row["claim"])[2] for row in before]


def run_cli(config: Any, solution_id: str, text: str, apply: bool, say: Callable[[str], None] = print, fail: Optional[Callable[[str], None]] = None, means: str = "", look: str = "", by: str = "") -> int:
    """``esoi answer SOLUTION "ANSWER" [--apply]``: 0 when it is kept or shown, 2 when no question is open for it. With ``means`` the words name a question, and the answer it has is kept with this meaning.
    ``look`` is the day to look, as YYYY-MM-DD, with an answer or by itself."""
    fail = fail or say
    if look:
        if closed_answers.one_day(look) is None:
            fail(failure(f"Nothing was kept: --look takes a day as YYYY-MM-DD, such as 2027-01-31, not {look!r}"))
            return 2
        if (code := run_cli(config, solution_id, text, apply, say, fail, means, by=by) if text.strip() else 0):
            return code
        text, means = f"{noted_by_hand.ASKED['look']}: {look}", ""
    if means:
        return keep_meaning(config, solution_id, text, means, apply, say, fail, by)
    key, given, said = noted_by_hand.question_of(text)
    question, lead = open_question(config, solution_id)
    if not text.strip():
        say(f"{question}\n  {asked_before_a_number.answer_command(solution_id)}" if question else f"No question is open for {solution_id}. What comes next:\n  esoi next {solution_id}")
        return 0
    if key and not said:
        fail(failure("Nothing was kept: the answer is missing after the question"))
        return 2
    lead, said = (lead_for(config, solution_id, key, given), said) if key else (lead, " ".join(text.split()))
    if key == "done" and said not in (there := can_be_done(config, solution_id)):
        fail(failure(f"Nothing was kept: {said!r} is nothing that is done here. It takes one of: {', '.join(there) or 'nothing yet'}"))
        return 2
    if key == "went" and apply:
        return keep_how_it_went(config, solution_id, f"{lead}: {said}", say, by)
    if not lead:
        fail(failure(f"No question like this is open for {solution_id}, so nothing was kept. What comes next:\n  esoi next {solution_id}"))
        return 2
    claim = f"{lead}: {said}"
    replaced = keep(config, solution_id, claim, by)[1] if apply else []
    say(f"{'Kept' if apply else 'Would keep'}: {sentence(said)} ({lead[:1].lower()}{lead[1:]})" + (f", in place of “{'; '.join(replaced)}”" if replaced else ""))
    for line in said_back(solution_id, claim):
        say(line)
    say("Next: `esoi next`" if apply else "Nothing is kept yet: add --apply")
    return 0


def can_be_done(config: Any, owner: str) -> List[str]:
    """What can be done for good: the ways of a solution, or what an intent applies."""
    from esoi.structure.intent_registry import registry
    loaded = registry.load(config)
    return [i["implementation_id"].split(":", 1)[-1] for i in loaded.implementations if i.get("solution_id") == owner] + [str(r.get("applied_id")) for r in loaded.applied if r.get("intent_id") == owner]


def keep_how_it_went(config: Any, owner: str, claim: str, say: Callable[[str], None], by: str = "") -> int:
    """Words about how it went, kept, with what they can mean, or, where nobody knows, how to go on."""
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.admit import alternative_key
    way, day, words = left_open.said_of(claim)
    loaded = registry.load(config)
    way = alternative_key(loaded, owner, way) or way      # also where it was named by its words
    left_open.keep_words(config, owner, way, day, words, by)
    if left_open.nobody_knows(words):
        say(f"Kept: nobody can say how it went on {day}")
        say(left_open.GO_ON + ("the number is kept; from now on note whether it went well, and what happened" if left_open.is_a_number(closed_answers.words_of(words)) else NOT_KNOWN))
        return 0
    titles = {i["implementation_id"].split(":", 1)[-1]: i.get("name") or i["implementation_id"] for i in loaded.implementations if i.get("solution_id") == owner}
    metric = noted_standing.words_of((noted_standing.metrics_of(loaded, owner) or [{}])[0])
    for line in left_open.kept_lines(left_open.act(left_open.Waiting(owner, way, day, words), titles, metric, takes=noted_standing.takes_now(config, loaded, owner)), words):
        say(line)
    return 0


NOT_KNOWN = "do it once more when you can, and look for one thing you would notice"


def keep_meaning(config: Any, solution_id: str, question: str, means: str, apply: bool, say: Callable[[str], None], fail: Callable[[str], None], by: str = "") -> int:
    """``esoi answer SOLUTION "QUESTION" --meaning "WHAT IT MEANS" [--apply]``: what a person, or an AI that can read, says an answer means, kept in front of the words that were given."""
    key, given, _ = noted_by_hand.question_of(question.strip().rstrip(":") + ": x")
    lead = lead_for(config, solution_id, key, given) if key else ""
    held = [said for words, said, _ in noted_by_hand.said_about(config, solution_id, key) if words == lead or key in noted_by_hand.ASKED] if lead else []
    if key == "went" and held and closed_answers.unknown(means):
        if apply:
            return keep_how_it_went(config, solution_id, f"{lead}: {closed_answers.with_meaning(means, closed_answers.words_of(held[-1]))}", say, by)
        say(f"Would keep: nobody can say how it went ({lead[:1].lower()}{lead[1:]})")
        return 0
    unread = [one for one in held if one and not closed_answers.read(key, one).meaning]
    if not held:
        fail(failure(f"No answer to this question is kept for {solution_id}, so there is nothing to give a meaning. To answer it:\n  {asked_before_a_number.answer_command(solution_id, key if key in noted_by_hand.ASKED else '')}"))
        return 2
    said = closed_answers.with_meaning(" ".join(means.split()), closed_answers.words_of((unread or held)[-1]))
    if not closed_answers.read(key, said).meaning:
        fail(failure(f"“{means}” is not on the list. One of these is it:\n" + "\n".join(numbered(asked_before_a_number.choices(solution_id, key, given.rpartition(' with ')[2] if ' with ' in given else "")))))
        return 2
    if apply and key == "never":      # several things can be kept that must not happen: the others stay
        ident = keep(config, solution_id, f"{lead}: {said}", by, add_to=True)[0]
        knowledge.supersede(config, {row["knowledge_id"]: ident for row in knowledge.rows(config) if solution_id in knowledge.ids(row.get("solution_ids", "")) and (row.get("status") or "active") == "active"
                                     and row["knowledge_id"] != ident and noted_by_hand.question_of(row.get("claim") or "")[2] == (unread or held)[-1] and noted_by_hand.question_of(row["claim"])[0] == key})
    elif apply:
        keep(config, solution_id, f"{lead}: {said}", by)
    say(f"{'Kept' if apply else 'Would keep'}: {sentence(said)} ({lead[:1].lower()}{lead[1:]})")
    for line in said_back(solution_id, f"{lead}: {said}"):
        say(line)
    say("Next: `esoi next`" if apply else "Nothing is kept yet: add --apply")
    return 0
