"""What ``esoi next`` asks and shows while something is to be chosen: the acts of the steps Gather, Compare and Choose, the option that was chosen and has no solution yet, and the list of all options.

Whoever does a step is asked, and nobody else: a step that anyone can do is handed to a program or an assistant that reads the acts, and never stops a person, who goes straight to the choice (the act they get
names the steps that could come first, ``could_come_first``). A step an automation does asks nobody. A choice that was handed to somebody else is waited for.

Nothing is recommended without its reason, the strongest other option beside it and how many were compared. While nothing was compared, the screen says so."""
from __future__ import annotations

import shlex
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import way_in_use
from esoi.structure.intent_registry.who_writes import who_writes
from esoi.structure.library_adoption import answers_in_project as answers
from esoi.structure.library_adoption import apply_to_intent as applying
from esoi.structure.library_adoption import exact_fields as fields
from esoi.structure.library_adoption import options as choosing
from esoi.structure.library_adoption.applied import ANSWER_REASON, REASON
from esoi.structure.library_adoption.apply_in_project import Project
from esoi.structure.library_adoption.options import STEPS, Doer, Option
from esoi.terminal_text import quoted
from esoi.structure.library_adoption.screen import Piece, as_data as screen_data, plain, table

OWN = "Why (own words):"      # as whoever chose it, or wants it, said it
BEST = 3      # how many options are shown; one more is shown too when it is the only one left
QUESTION = "Which is better than the best other thing they could do now, and why?"
WHY = ("applied_solution", "reason")      # the field that why one option comes before another belongs to: a draft of it until something is chosen
FORM = {"options": [{"answer": "SOMETHING ELSE THAT COULD BE DONE", "fills": fields.fills(("application", "answer")), "words": "their words, where it came from them", "solution": "one that does it, or \"new\" as for an answer; both can be left out"}],
        "compare": [{"option": "AN OPTION, the best first", "why": "why it comes first", "fills": fields.fills(WHY)}, {"option": "THE STRONGEST OTHER", "first_if": "what would make it come first", "fills": fields.fills(WHY)}]}


def reasons(o: Option) -> List[Piece]:
    place = fields.shown(fields.exact(*WHY, o.ident))
    out = [Piece("row", fields.capital(text), place, label, column=18, indent=5) for label, text in ((OWN, o.note.get("said", "")), ("Why:", o.note.get("why", "")), ("Comes first if:", o.note.get("first_if", ""))) if text]
    if o.before:      # what became of it is no reason for it, and is kept with the choices
        became = {choosing.WRONG: "The wrong choice. ", choosing.REACHED: "Reached. "}.get(o.before["verdict"], "") + fields.capital(o.before["why"])
        out = [Piece("row", became, "", "Chosen before:", column=18, indent=5), *(p for p in out if p.label == "Comes first if:")]
    return out


def entry(n: int, o: Option, first: bool) -> List[Piece]:
    """One option with what is known of it: the first one's reason, and what would make each other one come first."""
    shown = [r for r in reasons(o) if first or r.label != "Why:"]
    return [Piece("answer", fields.capital(o.answer), fields.shown(o.place), number=str(n), indent=2, mark="Suggested" if first else ""), *(shown if not (first and any(r.label == "Why:" for r in shown)) else [r for r in shown if r.label != "Comes first if:"])]


def act(kind: str, intent_id: str, who: Doer, question: str, pieces: Sequence[Piece], command: str, after: str, **more: Any) -> Dict[str, Any]:
    text = "\n".join(plain(pieces))
    return {"kind": kind, "intent": intent_id, "how": who.how, "holder": {"type": who.type, "name": answers.OWNER_NAME if who.how == "owner" else who.said}, "question": question, "screen": screen_data(pieces), "command": command, "after": after,
            **({"limits": who.limits} if who.limits else {}), **more, "text": f"{text} `{command}`" if command else text}


def by_itself(who: Doer) -> Piece:
    return Piece("note", f"{fields.capital(who.said)} does this by itself, so nobody needs to be asked.", group=True)


