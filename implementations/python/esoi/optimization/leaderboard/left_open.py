"""What somebody said and what is still open about it, kept at that moment and read back by ``esoi next``.

* How something went, in words that ESOI can't take as a result ("it was ok, 10 min late", a number such as 1.200 that can be two): kept as ``How it went with WAY on DAY: WORDS`` and asked about first,
  with each thing it can mean and its command, until a result holds these words. Whoever says "don't know" isn't asked about it again; the words stay.
* A question somebody can't answer now: kept as ``Left open: WHAT``. It isn't asked again by itself, and what to do without it is said (``WITHOUT``).
* What nobody has confirmed or decided yet, so that every copy of the project shows it: a draft (``RIGHT``), something that could be done (``DO``), what was chosen and has no solution yet (``HOW``), and that they don't decide now (``WHICH``)."""
from __future__ import annotations

import datetime
import re
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import closed_answers, noted_by_hand
from esoi.optimization.leaderboard.asked_before_a_number import in_a_line
from esoi.terminal_text import quoted, word

LEFT = "Left open"
ONE_OF_THEM = "one of the ways"      # stands for the way until somebody says which it was
AS_APPLIED = "as-applied"      # the way a result is noted under where a library's solution was used
BESIDE = {"crossed a line": "--crossed", "happened": "--happened", "where": "--where", "said by": "--by", "of the metric": "--metric", "separate answers": "--each-separate"}      # what stood beside words in the command that kept them, and goes back into the one that notes them
GO_ON = "Without it: "      # how a line begins that says how to go on
WITHOUT = {"problem": "begin with what you could do about it", "ideal": "begin with what you could do about it", "solution": "ask somebody who had the same what they did, and add that",
           "metric": "note after each try whether it went well, and what happened", "vision": "your own first words stand for it until you say more", "another way": "begin with the one you have"}


@dataclass(frozen=True)
class Waiting:
    """Words about how it went that aren't a result yet."""
    owner: str
    way: str
    day: str
    words: str


def lead(way: str, day: str) -> str:
    return f"How it went with {way} on {day}"


def keep(config: Any, owner: str, claim: str) -> None:
    from esoi.optimization.keep_metric_record import understood
    understood.keep(config, owner, claim, add_to=True)


def keep_words(config: Any, owner: str, way: str, day: str, words: str, by: str = "") -> None:
    """Keep what was said of a try, in place of what was said of it before and is in these words too."""
    from esoi.understanding.solution_consideration import knowledge
    words = " ".join(words.split())
    before = [row for row in knowledge.rows(config) if owner in knowledge.ids(row.get("solution_ids", "")) and (row.get("status") or "active") == "active"
              and (found := said_of(row.get("claim") or "")) and found[0] in (way, ONE_OF_THEM) and found[1] == day and found[0::2] != (way, words) and found[2] in words]
    from esoi.optimization.keep_metric_record import understood
    ident, _ = understood.keep(config, owner, f"{lead(way, day)}: {words}", by, add_to=True)
    knowledge.supersede(config, {row["knowledge_id"]: ident for row in before})


def said_of(claim: str) -> Optional[Tuple[str, str, str]]:
    """``(way, day, words)`` of a claim that says how it went."""
    key, about, words = noted_by_hand.question_of(claim)
    found = re.fullmatch(r"how it went with (.+) on (\d{4}-\d\d-\d\d)", about, re.I) if key == "went" else None
    return (found[1], found[2], words) if found else None


def all_of(config: Any, owner: str) -> List[Waiting]:
    return [Waiting(owner, *found) for about, words, _ in noted_by_hand.said_about(config, owner, "went") if (found := said_of(f"{about}: {words}"))]


def nobody_knows(words: str) -> bool:
    return closed_answers.unknown(closed_answers.apart(words)[0])


def without_result(config: Any, owner: str) -> List[Waiting]:
    """All words about how something went that no result holds, in the order they were said, also where nobody can say which result they are."""
    out = []
    for one in all_of(config, owner):
        noted = [t for t in noted_by_hand.tries(config, owner) if one.way in (t.impl, ONE_OF_THEM)] + [t for t in noted_by_hand.tries(config, one.way) if t.impl == AS_APPLIED]
        main = closed_answers.words_of(apart_from_beside(one.words)[0])
        number, more = number_and_more(main)
        if not any(t.date == one.day and (main in t.reason or noted_by_hand.as_said(number) == noted_by_hand.as_said(t.said).rstrip(".") and more in t.reason) for t in noted):
            out.append(one)
    return out


