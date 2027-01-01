"""The OWNER's page of a session: its status, a prompt, which may change over time, then questions, decisions and answers, all of it the owner's to edit in any editor. The AI writes to it only by command.

* ``esoi session answers --person KEY --page FILE`` carries out what the owner typed behind "Answer:", once, by the same questions and commands as ``esoi next`` at a terminal (``answer_in_place.Round``), and
  adds what ``esoi next`` asked since. A changed answer takes the place of the earlier one, which stays with the act (``earlier``). One that doesn't fit is said with the reason and stays as it was typed.
* ``esoi session wait --page FILE`` ends once the owner changed the page and stopped saving, and says what changed. What the AI wrote by command is no change (``last_read``).
* ``esoi session set STATUS --page FILE`` and ``esoi session decide TITLE ...`` write the first line, and a decision that the AI drafted; ``esoi session done NUMBER`` says that one is carried out (``needs``).

Nothing the owner wrote is changed or removed, also when they save while a command writes. ``as_data`` is the page as plain data. No model is called.
"""
from __future__ import annotations

import datetime
import difflib
import hashlib
import json
import os
import re
import secrets
import shlex
import shutil
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.optimization.keep_metric_record import answer_in_place, next_step
from esoi.structure.intent_registry import intents, rowedit
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.record_the_latest_interaction import interactions
from esoi.structure.intent_registry.specs_edit import short
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from esoi.structure.intent_registry.who_writes import AI_NAMES, typed_by_a_person
from esoi.structure.library_adoption import screen

ANSWERS = "# Questions and answers"
DRAFT, READY, WORKING, AI_DONE, ACCEPTED = STATUSES = ("Draft", "Ready", "Working", "Complete according to AI", "Complete according to human")
STATUS = re.compile(r"\A(\ufeff?)\s*[#*_> ]*status[*_ ]*:[*_ ]*(.*)", re.I)      # only the first line that says something
SAID_ON_PURPOSE, GONE, EACH = 3, 60, 1.0      # seconds: until a status counts, until a page that is missing was moved, and between two looks
ANSWER = re.compile(r"^Answer:(.*?)(?=^By:|\Z)", re.M | re.S)      # an answer may take several lines
BY = re.compile(r"^By:[ \t]*(.*)$", re.M)
LABELS = "About|Choices|Also|Your answer|Now|Change|Answer|Why|Beware|Needs you|Blocks|Done|By"
FIELD = re.compile(rf"(?:{LABELS}) *: *", re.I)
BELOW = re.compile(r"(Beware|Needs you|Blocks|Done) *: *(.*)", re.I)      # what an AI writes below "By:"; the rest there is the owner's
GROUPS = {"blocked": "Blocked until you answer", "only_you": "Only you can decide, whenever you like", "decided_for_you": "Decided for you: change what you disagree with", "answered": "Answered", "done": "Done"}
GROUP = re.compile(rf"^# ({'|'.join(map(re.escape, GROUPS.values()))})[ \t]*$", re.M)
MINE = "Your answer:"      # where the owner types in a decision that waits
PAGE_ID = re.compile(r"^<!-- page (p-\w+), seen to (\d+) -->[ \t]*\n?", re.M)      # the id stays with a page that is renamed or moved, so with a number it names a decision anywhere; a higher number than the second is new to the owner
SERVES = re.compile(r"\A(?:.+\n)*?Serves:[ \t]*(\S.*)")      # in the first lines of the page: the ids or names of what the work is for, as somebody wrote them
NEW = "New since you last saved here"
MADE = re.compile(rf"(?:{MINE}|{NEW})[ \t]*")
WHO = "Who decides this?"      # the page says it: whose answers these are
KNOWN = "knowledge.csv"      # like the results it is only added to, so a changed answer takes out what the earlier one added
Run = Callable[[List[str]], int]      # the command line itself, called with the words of a command


def plain(text: str) -> str:
    return " ".join(text.split())


def read(path: str) -> str:
    """The page with plain line ends; blank for one that isn't there."""
    return Path(path).read_bytes().decode("utf-8").replace("\r\n", "\n") if path and Path(path).is_file() else ""


def write(path: str, change: Callable[[str], str]) -> bool:
    """Put the changed page in place whole. What the owner saved while it was made is not written over: the change is made again on that."""
    place = Path(path).resolve()      # behind a link stands the file itself
    for wait in (0, 0.2, 0.5, 1, 2):
        time.sleep(wait)
        before = place.read_bytes() if place.is_file() else b""
        new = change(before.decode("utf-8").replace("\r\n", "\n"))
        made = (new.replace("\n", "\r\n") if b"\r\n" in before else new).encode("utf-8")
        if made == before:
            return False
        place.parent.mkdir(parents=True, exist_ok=True)
        fresh = place.with_name(f".{place.name}.{os.getpid()}")
        fresh.write_bytes(made)
        try:
            if (place.read_bytes() if place.is_file() else b"") == before:
                if before:
                    shutil.copymode(place, fresh)
                os.replace(fresh, place)
                return True
        except PermissionError:      # an editor on Windows holds it for a moment
            pass
        fresh.unlink(missing_ok=True)
    raise OSError(f"{path} is being saved again and again, or held by another program; nothing was written, so run this again")


