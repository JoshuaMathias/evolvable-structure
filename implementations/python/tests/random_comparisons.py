"""Random tables of examples and random functions, and what every command has to say about them, worked out here in plain Python without any code of ESOI.

``mismatches(seed, folder)`` makes one table, compares its functions with ``esoi compare --keep``, asks the leaderboard, the promotion, the cascade, the check and the page, and returns every
difference as ``(cause, what was seen)``. ``test_comparisons_agree`` runs a few of them each time and any number with ``--tables N``."""
import contextlib
import copy
import csv
import hashlib
import io
import json
import math
import os
import random
import re
import subprocess
import sys
from collections import Counter
from fractions import Fraction

RAISES = "!raises"
FIRST_LOOK = 0.05 * 6 / math.pi ** 2      # the share of 0.05 that the first of any number of looks at the same two may spend
YES, NO = ["yes", "TRUE", "Y", "1"], ["", "", "no", "False", "n", "0"]      # how a sheet marks a gate or a held-out case
WORDS = ["CARD", "NEPH", "OBST", "PSYC", "GERI"]


class Table:
    """One table with what each function answers and what each answer is, right or wrong by the way it was made."""

    def __init__(self, seed):
        draw = self.draw = random.Random(seed)
        self.name = f"table {seed}"
        self.kind = draw.choice(["word", "word", "number", "truth"])
        self.ways = [f"w{i}" for i in range(draw.choice([2, 2, 3, 4]))]
        size = draw.choice([1, 3, 6, 10, 20, 30, 45] + [400] * (draw.random() < 0.1))
        self.empty = draw.choice([None, None, "0.7", "0.35", "0.01", "0.99", "0"])
        self.floor = draw.choice([None, None, "0.3", "0.5", "0.8", "none"])      # "none": a stage without a minimum
        self.gates = draw.random() < 0.35
        self.rows, self.outcomes, self.answers = [], {w: [] for w in self.ways}, {w: {} for w in self.ways}
        chances = {w: self.chances() for w in self.ways}
        separator = draw.choice([" ", "; ", ", ", " | ", ' "'])
        for n in range(size):
            text, expect = f"case{separator}{n}", self.cell()
            self.rows.append({"text": text, "gate": draw.choice(YES if self.gates and draw.random() < 0.1 else NO), "heldout": draw.choice(YES if draw.random() < 0.2 else NO), "label": expect})
            for way in self.ways:
                kind = draw.choices(["right", "wrong", "empty", "error"], chances[way])[0]
                answer = self.answer(kind, expect)
                self.answers[way][text] = answer
                self.outcomes[way].append("right" if kind == "empty" and not expect.strip() else kind)
        self.repeats = [draw.randrange(size) for _ in range(draw.choice([0, 0, 0, 1, 2, 2, 5]))]
        for at in self.repeats:
            self.rows.append(self.rows[at])
            for way in self.ways:
                self.outcomes[way].append(self.outcomes[way][at])
        self.apart = False      # whether each line has an id of its own
        self.blank = draw.choice([0, 0, 0, 1])

    def once(self):
        """The table without the lines that repeat an earlier one."""
        single = copy.copy(self)
        size = len(self.rows) - len(self.repeats)
        single.rows, single.outcomes = self.rows[:size], {way: said[:size] for way, said in self.outcomes.items()}
        return single

    def chances(self):
        """How often a function is right, wrong, empty or raises."""
        draw = self.draw
        return draw.choice([[1, 0, 0, 0], [0.9, 0.1, 0, 0], [draw.random(), draw.random(), draw.random(), 0], [draw.random(), draw.random(), draw.random(), draw.random() / 3], [0.5, 0.5, 0, 0], [0.1, 0.3, 0.6, 0], [0.4, 0, 0.5, 0.1]])

    def cell(self):
        draw = self.draw
        if draw.random() < 0.1:
            return draw.choice(["", " "])
        plain = {"word": draw.choice(WORDS), "number": draw.choice(["3", "3.0", "12", "0.5", "-4", "4155550122"]), "truth": draw.choice(["TRUE", "FALSE", "true", "False"])}[self.kind]
        return plain + " " * (draw.random() < 0.1)

    def answer(self, kind, expect):
        draw, cell = self.draw, expect.strip()
        if kind == "error":
            return RAISES
        if kind == "empty" or kind == "right" and not cell:
            return draw.choice([None, "", "  ", float("nan")])
        if kind == "right":
            return {"word": cell, "number": draw.choice([cell, float(cell)]) if self.kind == "number" else 0, "truth": cell.lower() == "true"}[self.kind]
        return {"word": draw.choice([w for w in WORDS if w != cell] + ["-" + (cell or "x")]), "number": draw.choice([77, 78.5, float(cell) + 1 if cell and self.kind == "number" else 79]), "truth": cell.lower() != "true"}[self.kind]

    def write(self, folder):
        code = ["nan = float('nan')", f"SAID = {self.answers!r}"]
        for way in self.ways:
            code.append(f"def {way}(text):\n    said = SAID[{way!r}][text]\n    if said == {RAISES!r}:\n        raise ValueError('not this one')\n    return said")
        with open(os.path.join(folder, "ways.py"), "w", encoding="utf-8") as file:
            file.write("\n\n\n".join(code) + "\n")
        with open(os.path.join(folder, "table.csv"), "w", encoding="utf-8", newline="") as file:
            rows = csv.DictWriter(file, ["id"] * self.apart + ["text", "gate", "heldout", "label"])
            rows.writeheader()
            for at, row in enumerate(self.rows):
                rows.writerow({"id": at, **row} if self.apart else row)
            for _ in range(self.blank):
                rows.writerow({})


