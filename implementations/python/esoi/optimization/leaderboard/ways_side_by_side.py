"""Several ways of one solution that somebody does at the same time: which they are, and how a person says so.

Nothing new is stored for it. The first way is the solution's ``selected``, as ever. Each way is a line of what the intent applies (``applied_solutions.csv``): the same solution used once with one
``implementation_id`` and once with another. So a way is in use beside the selected one where the solution's own intent applies it on several lines that each name their way. A decision about one of them leaves
the others as they are; one is stopped by ruling it out (``esoi override SOLUTION --ruled-out "WAY: WHY"``). Code that is called runs one implementation, so this is for ways that people carry out."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.structure.intent_registry.specs import is_archived
from esoi.terminal_text import word


def lines_of(loaded: Any, solution_id: str, every: bool = False) -> List[Mapping[str, Any]]:
    """The lines on which a solution's own intent applies it, in their order, without options that were not chosen or were ruled out, unless ``every``."""
    from esoi.structure.library_adoption.applied import only_an_option, parse_origin
    home = next((r.get("intent_id") for r in loaded.every_solution() if r.get("solution_id") == solution_id), None)
    return [r for r in loaded.applied if r.get("intent_id") == home and (o := parse_origin(str(r.get("origin") or ""))) is not None and o.kind == "intent" and o.solution_id == solution_id and (every or not only_an_option(r))]


def way_of(line: Mapping[str, Any]) -> str:
    return str(line.get("implementation_id") or "").split(":", 1)[-1]


def beside(loaded: Any, solution_id: str) -> Dict[str, Mapping[str, Any]]:
    """``{way: its line}`` of each way in use beside the selected one; empty for nearly every solution."""
    named = {way_of(line): line for line in lines_of(loaded, solution_id) if way_of(line)}
    if len(named) < 2:
        return {}
    selected = next(((r.get("selected") or "").split(":", 1)[-1] for r in loaded.every_solution() if r.get("solution_id") == solution_id), "")
    there = {i["implementation_id"].split(":", 1)[-1] for i in loaded.implementations if i.get("solution_id") == solution_id and i.get("implementation_id") and not is_archived(i)}
    return {way: line for way, line in named.items() if way in there and way != selected}


def in_use(loaded: Any, solution_id: str) -> List[str]:
    """Every way in use, the selected one first."""
    from esoi.optimization.leaderboard.noted_standing import selected_name
    return [way for way in (selected_name(loaded, solution_id), *beside(loaded, solution_id)) if way]


def stop_command(solution_id: str, way: str) -> str:
    """The command that ends one of several ways: the rest go on."""
    return f'esoi override {solution_id} --ruled-out "{way}: WHY" --by NAME --apply'


def only_names_a_way(line: Mapping[str, Any], title: str) -> bool:
    """Whether a line was written here to say that a way is in use, and holds nothing else that somebody said."""
    way = way_of(line)
    return bool(way) and str(line.get("applied_id") or "").startswith(way) and str(line.get("application_answer") or "") in ("", title) and not any(line.get(key) for key in ("parameters", "sources", "certainty", "answer_reason", "knowledge_ids"))


def said_lines(loaded: Any, solution_id: str) -> List[Mapping[str, Any]]:
    """The lines of a solution as somebody said what they do: without those that only name a way in use. Where all of them only do that, the first stands for all."""
    lines, title = lines_of(loaded, solution_id, every=True), titles(loaded, solution_id)
    bare = [line for line in lines if only_names_a_way(line, title.get(way_of(line), ""))]
    going_on = [line for line in bare if line in lines_of(loaded, solution_id)]
    said = [line for line in lines if line not in bare]
    if going_on and said and not any(line in lines_of(loaded, solution_id) for line in said):      # an earlier version marked the words themselves when one way was stopped, and another goes on
        return [{**said[0], "state": "", "implementation_id": going_on[0].get("implementation_id")}, *said[1:]]
    return said or bare[:1]