def kept(project: Config, path: str, **new: Any) -> Dict[str, Any]:
    """What is kept of a page, on this computer only: its ``text`` as the AI read it last, and the lines of each decision as a command ``drafted`` them. A page that was moved is known by its name, once its earlier place is empty."""
    folder, place = Path(project.structure) / "interactions" / "pages", Path(path).resolve()
    if new:
        (interactions.private(project) / "pages").mkdir(exist_ok=True)
    held = folder / f"{hashlib.sha1(str(place).encode('utf-8')).hexdigest()[:12]}.json"
    moved = [] if held.is_file() else [f for f in folder.glob("*.json") if (was := Path(json.loads(f.read_text(encoding="utf-8"))["path"])).name == place.name and not was.exists()]
    if len(moved) == 1:
        os.replace(moved[0], held)
    data = json.loads(held.read_text(encoding="utf-8")) if held.is_file() else {}
    if new:
        data = {**data, "path": str(place), **new}
        held.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data


def last_read(project: Config, path: str, text: Optional[str] = None) -> Optional[str]:
    """The page as the AI read it last; None before the first time. With ``text`` that is kept."""
    return kept(project, path, **({} if text is None else {"text": text})).get("text")


def renew(project: Config, path: str, edit: Callable[[str], str], add: Callable[[str], str] = lambda page: page, told: Callable[[str], str] = lambda page: page) -> str:
    """Write what the AI changes (``edit``) and adds at the end, and do the same to the page as it read it last, so that the owner's own edits stay unread. ``told``: what of theirs was said just now."""
    pages = {}

    def change(page: str) -> str:
        pages.update(before=page, edited=edit(page))
        pages["after"] = add(pages["edited"])
        return pages["after"]
    wrote, old = write(path, change), last_read(project, path) or ""
    if unread := news(old, pages["before"]):
        old, stood = edit(told(old)), pages["edited"].rstrip("\n")
        if parts(stood)[1] and not re.search(rf"^{ANSWERS}[ \t]*$", old, re.M):
            old = f"{old.rstrip(chr(10))}\n\n\n{ANSWERS}\n"
        if pages["after"].startswith(stood):
            old = old.rstrip("\n") + pages["after"][len(stood):]      # what is added has the same number on both
        else:      # above the groups
            there = [text for _, text in parts(stood)[1]]
            for text in (text for _, text in parts(pages["after"])[1] if text not in there):
                old = placed(old, text)
    last_read(project, path, old if unread and news(old, pages["after"]) else pages["after"])
    return f"{'Wrote' if wrote else 'Already current:'} {path}"


def news(old: str, page: str) -> str:
    """The lines that differ, each group under its heading; blank where only spaces, empty lines and the order of the decisions do."""
    was, now = ([line.rstrip() for line in still(text).split("\n")] for text in (old, page))
    if [line for line in was if line] == [line for line in now if line]:
        return ""
    out = []
    for line in list(difflib.unified_diff(was, now, lineterm="", n=2))[2:]:
        if at := re.match(r"@@ .*\+(\d+)", line):
            line = f"@@ {next((h for h in now[int(at[1]) + 1::-1] if h.startswith('#')), 'the beginning')}"
        out.append(line)
    return "\n".join(out)


def status_of(page: str) -> Optional[str]:
    """One of ``STATUSES``; blank where the page has no such line, None where it says something else."""
    found = STATUS.match(page)
    return next((s for s in STATUSES if s.lower() == plain(found[2]).strip(" .*_").lower()), None) if found else ""


def serves_of(page: str) -> str:
    return found[1].strip() if (found := SERVES.match(page)) else ""


def says(page: str) -> str:
    """What the status line says, also where it is none of ``STATUSES``."""
    return found[2].strip(" *_") if (found := STATUS.match(page)) else ""


def with_status(page: str, status: str) -> str:
    return STATUS.sub(lambda m: f"{m[1]}Status: {status}", page, count=1) if STATUS.match(page) else f"Status: {status}\n\n{page}"


