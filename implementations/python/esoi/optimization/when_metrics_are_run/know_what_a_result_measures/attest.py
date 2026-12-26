"""Attestations: a person says the arm's own code changed but not what its result measures.

A result goes stale when the arm's own code changes (``esoi.optimization.when_metrics_are_run.know_what_a_result_measures.staleness``). Some changes cannot move the number: a rename, a
comment, a refactor that keeps behaviour. ``esoi attest <component> <impl> --reason "..."`` records that, in
``attestations.csv`` beside the results log (commit it with the code it covers). An attestation names the commit range it covers
(``from_sha``, the commit the result was recorded at or the end of the previous attestation, through ``through_sha``), who made it
and why. The result then counts as current for that range, and goes stale again on any later change to the arm's own code outside
it. Staleness only informs: it never blocks the selection rule and never starts a re-run, attested or not.

An attestation is refused when no reason is given, when the arm has no whole-run result to attest, when that result was recorded
on uncommitted code, when nothing in the arm's own code changed (it is already current), and when the arm's own code changed
outside the range (an uncommitted edit, or a commit after ``--through``): commit it, or attest through it, or re-run. Standard
library only; nothing is run.

``esoi attest <solution> <alternative> --result RESULT`` is the same statement by a person about something no program ran: how one try of an
alternative went. It adds a row marked ``by hand`` to the results log (``note_result``; read by ``esoi.optimization.leaderboard.noted_by_hand``). When the metric's
words, the intent's vision or the solution's purpose change, such results are set aside until ``esoi attest <solution> <alternative> --reason "..."`` confirms that they still count (``confirm_words``): an attestation
whose range runs from the old words to the new ones.
"""
from __future__ import annotations

import contextlib
import csv
import getpass
import json
import shlex
import subprocess
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.terminal_text import failure, quoted, word
from esoi.structure.library_adoption import screen
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.specs import retired_ways
from esoi.structure.intent_registry.who_writes import who_writes
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import git_changes

FILE = "attestations.csv"
COLUMNS = ["date", "component", "impl", "from_sha", "through_sha", "author", "reason", "files", "code_fingerprint"]
Row = Dict[str, str]


class AttestError(ValueError):
    """The attestation is refused; the message says what to do instead."""


def path_of(config: Config) -> Path:
    return config.results_path.parent / FILE


def read(config: Config) -> List[Row]:
    return read_csv(path_of(config))


def chain(config: Config, component: str, impl: str, sha: str) -> List[Row]:
    """The attestations that follow one another from the commit a result was recorded at: each starts where the one before ended."""
    rows = [r for r in read(config) if r.get("component") == component and r.get("impl") == impl]
    found: List[Row] = []
    base = sha.removesuffix("-dirty")
    progressed = True
    while progressed:
        progressed = False
        for row in rows:
            if row.get("from_sha") == base and row not in found:
                found.append(row)
                base = row.get("through_sha", "")
                progressed = True
                break
    return found


def covered_base(config: Config, component: str, impl: str, sha: str) -> str:
    """The commit from which the arm's own code counts: the row's own, or where its attestations end."""
    found = chain(config, component, impl, sha)
    return found[-1]["through_sha"] if found else sha


def covered_fingerprint(config: Config, component: str, row: Row) -> str:
    """The fingerprint of the code that a result stands for: the row's own, or the one its last attestation noted."""
    found = chain(config, component, row.get("impl", ""), row.get("git_sha", ""))
    return (found[-1] if found else row).get("code_fingerprint") or ""


def note(config: Config, component: str, impl: str, sha: str) -> str:
    """``current by attestation (reason)`` for a result that has attestations, '' for one that has none."""
    found = chain(config, component, impl, sha)
    if not found:
        return ""
    return "current by attestation (" + "; ".join(r.get("reason", "") for r in found) + ")"


def git(config: Config, *args: str) -> Tuple[int, str]:
    done = subprocess.run(["git", *args], cwd=config.root, capture_output=True, text=True)
    return done.returncode, done.stdout.strip()


def author_of(config: Config) -> str:
    _, name = git(config, "config", "user.name")
    _, email = git(config, "config", "user.email")
    return f"{name} <{email}>" if name and email else name or email or getpass.getuser()


def range_end(config: Config, base: str, through: str) -> str:
    """The commit an attestation runs through: ``through`` (default HEAD), which must be a commit descending from ``base``."""
    code, end = git(config, "rev-parse", "--short", through or "HEAD")
    if code != 0 or not end:
        raise AttestError(f"{through or 'HEAD'} is not a commit here")
    code, _ = git(config, "merge-base", "--is-ancestor", base, end)
    if code != 0:
        raise AttestError(f"{end} does not descend from {base}, the commit the result stands on")
    return end


