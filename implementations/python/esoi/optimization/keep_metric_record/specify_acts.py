"""The acts for a specification that still has something missing: the first empty field of the first incomplete problem, ideal or solution of an intent (``specify-field``), and the
first empty field of a solution that has no milestone (``specify-solution-field``). Each names the question the template asks for the field and the exact ``esoi specs set`` command;
nothing is written by the act. The fields and questions are read from the template, so no wording is held here."""
from __future__ import annotations

import datetime
import re
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.terminal_text import amount, sentence
from esoi.structure.intent_registry.specs import checked_fields, is_archived, load_template
from esoi.structure.intent_registry.tables import ids, read_csv
from esoi.optimization.leaderboard import closed_answers

LINKS = {"problem": ("ideal_ids", "solution_ids"), "ideal": ("problem_ids", "solution_ids"), "solution": ("problem_ids", "ideal_ids", "metric_ids"), "metric": ("measuring_solution_ids",)}
TYPES = (("problem", "problems.csv", "problem_id"), ("ideal", "ideals.csv", "ideal_id"), ("solution", "solutions.csv", "solution_id"), ("metric", "metrics.csv", "metric_id"))
SOLUTION_ORDER = ("purpose", "approach", "measures_of_success", "milestones")   # the order a solution is filled in


def question_of(template, entity: str, field: str) -> str:
    return next((r["question"] for r in template.get(entity, []) if r["field_key"] == field), "")


def command(ident: str, field: str) -> str:
    return f'esoi specs set {ident} {field} "YOUR TEXT" --by person'


def candidates(rows_by_kind: Dict[str, List[Dict[str, str]]], field: str) -> List[str]:
    kind = {"ideal_ids": "ideal", "problem_ids": "problem", "solution_ids": "solution"}.get(field, "")
    key = {"ideal": "ideal_id", "problem": "problem_id", "solution": "solution_id"}.get(kind, "")
    return [r.get(key, "") for r in rows_by_kind.get(kind, [])]


def specify_field_act(config, intent) -> Optional[Dict[str, Any]]:
    """The first open step of the intent's first incomplete specification: its missing fields first, then its links to the other kinds."""
    template = load_template()
    if intent.is_top and "vision_statement" in intent.row and not (intent.row["vision_statement"] or "").strip():    # what everything else is for comes before any of it
        question, said = question_of(template, "intent", "vision_statement"), command(intent.intent_id, "vision_statement")
        return {"kind": "specify-field", "spec_id": intent.intent_id, "spec_kind": "intent", "field": "vision_statement", "question": question, "command": said, "holder": {"type": "", "name": ""}, "remaining": 1,
                "text": f"Nothing says yet what {intent.intent_id} is for. Next: vision_statement. {question} Write it with `{said}`, then ask `esoi next {intent.intent_id}` again."}
    rows = {kind: read_csv(intent.folder / file) for kind, file, _ in TYPES}
    rows["solution"] = sorted(rows.get("solution", []), key=lambda row: bool((row.get("purpose") or "").strip()))    # one that doesn't say what it is for, before the details of another
    for kind, file, key in TYPES:
        for row in rows[kind]:
            words = " ".join((row.get("name") or row.get("state_description") or row.get("purpose") or row.get(key, "")).split())
            # only the fields the file has are asked for: an ideal's links to solutions are the solutions' `ideal_ids`, so `ideals.csv` holds no `solution_ids` to write
            missing = [f for f in checked_fields(template, kind, True) if f != key and not (row.get(f) or "").strip() and not (kind == "ideal" and f == "solution_ids")]
            links = [f for f in LINKS[kind] if f in row and not ids(row.get(f, "")) and (candidates(rows, f) or kind == "metric")]
            for field in missing + [f for f in links if f not in missing]:
                ident = row.get(key, "")
                act: Dict[str, Any] = {"kind": "specify-field", "spec_id": ident, "spec_kind": kind, "field": field, "question": question_of(template, kind, field),
                                       "command": command(ident, field), "spec_name": words, "holder": {"type": "", "name": ""}, "remaining": len(missing) + len(links)}
                if kind == "metric" and field == "measuring_solution_ids":
                    act["question"] = "which measuring solutions does this metric apply, and with what weights (the formula, written [(measuring-solution-id, weight), ...])? `esoi find \"WHAT IT MEASURES\"` finds candidates in this project; the measuring solutions of a library are named in its specifications"
                    act["command"] = f"esoi specs set {ident} measuring_solution_ids ID --by person"
                elif field in LINKS[kind]:
                    act["candidates"] = candidates(rows, field)
                    act["command"] = f"esoi specs set {ident} {field} ID --by person"
                    act["question"] = f"which {field.replace('_ids', '').replace('_', ' ')} of {intent.intent_id} does this {kind} connect to? ({', '.join(act['candidates'])})"
                act["text"] = (f"the {kind} {ident} is not complete ({amount(act['remaining'], 'step')} left). Next: {field}. {act['question']} "
                               f"Write it with `{act['command']}`, then ask `esoi next {intent.intent_id}` again.")
                return act
    return None