def wait(project: Config, path: str, quiet: float) -> Tuple[List[str], Optional[str]]:
    """Until the owner changed the page and has not saved for ``quiet`` seconds, less where they set the status: what changed. While it says Draft they are still writing. Stopped early, nothing counts as read."""
    place = Path(path)
    if not place.is_file() and last_read(project, path) is None:
        return [], f"there is no page {path}"
    last, since, there = None, 0.0, time.time()
    while True:
        now = time.time()
        try:
            page, saved = place.read_bytes().decode("utf-8").replace("\r\n", "\n"), min(now, place.stat().st_mtime)
        except (OSError, UnicodeDecodeError):      # an editor is writing it, or it was moved
            page, saved = None, now
        if page is None and now - there > GONE:
            found = [str(p) for p in project.root.rglob(place.name) if p.is_file()]
            return [], f"{path} is gone{f'; a page of that name is at {found[0]}' if len(found) == 1 else ''}. Wait for it where it is now; what is unread stays unread"
        if page is not None:
            last, since, there = page, since if page == last else saved if last is None else now, now
            old = last_read(project, path) or ""
            status, was, changed = status_of(page), status_of(old), news(old, page)
            settled = now - since >= (SAID_ON_PURPOSE if status and status != was else quiet)
            if settled and status == DRAFT != was and old:
                last_read(project, path, with_status(old, DRAFT))      # what they write meanwhile stays unread
                return ["The owner set the status to Draft: finish the step in hand, then wait again. It ends once they are ready."], None
            if settled and status != DRAFT and changed and page.strip():
                last_read(project, path, page)
                if PAGE_ID.search(page):
                    renew(project, path, lambda page: named(page, max((number for number, _, _ in sections(page)), default=0)))      # they were on the page, so what stands there is no longer new to them
                more = {ACCEPTED: ["", "The owner accepts the work: it is complete."] * (status != was), None: ["", f"The status line says none of: {', '.join(STATUSES)}. Ask the owner what is meant."]}.get(status, [])
                return [changed, *more, *["", "Carry out what stands behind \"Answer:\" with `esoi session answers --person KEY --page FILE`."] * ("\n+Answer:" in changed and "<!-- esoi " in page)], None
        time.sleep(EACH)


def held_back(project: Config, path: str, always: bool = True) -> str:
    """Why the AI may not write now, blank where it may: the owner is still writing, or has set a status that the AI hasn't read."""
    old, status = last_read(project, path) or "", status_of(read(path))
    if status == DRAFT:
        return f"{path} says Draft: its owner is still writing, so wait until they are ready"
    if not always and (status in (ACCEPTED, None) or old and status != status_of(old)):
        return f"the owner set the status to {status or 'something else'}, and that stands; read it with `esoi session wait --page {path}`"
    return ""


def set_status(project: Config, path: str, status: str) -> Tuple[List[str], Optional[str]]:
    wanted = next((s for s in (WORKING, AI_DONE) if s.lower() == plain(status).lower()), "")
    if not wanted:
        return [], f"an AI sets {WORKING} or \"{AI_DONE}\"; {DRAFT}, {READY} and \"{ACCEPTED}\" are the owner's to write on the page"
    if why := held_back(project, path, False):
        return [], why
    was = status_of(read(path))
    return [renew(project, path, lambda page: with_status(page, wanted) if status_of(page) in (was, status_of(last_read(project, path) or "")) else page)], None


def decide(project: Config, path: str, title: str, parts: Dict[str, str], more: Dict[str, str]) -> Tuple[List[str], Optional[str]]:
    """Add a decision that the AI drafted, numbered like the questions, with ``more`` where it says something. The owner overrules it by editing it."""
    if missing := [name for name, text in {"a title": title, **parts}.items() if not text.strip()]:
        return [], f"a decision says what is the case now, what changes, the answer you drafted and why; missing: {', '.join(missing)}"
    if why := held_back(project, path):
        return [], why
    if re.search(rf"^## \d+\. {re.escape(plain(title))}[ \t]*$", read(path), re.M):
        return [], f"{path} has a decision \"{plain(title)}\" already"
    lines = [f"{name + ':':<8} {plain(text)}" for name, text in [*list(parts.items())[:-1], *more.items(), *list(parts.items())[-1:]] if text.strip()]
    from esoi.ui.share_a_session import needs
    calm = needs.calm(path)
    said = renew(project, path, lambda page: page, lambda page: with_section(page, plain(title), ["", *lines]))
    drafted = kept(project, path, drafted={**kept(project, path).get("drafted", {}), plain(title): lines})["drafted"]      # what differs from this later is the owner's
    if calm:
        renew(project, path, lambda page: needs.arranged(page, drafted, first=needs.first_for(path)))
    return [said], None