def without_ways(loaded: Any, rows: Sequence[Mapping[str, Any]]) -> List[Any]:
    """The rows of what an intent applies, each solution as somebody said it (``said_lines``)."""
    shown: Dict[str, List[Mapping[str, Any]]] = {}
    for row in rows:
        origin = str(row.get("origin") or "")
        if way_of(row) and origin not in shown and any(line.get("applied_id") == row.get("applied_id") for line in lines_of(loaded, origin.rpartition("/")[2], every=True)):
            shown[origin] = said_lines(loaded, origin.rpartition("/")[2])
    return [next((line for line in shown[str(row.get("origin"))] if line.get("applied_id") == row.get("applied_id")), row) if str(row.get("origin") or "") in shown else row for row in rows
            if str(row.get("origin") or "") not in shown or any(line.get("applied_id") == row.get("applied_id") for line in shown[str(row.get("origin"))])]


def settle(config: Any, solution_id: str, stopped: str, why: str) -> None:
    """Take a way that was stopped out of what is done. A line with somebody's own words is about the solution and stays: it goes on with a way that is left. A line that only names a way is taken away with it, and
    one way alone needs no line that names it."""
    from esoi.structure.intent_registry import registry, rowedit
    from esoi.structure.library_adoption import applied
    loaded, folder = registry.load(config), rowedit.locate(config, solution_id).folder
    lines, title = lines_of(loaded, solution_id), titles(loaded, solution_id)
    if not any(way_of(line) == stopped for line in lines):
        return

    def edit(line: Mapping[str, Any], **changes: str) -> None:
        rowedit.edit_row(folder, applied.FILE, applied.KEY, str(line[applied.KEY]), changes)
    bare = [line for line in lines if only_names_a_way(line, title.get(way_of(line), ""))]
    gone = [line for line in bare if way_of(line) == stopped]
    going_on = [line for line in bare if way_of(line) != stopped]
    for line in (one for one in lines if way_of(one) == stopped and one not in bare):
        if going_on:
            gone.append(going_on.pop(0))
            edit(line, implementation_id=str(gone[-1]["implementation_id"]))
        elif len({way_of(one) for one in lines if way_of(one)}) < 2:
            edit(line, implementation_id="")
        else:      # each line holds words or values of its own, so this use of it ended
            edit(line, **{applied.STATE: f"{applied.RULED_OUT}{why.strip()}"})
    left = [line for line in lines_of(registry.load(config), solution_id) if line[applied.KEY] not in [one[applied.KEY] for one in gone]]
    if len(left) == 1 and only_names_a_way(left[0], title.get(way_of(left[0]), "")):
        gone += left
    elif len(left) == 1:
        edit(left[0], implementation_id="")
    for line in gone:
        rowedit.remove_row(folder, applied.FILE, applied.KEY, str(line[applied.KEY]))


def titles(loaded: Any, solution_id: str) -> Dict[str, str]:
    """``{way: what a person calls it}`` of every way of a solution, also of those that were stopped."""
    return {way: (i.get("name") or way).strip() for i in loaded.implementations if i.get("solution_id") == solution_id and (way := str(i.get("implementation_id") or "").split(":", 1)[-1])}