def attestable_range(config: Config, component: str, impl: str, row: Row, through: str, staleness: Any):
    """``(base, end, what changed inside)`` of the commit range an attestation covers, or raise ``AttestError`` when none can be attested."""
    sha = row.get("git_sha", "").strip()
    if not sha or sha.endswith("-dirty"):
        raise AttestError(f"its latest row was recorded {'on uncommitted code' if sha else 'with no commit'}, so there is no commit range to attest; re-run it with --record")
    base = covered_base(config, component, impl, sha)
    end = range_end(config, base, through)
    inside = staleness.explain(config, component, impl, base, until=end)
    if inside is None:
        raise AttestError(git_changes.cannot_compare(config.root, base))
    outside = staleness.explain(config, component, impl, end)
    if outside and outside["counts"]:
        raise AttestError("the arm's own code changed outside the range " + f"{base}..{end}: " + "; ".join(outside["counts"][:5])
                          + " (commit it and attest through it, or re-run the arm)")
    if not inside["counts"]:
        raise AttestError(f"nothing in the arm's own code changed between {base} and {end}: the result is already current")
    return base, end, inside


def append_entry(path: Path, entry: Row) -> None:
    """Append one attestation to the CSV, writing the header when the file is new."""
    fresh = not path.is_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    if not fresh and read_header(path) != COLUMNS:   # written before a column was added: the older entries leave it blank
        write_csv(path, COLUMNS, [{name: held.get(name) or "" for name in COLUMNS} for held in read_csv(path)])
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        if fresh:
            writer.writeheader()
        writer.writerow(entry)


def attest(config: Config, component: str, impl: str, reason: str, through: str = "", author: str = "",
           say: Callable[[str], None] = print) -> Row:
    """Record an attestation for the arm's latest whole-run result, or raise ``AttestError``."""
    from esoi.optimization.leaderboard import results_log
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import code_fingerprint, staleness
    if not (reason or "").strip():
        raise AttestError("a reason is required: say what changed in the arm's code and why its result still measures the same thing")
    row = results_log.latest_results(config.results_path, whole=True).get(component, {}).get(impl)
    if row is None:
        raise AttestError(f"{component}/{impl} has no recorded whole-run result, so there is nothing to attest")
    base, end, inside = attestable_range(config, component, impl, row, through, staleness)
    entry = {"date": date.today().isoformat(), "component": component, "impl": impl, "from_sha": base, "through_sha": end,
             "author": (author or author_of(config)).strip(), "reason": " ".join(reason.split()),
             "files": ";".join(line.split(",")[0] for line in inside["counts"][:8]),
             "code_fingerprint": code_fingerprint.fingerprint(config, component, impl)}   # the code now is the code at the end of the range: a change outside it was refused
    path = path_of(config)
    append_entry(path, entry)
    say(f"Attested {component}/{impl} for {base}..{end}: {entry['files'] or 'its own code'}; commit {path.relative_to(config.root).as_posix()} "
        f"with the change. It goes stale again on any later change to the arm's own code.")
    return entry


def alternative_named(loaded: Any, solution_id: str, name: str) -> str:
    """The key of the solution's alternative that ``name`` says, by its key or its words, or raise ``AttestError`` naming what there is."""
    from esoi.structure.intent_registry.admit import alternative_key
    if solution_id not in {r.get("solution_id") for r in loaded.every_solution()}:
        known = ", ".join(r["solution_id"] for r in loaded.every_solution()[:12]) or "none yet"
        raise AttestError(f"{solution_id!r} is not a solution here; the solutions are: {known}")
    found = alternative_key(loaded, solution_id, name)
    if not found:
        held = [(r.get("implementation_id") or "").split(":", 1)[-1] for r in loaded.implementations if r.get("solution_id") == solution_id]
        raise AttestError(f"{name!r} is not an alternative of {solution_id} yet (there: {', '.join(held) or 'none'}); add it with "
                          f"`esoi new implementation {solution_id} {quoted(name)} --apply`")
    return found


def still_used(loaded: Any, solution_id: str, impl: str, said: str, day: str) -> None:
    """Raise for a way that was retired: no new result is noted for it, and what was said of it is kept as words."""
    if impl in retired_ways(loaded.implementations, solution_id):
        raise NotAResult(f"nothing noted: {impl} of {solution_id} was retired. To take it up again, empty its `archived`: `esoi specs set {solution_id}:{impl} archived \"\"`", said, impl, day, True)