def waiting(config: Any, owner: str, ways: Sequence[str]) -> Optional[Waiting]:
    """The first of these words that still have to be asked about: nobody has left them open."""
    return None if put_off(config, owner, WENT) else next((one for one in without_result(config, owner) if one.way in (*ways, ONE_OF_THEM) and not nobody_knows(one.words)), None)


def in_their_words(config: Any, owner: str) -> Dict[str, List[Waiting]]:
    """``{way: what was said of it that is no result, the latest last}``, as they said it; without those who only said that they don't know."""
    out: Dict[str, List[Waiting]] = {}
    for one in without_result(config, owner):
        words = closed_answers.words_of(one.words)
        if one.way != ONE_OF_THEM and not closed_answers.unknown(words):
            out.setdefault(one.way, []).append(Waiting(owner, one.way, one.day, words))
    return {way: sorted(said, key=lambda one: one.day) for way, said in out.items()}


def day_of(config: Any, owner: str, way: str, words: str) -> str:
    """The day that words kept before were about, for a result noted later with the same words; blank for none."""
    text = " ".join((words or "").split()).rstrip(".")
    return next((one.day for one in all_of(config, owner) if one.way in (way, ONE_OF_THEM) and one.words == text), "") if text else ""


def left_today(config: Any, owner: str, ways: Sequence[str]) -> bool:
    """Whether somebody said today that they don't know how it went, or left the question for today."""
    return put_off(config, owner, WENT) or any(one.way in (*ways, ONE_OF_THEM) and one.day == datetime.date.today().isoformat() and nobody_knows(one.words) for one in all_of(config, owner))


def direction_open(config: Any, owner: str) -> bool:
    """Whether somebody said that they don't know if more or less of the metric is better: a number was left open."""
    return any(nobody_knows(one.words) and is_a_number(closed_answers.words_of(one.words)) for one in all_of(config, owner))


def next_result(config: Any, loaded: Any, owner: str, ways: Sequence[str], found: Any = None) -> Dict[str, Any]:
    """What somebody is asked for when they say how it went: as what it is taken (``takes``), what it counts (``counts``), the metric whose better way isn't known yet (``undirected``), and whether they said today that they don't know."""
    from esoi.optimization.leaderboard import noted_standing
    found = found or noted_standing.comparison(config, owner, loaded)
    return {"takes": noted_standing.takes_now(config, loaded, owner, found), "counts": closed_answers.without_better(noted_by_hand.words_of((noted_standing.metrics_of(loaded, owner) or [{}])[0])),
            "undirected": "" if direction_open(config, owner) else noted_standing.undirected(config, owner, loaded, found), "left_today": left_today(config, owner, ways)}


def with_beside(words: str, beside: Mapping[str, str]) -> str:
    return "; ".join([words, *(f"{what}: {' '.join(text.split())}" for what, text in beside.items() if text.strip())])


def apart_from_beside(words: str) -> Tuple[str, str]:
    """``(the words, the flags they were given with)`` of what ``with_beside`` put together."""
    main, *more = re.split(rf"; (?=(?:{'|'.join(BESIDE)}): )", words)
    return main, "".join(f" {BESIDE[what]}" + (f" {quoted(text)}" if text != "yes" else "") for what, _, text in (one.partition(": ") for one in more))


def number_and_more(words: str) -> Tuple[str, str]:
    """``3; two came late`` as it was kept from a number and what was said beside it: the two apart. Everything else is one."""
    number, _, more = words.partition("; ")
    try:
        noted_by_hand.read_result(number)
    except noted_by_hand.Unclear:
        return number, more
    except ValueError:
        return words, ""
    return number, more


def is_a_number(words: str) -> bool:
    try:
        return noted_by_hand.read_result(words).kind != "" and not noted_by_hand.says_how_it_went(words)
    except ValueError:
        return False