def decide(config: Any, solution_id: str, said: Sequence[str], ruled_out: Sequence[str], why: str, by: str = "person", apply: bool = False, agreed_by: str = "", look: str = "") -> Tuple[List[str], Optional[str]]:
    """What somebody decided about the ways of a solution, however they said it: ``esoi override`` and an answer in the form or at the terminal both end here. ``said`` are the ways to do now, and ``ruled_out`` those
    that are not done any more, each as ``WAY: WHY``. Where the first of several is stopped, the next takes its place."""
    import datetime
    from esoi.optimization.keep_metric_record import understood
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.admit import alternative_key
    from esoi.structure.intent_registry.lifecycle import lifecycle
    loaded, dropped = registry.load(config), [one.partition(": ")[0].strip() for one in ruled_out]
    gone, using = [alternative_key(loaded, solution_id, one) or one for one in dropped], in_use(loaded, solution_id)
    rest, goes_on = [way for way in using if way not in gone], False
    if not said and len(using) > 1 and using[0] in gone and rest:
        said, why, goes_on = rest[:1], str(beside(loaded, solution_id)[rest[0]].get("reason") or "it goes on"), True
    lines: List[str] = []
    if said or not ruled_out:
        if ruled_out and (error := lifecycle.rule_out(config, solution_id, ruled_out, "", by, False, (said or [""])[0])[1]):      # nothing is written when half of it can't be
            return [], error
        lines, error = choose(config, solution_id, said, why, by, apply, agreed_by, look, dropped)
        if error or not ruled_out:
            return lines, error
    more, error = lifecycle.rule_out(config, solution_id, ruled_out, "" if said else why, by, apply, (said or [""])[0], not config.has_code and not runs_code(config, solution_id))      # what people do can be stopped before they know what comes in its place
    if apply and not error and set(gone) & set(using) and (due := noted_by_hand.day_to_look(config, solution_id)) and due <= datetime.date.today():      # to stop what they do is an answer to the day that has come
        understood.set_day(config, solution_id, "", by)
    return ([] if goes_on else lines) + more, error


def keep_command(solution_id: str, using: Sequence[str]) -> str:
    return f"esoi override {solution_id} {' '.join(f'--implementation {word(way)}' for way in using)} --why \"WHY THEY STAY\" --by NAME --look YYYY-MM-DD --apply"


