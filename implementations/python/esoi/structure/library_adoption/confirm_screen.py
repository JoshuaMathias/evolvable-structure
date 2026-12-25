"""The screen that shows an intent's owner what was understood, for them to confirm: its words, its grouping and its order, and the numbers and letters a reply can use. Nothing else decides them, so another
layout is a change here alone.

What they said comes first and needs no confirming. Then come the answers that were worked out from their words or suggested, counted and numbered, each as a question with its answer and, where it was worked
out, the words it came from. No line stands without a label or a question that says what it is. What they said in two ways comes before everything else."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Mapping, Sequence, Tuple

from esoi.structure.library_adoption import answers_in_project as held
from esoi.structure.library_adoption import exact_fields as fields
from esoi.structure.library_adoption.applied import certainty_number
from esoi.structure.library_adoption.apply_in_project import Project
from esoi.structure.library_adoption.apply_to_intent import Application
from esoi.structure.library_adoption.screen import Piece, table
from esoi.structure.library_adoption.take_answers import STATED, in_words

Key = Tuple[str, str]
WITH_TYPE = re.compile(r" \([^)]*\)")
TOLD, TWO_WAYS, UNKNOWN = "WHAT YOU TOLD ME", "YOU SAID TWO DIFFERENT THINGS, SO WHAT HOLDS NOW?", "YOU DON'T KNOW THIS YET"
CHECK = ("PLEASE CHECK THIS ANSWER", "PLEASE CHECK THESE {n} ANSWERS")
ANSWER_THIS = ("PLEASE ANSWER THIS QUESTION", "PLEASE ANSWER THESE {n} QUESTIONS")
GOAL = "About your goal overall"
#: The question behind each field that isn't a parameter; a parameter is asked in the words of its solution.
QUESTIONS = {"name": "What should we call this?", "vision_statement": "What is it like once this goes well?", "description": "What gets in the way?", "state_description": "What would you notice?",
             "": "What will you do?", held.OPERATOR: "Who does it?", "works when": "How will you tell that it works?", "way": "What is one way to do it?"}
#: The same in a word or two, for what they said themselves and for what is settled.
SHORT = {"name": "Name", "vision_statement": "Once it goes well", "description": "In the way", "state_description": "You would notice", "": "To do", held.OPERATOR: "Who does it", "works when": "It works when", "way": "A way to do it"}
COULD = "What could you do about it?"      # where the line itself is a suggestion
SURENESS = {"Open": "Not known yet", "Guessing": "Just an idea so far", "Between a few": "Between a few", "Leaning": "Leaning", "Decided": "Decided"}      # each level of the scale, as a statement


def sureness(certainty: Any, words: str = "") -> str:
    """How sure they are, with the words that show it: ``Just an idea so far ("maybe")``. Empty where nothing they said shows it."""
    try:
        level = certainty_number(certainty)
    except ValueError:
        return ""
    said = next((text for name, text in SURENESS.items() if level is not None and certainty_number(name) == level), "")
    return f'{said} ("{words}")' if said and words else said


def counted(words: Sequence[str], n: int) -> str:
    return words[0] if n == 1 else words[1].format(n=n)


def question_of(field: str, line: Any = None, drafted: bool = False) -> str:
    """What an answer answers: the solution's own question where it has one parameter, else what its author wrote about the parameter."""
    if field == "" and drafted:
        return COULD
    if (known := QUESTIONS.get("way" if field.startswith("way ") else field)) or line is None:
        return known or fields.capital(field.replace("_", " "))
    if line.question and len(line.choices) == 1:
        return line.question
    asks, name = next((c.description for c in line.choices if c.name == field), "").strip(), field.replace("_", " ")
    return fields.capital(asks) if asks.endswith("?") else fields.said(name, asks) if asks else fields.capital(name)      # what is no question is shown as the label it is


def short_of(field: str) -> str:
    return SHORT.get("way" if field.startswith("way ") else field) or fields.capital(field.replace("_", " "))


def asked_of(line: Application) -> List[Tuple[List[str], str]]:
    """``(the parameters it fills, the question)`` for what a line still needs: its solution's one question, or, once some of it is answered, what is left."""
    begun = any(c.held and not c.where for c in line.choices if c.required)
    if line.question and not begun:
        return [([c.name for c in line.open], line.question)]
    return [([c.name], question_of(c.name, line)) for c in line.open]


