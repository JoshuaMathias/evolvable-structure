"""What needs the owner of a session, worked out from their page alone, so that nobody has to keep a list of it by hand.

* ``esoi session status SOLUTION --page X.status.md`` puts it at the top of "To review", for the owner's page ``X.md`` beside it; ``esoi session needs X.md --page X.status.md`` renews only that.
* ``esoi session needs PAGE...`` prints one list over several owner's pages, what is blocked first.

Whose words are whose: where ESOI kept what ``esoi session decide`` wrote, everything else in that decision is the owner's. Without that, what stands below "By:" and is none of the fields is theirs, and so is a
decision whose "By:" names no AI. No name or label is looked for. When in doubt it waits, with what they wrote. The order comes from the page, never from a judgment, and no model is called.
"""
from __future__ import annotations

import datetime
import json
import math
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from esoi.structure.intent_registry.config import Config, ConfigError, load
from esoi.structure.intent_registry.who_writes import AI_NAMES
from esoi.ui.share_a_session import owner_page

GROUPS = {"blocked": "Blocked until you answer", "only_you": "Only you can decide, whenever you like", "decided_for_you": "Decided for you, going ahead: overrule if you disagree", "answered": "Answered by you, being carried out"}
MEANS = {"blocked": " (work stands still)", "only_you": " (nothing happens with these until then, other work goes on)"}
MOST, MOST_OF_ALL, DAYS = 7, 20, 3      # lines of a group on one page and over several, and how long a decision made for the owner is shown
OPEN, CLOSE = "<!-- esoi needs: made by command from {page}, so answer there. Answered before: {before} -->", "<!-- esoi needs end -->"
MADE = re.compile(r"<!-- esoi needs: .*?(?:Answered before: ([\d, ]+|none ))?-->\n.*?" + re.escape(CLOSE) + r"\n*", re.S)
MONTHS = "Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sept?(?:ember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?"
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
DATE = re.compile(rf"\b(?:(\d{{4}})-(\d\d)-(\d\d)|(?:(?:{'|'.join(WEEKDAYS)}),? )?({MONTHS})\.? (\d{{1,2}})(?:st|nd|rd|th)?\b(?:,? (\d{{4}}))?|(\d{{1,2}})\.? ({MONTHS})\b(?: (\d{{4}}))?|({'|'.join(WEEKDAYS)}))\b")
OTHERWISE = re.compile(r"[.;,]?\s+(?:if (?:you say nothing|nothing happens)|otherwise|until then)\b", re.I)      # what follows says what happens without an answer
WEIGHTY = re.compile(r"undone|irreversible|\bpermanent|in your name|under your name|\bpublic|\bpublish|\brelease|\bsen[dt]\b|goes out|\bpay|\bbuy|\bcosts?\b|\bmoney|\bspen[dt]|[$€£]\s?\d", re.I)
NO_ANSWER = re.compile(r"(?!(?:yes|ok|okay|no(?! idea)|sure|go)\b[^?]{2})[^.!]*\?+|\W*|(?:later|not (?:sure|yet)|no idea|let me (?:think|check|see)|i'?ll (?:think|look|check|see)|hmm+|wait|tbd|todo|maybe|unsure)\b.*", re.I | re.S)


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


def words_of(d: Dict[str, Any], drafted: Dict[str, List[str]]) -> Tuple[str, bool]:
    """``(what the owner wrote in a decision, whether that is certain)``. A label they put before it, such as their name, is left out."""
    kept, sure = drafted.get(d["title"]), True
    if kept is not None:
        mine = [owner_page.FIELD.sub("", line) for line in d["lines"] if line not in kept and not re.match(r"(?:By|Done) *:", line, re.I)]
    elif not (mine := d.get("added", "").split("\n"))[0]:      # what the AI asked about once more, or something among the drafted fields with a label of its own, may be either's
        mine, sure = d["asked_again"].split("\n") if d.get("asked_again") else [line for line in d["lines"] if OWN_LABEL.match(line) and not owner_page.FIELD.match(line)], False
    return owner_page.plain(" ".join(re.sub(r"^(?!yes|no|ok)\w+ \w+ ?:\s*|^\w+ ?:\s*$", "", line.strip(), flags=re.I) for line in mine)), sure


