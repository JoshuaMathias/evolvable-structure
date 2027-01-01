"""What waits for the owner of a session, worked out from their page: it orders the page where they answer, and ranks what waits over all their pages.

* A page is kept in groups, what stands still first (``arranged``), by the commands that write on it and by ``esoi session status PAGE``. Whole decisions move. Their numbers and words stay; one that waits has the question,
  the date and "Your answer:" right under its title.
* ``esoi next PAGE...`` is one ranking over the pages, by the order that ``esoi next`` has for work (``next_milestone.rank_for_owner``).

Whose words are whose: where ESOI kept what ``esoi session decide`` wrote, everything else in that decision is the owner's. Without that it is what stands behind "Your answer:", what stands below "By:" and is none of
the fields, and a decision whose "By:" names no AI. No person's name is looked for. When in doubt it waits. No model is called.
"""
from __future__ import annotations

import datetime
import json
import math
import os
import re
import time
from collections import Counter
from functools import partial
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from esoi.optimization.keep_metric_record.next_milestone import FACTORS, rank_for_owner
from esoi.structure.intent_registry.config import Config, ConfigError, ConfigMissing, load, parsed_toml
from esoi.structure.intent_registry.specs_edit import short
from esoi.structure.intent_registry.who_writes import AI_NAMES
from esoi.ui.share_a_session import owner_page
from esoi.understanding.local_application_index import projects

CALM = 60      # seconds a page has not been saved before its decisions are moved
MONTHS = "Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sept?(?:ember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?"
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
DATE = re.compile(rf"\b(?:(\d{{4}})-(\d\d)-(\d\d)|(?:(?:{'|'.join(WEEKDAYS)}),? )?({MONTHS})\.? (\d{{1,2}})(?:st|nd|rd|th)?\b(?:,? (\d{{4}}))?|(\d{{1,2}})\.? ({MONTHS})\b(?: (\d{{4}}))?|({'|'.join(WEEKDAYS)}))\b")
OTHERWISE = re.compile(r"[.;,]?\s+(?:if (?:you say nothing|nothing happens)|otherwise|until then)\b", re.I)      # what follows says what happens without an answer
WEIGHTY = re.compile(r"undone|irreversible|\bpermanent|in your name|under your name|\bpublic|\bpublish|\brelease|\bsen[dt]\b|goes out|\bpay|\bbuy|\bcosts?\b|\bmoney|\bspen[dt]|[$€£]\s?\d", re.I)
NO_ANSWER = re.compile(r"(?!(?:yes|ok|okay|no(?! idea)|sure|go)\b[^?]{2})[^.!]*\?+|\W*|(?:later|not (?:sure|yet)|no idea|let me (?:think|check|see)|i'?ll (?:think|look|check|see)|hmm+|wait|tbd|todo|maybe|unsure)\b.*", re.I | re.S)


POINTER = re.compile(r"^\*\*Needs you: .*\*\*\n*", re.M)      # on the AI's page
OWN_LABEL = re.compile(r"[A-Z]\w*(?: \w+)? ?:")