def choices_of(one: Waiting, ways: Mapping[str, str], metric: str = "", line: str = "", takes: str = "") -> List[Dict[str, str]]:
    """What the words can mean, each with the command that notes it, and only what is taken as a result here (``takes``: a number, a share, or blank where nothing says it yet). ``line`` is how a line that applies a solution names itself in ``esoi answer INTENT --went LINE=RESULT``; else the way's own solution notes it."""
    nobody = {"label": "Don't know", "command": f"esoi answer {one.owner} {quoted(lead(one.way, one.day))} --meaning \"don't know\" --apply"}
    if one.way == ONE_OF_THEM:
        return [*({"label": name, "command": f"esoi attest {one.owner} {way} --on {one.day} --result {quoted(one.words)}"} for way, name in ways.items()), nobody]

    def noted(result: str, more: str = "") -> str:
        if line and not (more or ":" in line and noted_by_hand.NUMBER == takes):      # `esoi attest` takes a number with what is better, and `esoi next` counts it as a try of this line too
            return f"esoi answer {line.partition(' ')[0]} --went {line.partition(' ')[2]}={word(result)} --said {quoted(one.words)} --apply"
        reason = beside if result == number else main
        return f"esoi attest {one.owner} {one.way} --result {word(result)} --on {one.day}" + (f" --reason {quoted(reason)}" if reason else "") + flags + more
    out = []
    main, flags = apart_from_beside(one.words)
    number, beside = number_and_more(main)
    try:
        kind = noted_by_hand.read_result(number).kind
        if takes in ("", kind) and (not line or ":" in line):
            out = [{"label": "More of it is better", "command": noted(number, " --higher-is-better")}, {"label": "Less of it is better", "command": noted(number, " --lower-is-better")}]
    except noted_by_hand.Unclear as unclear:
        out = [{"label": can, "command": noted(can)} for can in unclear.can_be if takes in ("", noted_by_hand.read_result(can).kind)]
    except ValueError:
        pass
    if not out and takes == noted_by_hand.NUMBER:
        out = [{"label": "A number", "command": noted("NUMBER")}]
    out = out or [{"label": label, "command": noted(result)} for result, label in closed_answers.WENT] + ([] if line or takes else [{"label": closed_answers.COUNTED, "command": noted("NUMBER")}])
    return [*out, nobody]


def act(one: Waiting, ways: Mapping[str, str], metric: str = "", line: str = "", takes: str = "") -> Dict[str, Any]:
    """The act that asks what the words mean, before anything else is asked."""
    found = choices_of(one, ways, metric, line, takes)
    name, today = ways.get(one.way, ""), one.day == datetime.date.today().isoformat()
    question = f"You said{'' if today else f' on {one.day}'}{f' of “{name}”' if name else ''}: “{one.words}”. " + ("Which one was it?" if one.way == ONE_OF_THEM else f"Is more or less of it better{f' (“{metric}”)' if metric else ''}?" if "--higher-is-better" in found[0]["command"] else NUMBER_ASKED if found[-2]["label"] == "A number" else "Which of these is it?")
    return {"kind": "add-alternative", "solution": one.owner, "asks": "How it went", "question": question, "command": found[0]["command"], "after": "", "choices": found, "holder": {"type": "", "name": ""},
            "text": in_a_line(question, found[0]["command"], found)}


def kept_lines(found: Mapping[str, Any], words: str) -> List[str]:
    """What the command says that kept the words: that they are kept, and what they can mean."""
    return [f"Kept as what happened: “{words}”. No result is noted yet. {found['question'].rpartition('”. ')[2]}", *(line for n, one in enumerate(found["choices"], 1) for line in (f"{n} {one['label']}:", f"  {one['command']}"))]


def leave(config: Any, owner: str, what: str) -> List[str]:
    """Keep that a question can't be answered now, and say how to go on without the answer."""
    keep(config, owner, f"{LEFT}: {what}")
    return [f"Kept: nobody knows this yet ({what})", f"{GO_ON}{WITHOUT.get(what, 'go on with what you know')}"]


RIGHT, DO, HOW, WHICH = "whether “{}” is right", "whether to do “{}”", "how to do “{}”", "which of these to do"
STANDS_OPEN = re.compile(r"whether “(?P<right>.*)” is right|whether to do “(?P<do>.*)”|how to do “(?P<how>.*)”")


def standing_open(config: Any, owner: str) -> Dict[str, List[str]]:
    """``{right, do, how: the texts that are open that way}`` of an intent."""
    out: Dict[str, List[str]] = {"right": [], "do": [], "how": []}
    for _, said, _ in noted_by_hand.said_about(config, owner, "left"):
        if found := STANDS_OPEN.fullmatch(said):
            out[found.lastgroup or ""].append(found[found.lastgroup or ""])
    return out