def gather(project: Project, intent_id: str, record: Any, found: Sequence[Option], why: str) -> Dict[str, Any]:
    """Asked of anyone: what else could be done, with where to look."""
    who = choosing.doer(project, intent_id, 1, record.choosing.of(intent_id))
    pieces = [Piece("row", why, group=True)] if why else []
    pieces += [Piece("heading", "WHAT ELSE COULD BE DONE?"), *(p for n, o in enumerate(found, 1) for p in entry(n, o, False)),
               Piece("note", "Bring another way to do one of these, a solution of this project or of a library, or an idea nobody had yet. Compare them in the same reply.", group=True)]
    pieces += [by_itself(who)] if who.how == "run" else []
    about = [t for k, _, f, r in answers.texts_of(project, intent_id) if k in ("intent", "problem", "ideal") and f != "name" and (t := (r.get(f) or "").strip())]
    near = {c["solution"]: {k: v for k, v in c.items() if k != "solution"} for f in applying.candidates_for(about[:5], project.pool()) for c in f["candidates"]} if about else {}
    return act("gather-options", intent_id, who, "" if who.how == "run" else "\n".join(plain(pieces)), pieces, f"esoi answer {intent_id} --from FILE --apply", "the options are compared and shown", options=items(project, intent_id, record, found), why_again=why, solutions_here=near, answer_with=FORM,
               choices=[{"id": "options", "label": "More options, and how all of them compare", "command": f"esoi answer {intent_id} --from FILE --apply"}])


def compare(project: Project, intent_id: str, record: Any, found: Sequence[Option], new: Sequence[Option], chosen: Sequence[str]) -> Dict[str, Any]:
    """Asked of anyone who knows the person: which of the best comes before the strongest others. After a choice, only where what is new stands against it."""
    who = choosing.doer(project, intent_id, 3, record.choosing.of(intent_id))
    these = [o for o in found if o.ident in chosen or o in new] if chosen else list(found)
    pieces = [Piece("heading", f"COMPARE {'WHAT IS NEW WITH WHAT WAS CHOSEN' if chosen else f'THESE {len(these)} OPTIONS'}"), *(p for n, o in enumerate(found, 1) if o in these for p in entry(n, o, False)), Piece("question", QUESTION, group=True),
              Piece("note", "Give the best few in order: why the first comes first, and for each other what would make it come first. Options nobody thought of yet can be added in the same reply.")]
    pieces += [by_itself(who)] if who.how == "run" else []
    command = f"esoi answer {intent_id} --from FILE --apply"
    return act("compare-options", intent_id, who, "" if who.how == "run" else "\n".join(plain(pieces)), pieces, command, "what was chosen goes on, unless something new comes before it" if chosen else "the best few are shown, to choose from",
               options=items(project, intent_id, record, found), to_compare=[o.ident for o in these], answer_with=FORM, choices=[{"id": "compared", "label": "The best few in order, with the reasons", "command": command}])


def items(project: Project, intent_id: str, record: Any, found: Sequence[Option]) -> List[Dict[str, Any]]:
    kept = record.choosing.of(intent_id)
    return choosing.as_items(found, record.choosing.chosen(project, intent_id), (kept.get("comparison") or {}).get("order", []))


def count_said(kept: Mapping[str, Any], found: Sequence[Option], changed: str) -> str:
    """What the order rests on: nothing yet, or how many of them were compared, and whether something changed since."""
    order = [o for o in found if o.ident in (kept.get("comparison") or {}).get("order", []) and not o.before]
    if not order:
        return "Not compared with anything else yet."
    return f"Compared with each other: {len(order)} of the {len(found)}." + (f" Since then {changed}." if changed else " That was before the last choice was looked back at." if kept["comparison"].get("before") else "")