def done(project: Config, path: str, numbers: str, why: str) -> Tuple[List[str], Optional[str]]:
    """Note that decisions are carried out: "Done:" with the day and what the AI adds (``why``). One that still waits for the owner needs those words, such as how they settled it elsewhere."""
    from esoi.ui.share_a_session import needs
    wanted, states = [int(n) for n in re.findall(r"\d+", numbers)], {d["number"]: d["state"] for d in needs.of_page(path)}
    if not wanted or [n for n in wanted if n not in states]:
        return [], f"which decisions? `esoi session done NUMBER --page {path}`; there are {', '.join(map(str, states)) or 'none'}"
    if why_not := held_back(project, path):
        return [], why_not
    if (waiting := [str(n) for n in wanted if states[n] in ("blocked", "only_you")]) and not why.strip():
        return [], f"{', '.join(waiting)} still waits for the owner; where they settled it elsewhere, say how with --why"
    line = f"Done:    {datetime.date.today()}{', ' * bool(why.strip())}{plain(why)}\n"

    def edit(page: str) -> str:
        for number, title, block in sections(page):
            if number in wanted and not re.search(r"^Done *: *\S", block, re.M | re.I):
                at = max((m.start() for m in BY.finditer(block)), default=len(block.rstrip("\n")) + 1)
                page = page.replace(f". {title}\n{block}", f". {title}\n{block[:at]}{line}{block[at:]}", 1)
        return page
    drafted, calm = kept(project, path).get("drafted", {}), needs.calm(path)
    return [renew(project, path, lambda page: needs.arranged(edit(page), drafted, first=needs.first_for(path)) if calm else edit(page))], None


def parts(page: str) -> Tuple[str, List[Tuple[str, str]]]:
    """``(what stands before the first question or decision, [(the group it stands in, the whole text of it)])``."""
    before, mark, rest = re.split(rf"^({ANSWERS})[ \t]*$", page, maxsplit=1, flags=re.M) if re.search(rf"^{ANSWERS}[ \t]*$", page, re.M) else (page, "", "")
    head, found, group, inside = [before + mark], [], "", False
    for line in rest.split("\n")[1:]:
        if at := GROUP.match(line):
            group, inside = at[1], False
        elif re.match(r"## \d+\. ", line):
            found.append([group, line])
            inside = True
        elif inside:
            found[-1][1] += "\n" + line
        elif line.strip() or not group:
            head.append(line)
    return "\n".join(head), [(group, text.strip("\n")) for group, text in found]


def opened(text: str) -> Tuple[str, str, str, str, str]:
    """A question or decision as ``(title, what stands above its fields, what is asked, what the owner typed below that, the other fields with the drafted answer first)``."""
    title, _, block = text.partition("\n")
    lead, *pieces = re.split(rf"^(?=(?:{LABELS}):)", re.sub(rf"^{NEW}[ \t]*\n+", "", block, flags=re.M), flags=re.M)
    asks, typed, rest, below, words, place = [], [], [], False, False, re.search(rf"^{MINE}", block, re.M)
    for piece in pieces:
        label, whole = piece.partition(":")[0], piece.strip("\n")
        first, _, after = whole.partition("\n" if below else "\0" if place and not rest else "\n\n")
        if label == "Your answer":
            typed.append(whole)
        elif label in ("Needs you", "Blocks") and not words:      # asked once more below the owner's words, it stays there: the order tells what they have answered
            asks.append(first)
            (rest if below or rest else typed).append(after.strip("\n"))      # right below the question, with the place to type gone, what stands after an empty line was typed there
        else:
            rest.insert(0 if label == "Answer" else len(rest), whole)
        below, words = below or label == "By", words or below and bool(after.strip()) or label == "By" and "\n" in whole
    typed = "\n".join(line for part in typed for line in part.split("\n") if not MADE.fullmatch(line)).strip("\n")
    return title, lead.strip("\n"), "\n".join(asks), typed, "\n".join(part for part in rest if part)


def closed(title: str, lead: str, asks: str, typed: str, fields: str, waits: bool = False, new: bool = False) -> str:
    """The parts of ``opened`` put together, with the place to type while it ``waits``, and a word that it is ``new``."""
    label = "" if typed.startswith(MINE) or not (typed or waits) else MINE + "\n"
    return "\n\n".join(part for part in (title, new and NEW, lead, asks, (label + typed).rstrip("\n"), fields) if part)


def named(page: str, looked: int = 0) -> str:
    """The page with an id of its own under "Questions and answers", given once, and the highest number of a decision that its owner has seen: as it is the first time, and as far as they ``looked`` since."""
    there, highest = PAGE_ID.search(page), max((number for number, _, _ in sections(page)), default=0)
    line = f"<!-- page {there[1] if there else f'p-{secrets.token_hex(5)}'}, seen to {max(int(there[2]), min(looked, highest)) if there else highest} -->"
    return page[:there.start()] + line + "\n" + page[there.end():] if there else re.sub(rf"^{ANSWERS}[ \t]*$", lambda m: f"{m[0]}\n{line}", page, count=1, flags=re.M)