@dataclass(frozen=True)
class NoteWords:
    """What a person says about a noted result beside the result itself: the day, which way is better, whether ``26/30`` are separate answers, the line that was
    crossed and whether it rules the way out only where it happened, what else happened while the way was used (which the person doesn't put down to it), the condition it was tried under and which of the solution's metrics it belongs to."""
    on: str = ""
    direction: str = ""
    each: bool = False
    crossed: str = ""
    where: str = ""
    metric: str = ""
    happened: str = ""
    only_there: bool = False
    agreed_by: str = ""
    nothing_crossed: bool = False
    instead: bool = False      # it takes the place of the last note of the same way


def metric_named(loaded: Any, solution_id: str, name: str) -> Row:
    """The solution's metric that ``name`` says (its id, name or words), the deciding one when it is blank, or an empty row when the solution has none."""
    from esoi.optimization.leaderboard import noted_by_hand, noted_standing
    held = noted_standing.metrics_of(loaded, solution_id)
    if not name:
        return held[0] if held else {}
    said = noted_by_hand.plain(name)
    found = next((m for m in held if said in (m.get("metric_id", ""), noted_by_hand.plain(m.get("name", "")), noted_by_hand.plain(noted_by_hand.words_of(m)))), None)
    if found is None:
        raise AttestError(f"{name!r} is not a metric of {solution_id}; its metrics are: {', '.join(m['metric_id'] for m in held) or 'none yet'}")
    return found


def said_again(solution_id: str, impl: str, result: str, words: str, author: str, note: NoteWords, **changes: Any) -> str:
    """The command that notes the same with ``changes``, as it can be copied."""
    note = replace(note, **{k: v for k, v in changes.items() if k != "result"})
    texts = (("--reason", words), ("--by", author), ("--on", note.on), ("--where", note.where), ("--metric", note.metric), ("--crossed", note.crossed), ("--happened", note.happened), ("--agreed-by", note.agreed_by))
    flags = (("--lower-is-better", note.direction == "lower"), ("--higher-is-better", note.direction == "higher"), ("--each-separate", note.each), ("--only-there", note.only_there), ("--nothing-crossed", note.nothing_crossed), ("--instead", note.instead))
    result = changes.get("result", result)
    return f"esoi attest {solution_id} {impl} --result {word(result)}" + "".join(f" {flag} {quoted(' '.join(text.split()))}" for flag, text in texts if text.strip()) + "".join(f" {flag}" for flag, on in flags if on)


def check_harm(solution_id: str, impl: str, result: str, words: str, author: str, note: NoteWords) -> None:
    """Refuse words after --crossed or --happened that are only a yes, a no or "nothing" and name nothing. Which of the two it is, is asked."""
    from esoi.optimization.leaderboard import closed_answers
    if note.nothing_crossed and (note.crossed.strip() or note.happened.strip()):
        raise AttestError("--nothing-crossed says that nothing happened that must not, so it doesn't go with --crossed or --happened")
    again = lambda **changes: said_again(solution_id, impl, result, words, author, note, **changes)  # noqa: E731
    for flag, said in (("crossed", note.crossed), ("happened", note.happened)):
        if not said.strip() or not closed_answers.says_only_that(said):
            continue
        raise AttestError(f"nothing noted yet: did something happen that must not? “{said.strip()}” doesn't say it for sure.\n1 No, nothing happened:\n  {again(crossed='', happened='', nothing_crossed=True)}\n"
                          f"2 Yes, this happened:\n  {again(**{flag: 'WHAT HAPPENED'})}")


class NotAResult(AttestError):
    """Words that aren't a result, or a number of which nobody said whether more is better: ``words`` are kept, and what they can mean is asked."""

    def __init__(self, text: str, words: str, impl: str = "", day: str = "", other_kind: bool = False) -> None:
        super().__init__(text)
        self.words, self.impl, self.day, self.other_kind = words, impl, day, other_kind      # a number of another kind than the earlier ones is kept, and it is said what can be done


