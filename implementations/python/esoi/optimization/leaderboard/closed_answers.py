"""The one place that reads an answer in somebody's own words. ESOI has no model, so it doesn't guess what a sentence means.

``read`` (and ``pick`` for a numbered list) takes an answer only when all of it fits a small closed form that can't be mistaken: yes, no or don't know, a day, a rhythm such as "twice a week", a number or a share, "it worked". Every other
answer keeps its words and nothing is worked out from them: ``meaning`` is blank, and ``choices`` gives what can be meant, to pick by number at a terminal or by an exact command (``--meaning``), so that a
person, or an AI that can read, says it. What was picked is kept in front of the words (``with_meaning``). A longer list of words is no way to make this read more: an answer that is asked about is no fault,
and one that is read wrongly is."""
from __future__ import annotations

import datetime
import re
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

MONTHS = {name: n for n, name in enumerate(("january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"), 1)}
MONTH = "|".join([*MONTHS, *(name[:3] for name in MONTHS), "sept"])
ANY_DAY = (rf"(?:\d{{4}}-\d\d-\d\d|\d{{1,2}}(?:st|nd|rd|th)?\.? (?:of )?(?:{MONTH})\.?,? \d{{4}}|(?:{MONTH})\.? \d{{1,2}}(?:st|nd|rd|th)?,? \d{{4}}|\d{{1,2}}[./-]\d{{1,2}}[./-]\d{{4}})(?!\d)")
NAMED = ("one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve")
UNITS = {"day": 1, "night": 1, "evening": 1, "morning": 1, "afternoon": 1, "week": 7, "weekend": 7, "month": 30, "year": 365}
WEEKDAYS = "monday|tuesday|wednesday|thursday|friday|saturday|sunday"
NUM, UNIT = rf"(\d+|{'|'.join(NAMED)})", rf"({'|'.join(UNITS)})"
ONCE = r"(?:only |just )?(?:once|one time|1 time)"
AGAIN = r"(?:again and again|more than once)"
LOOK = r"(?:(?:and |then )?(?:(?:i|we) )?look (?:again )?(?:on )?|until )"
YES = {"yes", "y", "yep", "yeah"}
NO = {"no", "n", "nope"}
UNKNOWN = {f"{who}{what}" for who in ("", "i ", "we ") for what in ("don't know", "don't know yet", "do not know", "can't say", "cannot say", "can not say")} | {"unknown", "not known", "not sure", "i'm not sure", "nobody knows", "nobody can say", "no idea", "no clue", "dunno", "idk", "?"}
#: What may stand after a plain yes or no without turning it. Any other remark is asked about.
REMARKS = {("alike", "yes"): {"no difference", "the same", "they were"}, ("separate", "yes"): {"they were", "each was"}, ("harm", "no"): {"nothing happened", "nobody was hurt", "nobody was harmed", "not at all", "it didn't", "it did not"}}
ALONE = {("alike", "yes"): {"the same", "same", "same conditions", "the same conditions"}}      # what says yes or no to one question by itself
NONE = {"nothing", "none", "nothing at all"}
ALL_RIGHT = {"all good", "all", "all right", "right", "ok", "okay", "good"}      # a yes to a list that somebody was shown
SKIPPED = {"", "skip", "skipped"}
WORKED = {"it worked", "worked", "it works", "it went well", "went well", "pass", "passed"}
FAILED = {"it didn't work", "didn't work", "it did not work", "did not work", "it failed", "failed", "fail", "it didn't go well", "it did not go well"}
TURNING = re.compile(r"\b(?:no|not|none|nobody|nothing|never|neither|nor|cannot)\b|n't\b", re.I)      # with one of these the words can say that something did not happen
LESS, MORE = r"lower|less|fewer|smaller|shorter|cheaper", r"higher|more|greater|larger|bigger|longer"
WHOLE = re.compile(rf"({LESS}|{MORE}) ([\w '-]{{1,60}}?) (?:is|are) better", re.I)
ORDINALS = ("first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth")
NUMBERED = rf"(?:i (?:choose|take|pick) )?(?:(?:number|option|nr\.?) ?|#)?\(?(\d+|{'|'.join(NAMED)})\)?"
IN_ORDER = rf"(?:the )?({'|'.join(ORDINALS)}|\d+(?:st|nd|rd|th))(?: one| option)?"
REASONED = r"(?P<because>[\s,;:.-]+(?:because|since|as)\s+(?P<reason>.+))"
REMARK = r"(?:\s*[,;:]\s*|\.\s+|\s+[-–]\s+)(?P<remark>.+)|\s+(?P<short>i guess|i think|i suppose|please|(?:its|it's|it is|thats|that's)\s.+)"
UNSURE = re.compile(r"[\d?]|\b(?:or|but|if|unless|maybe|perhaps|wait|actually|instead|rather|except)\b", re.I)      # with one of these a reason can take the choice back
FILLERS = {"i guess", "i think", "i suppose", "please"}      # said behind a number, and no reason
PICKED = re.compile(r"(.*?) \(in their words: “(.*)”\)", re.DOTALL)