class Reference:
    """What is so about a table: counts, scores, who is ahead, how sure that is and who may be adopted. ``w0`` is in use."""

    def __init__(self, table):
        self.table, self.ways, self.own = table, table.ways, table.ways[0]
        worth = {"right": Fraction(1), "empty": Fraction(table.empty or 0), "wrong": Fraction(0), "error": Fraction(0)}
        self.worth = {w: [worth[o] for o in table.outcomes[w]] for w in self.ways}
        self.score = {w: sum(self.worth[w]) / len(table.rows) for w in self.ways}
        if table.empty is not None:      # a score is kept with four decimals, and two that are the same there are level
            self.score = {w: round(float(score), 4) for w, score in self.score.items()}
        self.counts = {w: [table.outcomes[w].count(o) for o in ("right", "wrong", "empty", "error")] for w in self.ways}
        self.passed = {w: Fraction(self.counts[w][0], len(table.rows)) for w in self.ways}
        self.gate_failed = {w for w in self.ways if any(o != "right" for r, o in zip(table.rows, table.outcomes[w]) if r["gate"] in YES)}
        floor = Fraction(table.floor) if table.floor not in (None, "none") else 0
        self.barred = self.gate_failed | {w for w in self.ways if self.passed[w] < floor}
        fine = sorted((w for w in self.ways if w not in self.barred), key=lambda w: (-self.score[w], w))
        self.sure = self.sure_leads(self.own, [w for w in self.ways if w != self.own])
        best = fine[0] if fine else ""
        self.winner = best if best != self.own and best and (self.own in self.barred or self.score[best] > self.score[self.own]) else ""
        self.certain = bool(self.winner) and (self.own in self.barred or self.sure[self.winner])
        self.wrong = self.own in self.barred or self.certain        # what a command that is to fail on it fails on
        self.found = self.certain or self.own in self.gate_failed   # what `esoi check` fails on: a minimum that isn't reached yet is a goal, and a case that must pass is none
        self.first, self.fine = best, fine

    def split(self, one, other):
        return (sum(a > b for a, b in zip(self.worth[one], self.worth[other])), sum(a < b for a, b in zip(self.worth[one], self.worth[other])))

    def chance(self, one, other):
        """How often the differences add up to at least this much, either way, when the sign of each is a coin flip: counted sum by sum."""
        sums, leads = Counter({Fraction(0): 1}), [a - b for a, b in zip(self.worth[one], self.worth[other]) if a != b]
        for lead in leads:
            flipped = Counter()
            for one_sum, ways in sums.items():
                flipped[one_sum + lead] += ways
                flipped[one_sum - lead] += ways
            sums = flipped
        return Fraction(sum(ways for one_sum, ways in sums.items() if abs(one_sum) >= abs(sum(leads))), 2 ** len(leads))

    def corrected(self, one, others):
        """Holm's correction: ``{other: p}``."""
        out, least = {}, Fraction(0)
        for at, other in enumerate(sorted(others, key=lambda w: self.chance(one, w))):
            least = max(least, min(Fraction(1), (len(others) - at) * self.chance(one, other)))
            out[other] = least
        return out

    def sure_leads(self, one, others):
        """Whether the one of each pair that has the higher score is shown to be better."""
        found = {}
        for other, p in self.corrected(one, others).items():
            found[other] = p < FIRST_LOOK and self.score[one] != self.score[other]
        return found

    def text(self, way):
        """The answers of a way as they are compared."""
        return ["" if a is None or a != a else str(a).strip() for a in self.table.answers[way].values()]

    def matched(self, way):
        return any(o == "right" and r["label"].strip() for r, o in zip(self.table.rows, self.table.outcomes[way]))