def reply(path: str, number: str, words: str) -> Tuple[List[str], Optional[str]]:
    """Write the owner's exact words behind "Your answer:" of a decision, for an application where they answered. The AI is told, as of any edit of theirs. An answer that is there already is never written over."""
    from esoi.ui.share_a_session import needs
    words, refused = words.replace("\r\n", "\n").strip(), []
    if not words or not number.isdigit():
        return [], f"which decision, and what is the answer? esoi session reply NUMBER --page {path} --answer \"...\""
    drafted = needs.drafted_on(path)

    def said(page: str) -> Tuple[str, str]:
        found = [d for d in needs.items(page, drafted) if d["number"] == int(number)]
        return (found[0]["text"], found[0]["said"]) if found else ("", "")

    def change(page: str) -> str:
        refused.clear()
        text, there = said(page)
        title, lead, asks, _, fields = opened(text)
        new = page.replace(text, closed(title, lead, asks, f"{MINE}{chr(10) if chr(10) in words else ' '}{words}", fields), 1)
        if not text:
            refused.append(f"there is no decision {number} on {path}")
        elif there and there != plain(words):
            refused.append(f"decision {number} has an answer already, and it is another one: {there}")
        elif not there and (said(new)[1] != plain(words) or len(parts(new)[1]) != len(parts(page)[1])):
            refused.append("these words would be read as fields or headings of the page; begin their lines with something else")
        return page if refused or there else new
    if not Path(path).is_file():
        return [], f"there is no page {path}"
    wrote = write(path, change)
    return ([], refused[0]) if refused else ([f"{'Wrote the answer to' if wrote else 'Already there: the answer to'} decision {number} on {path}"], None)


def still(page: str) -> str:
    """The page as it reads whatever the order of its decisions: by their numbers, without its id and the headings of the groups."""
    head, found = parts(PAGE_ID.sub("", page))
    return "\n\n\n".join([head.rstrip("\n"), *sorted((closed(*opened(text)) for _, text in found), key=lambda text: (int(re.findall(r"\d+", text)[0]), text))]) + "\n"


def placed(page: str, text: str) -> str:
    """The page with one more question or decision: at the end, or above the groups where it has them."""
    at = GROUP.search(page)
    return page[:at.start()].rstrip("\n") + f"\n\n\n{text}\n\n\n" + page[at.start():] if at else page.rstrip("\n") + f"\n\n\n{text}\n"


def sections(page: str) -> List[Tuple[int, str, str]]:
    """``(number, title, what stands under it)`` of each question and decision."""
    return [(int(number), title.strip(), block) for number, title, block in re.findall(r"^## (\d+)\. (.*)\n((?:(?!^## \d+\.|^# ).*\n?)*)", (re.split(rf"^{ANSWERS}[ \t]*$", page, maxsplit=1, flags=re.M) + [""])[1], re.M)]


def lines_of(block: str) -> List[str]:
    return [line.rstrip() for line in re.sub(r"<!--.*?-->", "", block, flags=re.S).split("\n") if line.strip() and not MADE.fullmatch(line)]


def as_data(page: str) -> Dict[str, Any]:
    """The page as plain data: ``status``, ``prompt``, and each of the ``questions`` of ``esoi next`` and of the ``decisions`` with what stands behind its labels (``answer``, ``by``, ``now``, ``change``, ...) and what the owner ``added`` below (``asked_again``: what they had added before the AI asked once more)."""
    head = re.split(rf"^{ANSWERS}[ \t]*$", page, maxsplit=1, flags=re.M)[0]
    ident = PAGE_ID.search(page)
    found: Dict[str, Any] = {**({"id": ident[1]} if ident else {}), **({"serves": serves_of(page)} if serves_of(page) else {}), "status": status_of(page) or "", "prompt": re.sub(r"^# Prompt[ \t]*$", "", STATUS.sub("", head, count=1), count=1, flags=re.M).strip(), "questions": [], "decisions": []}
    for number, title, block in sections(page):
        block = closed(*opened(f"\n{block}"))
        ident, by = re.search(r"<!-- esoi (.+?) -->", block), max(BY.finditer(block), key=lambda m: m.start(), default=None)
        said = {label.lower(): text.strip() for label, text in re.findall(rf"^({LABELS}):(.*(?:\n(?!(?:{LABELS}):).*)*)", block[:by.start()] if by else block, re.M)}
        if not said.get("your answer", "-"):
            del said["your answer"]      # still empty
        said["by"], added = by[1].strip() if by else "", []
        for line in lines_of(block[by.end():] if by else ""):
            if not (field := BELOW.match(line)):
                added.append(line)
                continue
            said[field[1].lower()] = field[2]
            if added and field[1].lower() == "needs you":      # asked once more after they wrote something
                said["asked_again"], added = "\n".join(added), []
        said.update({"added": "\n".join(added)} if added else {})
        found["questions" if ident else "decisions"].append({"number": number, "title": title, **({"id": ident[1]} if ident else {}), **said})
    return found


def as_asked(act: Dict[str, Any], scope: str) -> Tuple[Dict[str, Any], Tuple[next_step.Ask, ...], Optional[next_step.Step]]:
    """An act as a person is asked it: the act, its questions and its step. The options that an AI would put in order are for a person to choose from."""
    act = {**act, "kind": "choose-option"} if act.get("kind") == "compare-options" else act
    try:
        step = next_step.step_of({"kind": "", "act": act}, scope, True)
        return act, step.questions() or step.outcome, step
    except (KeyError, IndexError, TypeError, StopIteration):      # kept by an older version
        return act, (), None


