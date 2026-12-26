"""The OWNER's page of a session: a prompt, which may change over time, then questions and answers, all of it the owner's to edit in any editor.

* ``esoi session answers --person KEY --page FILE`` carries out what the owner typed behind "Answer:", once, by the same questions and commands as ``esoi next`` at a terminal (``answer_in_place.Round``), and adds
  what ``esoi next`` asked since. A changed answer takes the place of the earlier one, which stays with the act (``earlier``). One that doesn't fit is said with the reason and stays as it was typed.

A question is known by the comment under its heading. Nothing the owner wrote is changed or removed, also when they save while a command writes. No model is called.
"""
from __future__ import annotations

import os
import re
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
ANSWER = re.compile(r"^Answer:(.*?)(?=^By:|\Z)", re.M | re.S)      # an answer may take several lines
BY = re.compile(r"^By:[ \t]*(.*)$", re.M)
OF_THE_PAGE = re.compile(r"^(?:About|Choices|Also|By):.*$|^```$", re.M)
WHO = "Who decides this?"      # the page says it: whose answers these are
KNOWN = "knowledge.csv"      # like the results it is only added to, so a changed answer takes out what the earlier one added


def plain(text: str) -> str:
    return " ".join(text.split())


# ---- reading and writing the file ----------------------------------------------------------------------------------------------------------------------------------------------------------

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


# ---- the questions on the page -------------------------------------------------------------------------------------------------------------------------------------------------------------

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
    times: Dict[str, int] = {}
    for at, entry in enumerate(interactions.store_for(project).load(person).get("acts", [])):
        times[entry["id"]] = n = times.get(entry["id"], 0) + 1
        with typed_by_a_person():
            act, asks, step = as_asked(entry.get("act", {}), entry.get("scope", ""))
        kind = act.get("kind", "")
        question = answer_in_place.REPLIES[kind][0] if kind in answer_in_place.REPLIES else asks[0].question if asks else act.get("question") or act.get("text", "")
        labels = [str(c.get("text") or c.get("name") or c.get("label") or c.get("id") or c.get("solution_id") or "") for c in act.get("choices", [])]
        shown: List[str] = []
        if kind == "choose-option":
            labels = [str(o["value"]) for o in act.get("options", [])]
        elif act.get("screen"):
            shown, labels = screen.plain(p for p in answer_in_place.screen_of(act) if not p.text.endswith(":")), []
        if asks:
            labels = list(asks[0].choices)
        found.append({"id": entry["id"] + (f" {n}" if n > 1 else ""), "at": at, "act": act, "about": act.get("spec_id") or entry.get("scope", ""), "gone": entry.get("status") in ("stale", "superseded") or kind == "apply-option",      # that one is for the AI: a person alone is never asked it
                     
                      "question": plain(question), "shown": shown, "also": plain(" ".join(a.question for a in asks[1:] if not a.question.startswith(WHO))), "choices": "; ".join(f"{n} {plain(label)}" for n, label in enumerate(labels, 1)),
                      "answer": str(entry.get("answer") or "") if entry.get("status") == "answered" else "", "by": str(entry.get("answered_by") or ""), "scope": entry.get("scope", ""), "wrote": entry.get("wrote")})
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
    where = block_of(page, entry)
    if not where:
        return "", ""
    block = page[slice(*where)]
    found = ANSWER.search(block)
    rest = OF_THE_PAGE.sub("", ANSWER.sub("", block, count=1))
    ours = {plain(line) for line in entry.get("shown", [])}
    return found[1].strip() if found else "", " ".join(line.strip() for line in rest.split("\n") if line.strip() and plain(line) not in ours)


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
    return "\n".join([f"{page}\n\n\n## {number}. {title}", *lines]) + "\n"


def answers_page(page: str, entries: List[Dict[str, Any]]) -> str:
    """The owner's page with each question it lacks added at the end. An answer that ESOI holds is filled in only where the page has none."""
    page = filled(page, entries).rstrip("\n") + "\n"
    for e in entries:
        if not e.get("gone") and not block_of(page, e):
            shown = ["```", *e["shown"], "```"] if e.get("shown") else []
            page = with_section(page, e["question"], [f"<!-- esoi {e['id']} -->", "", *shown, f"About:   {e['about']}", *([f"Choices: {e['choices']}"] if e["choices"] else []),
                                                      *([f"Also:    {e['also']} (on a line of its own under the answer, where it applies)"] if e.get("also") else []),
                                                      f"Answer:  {e['answer']}".rstrip(), f"By:      {(e['by'] or 'you') if e['answer'] else ''}".rstrip()])
    return page if ANSWERS in page else page.lstrip("\n") + ("\n\n" if page.strip() else "") + ANSWERS + "\n"


# ---- carrying out what was typed -----------------------------------------------------------------------------------------------------------------------------------------------------------

class FromPage(answer_in_place.Round):
    """A question of ``esoi next`` answered with what stands on the page, a line for each thing it asks, as if that had been typed at the terminal."""

    def __init__(self, project: Config, entry: Dict[str, Any], person: str, text: str, run: Callable[[List[str]], int], config_path: Optional[str]) -> None:
        super().__init__(project, entry["scope"], run, config_path)
        self.person, self.text, self.lines, self.commands = person, text, [text], []
        self.options = {str(n): str(o["value"]) for n, o in enumerate(entry["act"].get("options", []), 1)}
        self.question = self.wrong = ""
        self.did, self.notes = False, []

    def show(self, *pieces: screen.Piece) -> None:
        for p in pieces:
            if p.is_ in ("failed", "look"):
                self.wrong = plain(p.text)
            elif p.is_ == "question":
                self.question = p.text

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
        done = super().saved(words)
        self.did = self.did or done
        return done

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
    paths = {p for _, folder in intents.folders(project) for p in folder.glob("*.csv") if p.name != "corrections.csv"} | ({project.results_path} if project.results_path.is_file() else set())
    return {p: [{k: v for k, v in row.items() if v} for row in read_csv(p)] for p in sorted(paths)}