def esoi(*words):
    """A command of ESOI in this process, as a person types it: ``(exit code, what it says)``."""
    from esoi.__main__ import main
    said = io.StringIO()
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        try:
            code = main(list(words))
        except SystemExit as end:
            code = end.code or 0
        except Exception as error:
            code = f"{type(error).__name__}: {error}"
    return code, said.getvalue()


def mismatches(seed, folder):
    """Every difference between what the commands say of the table of ``seed`` and what is so."""
    table = Table(seed)
    found = []

    def differs(cause, seen, wanted):
        if seen != wanted:
            found.append((cause, f"{table.name}: {seen!r}, and it is {wanted!r}"))

    place, path = os.getcwd(), list(sys.path)
    os.chdir(folder)
    try:
        table.write(folder)
        if table.repeats and comparable(table):      # the same lines are asked about first, and kept once each has an id of its own
            code, said = compare(table)
            differs("compare: it ends with 0", code, 0)
            of_compare(Reference(table), said, differs)
            differs("compare: a comparison with the same line twice isn't kept", (compare(table, "--keep", "asked")[0], os.path.exists("esoi.toml")), (2, False))
            table.apart = True
            table.write(folder)
        ask(table, seed, differs)
    finally:
        os.chdir(place)
        sys.path[:] = path
    return found


def comparable(table):
    return any(r["label"].strip() for r in table.rows) and not any(set(table.outcomes[w]) == {"error"} for w in table.ways)


def compare(table, *more):
    return esoi("compare", *[f"ways.py:{w}" for w in table.ways], "--cases", "table.csv", "--expected", "label", *(["--empty", table.empty] if table.empty is not None else []), "--input", "text", *more)


def ask(table, seed, differs):
    called = f"kept{seed}"
    code, said = compare(table, "--keep", called)
    if not comparable(table):
        return differs("compare: what can't be compared is refused", code, 2)
    ref = Reference(table)
    differs("compare: it ends with 0", code, 0)
    if code != 0:
        return
    of_compare(ref, said, differs)
    with open("esoi/README.md", encoding="utf-8") as file:
        differs("page: it shows the comparison at once", "| 1 | " in file.read(), True)
    if table.floor:
        stage(table.floor)
    of_leaderboard(ref, differs)
    of_choice(ref, called, differs)
    of_page(ref, ref.own, differs)
    if ref.winner:
        of_staying(ref, called, differs)
        of_decision(ref, differs)


def of_staying(ref, called, differs):
    """What is said once somebody decided, with a name and a reason, to stay with the one in use: nothing is wrong for as long as the results are those that were decided on, unless it may not be used."""
    stay = ("override", called, "--implementation", ref.own, "--why", "The staff can read it", "--by", "Ana", "--apply")
    commands = [("leaderboard", "--strict"), ("select", "--promote", "--dry-run"), ("check",)] + [("cascade", "--strict")] * bool(ref.table.floor)
    out = ref.own in ref.barred

    def said(when, wrong, words):
        for command in commands:
            differs(f"{when}: exit code of {command[0]}", esoi(*command)[0], int(ref.found if wrong and command[0] == "check" else ref.wrong if wrong else out))
        line = next((x for x in esoi("check", "--findings")[1].splitlines() if x.strip().startswith("S10 ")), "")
        differs(f"{when}: S10 says who and why", words in line and "Ana chose" in line and "The staff can read it" in line, not out and (ref.certain or not wrong))

    differs("staying: it is written", esoi(*stay)[0], 0)
    said("staying", False, "comes back when the results change")
    path = "esoi/solutions.csv"
    with open(path, encoding="utf-8") as file:
        text = file.read()
    with open(path, "w", encoding="utf-8") as file:
        file.write(re.sub(r"on cases \w+", "on cases 0ther", text))
    said("staying, other results", True, "the results have changed since")
    differs("staying: it is decided again", esoi(*stay)[0], 0)
    said("staying again", False, "comes back when the results change")
    differs("staying: it is lifted", esoi("override", called, "--lift", "--why", "They use the other now", "--by", "Ana", "--apply")[0], 0)