def items(page: str, drafted: Optional[Dict[str, List[str]]] = None, today: Optional[datetime.date] = None) -> List[Dict[str, Any]]:
    """Every decision with its ``state``: ``blocked``, ``only_you``, ``decided_for_you``, ``answered`` or ``done``; and the questions that wait for an answer. In the order of the page."""
    from esoi.ui.share_a_session.session_page import one_line
    data, lines, today, made, found = owner_page.as_data(page), {n: owner_page.lines_of(block) for n, _, block in owner_page.sections(page)}, today or datetime.date.today(), None, []
    for d in ({**d, "lines": lines[d["number"]]} for d in data["decisions"]):
        by, (said, certain) = d.get("by", ""), words_of(d, drafted or {})
        own = day(by, None, today)
        made = max(filter(None, (made, own)), default=None)      # the page grows at its end, so one without a date is no older than those above it
        needs, blocks = d.get("needs you", ""), re.sub(r"^(?:nothing|none|no)\b.*", "", d.get("blocks", ""), flags=re.I | re.S)
        clear = bool(said) and certain and not NO_ANSWER.fullmatch(said)
        if d.get("done") and not re.match(r"no\b|not\b", d["done"], re.I):
            state = "done"
        elif (needs or blocks) and not clear and (said or whose(by) != "owner"):
            state = "blocked" if blocks else "only_you"
        else:
            state = "answered" if said and certain or whose(by) != "ai" else "decided_for_you"
        ask = OTHERWISE.split(re.sub(r"(?:https?://|(?<!\w)/)\S+", "", needs), maxsplit=1)[0]
        due = re.search(rf"(?:,? *\b(?:by|before|until|aiming for|no later than)\b[^.;]{{0,20}}?){DATE.pattern}(?: at the latest)?", ask)
        rest = ask.replace(due[0], "") if due and not re.search(rf"(?:{'|'.join(WEEKDAYS)})\Z", due[0]) else ask      # "before the Monday call" stays whole
        answer = re.sub(r"^(?:yes|ok|no)\b[.,: ]*", "", d.get("answer", ""), flags=re.I) if state == "decided_for_you" else ""
        sures = [float(n) for n in re.findall(r"\b[01]?\.\d+\b", by)]
        date = day(due[0] if due else ask, made, today) if state in ("blocked", "only_you") else None
        found.append({"number": d["number"], "title": d["title"], "state": state, "made": made.isoformat() if made else "", "date": date.isoformat() if date else "",
                      "do": one_line(answer or d.get("change", ""), 110).strip(" .") if state == "decided_for_you" else one_line(rest, 110).strip(" .,;") if state != "answered" else "",
                      "waits": one_line(blocks, 110) if state == "blocked" else "", "said": one_line(said or d.get("answer", ""), 110) if state == "answered" else one_line(said, 110) if state != "decided_for_you" else "", "drafted": d["title"] in (drafted or {}), "sure": min(sures, default=1.0),
                      "weighty": bool(WEIGHTY.search(" ".join((d["title"], needs, blocks, d.get("change", "")))))})
    if re.match(r"blocked\b", owner_page.says(page), re.I) and not any(d["state"] == "blocked" for d in found):      # the page itself says that all of it stands still
        found = [{**d, "state": "blocked"} if d["state"] == "only_you" else d for d in found]
    return found + [{"number": q["number"], "title": q["title"], "state": "only_you", "made": "", "date": "", "do": "", "waits": "", "said": one_line(q.get("added", ""), 110), "drafted": False, "sure": 1.0, "weighty": False}
                    for q in data["questions"] if not q.get("answer")]


def rank(d: Dict[str, Any]) -> Tuple[Any, ...]:
    """The most important first: the soonest date, then what can't be undone, goes out or costs money, then how unsure the drafted answer is, then the newest."""
    return d["date"] or "9999", not d["weighty"], d["sure"], -d["number"]


def grouped(found: List[Dict[str, Any]], before: Optional[List[int]] = None, today: Optional[datetime.date] = None) -> Dict[str, Any]:
    """The groups as plain data. ``before``: the numbers answered before anybody kept count, taken as done; left out, those above the first "Done:" that no command drafted. ``earlier``: how many decided for the owner are left out."""
    since = ((today or datetime.date.today()) - datetime.timedelta(DAYS)).isoformat()
    first = next((d["number"] for d in found if d["state"] == "done"), math.inf)
    old = {d["number"] for d in found if d["state"] == "answered" and (d["number"] in before if before is not None else d["number"] < first and not d["drafted"])}
    kept = [d for d in found if d["number"] not in old and (d["state"] != "decided_for_you" or d["made"] >= since)]
    return {**{g: sorted((d for d in kept if d["state"] == g), key=rank) for g in GROUPS}, "earlier": sum(d["state"] == "decided_for_you" for d in found) - sum(d["state"] == "decided_for_you" for d in kept), "before": sorted(old)}


def line(d: Dict[str, Any], today: datetime.date, name: str) -> str:
    """One decision in a line; ``name`` is its number, with the page it stands on where there are several."""
    date = datetime.date.fromisoformat(d["date"]) if d["date"] else None
    when = f" ({'by' if date >= today else 'was due'} {date:%b} {date.day})" if date else ""
    title = d["title"].rstrip(". ")
    more = [f"{title}{'' if title.endswith(('?', '!')) or not (d['do'] or d['state'] == 'answered') else ':'}", d["do"]] + [f"\"{d['said']}\""] * (d["state"] == "answered")
    more[-1 if more[-1] else 0] += f". Waits for it: {d['waits']}" * bool(d["waits"]) + (f". Is this your answer? \"{d['said']}\"" if d["said"] and d["state"] != "answered" else "")
    return f"- **{name}**{when} {' '.join(filter(None, more))}"