def choose(config: Any, solution_id: str, said: Sequence[str], why: str, by: str = "person", apply: bool = False, agreed_by: str = "", look: str = "", dropped: Sequence[str] = ()) -> Tuple[List[str], Optional[str]]:
    """``esoi override`` for one way or several. One way, where one is in use, takes its place as ever. Where several are in use, or several are named, each named one is in use and none is dropped
    but those of ``dropped``, which the same command rules out. While several are in use, or one comes beside the one in use, a day that is still to come stays: it is for all of them."""
    import datetime
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.optimization.leaderboard.selected_implementation import standing_override
    from esoi.structure.intent_registry import registry, rowedit
    from esoi.structure.intent_registry.admit import alternative_key
    from esoi.structure.intent_registry.lifecycle import lifecycle
    loaded, said = registry.load(config), list(dict.fromkeys(said))
    before = in_use(loaded, solution_id)
    ways = list(dict.fromkeys(alternative_key(loaded, solution_id, one) or one for one in said))
    gone = {alternative_key(loaded, solution_id, one) or one for one in dropped}
    using = [way for way in before if way not in gone]
    if (len(before) > 1 or len(ways) > 1 and set(before) <= set(ways)) and not look and (day := noted_by_hand.day_to_look(config, solution_id)) and day > datetime.date.today():
        look = str(day)

    def one_way(way: str) -> Tuple[List[str], Optional[str]]:
        return lifecycle.override_selection(config, solution_id, way, why, by, apply, agreed_by, look)
    if len(ways) < 2 and (not using or len(before) < 2 or using == ways or ways == using[:1] == before[:1]):
        return one_way(ways[0] if ways else "")
    found = rowedit.locate(config, solution_id)
    there = {i["implementation_id"].split(":", 1)[-1] for i in loaded.implementations if i.get("solution_id") == solution_id and not is_archived(i)}
    title = {way: name for way, name in titles(loaded, solution_id).items() if way in there}
    if found is None or found.kind != "solution":
        return [], f"{solution_id!r} is not a solution here"
    if retired := [way for way in ways if way in lifecycle.retired_ways(loaded.implementations, solution_id)]:      # said with how to take it up again
        return one_way(retired[0])
    if missing := [way for way in ways if way not in title]:
        return [], f"{missing[0]!r} is not a way to do {solution_id} now; there {'is' if len(title) == 1 else 'are'} {', '.join(title) or 'none yet'}"
    if refused := lifecycle.not_a_person(by) or lifecycle.not_theirs(config, lifecycle.holder_intent(config, found), by):
        return [], refused
    if runs_code(config, solution_id):
        return [], f"{solution_id} is called by code, which runs one implementation. Name one with --implementation"
    if apply and not why.strip():
        return [], "an override records why: pass --why TEXT"
    main = before[0] if before and before[0] not in gone else ways[0]
    if len(before) == 1 and main not in ways:      # the one way in use gives its place to those named
        main = ways[0]
    held = standing_override(config, solution_id, before[0]) if before and before[0] not in gone and main == before[0] else None
    whose = held and lifecycle.of_another_owner(config, lifecycle.holder_intent(config, found), held, by, agreed_by)
    if whose:
        return [], f"{whose} chose {held['id']} (“{held['why']}”), and an owner's choice isn't changed for them. {lifecycle.how_they_agree(config, lifecycle.holder_intent(config, found), whose, f'esoi override {solution_id} ' + ' '.join(f'--implementation {w}' for w in ways) + ' --why TEXT --by NAME')}"
    first: List[str] = []
    if main in ways and (not held or len(ways) > 1 and set(ways) <= set(using)) or not before or main != before[0]:      # chosen now, or kept with a new reason
        first, error = one_way(main)
        if error:
            return [], error
    elif look:
        from esoi.optimization.keep_metric_record import understood
        from esoi.optimization.leaderboard import closed_answers
        if closed_answers.one_day(look) is None:
            return [], f"--look takes a day as YYYY-MM-DD, such as 2027-01-31, not {look!r}"
        first = [f"The day to look: {understood.day_said_back(closed_answers.one_day(look))}"]
        if apply:
            understood.set_day(config, solution_id, look, by)
    others = [way for way in ways if way != main]
    if apply and not look and not first and (due := noted_by_hand.day_to_look(config, solution_id)) and due <= datetime.date.today():      # the day has come, and this is what they decided
        from esoi.optimization.keep_metric_record import understood
        understood.set_day(config, solution_id, "", by)
    if apply:
        write(config, solution_id, main, others, title, why, by, using if len(before) > 1 else ())
    now = list(dict.fromkeys([main, *(using if len(before) > 1 else []), *others]))
    out = [f"{'In use' if apply else 'Would be in use (add --apply and --why TEXT to write)'} for {solution_id}, side by side: {'; '.join(title.get(way, way) for way in now)}"]
    return [*out, *first, "To stop one of them and go on with the rest:", *(f"  {stop_command(solution_id, way)}" for way in now)], None


def runs_code(config: Any, solution_id: str) -> bool:
    """Whether implementations in code are declared for a solution, so that a call picks one."""
    import os
    try:
        from esoi.runtime.implementation_selection import selection_cascade, selection_registry
        return bool(selection_cascade.names(solution_id, dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)})))
    except Exception:
        return False