def check_kind(solution_id: str, impl: str, result: Any, said: str, held: List[Any], command: str, undirected: bool) -> None:
    """Refuse a result of another kind than the metric's others, since a share and a plain number can't be averaged or compared. The earlier one may be what was written wrongly, so how to replace it is said, and with which
    direction where nobody has said one (``undirected``)."""
    from esoi.optimization.leaderboard import asked_before_a_number, noted_by_hand
    others = [t for t in held if t.result.kind and result.kind and t.result.kind != result.kind]
    if not others:
        return
    kinds, other = {noted_by_hand.SHARE: "a share (pass, fail, 80% or 8/10)", noted_by_hand.NUMBER: "a plain number"}, others[-1]
    wanted = {noted_by_hand.SHARE: "SHARE", noted_by_hand.NUMBER: "NUMBER"}[result.kind]
    mine = other.impl == impl and len(others) == 1
    replaced = command if mine else asked_before_a_number.note_again(solution_id, replace(other, said=wanted), "--instead")
    ways = f"\n1 More is better:\n  {replaced} --higher-is-better\n2 Less is better:\n  {replaced} --lower-is-better" if undirected else f"\n  {replaced}"
    raise AttestError(f"nothing noted: {said} is {kinds[result.kind]}, but {other.impl} was noted with {other.said}, {kinds[other.result.kind]}, for the same metric, and the two can't be "
                      "compared. Say this one the same way, or give it a metric of its own. If the earlier one was written wrongly, replace it:" + ways)


def total_changed(held: List[Any], impl: str, now: Any) -> str:
    """What to ask when a result is out of another total than the last one of the same alternative: whoever left is not in the new share. Blank when the total is the same."""
    before = next((t for t in reversed(held) if t.result.of and t.impl == impl), None)
    if before is None or not now.of or now.of == before.result.of:
        return ""
    from esoi.optimization.leaderboard.noted_by_hand import figure
    was, is_now = figure(before.result.of), figure(now.of)
    if now.of > before.result.of:
        return f"the total changed from {was} to {is_now}. Did anyone join? Then the two shares are not of the same people."
    return f"the total changed from {was} to {is_now}. Did anyone leave, or was anyone not counted? If so the share looks better than it is: note it out of the {was} you had, {figure(now.count)}/{was}."


def names_in(text: str) -> List[str]:
    return [name.strip() for name in (text or "").replace(";", ",").split(",") if name.strip()]


def check_lift(config: Config, solution_id: str, raised: Row, author: str, agreed_by: str) -> None:
    """Refuse to take back a crossed line for anyone but whoever raised it or all the owners together. Names are compared, not verified."""
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.structure.intent_registry.record_the_latest_interaction.interactions import owners_for
    owners, who = owners_for(config, solution_id)[1], (raised.get("by") or "").strip()
    if noted_by_hand.may_lift(who, author, names_in(agreed_by), owners):
        return
    line = (raised.get("crossed") or "").removesuffix(noted_by_hand.ONLY_THERE)
    together = f"all the owners together: --by {owners[0]}" + (f" --agreed-by {','.join(owners[1:])}" if owners[1:] else "") if owners else ""
    raise AttestError(f"nothing changed: {who or 'someone who gave no name'} said on {raised.get('date')} that {raised.get('impl')} crossed a line (“{line}”). Only "
                      + (f"{who} can take that back (--by {who})" + (f", or {together}" if together else ". No owner is recorded who could decide it otherwise") if who else f"{together} can take that back"))


def same_note(one: Any, other: Any) -> bool:
    return (one.impl, one.date, one.said, one.reason, one.condition) == (other.impl, other.date, other.said, other.reason, other.condition)