def asked(project: Config, person: str) -> List[Dict[str, Any]]:
    """What ``esoi next --person`` asked this person and what became of it, oldest first. The same question asked again later has a number behind its id."""
    found: List[Dict[str, Any]] = []
    for at, entry in enumerate(interactions.store_for(project).load(person).get("acts", [])):
        n, about = 1 + sum(e["act_id"] == entry["id"] for e in found), entry.get("scope", "")
        with typed_by_a_person():
            act, asks, _ = as_asked(entry.get("act", {}), about)
        kind, status, screened = act.get("kind", ""), entry.get("status"), bool(act.get("screen")) and act.get("kind") != "choose-option"
        labels = asks[0].choices if asks else [o["value"] for o in act["options"]] if kind == "choose-option" else [] if screened else [
            c.get("text") or c.get("name") or c.get("label") or c.get("id") or c.get("solution_id") or "" for c in act.get("choices", [])]
        found.append({"id": entry["id"] + (f" {n}" if n > 1 else ""), "act_id": entry["id"], "at": at, "act": act, "scope": about, "about": act.get("spec_id") or about, "wrote": entry.get("wrote"),
                      "gone": status in ("stale", "superseded") or kind == "apply-option",      # the last is for the AI: a person alone is never asked it
                      "question": plain(answer_in_place.REPLIES[kind][0] if kind in answer_in_place.REPLIES else asks[0].question if asks else act.get("question") or act.get("text", "")),
                      "shown": screen.plain(p for p in answer_in_place.screen_of(act) if not p.text.endswith(":")) if screened else [],
                      "also": plain(" ".join(a.question for a in asks[1:] if not a.question.startswith(WHO))), "choices": "; ".join(f"{n} {plain(str(label))}" for n, label in enumerate(labels, 1)),
                      "answer": str(entry.get("answer") or "") if status == "answered" else "", "by": str(entry.get("answered_by") or "")})
    return found


def block_of(page: str, entry: Dict[str, Any]) -> Optional[Tuple[int, int]]:
    """Where a question stands on the page, without its heading. One whose comment is gone is known by its words."""
    start = page.find(mark := f"<!-- esoi {entry['id']} -->")
    if start < 0:
        found = re.search(r"^## \d+\. " + re.escape(entry["question"]) + r"[ \t]*\n(?!<!-- esoi )", page, re.M)
        if not found or not entry["question"]:
            return None
        start, mark = found.end(), ""
    end = re.compile(r"^(?:## \d+\.|# )", re.M).search(page, start)
    return start + len(mark), end.start() if end else len(page)


def typed(page: str, entry: Dict[str, Any]) -> Tuple[str, str]:
    """``(what stands behind "Answer:", words of the owner elsewhere under the question)``."""
    block = page[slice(*(block_of(page, entry) or (0, 0)))]
    found, ours = ANSWER.search(block), {"```", *map(plain, entry.get("shown", []))}
    rest = [line.strip() for line in ANSWER.sub("", block, count=1).split("\n") if line.strip() and not re.match(rf"(?:{LABELS}):", line)]
    return found[1].strip() if found else "", " ".join(line for line in rest if plain(line) not in ours)


def filled(page: str, entries: List[Dict[str, Any]]) -> str:
    """An answer that ESOI holds, and whose it is, where the page has none."""
    for e in entries:
        if e["answer"] and (where := block_of(page, e)):
            block = re.sub(r"^Answer:[ \t]*$(?=\s*(?:^By:|\Z))", lambda m: f"Answer:  {e['answer']}", page[slice(*where)], count=1, flags=re.M)
            block = re.sub(r"^By:[ \t]*$", lambda m: f"By:      {e['by'] or 'you'}", block, count=1, flags=re.M)
            page = page[:where[0]] + block + page[where[1]:]
    return page


def with_section(page: str, title: str, lines: List[str]) -> str:
    """The page with one more numbered section at the end."""
    page = page.rstrip("\n")
    if not re.search(r"^" + ANSWERS + r"[ \t]*$", page, re.M):
        page += ("\n\n\n" if page else "") + ANSWERS
    number = max([int(n) for n in re.findall(r"^## (\d+)\.", page, re.M)] or [0]) + 1
    return placed(page, "\n".join([f"## {number}. {title}", *lines]))


def answers_page(page: str, entries: List[Dict[str, Any]]) -> str:
    """The owner's page with each question it lacks added at the end. An answer that ESOI holds is filled in only where the page has none."""
    page = page.rstrip("\n") + "\n"
    for e in entries:
        if not e.get("gone") and not block_of(page, e):
            shown = ["```", *e["shown"], "```"] if e.get("shown") else []
            more = [f"Choices: {e['choices']}"] * bool(e["choices"]) + [f"Also:    {e.get('also')} (on a line of its own under the answer, where it applies)"] * bool(e.get("also"))
            page = with_section(page, e["question"], [f"<!-- esoi {e['id']} -->", "", *shown, f"About:   {e['about']}", *more, "Answer:", "By:"])
    return filled(page, entries) if ANSWERS in page else page.lstrip("\n") + ("\n\n" if page.strip() else "") + ANSWERS + "\n"


