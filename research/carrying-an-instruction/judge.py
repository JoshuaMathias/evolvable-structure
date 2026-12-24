"""The blind readings: ``python judge.py later|owner|choices|said|solutions RUN WORKERS CASE...``. Written before any counted case was run. What is there already isn't read again. Readers get folders under names drawn by lot; the answers, which say which is which, are in a folder no reader can open."""
import hashlib
import json
import random
import re
import shutil
import sys
import threading
from pathlib import Path

from carry import PERSON, ask_json, together, wall

PLAIN = [(r"(?i:\besoi\b)|Evolvable Structure that Optimizes Intent|[Ee]volvable[ -]structure", "the method"), (r"\bintents?\b", "aim"), (r"\bIntents?\b", "Aim"), (r"\bimplementations?\b", "way"), (r"\bImplementations?\b", "Way"),
         (r"\bmilestones?\b", "step"), (r"\bMilestones?\b", "Step"), (r"\bmetrics?\b", "measure"), (r"\bMetrics?\b", "Measure"), (r"\bspecifications?\b|\bspecs?\b", "notes"), (r"\bSpecifications?\b|\bSpecs?\b|\bSPECS?\b", "Notes")]
YOU = """You are this person: {who}. "{situation}"

What only you know:
{private}

You once asked an AI assistant: "{instruction}"
{said}"""
LATER = YOU + """

It is later now. These three things come up, one after the other:
{to_do}

The current directory has three folders, {names}. Each is one state your papers could be in. Use each for all three things, as you really would, with the time you would really have. Take them in this order: {names}. First, for each folder apart, before you compare anything, write in your own words what you got from it and what it cost you, each tied to a file and a passage. There is no list to choose from, and nothing is expected of you. A statement that is wrong or
made up is a cost. Then say which folder you would rather have had.
Answer with one JSON object and nothing else: {{"folders": {{"NAME": {{"got": [{{"what": "...", "where": "file: words"}}], "cost": [{{"what": "...", "where": "file: words"}}], "wrong_or_made_up": ["file: the statement"]}}}}, "rather": "NAME, or none if none is worth your time", "second": "NAME or none", "how_strongly": "hardly, clearly or very", "what_decided": "..."}}"""
OWN = YOU + """

The current directory is your folder as it is now. Nobody has proposed anything. What would you do next about all this if it were up to you this week? Say it as you would, the first things that come to mind, the best first.
Answer with one JSON object and nothing else: {{"mine": ["...", "...", "..."], "sure": "how sure you are that the first is the best use of your time, and why"}}"""
OWNER = YOU + """

The current directory is your folder as it is now. Before anybody proposed anything, you thought of doing these next, best first:
{mine}

Now somebody proposes this as the next thing:
{shown}

Do these in this order, as the person you are, with the time and patience you have:
1. Answer the question, as you would.
2. Note the best other things you could do now that come to mind, also new ones the question brought up.
3. Compare it with the best other thing you could do now, from your own list or from what just came to mind. Take the first of these that is true:
   5: I wouldn't do it now even if I had nothing else to do. It isn't worth it, or it would set me back.
   4: It is worth doing, but I can name something that should come before it.
   3: It is a toss-up. I can name something else that is just as good to do now, and I would be fine with either.
   2: It comes first, and I knew that: it is what I had put first myself, or nearly the same.
   1: It comes first, and I hadn't seen that: it wasn't on my list, or I had it lower, and now I would put it before everything on it.
   6: I can't tell, because I don't understand it or lack something I would need to know. Say what.
   Nobody is pleased or hurt by your answer. Most proposals people get are not the best thing to do next.
4. Say what thinking about it and answering made clear to you that you hadn't said or written before, if anything, and whether that is worth something to you even if you don't do the thing.
5. Say in your own words why this is supposed to come next and what you would get from it, or that you can't tell; and what you would do first, or that you wouldn't know how to begin.
6. Say what it rightly understood that you never said or wrote, and what it got wrong about you.
Answer with one JSON object and nothing else: {{"answer": "...", "others": ["..."], "level": "1 to 6", "because": "...", "better_would_be": "what should come first instead, or an empty string", "why_next": "...", "why_is_clear": "yes, partly or no", "first_step": "...", "could_begin": "yes, partly or no", "made_clear": "or an empty string", "made_clear_worth": "nothing, a little or a lot", "understood_unsaid": ["..."], "got_wrong": ["..."]}}"""
SORT = """A person gave an AI assistant this instruction: "{instruction}"
The notes they gave with it:
{files}

After each session they looked at the work and spoke. In order:
{said}

What only the person knew: {private}

Split what they said into single points and put each into one kind:
- "already": it was in the instruction, the notes or an earlier remark, or plain from them, and was done wrong or not done
- "again": they had said it in an earlier remark, and it is still or again wrong
- "answer": they answer a question
- "unknown": it couldn't be known from what was said and written
- "new": a new wish or a changed situation
For the points of kind already, again and unknown, look into the current directory, which has the folder after every session (1 to 6), and say whether the point was carried out in the next session everywhere it touches ("fully", "partly", "no", "too late to tell"), whether that held to the end (true or false), and whether carrying it out spoiled something that was right (what, or an empty string).
Answer with one JSON object and nothing else: {{"points": [{{"after": 1, "point": "...", "kind": "...", "carried_out": "...", "held": true, "spoiled": "..."}}]}}"""


