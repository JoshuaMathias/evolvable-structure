"""What ``esoi next`` asks and offers for the solutions an intent applies, and of whom.

The order is what lets something be done soonest: what was understood is shown to the intent's owner together, with what is still open (``answers_in_project.next_act``); then what one line still needs is asked;
then the operator is handed the line that comes first, with its usage notes and what to provide this time; then how it went is asked, and what didn't work is looked at before it is done again. The owner
decides what is wanted. The operator provides the inputs: one who is required is waited for, an automation is run and nobody is asked, and where no operator is named anyone can do it."""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_standing, tiers, way_in_use
from esoi.structure.intent_registry import operators
from esoi.structure.intent_registry.who_writes import who_writes
from esoi.structure.library_adoption import answers_in_project as answers
from esoi.structure.library_adoption import choose_screen
from esoi.structure.library_adoption import confirm_screen
from esoi.structure.library_adoption import exact_fields as fields
from esoi.structure.library_adoption import options
from esoi.structure.library_adoption.screen import Piece, as_data as screen_data, plain, table
from esoi.structure.library_adoption.apply_in_project import LEVELS, YOURS, Project, answer_command
from esoi.structure.library_adoption.apply_to_intent import ANSWER, Application
from esoi.structure.library_adoption.take_answers import plain as words_alone

SAID = {"pass": "it worked", "in-between": "it went in between", "fail": "it didn't work"}
OWNER = {"type": "human", "name": "the intent's owner"}