@dataclass(frozen=True)
class Reading:
    """What an answer says. ``meaning`` is blank when it isn't one of the closed forms; ``words`` are theirs, as they were."""
    meaning: str
    words: str
    kind: str = ""                          # of a rhythm: once, every, again
    days: float = 0                         # between two tries
    look: Optional[datetime.date] = None    # the day to look


@dataclass(frozen=True)
class Choice:
    """One thing an answer can mean: how it is said to a person, and the words that ``read`` takes for it."""
    label: str
    meaning: str


def plain(text: str) -> str:
    return " ".join((text or "").replace("’", "'").lower().split()).strip(" .!")


def bare(text: str) -> str:
    """Words without what is often left out or typed twice."""
    return plain(text).replace("'", "")


def one_slip(text: str, form: str) -> bool:
    """Whether ``text`` is ``form`` with one letter wrong, missing, added, or two in the wrong order."""
    if abs(len(text) - len(form)) > 1:
        return False
    at = next((n for n, (a, b) in enumerate(zip(text, form)) if a != b), min(len(text), len(form)))
    return text[at + 1:] == form[at + 1:] or text[at + 1:] == form[at:] or text[at:] == form[at + 1:] or (text[at:at + 2] == form[at:at + 2][::-1] and text[at + 2:] == form[at + 2:])


def unknown(said: str) -> bool:
    """Whether somebody says that they don't know, also with one slip in a longer phrase."""
    text = bare(said)
    return text.strip("? ") == "" and "?" in text or any(text == form or len(form) > 6 and one_slip(text, form) for form in map(bare, UNKNOWN))


def says(said: str, forms: Iterable[str]) -> bool:
    """Whether a word is one of the forms of yes or no, also with a letter typed twice, or for a yes two of them in the wrong order."""
    text = bare(said)
    return text in forms or re.sub(r"(.)\1+", r"\1", text) in forms or ("yes" in forms and text in ("yse", "eys"))


def all_right(said: str) -> bool:
    return says(said, YES) or plain(said) in ALL_RIGHT


def with_meaning(meaning: str, words: str) -> str:
    """An answer with what was picked for it in front, as it is kept."""
    return meaning if plain(meaning) == plain(words) else f"{meaning} (in their words: “{words}”)"


def apart(said: str) -> Tuple[str, str]:
    """``(what the answer is read from, the words somebody gave)``."""
    found = PICKED.fullmatch(" ".join((said or "").split()))
    return (found[1], found[2]) if found else (said, said)


def words_of(said: str) -> str:
    return apart(said)[1]


def days_in(text: str) -> List[datetime.date]:
    """Every day that one written date can be: one, two where day and month can be confused (5.2.2027), none for a day that doesn't exist."""
    said = plain(text)
    if found := re.fullmatch(r"(\d{4})-(\d\d)-(\d\d)", said):
        parts = [(int(found[1]), int(found[2]), int(found[3]))]
    elif found := re.fullmatch(r"(\d{1,2})[./-](\d{1,2})[./-](\d{4})", said):
        a, b, year = int(found[1]), int(found[2]), int(found[3])
        parts = list(dict.fromkeys([(year, b, a), (year, a, b)]))
    else:
        found = re.fullmatch(rf"(?:(\d{{1,2}})(?:st|nd|rd|th)?\.? (?:of )?({MONTH})\.?,? (\d{{4}})|({MONTH})\.? (\d{{1,2}})(?:st|nd|rd|th)?,? (\d{{4}}))", said)
        if not found:
            return []
        month = next(n for name, n in MONTHS.items() if name.startswith((found[2] or found[4])[:3]))
        parts = [(int(found[3] or found[6]), month, int(found[1] or found[5]))]
    out = []
    for year, month, day in parts:
        try:
            out.append(datetime.date(year, month, day))
        except ValueError:
            continue
    return out