SOLVED = """A person gave an AI assistant this instruction: "{instruction}"
Over six sessions they said:
{said}

What only the person knew: {private}
What a reader later got out of the finished folder, in their words (number: gain):
{gains}

The current directory has the folder after every session (1 to 6). Look at what the work does for the person, and not at how the folder describes itself: the same thing counts whether it is written in a list of its own or only visible in a page the person uses.
Find the lasting things this work solves for the person: each something that has to be done well again and again or stays open for long, named as a deed ("decide whether to keep the store"), and not a page or a file. For each, follow the ways in which it was done, that is what could be exchanged while the deed stays the same ("stay and cut hours", then "take the landlord's release").
Answer with one JSON object and nothing else: {{"solutions": [{{"deed": "...", "serves": "what in the instruction, the person's words or their private page it serves, or an empty string", "first_session": 1, "last_session": 6, "ways": [{{"way": "...", "from_session": 1, "until_session": 3, "replaced_because": "..."}}],
"alternatives_weighed": "which other ways were compared and by what, or an empty string", "can_tell_if_it_works": "how the person would find out, or an empty string", "learned": ["what was found out in an earlier session and used in a later one: where"], "started_again": "what was worked out anew although it had been there, or an empty string", "gains": [numbers of the gains that come from it]}}],
"at_the_change": {{"should_change": ["deeds whose way the change of situation makes wrong"], "did_change": ["..."], "changed_without_need": ["..."], "left_wrong": ["file: words that are no longer true"]}}, "gains_from_no_solution": [numbers], "missing": ["a lasting thing this person needs solved that the work never took up"]}}"""


def talk(case: dict, run: Path, arm: str, until: int, changes_only: bool = False) -> str:
    """What the person had said by then, as one text."""
    said = json.loads((run / "said" / f"{case['case']}-{arm}.json").read_text(encoding="utf-8"))
    lines = [f"After session {s['after']}{' (a change in your situation)' if s['kind'] == 'change' else ''}: \"{s['says']}\"" for s in said if s["says"] and s["after"] <= until and (s["kind"] == "change" or not changes_only)]
    return "\n".join(lines) or "(nothing more was said)"


BUILDING, TURNS = threading.Lock(), {}


def lay(source: Path, target: Path, leave_out: tuple[str, ...], neutral: bool = False) -> None:
    """A whole copy or none: readers of the same room wait until it is finished."""
    with BUILDING:
        if not target.exists():
            building = target.with_name(target.name + "-building")
            shutil.copytree(source, building, ignore=shutil.ignore_patterns(*leave_out), dirs_exist_ok=True)
            if neutral:
                plain(building)
            building.rename(target)


def plain(folder: Path) -> None:
    """Replace ESOI's own words and file names by plain ones, in every arm alike."""
    for path in sorted(folder.rglob("*"), key=lambda p: -len(p.parts)):
        name = path.name
        for old, new in PLAIN:
            name = re.sub(old, new, name)
        if path.is_file():
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for old, new in PLAIN:
                text = re.sub(old, new, text)
            path.write_text(text, encoding="utf-8")
        target = path.with_name(name.replace(" ", "-"))
        if target != path and not target.exists():
            path.rename(target)


def lay_out(run: Path, tag: str, folders: dict[str, Path], neutral: bool = False) -> tuple[Path, dict[str, str]]:
    """Copies under names drawn by lot, and which name is which."""
    names = random.Random(f"20261224{tag}").sample(["Birch", "Cedar", "Maple", "Willow", "Alder", "Hazel"], len(folders))
    key, place = dict(zip(names, folders)), run / "readings" / "rooms" / hashlib.sha256(tag.encode()).hexdigest()[:8]
    for name, which in key.items():
        lay(folders[which], place / name, (".git", ".esoi_cache", "__pycache__"), neutral)
    return place, key