def undo_last(config: Config, solution_id: str, name: str = "", say: Callable[[str], None] = print, author: str = "", agreed_by: str = "", this: Any = None) -> Row:
    """Take back the last result noted for a solution (of one alternative, when it is named), or ``this`` one, and return its row: its line leaves the results log, the note it had replaced comes back, and every other line stays as it is."""
    import io
    from esoi.optimization.leaderboard import noted_by_hand, noted_standing
    from esoi.optimization.measurement_harness.record_result import append_row
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.record_the_latest_interaction.interactions import owners_for
    loaded = registry.load(config)
    impl = alternative_named(loaded, solution_id, name) if name else ""
    component, path = noted_by_hand.component_of(solution_id), config.results_path
    text = path.read_bytes().decode("utf-8") if path.is_file() else ""
    lines, reader, header, last, start = text.splitlines(keepends=True), csv.reader(io.StringIO(text, newline="")), [], None, 0
    for cells in reader:
        row = dict(zip(header, cells))
        header = header or [c.lstrip("\ufeff") for c in cells]
        if row.get("component") == component and noted_by_hand.is_noted(row) and impl in ("", row.get("impl")) and (this is None or (one := noted_by_hand.try_of(row)) and same_note(one, this)):
            last = (start, reader.line_num, row)
        start = reader.line_num
    if last is None:
        raise AttestError(f"no result is noted by hand for {impl or solution_id}, so there is nothing to take back")
    first, end, row = last
    whose, together = (row.get("by") or "").strip(), ""
    if row.get("crossed"):
        check_lift(config, solution_id, row, author, agreed_by)
    elif whose and not noted_by_hand.may_lift(whose, author, names_in(agreed_by), owners_for(config, solution_id)[1]):
        others = ", ".join(owners_for(config, solution_id)[1])
        raise AttestError(f"nothing changed: {whose} noted this ({row.get('impl')}: {row.get('said') or row.get('passed')} on {row.get('date')}). Only {whose} can take it back (--by {shlex.quote(whose)})"
                          + (f", or all the owners together: {others} (--by NAME --agreed-by \"THE OTHERS\")" if others else ""))
    if whose and whose.casefold() != author.strip().casefold():
        together = ", ".join([author.strip(), *names_in(agreed_by)])
    kept = any(noted_by_hand.key_of_row(row) == noted_by_hand.key_of_row(r) for r in noted_by_hand.committed_notes(config))
    path.write_bytes("".join(lines[:first] + lines[end:]).encode("utf-8"))
    if this is not None:
        return row
    back = json.loads(row.get("replaced") or "{}")
    if back:
        append_row(path, back, False, noted_by_hand.COLUMNS)
    if together:      # somebody else's note is not erased without a trace of it
        from esoi.structure.intent_registry.lifecycle import lifecycle
        lifecycle.record(config, solution_id, f"{together} took back what {whose} had noted: {row.get('impl')}: {row.get('said') or row.get('passed')} on {row.get('date')}", author.strip() or "person")
    say(f"Taken back: {row.get('impl')}: {row.get('said') or row.get('passed')} on {row.get('date')}" + (f", {row['details']}" if row.get("details") else "")
        + (". Git still holds it, because it was committed" if kept else "") + (f". Back in its place: {back.get('said') or back.get('passed')} on {back.get('date')}" + (f", {back['details']}" if back.get("details") else "") if back else ""))
    for line in noted_standing.report(config, solution_id, loaded) or ["No result is noted by hand now"]:
        say(line)
    return row


BLANKS = ("NUMBER", "SHARE", "RESULT")      # what stands in an offered command until somebody fills it in


