"""The part of a reply that is about the options: what else could be done, how the best compare, what was chosen, and what became of an earlier choice. ``answers_in_project.Taking`` calls it, checks first and
writes after; nothing here is kept before all of the reply is found right.

* ``options``: more that could be done, each in the form of an answer about what to do, as short as its one line;
* ``compare``: the best few in order, the first with ``why`` it comes first and each other with ``first_if``, what would make it come first. ``LINE:WAY`` in place of an option compares the ways to do one line, and what is said of a way is kept with it: its
  advantages and disadvantages;
* ``choose``: a number, an id or their own words, or several: of an option, or of a way to do one (``LINE:WAY``, or its words). What fits two is asked about. ``rests_on`` names what else the choice depends on, and ``reason`` says why they chose it, where their words do;
* ``choice``: what became of the one before (``was``: wrong, reached or again) and ``why``."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Mapping, Sequence, Tuple

from esoi.optimization.leaderboard import closed_answers, left_open
from esoi.structure.library_adoption import options as choosing
from esoi.structure.library_adoption import take_answers as taking
from esoi.structure.library_adoption.applied import REASON
from esoi.structure.library_adoption.apply_to_intent import PERSON
from esoi.structure.library_adoption.options import AGAIN, VERDICTS, Option
from esoi.structure.library_adoption.take_answers import STATED, Answer, in_words, plain

KEYS = ("options", "compare", "choose", "reason", "rests_on", "choice")
LINE_KEYS = ("solution", "new", "values", "operator", "problems", "ideals")
BROUGHT = ("answer", "origin", "words", "fills", *LINE_KEYS)
COMPARED = ("option", "why", "first_if", "fills")


def tokens(said: Any) -> List[str]:
    """What was chosen, one by one: ``"1, 3"`` is two numbers, and any other text is one choice as it was typed."""
    if isinstance(said, (list, tuple)):
        return [t for s in said for t in tokens(s)]
    text = in_words(said).strip(" .")
    parts = [p.strip() for p in text.split(",")]
    return [p for p in parts if p] if all(p.isdigit() or not p for p in parts) else [text]


def plainly(token: str, there: Sequence[Option], named: Any) -> Tuple[List[str], str]:
    """``(the numbers of the options that are meant, the reason behind them)`` for a choice in words such as "option 2, its cheap"; none for one that isn't plain, and for an option named by its number, its id or its words."""
    if named(there, token) or token.isdigit():
        return [], ""
    found = closed_answers.pick(token, [o.answer for o in there])
    return [str(n) for n in found.numbers], found.why