def choose(project: Project, intent_id: str, record: Any, found: Sequence[Option], why: str, person: str, by_ai: bool, first: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """The best few options and how many more there are, for whoever chooses."""
    from esoi.structure.intent_registry.place_intent import owners_of
    who, owners, kept = choosing.doer(project, intent_id, 4, record.choosing.of(intent_id)), owners_of(project.intent(intent_id)), record.choosing.of(intent_id)
    more: Dict[str, Any] = {"options": items(project, intent_id, record, found), "why_again": why, "could_come_first": list(first)}
    here = ("" if len(project.intents) == 1 else f" {intent_id}") + (f" --person {shlex.quote(person)}" if person else "")
    if who.how == "run" or (person and not who.may(person, owners, True)):
        name = who.said or " or ".join(owners)
        pieces = [Piece("heading", "WAITING FOR A CHOICE"), *table([Piece("row", fields.capital(name), label="Who chooses"), *([Piece("row", fields.capital(who.limits), label="Within")] if who.limits else [])])]
        return act("choose-option", intent_id, Doer("run" if who.how == "run" else "wait", who.names, who.type or "human", name, who.limits), "", [*pieces, *([by_itself(who)] if who.how == "run" else [])], f"esoi answer{here} --choose ID --apply" if who.how == "run" else "", "", **more)
    order = (kept.get("comparison") or {}).get("order", [])
    best = list(found) if len(found) <= BEST + 1 else list(found[:BEST])
    rest = len(found) - len(best)
    changed = record.choosing.changed(project, intent_id, record, (kept.get("comparison") or {}).get("rests") or {})
    changed = "" if changed and changed in why else changed      # said once
    pieces = [Piece("row", why)] if why else []
    pieces.append(Piece("heading", f"NEXT, OUT OF {len(found)} OPTIONS" if len(found) != 1 else "THE ONE OPTION SO FAR"))
    pieces += [p for n, o in enumerate(best, 1) for p in entry(n, o, n == 1 and o.ident in order)]
    pieces += [Piece("note", said, group=True)] if (said := count_said(kept, found, changed) if len(found) > 1 else "") and (changed or "before the last" in said or not said.endswith(f"{len(found)} of the {len(found)}.")) else []
    pieces += [Piece("row", fields.capital(who.limits), label="Choose within:", column=16, group=True)] if who.limits else []
    asks = "What will you do?"
    unclear = str(kept.get("unclear") or "")
    if unclear:      # what they typed stands behind the options, as one more of them
        more["unclear"] = unclear
        pieces += [Piece("heading", "WHICH OF THESE DO YOU MEAN?"), Piece("words", f'"{unclear}"', label="You said:", column=10), Piece("answer", f"Something new: {unclear}", number=str(len(found) + 1), indent=2)]
    if by_ai:
        pieces.append(Piece("note", f"{asks} Reply with a number, in your own words, or \"not now\"." + (f' "Show all" lists the other {rest}.' if rest else ""), group=True))
    else:
        rows = [Piece("command", f"esoi answer{here} --choose 1 --apply", label="Number 1:"), Piece("command", f"esoi answer{here} --option {quoted(unclear)} --choose {quoted(unclear)} --apply" if unclear else f'esoi answer{here} --option "YOUR OWN WORDS" --choose "YOUR OWN WORDS" --apply', label=f"Number {len(found) + 1}:" if unclear else "Something else:")]
        rows += [Piece("command", f'esoi answer{here} --choose "not now" --apply', label="Not now:")]
        rows += [Piece("command", f"esoi answer{here} --options", label=f"Show the other {rest}:")] if rest else []
        pieces += [Piece("heading", f"{asks.upper()} TO REPLY, TYPE"), *table(rows, 0)]
    command = f"esoi answer {intent_id} --from FILE --apply" if by_ai else f"esoi answer{here} --choose 1 --apply"
    picks = [{"id": o.ident, "label": fields.capital(o.answer), "command": f'esoi answer {intent_id} --choose {o.ident} --said "THEIR WORDS" --apply'} for o in found] + [{"id": "not-now", "label": "Not now", "command": f'esoi answer {intent_id} --choose "not now" --said "THEIR WORDS" --apply'}]
    return act("choose-option", intent_id, who, "\n".join(plain(pieces)), pieces, command, "only what the chosen one still needs is asked", answer_with={"said": "THEIR WORDS, AS THEY ARE", "choose": "the number, the id or their own words; several in a list; or not now, or not before YYYY-MM-DD"}, choices=picks, **more)


def decide_later(project: Project, intent_id: str, record: Any, found: Sequence[Option]) -> Dict[str, Any]:
    """They don't know which is better: how to go on without knowing, and no question until something new is there."""
    here = "" if len(project.intents) == 1 else f" {intent_id}"
    command = f"esoi answer{here} --choose NUMBER --apply"
    pieces = [Piece("heading", "YOU DON'T KNOW YET WHICH IS BETTER"), *(p for n, o in enumerate(found, 1) for p in entry(n, o, False)),
              Piece("row", "Go on with the one that is easiest to try for a short time, and note how it went. A first try shows more than thinking about it.", group=True), Piece("command", command, label="To begin with one:", group=True)]
    return act("choose-later", intent_id, choosing.doer(project, intent_id, 4, record.choosing.of(intent_id)), "\n".join(plain(pieces)), pieces, command, "only what the chosen one still needs is asked", options=items(project, intent_id, record, found),
               choices=[{"id": o.ident, "label": fields.capital(o.answer), "command": command.replace("NUMBER", str(n))} for n, o in enumerate(found, 1)])


def decide_not_now(project: Project, intent_id: str, record: Any) -> Optional[Dict[str, Any]]:
    """They said that they don't decide now: that stands, with the options, and nothing is asked before they choose or the day comes that they named."""
    from esoi.optimization.keep_metric_record import understood
    from esoi.optimization.leaderboard import left_open, noted_by_hand
    day = noted_by_hand.day_to_look(project.config, intent_id)
    if not left_open.said_not_now(project.config, intent_id) or day and str(day) <= choosing.today():
        return None
    found, here = record.choosing.options(project, intent_id, record), "" if len(project.intents) == 1 else f" {intent_id}"
    command = f"esoi answer{here} --choose NUMBER --apply"
    until = f"Nothing is asked about it before {day}: {understood.day_said_back(day)}." if day else "Nothing is asked about it until you choose."
    pieces = [Piece("heading", "NOT NOW, YOU SAID"), *(p for n, o in enumerate(found, 1) for p in entry(n, o, False)), Piece("row", until, group=True), Piece("row", "To choose one all the same:", group=True, only="plain"), Piece("command", command, label="To choose one all the same:", indent=2)]
    return act("choose-later", intent_id, choosing.doer(project, intent_id, 4, record.choosing.of(intent_id)), "\n".join(plain(pieces)), pieces, command, "only what the chosen one still needs is asked", options=items(project, intent_id, record, found), **({"until": str(day)} if day else {}),
               choices=[{"id": o.ident, "label": fields.capital(o.answer), "command": command.replace("NUMBER", str(n))} for n, o in enumerate(found, 1)])


def apply_option(project: Project, intent_id: str, one: Option, by_ai: bool) -> Dict[str, Any]:
    """An idea that was chosen and that no solution does yet: anyone says which one does it."""
    near = applying.candidates_for([one.answer], project.pool())[0]["candidates"]
    rows = [Piece("answer", fields.capital(one.answer), fields.shown(one.place), "What was chosen"), *(Piece("row", f"{fields.capital(c['name'])} ({c['solution']})", fields.shown(fields.exact("solution", "name", c["solution"])), "" if n else "May do it already") for n, c in enumerate(near))]
    pieces = [Piece("heading", "HOW IS THIS DONE?"), *table(rows), Piece("note", "Say which solution does it, or describe one that others could use too.", group=True)]
    if by_ai:
        command = f"esoi answer {intent_id} --from FILE --apply"
    else:
        here = "" if len(project.intents) == 1 else f" {intent_id}"
        rows = [Piece("command", f"esoi answer{here} --does-it {c['solution']} --apply", label=f"{fields.capital(c['name'])} does it:") for c in near[:1]]
        rows += [Piece("command", f'esoi answer{here} --does-it "WHAT IT IS FOR, FOR ANYONE" --apply', label="Something new does it:")]
        pieces += [Piece("heading", "TO REPLY, TYPE"), *table(rows, 0)]
        command = rows[0].text
    return act("apply-option", intent_id, Doer("anyone"), "\n".join(plain(pieces)), pieces, command, "what it still needs is asked", option=one.ident, items=[fields.item("What was chosen", one.answer, one.place, "", one.origin, one.words)], candidates=near,
               answer_with={"answers": [{"about": "solution", "answer": one.answer, **{k: v for k, v in answers.SHAPE["answers"][4].items() if k in ("solution", "new", "values")}}]}, choices=[{"id": "solution", "label": "The solution that does it", "command": command}])


def of_intent(project: Project, intent_id: str, record: Any, person: str = "") -> Optional[Dict[str, Any]]:
    """The act of the first step whose output is missing or no longer holds, up to the choice. None when there is nothing to choose, or the choice holds and nothing new could beat it."""
    kept_here, by_ai = record.choosing, who_writes() == "ai"
    if not kept_here.known(intent_id, project):
        return None
    if waits := decide_not_now(project, intent_id, record):
        return waits
    kept, found, chosen, why = kept_here.of(intent_id), kept_here.options(project, intent_id, record), kept_here.chosen(project, intent_id), kept_here.reopened(project, intent_id, record)
    new = kept_here.not_looked_at(intent_id, found)
    if chosen and not why:
        choice = kept.get("choice") or {}
        if choice.get("how") == "chosen":
            since = [o for o in new if o.ident not in choice.get("known", []) and o.ident not in chosen]
            if since and by_ai:
                return compare(project, intent_id, record, found, since, chosen)
            if better := kept_here.better(project, intent_id, record):
                words = {o.ident: o.answer for o in found}
                return choose(project, intent_id, record, found, f'"{fields.capital(better[0].answer)}" may be better than what you chose: "{fields.capital(words.get(chosen[0], chosen[0]))}".', person, by_ai, [])
        idea = next((o for o in found if o.ident in chosen and o.kind != "line"), None)
        return apply_option(project, intent_id, idea, by_ai) if idea else None
    to_choose = [o for o in found if o.kind != "planned"]
    if not why and len(to_choose) < 2:
        return None
    missing = []
    gathered = kept.get("gathered") or {}
    if why and (not gathered or gathered.get("used") or kept_here.changed(project, intent_id, record, gathered.get("rests") or {})):
        missing.append(gather(project, intent_id, record, found, why))
    if len([o for o in found if not o.before]) > 1 and (new or not kept.get("comparison") or kept_here.changed(project, intent_id, record, kept["comparison"].get("rests") or {})):
        missing.append(compare(project, intent_id, record, found, new, []))
    if missing and (by_ai or person in choosing.doer(project, intent_id, choosing.STEP_OF[missing[0]["kind"]]).names):      # a person is stopped for it only when it was handed to them
        return missing[0]
    if kept.get("undecided") and not by_ai:
        return decide_later(project, intent_id, record, found)
    return choose(project, intent_id, record, found, why, person, by_ai, missing)


def mention(project: Project, intent_id: str, record: Any) -> List[Piece]:
    """One line on an option that comes before what they said they would do, until it was shown once."""
    choice = record.choosing.of(intent_id).get("choice") or {}
    found = record.choosing.better(project, intent_id, record) if choice.get("how") == "said" and record.choosing.known(intent_id, project) else []
    return [Piece("note", f"Maybe better: {fields.capital(found[0].answer)}. {fields.capital(found[0].note.get('why') or 'It came first when they were compared')}. Say so if you want it instead.", fields.shown(fields.exact(*WHY, found[0].place["id"])), group=True)] if found else []


def still_right(project: Project, intent_id: str, record: Any) -> List[Piece]:
    """One line that asks whether a choice is still right after something it rests on was reworded. The choice goes on meanwhile."""
    texts = [f'"{fields.capital(t)}"' for t in record.choosing.reworded(project, intent_id, record).values()] if record.choosing.known(intent_id, project) else []
    here = "" if len(project.intents) == 1 else f" {intent_id}"
    how = "" if who_writes() == "ai" else f' If not: esoi answer{here} --again "WHY" --apply'
    return [Piece("note", f"You changed the wording of {' and '.join(texts)}. Is your choice still right?{how}", group=True)] if texts else []


def asking(project: Project, intent_id: str, record: Any, found: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """What is shown next, with the question whether the choice is still right where something it rests on was reworded."""
    if found and found.get("question") and (asks := still_right(project, intent_id, record)):
        found = {**found, "screen": [*found["screen"], *screen_data(asks)], "question": f"{found['question']}\n\n{asks[0].text}", "still_right": sorted(record.choosing.reworded(project, intent_id, record))}
    return found


def with_mention(project: Project, intent_id: str, record: Any, found: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    found = asking(project, intent_id, record, found)
    if found and (more := mention(project, intent_id, record)):
        found = {**found, "screen": [*found["screen"], *screen_data(more)], "question": f"{found['question']}\n\n{more[0].text}", "mentions": [o.ident for o in record.choosing.better(project, intent_id, record)[:1]]}
    return found


def for_somebody_else(project: Project, intent_id: str, person: str, found: Dict[str, Any]) -> Dict[str, Any]:
    """The answers that wait for a yes, as somebody sees them whose yes it isn't: who is waited for, and nothing to answer."""
    from esoi.structure.intent_registry.place_intent import owners_of
    owners, who = owners_of(project.intent(intent_id)), choosing.doer(project, intent_id, 5)
    if not person or not owners or who.may(person, owners, True):
        return found
    name = " or ".join(owners) if who.how == "owner" else who.said
    pieces = [Piece("heading", "WAITING FOR A YES"), *table([Piece("row", fields.capital(name), label="Who checks the answers")])]
    return {**found, "how": "wait", "question": "", "command": "", "choices": [], "screen": screen_data(pieces), "text": "\n".join(plain(pieces)), "holder": {"type": "human", "name": name}, "after": ""}


def every_option(project: Project, intent_id: str, record: Any, line: str = "") -> Tuple[List[Piece], List[Dict[str, Any]]]:
    """All options of an intent, or all ways to do one ``line``, with what is known of each."""
    if line:
        return every_way(project, intent_id, record, line)
    found, chosen, kept = record.choosing.options(project, intent_id, record), record.choosing.chosen(project, intent_id), record.choosing.of(intent_id)
    order = (kept.get("comparison") or {}).get("order", [])
    pieces: List[Piece] = [Piece("heading", f"ALL {len(found)} OPTIONS" if len(found) != 1 else "THE ONE OPTION SO FAR")]
    for n, o in enumerate(found, 1):
        said = reasons(o) or ([] if o.ident in order else [Piece("row", "Not compared yet", label="How it compares:", column=18, indent=5)])
        when = (kept.get("choice") or {}).get("when")
        pieces += [Piece("answer", fields.capital(o.answer), fields.shown(o.place), number=str(n), indent=2, group=n > 1), *([Piece("row", fields.capital(choosing.day(when)) if when else "Yes", label="Chosen:", column=18, indent=5)] if o.ident in chosen else []), *said,
                   *([Piece("row", fields.capital(o.answer_reason), fields.shown(fields.exact("application", "reason", o.ident)), "Why this answer:", column=18, indent=5)] if o.answer_reason else [])]
    return pieces, items(project, intent_id, record, found)


def every_way(project: Project, intent_id: str, record: Any, line: str) -> Tuple[List[Piece], List[Dict[str, Any]]]:
    from esoi.structure.library_adoption import carry_out
    one = next((a for a in answers.readable(project, intent_id) if a.row["applied_id"] == line), None)
    if one is None:
        raise answers.NotThere(f"{line!r} is not a line of {intent_id}: {', '.join(str(r['applied_id']) for r in project.rows_of(intent_id)) or 'there is none yet'}")
    own = answers.own_solution(project, one)
    now = way_in_use.way_in_use(project.config, project.loaded, own["solution_id"]) if own else way_in_use.WayInUse("")
    ways, away = list(now.title.items()), record.choosing.of(intent_id).get("ways", {})      # an earlier version kept there what was set aside
    handed = carry_out.use(project, one, 0, record)
    using, unchosen = {w["id"]: w for w in handed["ways"]}, any(i["label"] == carry_out.UNCHOSEN for i in handed["items"])
    pieces, out = [Piece("heading", f"ALL {len(ways)} WAYS TO DO IT" if len(ways) != 1 else "THE ONE WAY SO FAR"), Piece("group", fields.capital(answers.short_line(one)))], []
    for n, (key, words) in enumerate(ways, 1):
        place = fields.exact("implementation", "description", f"{own['solution_id']}:{key}")
        spec = next((i for i in project.loaded.implementations if i.get("implementation_id") == place["id"]), {})
        gone = {"when": spec["archived"][:10], "why": now.ended[key]} if key in now.ended else away.get(f"{line}:{key}", {})
        rows = [("In use:", "" if key != next(iter(using), "") else "Nobody has chosen yet" if unchosen else "It comes first now", ""), ("Last time:", (using.get(key) or {}).get("last", ""), ""), ("Set aside:", choosing.day(gone["when"]) if gone else "", ""),
                *((f"{fields.named(f)}:", " ".join((spec.get(f) or "").split()), fields.shown(fields.exact("implementation", f, place["id"]))) for f in ("advantages", "disadvantages"))]
        pieces += [Piece("answer", fields.capital(answers.filled(one, words)), fields.shown(place), number=str(n), indent=2, group=n > 1),
                   *(Piece("row", fields.capital(text), field, label, column=18, indent=5) for label, text, field in rows if text)]
        out.append(fields.item("Way", words, place, line, id=f"{line}:{key}", number=n, kind="way", **({"set_aside": gone} if gone else {}), **{f: spec[f] for f in ("advantages", "disadvantages") if (spec.get(f) or "").strip()}))
    return pieces, out


__all__ = ["BEST", "STEPS", "asking", "compare", "every_option", "gather", "of_intent", "with_mention"]