def note_result(config: Config, solution_id: str, name: str, result: str, words: str = "", author: str = "", note: NoteWords = NoteWords(),
                say: Callable[[str], None] = print, waited: bool = False) -> Row:
    """Note how one try of an alternative went, then say how the alternatives stand; ``AttestError`` when something can't be read. ``waited``: it was said before, also of a way that was retired since."""
    from esoi.optimization.keep_metric_record.understood import TAKE_BACK
    from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_for_a_person, noted_standing
    from esoi.optimization.measurement_harness.record_result import RESULT_COLUMNS, append_row
    from esoi.structure.intent_registry import registry
    loaded = registry.load(config)
    impl = alternative_named(loaded, solution_id, name)
    if not waited:
        still_used(loaded, solution_id, impl, "; ".join(filter(None, (result.strip(), " ".join(words.split())))), note.on or date.today().isoformat())
    check_harm(solution_id, impl, result.strip(), words, author, note)
    if result.strip() in BLANKS:
        raise AttestError(f"nothing noted: put the result in place of {result.strip()}")
    words = "" if words.strip() == "WHAT HAPPENED" else words
    metric = metric_named(loaded, solution_id, note.metric)
    try:
        day = date.fromisoformat(note.on or left_open.day_of(config, solution_id, impl, words) or date.today().isoformat())
    except ValueError:
        raise AttestError(f"--on is the day it happened, as YYYY-MM-DD, not {note.on!r}") from None
    if day > date.today():
        raise AttestError(f"nothing noted: {day} is still to come, and --on is the day it happened. To look on it: `esoi answer {solution_id} --look {day} --apply`")
    earlier = [t for t in noted_by_hand.tries(config, solution_id) if t.metric_id in ("", metric.get("metric_id", ""))]
    marks = {mark for t in earlier if (mark := noted_by_hand.decimal_mark(t.said))}      # how the numbers of this metric were written so far
    try:
        read = noted_by_hand.read_result(result, marks.pop() if len(marks) == 1 else "")
    except ValueError as exc:
        raise NotAResult(str(exc), "; ".join(filter(None, (result.strip(), " ".join(words.split())))), impl, day.isoformat()) from None
    if note.each and not (read.of and read.count == int(read.count) and read.of == int(read.of)):
        raise AttestError(f"--each-separate goes with whole counts such as 26/30, which says how many of how many; not {result!r}")
    if result.strip().endswith("%") and not 0 <= read.value <= 1:
        raise AttestError(f"nothing noted: {result.strip()} is no share, which goes from 0% to 100%. If it is growth or a ratio, note it as a plain number, such as {result.strip().rstrip('%')}, and say the unit in the metric's words")
    before = noted_standing.standing_of(config, solution_id, metric, earlier, loaded, noted_by_hand.visions_of(config))
    held, floor = [t for found in before.held.values() for t in found], any(s.min_pass_rate is not None for s in before.stages)
    in_full = noted_by_hand.words_of(metric)      # with which way is better, where it is written there
    replaced = None
    if note.instead:
        mine = [t for t in noted_by_hand.tries(config, solution_id) if t.impl == impl]
        replaced = next((t for t in reversed(mine) if note.on in ("", t.date)), None)
        if replaced is None:
            raise AttestError(f"nothing noted: --instead replaces the last note of {impl}{f' on {note.on}' if note.on else ''}, and there is none" + (f". Its notes are of {', '.join(dict.fromkeys(t.date for t in mine))}. Without --instead this is noted as one more" if mine else ""))
        day = date.fromisoformat(replaced.date)
        if replaced.crossed and not (note.crossed or note.happened):
            raise AttestError(f"nothing noted: the last note of {impl} says that a line was crossed (“{replaced.crossed}”), and --instead would lose that. Say it again with --crossed, or with --happened if {impl} didn't cause it")
        held = [t for t in held if not same_note(t, replaced)]
    as_noted = noted_by_hand.Try(impl, day.isoformat(), read, result.strip(), direction=note.direction)
    now = noted_standing.settled(in_full, held + [as_noted], floor)
    read = now[-1].result   # a bare 0 or 1 is a number, unless the metric is plainly pass or fail
    if not note.instead:
        try:
            check_kind(solution_id, impl, read, result.strip(), held, said_again(solution_id, impl, result.strip(), words, author, note, instead=True), not note.direction and not noted_standing.direction_of(in_full, [now[-1]], floor)[0])
        except AttestError as other:      # what they said of it is kept, beside what was noted before
            raise NotAResult(str(other), "; ".join(filter(None, (result.strip(), " ".join(words.split())))), impl, day.isoformat(), is_counted(result)) from None
    either_way = not before.words and result.strip() in ("0", "1") and not held   # with no metric yet, nothing says what a bare 0 or 1 is
    if not note.direction and not note.crossed and (either_way or not noted_standing.direction_of(in_full, now, floor)[0]):      # what hurt somebody doesn't wait for that question
        raise NotAResult("which way is better isn't known yet", "; ".join(filter(None, (result.strip(), " ".join(words.split())))), impl, day.isoformat())
    if note.only_there and not (note.crossed.strip() and note.where.strip()):
        raise AttestError("--only-there goes with --crossed and --where: it says that the crossed line rules the way out at that place and not everywhere")
    said = " ".join(words.split()) + (f" ({author.strip()})" if author.strip() else "")
    row = {**dict.fromkeys(RESULT_COLUMNS, ""), "date": day.isoformat(), "component": noted_by_hand.component_of(solution_id), "impl": impl, "cases": "1",
           "passed": f"{read.value:.12g}", "git_sha": noted_by_hand.MARK, "cases_sha": noted_by_hand.MARK, "model": "none", "details": said.strip(),
           "sample": {"lower": noted_by_hand.LOWER, "higher": noted_by_hand.HIGHER}.get(note.direction, noted_by_hand.MARK),
           "metric_id": metric.get("metric_id", ""), **before.today, "said": result.strip(), "each_separate": "yes" if note.each else "",
           "crossed": " ".join(note.crossed.split()) + (noted_by_hand.ONLY_THERE if note.only_there else ""), "condition": " ".join(note.where.split()), "happened": " ".join(note.happened.split())}
    row["by"], row["kept"] = author.strip(), "yes" if note.nothing_crossed else ""
    if raised := noted_by_hand.lifted(json.loads(noted_by_hand.joined(config, solution_id).get(impl, {}).get("tries") or "[]"), row):
        check_lift(config, solution_id, raised, author, note.agreed_by)
        row["agreed_by"] = ", ".join([author.strip(), *names_in(note.agreed_by)]) if names_in(note.agreed_by) else ""
    first, person = not noted_by_hand.any_noted(config), screen.styled()
    if first and not person:
        say(f"Before your first note: it is stored as plain text in {config.results} and copied into the generated pages, and git keeps it if you commit it")
    if replaced:
        row["replaced"] = json.dumps(undo_last(config, solution_id, impl, lambda text: None, author, note.agreed_by, replaced), ensure_ascii=False)
    append_row(config.results_path, row, False, noted_by_hand.COLUMNS)
    if note.direction and not note.metric and not noted_standing.direction_of(in_full, held, floor)[0]:
        note_those_that_waited(config, solution_id, note.direction)
    never = noted_by_hand.answers(config, solution_id).get("never", "")
    asks_harm = not (note.crossed or note.happened or note.nothing_crossed)
    if person:
        title = noted_for_a_person.titles(loaded, solution_id)
        say(f"Noted {title.get(impl, impl)}: {result.strip().replace('/', ' of ')}" + (f", {said.strip()}" if said.strip() else ""))
        for line in ([noted_for_a_person.with_names(changed, title)] if (changed := total_changed(held, impl, read)) else []) + (
                [f"Did something happen that must not{f' ({never})' if never else ''}? Then say the same again with --crossed \"WHAT\" at the end"] if asks_harm else []) + (
                ["If it only happened meanwhile and this way didn't cause it, say the same again with --happened in place of --crossed"] if note.crossed else []) + (
                [f"Stopped {'only at' if note.only_there else 'everywhere, and not only at'} {' '.join(note.where.split())}. To change that, say the same again {'without' if note.only_there else 'with'} --only-there"] if note.crossed and note.where else []) + (
                ["Your notes are plain text in this folder, so leave out what others shouldn't read"] if first else []) + [TAKE_BACK, f"  esoi attest {solution_id} --undo{f' --by {shlex.quote(author)}' if author else ''}"]:
            say(line)
        for line in noted_for_a_person.after_a_note(noted_standing.comparison(config, solution_id, loaded), title):
            say(line)
        return row
    say(f"Noted {impl}: {result.strip()} on {day.isoformat()}" + (f", {said.strip()}" if said.strip() else "") + f". To take it back: `esoi attest {solution_id} --undo{f' --by {shlex.quote(author)}' if author else ''}`")
    if changed := total_changed(held, impl, read):
        say(changed)
    if asks_harm:
        say(f"Did anything happen that must not{f' ({never})' if never else ''}? Repeat the command with --crossed \"WHAT\" if this way caused it, --happened \"WHAT\" if you don't know, or --nothing-crossed if nothing did.")
    if note.crossed and not author.strip():
        say("Nobody is named as having raised this. Add --by NAME, and only that person, or all the owners together, can take it back")
    if note.crossed and note.where:
        place = " ".join(note.where.split())
        say(f"This happened at {place}, and {impl} is ruled out {'only there' if note.only_there else 'everywhere for now'}. Is that right? To rule it out {'everywhere, repeat the command without' if note.only_there else f'only at {place}, repeat the command with'} --only-there")
    if note.crossed:
        say(f"{impl} is stopped{f' at {note.where.strip()}' if note.only_there else ''} for that until somebody decides. If {impl} didn't cause it and it only happened meanwhile, repeat the command with --happened in place of --crossed")
        for line in noted_by_hand.changed_way(solution_id, noted_for_a_person.titles(loaded, solution_id).get(impl, impl)):
            say("  " * line.startswith("esoi ") + line)
    for line in noted_standing.report(config, solution_id, loaded):
        say(line)
    if len(noted_by_hand.joined(config, solution_id)) > 1:
        say(f"Choose: `esoi select --promote {solution_id}` shows them side by side; a person decides")
    return row