def write(config: Any, solution_id: str, main: str, others: Sequence[str], title: Mapping[str, str], why: str, by: str, stay: Sequence[str] = ()) -> None:
    """Give each way in use its line: the one that is there names the selected way, and each other way gets one like it, with nothing left to ask about it."""
    from esoi.structure.intent_registry import registry, rowedit
    from esoi.structure.intent_registry.lifecycle import lifecycle
    from esoi.structure.intent_registry.who_writes import agent_variable
    from esoi.optimization.leaderboard import noted_standing
    from esoi.structure.library_adoption import applied
    loaded = registry.load(config)
    found = rowedit.locate(config, solution_id)
    lines, home = lines_of(loaded, solution_id, every=True), str(found.row.get("intent_id") or found.folder.name)
    home = next((r["intent_id"] for r in loaded.every_solution() if r.get("solution_id") == solution_id), home)
    taken = {str(r.get(applied.KEY)) for r in loaded.applied} | {r.get("solution_id") for r in loaded.every_solution()}
    main_line = next((line for line in lines if way_of(line) == main), None) or next((line for line in lines if not way_of(line)), None) or (None if stay else next((line for line in lines if way_of(line) not in others), None))

    def chosen_again(line: Mapping[str, Any]) -> Dict[str, str]:
        return {applied.STATE: ""} if applied.only_an_option(line) else {}

    def put(way: str, like: Mapping[str, Any]) -> Mapping[str, Any]:
        ident, n = way, 2
        while ident in taken:
            ident, n = f"{way}-{n}", n + 1
        taken.add(ident)
        copied = {key: str(like.get(key) or "") for key in ("serves_problem_ids", "serves_ideal_ids", applied.OPERATOR) if like.get(key)}
        row = {applied.KEY: ident, "intent_id": home, "kind": "solution", "origin": f"@intent:{home}/{solution_id}", "implementation_id": f"{solution_id}:{way}", "by": "person",
               "serves_problem_ids": found.row.get("problem_ids") or "", "serves_ideal_ids": found.row.get("ideal_ids") or "", **copied}
        rowedit.add_row(found.folder, applied.FILE, list(applied.COLUMNS), row)
        rowedit.edit_row(found.folder, applied.FILE, applied.KEY, ident, row)      # a column the file didn't have yet
        return row
    if main_line is None:
        main_line = put(main, {})
    elif way_of(main_line) != main or applied.only_an_option(main_line):
        rowedit.edit_row(found.folder, applied.FILE, applied.KEY, str(main_line[applied.KEY]), {"implementation_id": f"{solution_id}:{main}", **chosen_again(main_line)})
    for way in others:
        line = next((one for one in lines if way_of(one) == way), None) or put(way, main_line)
        harms = noted_standing.crossed_since(config, loaded, solution_id, way, every=True)      # going on with it knowing what happened answers it
        rowedit.edit_row(found.folder, applied.FILE, applied.KEY, str(line[applied.KEY]), {**chosen_again(line), applied.REASON: why.strip() + (f"; {noted_standing.KNOWING}{'; '.join(harms)}" if harms else "")})
        lifecycle.record(config, home, f"chosen to be done beside {main} on {solution_id}: {way}: {why.strip()}", by, "lesson", ", written down by an AI agent" if agent_variable() else "")


def worth_it(found: Any, using: Sequence[str]) -> Tuple[str, str]:
    """``(whether each way in use was worth it, by its own limit; the command that sets a limit, where there is none)`` from a ``noted_standing.Comparison``. This comes before any order: none of them has to be the first."""
    from esoi.optimization.leaderboard.noted_by_hand import NUMBER, figure, percent
    one = found.main
    if one.kind == NUMBER and one.direction == "" or not one.held:
        return "", ""
    crossed, noted = [way for way in using if way in found.crossed], [way for way in using if one.held.get(way) and way not in found.crossed]
    passed, below = [way for way in noted if way not in found.short], [way for way in noted if way in found.short]
    rest = [f"{way} crossed a line, so it waits for a decision" for way in crossed] + [f"{way} has no result yet" for way in using if way not in one.held]
    bar = f"your limit of {figure(one.limit, one.unit)}" if one.limit is not None else f"your floor of {percent(one.floor)}" if one.floor is not None else "what you asked of it" if one.guarded else ""
    if not bar:
        said = f"{word_for(len(noted), 'Was', 'Were')} {' and '.join(noted)} worth it? No limit is set that says so" if noted else ""
        return "; ".join(filter(None, [said, *rest])), one.limit_command() if noted and one.metric.get("metric_id") else ""
    if len(passed) == len(using):
        return f"{'both' if len(passed) == 2 else 'all'} passed {bar}: keep {'both' if len(passed) == 2 else 'them all'}, or say which to stop", ""
    said = ([f"{' and '.join(passed)} passed {bar}"] if passed else []) + [f"{way} {found.short[way][0].replace(f' on “{one.words}”', '')}: change it or stop it" for way in below]
    return "; ".join([*said, *rest]), ""


def word_for(count: int, one: str, several: str) -> str:
    return one if count == 1 else several