def of_intent(config: Any, loaded: Any, intent_id: str, person: str = "", use_now: bool = True, alone: bool = False) -> Optional[Dict[str, Any]]:
    """The act of an intent that applies solutions: what its owner is shown and asked, then what is carried out (unless ``use_now`` is false). None when it applies none, or nothing of it waits.
    ``alone``: a person answers at a terminal with nobody to fill in the rest, so what the chosen thing still needs is asked first (``still_needs``)."""
    project, record = Project(config, loaded), answers.Record(config, person)
    if intent_id not in project.intents:
        return None

    def open_now(act: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:      # what somebody passed over today waits, and the next thing comes
        return act if act and (act["kind"] == "carry-out" or not left_open.put_off(config, intent_id, act["kind"])) else None
    if said := said_and_unread(project, intent_id):
        return said
    if (act := open_now(choose_screen.of_intent(project, intent_id, record, person))) is not None:      # what to do is chosen before anything is asked about it
        return stepped(choose_screen.asking(project, intent_id, record, act))
    if shown := open_now(answers.next_act(config, loaded, intent_id, person)):
        shown = choose_screen.for_somebody_else(project, intent_id, person, shown)
        return stepped(shown if not shown["question"] else choose_screen.with_mention(project, intent_id, record, shown))
    if not any(r.get("intent_id") == intent_id for r in loaded.applied):
        return None
    act = open_now(asked(project, intent_id, person)) or (open_now(look_back(project, intent_id, person)) if use_now else None)
    if not act and use_now:
        act = carry_out_act(config, loaded, intent_id, person)
        if act and alone and act["kind"] == "carry-out" and (needs := still_needs(project, intent_id, act["applied_id"])):
            return needs
    return stepped(act if act and "screen" not in act else choose_screen.with_mention(project, intent_id, record, act))


def said_and_unread(project: Project, intent_id: str) -> Optional[Dict[str, Any]]:
    """The question what somebody's words about something that was done mean, where no result holds them yet."""
    from esoi.optimization.leaderboard import noted_standing
    for one in answers.readable(project, intent_id):
        ident, own = str(one.row["applied_id"]), answers.own_solution(project, one)
        ways = dict(answers.ways_of(project, own["solution_id"])) if own else {}
        owner = own["solution_id"] if ways else intent_id
        if found := left_open.waiting(project.config, owner, list(ways) or [ident]):
            return left_open.act(found, ways or {ident: answers.short_line(one)}, noted_standing.words_of((noted_standing.metrics_of(project.loaded, owner) or [{}])[0]) if ways else "", f"{intent_id} {ident}{f':{found.way}' if ways else ''}", takes(project, one))
    return None


def takes(project: Project, one: Application) -> str:
    """What says how this line went: a number, or whether it worked, as its earlier results do; blank where nothing says it yet."""
    from esoi.optimization.leaderboard import noted_standing
    own = answers.own_solution(project, one)
    if own and answers.ways_of(project, own["solution_id"]):
        return noted_standing.takes_now(project.config, project.loaded, own["solution_id"])
    earlier = noted_by_hand.tries(project.config, str(one.row["applied_id"]))
    return next((t.result.kind for t in earlier if t.result.kind), "")


def still_needs(project: Project, intent_id: str, applied_id: str) -> Optional[Dict[str, Any]]:
    """What is asked about the thing that was chosen before it is done the first time: how to tell that it works, and what must not happen. Nothing of what only a comparison of ways needs."""
    from esoi.optimization.keep_metric_record import specify_acts
    one = next((a for a in answers.readable(project, intent_id) if str(a.row["applied_id"]) == applied_id), None)
    own = answers.own_solution(project, one) if one else None
    if own is None:
        return None
    return (None if answers.sign_of(project, one) or left_open.left(project.config, own["solution_id"], "metric") else specify_acts.form_metric_act(project.config, project.loaded, own)) or specify_acts.question_before_trying(project.config, own["solution_id"], ("never",))


def stepped(act: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """The act with the step it belongs to, of the seven (``options.STEPS``)."""
    step = options.STEPS[options.STEP_OF[act["kind"]]] if act and act["kind"] in options.STEP_OF else None
    return {**act, "step": {"number": step.number, "name": step.name}} if act and step else act


def asked(project: Project, intent_id: str, person: str = "") -> Optional[Dict[str, Any]]:
    """What the first line that isn't settled still needs, asked in the words of its solution's question."""
    record = answers.Record(project.config, person)
    going = {str(a.row["applied_id"]) for a in answers.ready(project, intent_id, record)} | options.held_back(project, intent_id, record)
    found = [a for a in answers.lines_of(project, intent_id) if a.waits_for == ANSWER and a.row["applied_id"] not in going]
    if not found:
        return None
    one = found[0]
    ident = str(one.row["applied_id"])
    places = [fields.exact("application", "arguments", ident, c.name) for c in one.open]
    numbers = confirm_screen.numbers(project, intent_id, record)
    pieces = confirm_screen.questions(project, intent_id, record, numbers, ident, "TO DECIDE BY WHOEVER CARRIES IT OUT" if one.for_ai else "") or [
        Piece("heading", confirm_screen.ANSWER_THIS[0]), *confirm_screen.entry("", one.question or f"What does {one.name} take here?", fields.shown(fields.exact("application", "answer", ident)), [])]
    question = "\n".join(plain(pieces))
    command, left = answer_command(one, intent_id), len(found) - 1
    return {"kind": "answer-application-question", "intent": intent_id, "applied_id": one.row["applied_id"], "applies": one.row["origin"], "question": question, "screen": screen_data(pieces), "command": command,
            "holder": {"type": "", "name": "whoever carries it out"} if one.for_ai else OWNER, "after": f"the same for {left} more" if left else "carrying it out", "text": f"{question} `{command}` ({LEVELS})",
            "items": [fields.item(c.name.replace("_", " "), "", place, ident, question=c.description, options=c.options) for c, place in zip(one.open, places)] or
            [fields.item("what they answer", "", fields.exact("application", "answer", ident), ident)]}


def certainty_of(one: Application) -> float:
    from esoi.structure.library_adoption.applied import use_record_of
    found = use_record_of(one.row)["certainty"]
    return 0.9 if found is None else found      # said without a doubt, and not called decided


def recipient(one: Application, types: Sequence[str]) -> Dict[str, Any]:
    """Who is handed it: ``how`` is ``wait`` (only they can), ``run`` (a machine does it and nobody is asked) or ``anyone``."""
    text = one.said("operator")
    try:
        named = [o for group in operators.groups(operators.parse(text, types)) for o in group]
    except operators.OperatorError:
        named = []
    needed = [o for o in named if o.required]
    how = "wait" if needed else "run" if named and all(o.type == "automation" for o in named) else "anyone"
    return {"how": how, "names": operators.in_words(text, types), "type": (needed or named)[0].type if named else ""}


def learned(project: Project, one: Application) -> List[str]:
    """What was learned about the solution while it was used here."""
    from esoi.understanding.solution_consideration import knowledge
    own = answers.own_solution(project, one)
    folder = project.folder(str(one.row["intent_id"])) if own is None else project.folder(own["intent_id"])
    from esoi.structure.intent_registry.tables import ids, read_csv
    rows = read_csv(folder / knowledge.FILE) if (folder / knowledge.FILE).is_file() else []
    mine = [r for r in rows if r.get("kind") == "lesson" and (r.get("status") or "active") == "active" and
            (own["solution_id"] in ids(r.get("solution_ids", "")) and r.get("context") in (None, "", one.row["applied_id"]) if own else r.get("context") == one.row["applied_id"])]
    never = []
    for claim in (r["claim"] for r in mine if r["claim"].startswith(answers.NEVER)):
        never += [claim] if claim.removeprefix(answers.NEVER) not in " ".join(never) else []
    if own and (said := noted_by_hand.answers(project.config, own["solution_id"]).get("never", "")):      # as they answered it when they were asked, which holds what was learned too
        never = [f"{answers.NEVER}{said}"] + [claim for claim in never if claim.removeprefix(answers.NEVER).rstrip(".") not in said]
    return never + [r["claim"] for r in mine if not r["claim"].startswith(answers.NEVER)][-3:]


def in_order(project: Project, now: way_in_use.WayInUse, applied_id: str, ways: Sequence[Tuple[str, str]], record: answers.Record, all_seen: bool = False) -> List[Tuple[str, str, str]]:
    """``(key, words, how it went last)`` of each way the owner has not still to see and that isn't stopped by a crossed line, the one to use now first: of those in use the one with the fewest tries, then one that worked, then one nobody tried,
    then those with a number and those that failed, the longest ago first."""
    ways = [(k, w) for k, w in ways if k not in now.finished and (k in now.using or k not in now.stopped)]
    went = {way: (n, {True: "worked", False: "didn't work"}.get(noted_by_hand.went_well(tries[-1], now.better), tries[-1].said)) for n, (way, tries) in enumerate(now.tries.items())}
    kept = next((k for k in record.choosing.all.values() if applied_id in k.get("lines", [])), {})
    away, order = kept.get("ways", {}), kept.get("ways_order", {}).get(applied_id, [])      # what was set aside, and how the ways compared
    found = [(k, w, went[k][1] if k in went else "") for k, w in ways if (all_seen or record.of(applied_id, f"way {k}").get("seen", True)) and f"{applied_id}:{k}" not in away]
    place = lambda k: order.index(f"{applied_id}:{k}") if f"{applied_id}:{k}" in order else len(order)      # noqa: E731
    return sorted(found, key=lambda f: (f[0] not in now.using, len(now.tries.get(f[0], ())) if now.beside and f[0] in now.using else 0, {"worked": 0, "": 1, "didn't work": 3}.get(f[2], 2), went[f[0]][0] if f[2] not in ("", "worked") else place(f[0])))


def values_to_say(one: Application) -> List[Tuple[str, str]]:
    """``(name, words)`` of the values that say more than the line does; a tier is said by what it shows."""
    line = answers.short_line(one)
    return [(c.name, tiers.in_plain_words(c.value) if c.name.endswith("tier") else c.shown()) for c in one.choices if c.held and (c.name.endswith("tier") or (one.answer and answers.adds(c.shown(), line)))]


def last_time(project: Project, one: Application, now: way_in_use.WayInUse, way: str) -> str:
    """What was said last about how this went: of a line with ways, about the one that is handed over and no other."""
    ident = str(one.row["applied_id"])
    tries, said = (now.tries.get(way, ()), now.said.get(way, ())) if way else (noted_by_hand.tries(project.config, ident), left_open.in_their_words(project.config, str(one.row["intent_id"])).get(ident, ()))
    return way_in_use.went_last(tries, said).removeprefix(way_in_use.LAST)


def use(project: Project, one: Application, tried: int, record: answers.Record, kept: Sequence[str] = ()) -> Dict[str, Any]:
    """One line as whoever carries it out needs it: how, with what, what to provide this time, what was learned, and how to tell that it worked."""
    own = answers.own_solution(project, one)
    ident = str(one.row["applied_id"])
    now = way_in_use.way_in_use(project.config, project.loaded, own["solution_id"]) if own else way_in_use.WayInUse("")
    ways = in_order(project, now, ident, answers.ways_of(project, own["solution_id"]), record, ident in kept) if own else []
    alone = not any(r["origin"] == one.row["origin"] and r["applied_id"] != ident for r in project.rows_of(str(one.row["intent_id"])))
    chosen = "" if now.use and alone and own["intent_id"] == one.row["intent_id"] else str(one.row.get("implementation_id") or "").split(":", 1)[-1]      # what this use of it chose, where the solution itself has none
    ways = [w for w in ways if w[0] == chosen] or ways
    solution, metric, who = answers.solution_id_of(one), answers.metric_of(project, one), recipient(one, project.config.operator_types)
    last = last_time(project, one, now, ways[0][0] if ways else "")
    failed = [w for _, w, went in ways[1:] if went == "didn't work"]
    way = f"{solution}:{ways[0][0]}" if ways else ""
    items = [fields.item("Who does it", one.said("operator"), answers.who_field(one), ident), fields.item("Applies", one.name, fields.exact("solution", "name", solution), ident),
             fields.item("To do", answers.short_line(one), fields.exact("application", "answer", ident), ident)]
    items += [fields.result("Last time", last, metric, ident)] if last else []
    if certainty_of(one) < 0.5:
        items.append(fields.item("Certainty", confirm_screen.sureness(one.row.get("certainty"), record.of(ident, "").get("certainty_words", "")), fields.exact("application", "certainty", ident), ident))
    items += [fields.item("Enough proof" if name.endswith("tier") else name.replace("_", " "), words, fields.exact("application", "arguments", ident, name), ident) for name, words in values_to_say(one)]
    items += [fields.item("How", answers.filled(one, ways[0][1]), fields.exact("implementation", "description", way), ident, before=[answers.filled(one, w) for w in failed], also_fills=[fields.exact("implementation", "name", way)])] if ways else []
    if len(left := [answers.filled(one, w) for _, w, went in ways if went != "didn't work"]) > 1 and not now.using and ways[0][0] != chosen and ways[0][2] != "worked":
        items.append(fields.item(UNCHOSEN, f"Nobody has chosen a way yet. Which one: {'; '.join(left)}?", fields.exact("applied_solution", "implementation", ident), ident))
    items += [fields.item("Beside it", answers.filled(one, w), fields.exact("implementation", "description", f"{solution}:{k}"), ident) for k, w, _ in ways[1:] if now.beside and k in now.using]
    if now.open and ways and ways[0][0] == now.use:      # the question was passed over for today, and this way is not the better one
        items.append(fields.result("Still to decide", f"The results propose {now.named(now.proposed)}", metric, ident))
    items += [fields.item("What to know about it", one.said("usage_notes"), fields.exact("solution", "usage_notes", solution), ident)] if one.said("usage_notes") else []
    items += [fields.item("To know this time", i.description or i.name.replace("_", " "), fields.exact("solution", "inputs", solution, i.name), ident) for i in one.inputs]
    items += [fields.item("Must not happen" if c.startswith(answers.NEVER) else "Learned before", c.removeprefix(answers.NEVER), fields.exact("solution", "knowledge", solution), ident) for c in learned(project, one)]
    tells = answers.sign_of(project, one)
    items += [fields.item("How to tell", answers.filled(one, tells), answers.places_of(project, str(one.row["intent_id"]), ident, "works when")[0], ident)] if tells else []
    return {"applied_as": ident, "line": answers.short_line(one), "solution": one.name, "operator": who, "ways": [{"id": k, "how": w, "last": went} for k, w, went in ways], "tried": tried, "items": items}


UNCHOSEN = "Still to choose"
FOR_GOOD = "If it is done, and nothing more of it is left to do:"
LABELS = {"Who does it": "Who does it", "Applies": "Solution it applies", "To do": "What to do", "How": "How to do it", "To know this time": "Find out this time", "Beside it": "Also done, beside it"}
WHO = {"wait": "{who}. Only they can do it, so wait for them", "run": "{who}. It does this by itself, so nobody needs to be asked", "anyone": "{who}"}


def screen_of(found: Dict[str, Any], others: int = 0) -> List[Piece]:
    """The line as it is handed over: what to do, who does it, and everything about it, each behind a label and with the field it comes from; then how to say how it went."""
    items = {i["label"]: i for i in found["items"]}
    first, tells = ("To do", "Who does it", "Applies"), items.get("How to tell")
    rows: List[Piece] = []
    same = words_alone(items["Applies"]["value"]) == words_alone(items["To do"]["value"])      # a solution of its own, said once
    for i in [items[n] for n in first if n != "Applies" or not same] + [i for i in found["items"] if i["label"] not in (*first, "How to tell")]:
        text = WHO[found["operator"]["how"]].format(who=fields.capital(found["operator"]["names"] or "Anyone")) if i["label"] == "Who does it" else fields.capital(i["value"])
        rows.append(Piece("answer" if i["label"] == "To do" else "row", text, f"[Result of {fields.shown(i['result_of']).strip('[]')}]" if "result_of" in i else fields.shown(i["field"]), "One way to do it" if i["label"] == "How" and UNCHOSEN in items else fields.capital(LABELS.get(i["label"], i["label"]))))
        rows += [Piece("row", fields.capital(w), label="Didn't work before") for w in i.get("before", [])]
    out = [Piece("heading", "IF YOU DO IT AGAIN" if "Last time" in items else f"TO {'TRY OUT' if 'Certainty' in items else 'DO'} NOW"), *table(rows), Piece("heading", "AFTERWARDS, SAY HOW IT WENT")]
    after = [Piece("row", fields.capital(tells["value"]), fields.shown(tells["field"]), "How to tell that it works")] if tells else []
    after += [Piece("row", f"Say so and why: {'another option is' if others == 1 else f'{others} other options are'} kept", label="If it was the wrong choice")] if others else []
    return out + table(after)


def elsewhere(config: Any, project: Project, intent_id: str, person: str) -> List[Piece]:
    """The other intents where something waits for the owner, so that it isn't missed."""
    waiting = [i for i in project.intents if i != intent_id and answers.next_act(config, project.loaded, i, person)]
    return [Piece("row", f"{fields.capital(project.intent(i).row.get('name') or i)} (esoi next {i})", label="Needs its owner's yes") for i in waiting]


def carry_out_act(config: Any, loaded: Any, intent_id: str, person: str = "") -> Optional[Dict[str, Any]]:
    """The line to carry out now, handed to its operator: of those with nothing open, the one tried least, in the order they were given. The rest is named."""
    project = Project(config, loaded)
    record = answers.Record(config, person)
    ready = answers.ready(project, intent_id, record)
    if not ready:
        return None
    done = {i for i in (str(a.row["applied_id"]) for a in ready) if any(said == i for _, said, _ in noted_by_hand.said_about(config, intent_id, "done"))}
    done |= {str(a.row["applied_id"]) for a in ready if (mine := answers.own_solution(project, a)) and way_in_use.way_in_use(config, loaded, mine["solution_id"]).all_finished}
    if all(str(a.row["applied_id"]) in done for a in ready):
        return all_done(project, intent_id, ready, record)
    ready = [a for a in ready if str(a.row["applied_id"]) not in done]
    own = {str(a.row["applied_id"]): (answers.own_solution(project, a) or {}).get("solution_id", "") for a in ready}
    for solution in filter(None, own.values()):
        if (stopped := way_in_use.way_in_use(config, loaded, solution).nothing_left()) and not left_open.put_off(config, solution, "another way"):
            return stopped
    tried = {i: max(sum(o["id"] == i for o in record.outcomes), len(noted_by_hand.tries(config, i)), len(noted_by_hand.tries(config, solution)) if solution else 0) for i, solution in own.items()}
    later = {str(a.row["applied_id"]): {"solution_id": own[str(a.row["applied_id"])], "name": answers.short_line(a)} for a in ready if own[str(a.row["applied_id"])] and way_in_use.way_in_use(config, loaded, own[str(a.row["applied_id"])]).waits}
    ready = [a for a in ready if str(a.row["applied_id"]) not in later]
    if not ready:      # everything has a day to look at it that is still to come
        from esoi.optimization.keep_metric_record import specify_acts
        return specify_acts.nothing_until_act(config, loaded, list(later.values())) or specify_acts.undecided_until_act(config, loaded, list(later.values()))
    ready.sort(key=lambda a: (tried[str(a.row["applied_id"])], certainty_of(a) < 0.5))      # in the order they were given, what is only an idea last
    uses = [use(project, a, tried[str(a.row["applied_id"])], record) for a in ready]
    first, rest = uses[0], uses[1:]
    ideas = [u for u in rest if any(i["label"] == "Certainty" for i in u["items"])]
    also = [Piece("row", fields.capital(u["line"]), fields.shown(u["items"][2]["field"]), "" if n else label) for label, found in (("Ready to be done", [u for u in rest if u not in ideas]), ("Ready to be tried out", ideas)) for n, u in enumerate(found)] + elsewhere(config, project, intent_id, person)
    others = [o for o in record.choosing.options(project, intent_id, record) if o.ident not in record.choosing.chosen(project, intent_id) and not o.before] if record.choosing.known(intent_id, project) else []
    solution = own[first["applied_as"]]
    before = bool(tried[first["applied_as"]]) or any(i["label"] == "Last time" for i in first["items"])
    finished = (f"{solution} \"done: {first['ways'][0]['id']}\"" if solution and len(first["ways"]) > 1 else f"{intent_id} \"done: {first['applied_as']}\"") if before else ""
    finished = f"esoi answer {finished} --apply" if finished else ""
    also_waiting = ([Piece("heading", "ALSO WAITING"), *table(also)] if also else [])
    counted = takes(project, next(a for a in ready if str(a.row["applied_id"]) == first["applied_as"]))
    result = noted_standing.result_blank(config, loaded, own[first["applied_as"]], counted) if own[first["applied_as"]] else "NUMBER" if counted == noted_by_hand.NUMBER else "pass" if (earlier := noted_by_hand.tries(config, first["applied_as"])) and all(noted_by_hand.says_how_it_went(t.said) for t in earlier) else "RESULT"
    choose = f"esoi answer {intent_id} --choose \"{first['applied_as']}:THE WAY YOU CHOOSE\" --apply" if any(i["label"] == UNCHOSEN for i in first["items"]) else ""
    if choose or who_writes() == "ai":      # where nobody chose, the way is named, so that no result is noted for another
        command = f'esoi answer {intent_id} --went {first["applied_as"]}{":" + first["ways"][0]["id"] if len(first["ways"]) > 1 else ""}={result} --said "WHAT HAPPENED" --apply'
    else:      # the simplest: it is about the line that was just handed over
        command = f'esoi answer{"" if len(project.intents) == 1 else " " + intent_id} --went {result} --said "WHAT HAPPENED" --apply'
    more = [piece for label, line in (("To choose a way:", choose), (FOR_GOOD, finished)) if line for piece in (Piece("row", label, group=True, only="plain"), Piece("command", line, label=label, indent=2))]
    done_for_good = [Piece("command", command, indent=2, group=True), *more] if more else []
    pieces = screen_of(first, len(others)) + done_for_good + also_waiting
    question = "\n".join(plain(pieces))
    asked = {**(left_open.next_result(config, loaded, solution, [w["id"] for w in first["ways"]]) if solution and first["ways"] else {}), "left_today": left_today(project, intent_id, first)}
    return {"kind": "carry-out", "intent": intent_id, "applied_id": first["applied_as"], **asked, "question": question, "screen": screen_data(pieces), "command": command, "holder": {"type": first["operator"]["type"], "name": first["operator"]["names"] or "whoever does it"},
            "done_before": before, "finished": finished, "uses": uses, "items": [i for u in uses for i in u["items"]], "after": "the next one; or, when it didn't work (`fail`), what to change" if result != "NUMBER" else "the next one", "text": f"{question} `{command}`"}


def all_done(project: Project, intent_id: str, found: Sequence[Application], record: answers.Record) -> Dict[str, Any]:
    """Everything that was chosen is done for good: what became of it, and how something new begins."""
    last = {}
    for a in found:
        own = answers.own_solution(project, a)
        now = way_in_use.way_in_use(project.config, project.loaded, own["solution_id"]) if own else way_in_use.WayInUse("")
        way = now.use or next(iter(reversed(now.finished)), "") or next(iter(reversed(now.tries)), "")
        last[str(a.row["applied_id"])] = last_time(project, a, now, way)
    rows = [Piece("answer", fields.capital(answers.short_line(a)), label="" if n else "Done") for n, a in enumerate(found)]
    rows += [Piece("row", fields.capital(o), label="How it went") for a in found if (o := last.get(str(a.row["applied_id"])))]
    command = f'esoi answer{"" if len(project.intents) == 1 else " " + intent_id} --again "WHAT CHANGED" --apply'
    pieces = [Piece("heading", "NOTHING IS LEFT TO DO"), *table(rows), Piece("row", "If something changes, choose again:", group=True)]
    question = "\n".join(plain(pieces))
    return {"kind": "all-done", "intent": intent_id, "question": question, "screen": screen_data(pieces), "command": command, "holder": {"type": "", "name": ""}, "after": "", "text": f"{question} `{command}`"}


def left_today(project: Project, intent_id: str, used: Dict[str, Any]) -> bool:
    """Whether somebody said today that they don't know how this went, so that they aren't asked again."""
    if left_open.put_off(project.config, intent_id, left_open.WENT):
        return True
    one = next(a for a in answers.readable(project, intent_id) if str(a.row["applied_id"]) == used["applied_as"])
    own, ways = answers.own_solution(project, one), [w["id"] for w in used["ways"]]
    return left_open.left_today(project.config, own["solution_id"] if own and ways else intent_id, ways or [used["applied_as"]])


def look_back(project: Project, intent_id: str, person: str = "") -> Optional[Dict[str, Any]]:
    """What didn't work and hasn't been looked at: what follows from it is worked out first, and the owner is asked only when something they chose would change."""
    record = answers.Record(project.config, person)
    mine = {str(a.row["applied_id"]): a for a in answers.readable(project, intent_id)}

    def goes_on(line: Application, way: str) -> bool:
        """Whether what didn't work is still what they do: with another way chosen since, it is answered."""
        own = answers.own_solution(project, line)
        now = way_in_use.way_in_use(project.config, project.loaded, own["solution_id"]) if own and way else None
        return now is None or way in (now.using or now.there)
    last = next((o for o in reversed(record.outcomes) if not o["looked"] and o["id"] in mine and goes_on(mine[o["id"]], o.get("way", ""))), None)
    if last is None:
        return None
    one = mine[last["id"]]
    solution, metric = answers.solution_id_of(one), answers.metric_of(project, one)
    items = [fields.result("How it went", SAID.get(last["result"].lower(), last["result"]), metric, last["id"], last["words"]), fields.item("To do", answers.short_line(one), fields.exact("application", "answer", last["id"]), last["id"])]
    values = [fields.item(c.name.replace("_", " "), c.shown(), fields.exact("application", "arguments", last["id"], c.name), last["id"]) for c in one.choices if c.held]
    open_now = [fields.item("Another way to do it", "", fields.exact("implementation", "name", solution), last["id"], also_fills=[fields.exact("implementation", "description", solution)]),
                fields.item("Something to know next time", "", fields.exact("solution", "knowledge", solution), last["id"])]
    own = answers.own_solution(project, one)
    way = next((w for k, w in answers.ways_of(project, own["solution_id"]) if k == last.get("way")), "") if own else ""
    pieces = [Piece("heading", "THIS DIDN'T WORK"), *table([Piece("answer", fields.capital(answers.short_line(one)), fields.shown(items[1]["field"]), "What was done"),
                                                           *([Piece("words", f'"{last["words"]}"', f"[Result of {fields.shown(items[0]['result_of']).strip('[]')}]", "What happened")] if last["words"] else [])]),
              Piece("heading", "WHAT SHOULD CHANGE?"), *table([*(Piece("row", f"Now: {fields.capital(i['value'])}", fields.shown(i["field"]), f"Another value for {i['label']}?", short=fields.capital(i["label"])) for i in values),
                                                               Piece("row", f"Now: {fields.capital(answers.filled(one, way))}" if way else "Nothing yet", fields.shown(open_now[0]["also_fills"][0]), "Another way to do it?", short="Way to do it"),
                                                               Piece("row", f"Now: {'; '.join(fields.capital(k) for k in known)}" if (known := learned(project, one)) else "Nothing yet", fields.shown(open_now[1]["field"]), "Something to know next time?", short="To know next time")])]
    kept = record.choosing.known(intent_id, project)
    others = [o for o in record.choosing.options(project, intent_id, record) if o.ident != last["id"] and not o.before] if kept else []
    here = "" if len(project.intents) == 1 else f" {intent_id}"
    if kept:
        pieces += [Piece("heading", "WAS IT THE RIGHT CHOICE?"), *table([Piece("row", "Do it again with a change from above", label="Yes"),
                                                                         Piece("row", f"{'What else could be done is looked for' if not others else 'The other option comes back' if len(others) == 1 else f'The other {len(others)} options come back'}", label="No")])]
    if who_writes() == "ai":
        pieces.append(Piece("note", "Work it out from what happened. What its owner chose stays until they say otherwise: a suggestion to change it is shown to them.", group=True))
        command = f"esoi answer {intent_id} --from FILE --apply"
    else:
        command = f'esoi answer{here} --learned "{YOURS}" --apply'
        pieces += [Piece("command", f'esoi answer{here} --wrong "WHY" --apply', label="The wrong choice:", column=19, group=True), Piece("command", command, label="Learned:", column=19)] if kept else []
    question = "\n".join(plain(pieces))
    return {"kind": "look-back", "intent": intent_id, "applied_id": last["id"], "question": question, "screen": screen_data(pieces), "command": command, "holder": {"type": "", "name": ""}, "after": "doing it again with the change", "items": [*items, *values, *open_now], "asks": ["Did it work?", "Was it the right choice?"], "other_options": [o.ident for o in others],
            "choices": [*([{"id": "wrong-choice", "label": "It was the wrong choice", "command": f'esoi answer {intent_id} --wrong "WHY" --said "THEIR WORDS" --apply'}] if kept else []),
                        {"id": "learned", "label": "Something to know next time", "command": f'esoi answer {intent_id} --learned {last["id"]}="WHAT YOU LEARNED" --apply'},
                        *({"id": f"value-{i['field']['part']}", "label": f"Another value for {i['label']}", "command": f'esoi apply {last["id"]} --to {intent_id} --set {i["field"]["part"]}="{YOURS}" --by person --apply'} for i in values)], "text": f"{question} `{command}`"}