def first_draft_act(config, loaded, intent, brief: bool = False) -> Optional[Dict[str, Any]]:
    """The first draft of an intent before any detail of it: what it is for, one problem, one ideal, one solution, how to tell it works, and for a solution that is not code two ways to do it.
    ``draft-types`` stands for a type with no specification yet (``next_milestone.specify_first_type_act`` says which). None when the draft is there. With ``brief``, two ways and a sign for a solution that people carry out end the draft: it says to go and try."""
    from esoi.optimization.keep_metric_record import next_milestone
    from esoi.optimization.leaderboard import left_open
    if intent.is_top and not (intent.row.get("vision_statement") or "").strip() and not left_open.left(config, intent.intent_id, "vision"):
        return specify_field_act(config, intent)
    mine = [r for r in loaded.every_solution() if r.get("intent_id") == intent.intent_id]
    if brief and not config.has_code and (waits := nothing_until_act(config, loaded, mine)):
        return waits
    if brief and not config.has_code and (ready := next((act for r in mine if (act := go_and_try_act(config, loaded, r))), None)):
        return ready   # two ways and a sign are enough to begin: every empty field waits for --all
    if next_milestone.first_missing_type(loaded, intent.intent_id)[0]:
        return {"kind": "draft-types"}
    signs = [r for r in mine if ids(r.get("metric_ids", "")) or left_open.left(config, r["solution_id"], "metric")]
    if not signs:
        return form_metric_act(config, loaded, mine[0]) if mine else None
    if config.has_code:
        return None
    return alternative_act(config, loaded, signs[0])


QUESTIONS = {"who": ("Who is it for, what have you heard from them, and who decides?", "what must not happen"),
             "never": ("What must not happen to anyone, however well it goes otherwise?", "how often you can try it"),
             "often": ("How often can you try it? Or give the day on which you will look, as YYYY-MM-DD.", "trying it")}
LONG_WAIT = 365   # days: when a comparison would take longer, the first try of each way is looked at instead


def question_before_trying(config, sid: str, asks: Sequence[str] = tuple(QUESTIONS)) -> Optional[Dict[str, Any]]:
    """The first question of ``asks`` nobody has answered yet before a way is tried: who it is for and who decides, what must not happen, and how often it can be tried. Each can be skipped.
    None once a way was tried and one is chosen: then it is too late to ask."""
    from esoi.optimization.leaderboard import asked_before_a_number, left_open, noted_by_hand
    from esoi.optimization.leaderboard.selected_implementation import selected_implementation
    tried = bool(noted_by_hand.tries(config, sid))
    if tried and (selected_implementation(config, sid) or {}).get("id"):
        return None
    answered = noted_by_hand.answers(config, sid)
    if noted_by_hand.day_to_look(config, sid):
        answered["often"] = closed_answers.pace(answered.get("often", ""))
    words = answered.get("often", "")
    unlisted = bool(words) and not closed_answers.read("often", words).meaning
    key = next((k for k in asks if (k not in answered or k == "often" and unlisted) and not left_open.put_off(config, sid, k)), "")
    if not key:
        return None
    asked, after = QUESTIONS[key]
    question = (asked_before_a_number.not_read(words) if unlisted and key == "often" else f"Before {'the next try' if tried else 'you try it'}: ") + f"{asked} (To leave it out, answer skip.)"
    return asked_act(sid, key, question, asked_before_a_number.answer_command(sid, key), after, asked_before_a_number.choices(sid, key, kept=unlisted))


def asked_act(sid: str, about: str, question: str, command: str, after: str, choices: Sequence[Mapping[str, str]] = ()) -> Dict[str, Any]:
    """The act that asks one thing about a solution; ``choices`` are what an answer that wasn't read can mean, each with its command."""
    from esoi.optimization.leaderboard.asked_before_a_number import in_a_line
    return {"kind": "add-alternative", "solution": sid, "asks": about, "question": question, "command": command, "after": after, **({"choices": [dict(one) for one in choices]} if choices else {}),
            "holder": {"type": "", "name": ""}, "text": in_a_line(question, command, choices)}