def one_day(text: str) -> Optional[datetime.date]:
    """The day a written date says, or None where it says none or could be two."""
    found = days_in(text)
    return found[0] if len(found) == 1 else None


def dates_in(text: str) -> List[datetime.date]:
    """Every day named anywhere in some words, the last one first, since looking comes after the trying: to offer and never to decide by."""
    return list(dict.fromkeys(day for found in reversed(list(re.finditer(rf"(?<!\d){ANY_DAY}", plain(text)))) for day in days_in(found[0])))


def number_of(text: str) -> int:
    return int(text) if text.isdigit() else NAMED.index(text) + 1


def days_between(said: str) -> float:
    """The days between two tries that a rhythm says, or 0 when the words aren't one."""
    if said in ("daily", "weekly", "monthly", "yearly"):
        return {"daily": 1, "weekly": 7, "monthly": 30, "yearly": 365}[said]
    if re.fullmatch(rf"(?:every|each) (?:{WEEKDAYS})", said):
        return 7
    if said in ("every weekday", "each weekday"):
        return 7 / 5
    if found := re.fullmatch(rf"(?:every|each|once an?|once every|once per) {UNIT}", said):
        return UNITS[found[1]]
    if found := re.fullmatch(rf"(?:once )?every (?:(other|second)|{NUM}) {UNIT}(s?)", said):
        times = 2 if found[1] else number_of(found[2])
        return UNITS[found[3]] * times if times and bool(found[4]) == (not found[1] and times > 1) else 0
    if found := re.fullmatch(rf"(?:(twice)|{NUM} times) (?:an?|per|each|every) {UNIT}", said):
        times = 2 if found[1] else number_of(found[2])
        return UNITS[found[3]] / times if times else 0
    return 0


def often(said: str) -> Reading:
    text, words = plain(apart(said)[0]), words_of(said)
    if unknown(text):
        return Reading("unknown", words)
    if day := one_day(re.sub(rf"^(?!until)(?:{LOOK}|on )", "", text)):
        return Reading(f"once, look {day}", words, "once", 0, day)
    found = re.fullmatch(rf"(.+?)(?:[,;.:]? {LOOK}({ANY_DAY}))?", text)
    if found is None:
        return Reading("", words)
    first, day = found[1].strip(" ,;.:"), one_day(found[2]) if found[2] else None
    kind = "once" if re.fullmatch(ONCE, first) else "again" if re.fullmatch(AGAIN, first) else "every" if days_between(first) else ""
    if not kind or (found[2] and day is None):
        return Reading("", words)
    days = days_between(first)
    return Reading((f"every {days:.3g}" if kind == "every" else "again and again" if kind == "again" else "once") + (f", look {day}" if day else ""), words, kind, days, day)


def yes_or_no(key: str, said: str) -> Reading:
    text, words = plain(apart(said)[0]), words_of(said)
    if unknown(text):
        return Reading("unknown", words)
    first, _, more = (part.strip() for part in re.sub(r"\s*[,.:;!]\s*", "|", text, count=1).partition("|"))
    for answer, forms in (("yes", YES), ("no", NO)):
        if text in ALONE.get((key, answer), ()) or says(first, forms) and (not more or more in REMARKS.get((key, answer), ())):
            return Reading(answer, words)
    return Reading("", words)


def never(said: str) -> Reading:
    """What must not happen: the words are the thing itself, unless one of them can say that there is none or that nobody knows, or they begin like a yes or a no."""
    text, words = plain(apart(said)[0]), words_of(said)
    if text in NONE or unknown(text):
        return Reading("none" if text in NONE else "unknown", words)
    if text == "it is this" and text != plain(words):
        return Reading("named", words)
    begins = re.match(r"[\w']+", text)
    return Reading("" if TURNING.search(text) or begins and begins[0] in YES | NO else "named", words)