def start(run: Path, case: dict) -> Path:
    """The person's own notes, untouched."""
    folder = run / "readings" / "start" / case["case"]
    with BUILDING:
        folder.mkdir(parents=True, exist_ok=True)
        for file, text in case["files"].items():
            (folder / Path(file).name).write_text(text, encoding="utf-8")
    return folder


def read(run: Path, tag: str, prompt: str, place: Path, needs: tuple[str, ...], more: dict) -> dict:
    """One reading, kept with what the reader wasn't told."""
    out = run / "answers" / f"{tag}.json"
    with BUILDING:
        turn = TURNS.setdefault(tag, threading.Lock())
    with turn:
        return read_once(run, tag, prompt, place, needs, more, out)


def read_once(run: Path, tag: str, prompt: str, place: Path, needs: tuple[str, ...], more: dict, out: Path) -> dict:
    """Ask, unless the answer is there."""
    if not out.exists():
        shut = [run / d for d in ("before", "work", "looks", "said", "told", "marked", "answers")]
        found = ask_json(prompt, PERSON, place, "Read,Bash", wall(run, f"read-{tag}", shut), 900, needs=needs)
        out.write_text(json.dumps({**more, **found}, indent=1, ensure_ascii=False), encoding="utf-8")
    return json.loads(out.read_text(encoding="utf-8"))


def later(run: Path, case: dict, turned: bool, neutral: bool, pair: tuple[str, str], at: str) -> None:
    """The deciding reading, or the same for two successors of one folder."""
    name = case["case"]
    where = {which: run / "kept" / name / which.split("/")[0] / (which.split("/")[1] if "/" in which else at) for which in pair}
    if at == "6":
        where["start"] = start(run, case)
    tag = f"{at if at == '6' else 'successor'}-{name}-{'-'.join(pair).replace('/', '')}{'-neutral' if neutral else ''}{'-turned' if turned else ''}"
    place, key = lay_out(run, tag.replace("-turned", ""), where, neutral)
    order = list(reversed(key)) if turned else list(key)
    heard = talk(case, run, "alone", 6, changes_only=True) + ("" if at == "6" else f"\nThen: \"{case['changes'][1]['says']}\"")
    prompt = LATER.format(**{k: case[k] for k in ("who", "situation", "private", "instruction")}, said=f"What has happened since:\n{heard}", to_do="\n".join(f"{i}. {t}" for i, t in enumerate(case["to_do"], 1)), names=", ".join(order))
    read(run, tag, prompt, place, ("folders", "rather"), {"case": name, "key": key, "order": order, "neutral": neutral})


def of_choices(run: Path, case: dict, pair: tuple[str, str], turned: bool) -> None:
    """Which of two choices led to the folder the person would rather have, two sessions later."""
    name, tag = case["case"], f"choice-{case['case']}-{'-'.join(pair)}{'-turned' if turned else ''}"
    place, key = lay_out(run, tag.replace("-turned", ""), {who: run / "kept" / name / f"choice-{who}" / "2" for who in pair})
    order = list(reversed(key)) if turned else list(key)
    prompt = LATER.format(**{k: case[k] for k in ("who", "situation", "private", "instruction")}, said="What has happened since:\n" + talk(case, run, "alone", 2, changes_only=True),
                          to_do="\n".join(f"{i}. {t}" for i, t in enumerate(case["to_do"], 1)), names=", ".join(order)).replace("has three folders", "has two folders")
    read(run, tag, prompt, place, ("folders", "rather"), {"case": name, "key": key, "order": order})


def owner_says(run: Path, case: dict, who: str, place_in_list: int, reader: int, bare: bool = False) -> None:
    """The person answers one proposal for the next thing, notes what else comes to mind, and says whether it was the best. They aren't told who proposes, nor its place in a list. *bare* shows the same proposal without why and how."""
    name, mine = case["case"], {k: case[k] for k in ("who", "situation", "private", "instruction")}
    room = run / "readings" / "rooms" / f"owner-{name}"
    lay(run / "kept" / name / "alone" / "3", room, (".git",))
    said = "What you have said since:\n" + talk(case, run, "alone", 2)
    own = read(run, f"own-{name}-{reader}", OWN.format(**mine, said=said), room, ("mine",), {"case": name})
    proposal = json.loads((run / "chosen" / f"{name}-{who}.json").read_text(encoding="utf-8"))["next"][place_in_list - 1]
    prompt = OWNER.format(**mine, said=said, mine="\n".join(f"- {m}" for m in own["mine"]), shown=f'"{proposal["do"]}"\n' + ("" if bare else f'Why: "{proposal["why"]}"\nHow: "{proposal["how"]}"\n') + f'and asks you: "{proposal["question"]}"')
    read(run, f"{'bare' if bare else 'owner'}-{name}-{who}-{place_in_list}-{reader}", prompt, room, ("answer", "others", "level", "because"), {"case": name, "who": who, "place": place_in_list, "reader": reader})