def block(found: List[Dict[str, Any]], page: str, status: str, today: Optional[datetime.date] = None) -> str:
    """What needs the owner, as it stands on the AI's page between two comments; ``status`` is that page as it was, which remembers what was answered before the first time."""
    today, was = today or datetime.date.today(), MADE.search(status)
    before = None if was is None or was[1] is None else [int(n) for n in re.findall(r"\d+", was[1])]
    groups, out = grouped(found, before, today), []
    for g, title in GROUPS.items():
        rows, earlier = groups[g], groups["earlier"] if g == "decided_for_you" else 0
        if rows or earlier:
            out += [f"**{title}**{MEANS.get(g, '')}", *(line(d, today, str(d["number"])) for d in rows[:MOST]), *[f"- and {len(rows) - MOST} more: {', '.join(str(d['number']) for d in rows[MOST:])}"] * (len(rows) > MOST),
                    *[f"- {'and ' * bool(rows)}{earlier} from earlier{'' if rows else ', nothing new'}"] * bool(earlier), ""]
        elif g == "blocked":
            out += [f"**{title}: nothing.**", ""]
    return "\n".join([OPEN.format(page=page, before=", ".join(map(str, groups["before"])) or "none"), *out[:-1], CLOSE])


def on_top(status: str, made: str) -> str:
    """The AI's page with that at the top of "To review"; what the AI wrote below it stays."""
    bare = MADE.sub("", status)
    if not re.search(r"^## To review[ \t]*$", bare, re.M):
        at = re.search(r"^## ", bare, re.M)
        bare = bare[:at.start()] + "## To review\n\n" + bare[at.start():] if at else bare.rstrip("\n") + "\n\n## To review\n"
    head, rest = re.split(r"(?<=\n)(?=## To review)", "\n" + bare, maxsplit=1)
    title, _, rest = rest.partition("\n")
    rest = re.sub(r"\A\s*Nothing yet\.[ \t]*(?=\n+## |\s*\Z)", "", rest).strip("\n")      # it would contradict the list
    return f"{head[1:]}{title}\n{made}\n" + (f"\n{rest}\n" if rest else "")


def of_page(path: str) -> List[Dict[str, Any]]:
    """What needs its owner on one page, with what ESOI kept of it in the project it lies in."""
    try:
        drafted = owner_page.kept(load(start=Path(path).resolve().parent), path).get("drafted", {})
    except ConfigError:      # a page needs no project
        drafted = {}
    return items(owner_page.read(path), drafted)


def renewed(status: str, page: str) -> str:
    """The AI's page with what needs the owner of ``page`` at its top; as it was where nothing was ever asked."""
    found = of_page(page) if page and status.strip() else []
    return on_top(status, block(found, Path(page).name, status)) if found or page and MADE.search(status) else status


def beside(status: str) -> str:
    """The owner's page of the AI's page ``X.status.md``: ``X.md`` beside it, blank where there is none."""
    page = Path(status).with_name(Path(status).name.replace(".status.", "."))
    return str(page) if page.name != Path(status).name and page.is_file() else ""


def over(pages: Sequence[str], today: Optional[datetime.date] = None) -> List[str]:
    """One list over several owner's pages: what is blocked first, then what only they can decide, then where each page stands. Work that its owner accepted asks nothing."""
    today, out = today or datetime.date.today(), []
    found = [{**d, "page": p, "name": f"{Path(p).stem} {d['number']}"} for p in pages if owner_page.status_of(owner_page.read(p)) != owner_page.ACCEPTED for d in of_page(p)]
    for g in ("blocked", "only_you"):
        rows = sorted((d for d in found if d["state"] == g), key=rank)
        out += [f"## {GROUPS[g]}{'' if rows else ': nothing'}", *(line(d, today, f"[{d['name']}]({Path(d['page']).resolve()})") for d in rows[:MOST_OF_ALL]),
                *[f"- and {len(rows) - MOST_OF_ALL} more: {', '.join(d['name'] for d in rows[MOST_OF_ALL:])}"] * (len(rows) > MOST_OF_ALL), ""]
    return [*out, "## Your pages", *(f"- [{Path(p).stem}]({Path(p).resolve()}): {owner_page.says(owner_page.read(p)) or 'no status'}" for p in pages)]


def command(pages: Sequence[str], status: str) -> Tuple[List[str], Optional[str]]:
    """``(lines to print, what is wrong)``: the list over the pages, or with ``status`` that AI's page renewed at its top."""
    if gone := [p for p in pages if not Path(p).is_file()] + [status] * bool(status and not Path(status).is_file()):
        return [], f"there is no page {', '.join(gone)}"
    if not pages or status and len(pages) > 1:
        return [], "which page? `esoi session needs PAGE...`, or one page with `--page` and the AI's page to renew"
    try:
        return ([f"{'Wrote' if owner_page.write(status, lambda text: renewed(text, pages[0])) else 'Already current:'} {status}"] if status else over(pages)), None
    except (OSError, UnicodeDecodeError) as error:
        return [], f"a page can't be read or written: {error}"