class FromPage(answer_in_place.Round):
    """A question of ``esoi next`` answered with what stands on the page, a line for each thing it asks, as if that had been typed at the terminal."""

    def __init__(self, project: Config, entry: Dict[str, Any], person: str, text: str, run: Run, config_path: Optional[str]) -> None:
        super().__init__(project, entry["scope"], run, config_path)
        self.person, self.text, self.lines, self.commands = person, text, [text], []
        self.options = {str(n): str(o["value"]) for n, o in enumerate(entry["act"].get("options", []), 1)}
        self.question = self.wrong = ""
        self.did, self.notes = False, []

    def show(self, *pieces: screen.Piece) -> None:
        self.wrong = next((plain(p.text) for p in pieces if p.is_ in ("failed", "look")), self.wrong)
        self.question = next((p.text for p in pieces if p.is_ == "question"), self.question)

    def typed(self, skips: bool = True) -> str:
        if self.question.startswith(WHO):
            self.question = ""
            return self.person
        text = self.lines.pop(0) if self.lines else ""
        self.passes = skips and text.lower().strip(" .") == "skip"
        self.ended = not self.passes
        return "" if self.passes else text

    def saved(self, words: List[str]) -> bool:
        words = [*words, *{"next": ["--person", self.person], "answer": ["--by", "person"]}.get(words[0], [])]      # kept under their key, where `esoi next --person` looks; and theirs to say, as at a terminal
        words = [self.options.get(word, word) if flag == "--choose" else word for flag, word in zip(["", *words], words)]      # the option they saw behind the number, also when the list is another one by now
        self.commands.append(words)
        self.did = super().saved(words) or self.did
        return self.did

    def settled(self, answers: List[Tuple[str, str]], again: bool = False) -> None:
        self.notes += [f"  {line}{f' (to say it otherwise: {command})' if command else ''}" for line, command in self.understood]
        self.understood = []

    def carry_out(self, act: Dict[str, Any], scope: str) -> str:
        """Why it can't be carried out; blank once it is."""
        act, asks, step = as_asked(act, scope)
        if act["kind"] in answer_in_place.REPLIES:
            self.lines = [plain(self.text)]
            self.reply(act)
        elif asks:
            each = [plain(line) for line in self.text.split("\n") if line.strip()]
            self.lines = each if asks[0].several or len(asks) > 1 and (not asks[0].read or asks[0].read(each[0])) else [plain(self.text)]
            self.ask(act, step, asks)
        else:
            return f"it asks for something to be done, not for words: `{step.command if step else act.get('command', '')}`"
        return "" if self.did or self.passes else self.wrong or f"it also asks: {self.question}"


def tables(project: Config) -> Dict[Path, List[Dict[str, str]]]:
    """Every row of the specifications and the results, without its empty cells, so that a new column is no change."""
    paths = {p for _, folder in intents.folders(project) for p in folder.glob("*.csv") if p.name != "corrections.csv"} | {p for p in (project.results_path,) if p.is_file()}
    return {p: [{k: v for k, v in row.items() if v} for row in read_csv(p)] for p in sorted(paths)}