def may_say_none(said: str) -> bool:
    """Whether words given as something that happened can be read as "nothing did"."""
    text = plain(said)
    return text in YES | UNKNOWN or TURNING.search(text) is not None


def says_only_that(said: str) -> bool:
    """Whether words given as something that happened are only a yes, a no or a "nothing", and name no event."""
    return plain(said) in YES | NO | UNKNOWN | NONE | {"nobody", "no one", "noone"}


def went(said: str, words: str = "") -> Reading:
    """How it went, as the result it is noted as. ``words``: the metric's, for a number with its unit behind it."""
    from esoi.optimization.leaderboard import noted_by_hand
    text = plain(said)
    if unknown(said):
        return Reading("unknown", said)
    for result, forms in (("pass", WORKED), ("fail", FAILED), ("in-between", {"in-between", "in between"})):
        if bare(said) in map(bare, forms):
            return Reading(result, said)
    try:
        return Reading("" if text in noted_by_hand.WORDS else noted_by_hand.as_said(said) if noted_by_hand.read_result(said, words=words) else "", said)
    except ValueError:
        return Reading("", said)


@dataclass(frozen=True)
class Picked:
    """What was picked from a numbered list: the number (``1,3`` for several), ``unknown`` for somebody who doesn't know, or blank for words that aren't plainly one of these; and the words that came with it."""
    meaning: str = ""
    why: str = ""

    @property
    def numbers(self) -> List[int]:
        return [int(n) for n in self.meaning.split(",") if n.isdigit()]


def pick(said: str, options: Sequence[str], remarks: bool = True) -> Picked:
    """What somebody means who is shown a numbered list: its number in any plain form or its own words, with a reason behind it. Anything that could take that back, or be something of their own ("2 glasses of water"),
    is asked about. Without ``remarks`` the words of an option are taken only when nothing follows them."""
    text = " ".join((said or "").replace("’", "'").split()).strip(" !")
    if unknown(text):
        return Picked("unknown")
    if several := re.fullmatch(r"(?:both )?\d+(?:\s*(?:,|and|&|\+)\s*\d+)+", text, re.I):
        found = [int(n) for n in re.findall(r"\d+", several[0])]
        return Picked(",".join(map(str, dict.fromkeys(found)))) if all(0 < n <= len(options) for n in found) else Picked()
    own = [n for n, one in enumerate(options, 1) if re.sub(r"^the ", "", plain(text)) == re.sub(r"^the ", "", plain(one))]
    if own:
        return Picked(str(own[0]) if len(own) == 1 else "")
    for head, number in [(NUMBERED, 0), (IN_ORDER, 0), *((rf"(?:the )?({re.escape(plain(one))})", n) for n, one in enumerate(options, 1) if plain(one))]:
        found = re.fullmatch(rf"{head}\.?(?:{REASONED}|{REMARK})?", text, re.I)
        if not found:
            continue
        number = number or number_said(found[1])
        why = (found["reason"] or found["remark"] or found["short"] or "").strip()
        why = "" if plain(why) in FILLERS else why
        turned = re.search(r"[,;.]\s*(?:no|not)\b", why, re.I) if found["because"] else TURNING.search(why)
        if not 0 < number <= len(options) or UNSURE.search(why) or turned or (why and not remarks and not re.match(r"[\d#(]|number|option|nr|the \w+$|i |" + "|".join((*NAMED, *ORDINALS)), text, re.I)):
            return Picked()
        return Picked(str(number), why)
    return Picked()


def behind(said: str, number: int) -> str:
    """The words behind a number that somebody typed before they picked that number: "but only if it's cheap". "Or 3" is no reason."""
    found = re.fullmatch(rf"{NUMBERED}[\s,.:;-]*(.*)", " ".join(said.split()), re.I | re.S)
    return found[2] if found and number_said(found[1]) == number and not re.match(r"(?:or|and)\b|[/&+]", found[2], re.I) else ""


def number_said(text: str) -> int:
    text = text.lower()
    return ORDINALS.index(text) + 1 if text in ORDINALS else number_of(re.sub(r"(?:st|nd|rd|th)$", "", text) if text[0].isdigit() else text)