def of_compare(ref, said, differs):
    table = ref.table
    lines = [line.split() for line in said.split("Kept as")[0].splitlines()]
    header = next(line for line in lines if line[:3] == ["right", "wrong", "empty"])
    for way in ref.ways:
        cells = dict(zip(header, next(line for line in lines if line[:1] == [way] and len(line) == len(header) + 1)[1:]))
        differs("compare: counts", [int(cells.get(o, 0)) for o in ("right", "wrong", "empty", "error")], ref.counts[way])
        if table.empty is not None:
            differs("compare: score", near(cells.get("score"), ref.score[way]), True)
    differs("compare: a repeated line is said", "an earlier one" in said, bool(table.repeats) and not table.apart)
    single = ref if table.apart else Reference(table.once())
    differs("compare: an empty line is said", bool(re.search(r"line.* only empty cells", said)), bool(table.blank))
    for way in ref.ways:
        differs("compare: a failed gate is said", bool(re.search(rf"^{way} .*may not be adopted", said, re.M)), way in ref.gate_failed)
    if not any(map(ref.matched, ref.ways)):
        return differs("compare: nothing is right", "No answer of any of these functions is the expected one" in said and "does better" not in said, True)
    others = ref.ways[1:]
    for other in others:
        more, less = ref.split(ref.own, other)
        lead = ref.score[ref.own] - ref.score[other]
        best = ref.own if lead > 0 else other
        start = f"{ref.own} does better on {more}, {other} on {less}."
        line = next((x for x in said.splitlines() if x.startswith((start, f"{ref.own} and {other} "))), "")
        if (max(lead, 0) > 0, lead == 0, ref.sure[other]) != (single.score[ref.own] > single.score[other], single.score[ref.own] == single.score[other], single.sure[other]) and more + less:
            wanted = "Who is ahead depends on the lines that repeat an earlier one"
        elif ref.text(ref.own) == ref.text(other) and table.outcomes[ref.own] == table.outcomes[other]:
            wanted = "give the same answer to every one"
        elif not more + less:
            wanted = "neither does better on any"
        elif not lead:
            wanted = "They come out level"
        else:
            wanted = f"So {best} is better" if ref.sure[other] else f"{best} is ahead, but not by enough to expect the same on other cases"
        differs("compare: who is ahead and how sure", (bool(re.search(wanted, line)), " is better on " in line), (True, wanted.startswith("So ")))
        if "of 100 such files" in line:
            per = ref.chance(ref.own, other)
            times = {f"about {n}" for n in (round(100 * float(per) - 1e-6), round(100 * float(per) + 1e-6))} if per >= Fraction(1, 100) else {"fewer than 1"}
            differs("compare: how often by chance", any(f", {n} of 100" in line for n in times), True)


SAME = {"AHEAD": "WIN", "BEHIND": "LOSS"}      # the same verdict where the lead isn't sure