def less(rows: List[Dict[str, str]], others: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """The rows without the others, each taken away once and the latest first: two notes may be the same."""
    out = rows[::-1]
    for row in others:
        if row in out:
            out.remove(row)
    return out[::-1]


def take(project: Config, person: str, entry: Dict[str, Any], text: str, run: Callable[[List[str]], int], config_path: Optional[str]) -> Tuple[bool, List[str]]:
    """Carry out one answer, and keep it with the act. ``(whether it was taken, what to say)``."""
    before, held = tables(project), entry["wrote"] or {}
    asking = FromPage(project, entry, person, text, run, config_path)
    keys = dict(rowedit.KINDS.values())
    was, put_back, why = entry["answer"], {}, ""
    with typed_by_a_person():
        if held.get("fields"):      # their earlier words stand in these fields, so the new ones take their place there
            for ident, field, cut in held["fields"]:
                if not asking.saved(["specs", "set", ident, field, short(plain(text)) if cut else plain(text), "--by", "person"]):
                    why = asking.wrong
                    break
        else:
            for path in (p for p in before if held.get("rows", {}).get(p.name)):
                put_back[path] = path.read_bytes()
                write_csv(path, read_header(path), less(before[path], held["rows"][path.name]))
            before = tables(project) if put_back else before
            why = asking.carry_out(entry["act"], entry["scope"])
    if why:
        for path, content in put_back.items():
            path.write_bytes(content)
        return False, [f"  Not taken: {why}. It stays on the page as it was typed."]
    after, words = tables(project), plain(text)
    new = {path: less(rows, before.get(path, [])) for path, rows in after.items()}
    fields = held.get("fields") or [[row[keys[path.name]], c, value != words] for path, rows in new.items() if path.name in keys for row in rows for c, value in row.items()
                                         if value in (words, short(words)) and c != keys[path.name] and not entry["choices"]]
    noted = {path.name: [row for row in rows if path.name != KNOWN or row["knowledge_id"] not in {r["knowledge_id"] for r in before.get(path, [])}] for path, rows in new.items() if path.name == KNOWN or path == project.results_path}
    store = interactions.store_for(project)
    record = store.load(person)
    act = record["acts"][entry["at"]]
    act["wrote"] = {"fields": fields, "rows": noted}
    interactions.close(store, person, record, act, text, person)
    entry.update(answer=text, by=person)
    places = [f"{path.relative_to(project.root).as_posix()} ({', '.join(dict.fromkeys(next(iter(row.values())) for row in rows))})" for path, rows in new.items() if rows]
    return True, ([f"  In place of: {plain(was)}"] if was else []) + [f"  Carried out: esoi {shlex.join(words)}" for words in asking.commands] + asking.notes + [f"  Changed: {', '.join(places) or 'no specification; the words are kept with the question'}"] + ([f"  Not used: {' '.join(asking.lines)}"] if asking.lines and asking.did and not held.get("fields") else [])


def carry_out(project: Config, person: str, page: str, entries: List[Dict[str, Any]], run: Callable[[List[str]], int], config_path: Optional[str]) -> List[str]:
    """Every answer on the page that isn't carried out yet, in the order of the page; ``entries`` hold the answers afterwards."""
    out: List[str] = []
    for e in sorted((e for e in entries if block_of(page, e)), key=lambda e: block_of(page, e) or ()):
        text, elsewhere = typed(page, e)
        by = BY.search(page[slice(*(block_of(page, e) or (0, 0)))])
        name = f"“{short(e['question'], 60)}”"
        if not text and e["answer"] and e["wrote"]:
            store = interactions.store_for(project)
            record = store.load(person)
            interactions.close(store, person, record, record["acts"][e["at"]], "", person)
            e["answer"] = ""
            out.append(f"The answer to {name} was taken off the page. What it changed stays; ask the owner if it should go.")
        elif not text and not e["answer"] and elsewhere:
            out.append(f"Under {name} there are words that don't stand behind \"Answer:\", so they are not taken as the answer: {elsewhere}")
        elif text and plain(text) != plain(e["answer"]):
            if by and AI_NAMES.match(by[1]) and by[1].strip() != e["by"]:
                out.append(f"The answer to {name} is not taken: \"By:\" says that an AI wrote it.")
                continue
            _, said = take(project, person, e, text, run, config_path)
            out += [f"Answer to {name}: {plain(text)}", *said]
    return out


def answers(project: Config, person: str, path: str, run: Callable[[List[str]], int], config_path: Optional[str] = None) -> Tuple[List[str], Optional[str]]:
    """The command: ``(lines to print, what is wrong)``. With no ``path`` the page is printed and nothing is written."""
    if not interactions.resolved(person):
        return [], "whose answers? `esoi session answers --person KEY`, with the key given to `esoi next --person KEY`"
    entries = asked(project, person)
    if not path:
        return answers_page("", entries).splitlines(), None
    try:
        out = carry_out(project, person, read(path), entries, run, config_path)
        return [*out, f"{'Wrote' if write(path, lambda page: answers_page(page, entries)) else 'Already current:'} {path}"], None
    except (OSError, UnicodeDecodeError) as error:
        return [], f"{path}: {error}"