class Choice:
    """The options part of one reply (``taking`` is the ``Taking`` it belongs to)."""

    def __init__(self, of: Any, given: Dict[str, Any]) -> None:
        self.of, self.given = of, given
        self.asked: List[str] = []
        self.unclear = ""      # a choice that isn't plainly one of the options: kept, and asked about
        self.undecided = False      # they don't know which is better
        self.why_said = ""
        self.leaves = False      # they know nothing that could be done
        self.not_now = next((until for t in tokens(given.get("choose")) if (until := closed_answers.not_now(t)) is not None), None)      # they don't decide now: blank, or the day until which
        there = self.existing() if given.get("choose") else []
        there = [*there, *(Option("", in_words(b.get("answer")), "idea", {}) for b in given.get("options") or [] if isinstance(b, Mapping) and plain(in_words(b.get("answer"))) not in {plain(o.answer) for o in there})]
        for token in tokens(given.get("choose")) if self.not_now is None else ():
            numbers, why = plainly(token, there, self.kept.named) if there else ([], "")
            self.why_said = self.why_said or why
            self.asked += numbers or [token]
        self.expanded: set = set()      # the lines that a choice adds, which nobody else has to be asked for
        self.done: List[str] = []
        self.mentioned: List[str] = []
        self.reworded: Dict[str, str] = {}
        self.said_of_ways: List[Dict[str, Any]] = []

    @property
    def kept(self) -> Any:
        return self.of.record.choosing

    @property
    def there(self) -> bool:
        return self.of.intent_id in self.of.project.intents

    def existing(self) -> List[Option]:
        return self.kept.options(self.of.project, self.of.intent_id, self.of.record) if self.there else []

    def expand(self, answers: Sequence[Mapping[str, Any]]) -> List[Dict[str, Any]]:
        """The answers of the reply, with the line of each option that was chosen and says already which solution does it."""
        out, words = [dict(a) for a in answers], in_words(self.given.get("said"))
        for a in [a for a in out if a.get("about") == "solution"]:      # what is a way to do one of their lines already is no second line: it is chosen, where they said it
            if found := [f"{line}:{way}" for line, way, said in self.ways_here() if plain(said) == plain(in_words(a.get("answer")))]:
                out.remove(a)
                self.asked += [w for w in found[:1] if a.get("origin") == STATED and w not in self.asked]
        if not self.asked:
            return out
        there, own = self.existing(), {plain(in_words(a.get("answer"))) for a in out if a.get("about") == "solution"}
        brought = [Option("", in_words(b.get("answer")), "idea", {}, str(b.get("origin") or ""), in_words(b.get("words")), line={k: b[k] for k in LINE_KEYS if b.get(k)}) for b in self.given.get("options") or [] if isinstance(b, Mapping)]
        for token in self.asked:
            one = self.kept.named(there, token) or next((b for b in brought if plain(b.answer) == plain(token)), None)
            if one is None or one.kind == "line" or not (one.line.get("solution") or one.line.get("new")) or plain(one.answer) in own:
                continue
            origin = {"origin": STATED, "words": words} if words else {}
            values = {k: v if isinstance(v, Mapping) else {"answer": v, "origin": taking.SUGGESTED} for k, v in (one.line.get("values") or {}).items()}
            out.append({"about": "solution", "answer": one.answer, **one.line, **({"values": values} if values else {}), **origin})
            self.expanded.add(plain(one.answer))
        return out

    # -- checking

    def check(self, problems: List[str]) -> None:
        """Everything the reply says about the options, put together in memory. It is saved when the reply is written."""
        of, given = self.of, self.given
        new = [(str(o.row["applied_id"]), a) for a, o in zip((a for a in of.answers if a.about == "solution"), of.lines.applications) if not choosing.is_step(o.row)]
        if not (new or any(given.get(k) for k in KEYS) or self.kept.known(of.intent_id, of.project)):
            return
        if self.there and self.kept.known(of.intent_id, of.project):
            self.reworded = self.kept.reworded(of.project, of.intent_id, of.record)
            self.mentioned = [o.ident for o in self.kept.better(of.project, of.intent_id, of.record)]
        kept = self.kept.begin(of.project, of.intent_id)
        for a, o in zip((a for a in of.answers if a.about == "solution"), of.lines.applications):
            if step := choosing.is_step(o.row):      # who does a step, and within what limits
                kept.setdefault("limits", {})[str(step)] = a.text
        self.verdict(kept, problems)
        self.bring(problems)
        self.replace_ideas(kept, new)
        found = self.existing() + [Option(ident, a.text, "line", {}, a.origin, a.words, a.certainty) for ident, a in new]
        found = list({o.ident: o for o in [*found, *(Option(i["id"], i["answer"], "idea", {}) for i in kept["ideas"])]}.values())
        shown = self.shown_before(found)
        if self.not_now is not None:
            kept.pop("undecided", None)
            kept.pop("unclear", None)
            self.done.append(f"not now{f', until {self.not_now}' if self.not_now else ''}")
        self.compared(kept, found, shown, problems)
        self.chosen(kept, found, shown, new, problems)

    def shown_before(self, found: Sequence[Option]) -> List[Option]:
        """The options in the order they were numbered when the person read them: what this reply adds comes behind."""
        order = getattr(self, "numbered", [])
        return sorted(found, key=lambda o: order.index(o.ident) if o.ident in order else len(order))

    def remember_numbers(self) -> None:
        self.numbered = [o.ident for o in self.existing()]

    def verdict(self, kept: Dict[str, Any], problems: List[str]) -> None:
        said = self.given.get("choice")
        if not said:
            return
        was, why = str(said.get("was") or "") if isinstance(said, Mapping) else "", in_words(said.get("why")) if isinstance(said, Mapping) else ""
        if was not in VERDICTS or (not why and was != AGAIN):
            problems.append(f'"choice" says in "was" what became of what was chosen ({", ".join(VERDICTS)}), and in "why" what shows it')
            return
        chosen = self.kept.chosen(self.of.project, self.of.intent_id) or [o.ident for o in self.existing() if o.kind == "line"][:1]
        words = {o.ident: o.answer for o in self.existing()}
        self.kept.reopen(self.of.intent_id, chosen, was, why, words)
        for o in self.of.record.outcomes:
            o["looked"] = o["looked"] or o["id"] in chosen
        self.done.append(f"the choice was {was}: {why}" if was != AGAIN else "the options are open again")

    def bring(self, problems: List[str]) -> None:
        brought = [b if isinstance(b, Mapping) else {"answer": b} for b in self.given.get("options") or []]
        for b in brought:
            if unknown := sorted(set(b) - set(BROUGHT)):
                problems.append(f'"{in_words(b.get("answer"))}": {", ".join(unknown)} is not known; an option has {", ".join(BROUGHT)}')
        read, wrong = taking.read([{"about": "solution", **{k: b[k] for k in ("answer", "origin", "words") if b.get(k)}} for b in brought], self.of.record.said)
        problems += wrong
        taken = self.of.project.taken()
        for b, a in zip(brought, read):
            if closed_answers.unknown(a.text):
                self.leaves = all(closed_answers.unknown(one.text) for one in read)
            elif a.text:
                self.kept.all[self.of.intent_id].pop("undecided", None)
                self.kept.bring(self.of.project, self.of.intent_id, a.text, a.origin, a.words, self.of.person or self.of.by, {k: b[k] for k in LINE_KEYS if b.get(k)}, taken)
                self.done.append(f"an option: {a.text}")
        if brought:
            self.kept.all[self.of.intent_id]["gathered"] = {"when": choosing.today(), "by": self.of.person or self.of.by, "rests": None}

    def replace_ideas(self, kept: Dict[str, Any], new: Sequence[Tuple[str, Answer]]) -> None:
        """An idea that a line does now is that line, also where it was compared or chosen."""
        for ident, a in new:
            kept["lines"].append(ident)
            idea = next((i for i in kept["ideas"] if i["id"] == a.belongs or plain(i["answer"]) == plain(a.text)), None)
            if idea is None:
                continue
            kept["ideas"].remove(idea)
            for held in ((kept.get("choice") or {}).get("chosen", []), (kept.get("comparison") or {}).get("order", []), (kept.get("comparison") or {}).get("looked_at", []), (kept.get("choice") or {}).get("known", [])):
                held[:] = [ident if i == idea["id"] else i for i in held]
            for held in (kept["notes"], kept["past"], (kept.get("choice") or {}).get("reasons", {})):
                if idea["id"] in held:
                    held[ident] = held.pop(idea["id"])

    def ways_here(self) -> List[Tuple[str, str, str]]:
        """``(line, way, its words)`` of every way to do one of their lines, those that this same reply adds too."""
        there = choosing.ways_here(self.of.project, self.of.intent_id) if self.there else []
        return there + [(a.belongs, a.text, a.text) for a in getattr(self.of, "adds", []) if a.about == "way" and (a.belongs, plain(a.text)) not in {(line, plain(words)) for line, _, words in there}]

    def way_of(self, said: str) -> Tuple[str, str]:
        """``(line, way)`` for ``LINE:WAY``, where the line has that way: each by its id or its words, and the way by its number in ``esoi answer --options LINE`` too."""
        line, _, way = said.partition(":")
        ident = getattr(self.of, "places", {}).get(line.strip()) or getattr(self.of, "places", {}).get(plain(line)) or line.strip()
        mine = [(key, words) for one, key, words in self.ways_here() if one == ident] if way.strip() else []
        there = choosing.every_way_here(self.of.project, ident) if self.there and way.strip().isdigit() else []
        way = there[int(way) - 1] if 0 < int(way if there else 0) <= len(there) else way
        return next(((ident, key) for key, words in mine if plain(way) in (plain(key), plain(words))), ("", ""))

    def ways_meant(self, said: str, shown: Sequence[Option]) -> List[Tuple[str, str]]:
        """Each way that somebody can mean who names one alone: by its words or its id, or by its number on the screen of their answers, where no option has that number."""
        from esoi.structure.library_adoption import confirm_screen
        if said.isdigit():
            numbers = confirm_screen.numbers(self.of.project, self.of.intent_id, self.of.record) if self.there and (len(shown) < 2 or int(said) > len(shown)) else {}
            return [(line, field[4:]) for (line, field), n in numbers.items() if n == int(said) and field.startswith("way ")]
        return [(line, way) for line, way, words in self.ways_here() if plain(said) in (plain(way), plain(words))]

    def compared(self, kept: Dict[str, Any], found: Sequence[Option], shown: Sequence[Option], problems: List[str]) -> None:
        given = self.given.get("compare") or []
        if not given:
            return
        out: List[Dict[str, Any]] = []
        ways: List[str] = []
        for n, one in enumerate(given):
            said = in_words(one.get("option"))
            line, way = self.way_of(said)
            option = None if line else self.kept.named(shown, said)
            ways += [line] if line else []
            if unknown := sorted(set(one) - set(COMPARED)):
                problems.append(f'"{said}": {", ".join(unknown)} is not known; what is compared has {", ".join(COMPARED)}')
            if not line and option is None:
                problems.append(f'"{said}" is not an option; there are {"; ".join(o.ident for o in found)}. What is new goes in "options" first')
            elif n == 0 and not in_words(one.get("why")):
                problems.append(f'"{said}" stands first: say why it comes first, in "why"')
            elif n and not in_words(one.get("first_if")):
                problems.append(f'"{said}": say in "first_if" what would make it come first')
            else:
                out.append({**one, "ident": f"{line}:{way}" if line else option.ident})
        if len(given) < 2:
            problems.append("a comparison needs at least two options: the best, and the strongest other")
        if ways and (len(set(ways)) > 1 or len(ways) != len(given)):
            problems.append("compare options with options, or the ways of one line with each other")
        if problems:
            return
        if ways:
            kept["ways_order"] = {**kept.get("ways_order", {}), ways[0]: [f["ident"] for f in out]}
            self.said_of_ways = out
            self.done.append(f"compared {len(out)} ways of {ways[0]}")
            return
        chosen = [c for c in self.kept.chosen(self.of.project, self.of.intent_id) if c in {o.ident for o in found}] if self.there else []
        if chosen and not self.kept.reopened(self.of.project, self.of.intent_id, self.of.record) and chosen[0] not in [f["ident"] for f in out] and chosen[0] not in (kept.get("comparison") or {}).get("order", []):
            problems.append(f'say where they stand against what was chosen: {chosen[0]} belongs in "compare" too')
            return
        self.kept.compare(self.of.intent_id, out, [o.ident for o in found], self.of.person or self.of.by)
        self.done.append(f"compared {len(out)} of {len(found)} options")

    def chosen(self, kept: Dict[str, Any], found: Sequence[Option], shown: Sequence[Option], new: Sequence[Tuple[str, Answer]], problems: List[str]) -> None:
        """What they do now: what they named, else what they plainly said or said yes to."""
        from esoi.structure.library_adoption import confirm_screen
        of, idents, own = self.of, [], in_words(self.given.get("reason")) or self.why_said
        if own and not self.asked:
            problems.append('"reason" says why they chose something, so it goes with "choose"; for a line that is there already, give an answer with its id as "about" and the reason in "reason"')
        self.pick_ways: List[Tuple[str, str]] = []
        letters = {letter: i for i, letter in confirm_screen.letters(of.project, of.intent_id, of.record).items()} if self.there else {}
        gone = choosing.ruled_out_here(of.project, of.intent_id) if self.there else []
        for token in self.asked:
            line, _, last = token.rpartition(":")
            if out := next((f"{solution}:{way}" for one, solution, way, words in gone if plain(last) in (plain(way), plain(words)) and line.strip() in ("", one)), ""):
                problems.append(f'"{token}" was ruled out. If they want it again, take it up first: `esoi specs set {out} archived ""`')
                continue
            named = self.way_of(token)
            meant = [named] if named[0] else self.ways_meant(token, shown)
            also = self.kept.named(shown, letters.get(token, token)) if meant and not named[0] and not token.isdigit() else None
            fit = [f"{line}:{way}" for line, way in meant] + ([also.ident] if also and also.ident not in [line for line, _ in meant] else [])
            if len(fit) > 1:
                problems.append(f'"{token}" fits {len(fit)} of them, so say which one: {"; ".join(fit)}')
                continue
            if meant:
                self.pick_ways += meant
                kept["ways"].pop(fit[0], None)
                continue
            if token.lower() == "all":
                idents += [o.ident for o in found if o.kind == "line"]
                continue
            one = self.kept.named(shown, letters.get(token, token))
            if one is None and (token.isdigit() or not token):
                problems.append(f"{token} is not an option; there are {len(found)}: {'; '.join(o.answer for o in shown)}")
            elif one is None and closed_answers.unknown(token):
                self.undecided = True
            elif one is None and (not shown or of.by != PERSON and not re.search(r"[\d?]", token)):      # there is nothing yet that it could be instead, or whoever reads their words says that it is new
                stated = taking.said_so(token, of.record.said)
                idents.append(self.kept.bring(of.project, of.intent_id, token, STATED if stated else taking.SUGGESTED, token if stated else "", of.person or of.by, {}, of.project.taken())["id"])
            elif one is None and of.by == PERSON:
                self.unclear = token
            elif one is None:
                problems.append(f'"{token}" is not plainly one of the options; there are {"; ".join(f"{n} {o.answer}" for n, o in enumerate(shown, 1))}. What is new goes in "options" first, and then in "choose" with the same words')
            else:
                idents.append(one.ident)
        if self.asked and not problems:
            kept.pop("unclear", None)
            kept.pop("undecided", None)
            if self.unclear:
                kept["unclear"] = self.unclear
                self.done.append(f"“{self.unclear}”, and nothing is chosen yet")
                return
            if self.undecided:
                kept["undecided"] = choosing.today()
                self.done.append("that they don't know yet which is better")
                return
            now = self.kept.chosen(of.project, of.intent_id) if self.there else []
            if idents or any(line not in now for line, _ in self.pick_ways):      # whoever picks a way does what it is a way of
                idents = [*idents, *(line for line, _ in self.pick_ways)]
                self.kept.choose(of.intent_id, list(dict.fromkeys(idents)), "chosen", taking_list(self.given.get("rests_on")), {"by": of.person or of.by, "words": in_words(self.given.get("said")), "out_of": len(found), "reasons": self.why(idents, found, own)})
                self.done.append(f"chosen: {'; '.join(o.answer for o in found if o.ident in idents) or in_words(self.given['choose'])}")
            return
        now = [c for c in self.kept.chosen(of.project, of.intent_id)] if not kept.get("again") else []
        lines = [str(r["applied_id"]) for r in of.project.rows_of(of.intent_id) if not choosing.is_step(r)] if self.there else []
        said = [ident for ident, a in new if a.stated and choosing.plainly(a.certainty)] + [a.about for a in of.answers if a.only_sure and a.stated and choosing.plainly(a.certainty) and a.about in lines]
        did = [of.places_of_line(a.belongs) for a in of.answers if a.about == "outcome"]
        yes = lines if of.wants_all and not now else [k for k in of.kept if k in lines]
        more = [i for i in dict.fromkeys([*said, *(d for d in did if d in lines), *yes]) if i not in now and i not in of.cut]
        if more:
            before = (kept.get("choice") or {}).get("how")
            self.kept.choose(of.intent_id, [*now, *more], "chosen" if yes or before == "chosen" else "said", (kept.get("choice") or {}).get("on", []), {"by": of.person or of.by, "words": in_words(self.given.get("said")), "reasons": self.why([i for i in more if i in yes], found, "")})

    def own_words(self, text: str) -> bool:
        """Whether a reason is theirs as it stands. One that somebody worked out is kept too, and not marked as theirs."""
        return taking.said_so(text, self.of.record.said)

    def why(self, idents: Sequence[str], found: Sequence[Option], own: str) -> Dict[str, Dict[str, Any]]:
        """The reason of each thing that was chosen: the one they gave, now or when they brought it, else what the comparison says."""
        notes, out = self.kept.of(self.of.intent_id).get("notes", {}), {}
        for ident in idents:
            given = own or notes.get(ident, {}).get("said", "")
            if text := given or self.kept.reason_of(self.of.intent_id, ident, idents, found):
                out[ident] = {"text": text, "theirs": bool(given) and self.own_words(given)}
        return out

    # -- writing

    def accept(self) -> None:
        """A line that was drafted and that they chose is what they said they want. Its values are still theirs to check."""
        from esoi.structure.intent_registry import rowedit
        of, words = self.of, in_words(self.given.get("said"))
        chosen = (self.kept.of(of.intent_id).get("choice") or {}).get("chosen", []) if self.asked else []
        for row in (r for r in of.project.rows_of(of.intent_id) if r["applied_id"] in chosen):
            if row.get("by") != PERSON:
                rowedit.edit_row(of.project.folder(of.intent_id), "applied_solutions.csv", "applied_id", row["applied_id"], {"by": PERSON})
            if noted := of.record.of(row["applied_id"], ""):
                noted.update({"seen": True, **({"origin": STATED, "words": words} if noted["origin"] != STATED and words else {})})

    def cut(self, idents: Sequence[str]) -> None:
        """What was cut is no option any more, and neither is the solution it applied."""
        kept = self.kept.all.get(self.of.intent_id)
        if kept is None:
            return
        for r in self.of.project.rows_of(self.of.intent_id):
            if r["applied_id"] in idents:
                kept["cut"].append(str(r["origin"]).rpartition("/")[2])

    def decide_ways(self) -> None:
        """The ways they do now and those they stopped, by the same function as ``esoi override``."""
        from esoi.structure.intent_registry import rowedit
        of = self.of
        picked: Dict[str, List[str]] = {}
        for line, way in getattr(self, "pick_ways", []):
            picked.setdefault(line, []).append(way)
        for line in (self.kept.of(of.intent_id).get("choice") or {}).get("chosen", []) if self.asked else ():      # what was done for good, and is chosen again, isn't done any more
            left_open.take_back(of.config, of.intent_id, "done", line)
        for line in dict.fromkeys([*picked, *of.stopping]):
            own, stopped = of.line(line)[1], of.stopping.get(line, [])
            keys = {plain(words): key for one, key, words in self.ways_here() if one == line}
            ways = [keys.get(plain(way), way) for way in picked.get(line, [])]
            for way in ways if own else ():
                left_open.take_back(of.config, own["solution_id"], "done", way)
            if own and own["intent_id"] == of.intent_id:
                from esoi.optimization.leaderboard import ways_side_by_side
                said, wrong = ways_side_by_side.decide(of.config, own["solution_id"], ways, stopped, in_words(self.given.get("reason")) or in_words(self.given.get("said")) or "chosen", of.person or PERSON, True)
                self.done.append(wrong or said[0])
                continue
            for way in ways[:1]:      # another intent's solution: only this use of it is done that way
                row = next(r for r in of.project.rows_of(of.intent_id) if r["applied_id"] == line)
                rowedit.edit_row(of.project.folder(of.intent_id), "applied_solutions.csv", "applied_id", line, {"implementation_id": f"{str(row['origin']).rpartition('/')[2]}:{way}"})
                self.done.append(f"the way to do {line}: {way}")

    def say_what_is_open(self) -> None:
        """What nobody has confirmed or decided is kept with the project too, for its pages and for every copy of it."""
        from esoi.structure.library_adoption import answers_in_project as answers
        of, chosen = self.of, self.kept.chosen(self.of.project, self.of.intent_id)
        drafts = [left_open.RIGHT.format(i["answer"]) for i in answers.understood(of.project, of.intent_id, of.record, every=True) if not i["seen"] and (i["kind"] in ("problem", "ideal", "way", "sign") or i["field"] == "vision_statement")]
        ideas = [(left_open.HOW if o.ident in chosen else left_open.DO).format(o.answer) for o in self.existing() if o.kind == "idea" and not o.before] if self.kept.known(of.intent_id, of.project) else []
        left_open.set_standing_open(of.config, of.intent_id, [*drafts, *ideas])
        if self.not_now is not None:
            left_open.not_now(of.config, of.intent_id, self.not_now)
        elif chosen and self.asked:
            left_open.decided_now(of.config, of.intent_id)

    def write(self) -> None:
        of = self.of
        if self.leaves:
            self.done += left_open.leave(of.config, of.intent_id, "solution")
        if not self.kept.known(of.intent_id, of.project):
            return
        for one in self.said_of_ways:
            line, _, way = one["ident"].partition(":")
            for column, text in (("advantages", in_words(one.get("why"))), ("disadvantages", f"Comes first if: {in_words(one.get('first_if'))}" if one.get("first_if") else "")):
                of.say_of_way(line, way, column, text)
        kept = self.kept.of(of.intent_id)
        self.write_reasons(kept)
        self.kept.was_asked(of.intent_id, self.reworded)
        kept["mentioned"] = list(dict.fromkeys([*kept.get("mentioned", []), *self.mentioned]))
        self.kept.settle(of.project, of.intent_id, of.record)

    def write_reasons(self, kept: Dict[str, Any]) -> None:
        """The reason of what was chosen goes to its line, and from there it travels with the project. A line that another choice replaced gives its reason back: it is a draft again."""
        of = self.of
        rows = {str(r["applied_id"]): r for r in of.project.rows_of(of.intent_id)}
        chosen, waiting = self.kept.chosen(of.project, of.intent_id), (kept.get("choice") or {}).get("reasons", {})
        new = [str(o.row["applied_id"]) for o in of.lines.applications]
        for a, ident in [*zip((a for a in of.answers if a.about == "solution"), new), *((a, a.about) for a in of.whys)]:      # said of one line, whether or not it is what they do
            if text := a.reasons.get(REASON, ""):
                (waiting if ident in chosen else kept.setdefault("notes", {}).setdefault(ident, {})).update({ident: {"text": text, "theirs": self.own_words(text)}} if ident in chosen else {"said": text})
        for ident in [i for i in waiting if i in rows]:
            one = waiting.pop(ident)
            if one["theirs"] or not choosing.theirs(rows[ident], REASON):      # their own words are replaced by their own words only
                of.project.say_why(of.intent_id, ident, REASON, one["text"], one["theirs"])
            for key in ("why", "said"):
                kept["notes"].get(ident, {}).pop(key, None)
        for ident, row in rows.items():
            if chosen and ident not in chosen and row.get(REASON):
                if ident not in kept["past"]:      # what was tried has a better reason than the one it was chosen for: what became of it
                    kept["notes"].setdefault(ident, {})["said" if choosing.theirs(row, REASON) else "why"] = row[REASON]
                of.project.say_why(of.intent_id, ident, REASON, "")

    def who(self, problems: List[str], owners: Sequence[str]) -> None:
        """Only whoever the choice is for makes it: the intent's owner, unless they handed it over."""
        if not (self.asked or self.given.get("choice")) or not self.there:
            return
        who = choosing.doer(self.of.project, self.of.intent_id, 4)
        if not self.of.may_decide and not who.may(self.of.person, owners, self.of.by == PERSON):
            problems.append(f"what to do next is for {who.said if who.how != 'owner' else ' or '.join(owners)} to choose. What {self.of.person or 'anyone else'} would do can be brought as an option: \"options\"")
        elif who.type in ("", "human") and self.of.by != PERSON and not in_words(self.given.get("said")):
            problems.append("a choice is a person's to make: give their reply in \"said\", or, when they said it, --by person")