def set_standing_open(config: Any, owner: str, whats: Sequence[str]) -> None:
    """Exactly these stand open now, of what ``standing_open`` reads: what was confirmed, chosen or cut since is taken away."""
    from esoi.structure.intent_registry import rowedit
    from esoi.structure.intent_registry.who_writes import written_by
    from esoi.understanding.solution_consideration import knowledge
    held = {row["knowledge_id"]: said for row in knowledge.rows(config) if owner in knowledge.ids(row.get("solution_ids", "")) and (said := noted_by_hand.question_of(row.get("claim") or ""))[0] == "left" and STANDS_OPEN.fullmatch(said[2])}
    wanted = [" ".join(what.split()) for what in whats]
    for ident, (_, _, said) in held.items():
        if said not in wanted:
            rowedit.remove_row(knowledge.folder_of(config, owner), knowledge.FILE, "knowledge_id", ident)
    if new := [what for what in dict.fromkeys(wanted) if what not in [said for _, _, said in held.values()]]:
        knowledge.add_all(config, [{"claim": f"{LEFT}: {what}", "kind": "best guess", "source": written_by(), "solution_ids": [owner]} for what in new])


def not_now(config: Any, intent_id: str, until: str = "") -> None:
    """They don't decide now which of their options to do, until a day where they name one: nothing is asked about it before."""
    from esoi.optimization.keep_metric_record import understood
    if not said_not_now(config, intent_id):
        keep(config, intent_id, f"{LEFT}: {WHICH}")
    understood.set_day(config, intent_id, until)


def said_not_now(config: Any, intent_id: str) -> bool:
    return any(said == WHICH for _, said, _ in noted_by_hand.said_about(config, intent_id, "left"))


def take_back(config: Any, owner: str, key: str, said: str) -> bool:
    """What was said under ``key`` doesn't hold any more, so that it is asked or offered again. Whether there was something."""
    from esoi.structure.intent_registry import rowedit
    from esoi.understanding.solution_consideration import knowledge
    held = [row["knowledge_id"] for row in knowledge.rows(config) if owner in knowledge.ids(row.get("solution_ids", "")) and noted_by_hand.question_of(row.get("claim") or "")[0::2] == (key, said)]
    for ident in held:
        rowedit.remove_row(knowledge.folder_of(config, owner), knowledge.FILE, "knowledge_id", ident)
    return bool(held)


def decided_now(config: Any, intent_id: str) -> None:
    """They chose after all, so that it isn't open any more, and neither is the day they named for it."""
    from esoi.optimization.keep_metric_record import understood
    if take_back(config, intent_id, "left", WHICH):
        understood.set_day(config, intent_id, "")


def left(config: Any, owner: str, what: str) -> bool:
    return put_off(config, owner, what) or any(said == what for _, said, _ in noted_by_hand.said_about(config, owner, "left"))


# ---- a question somebody passes over -------------------------------------------------------------------------------------------------------------------------------------------------------

WENT = "how it went"
NUMBER_ASKED = "What was the number?"


def asked_of(act: Mapping[str, Any], subject: str) -> Tuple[str, str]:
    """``(whom a question is about, what it asks)``, as it is kept when somebody passes over it."""
    kind, owner = act.get("kind", ""), act.get("solution") or act.get("intent") or subject
    if kind == "form-metric":
        return owner, "metric"
    if kind in ("specify-first-type", "specify-next-type", "propose-one-liners"):
        return owner, act["parameters"]["specification_type"].removesuffix("s")
    if kind == "specify-field":
        return act.get("spec_id") or owner, "vision" if act.get("spec_kind") == "intent" else act.get("field", "")
    if kind == "add-alternative":
        return owner, WENT if act.get("asks") == "How it went" or act.get("ways") else act.get("asks") or "another way"
    return owner, WENT if kind == "carry-out" else kind


def passed_over(config: Any) -> Any:
    """Where today's are kept: on this computer only, since it is nothing that anybody else has to know."""
    return config.root / ".esoi_cache" / "left_today.json"


def kept_today(config: Any) -> List[List[str]]:
    from esoi.runtime.run_a_solution_flow.run_records import read_json
    return read_json(passed_over(config), {}).get(datetime.date.today().isoformat(), [])


def put_off(config: Any, owner: str, what: str) -> bool:
    """Whether somebody passed over this question today, so that ``esoi next`` goes on with something else."""
    return [owner, what] in kept_today(config)


def pass_over(config: Any, owner: str, what: str) -> None:
    from esoi.runtime.run_a_solution_flow.run_records import write_json
    write_json(passed_over(config), {datetime.date.today().isoformat(): [*kept_today(config), [owner, what]]})


def ask_again(config: Any) -> bool:
    """Forget what was passed over today, once nothing else is left to ask. False when there was nothing."""
    from esoi.runtime.run_a_solution_flow.run_records import write_json
    found = kept_today(config)
    if found:
        write_json(passed_over(config), {})
    return bool(found)