def day(text: str, made: Optional[datetime.date], today: datetime.date) -> Optional[datetime.date]:
    """The first date in a text. One without a year is the one near the day it was written, and a weekday the next one after that day, where it is known."""
    for m in DATE.finditer(text):
        try:
            if m[10]:
                if made:
                    return made + datetime.timedelta((WEEKDAYS.index(m[10]) - made.weekday() - 1) % 7 + 1)
                continue
            if m[1]:
                return datetime.date(int(m[1]), int(m[2]), int(m[3]))
            month, number, year = ("JanFebMarAprMayJunJulAugSepOctNovDec".index((m[4] or m[8])[:3]) // 3 + 1, int(m[5] or m[7]), m[6] or m[9])
            near = made or today
            found = datetime.date(int(year or near.year), month, number)
            return found if year or (near - found).days < 60 else found.replace(year=near.year + 1)
        except ValueError:      # February 30
            continue
    return None


def whose(by: str) -> str:
    """``owner`` where "By:" names no AI and no command of one, ``both`` where it says that the owner changed what one wrote, else ``ai``."""
    return "ai" if not by.strip() else "owner" if not by.startswith("/") and not AI_NAMES.match(by) else "both" if re.search(r"\b(?:by|with) you\b", by) else "ai"


def words_of(d: Dict[str, Any], lines: List[str], drafted: Dict[str, List[str]]) -> Tuple[str, bool]:
    """``(what the owner wrote in a decision, whether that is certain)``. A label they put before it, such as their name, is left out."""
    kept, sure = drafted.get(d["title"]), True
    if kept is not None:
        mine = [owner_page.FIELD.sub("", line) for line in lines if line not in kept and not re.match(r"(?:By|Done) *:", line, re.I)]
    elif not any(mine := (d.get("your answer", "") + "\n" + d.get("added", "")).split("\n")):      # what the AI asked about once more, or something among the drafted fields with a label of its own, may be either's
        mine, sure = d["asked_again"].split("\n") if d.get("asked_again") else [line for line in lines if OWN_LABEL.match(line) and not owner_page.FIELD.match(line)], False
    return owner_page.plain(" ".join(re.sub(r"^(?!yes|no|ok)\w+ \w+ ?:\s*|^\w+ ?:\s*$", "", line.strip(), flags=re.I) for line in mine)), sure


def first_for(path: str) -> Tuple[str, ...]:
    """The factors that come first for this person: ``[session] order`` in ``settings.toml`` of their own ESOI folder (``~/.esoi``, or ``ESOI_HOME``), else in the project's ``esoi.toml``; any of ``next_milestone.FACTORS``, and the others follow as they are."""
    own = projects.resolve_home(os.environ, Path.home()) / "settings.toml"
    held = parsed_toml(own).get("session", {}) if own.is_file() else {}
    if "order" not in held:
        try:
            held = load(start=Path(path).resolve().parent).session
        except ConfigMissing:
            held = {}
    order = held.get("order", [])
    if unknown := [name for name in order if name not in FACTORS] if isinstance(order, list) else [order]:
        raise ValueError(f"[session] order has {unknown[0]!r}. It is a list, first what matters most, of: {', '.join(FACTORS)}")
    return tuple(order)


def items(page: str, drafted: Optional[Dict[str, List[str]]] = None, today: Optional[datetime.date] = None) -> List[Dict[str, Any]]:
    """Every question and decision in the order of the page, with the group it belongs in now (``state``), its ``text``, and for one that waits what is asked (``do``), by when (``target``) and what it ``blocks`` (how much)."""
    today, found = today or datetime.date.today(), []
    seen = int(at[2]) if (at := owner_page.PAGE_ID.search(page)) else math.inf
    whole = [(group, text, owner_page.as_data(f"{owner_page.ANSWERS}\n{text}\n")) for group, text in owner_page.parts(page)[1]]
    grouped, first = any(group for group, _, _ in whole), min((d["number"] for _, _, data in whole for d in data["decisions"] if d.get("done")), default=math.inf)
    written = sorted((d["number"], on) for _, _, data in whole for d in data["decisions"] if (on := day(d["by"], None, today)))
    for group, text, data in whole:
        if data["questions"]:
            q, = data["questions"]
            found.append({"number": q["number"], "title": q["title"], "text": text, "new": q["number"] > seen, "state": "done" if q.get("answer") else "only_you", "said": q.get("answer", ""), "do": "", "target": "", "blocks": 0, "weighty": False, "sure": 1.0})
            continue
        d, = data["decisions"]
        by, (said, certain) = d["by"], words_of(d, owner_page.lines_of(text)[1:], drafted or {})
        made = max((on for number, on in written if number <= d["number"]), default=None)      # numbers only go up, so one without a date is no older than those before it
        needs, blocks = d.get("needs you", ""), re.sub(r"^(?:nothing|none|no)\b.*", "", d.get("blocks", ""), flags=re.I | re.S)
        clear = bool(said) and certain and not NO_ANSWER.fullmatch(said)
        if d.get("done") and not re.match(r"no\b|not\b", d["done"], re.I):
            state = "done"
        elif (needs or blocks) and not clear and (said or whose(by) != "owner"):
            state = "blocked" if blocks else "only_you"
        elif said and certain or whose(by) != "ai":      # on a page that had no groups yet, an answer that no command drafted counts as done, unless it stands below the first "Done:"
            old = group == owner_page.GROUPS["done"] or not grouped and not d.get("your answer") and d["number"] < first and d["title"] not in (drafted or {})
            state = "done" if old else "answered"
        else:
            state = "decided_for_you"
        ask = OTHERWISE.split(needs, maxsplit=1)[0]
        clean = re.sub(r"(?:https?://|(?<!\w)/)\S+", "", ask)      # a file's name may hold a date
        due = re.search(rf"(?:,? *\b(?:by|before|until|aiming for|no later than)\b[^.;]{{0,20}}?){DATE.pattern}(?: at the latest)?", clean)
        target = day(due[0] if due else clean, made, today) if state in ("blocked", "only_you") else None
        rest = (ask.replace(due[0], "") if due and not re.search(rf"(?:{'|'.join(WEEKDAYS)})\Z", due[0]) else ask).strip(" .,;")      # "before the Monday call" stays whole
        found.append({"number": d["number"], "title": d["title"], "text": text, "new": d["number"] > seen, "state": state, "said": said, "do": rest,
                      "target": target.isoformat() if target else "", "blocks": len(re.split(r"[;,]| and ", blocks)) if blocks else 0,
                      "weighty": bool(WEIGHTY.search(" ".join((d["title"], needs, blocks, d.get("change", ""))))), "sure": min([float(n) for n in re.findall(r"\b[01]?\.\d+\b", by)], default=1.0)})
    if re.match(r"blocked\b", owner_page.says(page), re.I) and not any(d["state"] == "blocked" for d in found):      # the page itself says that all of it stands still
        found = [{**d, "state": "blocked", "blocks": 1} if d["state"] == "only_you" else d for d in found]
    return found


def said_day(target: str) -> str:
    date = datetime.date.fromisoformat(target)
    return f"{date:%b} {date.day}"


def laid_out(d: Dict[str, Any]) -> str:
    """One question or decision as it stands in its group: once it waits, what is asked and the place to type stand under its title. One that never waited stays as it was written."""
    waits, opened = d["state"] in ("blocked", "only_you"), owner_page.opened(d["text"])
    return owner_page.closed(*opened, waits, waits and d["new"]) if "<!-- esoi " not in d["text"] and (waits or re.search(rf"^{owner_page.MINE}", d["text"], re.M)) else d["text"]


def held(page: str) -> Any:
    """Every line somebody wrote, by the decision it stands in: what must be the same before and after a move."""
    head, found = owner_page.parts(page)
    return Counter([tuple(sorted(owner_page.lines_of(head))), *(tuple([text.split("\n")[0], *sorted(line.rstrip() for line in text.split("\n")[1:] if line.strip() and not owner_page.MADE.fullmatch(line))]) for _, text in found)])


def arranged(page: str, drafted: Optional[Dict[str, List[str]]] = None, today: Optional[datetime.date] = None, first: Sequence[str] = (), looked: int = 0) -> str:
    """The page with its decisions in their groups, the most important first. Only whole decisions move; were anything to get lost, nothing is changed. ``first``: what this person puts first (``first_for``). ``looked``: the highest number that they have seen, so it isn't new to them."""
    page = owner_page.named(page, looked)
    found = items(page, drafted, today)
    if not found:
        return page
    mine = partial(rank_for_owner, first=first)
    order = {"blocked": mine, "only_you": mine, "decided_for_you": lambda d: (not d["weighty"], d["sure"], -d["number"])}
    out = [owner_page.parts(page)[0].rstrip("\n")]
    for state, title in owner_page.GROUPS.items():
        rows = sorted((d for d in found if d["state"] == state), key=order.get(state, lambda d: -d["number"]))
        out += [f"# {title}"] * bool(rows) + [laid_out(d) for d in rows]
    new = "\n\n\n".join(out) + "\n"
    if held(new) != held(page):
        raise ValueError("something on the page would get lost in sorting it, so it stays as it is")
    return new


def calm(path: str, quiet: float = CALM) -> bool:
    """Whether the owner has not saved the page for a while and is not writing on it."""
    return Path(path).is_file() and time.time() - Path(path).stat().st_mtime >= quiet and owner_page.status_of(owner_page.read(path)) != owner_page.DRAFT


def drafted_on(path: str) -> Dict[str, List[str]]:
    """What ESOI kept of the decisions its commands wrote on a page, in the project it lies in."""
    try:
        return owner_page.kept(load(start=Path(path).resolve().parent), path).get("drafted", {})
    except ConfigError:      # a page needs no project
        return {}


def of_page(path: str) -> List[Dict[str, Any]]:
    return items(owner_page.read(path), drafted_on(path))


def by_group(path: str) -> Dict[str, List[Dict[str, Any]]]:
    """The groups of a page as plain data, for any screen."""
    found = of_page(path)
    return {state: sorted((d for d in found if d["state"] == state), key=partial(rank_for_owner, first=first_for(path))) for state in owner_page.GROUPS}


def sort(path: str, quiet: float = CALM, looked: int = 0) -> str:
    """The page put in its groups, unless it was saved a moment ago."""
    if not calm(path, quiet):
        return f"Left as it is: {path} was saved within the last {quiet:g} seconds, or its owner is still writing"
    return f"{'Sorted' if owner_page.write(path, lambda page: arranged(page, drafted_on(path), first=first_for(path), looked=looked)) else 'Already sorted:'} {path}"


def beside(status: str) -> str:
    """The owner's page of the AI's page ``X.status.md``: ``X.md`` beside it, blank where there is none."""
    page = Path(status).with_name(Path(status).name.replace(".status.", "."))
    return str(page) if page.name != Path(status).name and page.is_file() else ""


def pointed(status: str, page: str) -> str:
    """The AI's page with one line on top of "To review" that says how many wait, and where, and above it what the work serves where the owner's page names that. It stays as it was where nothing was ever asked."""
    if not page or not status.strip() or not re.search(r"^## To review[ \t]*$", status, re.M):
        return status
    waiting, serves = sorted((d for d in of_page(page) if d["state"] in ("blocked", "only_you")), key=partial(rank_for_owner, first=first_for(page))), owner_page.serves_of(owner_page.read(page))
    due = min((d["target"] for d in waiting if d["target"]), default="")
    line = f"**Needs you: {len(waiting) or 'nothing'}{f' (first by {said_day(due)})' if due else ''}{f', in {Path(page).name}' if waiting else ''}**\n\n" if waiting or POINTER.search(status) else ""
    return re.sub(r"^(## To review)[ \t]*\n+", lambda m: (f"Serves: {serves}\n\n" if serves else "") + f"{m[1]}\n{line}", re.sub(r"^Serves: .*\n+(?=## To review)", "", POINTER.sub("", status), flags=re.M), count=1, flags=re.M)


def ranking(pages: Sequence[str], today: Optional[datetime.date] = None) -> List[str]:
    """What waits for the owner over all pages, one for each effort, in one order, each with why it stands there and the line of the page where they answer; what is new to them is named first. Work that its owner accepted asks nothing."""
    today, found, first = today or datetime.date.today(), [], first_for(pages[0])
    for path in pages:
        page = owner_page.read(path)
        if owner_page.status_of(page) != owner_page.ACCEPTED:
            found += [{**d, "page": Path(path), "line": page[:page.index(d["text"])].count("\n") + 1, "serves": owner_page.serves_of(page)} for d in items(page, drafted_on(path)) if d["state"] in ("blocked", "only_you")]
    found.sort(key=partial(rank_for_owner, first=first))
    fresh = [f"{n} ({d['title'].rstrip('. ')})" for n, d in enumerate(found, 1) if d["new"]]
    out, group = [f"New since you last saved there: {', '.join(fresh)}"] * bool(fresh), ""
    for n, d in enumerate(found, 1):
        if d["state"] != group and first[:1] in ((), ("stops work",)):      # another order of their own goes across the groups
            out += [""] * bool(out) + [f"## {owner_page.GROUPS[d['state']]}"]
        group, title = d["state"], d["title"].rstrip(". ")
        due = datetime.date.fromisoformat(d["target"]) if d["target"] else None
        when = [f"{'by' if due >= today else 'was due'} {said_day(d['target'])}"] if due and (due < today or f"{due:%B} {due.day}" not in title) else []
        why = "; ".join(["new"] * d["new"] + ["work stands still"] * bool(d["blocks"]) + when)
        ask = short(re.split(r"(?<=[.!?])\s", d["do"])[0], 110)
        out.append(f"{n}. **{title}{'' if title.endswith(('?', '!')) or not ask else ':'}** {ask}{f' ({why})' if why else ''} [{d['page'].stem} {d['number']}]({d['page'].resolve()}:{d['line']}){' for ' + d['serves'] if d['serves'] else ''}")
    return out or ["Nothing waits for you."]


def holding(project: Config, solution: str) -> List[str]:
    """What stops the work on a solution until its owner answers, on the pages that ``esoi session status`` was asked about; every such page where no solution is named."""
    pages = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((Path(project.structure) / "interactions" / "pages").glob("*.json"))]
    return [f"Waits for the owner: decision {d['number']} in {Path(p['path']).name}, {d['title']}" for p in pages if p.get("solution") and solution in ("", p["solution"]) and Path(p["path"]).is_file()
            for d in sorted(items(owner_page.read(p["path"]), p.get("drafted", {})), key=rank_for_owner) if d["state"] == "blocked"]


def next_for_owner(pages: Sequence[str]) -> Tuple[List[str], Optional[str]]:
    """``esoi next PAGE...``: ``(lines to print, what is wrong)``."""
    return told(pages, lambda: ranking(pages))


def told(pages: Sequence[str], what: Callable[[], List[str]]) -> Tuple[List[str], Optional[str]]:
    if gone := [p for p in pages if not Path(p).is_file()]:
        return [], f"there is no page {', '.join(gone)}"
    try:
        return what(), None
    except (OSError, UnicodeDecodeError, ValueError) as error:
        return [], f"a page can't be read or written: {error}"