def of_leaderboard(ref, differs):
    code, said = esoi("leaderboard", "--strict")
    differs("leaderboard: exit code of --strict", code, int(ref.wrong))
    for way in ref.ways:
        row = next((line for line in said.splitlines() if re.match(rf"  [* ] {way} ", line)), "")
        shown = re.search(r"score (\S+) \((\d+)/(\d+) passed\)", row) if ref.table.empty is not None else re.search(r"(\d+)/(\d+)", row)
        total = len(ref.table.rows)
        differs("leaderboard: result", shown and shown.groups()[-2:], (str(ref.counts[way][0]), str(total)))
        if ref.table.empty is not None:
            differs("leaderboard: score", near(shown and shown.group(1), ref.score[way]), True)
    label = next((line for line in said.splitlines() if line.startswith("Component kept")), "").partition(") ")[2].partition(":")[0]
    if ref.winner:
        wanted = "LOSS"
    elif ref.own in ref.barred:
        wanted = "GATE FAILED" if ref.own in ref.gate_failed else "BELOW MINIMUM"
    else:
        wanted = ""
    word = label.split(" ")[0].rstrip(",")
    differs("leaderboard: verdict", label.startswith(wanted) if wanted not in ("", "LOSS") else SAME.get(word, word) in ([wanted] if wanted else ["WIN", "TIE"]), True)
    second = next((line for line in said.partition("By solution")[2].splitlines() if re.match(r"  [A-Z].* kept", line)), "").partition(" kept")[0].strip()
    differs("leaderboard: one verdict", label, second)
    differs("leaderboard: who is to replace what is in use", replaced(ref, said, "! "), ref.winner)
    for passed, total, low, high in re.findall(r"(\d+)/(\d+) \(95% ([\d.]+) to ([\d.]+)\)", said):
        differs("leaderboard: the interval holds its own rate", float(low) <= int(passed) / int(total) <= float(high) and low != high, True)
    level = [w for w in ref.fine if ref.winner and w != ref.winner and ref.score[w] == ref.score[ref.winner]]
    prefers = re.search(r"The metric prefers w\d((?: and w\d)*) equally", said)
    differs("leaderboard: who else is as good", re.findall(r"w\d", prefers.group(1)) if prefers else [], level)
    if ref.winner:
        differs("leaderboard: how sure", certain(said), ref.certain)
    corrected = ref.corrected(ref.own, ref.ways[1:])
    for other in ref.ways[1:]:
        for shown in re.findall(rf"(?:{ref.own} is (?:better than|ahead of) {other}|{other} is (?:better than|ahead of) {ref.own})\b[^)]*?, p=([\d.e-]+)", said):
            differs("leaderboard: p", abs(float(shown) - float(corrected[other])) <= 0.006 * float(corrected[other]), True)


def near(shown, score):
    """Whether a printed score is the one meant, with three decimals."""
    return shown is not None and abs(float(shown) - float(score)) <= 0.00056


def replaced(ref, said, before=""):
    """The way that a command says is to replace the one in use."""
    found = re.search(rf"{re.escape(before)}(w\d) (?:beats|is ahead of|is to replace) the selected {ref.own}\b", said)
    return found.group(1) if found else ""


def certain(said):
    line = next(line for line in said.splitlines() if re.search(r"w\d (?:beats|is ahead of|is to replace) the selected", line))
    return "not by enough" not in line


def of_choice(ref, called, differs):
    code, said = esoi("select", "--promote", "--dry-run")
    differs("promote: exit code", code, int(ref.wrong))
    differs("promote: who", replaced(ref, said) if "Not promoted" not in said else "", ref.winner)
    if ref.winner and replaced(ref, said):
        differs("promote: how sure", certain(said), ref.certain)
    if ref.table.floor:
        code, said = esoi("cascade", "--strict")
        differs("cascade: exit code", code, int(ref.wrong))
        prefers = re.search(r"the metric prefers (w\d)", said, re.I)
        differs("cascade: who", prefers.group(1) if prefers else "", ref.winner)
    code, said = esoi("check", "--write-docs")
    differs("check: exit code", code, int(ref.found))
    code, said = esoi("check", "--findings")
    differs("check: S10 names it", replaced(ref, "\n".join(line for line in said.splitlines() if "S10 " in line)), ref.winner)


def of_decision(ref, differs):
    """What is said once the best one was adopted: nothing is left to change, and the page shows what is in use without a further command."""
    differs("decision: it is adopted", esoi("select", "--promote")[0], 0)
    for words in (("leaderboard", "--strict"), ("select", "--promote", "--dry-run"), ("cascade", "--strict"), ("check",)):
        differs(f"decision: nothing is left for {words[0]}", esoi(*words)[0], 0)
    of_page(ref, ref.winner, differs)


