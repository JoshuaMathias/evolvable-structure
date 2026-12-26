"""Many answers taken at once from what someone said, on plain data: no file is read or written, no model is called and no word is interpreted.

A person says what is on their mind, in any order and as much as they like. Whoever reads it (an application, an assistant, a program, a person) holds it against everything that is open and gives back
every answer the words state or imply, in one go. ``read`` checks what was given, and ``sort`` says what can be kept, what differs from an earlier answer and has to be asked, and what is wrong.

Where an answer comes from decides what happens to it:

* ``stated``: the person's answer. They would say "yes, that is what I said" without thinking about it, also when it is not word for word. It is used, and not asked again;
* ``implied``: worked out from their words. It is a draft, shown with the words it came from until they say yes, no or something else;
* ``suggested``: a draft with none of their words behind it, and shown as that.

A stated and an implied answer carry the words they came from, and those have to be found in what the person said, so nothing is put in anyone's mouth. How sure the person is goes with a stated answer when
their words show it; a suggestion may quote what prompted it; a draft has none until they have seen it. ``Open`` with no answer means that they said they don't know: the same is not asked again, and options are suggested instead."""
from __future__ import annotations

import dataclasses
import re
from dataclasses import dataclass, replace
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple

STATED, IMPLIED, SUGGESTED = "stated", "implied", "suggested"
ORIGINS = (STATED, IMPLIED, SUGGESTED)
OPEN = "Open"
KEYS = ("about", "field", "for", "answer", "origin", "words", "certainty", "certainty_words", "change", "solution", "new", "values", "operator", "problems", "ideals", "better", "tried", "first_if", "reason", "answer_reason", "reason fills", "answer_reason fills", "fills", "new fills", "values fills", "operator fills", "certainty fills", "problems and ideals fill")      # what ends in fills only says which field it is
REASONS = ("reason", "answer_reason")      # why this solution and no other, and why this answer and no other: only where their words say it
#: The fields that can be named with an answer about something new; what else is named would be lost, so it is refused.
FIELDS = {"intent": ("name", "vision_statement"), "problem": ("description",), "ideal": ("state_description",), "solution": ("application_answer", "answer"), "measure": ("measures_of_success", "purpose"), "way": ("name", "description")}
KINDS = (*FIELDS, "outcome", "knowledge", "dropped")
ONLY_FOR = {**dict.fromkeys(("solution", "new", "values", "operator", "problems", "ideals"), ("solution",)), "better": ("outcome",), "tried": ("dropped",), "first_if": ("dropped",)}
PART_KEYS = ("answer", "origin", "words", "certainty", "certainty_words")


@dataclass(frozen=True)
class Answer:
    """One answer. ``about`` is what it is about (``intent``, ``problem``, ``ideal``, ``solution``, ``measure``, ``way``, ``knowledge``, ``outcome``, or the id or line of what is there already), ``field`` the part of it, ``belongs``
    the line it goes with, ``certainty_words`` the words that show how sure they are, and ``change`` says that the person means to change what they said before. ``more`` holds what a solution line brings along."""
    about: str
    field: str = ""
    answer: Any = ""
    origin: str = SUGGESTED
    words: str = ""
    certainty: str = ""
    certainty_words: str = ""
    change: bool = False
    belongs: str = ""
    more: Mapping[str, Any] = dataclasses.field(default_factory=dict)

    @property
    def stated(self) -> bool:
        return self.origin == STATED

    @property
    def text(self) -> str:
        return in_words(self.answer)

    @property
    def unknown(self) -> bool:
        """The person said that they don't know."""
        return self.certainty.strip().lower() in ("open", "0") and not self.text

    @property
    def reasons(self) -> Dict[str, str]:
        """The reasons their words gave, by the column that keeps each."""
        return {k: in_words(self.more[k]) for k in REASONS if self.more.get(k)}

    @property
    def only_why(self) -> bool:
        """The person said why, of something that is there already, and nothing else about it."""
        return bool(self.reasons) and not self.text and not self.certainty

    @property
    def only_sure(self) -> bool:
        """The person said how sure they are of something that is there already, and nothing else about it."""
        return bool(self.certainty) and not self.text and not self.unknown


@dataclass(frozen=True)
class Held:
    """What is held for something so far. ``settled``: the person said it, or saw it and kept it."""
    answer: Any = ""
    settled: bool = False
    words: str = ""


@dataclass
class Sorted:
    keep: List[Answer] = dataclasses.field(default_factory=list)            # to be written
    differs: List[Tuple[Answer, Held]] = dataclasses.field(default_factory=list)      # not written: the person is shown both and asked
    unknown: List[Answer] = dataclasses.field(default_factory=list)         # they said they don't know


def in_words(value: Any) -> str:
    """A value as a person reads it; several options are joined by ``or``."""
    if isinstance(value, (list, tuple)):
        return " or ".join(in_words(v) for v in value)
    return " ".join(value.split()) if isinstance(value, str) else "" if value is None else str(value)


def plain(text: str) -> str:
    return " ".join(re.findall(r"[^\W_]+", (text or "").lower().replace("’", "'").replace("'", "")))


def fold(field: str) -> str:
    return field.strip().lower().replace(" ", "_").removeprefix("application:_")


def said_so(words: str, said: Iterable[str]) -> bool:
    """Whether the words are found in what the person said; parts left out are marked with ``...``."""
    whole = [f" {plain(s)} " for s in said]
    parts = [p for p in (plain(p) for p in re.split(r"\.\.\.|…", words or "")) if p]
    return bool(parts) and all(any(f" {p} " in s or (not p.isascii() and p in s) for s in whole) for p in parts)      # some scripts put no space between words