def note_those_that_waited(config: Config, solution_id: str, direction: str) -> None:
    """The numbers that were kept while nobody had said which way is better are results from now on, each with its own day, so that it is asked once and not for each of them."""
    from esoi.optimization.leaderboard import closed_answers, left_open
    for one in left_open.without_result(config, solution_id):
        words, more = left_open.apart_from_beside(closed_answers.words_of(one.words))
        number, beside = left_open.number_and_more(words)
        if one.way != left_open.ONE_OF_THEM and not more and left_open.is_a_number(number):
            with contextlib.suppress(AttestError):      # a number of another kind stays what they said
                note_result(config, solution_id, one.way, number, beside, "", NoteWords(on=one.day, direction=direction), lambda text: None, waited=True)


def is_counted(result: str) -> bool:
    """Whether a result is written as a number of any kind, also as one that can be two."""
    from esoi.optimization.leaderboard import noted_by_hand
    try:
        return bool(noted_by_hand.read_result(result)) and not noted_by_hand.says_how_it_went(result)
    except noted_by_hand.Unclear:
        return True
    except ValueError:
        return False


def keep_what_was_said(config: Config, solution_id: str, said: NotAResult, note: NoteWords, author: str, say: Callable[[str], None]) -> int:
    """Keep words that aren't a result as what happened, and ask which result they are. What stood beside them in the command is kept with them."""
    from esoi.optimization.keep_metric_record import understood
    from esoi.optimization.leaderboard import closed_answers, left_open
    words = left_open.with_beside(said.words, {"crossed a line": note.crossed, "happened": note.happened, "where": note.where, "said by": author, "of the metric": note.metric, "separate answers": "yes" if note.each else ""})
    if left_open.is_a_number(said.words) and left_open.direction_open(config, solution_id):      # nobody knows whether more of it is better, and that was asked
        words = closed_answers.with_meaning("don't know", words)
    return understood.keep_how_it_went(config, solution_id, f"{left_open.lead(said.impl, said.day)}: {words}", say)


