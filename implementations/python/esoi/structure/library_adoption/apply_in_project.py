"""``esoi apply``: apply solutions to an intent of a project, from its files (``apply_to_intent`` does the work on plain data).

* ``esoi apply SOLUTION --to INTENT`` shows what the solution is for, its application question and its parameters; ``--answer``, ``--set`` and ``--certainty`` answer it.
* ``esoi apply --to INTENT "LINE" "LINE"`` takes drafted one-liners and finds, for each, the solutions that may already do it, in one call. ``--drafts FILE`` takes the whole set back.
* ``--keep`` and ``--cut`` say which of the drafts the intent's owner wants.

Nothing is written without ``--apply``, and no model is called: whoever runs the command judges what fits and turns words into values. ``next_act`` and ``carry_out_act`` are what ``esoi next`` asks
and offers for the solutions an intent applies: the list first, then the parameters of one solution at a time."""
from __future__ import annotations

import json
import shlex
import sys
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.structure.intent_registry import intents, operators, rowedit
from esoi.structure.intent_registry.tables import id_of, read_csv
from esoi.structure.library_adoption import applied as rows
from esoi.structure.library_adoption import stated_values
from esoi.structure.library_adoption import apply_to_intent as applying
from esoi.structure.library_adoption.applied import Origin, chained, parse_origin
from esoi.structure.library_adoption.applied_repo import RepoLookup, containing_parameters, scope_of
from esoi.structure.library_adoption.apply_to_intent import ANSWER, DRAFT, KEEP, PERSON, Application, DraftedSet
from esoi.structure.library_adoption.resolve import Libraries

HOW_SURE = "HOW_SURE"
LEVELS = "HOW_SURE is one of Open, Guessing, \"Between a few\", Leaning, Decided"
YOURS = "YOUR ANSWER"


class NotThere(ValueError):
    """What was named isn't in the project; the message says what is."""