def question_after_a_change(sid: str, found: Any, chosen: str) -> Optional[Dict[str, Any]]:
    """Whether the results from before still apply, asked when the vision, the purpose or the metric is said otherwise since every one of them was noted. A new result ends the question: the old ones stay
    set aside, shown as from before."""
    if found is None or not found.main.aside or found.main.held:
        return None
    from esoi.optimization.leaderboard.noted_by_hand import was_said
    old = found.main.aside[-1]
    was = " and ".join(f"{was_said(what, words)}, and is now “{found.main.today[what]}”" for what, words in found.main.stood_for(old).items())
    ways = list(dict.fromkeys(t.impl for t in found.main.aside))
    question = (f"Something changed since you noted {amount(len(found.main.aside), 'result')} ({'the last 6: ' if len(found.main.aside) > 6 else ''}{', '.join(f'{t.impl} {t.said}' for t in found.main.aside[-6:])}): {was}. Do they still apply"
                + (f", and is {chosen} still the right choice" if chosen else "") + "? If they do, say why with the command. If not, go on and note the next try: the old ones stay visible as from before, and aren't averaged with new ones.")
    command = f'esoi attest {sid} {ways[0]} --reason "WHY THEY STILL APPLY"'
    return {"kind": "add-alternative", "solution": sid, "question": question, "command": command, "after": f"the same for {', '.join(ways[1:])}" if ways[1:] else "", "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}


def when_to_look(config, sid: str, ways: int) -> Tuple[str, str, str]:
    """``(what it goes by: a day, a pace, once or blank, the day to look or blank, that in words)``. A day that somebody set comes before every other; a pace is counted from the day it was said, so its day stays where it is and comes."""
    from esoi.optimization.leaderboard import noted_by_hand, noted_standing
    if set_day := noted_by_hand.day_to_look(config, sid):
        return "date", set_day.isoformat(), f"Look on {set_day}, the day you chose."
    pace, today = closed_answers.pace(noted_by_hand.answers(config, sid).get("often", "")), datetime.date.today()
    if between := closed_answers.OFTEN.get(pace, 0):
        given = next((day for _, _, day in reversed(noted_by_hand.said_about(config, sid, "often")) if day), "")
        began, days = datetime.date.fromisoformat(given) if given else today, ways * noted_standing.LEAST_TRIES * between
        if days > LONG_WAIT:
            day = (began + datetime.timedelta(days=round(ways * between))).isoformat()
            return "every", day, f"At that pace enough tries for a comparison would take until {(began + datetime.timedelta(days=round(days))).year}. So look on {day}, after one try of each, and decide by what you know then."
        day = (began + datetime.timedelta(days=round(days))).isoformat()
        return "every", day, f"Look again on {day}: by then each way can have {noted_standing.LEAST_TRIES} tries, the fewest that can show anything."
    return ("once", "", "") if pace == closed_answers.ONCE else ("", "", f"Look again once each way has {noted_standing.LEAST_TRIES} tries, or on a day you set.")


def in_turn(noted: Dict[str, int], left: List[str], title: Dict[str, str]) -> Tuple[str, str]:
    """``(what to try while nobody has chosen, the way to name in the command)``: every way in turn. The one with fewer tries is named; between equals which comes first is the person's choice."""
    names = [title.get(way, way) for way in left]
    fewest = min(noted[way] for way in left)
    behind = [way for way in left if noted[way] == fewest]
    first = "Which comes first is your choice, not advice."
    if len(behind) == len(left):
        count = "None has been tried yet" if not fewest else f"Each has {fewest} {'try' if fewest == 1 else 'tries'}"
        return f"Nobody has chosen a way yet, so try {'both' if len(left) == 2 else 'all of them'} in turn: {'; '.join(names)}. {count}. {first}", "THE-WAY-YOU-TRIED"
    counts = ", ".join(f"{title.get(way, way)} {noted[way]}" for way in left)
    return f"Nobody has chosen a way yet, so try {'both' if len(left) == 2 else 'all of them'} in turn. Fewer tries so far: {' and '.join(title.get(w, w) for w in behind)} (tries: {counts}). {first}", behind[0] if len(behind) == 1 else "THE-WAY-YOU-TRIED"


def to_do_now(row: Dict[str, str], ways: List[str], noted: Dict[str, int], title: Dict[str, str], careful: str, when: str, never: str, sign: str = "", before: str = "", change: Sequence[str] = ()) -> List[Dict[str, Any]]:
    """What to do now as a person sees it: the same table as for something an intent applies (``carry_out.screen_of``), each thing behind its name and their words as they are. ``sign``: what decides about
    something done one time, where nobody takes turns. ``before``: how many tries it takes, said before the first. ``change``: how the stopped way can be tried without what crossed the line."""
    from esoi.structure.library_adoption.screen import Piece, as_data, table
    rows = [Piece("answer", (row.get("purpose") or row.get("name") or row["solution_id"]).strip(), label="What to do")]
    rows += [Piece("row", title.get(way, way) + (f" ({amount(noted[way], "try")} so far)" if noted.get(way) else ""), label="" if n else "How to do it" if len(ways) == 1 else "Ways to try") for n, way in enumerate(ways)]
    rows += [Piece("row", "In any order you like, each about as often" if len(ways) == 2 else "In any order you like, all about as often", label="In turn")] if len(ways) > 1 and not sign else []
    rows += [Piece("row", text, label=label) for label, text in (("Go carefully", careful), ("Must not happen", never), ("You decide by", sign), ("When to look", re.sub(r"^Look (?:again )?on ", "On ", when)), ("Before you start", sentence(before.removeprefix("Before you start: ")))) if text]
    return as_data([Piece("heading", "TO DO NOW"), *table(rows), *(Piece("command", line, indent=2) if line.startswith("esoi ") else Piece("look", line, indent=2) for line in change)])


def said_and_unread(config, loaded, sid: str) -> Optional[Dict[str, Any]]:
    """The question what somebody's words about a try mean, where no result holds them yet: it comes before every other."""
    from esoi.optimization.leaderboard import left_open, noted_standing
    ways = {i["implementation_id"].split(":", 1)[-1]: (i.get("name") or i["implementation_id"]).strip() for i in loaded.implementations if i.get("solution_id") == sid}
    one = left_open.waiting(config, sid, list(ways))
    return left_open.act(one, ways, noted_standing.words_of((noted_standing.metrics_of(loaded, sid) or [{}])[0]), takes=noted_standing.takes_now(config, loaded, sid)) if one else None


#: What only writes more down. A day that somebody set speaks in its place, before it has come and once it has.
PLANNING = ("specify-first-type", "specify-next-type", "specify-field", "specify-solution-field", "add-problem", "form-metric", "gather-options")


def undecided_until_act(config, loaded, rows: Sequence[Dict[str, str]]) -> Optional[Dict[str, Any]]:
    """The nearest day to come that somebody set for a solution without choosing a way yet, with the ways there are."""
    from esoi.optimization.leaderboard import noted_by_hand, way_in_use
    found = [(day, r["solution_id"], r) for r in rows if (day := noted_by_hand.day_to_look(config, r.get("solution_id", ""))) and day > datetime.date.today()]
    if not found:
        return None
    day, sid, row = min(found, key=lambda one: one[:2])
    title = way_in_use.way_in_use(config, loaded, sid).title
    ways = "; ".join(one.rstrip(".") for one in title.values())
    question = f"Nothing until {day}, the day to look at this again: {(row.get('name') or sid).strip().rstrip('.')}. " + (f"No way is chosen yet of: {ways}. " if ways else "") + "On that day `esoi next` begins with it; nothing reaches you by itself, so set an alarm on your phone." + (
        " To choose a way before:" if ways else " To write down a way to do it before:")
    command = way_in_use.choose_command(sid, "NAME") if ways else f'esoi new implementation {sid} "YOUR ANSWER" --apply'
    return {"kind": "add-alternative", "solution": sid, "question": question, "command": command, "after": "", "until": day.isoformat(), "look_on": day.isoformat(), "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}


def day_before_planning(config, loaded, result: Dict[str, Any], rows: Sequence[Dict[str, str]]) -> bool:
    """Put a day to come in the place of a question that only writes more down. True where such a question is left, so that it waits for a day that has come."""
    if (result.get("act") or {}).get("kind") not in PLANNING:
        return False
    if waits := undecided_until_act(config, loaded, rows):
        result["act"] = waits
    return not waits


def nothing_until_act(config, loaded, rows: Sequence[Dict[str, str]]) -> Optional[Dict[str, Any]]:
    """Once somebody has decided and set a day that is still to come: to go and do it until then. The nearest day of ``rows`` speaks; everything else that is open waits for ``--all``."""
    from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_standing, ways_side_by_side
    today, found = datetime.date.today(), []
    for row in rows:
        sid, use = row.get("solution_id", ""), noted_standing.selected_name(loaded, row.get("solution_id", ""))
        day = noted_by_hand.day_to_look(config, sid) if use else None
        if day and day > today and not said_and_unread(config, loaded, sid):
            found.append((day, sid, use))
    if not found:
        return None
    day, sid, use = min(found)
    using = ways_side_by_side.in_use(loaded, sid)
    title = {way: next((i.get("name") or way for i in loaded.implementations if i.get("implementation_id") == f"{sid}:{way}"), way).strip().rstrip(".") for way in using}
    use = min(using, key=lambda way: sum(t.impl == way for t in noted_by_hand.tries(config, sid)))
    question = f"Nothing until {day}: go and do it, {'these ways, side by side' if len(using) > 1 else 'this way'}: {'; '.join(title.values())}. On that day `esoi next` begins with it; nothing reaches you by itself, so set an alarm on your phone."
    takes = noted_standing.takes_now(config, loaded, sid)
    command = f'esoi attest {sid} {use} --result {noted_standing.result_blank(config, loaded, sid, takes)} --reason "WHAT HAPPENED"'
    return {"kind": "add-alternative", "solution": sid, "question": question, "command": command, "after": "", "until": day.isoformat(), "look_on": day.isoformat(), "takes": takes, "ways": title,
            "undirected": "" if left_open.direction_open(config, sid) else noted_standing.undirected(config, sid, loaded, noted_standing.comparison(config, sid, loaded)), "left_today": left_open.left_today(config, sid, using), "holder": {"type": "", "name": ""}, "text": f"{question} To note how it went: `{command}`"}


def go_and_try_act(config, loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution that people carry out, with two ways and a sign: what to ask first, then to try the ways in turn and when to look, or that it is time to look. None while a way or the sign is
    missing. It never advises a way: until a person has chosen, it only says which has fewer tries."""
    from esoi.optimization.leaderboard import how_many_tries, left_open, noted_by_hand, noted_for_a_person, noted_standing, way_in_use
    sid = row.get("solution_id", "")
    ways = [i["implementation_id"].split(":", 1)[-1] for i in loaded.implementations if i.get("solution_id") == sid and not is_archived(i)]
    if len(ways) < 2 or not ids(row.get("metric_ids", "")):
        return None
    if asks := said_and_unread(config, loaded, sid) or question_before_trying(config, sid):
        return asks
    found = noted_standing.comparison(config, sid, loaded)
    now = way_in_use.way_in_use(config, loaded, sid, found)
    if stopped := now.nothing_left():
        return stopped if not left_open.put_off(config, sid, "another way") else None
    chosen, crossed, left, title = now.use, now.stopped, now.left, now.title
    if asks := question_after_a_change(sid, found, chosen):
        return asks
    aside = found.main.aside if found else []   # noted for another vision, purpose or metric: shown as from before, and no try of what is meant now
    noted = {way: 0 for way in ways}
    for one in noted_by_hand.tries(config, sid):
        if one not in aside:
            noted[one.impl] = noted.get(one.impl, 0) + 1
    kind, look, when = when_to_look(config, sid, len(left))
    said = noted_by_hand.answers(config, sid)
    never, once = said.get("never", ""), closed_answers.pace(said.get("often", "")) == closed_answers.ONCE and max(noted.values()) < 2      # one answer from each is all there will be
    come = bool(look) and look <= datetime.date.today().isoformat()
    metric = closed_answers.without_better(noted_standing.words_of((noted_standing.metrics_of(loaded, sid) or [{}])[0]))
    if come and kind == "every" and noted_by_hand.answers(config, sid) and max(noted.values()) < noted_standing.LEAST_TRIES:
        when = f"{look} has come, the day by which each way could have {noted_standing.LEAST_TRIES} tries. Decide by what you know now, or go on for a while."
    guard = f" Must not happen: {never.rstrip('.')}." if never else ""
    change = noted_by_hand.changed_way(sid, title.get(crossed[0], crossed[0])) if crossed else []
    change_it, after_turn = "".join(line if n == 0 else f" `{line}`." for n, line in enumerate(change)), ""
    before = how_many_tries.before_you_start() if not any(noted.values()) and not once and len(left) > 1 and chosen not in noted else ""
    takes = noted_standing.takes_now(config, loaded, sid, found)
    choose = way_in_use.choose_command(sid, found.ahead if found and once and found.ahead else "NAME")
    side_by_side, note_it = f"esoi select --promote {sid}", 'esoi attest {} {} --result ' + noted_standing.result_blank(config, loaded, sid, takes) + ' --reason "WHAT HAPPENED"'
    if chosen in noted and now.beside:
        return side_by_side_act(row, now, noted, found, look if kind == "date" else "", never, note_it, takes, left_open.left_today(config, sid, ways), "" if left_open.direction_open(config, sid) else noted_standing.undirected(config, sid, loaded, found))
    if chosen in noted and once and noted[chosen]:      # done, noted and chosen: nothing of it is left to do
        return None
    if chosen in noted:
        question = f"Nothing more to write: go and do it, this way: {title.get(chosen, chosen)}, which was chosen. Then note how it went.{guard}" + (f" Look again on {look}." if look > datetime.date.today().isoformat() and kind == "date" else "")
        command, after, look = note_it.format(sid, chosen), "", look if kind == "date" else ""
    elif found and (asks := found.verdict.asks) and not left_open.put_off(config, sid, asks.label):
        return asked_act(sid, asks.label, asks.question, asks.command, "how sure the comparison is, and the choice", asks.choices)
    elif min(noted[way] for way in left) >= noted_standing.LEAST_TRIES or (kind == "date" and come and any(noted.values()) and not once):
        question = ("There are enough tries to look at." if kind != "date" or min(noted[way] for way in left) >= noted_standing.LEAST_TRIES else f"{look}, the day you chose to look, has come.") + " Look at all of them with your notes, and decide."
        command, after = side_by_side, ""
    elif once and any(noted[way] for way in left) and (come or found.verdict.once and found.ahead):      # what each showed stands beside their own sign, and nobody waits for more tries
        question = (f"{look}, the day you chose to look, has come. " if come else "") + f"{noted_for_a_person.with_names(found.verdict.text, title)}. Choose now{'' if come or not look else f', or wait until {look}'}.{guard}"
        command, after = choose, ""
    elif kind == "date" and come:      # nothing is noted: whoever forgot, or got no answer, needs the reminder most
        question = (f"{look}, the day you chose to look, has come, and nothing is noted yet. What happened with each: {'; '.join(title.get(w, w) for w in left)}? No answer or no change is a result too{f'. You decide by: “{metric}”' if once and metric else ''}. Note it, or choose now by what you know: "
                    f"`{choose}`.{guard}")
        command, after = note_it.format(sid, "THE-WAY-YOU-TRIED"), f"or another day: `esoi answer {sid} --look YYYY-MM-DD --apply`"
    else:
        if len(left) == 1:
            turn, way = (f"{' and '.join(title.get(w, w) for w in crossed)} crossed a line and is stopped until somebody decides, so {title.get(left[0], left[0])} is left. It is not known whether {title.get(left[0], left[0])} would have prevented it, so ask this first. If you go on with it, go carefully.", left[0])
            after_turn = f" {change_it}"
        elif once:
            turn, way = f"Start with whichever you like, or with all at once: {'; '.join(title.get(w, w) for w in left)}. If only one of them can be done, ask somebody who did the other how it went." + (f" You decide by: “{metric}”." if metric else ""), "THE-WAY-YOU-TRIED"
        else:
            turn, way = in_turn(noted, left, title)
        question = f"Nothing more to write: go and do it. {turn}{after_turn} Then note how it went{', or its number' if metric and not once else ''}.{when and f" {when}"}{guard}{f' {before}' if before else ''}"
        command, after = note_it.format(sid, way), f"`{side_by_side}` shows them side by side"
    doing = question.startswith("Nothing more to write")
    shown = to_do_now(row, [chosen] if chosen in noted else left, noted, title, "" if len(left) > 1 or chosen in noted else turn, when if chosen not in noted or kind == "date" else "", never, (metric or "what each brings") if once and chosen not in noted else "", before, change if after_turn else ()) if doing else []
    return {"kind": "add-alternative", "solution": sid, **({"screen": shown} if shown else {}), "question": question, "command": command, "after": after, "look_on": look, "takes": takes, "tries": noted, "ways": {way: title.get(way, way) for way in ways if way in left or way == chosen}, "undirected": "" if left_open.direction_open(config, sid) else noted_standing.undirected(config, sid, loaded, found), "left_today": left_open.left_today(config, sid, ways), "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}


def side_by_side_act(row: Dict[str, str], now: Any, noted: Dict[str, int], found: Any, look: str, never: str, note_it: str, takes: str, left_today: bool, undirected: str) -> Dict[str, Any]:
    """For ways that somebody does at the same time: to go on with them, and once each has a result, whether each was worth it. Nobody is asked to choose one."""
    sid, using = now.solution_id, [now.use, *now.beside]
    title = {way: now.named(way) for way in using}
    from esoi.optimization.leaderboard import noted_for_a_person
    worth = [noted_for_a_person.with_names(line.strip().removeprefix(f"{sid}: "), title) for line in (found.worth if found else [])[:1]]
    guard = f" Must not happen: {never.rstrip('.')}." if never else ""
    question = " ".join([*(f"{said}." for said in worth), f"Go on with {'both' if len(using) == 2 else 'all of them'}, side by side: {'; '.join(title.values())}. Then note how each went.{guard}" + (f" Look again on {look}." if look > datetime.date.today().isoformat() else "")])
    command = note_it.format(sid, min(using, key=lambda way: noted.get(way, 0)))
    return {"kind": "add-alternative", "solution": sid, "question": question, "command": command, "after": f"`esoi select --promote {sid}` shows how each stands", "look_on": look, "takes": takes, "tries": noted, "ways": title,
            "undirected": undirected, "left_today": left_today, "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}


def alternative_act(config, loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution that is carried out by people and not by code: a way to do it, until there are two to compare, then a first try of each, noted by hand."""
    from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_standing
    sid = row.get("solution_id", "")
    ways = [i for i in loaded.implementations if i.get("solution_id") == sid and not is_archived(i)]
    if asks := said_and_unread(config, loaded, sid):
        return asks
    if len(ways) < 2 and (left_open.left if ways else left_open.put_off)(config, sid, "another way"):
        return None
    if len(ways) > 1:
        noted = noted_by_hand.joined(config, sid)
        untried = [w for w in ways if w["implementation_id"].split(":", 1)[-1] not in noted]
        if not untried:
            return None
        if asks := question_before_trying(config, sid):
            return asks
        names = [w.get("name") or w["implementation_id"].split(":", 1)[-1] for w in untried]
        both = len(untried) > 1
        name = "THE-WAY-YOU-TRIED" if both else untried[0]["implementation_id"].split(":", 1)[-1]
        question = (f"Try each way once: {'; '.join(names)}. Which comes first is your choice, not advice." if both else f"Try this way once too: {names[0]}.") + (" What was the number?" if (takes := noted_standing.takes_now(config, loaded, sid)) == noted_by_hand.NUMBER else " How did it go? (Write fail in place of pass when it did not go well.)")
        command = f'esoi attest {sid} {name} --result {noted_standing.result_blank(config, loaded, sid, takes)} --reason "WHAT HAPPENED"'
        after = "a try of the other way" if both else "the details, which can wait"
        return {"kind": "add-alternative", "solution": sid, "question": question, "command": command, "after": after, "takes": takes, "ways": {w["implementation_id"].split(":", 1)[-1]: name for w, name in zip(untried, names)}, "undirected": noted_standing.undirected(config, sid, loaded, noted_standing.comparison(config, sid, loaded)),
                "left_today": left_open.left_today(config, sid, [name]), "holder": {"type": "", "name": ""}, "text": f"{question} Note it with `{command}`. After that: {after}."}
    question = f"What is {'another' if ways else 'one'} way to do it, in a few words? (For: {row.get('name') or sid}.) {noted_by_hand.NOT_AGAINST}"
    command = f'esoi new implementation {sid} "YOUR ANSWER" --apply'
    after = "trying each, and noting how it went" if ways else "a second way, to compare it with"
    return {"kind": "add-alternative", "solution": sid, "question": question, "command": command, "after": after, "holder": {"type": "", "name": ""}, "text": f"{question} Write it with `{command}`. After that: {after}."}


def by_people_act(config, loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """What a solution that people carry out still needs before it is tried: a way to do it and a sign, then how the one way went."""
    from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_standing
    sid = row["solution_id"]
    if act := alternative_act(config, loaded, row):
        return act
    ways = [i for i in loaded.implementations if i.get("solution_id") == sid and not is_archived(i)]
    if not ids(row.get("metric_ids", "")) and not left_open.left(config, sid, "metric"):
        return form_metric_act(config, loaded, row)
    if asks := question_before_trying(config, sid, ("never",)):
        return asks
    if len(ways) != 1:
        return None
    way, name = ways[0]["implementation_id"].split(":", 1)[-1], ways[0].get("name") or ways[0]["implementation_id"]
    never, question = noted_by_hand.answers(config, sid).get("never", ""), f"Nothing more to write: go and do it: {name}. Then note how it went."
    question += f" Must not happen: {never.rstrip('.')}." if never else ""
    takes = noted_standing.takes_now(config, loaded, sid)
    command = f'esoi attest {sid} {way} --result {noted_standing.result_blank(config, loaded, sid, takes)} --reason "WHAT HAPPENED"'
    return {"kind": "add-alternative", "solution": sid, "question": question, "command": command, "after": "", "takes": takes, "ways": {way: name}, "undirected": noted_standing.undirected(config, sid, loaded, noted_standing.comparison(config, sid, loaded)),
            "left_today": left_open.left_today(config, sid, [way]), "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}


def still_to_ask(config, loaded, intent, missing: str, alone: bool) -> Tuple[str, bool]:
    """``(the type to ask about next, whether they said that they don't know)``: a type nobody can answer isn't asked again, and with a vision a person alone isn't asked for an ideal, because it says already how it is once it goes well."""
    from esoi.optimization.keep_metric_record.next_milestone import SPECIFICATION_TYPES
    from esoi.optimization.leaderboard import left_open
    from esoi.optimization.keep_metric_record.next_milestone import intent_solutions
    if not missing:
        return "", False
    left = [t for t, _ in SPECIFICATION_TYPES if left_open.left(config, intent.intent_id, t.removesuffix("s"))]
    answered = ["ideals"] if alone and not intent_solutions(loaded, intent.intent_id) and ((intent.row.get("vision_statement") or "").strip() or left_open.left(config, intent.intent_id, "vision")) else []
    if missing not in (*left, *answered):
        return missing, False
    held = {"problems": loaded.problems, "ideals": loaded.ideals, "solutions": intent_solutions(loaded, intent.intent_id)}
    rest = [t for t, _ in SPECIFICATION_TYPES if t not in (*left, *answered) and not any(r.get("intent_id", "") == intent.intent_id for r in held[t])]
    return (rest[0], False) if rest else ("solutions", True) if "solutions" in left and not held["solutions"] else ("", False)


def solution_gap_act(row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution with no milestone: its first empty field in the order purpose, approach, measures of success, milestones."""
    if (row.get("milestones") or "").strip():
        return None
    template = load_template()
    ident = row.get("solution_id", "")
    field = next((f for f in SOLUTION_ORDER if not (row.get(f) or "").strip()), "")
    if not field:
        return None
    question = question_of(template, "solution", field)
    act = {"kind": "specify-solution-field", "spec_id": ident, "field": field, "question": question, "command": command(ident, field), "holder": {"type": "", "name": ""}}
    act["text"] = (f"{ident} has no milestone yet, so there is nothing to work toward. First empty field: {field}. {question} "
                   f"Write it with `{act['command']}` (`esoi specs set` writes at once; `esoi specs show {ident}` shows the result), then ask `esoi next {ident}` again.")
    return act


def form_metric_act(config, loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution with no metric: create its metric (a dry run first), with the cases file scaffold; the person then fills the formula (the weights), the measuring solutions it
    applies and the cascading conditionals, and writes the cases. Nothing here guesses a case or a weight."""
    if ids(row.get("metric_ids", "")):
        return None
    sid, intent = row.get("solution_id", ""), row.get("intent_id", "")
    from esoi.structure.intent_registry.specs_edit import cases_scaffold
    cases = cases_scaffold(config, sid).relative_to(config.root)
    dry = f'esoi specs add {intent} metric "WHAT THE METRIC MEASURES, as a share or a count" --solution {sid}'
    act = {"kind": "form-metric", "solution": sid, "intent": intent, "dry_run": dry, "command": dry + " --apply", "cases_file": str(cases), "or": f"esoi new metric {sid} 'WHAT THE METRIC MEASURES' --apply", "then": f"esoi metric compose {sid} --use METRIC_A:0.6,METRIC_B:0.4 --apply",
           "fills_next": ["measuring_solution_ids", "formula", "cascading_conditionals", "cases"], "holder": {"type": "", "name": ""},
           "text": (f"{sid} has no metric, so nothing can say whether an implementation of it is better. Create one: `{dry}` shows what would be written (add --apply to write it; `esoi new metric {sid} \'WHAT THE METRIC MEASURES\' --apply` does the same in one command (and `esoi metric compose {sid} --use METRIC_A:0.6,METRIC_B:0.4 --apply` later weighs other metrics into its formula), with the cases file "
                    f"{cases}, header only). Then fill what only the person knows: the `formula` ({FORMULA_WORDS}), the cascading conditionals, and the cases themselves; "
                    f"`esoi next {sid}` then names each empty field with its command. Who writes the cases: the owner of the intent {intent} (or whoever ran `esoi new solution {sid}`); the file is {cases}, "
                    f"a case is {{\"id\": \"C-1\", \"kind\": \"run\", \"args\": {{}}, \"expect\": {{}}}} (the stub `esoi new solution` wrote shows the shape), and `esoi labels COMPONENT` lets a person review them.")}
    return act


def loop_complete_act(config, intent) -> Dict[str, Any]:
    """The act when every specification of the intent is complete: what remains of the loop (a solution with no milestone or no metric, an unplaced child intent), or that nothing does."""
    from esoi.structure.intent_registry import registry
    remaining = []
    for row in registry.load(config).every_solution():
        if row.get("intent_id") != intent.intent_id:
            continue
        if not (row.get("milestones") or "").strip():
            remaining.append({"solution": row.get("solution_id"), "missing": "milestones", "command": f"esoi next {row.get('solution_id')}"})
        if not ids(row.get("metric_ids", "")):
            remaining.append({"solution": row.get("solution_id"), "missing": "metric", "command": f"esoi next {row.get('solution_id')}"})
    text = (f"the Specify loop is complete for {intent.row.get('name') or intent.intent_id}: its problems, ideals and solutions are written and linked. " +
            ("What remains: " + "; ".join(f"{r['solution']} has no {r['missing']} (`{r['command']}`)" for r in remaining) + "." if remaining else
             "Nothing remains in it. What needs a model or a person: whether the set is the right set (is any problem missing, do two solutions overlap), which `esoi next` cannot judge."))
    return {"kind": "specify-loop-complete", "intent": intent.intent_id, "remaining": remaining, "holder": {"type": "", "name": ""}, "text": text}


def advance_act(config, loaded, row: Dict[str, str], milestone_act: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """Advance a solution: when the latest run of its selected arm failed cases, what to apply next is chosen from what fell short, not from a fixed list: write another implementation aimed at those cases,
    improve the metric or its cases, or run the next tier (the milestone's own act). Switching the selected implementation is not offered: it is automatic by metric (`esoi select --promote`)."""
    from pathlib import Path
    from esoi.optimization.leaderboard import cascade_report
    from esoi.optimization.leaderboard.case_identity import cases_digest
    from esoi.optimization.when_metrics_are_run import run_log
    sid = row.get("solution_id", "")
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    metric = by_id.get((row.get("authoritative_metric_id") or "").strip()) or next((by_id[m] for m in ids(row.get("metric_ids", "")) if m in by_id), None)
    if metric is None:
        return None
    try:
        component, arm = cascade_report.metric_arm(config, loaded, metric, [sid])
    except Exception:
        return None
    if not (component and arm):
        return None
    failing = run_log.failed_cases(Path(config.root) / config.runs_log, component, arm, cases_digest(component, config.evaluation))
    if not failing:
        return None
    shown = ", ".join(failing[:6]) + (" ..." if len(failing) > 6 else "")
    choices = [{"id": "write-implementation", "label": f"Write another implementation aimed at {shown}", "command": f'esoi admit {sid} NAME --why "aimed at the cases {failing[0]}..."'},
               {"id": "improve-cases", "label": "Improve the metric or its cases (the cases are where the shortfall was measured)", "command": f"edit {config.evaluation_dir}/{component}/cases.*"}]
    if milestone_act and milestone_act.get("command"):
        choices.append({"id": "run-next-tier", "label": "Run the next tier toward the milestone", "command": milestone_act["command"]})
    text = (f"the latest run of {arm} on {sid} fell short on {amount(len(failing), 'case')}: {shown}. What to apply next depends on that: " +
            "; ".join(f"{c['id']}: {c['label']} (`{c['command']}`)" for c in choices) +
            f". Switching to a better implementation is not a choice here: it is automatic by the metric (`esoi select --promote {sid}`).")
    return {"kind": "advance-solution", "solution": sid, "arm": arm, "failing_cases": failing, "choices": choices, "holder": {"type": "", "name": ""}, "text": text}


def add_problem_act(loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """A solution with no problem that exists: a solution is there because of a problem, so the act offers to write one (a dry run first) and link it."""
    known = {p.get("problem_id") for p in loaded.problems}
    if any(p in known for p in ids(row.get("problem_ids", ""))):
        return None
    sid, intent = row.get("solution_id", ""), row.get("intent_id", "")
    command = f'esoi specs add {intent} problem "WHAT GOES WRONG WITHOUT IT" --solution {sid} --apply'
    return {"kind": "add-problem", "solution": sid, "intent": intent, "command": command, "holder": {"type": "", "name": ""},
            "text": f"{sid} names no problem that exists, and a solution is there because of one. In one sentence, what goes wrong without it? `{command}` writes the problem and links it (without --apply it shows what would be written)."}


FORMULA_WORDS = ("a metric that combines other metrics has their ids with weights, [(metric-id, weight), ...], written by `esoi metric compose SOLUTION_ID --use A:0.6,B:0.4 --apply`; "
                 "a metric measured directly has how it is measured, the measuring solutions it applies and their weights, [(measuring-solution-id, weight), ...]")


def authoritative_id(row: Dict[str, str], metric_rows) -> Tuple[str, List[str]]:
    """``(the id of the solution's authoritative metric, its candidates)``: the one it names, else its own ``metric-SOLUTION_ID``, else its only metric; the id is empty when several metrics leave it open."""
    sid = row.get("solution_id", "")
    known = {m.get("metric_id") for m in metric_rows}
    linked = [m for m in ids(row.get("metric_ids", "")) if m in known]
    linked += [m.get("metric_id") for m in metric_rows if sid in ids(m.get("solution_ids", "")) and m.get("metric_id") not in linked]
    named = (row.get("authoritative_metric_id") or "").strip()
    if named in known:
        return named, linked
    if f"metric-{sid}" in linked:
        return f"metric-{sid}", linked
    return (linked[0] if len(linked) == 1 else ""), linked


def components_of(formula: str, metric_rows) -> List[str]:
    """The metric ids a composed formula names (``[(metric-a, 0.6), (metric-b, 0.4)]``), none for a leaf formula."""
    known = {m.get("metric_id") for m in metric_rows}
    return [name for name in re.findall(r"\(\s*([a-z0-9][a-z0-9_-]*)\s*,", formula or "") if name in known]


def metric_field_act(config, loaded, row: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """For a solution whose metric exists: the metric's first empty field among purpose, formula and the cases file, with the exact command (what `new solution` and `new metric` leave for the owner)."""
    sid = row.get("solution_id", "")
    mid, linked = authoritative_id(row, loaded.metrics)
    if not linked:
        return None
    if not mid:
        command = f"esoi specs set {sid} authoritative_metric_id METRIC_ID --by person"
        return {"kind": "specify-metric-field", "solution": sid, "field": "authoritative_metric_id", "command": command, "holder": {"type": "", "name": ""},
                "text": f"{sid} has several metrics ({', '.join(linked)}) and none decides: name the authoritative one with `{command}`; the others are its components or case sources."}
    metric = next((m for m in loaded.metrics if m.get("metric_id") == mid), None)
    if metric is not None:
        for field, ask in (("purpose", "what the metric measures, as a share or a count"), ("formula", FORMULA_WORDS)):
            if field in metric and not (metric.get(field) or "").strip():
                command = f'esoi specs set {mid} {field} "TEXT" --by person' + (f"   (or `esoi metric compose {sid} --use A:0.6,B:0.4 --apply`)" if field == "formula" else "")
                return {"kind": "specify-metric-field", "solution": sid, "metric": mid, "field": field, "command": command.split("   (")[0], "holder": {"type": "", "name": ""},
                        "text": f"{mid} measures {sid} and its {field} is still empty: {ask}. Write it with `{command}`, then `esoi next {sid}` again; the cases are written in evaluation/components/{sid.replace('-', '_')}/ (`esoi labels` reviews them). The other metrics of {sid} that its formula combines are asked nothing."}
    return None