def confirm_words(config: Config, solution_id: str, name: str, reason: str, author: str = "", say: Callable[[str], None] = print) -> bool:
    """Confirm that an alternative's results noted under the metric's older words still count under those of today. False when ``solution_id`` has no hand-noted results, so that
    the attestation is one of code; ``AttestError`` when there is nothing to confirm or no reason."""
    from esoi.optimization.leaderboard import noted_by_hand, noted_standing
    from esoi.structure.intent_registry import registry
    if not noted_by_hand.joined(config, solution_id):
        return False
    loaded = registry.load(config)
    impl = alternative_named(loaded, solution_id, name)
    if not reason.strip():
        raise AttestError("say how it went with --result, or, to count results noted under the metric's older words, why they still count with --reason")
    component, wrote = noted_by_hand.component_of(solution_id), 0
    for one in noted_standing.comparison(config, solution_id, loaded).standings:
        for what, old in dict.fromkeys(pair for t in one.aside if t.impl == impl for pair in noted_by_hand.changed_since(config, component, t, one.today).items()):
            append_entry(path_of(config), {"date": date.today().isoformat(), "component": component, "impl": impl, "from_sha": covered_base(config, component, impl, noted_by_hand.digest(old, what)),
                                           "through_sha": noted_by_hand.digest(one.today[what], what), "author": (author or author_of(config)).strip(), "reason": " ".join(reason.split()), "files": ""})
            wrote += 1
            say(f"Confirmed: the results of {impl} noted when {noted_by_hand.was_said(what, old)} count under “{one.today[what]}”")
    if not wrote:
        raise AttestError(f"every result of {impl} already counts under the metric, its formula, the vision and the purpose of today; to note another, add --result")
    for line in noted_standing.report(config, solution_id, loaded):
        say(line)
    return True


def run_cli(config: Config, component: str, impl: str, reason: str, through: str = "", author: str = "", result: str = "", note: NoteWords = NoteWords(),
            say: Callable[[str], None] = print, undo: bool = False) -> int:
    """``esoi attest COMPONENT IMPL --reason TEXT [--through SHA] [--author NAME]``, or with ``--result`` how one try of an alternative went, or with ``--undo`` the last such note taken back: 0 when
    recorded, 2 when refused."""
    try:
        if undo:
            if result or reason or note != NoteWords(agreed_by=note.agreed_by):
                raise AttestError("--undo takes back the last result noted for a solution; it goes with the solution, and at most one of its alternatives, and nothing else")
            undo_last(config, component, impl, say, author, note.agreed_by)
            return 0
        if not impl:
            raise AttestError("say which alternative it is about: `esoi attest SOLUTION ALTERNATIVE --result RESULT`")
        if result:
            try:
                note_result(config, component, impl, result, reason, author, note, say)
            except NotAResult as said:
                kept = keep_what_was_said(config, component, said, note, author, (lambda text: None) if said.other_kind else say)
                if said.other_kind:
                    raise AttestError(str(said).replace("nothing noted:", "what was said is kept, and no result is noted:", 1)) from None
                return kept
            return 0
        if note != NoteWords():
            raise AttestError("--on, --crossed, --only-there, --happened, --nothing-crossed, --instead, --each-separate, --where, --metric and which way is better go with --result, which says how it went")
        if not confirm_words(config, component, impl, reason, author, say):
            attest(config, component, impl, reason, through, author, say)
    except AttestError as exc:
        say(failure(f"{exc}"))
        return 2
    return 0