class Project:
    """The solutions a project can apply, and the rows it keeps."""

    def __init__(self, config: Any, loaded: Any = None) -> None:
        from esoi.structure.intent_registry import registry
        self.config = config
        self.loaded = loaded if loaded is not None else registry.load(config)
        self.intents = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
        self.libraries = Libraries(config)
        self.lookup = chained(RepoLookup(self.libraries, self.loaded), self.by_id)

    def by_id(self, origin: Origin, version: str = "") -> Optional[Mapping[str, Any]]:
        """A solution of the project by its id alone, whichever intent it is in."""
        return next((r for r in self.loaded.every_solution() if r.get("solution_id") == origin.solution_id), None) if origin.kind == "intent" and not origin.owner else None

    def intent(self, intent_id: str) -> Any:
        if intent_id not in self.intents:
            raise NotThere(f"{intent_id!r} is not an intent here; there {'are' if self.intents else 'is'} {', '.join(sorted(self.intents)) or 'none yet: `esoi intent add NAME --vision TEXT --apply` adds one'}")
        return self.intents[intent_id]

    def origin(self, named: str) -> str:
        """The origin of a solution however it is named: ``@library/id``, ``@esoi/id``, ``@intent:intent/id``, or an id of this project, else of ESOI itself."""
        named = named.strip()
        if named.startswith("@"):
            if parse_origin(named) is None:
                raise NotThere(f"{named!r} is not written @library/solution_id, @esoi/solution_id or @intent:intent_id/solution_id")
            return named
        row = self.by_id(Origin("intent", "", named))
        if row is not None:
            return (row.get("adopts") or "").strip() or f"@intent:{row.get('intent_id', '')}/{named}"
        if named in rows.package_solutions():
            return f"@{rows.PACKAGE}/{named}"
        raise NotThere(f"there is no solution {named!r} here or in ESOI; `esoi find \"WHAT YOU NEED\"` looks for one, and one of a library is written @library/{named}")

    def context(self, intent_id: str) -> Dict[str, Any]:
        """What checking a row of the intent needs."""
        return {"scope": scope_of(self.loaded, intent_id), "containing_parameters": containing_parameters(self.loaded, self.intents, intent_id), "applier_owns_origin": True, "check_version": False}

    def rows_of(self, intent_id: str) -> List[Dict[str, str]]:
        return [r for r in self.loaded.applied if r.get("intent_id") == intent_id and (r.get("kind") or "solution") == "solution"]

    def applications(self, intent_id: str) -> List[Application]:
        return [applying.resolved(r, self.lookup, **self.context(intent_id), **self.known(r)) for r in self.rows_of(intent_id)]

    def known(self, row: Mapping[str, Any]) -> Dict[str, Any]:
        """What the project states elsewhere of an application, and its operator types."""
        return {"known": stated_values.of_row(Path(self.config.root), self.loaded, row), "types": self.config.operator_types}

    def taken(self) -> set:
        return {r.get("solution_id", "") for r in self.loaded.every_solution()} | {r.get("applied_id", "") for r in self.loaded.applied}

    def pool(self) -> Dict[str, Mapping[str, Any]]:
        """``{origin: solution}`` of all that can be applied here: the project's own, those of the libraries it adopts from, then ESOI's. A retired one is not offered."""
        from esoi.understanding.solution_consideration.knowledge import archived_ids
        retired = archived_ids(self.config)
        own = {f"@intent:{r.get('intent_id', '')}/{r['solution_id']}": r for r in self.loaded.every_solution() if not (r.get("adopts") or "").strip() and r.get("intent_id") and r["solution_id"] not in retired}
        for library in self.libraries.every():
            own.update({f"@{library.name}/{r['solution_id']}": r for r in (library.registry.every_solution() if library.registry is not None else []) if not (r.get("adopts") or "").strip()})
        return {**own, **{f"@{rows.PACKAGE}/{i}": r for i, r in rows.package_solutions().items() if i not in retired and not any(o.endswith(f"/{i}") for o in own)}}

    def folder(self, intent_id: str) -> Path:
        return Path(self.intent(intent_id).folder)

    def keep(self, one: Application) -> None:
        """Write the row: a new one is added, one that is there changes in place."""
        folder, cells = self.folder(str(one.row["intent_id"])), {c: "" if one.row.get(c) is None else str(one.row.get(c)) for c in rows.COLUMNS}
        there = [r.get(rows.KEY) for r in read_csv(folder / rows.FILE)] if (folder / rows.FILE).is_file() else []
        if one.row[rows.KEY] in there:
            rowedit.edit_row(folder, rows.FILE, rows.KEY, str(one.row[rows.KEY]), cells)
        else:
            rowedit.add_row(folder, rows.FILE, list(rows.COLUMNS), cells)

    def write_set(self, intent_id: str, drafted: DraftedSet) -> None:
        from esoi.structure.intent_registry import specs_edit
        from esoi.structure.intent_registry.tables import read_header, write_csv
        folder = self.folder(intent_id)
        for new in drafted.new_solutions:
            path = folder / "solutions.csv"
            held = read_header(path) if path.is_file() else []
            header = held + [c for c in [*specs_edit.header_for("solution"), *(k for k, v in new.items() if v)] if c not in held]
            if held and header != held:
                write_csv(path, header, read_csv(path))
            rowedit.add_row(folder, "solutions.csv", list(dict.fromkeys(header)), new)
        for one in drafted.applications:
            self.keep(one)


# ---- what is said -----------------------------------------------------------------------------------------------------------------------------------------------------------------------

def answer_command(one: Application, intent_id: str) -> str:
    """The command with which its owner answers what is open, or confirms what is drafted."""
    said = f"esoi apply {one.row.get('applied_id')} --to {intent_id}"
    if one.question and one.free_text and not one.answer:      # its parameters can't be named one by one
        said += f' --answer "{YOURS}"'
    said += "".join(f' --set {c.name}="{YOURS}"' for c in one.open)
    return f"{said} --by ai --apply" if one.for_ai else f"{said} --certainty {HOW_SURE} --by person --apply"