def of_page(ref, own, differs):
    with open("esoi/README.md", encoding="utf-8") as file:
        page = file.read()
    if "Nothing is written here yet" in page:
        return differs("page: it shows the comparison", False, True)
    shown = {}
    for line in page.splitlines():
        if row := re.match(r"\| \d+ \| [^|]*?(w\d)[^|]* \| ([^|]*) \| [^|]* \| ([^|]*) \|", line, re.I):
            shown[row.group(1).lower()] = (row.group(2), row.group(3).strip())
    ranked = sorted(ref.ways, key=lambda w: (-ref.score[w], w))
    differs("page: which ways", list(shown), ranked[:3] + [own] * (own not in ranked[:3]))
    for way, (cell, used) in shown.items():
        right = f"({ref.counts[way][0]} of {len(ref.table.rows)} cases)"
        wanted = f"score {float(ref.score[way]):.2f} {right}" if ref.table.empty is not None else f"{100 * float(ref.score[way]):.0f}% {right}"
        differs("page: result", cell.replace(", may not be adopted", ""), wanted)
        differs("page: who may be adopted", "may not be adopted" in cell, way in ref.barred)
        differs("page: what is in use", used == "selected", way == own)
    sure = next((line for line in page.splitlines() if line.startswith("How sure: ")), "")
    others = [w for w in ref.fine if w != ref.first]
    if not others:
        return differs("page: how sure", sure, "")
    level = [w for w in others if ref.score[w] == ref.score[ref.first]]
    leads = ref.sure_leads(ref.first, others)
    wanted = "are level" if level else "not yet" if not all(leads.values()) else "large enough"
    differs("page: how sure", wanted in sure, True)


HELD_OUT = 0.3
SCORER = '''from esoi import register
for way in ("w0", "w1", "w2"):
    register("KEPT", way, f"ways.py:{way}")


def adapt(target, meter):
    def fn(kind, said):
        found = dict(target(said))
        meter.cost_usd += found.pop("cost")
        return found
    return fn


def score_case(fn, case):
    return fn("x", case["args"]["said"])
'''


class Runs:
    """Three ways, each run once or several times on the same cases, judged by passes, by a graded score or by a score that counts the cost, with or without a part of the cases held out. ``w0`` is in use."""

    def __init__(self, seed):
        draw = random.Random(f"runs {seed}")
        self.name, self.called, self.ways = f"runs {seed}", f"tried{seed}", ["w0", "w1", "w2"]
        self.by, self.held_out = draw.choice(["passes", "score", "cost"]), draw.choice([0, HELD_OUT, HELD_OUT])
        self.cases = [f"k{draw.randrange(10 ** 6)}" for _ in range(draw.choice([1, 2, 3, 6, 10, 16, 40]))]
        self.times = {w: draw.choice([1, 1, 2, 3]) for w in self.ways} if draw.random() < 0.6 else dict.fromkeys(self.ways, 1)
        self.budget = draw.choice([0.02, 0.000002])      # dollars for a case: also so little that a run costs less than a hundredth of a cent
        self.said = {c: {} for c in self.cases}
        for way in self.ways:
            good, dear = draw.choice([0.2, 0.5, 0.8, 1]), draw.choice([0.0, 0.005, 0.95, 4]) * self.budget      # also cases dearer than the budget, which count no less than nothing
            for case in self.cases:
                self.said[case][way] = [{"ok": draw.random() < good, "score": round(min(1, max(0, good + draw.uniform(-0.4, 0.4))), draw.choice([1, 3])), "cost": round(draw.random() * dear, 10)} for _ in range(self.times[way] + 1)]      # the last one is what it answers when somebody tries again

        self.staged = draw.random() < 0.5      # whether a stage of the metric decides
        self.tried_again = draw.random() < 0.6      # whether somebody goes on trying what failed, and records the same code once more
        self.few = []      # the cases ``w0`` was run on, where it has only a sample and its rivals have a run of every case too
        self.sampled = not self.held_out and not self.staged and len(self.cases) >= 6 and draw.random() < 0.7
        if self.sampled:
            self.times = dict.fromkeys(self.ways, 1)

    def worth(self, way, case, at):
        """What one run of a case is worth, in millionths, with what that case itself cost."""
        said = self.said[case][way][at]
        if self.by == "passes":
            return 10 ** 6 * said["ok"]
        if self.by == "score":
            return round(10 ** 6 * said["score"])
        return round(10 ** 6 * (0.7 * said["score"] + 0.3 * max(0, 1 - said["cost"] / self.budget)))

    def mean(self, way, cases):
        """The result of a way on some of the cases, over every run of it, with four decimals."""
        return round(sum(self.worth(way, c, at) for c in cases for at in range(self.times[way])) / (len(cases) * self.times[way] * 10 ** 6), 4)

    def lead(self, way, case):
        """By how much a way did better than ``w0`` on a case: passes over the same number of the newest runs of each, scores over every run."""
        if self.by == "passes":
            both = min(self.times["w0"], self.times[way])
            return sum(self.said[case][way][self.times[way] - at]["ok"] - self.said[case]["w0"][self.times["w0"] - at]["ok"] for at in range(1, both + 1))
        return round(sum(self.worth(way, case, at) for at in range(self.times[way])) / self.times[way]) - round(sum(self.worth("w0", case, at) for at in range(self.times["w0"])) / self.times["w0"])

    def write(self, folder):
        code = ["import sys"] + [f"def {w}(said):\n    return said['{w}'][sys.run_of_a_way]" for w in self.ways]
        put(folder, "ways.py", "\n\n\n".join(code) + "\n")
        put(folder, f"evaluation/components/{self.called}/score.py", SCORER.replace("KEPT", self.called))
        put(folder, f"evaluation/components/{self.called}/cases.json", json.dumps([{"id": c, "args": {"said": said}} for c, said in self.said.items()]))
        weights = {"passes": "", "score": "weights = { accuracy = 1 }\n", "cost": f"weights = {{ accuracy = 0.7, cost = 0.3 }}\ncost_per_case_usd = {self.budget:.6f}\n"}[self.by]
        with open(os.path.join(folder, "esoi.toml"), "a", encoding="utf-8") as file:
            file.write((f"\n[balance.{self.called}]\n{weights}" if weights else "") + (f"\n[selection]\nholdout = {self.held_out}\n" if self.held_out else ""))