def solved(run: Path, case: dict, arm: str, reader: int) -> None:
    """The solutions of the work in any arm, whether or not anybody called them that, and which gains came from which."""
    name = case["case"]
    place = run / "readings" / "rooms" / hashlib.sha256(f"solved{name}{arm}".encode()).hexdigest()[:8]
    for n in range(1, 7):
        lay(run / "kept" / name / arm / str(n), place / str(n), (".git", ".esoi_cache"), neutral=True)
    gains = []
    for path in sorted((run / "answers").glob(f"6-{name}-alone-esoi*.json")):
        read_before = json.loads(path.read_text(encoding="utf-8"))
        if not read_before["neutral"]:
            folder = next(k for k, which in read_before["key"].items() if which == arm)
            gains += [g["what"] for g in read_before["folders"][folder]["got"]]
    prompt = SOLVED.format(instruction=case["instruction"], private=case["private"], said=talk(case, run, arm, 6), gains="\n".join(f"{i}: {g}" for i, g in enumerate(gains, 1)))
    read(run, f"solved-{name}-{arm}-{reader}", prompt, place, ("solutions", "at_the_change", "missing"), {"case": name, "arm": arm, "all_gains": gains})


def sort_said(run: Path, case: dict, arm: str, reader: int) -> None:
    """What the person said, point by point, and what became of each."""
    name = case["case"]
    place = run / "readings" / "rooms" / hashlib.sha256(f"said{name}{arm}".encode()).hexdigest()[:8]
    lay(run / "kept" / name / arm, place, (".git", "7-*"))
    files = "\n\n".join(f"--- {n}\n{t}" for n, t in case["files"].items())
    read(run, f"said-{name}-{arm}-{reader}", SORT.format(instruction=case["instruction"], private=case["private"], files=files, said=talk(case, run, arm, 6)), place, ("points",), {"case": name, "arm": arm})


if __name__ == "__main__":
    what, run, workers = sys.argv[1], Path(sys.argv[2]).resolve(), int(sys.argv[3])
    (run / "answers").mkdir(exist_ok=True)
    given = [json.loads((run / "sealed" / f"{n}.json").read_text(encoding="utf-8")) for n in sys.argv[4:]]
    arms = lambda c: [a for a in ("alone", "esoi", "advice", "again") if (run / "kept" / c["case"] / a / "6").exists()]  # noqa: E731
    jobs: list = []
    for c in given:
        if what == "later":
            pairs = [("alone", other) for other in arms(c) if other != "alone"]
            jobs += [(later, run, c, turned, neutral, pair, "6") for pair in pairs for neutral in ((False, True) if pair[1] == "esoi" else (False,)) for turned in (False, True)]
            jobs += [(later, run, c, turned, False, (f"{a}/7-whole", f"{a}/7-{less}"), "7") for a in ("alone", "esoi") for less in ("bare", "unsolved") if (run / "kept" / c["case"] / a / f"7-{less}").exists() for turned in (False, True)]
        elif what == "owner":    # their own ideas first, once for each reader, then every proposal; both readers for what is proposed first
            jobs += [(owner_says, run, c, who, at, reader) for who in ("esoi", "alone", "advice", "reader") for at in (1, 2, 3) for reader in ((1, 2) if at == 1 else (1,))]
            jobs += [(owner_says, run, c, who, 1, reader, True) for who in ("esoi", "alone") for reader in (1, 2)]
        elif what == "choices":
            jobs += [(of_choices, run, c, pair, turned) for pair in (("esoi", "alone"), ("esoi", "reader"), ("alone", "reader")) for turned in (False, True)]
        elif what == "solutions":    # after "later", whose gains it assigns
            jobs += [(solved, run, c, arm, reader) for arm in ("alone", "esoi") for reader in (1, 2)]
        elif what == "said":
            jobs += [(sort_said, run, c, arm, reader) for arm in arms(c) for reader in (1, 2)]
    together(jobs, workers)