def choice_lines(one: Application) -> List[str]:
    out = []
    for c in one.choices:
        now = f"{c.shown()}" + (f" (stated in {c.where})" if c.where else " (a draft)" if c.draft else "") if c.held else "not answered yet" if c.required else c.default or "left out unless you say otherwise"
        choices = f". One of: {', '.join(c.options)}" if c.options else ""
        out.append(f"- {c.name}{': ' + c.description if c.description else ''}{choices}. Now: {now}")
    return out


def shown(one: Application, intent_id: str, types: Sequence[str] = ()) -> List[str]:
    """An application as a person reads it: their words first, then what it is for, its question with every parameter, and what is given at each use."""
    out = [f"{one.label}, for {intent_id}"]
    if one.answer and not one.label.startswith(one.answer):
        out.append(f"The whole answer: {one.answer}")
    if one.said("purpose"):
        out.append(f"What it is for: {one.said('purpose')}")
    if one.question:
        out += [f"Asked once, of whoever decides what {intent_id} needs: {one.question}"]
    if one.choices:
        out += ["The answer chooses (give a value with --set NAME=VALUE, say it in words with --answer, or both):" if one.question else "It asks no question. Its parameters (--set NAME=VALUE):",
                *choice_lines(one)]
    elif one.free_text.strip():
        out.append(f"Its parameters: {' '.join(one.free_text.split())}")
    else:
        out.append("It has no parameters, so there is nothing to choose.")
    if one.inputs:
        who = operators.in_words(one.said("operator"), types) or "whoever carries it out"
        out.append(f"Given at each use, by {who}, not now: " + "; ".join(f"{i.name}{' (' + i.description + ')' if i.description else ''}" for i in one.inputs))
    return out