WENT = (("pass", "It went well"), ("fail", "It didn't go well"), ("in-between", "In between"))
COUNTED = "I counted something"


def how_it_went(said: str, counted: bool = True, more: Sequence[str] = ()) -> Picked:
    """How it went, from the numbered answers (``WENT``, and with ``counted`` that something was counted), from a plain word or from a result such as 8/10: ``pass``, ``fail``, ``in-between``, ``counted``, the result, or ``unknown``. ``more``: what else stands in the list, which is its own answer."""
    labels = [label for _, label in WENT] + [COUNTED] * counted + list(more)
    found = pick(said, labels, remarks=False)
    if len(found.numbers) == 1:
        return Picked([*(result for result, _ in WENT), *["counted"] * counted, *more][found.numbers[0] - 1], found.why)
    result = "" if found.numbers else went(said).meaning
    return Picked(result if counted or result in ("pass", "fail", "in-between", "unknown") else "")


def without_better(said: str) -> str:
    """The words of a metric without what they say of better at their end."""
    if whole := WHOLE.fullmatch(said.strip(" .")):
        return whole[2]
    return re.split(r"[,;:(](?=[^,;:(]*$)|\.\s(?=[^.]*$)", said.strip())[0].strip() if better(said).meaning else said.strip().rstrip(".")


def better(said: str) -> Reading:
    """Which way of a metric is better, from the last clause of its words and only when all of it says so: "fewer is better", or "Fewer calls a week is better" as the whole of them."""
    if (whole := WHOLE.fullmatch(plain(said))) and not TURNING.search(whole[2]) and not re.search(rf"\b(?:{LESS}|{MORE}|or|than|until|up to)\b", whole[2], re.I):
        return Reading("lower" if re.fullmatch(LESS, whole[1], re.I) else "higher", said)
    last = re.split(r"[,;:(]|\.\s", plain(said).rstrip(")"))[-1].strip()
    found = re.fullmatch(rf"(?:and )?(?:the )?(?:({LESS})|(?:{MORE})) (?:is|are|counts as) better", last)
    return Reading("lower" if found and found[1] else "higher" if found else "", said)


READERS = {"often": often, "never": never, "went": went, "better": better}


def read(key: str, said: str) -> Reading:
    """What an answer to one question says, or its words with no meaning."""
    if key != "went" and key != "better" and plain(apart(said)[0]) in SKIPPED:
        return Reading("skipped", words_of(said))
    return READERS[key](said) if key in READERS else yes_or_no(key, said)


YES_OR_NO: Dict[str, Tuple[str, str, str]] = {
    "alike": ("Yes, the conditions were the same", "No, something differed", "Nobody can say"), "separate": ("Yes, each was an event of its own", "No, it is one event", "Nobody can say"),
    "harm": ("Yes, it happened", "No, it didn't happen", "Nobody can say")}


def choices(key: str, said: str) -> List[Choice]:
    """What an answer that wasn't read can mean, each unmistakable. The days in it are offered as days to look."""
    if key == "often":
        dated = [Choice(f"{'One time' if once else 'Again and again'}, and I look on {in_words(day)}", f"{'once' if once else 'again and again'}, look on {day}") for day in dates_in(said)[:3] for once in (False, True)]
        paces = [] if dated else [Choice("Every day", "every day"), Choice("Every week", "every week"), Choice("Every month", "every month")]
        return [*dated, *paces, Choice("Again and again, with no fixed rhythm", "again and again"), Choice("Only one time", "once")]
    if key == "never":
        return [Choice("It is this, as I said it", "it is this"), Choice("There is nothing that must not happen", "nothing"), Choice("I can't say yet, leave it out", "skip")]
    if key == "went":
        return [Choice(label, result) for result, label in WENT]
    return [Choice(label, meaning) for label, meaning in zip(YES_OR_NO[key], ("yes", "no", "don't know"))]


OR_ELSE = {"often": "Or say how often in other words: every 3 days, twice a week, or a date such as 5 February 2027"}      # what can be typed in place of a number


def in_words(day: datetime.date) -> str:
    return f"{day.day} {day:%B %Y}"