def taking_list(value: Any) -> List[str]:
    return [v for v in ([value] if isinstance(value, str) else [str(v) for v in value or []]) if v.strip()]


def does_it(project: Any, intent_id: str, record: Any, given: Dict[str, Any], named: str) -> None:
    """A person alone says which solution does the idea they chose, or what a new one is for: the same answer as anyone gives in a file."""
    from esoi.structure.library_adoption.apply_in_project import NotThere
    chosen = record.choosing.chosen(project, intent_id) if intent_id else []
    idea = next((o for o in record.choosing.options(project, intent_id, record) if o.ident in chosen and o.kind != "line"), None) if chosen else None
    if idea is None:
        raise NotThere("nothing was chosen that still needs a solution; `esoi next` shows what comes next")
    try:
        which = {"solution": project.origin(named)}
    except NotThere:
        if named.startswith("@") or (" " not in named.strip() and plain(named) != plain(idea.answer)):      # one word is an id, unless it is what they chose, which is then a solution of its own
            raise
        asks = "What will you do?"
        itself = plain(named) == plain(idea.answer)      # what they chose is all there is to it: nothing of it is one value among others
        which = {"new": {"name": " ".join(named.split()[:8]).strip(" .,"), "purpose": named}} if itself else {"new": {"name": " ".join(named.split()[:8]).strip(" .,"), "purpose": named, "application_question": asks, "parameters": f"what ({asks})"}, "values": {"what": idea.answer}}      # what they do is this use's value
    given["said"] = "; ".join(s for s in (in_words(given.get("said")), idea.answer) if s)
    given.setdefault("answers", []).append({"about": "solution", "answer": idea.answer, "for": idea.ident, "origin": STATED, "words": idea.answer, **which})
