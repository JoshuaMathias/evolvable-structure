"""Random results noted by hand, and what every command has to say about them, worked out here in plain Python without any code of ESOI.

Numbers of any size and sign, with more or with less being better, and somebody who changes their mind: a way chosen before the numbers, a note taken back, and the other direction said later.
``mismatches(seed, folder)`` returns every difference as ``(cause, what was seen)``."""
import contextlib
import csv
import io
import itertools
import os
import random
import re

from esoi.__main__ import main
from esoi.structure.intent_registry.template_sync.interface import bundled_stamp, template_version

WAYS = ["Ask ten customers", "Tuesday market", "Leave a note"]


def ident(way):
    return way.lower().replace(" ", "-")


class Notes:
    """What somebody notes of each way, one number a day, and which way is better in the end."""

    def __init__(self, seed):
        draw = random.Random(seed)
        self.ways = WAYS[:draw.choice([2, 2, 3])]
        self.lower, self.turned = draw.random() < 0.5, draw.random() < 0.3      # turned: the other direction was said first
        middle, wide, places = draw.choice([(0, 3, 0), (0, 1, 2), (-40, 9, 1), (1200, 300, 0), (0.5, 0.4, 2), (3, 1, 0)])
        lift = {way: draw.choice([0, 0, 1, 3]) * wide for way in self.ways}
        self.values = {way: [round(middle + lift[way] + draw.uniform(-wide, wide), places) + 0 for _ in range(draw.randint(4, 6))] for way in self.ways}
        self.own = draw.choice(["", self.ways[0]])
        self.back = draw.random() < 0.3      # one note is taken back again

    def chance(self, one, other):
        """How often two groups of these sizes, drawn from all their numbers, differ at least this much."""
        whole, size = self.values[one] + self.values[other], len(self.values[one])
        lead = lambda first: abs(sum(first) / size - (sum(whole) - sum(first)) / (len(whole) - size))  # noqa: E731
        seen = lead(self.values[one])
        all_of_them = [lead(group) for group in itertools.combinations(whole, size)]
        return sum(found >= seen - 1e-9 for found in all_of_them) / len(all_of_them)


def esoi(folder, *words):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            code = main(["--config", folder, *words])
        except SystemExit as error:
            code = error.code
    return code, out.getvalue()


def project(notes, folder):
    with open(os.path.join(folder, "esoi.toml"), "w", encoding="utf-8") as file:
        file.write(f"records.template_version = {template_version(bundled_stamp())}\n")
    say = lambda *words: esoi(folder, *words)  # noqa: E731
    say("intent", "add", "bread", "--vision", "Neighbours buy my bread", "--apply")
    say("new", "solution", "find-buyers", "Find people who buy bread", "--apply")
    for way in notes.ways:
        say("new", "implementation", "find-buyers", way, "--apply")
    say("new", "metric", "find-buyers", "Points", "--lower-is-better" if notes.lower != notes.turned else "--higher-is-better", "--apply")
    if notes.own:
        assert say("specs", "set", "find-buyers", "selected", ident(notes.own), "--by", "person")[0] == 0
    for at in range(6):
        for way in notes.ways:
            for value in notes.values[way][at:at + 1]:
                code, said = say("attest", "find-buyers", way, f"--result={value}")
                assert code == 0, said
    if notes.turned:      # the last note says the other direction again
        last = notes.ways[-1]
        say("attest", "find-buyers", last, "--undo")
        assert say("attest", "find-buyers", last, f"--result={notes.values[last][-1]}", "--lower-is-better" if notes.lower else "--higher-is-better")[0] == 0
    if notes.back:
        say("attest", "find-buyers", notes.ways[-1], "--result=7")
        code, said = say("attest", "find-buyers", notes.ways[-1], "--undo")
        assert code == 0, said
    for _ in range(9):      # what is asked before a figure: each note was an event of its own, under the same conditions
        asked = re.search(r'`esoi answer find-buyers "([^"]+): YOUR ANSWER" --apply`', say("leaderboard")[1])
        if not asked:
            break
        say("answer", "find-buyers", f"{asked[1]}: yes", "--apply")
    return say


def mismatches(seed, folder):
    """Every difference between what the commands say and what is so."""
    notes, found = Notes(seed), []
    say = project(notes, folder)
    board, choice = say("leaderboard")[1], say("select", "find-buyers", "--promote")[1]
    mean = {way: sum(values) / len(values) for way, values in notes.values.items()}
    best = (min if notes.lower else max)(mean.values())
    first = [way for way in notes.ways if abs(mean[way] - best) < 1e-9]
    rest = [way for way in notes.ways if way not in first]
    odds = min(1, max([notes.chance(first[0], way) for way in rest], default=1) * (len(notes.ways) - 1))

    def differs(cause, wrong):
        if wrong:
            found.append((cause, f"seed {seed}, {'lower' if notes.lower else 'higher'} is better{', said last' if notes.turned else ''}, in use {notes.own or 'none'}, {notes.values}, odds {odds:.4f}\n{board}"))
    sure = len(first) == 1 and odds < 0.05
    differs("which way is better", f"{'lower' if notes.lower else 'higher'} counts as better" not in board)
    differs("another direction is said", notes.turned != ("before that" in board))
    for way in notes.ways:
        if set(notes.values[way]) <= {0, 1}:      # shown as a count of tries
            differs("a count of tries", f"{sum(map(int, notes.values[way]))} in {len(notes.values[way])} tries" not in board)
            continue
        shown = re.search(rf"^  [ *] {ident(way)} +(-?[\d.,]+) on average \((\d+) results", board, re.M)
        differs("an average or a count", not shown or int(shown[2]) != len(notes.values[way]) or abs(float(shown[1].replace(",", "")) - mean[way]) > max(0.0006, abs(mean[way]) * 0.0051))
    if len(first) > 1:
        differs("a tie", "are level" not in board or "proposed" in board + choice)
        return found
    winner = ident(first[0])
    differs("who is ahead", f"{winner} is ahead" not in board and f"{winner} has the better average so far" not in board)
    differs("how sure", sure != ("chance alone would rarely" in board))
    loses = not notes.lower and best < 0      # every way is below nothing: whether to do any of them comes first
    differs("every way loses", loses != ("every way loses" in board))
    for text in (board, choice):
        differs("what is proposed", (sure and not loses and first[0] != notes.own) != bool(re.search(rf"proposed: {winner}|{winner} is proposed", text)) or bool(re.search(rf"proposed: (?!{winner})[a-z]", text)))
    return found