def less(rows: List[Dict[str, str]], others: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """The rows without the others, each taken away once and the latest first: two notes may be the same."""
    out = rows[::-1]
    for row in others:
        if row in out:
            out.remove(row)
    return out[::-1]


def keep(project: Config, person: str, entry: Dict[str, Any], text: str, wrote: Dict[str, Any]) -> None:
    """Keep an answer with its act, and what it wrote, which a changed one takes the place of."""
    store = interactions.store_for(project)
    record = store.load(person)
    act = record["acts"][entry["at"]]
    act["wrote"] = wrote
    interactions.close(store, person, record, act, text, person)
    entry.update(answer=text, by=person, wrote=wrote)


def take(project: Config, person: str, entry: Dict[str, Any], text: str, run: Run, config_path: Optional[str]) -> List[str]:
    """Carry out one answer and keep it, or leave everything as it was: what to say about it."""
    before, held, was, words = tables(project), entry["wrote"] or {}, entry["answer"], plain(text)
    asking, put_back, keys = FromPage(project, entry, person, text, run, config_path), {}, dict(rowedit.KINDS.values())
    with typed_by_a_person():
        if held.get("fields"):      # their earlier words stand in these fields, so the new ones take their place there
            why = "" if all(asking.saved(["specs", "set", ident, field, short(words) if cut else words, "--by", "person"]) for ident, field, cut in held["fields"]) else asking.wrong
            asking.lines = []
        else:
            for path in (p for p in before if held.get("rows", {}).get(p.name)):
                put_back[path] = path.read_bytes()
                write_csv(path, read_header(path), less(before[path], held["rows"][path.name]))
            before = tables(project) if put_back else before
            why = asking.carry_out(entry["act"], entry["scope"])
    if why:
        for path, content in put_back.items():
            path.write_bytes(content)
        return [f"  Not taken: {why}. It stays on the page as it was typed."]
    new = {path: rows for path, now in tables(project).items() if (rows := less(now, before.get(path, [])))}
    fields = held.get("fields") or [[row[keys[path.name]], c, value != words] for path, rows in new.items() if path.name in keys for row in rows for c, value in row.items()
                                    if value in (words, short(words)) and c != keys[path.name] and not entry["choices"]]
    known = {row["knowledge_id"] for path, rows in before.items() if path.name == KNOWN for row in rows}
    keep(project, person, entry, text, {"fields": fields, "rows": {path.name: [row for row in rows if row.get("knowledge_id") not in known] for path, rows in new.items() if path.name == KNOWN or path == project.results_path}})
    places = [f"{path.relative_to(project.root).as_posix()} ({', '.join(dict.fromkeys(next(iter(row.values())) for row in rows))})" for path, rows in new.items()]
    return [*[f"  In place of: {plain(was)}"] * bool(was), *(f"  Carried out: esoi {shlex.join(command)}" for command in asking.commands), *asking.notes,
            f"  Changed: {', '.join(places) or 'no specification; the words are kept with the question'}", *[f"  Not used: {' '.join(asking.lines)}"] * bool(asking.lines)]


def carry_out(project: Config, person: str, page: str, entries: List[Dict[str, Any]], run: Run, config_path: Optional[str]) -> List[str]:
    """Every answer on the page that isn't carried out yet, in the order of the page; ``entries`` hold the answers afterwards."""
    out: List[str] = []
    for e in sorted((e for e in entries if block_of(page, e)), key=lambda e: block_of(page, e) or ()):
        (text, elsewhere), by, name = typed(page, e), BY.search(page, (block_of(page, e) or (0,))[0]), f"“{short(e['question'], 60)}”"
        if not text and e["answer"] and e["wrote"]:
            keep(project, person, e, "", e["wrote"])
            out.append(f"The answer to {name} was taken off the page. What it changed stays; ask the owner if it should go.")
        elif not text and not e["answer"] and elsewhere:
            out.append(f"Under {name} there are words that don't stand behind \"Answer:\", so they are not taken as the answer: {elsewhere}")
        elif text and plain(text) != plain(e["answer"]):
            its = by and AI_NAMES.match(by[1]) and by[1].strip() != e["by"]
            out += [f"The answer to {name} is not taken: \"By:\" says that an AI wrote it."] if its else [f"Answer to {name}: {plain(text)}", *take(project, person, e, text, run, config_path)]
    return out


def answers(project: Config, person: str, path: str, run: Run, config_path: Optional[str] = None) -> Tuple[List[str], Optional[str]]:
    """The command: ``(lines to print, what is wrong)``. With no ``path`` the page is printed and nothing is written."""
    if not interactions.resolved(person):
        return [], "whose answers? `esoi session answers --person KEY`, with the key given to `esoi next --person KEY`"
    entries = asked(project, person)
    if not path:
        return answers_page("", entries).splitlines(), None
    if why := held_back(project, path):
        return [], why
    page = read(path)
    out = carry_out(project, person, page, entries, run, config_path)

    def told(old: str) -> str:
        for e in entries:      # what stood behind "Answer:" was read just now
            if (there := block_of(page, e)) and (here := block_of(old, e)) and (answer := ANSWER.search(page[slice(*there)])):
                old = old[:here[0]] + ANSWER.sub(lambda m: answer[0], old[slice(*here)], count=1) + old[here[1]:]
        return old
    return [*out, renew(project, path, lambda page: filled(page, entries), lambda page: answers_page(page, entries), told)], None


def session(project: Config, args: Any) -> Tuple[List[str], Optional[str]]:
    """The commands on the owner's page: ``(lines to print, what is wrong)``."""
    if args.page_kind != "answers" and not args.page:
        return [], "which page? add --page FILE"
    try:
        return {"wait": lambda: wait(project, args.page, args.quiet), "set": lambda: set_status(project, args.page, args.subject), "answers": lambda: answers(project, args.person, args.page, args.run_line, args.config),
                "reply": lambda: reply(args.page, args.subject, args.answer),
                "done": lambda: done(project, args.page, args.subject, args.why),
                "decide": lambda: decide(project, args.page, args.subject, {"Now": args.now, "Change": args.change, "Answer": args.answer, "Why": args.why, "By": f"AI, {datetime.date.today()}{f' ({args.sure} sure)' if args.sure is not None else ''}"},
                                         {"Needs you": args.needs_you, "Blocks": args.blocks})}[args.page_kind]()
    except (OSError, UnicodeDecodeError) as error:
        return [], f"{args.page}: {error}"