def checked(one: Answer, where: str, said: Sequence[str]) -> Tuple[Answer, List[str]]:
    """The answer with its origin worked out from whether it has words, and what is wrong with it."""
    from esoi.structure.library_adoption.applied import certainty_number
    out: List[str] = []
    if one.origin and one.origin not in ORIGINS:
        return one, [f"{where}: its origin is one of {', '.join(ORIGINS)}, not {one.origin!r}"]
    one = replace(one, origin=one.origin or (IMPLIED if one.words else SUGGESTED))
    if one.origin != SUGGESTED and not one.words:
        out.append(f"{where}: it is {one.origin}, so give the words of theirs it came from in \"words\", or call it suggested")
    elif one.words and not said_so(one.words, said):
        out.append(f"{where}: \"{one.words}\" is not in what they said; quote their words as they are")
    if one.certainty_words and not said_so(one.certainty_words, said):
        out.append(f"{where}: \"{one.certainty_words}\" is not in what they said; quote their words as they are")
    if one.certainty:
        try:
            certainty_number(one.certainty)
        except ValueError as error:
            out.append(f"{where}: {error}")
        if one.origin != STATED:
            out.append(f"{where}: they have not seen it yet, so leave certainty out until they say how sure they are")
    if one.reasons and not one.words:
        out.append(f"{where}: a reason comes from what they said, so give their words in \"words\", or leave the reason out")
    if not one.text and not one.unknown and not ((one.only_sure or one.only_why) and one.about != "solution"):
        out.append(f"{where}: it has no answer (when they said that they don't know, say \"certainty\": \"{OPEN}\")")
    return one, out


def read(given: Iterable[Mapping[str, Any]], said: Sequence[str]) -> Tuple[List[Answer], List[str]]:
    """``(the answers, what is wrong)``. The values of a solution line may be plain, and then come from where the line comes from, or say for themselves where they come from."""
    out: List[Answer] = []
    problems: List[str] = []
    for item in given:
        if str(item.get("field") or "").strip().lower() == "certainty" and item.get("answer"):      # by the field's own name
            item = {**{k: v for k, v in item.items() if k not in ("field", "answer")}, "certainty": item["answer"]}
        if (named := str(item.get("field") or "").strip().lower().replace(" ", "_")) in REASONS and item.get("answer"):
            item = {**{k: v for k, v in item.items() if k not in ("field", "answer")}, named: item["answer"]}
        where = f'"{in_words(item.get("answer")) or " ".join(str(item.get(k) or "") for k in ("about", "field")).strip()}"'
        if unknown := sorted(set(item) - set(KEYS)):
            problems.append(f"{where}: {', '.join(unknown)} is not known; an answer has {', '.join(KEYS)}")
        about, named = str(item.get("about") or "").strip(), str(item.get("field") or "").strip()
        if misplaced := sorted(k for k, there in ONLY_FOR.items() if item.get(k) and about in KINDS and about not in there):
            problems.append(f"{where}: {', '.join(misplaced)} is not known for \"about\": \"{about}\"")
        if named and about in FIELDS and fold(named) not in FIELDS[about]:
            problems.append(f"{where}: {named!r} is not known here; \"about\": \"{about}\" " + (f"has {', '.join(FIELDS[about])}" if FIELDS[about] else "takes no field"))
        if not about:
            problems.append(f"{where}: say in \"about\" what it answers")
            continue
        one = Answer(str(item["about"]).strip(), str(item.get("field") or "").strip(), item.get("answer") if item.get("answer") is not None else "", str(item.get("origin") or "").strip(), in_words(item.get("words")),
                     in_words(item.get("certainty")), in_words(item.get("certainty_words")), bool(item.get("change")), str(item.get("for") or "").strip(), {k: item[k] for k in ("solution", "new", "problems", "ideals", "better", "tried", "first_if", *REASONS) if item.get(k)})
        one, wrong = checked(one, where, said)
        parts: Dict[str, Answer] = {}
        for name, value in {**(item.get("values") or {}), **({"operator": item["operator"]} if item.get("operator") else {})}.items():
            own = isinstance(value, Mapping) and "answer" in value
            part = Answer(one.about, name, value["answer"] if own else value, str(value.get("origin") or "") if own else one.origin, in_words(value.get("words")) or (one.words if value.get("origin") in (STATED, IMPLIED) else "") if own else one.words, in_words(value.get("certainty")) if own else "", in_words(value.get("certainty_words")) if own else "")
            if own and (unknown := sorted(set(value) - set(PART_KEYS))):
                wrong.append(f"{where}, {name}: {', '.join(unknown)} is not known; it has {', '.join(PART_KEYS)}")
            parts[name], more = checked(part, f"{where}, {name}", said)
            wrong += more
        problems += wrong
        out.append(replace(one, more={**one.more, "parts": parts}))
    return out, problems


def sort(answers: Iterable[Answer], held: Mapping[Tuple[str, str], Held], asked: Iterable[Tuple[str, str]] = ()) -> Sorted:
    """What becomes of each answer to something that is held already. A settled one is replaced only when the person means to change it, or was asked about just this difference (``asked``); else both are
    shown and they are asked. A draft is replaced by any answer."""
    out, asked = Sorted(), set(asked)
    for one in answers:
        key = (one.about, one.field)
        now = held.get(key)
        if one.unknown:
            out.unknown.append(one)
        elif now is None or not now.settled or plain(in_words(now.answer)) == plain(one.text) or (one.stated and (one.change or key in asked)):
            out.keep.append(one)
        else:
            out.differs.append((one, now))
    return out