def letters(project: Project, intent_id: str, record: Any) -> Dict[str, str]:
    """The letter of each line of what to do. It stays with its line, and no other line is given it."""
    out = dict(record.data.get("letters", {}).get(intent_id, {}))
    n = len(out)
    for ident in (str(a.row["applied_id"]) for a in held.lines_of(project, intent_id)):
        if ident not in out:
            out[ident] = chr(65 + n % 26) * (n // 26 + 1)
            n += 1
    return out


def shown_items(project: Project, intent_id: str, record: Any) -> List[Dict[str, Any]]:
    """What is understood, without what they answered past: that is shown once more, later."""
    items = held.understood(project, intent_id, record)
    passed = {i["id"] for i in items if record.passed_over(i["id"])} if held.ready(project, intent_id, record) else set()
    return [i for i in items if i["seen"] or i["id"] not in passed]


def differing(project: Project, intent_id: str, record: Any, stated: bool) -> List[Dict[str, Any]]:
    from esoi.structure.library_adoption import options
    back = options.held_back(project, intent_id, record)
    return [d for d in held.of_intent(project, intent_id, record.differs) if (d["origin"] == STATED) == stated and d["id"] not in back]


def to_check(project: Project, intent_id: str, record: Any) -> List[Dict[str, Any]]:
    """What waits for their yes, in the order it is shown: about the goal, then line by line. A value the line says already isn't shown, unless nothing else waits."""
    items = shown_items(project, intent_id, record)
    lines = {i["id"]: i["answer"] for i in items if i["kind"] == "solution"}
    changes = [{"id": d["id"], "field": d["field"], "answer": in_words(d["now"]), "words": d["words"], "origin": d["origin"], "before": d["before"], "places": held.places_of(project, intent_id, d["id"], d["field"])}
               for d in differing(project, intent_id, record, False)]
    order = ["", *lines]
    new = [i for i in items if held.waits(i)]
    found = [i for i in new if i["kind"] != "value" or held.adds(i["answer"], lines[i["id"]])] + changes or new
    given = record.data.get("numbers", {}).get(intent_id, {})
    return sorted(found, key=lambda i: (order.index(i["id"]) if i["id"] in lines else 0, given.get(f"{i['id']}|{i['field']}", len(given) + 1), bool(i["field"]) and i["id"] in lines))


def to_answer(project: Project, intent_id: str, record: Any) -> List[Tuple[Application, List[str], str]]:
    """What a line needs before anybody can carry it out, but for what they said they don't know."""
    needed = {(o["about"], o["field"]) for o in held.still_open(project, intent_id, record) if o["needed"] and o.get("line") and not o.get("unknown")}
    passed = {str(a.row["applied_id"]) for a in held.lines_of(project, intent_id)} - {i["id"] for i in shown_items(project, intent_id, record)}
    return [(a, names, question) for a in held.lines_of(project, intent_id) if a.row["applied_id"] not in passed for names, question in asked_of(a) if any((a.row["applied_id"], n) in needed for n in names)]


def numbers(project: Project, intent_id: str, record: Any) -> Dict[Key, int]:
    """The number of everything a reply may be about, so that it can say "7: my own answer, drop 5". A number stays with its answer and is never given to another one."""
    out: Dict[Key, int] = {(k.split("|", 1)[0], k.split("|", 1)[1]): n for k, n in record.data.get("numbers", {}).get(intent_id, {}).items()}
    last = max(out.values(), default=0)
    waiting = [(d["id"], d["field"]) for d in differing(project, intent_id, record, True)] + [(i["id"], i["field"]) for i in to_check(project, intent_id, record)]
    waiting += [(str(a.row["applied_id"]), names[0]) for a, names, _ in to_answer(project, intent_id, record) if len(names) == 1]
    for key in waiting:
        if key not in out:
            last += 1
            out[key] = last
    return out


def told(project: Project, intent_id: str, record: Any, items: Sequence[Mapping[str, Any]]) -> List[Piece]:
    """What they stated: all of it the first time, later what is new."""
    lines, letter = {str(a.row["applied_id"]): a for a in held.lines_of(project, intent_id)}, letters(project, intent_id, record)
    new = record.data.get("told", {}).get(intent_id)
    again = any(i["seen"] and i["origin"] != STATED for i in items) or bool(record.data.get("passed"))
    mine = [i for i in items if i["seen"] and i["origin"] == STATED and not (i["kind"] in ("way", "sign") and record.of(i["id"], i["field"]).get("origin") != STATED)]
    mine = [i for i in mine if (not again or new is None or f"{i['id']}|{i['field']}" in new) and not (i["kind"] == "value" and not held.adds(i["answer"], held.short_line(lines[i["id"]])))]
    rows, last = [], ""
    for i in sorted(mine, key=lambda i: 2 if i.get("line") else int(i["kind"] == "solution")):
        question = i.get("question") or question_of(i["field"], lines.get(i["id"])) + (f" ({letter[i['id']]})" if i.get("line") and len(lines) > 1 else "")
        sure = sureness(i["certainty"], i["certainty_words"])
        rows.append(Piece("row", fields.capital(i["reads"]), fields.shown(i["places"][0]), "" if question == last else question, number=f"{letter[i['id']]}." if i["kind"] == "solution" else "",
                          short=" " if question == last else short_of(i["field"]), mark=sureness(i["certainty"])))
        if sure:
            rows.append(Piece("suggestion", f"Certainty: {sure}", fields.shown(fields.exact("application", "certainty", i["id"])), number=" " if i["kind"] == "solution" else "", only="plain"))
        last = question
    return [Piece("heading", TOLD), *table(rows)] if rows else []


def entry(number: Any, question: str, place: str, answers: Sequence[Tuple[str, str]], short: str = "") -> List[Piece]:
    """One question with its number, and beneath it what is answered: ``Answer:``, ``Before:``, ``From:``."""
    kinds = {"Answer": "answer", "From": "words"}
    return [Piece("question", question, place, number=str(number or "-"), indent=2, group=True, short=short),
            *(Piece(kinds.get(label, "row"), f'"{text}"' if label == "From" else fields.capital(text), label=f"{label}:", column=8, indent=5) for label, text in answers if text)]


def check(project: Project, intent_id: str, record: Any, number: Mapping[Key, int]) -> List[Piece]:
    found = to_check(project, intent_id, record)
    lines, letter = {str(a.row["applied_id"]): a for a in held.lines_of(project, intent_id)}, letters(project, intent_id, record)
    out, group = [Piece("heading", counted(CHECK, len(found)))] if found else [], None
    for i in found:
        about, line = i["id"] if i["id"] in lines else "", lines.get(i["id"])
        if about != group:
            out.append(Piece("group", f"About {letter[about]}: {fields.capital(held.short_line(line))}" if line else GOAL))
        answers = [("Answer", i.get("reads", i["answer"])), ("Before", i.get("before", "")), ("From", i["words"])]
        out += entry(number[(i["id"], i["field"])], i.get("question") or question_of(i["field"], line, i["origin"] == held.taking.SUGGESTED), fields.shown(i["places"][0]), answers, short_of(i["field"]))
        group = about
    return out


def questions(project: Project, intent_id: str, record: Any, number: Mapping[Key, int], only: str = "", heading: str = "") -> List[Piece]:
    """What is still asked of the lines (of ``only`` one of them), and what was answered so far."""
    found, letter = [f for f in to_answer(project, intent_id, record) if only in ("", f[0].row["applied_id"])], letters(project, intent_id, record)
    out, group = [Piece("heading", heading or counted(ANSWER_THIS, len(found)))] if found else [], ""
    for line, names, question in found:
        ident = str(line.row["applied_id"])
        if ident != group:
            out.append(Piece("group", f"About {letter[ident]}: {fields.capital(held.short_line(line))}"))
        still = "; ".join(fields.capital(c.description or c.name.replace("_", " ")) for c in line.open) if len(names) > 1 or (line.answer and question == line.question) else ""
        out += entry(number.get((ident, names[0])) if len(names) == 1 else "", question, fields.shown(*(fields.exact("application", "arguments", ident, n) for n in names)), [("Needs", still)], short_of(names[0]))
        group = ident
    return out


def blocks(project: Project, intent_id: str, record: Any, asks: bool = True) -> List[Piece]:
    """Everything there is to read, in its order. Without ``asks``, only what is held."""
    items, number = shown_items(project, intent_id, record), numbers(project, intent_id, record)
    lines, letter = {str(a.row["applied_id"]): a for a in held.lines_of(project, intent_id)}, letters(project, intent_id, record)
    out: List[Piece] = []
    for n, d in enumerate(differing(project, intent_id, record, True)):
        about = f" ({letter[d['id']]}: {fields.capital(held.short_line(lines[d['id']]))})" if d["id"] in lines else ""
        out += [Piece("heading", TWO_WAYS)] if not n else []
        out += entry(number[(d["id"], d["field"])], question_of(d["field"], lines.get(d["id"])) + about, fields.shown(held.places_of(project, intent_id, d["id"], d["field"])[0]),
                     [("Before", d["before"]), ("From", d["before_words"]), ("Now", in_words(d["now"])), ("From", d["words"])])
    out += told(project, intent_id, record, items) + check(project, intent_id, record, number)
    if not asks:
        return out
    out += questions(project, intent_id, record, number)
    unknown = [o for o in held.still_open(project, intent_id, record) if o.get("unknown")]
    out += [Piece("heading", UNKNOWN)] if unknown else []
    for o in unknown:
        out += entry("", f"{question_of(o['field'], lines[o['about']])} ({letter[o['about']]})", fields.shown(held.places_of(project, intent_id, o["about"], o["field"])[0]), [("Options", ", ".join(o["options"]))])
    return out


def what_follows(project: Project, intent_id: str, record: Any) -> str:
    """What happens once they said yes: who starts, and with which line."""
    from esoi.structure.library_adoption import carry_out
    from esoi.structure.library_adoption import options
    back = options.held_back(project, intent_id, record)
    lines = sorted((a for a in held.lines_of(project, intent_id) if a.row["applied_id"] not in back), key=lambda a: carry_out.certainty_of(a) < 0.5)      # in the order they were given, what is only an idea last
    if not lines:
        return "you say what you could do about it"
    who, letter = carry_out.recipient(lines[0], project.config.operator_types), letters(project, intent_id, record)[str(lines[0].row["applied_id"])]
    return f"{letter} comes first, done by {WITH_TYPE.sub('', who['names'])}" if who["names"] else f"you start with {letter}"


def confirm(project: Project, intent_id: str, record: Any, by_ai: bool, here: str = "") -> Tuple[List[Piece], bool, str]:
    """``(the whole screen, whether any of it waits for the owner, the command)``. An AI takes a reply in any words; a person alone types the parts of theirs."""
    found, two = to_check(project, intent_id, record), differing(project, intent_id, record, True)
    if not found and not two:
        return [], False, ""
    number = numbers(project, intent_id, record)
    last = number[((found or two)[-1]["id"], (found or two)[-1]["field"])]
    letter = letters(project, intent_id, record)
    lines = [letter[i["id"]] for i in found if i["id"] in letter]
    drop = lines[-1] if len({i["id"] for i in held.understood(project, intent_id, record) if i["kind"] == "solution"}) > 1 and lines else ""
    out = blocks(project, intent_id, record)
    if by_ai:
        examples = ['"All good"'] * bool(found and not two) + [f'"{last}: your own answer{", drop " + drop if drop else ""}"']
        return [*out, Piece("note", f"Reply in your own words, for example: {', or '.join(examples)}.", group=True)], True, f"esoi answer {intent_id} --from FILE --apply"
    keep, change = f"esoi answer{here} --keep all --apply", f'esoi answer{here} --answer {last}="YOUR ANSWER"{" --cut " + drop if drop else ""}{" --keep all" if found else ""} --apply'
    rows = [Piece("command", keep, label="All good:")] * bool(found and not two) + [Piece("command", change, label=f"Change {last}{' and drop ' + drop if drop else ''}:")]
    first, *more = table(rows, 0)
    return [*out, Piece("heading", "TO REPLY, TYPE"), first, *more], True, keep if found and not two else change