def stage(floor):
    """The metric gets one stage, with a minimum unless ``floor`` is ``none``."""
    path = "esoi/metrics.csv"
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    rows[0]["cascading_conditionals"] = f"whole [sample=full | real=yes | tier=1{'' if floor == 'none' else f' | min-pass-rate={floor}'}]"
    with open(path, "w", encoding="utf-8", newline="") as file:
        out = csv.DictWriter(file, rows[0])
        out.writeheader()
        out.writerows(rows)


def put(folder, name, text):
    with open(os.path.join(folder, name), "w", encoding="utf-8") as file:
        file.write(text)


def flips(leads):
    """How often the leads add up to at least this much, either way, when the sign of each is a coin flip."""
    sums = Counter({0: 1})
    for lead in filter(None, leads):
        sums = sum((Counter({total + sign * lead: n for total, n in sums.items()}) for sign in (1, -1)), Counter())
    return Fraction(sum(n for total, n in sums.items() if abs(total) >= abs(sum(leads))), 2 ** sum(map(bool, leads)))


def run_mismatches(seed, folder):
    """Every difference between what the leaderboard, the promotion and the check say of the runs of ``seed`` and what is so."""
    runs, found = Runs(seed), []

    def differs(cause, seen, wanted):
        if seen != wanted:
            found.append((cause, f"{runs.name}: {seen!r}, and it is {wanted!r}"))

    place, path = os.getcwd(), list(sys.path)
    os.chdir(folder)
    try:
        put(folder, "ways.py", "\n\n\n".join(f"def {w}(x):\n    return '{w}'" for w in runs.ways) + "\n")
        put(folder, "table.csv", "x,y\n" + "".join(f"{w},{w}\n" for w in runs.ways))
        subprocess.run([sys.executable, "-m", "esoi", "compare", *[f"ways.py:{w}" for w in runs.ways], "--cases", "table.csv", "--expected", "y", "--input", "x", "--keep", runs.called], check=True, capture_output=True)      # its code would stay loaded here
        for name in ("results.csv", "per_case.csv", "runs.csv"):
            put(folder, f"evaluation/components/{name}", "")
        runs.write(folder)
        if runs.staged:
            stage("none")
        for words in (["init", "-q", "."], ["add", "-A"], ["-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "all"]):
            subprocess.run(["git", *words], check=True)
        if runs.sampled:
            sys.run_of_a_way = 0
            for way in runs.ways:
                esoi("run", runs.called, "--impl", way, "--fresh", "--record", "--keep-going", "--sample", "5")
            with open("evaluation/components/per_case.csv", encoding="utf-8") as file:
                runs.few = [row["case_id"] for row in csv.DictReader(file) if row["impl"] == "w0" and row["sample"]]
        for way in runs.ways[runs.sampled:]:
            for at in range(runs.times[way]):
                sys.run_of_a_way = at
                esoi("run", runs.called, "--impl", way, *(["--fresh"] if at else []), "--record", "--keep-going")
            if runs.tried_again:
                sys.run_of_a_way = runs.times[way]
                esoi("run", runs.called, "--impl", way)
                differs("runs, record: nothing is new", "Nothing new to record" in esoi("run", runs.called, "--impl", way, "--record", "--keep-going")[1], True)
        of_runs(runs, differs)
    finally:
        os.chdir(place)
        sys.path[:] = path
        sys.modules.pop("ways", None)
    return found


def is_held_out(case, share):
    return int.from_bytes(hashlib.sha256(case.encode()).digest()[:8], "big") / 2 ** 64 < share


def of_runs(runs, differs):
    held = [c for c in runs.cases if is_held_out(c, runs.held_out)]
    rest = [c for c in runs.cases if c not in held]
    parts = [held, rest] if runs.held_out else [runs.few or runs.cases]
    choose = runs.cases if runs.few else parts[-1]      # two that are ahead are compared with each other on every case both have
    told = all(parts)
    ahead, behind, chance = {}, {}, {}
    if told:
        for way in ("w1", "w2"):
            gaps = [runs.mean(way, part) - runs.mean("w0", part) for part in parts]
            ahead[way], behind[way] = all(g > 0 for g in gaps), all(g < 0 for g in gaps)
            chance[way] = flips([runs.lead(way, c) for c in parts[0]])
        first, second = sorted(chance, key=chance.get)
        chance[first] = min(Fraction(1), 2 * chance[first])
        chance[second] = max(chance.values())
    best = max((w for w in ahead if ahead[w]), key=lambda w: runs.mean(w, choose), default="")
    level = [w for w in ahead if best and ahead[w] and runs.mean(w, choose) == runs.mean(best, choose)]
    sure = {w: chance[w] < FIRST_LOOK and sum(runs.lead(w, c) for c in parts[0]) > 0 for w in level}
    said = esoi("leaderboard")[1]
    label = next((x for x in said.splitlines() if x.startswith(f"Component {runs.called} ")), "").partition(") ")[2].split(" ")[0].rstrip(":,")
    differs("runs, leaderboard: verdict", SAME.get(label, label), "UNMEASURED" if not told else "LOSS" if best else "WIN" if all(behind.values()) else "TIE")
    differs("runs, leaderboard: why there is no verdict", "is held out" in said, not told)
    for way, p in chance.items():
        for shown in re.findall(rf"(?:w0 is (?:better than|ahead of) {way}|{way} is (?:better than|ahead of) w0)\b[^)]*?, p=([\d.e-]+)", said):
            differs("runs, leaderboard: p", abs(float(shown) - float(p)) <= 0.006 * float(p), True)
    for way in runs.ways:
        row = next((x for x in said.splitlines() if re.match(rf"  [* ] {way} ", x)), "")
        run_on = runs.few if runs.few and way == "w0" else runs.cases
        passes = sum(one["ok"] for c in run_on for one in runs.said[c][way][:runs.times[way]])
        differs("runs, leaderboard: result", f"{passes}/{len(run_on) * runs.times[way]}" in row and (runs.times[way] == 1 or f"in {runs.times[way]} runs" in row), True)
    for command, words in (("leaderboard", said), ("promote", esoi("select", "--promote", "--dry-run")[1]), ("check", "\n".join(x for x in esoi("check", "--findings")[1].splitlines() if "S10 " in x))):
        who = re.search(r"(w\d) (?:beats|is ahead of|is to replace) the selected w0\b", words)
        differs(f"runs, {command}: who", who.group(1) in level if who else "", bool(level) or "")
        if who and level:
            differs(f"runs, {command}: how sure", certain(words), sure.get(who.group(1)))