def template_of(found: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """The set as it is filled in: each line with its candidates, and an empty place for the choice."""
    return [{"answer": f["answer"], "solution": "", "values": {}, "candidates": f["candidates"]} for f in found]


HOW_TO_DRAFT = (      # how the solution Brainstorm specifications is carried out for solutions
    "Draft the whole list at once, one line each, in the owner's own words. Ask them first only what would change the list itself.",
    "For each line, put in \"solution\" the candidate that already does it, and in \"values\" what the line says about its parameters. The same solution can serve several lines.",
    "Where none fits, describe the solution in \"new\" (name, purpose, application_question, parameters, inputs), so that someone else could use it too: what is true only here goes in \"values\" or is an "
    "input, never in its name. Where one nearly fits, name it there in \"specializes\".",
)


def others_here(project: Project, found: List[Dict[str, Any]]) -> List[str]:
    """The project's and its libraries' other solutions by name: shared words miss one that says the same differently, which whoever drafts sees."""
    named = {c["solution"] for f in found for c in f["candidates"]}
    rest = [f"  {origin}: {row.get('name', '')}" for origin, row in project.pool().items() if origin not in named and not origin.startswith(f"@{rows.PACKAGE}/")]
    return ["Also here, in case one says the same in other words:", *rest[:OTHERS], *([f"  and {len(rest) - OTHERS} more: `esoi find \"WHAT YOU NEED\"`"] if len(rest) > OTHERS else [])] if rest else []


OTHERS = 30


def line_report(found: List[Dict[str, Any]], intent_id: str, others: Sequence[str] = ()) -> List[str]:
    out: List[str] = []
    for f in found:
        out.append(f'"{f["answer"]}"')
        for c in f["candidates"]:
            named = c["parameters"] if isinstance(c["parameters"], str) else ", ".join(c["parameters"])
            out.append(f"  {c['solution']}: {c['name']}" + (f". Asks: {c['question']}" if c["question"] else "") + (f" Chooses: {named}" if named else ""))
        if not f["candidates"]:
            out.append("  nothing here shares its words")
    out += [*others, "", *HOW_TO_DRAFT, f"The list to fill in is what `esoi apply --to {intent_id} --json` prints with the same lines. Then: esoi apply --to {intent_id} --drafts FILE --apply"]
    return out


def marked(one: Application, drafted: DraftedSet) -> str:
    """How Brainstorm specifications marks a candidate: a solution that exists is applied, one drafted for the line is new."""
    origin = one.applied.origin
    return "new" if origin is not None and origin.solution_id in {n["solution_id"] for n in drafted.new_solutions} else "applied"


def set_report(drafted: DraftedSet, intent_id: str, done: bool) -> List[str]:
    out = [f"{'Wrote' if done else 'Would write'} {len(drafted.applications)} line(s) for {intent_id}" + (f" and {len(drafted.new_solutions)} new solution(s)" if drafted.new_solutions else "")]
    for one in drafted.applications:
        held = ", ".join(f"{c.name}: {c.shown()}" for c in one.choices if c.held)
        out.append(f"- {one.label} [{marked(one, drafted)}]" + (f". {held}" if held else "") + (f". Asked later: {', '.join(c.name for c in one.open)}" if one.open else ""))
    out += [f"New: {n['name']} ({n['solution_id']}): {n['purpose']}" for n in drafted.new_solutions]
    return out + [f"Note: {n}" for n in drafted.notes]


# ---- the command -----------------------------------------------------------------------------------------------------------------------------------------------------------------------

def values_of(given: Sequence[str]) -> Dict[str, Any]:
    """``NAME=VALUE`` pairs: a number, true, false, a list or an object is read as JSON, anything else is text."""
    out: Dict[str, Any] = {}
    for pair in given:
        name, sep, text = pair.partition("=")
        if not sep or not name.strip():
            raise NotThere(f"--set takes NAME=VALUE, not {pair!r}")
        try:
            out[name.strip()] = json.loads(text)
        except json.JSONDecodeError:
            out[name.strip()] = text.strip()
    return out


def row_named(project: Project, intent_id: str, named: str, answer: Optional[str], answering: bool) -> Tuple[Optional[Dict[str, str]], str]:
    """``(the row that is meant, or None for a new use, its origin)``. An applied id names its row. A solution names its only use here, except that another answer to one already answered is another use."""
    mine = project.rows_of(intent_id)
    exact = next((r for r in mine if r.get("applied_id") == named), None)
    if exact is not None and not (answer and exact.get("application_answer") and named == exact.get("origin", "").rpartition("/")[2]):
        return exact, exact["origin"]
    origin = project.origin(named)
    uses = [r for r in mine if r.get("origin") == origin]
    if answer:
        return next((r for r in uses if (r.get("application_answer") or "").strip() in ("", answer.strip())), None), origin
    if len(uses) > 1 and answering:
        raise NotThere(f"{named} is applied {len(uses)} times to {intent_id}; name the one you mean: {', '.join(r['applied_id'] for r in uses)}")
    return (uses[0] if len(uses) == 1 else None), origin


def use_of(project: Project, intent_id: str, named: str, answer: Optional[str] = None, values: Optional[Mapping[str, Any]] = None, **said: Any) -> Application:
    """The use of a solution in the intent that is meant (``row_named``), or a new one, with what was said about it."""
    held, origin = row_named(project, intent_id, named, answer, bool(values or said.get("certainty")))
    wanted = id_of(answer or "", 8) or origin.rpartition("/")[2]
    one = applying.apply_to_intent(origin, intent_id, project.lookup, held=held, applied_id="" if held else applying.free_id(wanted, project.taken()), answer=answer, values=values, **said,
                                   **project.context(intent_id), **project.known(held or {"intent_id": intent_id, "origin": origin}))
    if not one.applied.read_through:
        raise NotThere("; ".join(one.problems) or f"{origin} can't be read")
    return one


def as_data(one: Application) -> Dict[str, Any]:
    return {"row": one.row, "one_liner": one.line, "name": one.name, "purpose": one.said("purpose"), "question": one.question, "waits_for": one.waits_for, "problems": one.problems,
            "parameters": [{"name": c.name, "description": c.description, "required": c.required, "value": c.value, "draft": c.draft and c.held, "default": c.default, "options": c.options, "stated_in": c.where} for c in one.choices],
            "inputs": {i.name: i.description for i in one.inputs}}


def run_one(project: Project, args: Any) -> int:
    values = values_of(args.set)
    one = use_of(project, args.to, args.what[0], args.answer, values, by=DRAFT if args.by == "ai" else PERSON, certainty=args.certainty or None)
    there = any(r.get(rows.KEY) == one.row[rows.KEY] for r in project.rows_of(args.to))
    return finish_one(project, args, one, bool(values or args.answer or args.certainty), there)


def finish_one(project: Project, args: Any, one: Application, answering: bool, there: bool) -> int:
    """Show one application and write it when nothing is wrong with it."""
    if args.json:
        print(json.dumps(as_data(one), indent=1, ensure_ascii=False))
    else:
        print("\n".join(shown(one, args.to, project.config.operator_types)))
    if one.problems:
        print("\n".join(f"esoi: {p}" for p in one.problems), file=sys.stderr)
        return 2
    write = args.apply and (answering or not there)
    if write:
        project.keep(one)
    if args.json:
        return 0
    print("")
    if write:
        print(f"Written to {(project.folder(args.to) / rows.FILE).relative_to(project.config.root)} as {one.row['applied_id']}" + ("" if one.wanted else "" if one.for_ai else ", a draft until a person confirms it" if answering else ""))
    elif answering or not there:
        print("Nothing is written yet: add --apply" + ("" if answering else ", with the answer or before it"))
    left = [c.name for c in one.open]
    if one.answer and left:
        print(f"Still open: {', '.join(left)}. Whoever knows what the words mean says it with --set NAME=VALUE; ESOI reads none of the words")
    if args.by == "ai" and answering and not left:
        print("Nothing is open: go on with the work." + ("" if one.for_ai else " The intent's owner sees these values as a draft and can confirm or change them."))
    elif one.waits_for or left:
        print(f"{'To answer' if one.open else 'To confirm'}: {answer_command(one, args.to) if there or write else answer_command(one, args.to).replace(str(one.row['applied_id']), args.what[0], 1)}\n  {LEVELS}")
    return 0


def set_of(path: str) -> List[Mapping[str, Any]]:
    try:
        text = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
        found = json.loads(text)
    except (OSError, json.JSONDecodeError) as error:
        raise NotThere(f"{path} can't be read as a list of lines ({error})") from error
    found = found.get("lines") if isinstance(found, dict) else found
    if not isinstance(found, list) or not all(isinstance(i, dict) for i in found):
        raise NotThere(f"{path} is not a list of lines; `esoi apply --to INTENT \"LINE\" --json` prints one to fill in")
    return found


def run_set(project: Project, args: Any) -> int:
    """A set is a draft, whoever runs the command, unless a person says how sure they are of all of it."""
    listed = set_of(args.drafts)
    new = {str(i["new"].get("solution_id") or id_of(str(i["new"].get("name") or ""), 8)) for i in listed if i.get("new")}
    names = [str(i.get("solution") or "").strip() for i in listed]
    items = [{**i, "solution": named if not named or named in new else project.origin(named)} for i, named in zip(listed, names)]
    drafted = applying.apply_set(items, args.to, project.lookup, held=project.rows_of(args.to), taken=project.taken(), by=PERSON if args.by != "ai" and args.certainty else DRAFT, certainty=args.certainty or None,
                                 **project.context(args.to))
    if drafted.problems:
        print("\n".join(f"esoi: {p}" for p in drafted.problems), file=sys.stderr)
        return 2
    if args.apply:
        project.write_set(args.to, drafted)
    if args.json:
        print(json.dumps({"written": args.apply, "rows": [a.row for a in drafted.applications], "marked": {str(a.row["applied_id"]): marked(a, drafted) for a in drafted.applications}, "new_solutions": drafted.new_solutions, "notes": drafted.notes}, indent=1, ensure_ascii=False))
        return 0
    print("\n".join(set_report(drafted, args.to, args.apply)))
    print(f"Next, its owner says which to keep: esoi next {args.to}" if args.apply else "Nothing is written yet: add --apply")
    return 0


def run_choice(project: Project, args: Any) -> int:
    """``--keep`` and ``--cut``: what the owner of the intent wants of the drafted list."""
    if args.by == "ai":
        raise NotThere("what an intent keeps is for its owner to say: ask them, then add --by person and how sure they are")
    mine = {str(a.row["applied_id"]): a for a in project.applications(args.to)}
    waiting = [i for i, a in mine.items() if a.drafted]
    cut = [i for i in args.cut.split(",") if i.strip()]
    keep = [i for i in waiting if i not in cut] if args.keep.strip() == "all" else [i.strip() for i in args.keep.split(",") if i.strip()]
    unknown = [i for i in [*keep, *cut] if i not in mine]
    if unknown:
        raise NotThere(f"{', '.join(unknown)} {'is' if len(unknown) == 1 else 'are'} not applied to {args.to}; there are {', '.join(mine) or 'none'}")
    kept = [applying.apply_to_intent(str(mine[i].row["origin"]), args.to, project.lookup, held=mine[i].row, by=PERSON, certainty=args.certainty or None, keep=True, **project.context(args.to), **project.known(mine[i].row)) for i in keep]
    problems = [f"{one.label}: {p}" for one in kept for p in one.problems]
    if problems:
        raise NotThere("; ".join(dict.fromkeys(problems)))
    for one in kept:
        print(f"{'Kept' if args.apply else 'Would keep'}: {one.label}")
    for i in cut:
        print(f"{'Cut' if args.apply else 'Would cut'}: {mine[i].label}")
    if args.apply:
        for one in kept:
            project.keep(one)
        for i in cut:
            rowedit.remove_row(project.folder(args.to), rows.FILE, rows.KEY, i)
    left = [mine[i].label for i in waiting if i not in keep and i not in cut]
    if left:
        print(f"Not said yet: {'; '.join(left)}")
    print(f"Next: esoi next {args.to}" if args.apply else "Nothing is written yet: add --apply")
    return 0


def run_cli(config: Any, args: Any) -> int:
    try:
        project = Project(config)
        project.intent(args.to)
        if args.keep or args.cut:
            return run_choice(project, args)
        if args.drafts:
            return run_set(project, args)
        if len(args.what) == 1 and " " not in args.what[0].strip():
            return run_one(project, args)
        if not args.what:
            raise NotThere(f"say what to apply: a solution, or the lines of a list, such as `esoi apply --to {args.to} \"Sleep enough on work nights\" \"Move every day\"`")
        found = applying.candidates_for(args.what, project.pool())
        print(json.dumps(template_of(found), indent=1, ensure_ascii=False) if args.json else "\n".join(line_report(found, args.to, others_here(project, found))))
        return 0
    except NotThere as error:
        print(f"esoi: {error}", file=sys.stderr)
        return 2


# ---- where it stands beside the specifications ------------------------------------------------------------------------------------------------------------------------------------------

def as_solutions(config: Any, loaded: Any) -> List[Dict[str, str]]:
    """The solutions the intents apply, each as a row that search and the tracker read like a solution's: what it is called is its one-liner, and what it is for is the solution's own."""
    if not loaded.applied:
        return []
    project, out = Project(config, loaded), []
    for one in (a for i in project.intents for a in project.applications(i)):
        origin = one.applied.origin
        out.append({"solution_id": one.applied.applied_id, "intent_id": str(one.row["intent_id"]), "name": one.line, "purpose": one.said("purpose"), "approach": one.said("approach"),
                    "problem_ids": str(one.row.get("serves_problem_ids") or ""), "ideal_ids": str(one.row.get("serves_ideal_ids") or ""),
                    "applied_solution_id": origin.solution_id if origin is not None and origin.kind == "intent" else "", "origin": str(one.row["origin"]), "application_answer": one.answer,
                    "parameters": "; ".join(f"{c.name}: {c.shown()}" for c in one.choices if c.held),
                    "auto_status": "applied, a draft" if one.waits_for == KEEP else "applied, not answered yet" if one.waits_for else "applied"})
    return out


# ---- what `esoi next` asks and offers --------------------------------------------------------------------------------------------------------------------------------------------------

def next_act(config: Any, loaded: Any, intent_id: str) -> Optional[Dict[str, Any]]:
    """What the solutions an intent applies wait for from its owner: whether the drafted ones are wanted, all at once, then the parameters of the first one that is not settled. None when nothing waits."""
    if not any(r.get("intent_id") == intent_id for r in loaded.applied):
        return None
    found = [a for a in Project(config, loaded).applications(intent_id) if a.applied.read_through]
    holder = {"type": "", "name": ""}
    if any(a.waits_for == KEEP for a in found):
        drafts = [a for a in found if a.drafted]      # with what an AI goes on with already: its owner still says whether it is wanted
        listed = "; ".join(a.line for a in drafts)
        command = f"esoi apply --to {intent_id} --keep all --certainty {HOW_SURE} --by person --apply"
        question = f"Are these what {intent_id} needs? Keep, cut, reword or add: {listed}"
        return {"kind": "keep-applied", "intent": intent_id, "question": question, "command": command, "holder": holder, "after": "what each one still leaves open, one at a time",
                "choices": [{"id": "keep", "label": "Keep them all", "command": command},
                            {"id": "cut", "label": "Keep all but some", "command": f"esoi apply --to {intent_id} --keep all --cut {drafts[0].row['applied_id']} --certainty {HOW_SURE} --by person --apply"},
                            {"id": "reword", "label": "Say one in other words", "command": f'esoi apply {drafts[0].row["applied_id"]} --to {intent_id} --answer "{YOURS}" --certainty {HOW_SURE} --by person --apply'}],
                "text": f"{question}. `{command}` ({LEVELS})"}
    one = next((a for a in found if a.waits_for == ANSWER), None)
    if one is None:
        return None
    suggested = "; ".join(f"{c.name}: {c.shown()}" for c in one.drafts)
    asked = "; ".join(f"{c.name}{' (' + c.description + ')' if c.description else ''}" for c in one.open)
    begun = bool(one.answer or any(c.held for c in one.choices))      # then only what is open is asked, not all of it again
    if one.open:
        question = f"About {one.label}: {'' if begun else one.question or 'it needs values for its parameters.'}".rstrip() + f" Still open: {asked}." + (f" Suggested: {suggested}." if suggested else "")
    else:
        question = f"About {one.label}: is this right? {suggested}"
    command = answer_command(one, intent_id)
    left = sum(a.waits_for == ANSWER for a in found) - 1
    return {"kind": "answer-application-question", "intent": intent_id, "applied_id": one.row["applied_id"], "applies": one.row["origin"], "question": question, "command": command, "holder": holder,
            "after": f"the same for {left} more" if left else "", "text": f"{question} `{command}` ({LEVELS})"}


def carry_out_act(config: Any, loaded: Any, intent_id: str) -> Optional[Dict[str, Any]]:
    """The solutions an intent applies when nothing about them is open: each is carried out, with what it needs each time as an explanation and not as a question."""
    if not any(r.get("intent_id") == intent_id for r in loaded.applied):
        return None
    found = [a for a in Project(config, loaded).applications(intent_id) if a.applied.read_through and not a.waits_for]
    if not found:
        return None
    said = []
    for one in found:
        who = operators.in_words(one.said("operator"), config.operator_types)
        needs = "; ".join(i.description or i.name.replace("_", " ") for i in one.inputs)
        said.append(one.label + (f", done by {who}" if who else "") + (f". Needs each time: {needs}" if needs else ""))
    first = str(found[0].row["applied_id"])
    text = f"Everything {intent_id} applies is settled. Carry it out: {' | '.join(said)}"
    return {"kind": "carry-out", "intent": intent_id, "question": text, "command": f"esoi apply {shlex.quote(first)} --to {intent_id}", "holder": {"type": "", "name": ""},
            "after": "what you learn: a value that should change (`--set`), or knowledge of the solution (`esoi knowledge add`)", "text": text}
