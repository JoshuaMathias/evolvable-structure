"""Apply a solution to an intent, one at a time or a whole set of drafted one-liners, on plain data: no file is read or written and no model is called.

Adding a solution to an intent asks its application question once, of the end user or the intent's owner, to choose the values of its parameters. ``apply_to_intent`` gives an ``Application``:
what the solution is for, its question, every parameter with what is held for it, what is still open, what the operator gives at each use, and the row to keep (``applied.COLUMNS``). Called with nothing
answered it presents the solution; called with an answer or values it returns the row that holds them. Whoever calls it turns a person's words into values: this checks them.

What one line of an intent's list says is the application answer of the solution it applies: "Sleep enough on work nights" answers the question of Keep a daily habit. So a set is drafted as lines
(``candidates_for`` finds what already exists for each), and ``apply_set`` turns the lines, each with the solution chosen for it, into rows. How settled something is uses what a row already holds:

* an answer is parameter values, words, or both. Values are complete alone, and the list then shows them; words that no value was read from leave the required parameters open;
* a line that was drafted is ``by`` = ``ai draft`` with no certainty, until its owner keeps it: then ``by`` is ``person``, with their certainty where they gave one;
* a value that was worked out and not yet confirmed has the source ``inferred``; one its owner gave, or confirmed by keeping the line it was shown with, has ``stated``.

* the owner says once whether they want a line, also one that an AI or an automation carries out; how such a solution is settled after that is its operator's, so nobody is stopped for it;
* a value the project states elsewhere already (``known``: a metric's parameters, a function's declaration) is shown from there, and neither asked nor kept here.

A draft never replaces what a person said."""
from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from esoi.structure.intent_registry import interface_items, one_liner, operators
from esoi.structure.intent_registry.tables import SEP, id_of
from esoi.structure.library_adoption import applied as rows
from esoi.structure.library_adoption.applied import Applied, IntentScope, Lookup, Origin, chained, parse_origin, use_record_of

PERSON, DRAFT = "person", "ai draft"
STATED, INFERRED, KNOWN = "stated", "inferred", "known"
KEEP, ANSWER = "keep", "answer"      # what an application waits for: its owner says whether it is wanted, or settles its parameters
CLOSE = 0.2                          # a likelihood under this is no candidate
CLOSE_IN_ESOI = 0.4                  # nor one under this of ESOI's own solutions, most of which are about building structure: a word shared by chance is common there


BY_DEFAULT = re.compile(r"(?:^|[;,])\s*([^;,]+?) by default\b", re.I)
LISTED = re.compile(r"(?::|\bone of)\s+([^:]+ or [^:]+)$", re.I)


@dataclass(frozen=True)
class Choice:
    """One parameter of a solution, with what is held for it. ``draft``: worked out, and not confirmed by a person."""
    name: str
    description: str = ""
    required: bool = True
    held: bool = False
    value: Any = None
    draft: bool = False
    where: str = ""                              # where the project states the value, when it is not in the row

    @property
    def open(self) -> bool:
        return self.required and not self.held

    @property
    def default(self) -> str:
        """The default as the description says it: ``...; tier 4 by default``."""
        found = BY_DEFAULT.search(self.description)
        return found.group(1).strip() if found else ""

    @property
    def usual(self) -> bool:
        """Whether the value held is the default."""
        return bool(self.default) and str(self.shown()).strip(" .").lower() == self.default.strip(" .").lower()

    @property
    def options(self) -> List[str]:
        """The values to choose from, when the description lists them: ``where to begin: whole life, new intention or project under way``."""
        found = LISTED.search(self.description.split(";")[0])
        listed = [o.strip() for o in re.split(r",\s*(?:or\s+)?|\s+or\s+", found.group(1)) if o.strip()] if found else []
        return listed if len(listed) > 1 and all(len(o.split()) <= 4 for o in listed) else []

    def shown(self) -> str:
        """The value in words: a parameter passed down names where it comes from."""
        if isinstance(self.value, Mapping) and set(self.value) == {"from"}:
            return f"the {str(self.value['from']).replace('_', ' ')} of the solution above"
        if isinstance(self.value, (list, tuple)) and self.value and all(isinstance(v, (str, int, float)) for v in self.value):
            return ", ".join(str(v) for v in self.value)
        return self.value if isinstance(self.value, str) else rows.literal_text(self.value)


@dataclass
class Application:
    """A solution applied to an intent, or about to be."""
    applied: Applied
    choices: List[Choice] = field(default_factory=list)
    free_text: str = ""                          # the solution's parameters where they are written as free text, so they can't be listed
    refused: List[str] = field(default_factory=list)
    types: Sequence[str] = ()                    # the operator types the project adds

    @property
    def row(self) -> Dict[str, Any]:
        """What the intent keeps of it."""
        return self.applied.row

    def said(self, column: str) -> str:
        return " ".join(str(self.applied.read_through.get(column) or "").split())

    @property
    def name(self) -> str:
        return self.said("name") or str(self.row.get("origin") or "")

    @property
    def answer(self) -> str:
        return " ".join(str(self.row.get("application_answer") or "").split())

    @property
    def label(self) -> str:
        """What it is called: the answer in the person's words, its first sentence, or else its values, with the solution's name behind it; the name alone when nothing is chosen."""
        return self.line if self.answer or self.values else self.name

    @property
    def line(self) -> str:
        """How it stands in a list (``one_liner.applied_line``)."""
        return one_liner.applied_line(self.row, self.applied.read_through, bool(self.question and self.open), values=self.values)

    @property
    def values(self) -> Dict[str, str]:
        """What is chosen and differs from the default, in words."""
        return {c.name: c.shown() for c in self.choices if c.held and not c.usual}

    @property
    def question(self) -> str:
        return self.said("application_question")

    @property
    def inputs(self) -> List[interface_items.Item]:
        """What the operator gives at each use: explained by a phrase, never asked when the solution is applied."""
        return interface_items.parse(self.applied.read_through.get("inputs", "")) or []

    @property
    def wanted(self) -> bool:
        """Whether a person said that they want it."""
        return self.row.get("by") == PERSON

    @property
    def drafted(self) -> bool:
        """Whether an AI wrote it and no person has said yet that they want it."""
        return self.row.get("by") == DRAFT

    @property
    def open(self) -> List[Choice]:
        return [c for c in self.choices if c.open]

    @property
    def drafts(self) -> List[Choice]:
        return [c for c in self.choices if c.held and c.draft]

    @property
    def for_ai(self) -> bool:
        """Whether settling it is an AI's own work: every operator the solution names is an AI or an automation."""
        try:
            named = [o for group in operators.groups(operators.parse(self.said("operator"), self.types)) for o in group]
        except operators.OperatorError:
            return False
        return bool(named) and all(o.type in ("AI", "automation") for o in named)

    @property
    def waits_for(self) -> str:
        """``keep`` or ``answer`` (see above), or nothing: then it can be carried out. Whether it is wanted is always the owner's to say; what its own operator settles after that waits for nobody."""
        if self.drafted:
            return KEEP
        if self.for_ai:
            return ANSWER if self.open else ""
        return ANSWER if self.open or self.drafts else ""

    @property
    def problems(self) -> List[str]:
        """What is wrong with it. A required parameter without a value is not wrong, only not answered yet (``open``)."""
        return self.refused + [p for p in self.applied.problems if not p.startswith(rows.UNBOUND)]


def resolved(row: Mapping[str, Any], lookup: Lookup, scope: Optional[IntentScope] = None, containing_parameters: Optional[Iterable[str]] = None, applier_owns_origin: Optional[bool] = None,
             check_version: bool = True, known: Optional[Mapping[str, Tuple[Any, str]]] = None, types: Sequence[str] = ()) -> Application:
    """The application a row holds. ``known`` is ``{parameter: (value, where it is stated)}`` for what is stated elsewhere already."""
    found = of_applied(rows.apply_solution(row, lookup, scope, containing_parameters, applier_owns_origin, check_version))
    found.types = types
    found.choices = [replace(c, held=True, value=known[c.name][0], draft=False, where=known[c.name][1]) if known and not c.held and c.name in known else c for c in found.choices]
    return found


def of_applied(one: Applied) -> Application:
    record = use_record_of(one.row)
    person = record["by"] == PERSON
    items = rows.interface_parameters(one.read_through) if one.read_through else []
    required = set(rows.required_parameters(items or []))
    choices = [Choice(i.name, i.description, i.name in required, i.name in record["values"], record["values"].get(i.name), not person or record["sources"].get(i.name) == INFERRED) for i in items or []]
    return Application(one, choices, str(one.read_through.get("parameters") or "") if items is None else "")


def settled(row: Mapping[str, Any], name: str) -> bool:
    """Whether a person gave or confirmed the value of a parameter."""
    record = use_record_of(row)
    return record["by"] == PERSON and name in record["values"] and record["sources"].get(name) != INFERRED


def answered(held: Mapping[str, Any], answer: Optional[str], values: Mapping[str, Any], sources: Mapping[str, str], by: str, certainty: Any, keep: bool) -> Tuple[Dict[str, Any], List[str]]:
    """``(the row with what was said, why something of it was refused)``."""
    row, record = dict(held), use_record_of(held)
    kept, origin = dict(record["values"]), dict(record["sources"])
    said = str(row.get("application_answer") or "").strip()
    refused: List[str] = []
    if by == DRAFT:
        if answer and said and answer.strip() != said and record["by"] == PERSON:
            refused.append("a person said this in their own words, and a draft doesn't replace them")
            answer = None
        for name in [n for n, v in values.items() if settled(row, n) and v != kept[n]]:
            refused.append(f"a person settled {name}, and a draft doesn't replace it")
            values = {n: v for n, v in values.items() if n != name}
    if by == PERSON and not values and not answer:      # a plain yes: what was shown as a draft is confirmed
        origin = {n: STATED if s == INFERRED else s for n, s in origin.items()}
    for name, value in values.items():
        kept[name] = value
        origin[name] = sources.get(name) or (STATED if by == PERSON else INFERRED)
    if answer:
        row["application_answer"] = answer.strip()
    if by == PERSON or record["by"] != PERSON:      # a value drafted for a line that was kept leaves the line kept
        row["by"] = by
        row["certainty"] = certainty if certainty not in (None, "") else (row.get("certainty") or "") if by == PERSON else ""
    row["parameters"], row["sources"] = rows.literal_text(kept) if kept else "", rows.literal_text(origin) if origin else ""
    return row, refused


def apply_to_intent(origin: str, intent_id: str, lookup: Lookup, held: Optional[Mapping[str, Any]] = None, applied_id: str = "", answer: Optional[str] = None, values: Optional[Mapping[str, Any]] = None,
                    sources: Optional[Mapping[str, str]] = None, by: str = PERSON, certainty: Any = None, keep: bool = False, serves_problem_ids: Sequence[str] = (), serves_ideal_ids: Sequence[str] = (),
                    scope: Optional[IntentScope] = None, containing_parameters: Optional[Iterable[str]] = None, applier_owns_origin: Optional[bool] = None, check_version: bool = True,
                    known: Optional[Mapping[str, Tuple[Any, str]]] = None, types: Sequence[str] = (), operator: str = "") -> Application:
    """The solution ``origin`` applied to the intent. With no ``answer``, ``values`` or ``certainty`` nothing is changed: it presents what there is to choose. ``held`` is the row kept so far, when there is
    one. ``by`` is ``person`` (with their ``certainty``, where they gave one) or ``ai draft`` (without one). A person who keeps it (``keep``), says only how sure they are, or gives the values that were open, confirms the drafts shown
    beside them. ``operator`` says who carries out this use, where that is not who the solution names."""
    row: Dict[str, Any] = {**{c: "" for c in rows.COLUMNS}, "intent_id": intent_id, "kind": "solution", "origin": origin, **(held or {})}
    parsed = parse_origin(origin)
    row["applied_id"] = str(row.get("applied_id") or applied_id or id_of(answer or "", 8) or (parsed.solution_id if parsed else ""))
    for column, given in (("serves_problem_ids", serves_problem_ids), ("serves_ideal_ids", serves_ideal_ids)):
        if given:
            row[column] = SEP.join(given)
    if operator:
        row[rows.OPERATOR] = operator.strip()
    refused: List[str] = []
    values = {n: v for n, v in (values or {}).items() if not (known and n in known and known[n][0] == v)}      # what is stated elsewhere is not kept twice
    if answer or values or keep or certainty not in (None, ""):
        row, refused = answered(row, answer, values, sources or {}, by, certainty, keep)
    found = resolved(row, lookup, scope, containing_parameters, applier_owns_origin, check_version, known, types)
    if by == PERSON and values and not answer and held and found.drafts and not found.open:      # they gave what was open beside the drafts shown to them
        row, _ = answered(row, None, {}, {}, by, certainty, keep)
        found = resolved(row, lookup, scope, containing_parameters, applier_owns_origin, check_version, known, types)
    found.refused = refused + operator_problems(operator, types)
    return found


def operator_problems(text: str, types: Sequence[str] = ()) -> List[str]:
    """Why who carries it out can't be read, in the words of rule R9."""
    try:
        operators.parse(text, types)
    except operators.OperatorError as error:
        return [f"its operator can't be read: {error}; next: {operators.FORM}, such as `whoever cooks (human)`"]
    return []


# ---- a whole set of one-liners ---------------------------------------------------------------------------------------------------------------------------------------------------------

def candidates_for(lines: Iterable[str], solutions: Mapping[str, Mapping[str, Any]], count: int = 3, finder: Optional[Callable[..., Sequence[Any]]] = None) -> List[Dict[str, Any]]:
    """For each drafted line, the solutions that may already do it, closest first, each with its question and parameters, so that one choice of all of them can be made at once. ``solutions`` is
    ``{origin: row}`` of all that may be applied. The adopted finder decides which are close; with none, shared words do, which only suggests: whoever drafts judges what fits."""
    from esoi.understanding.find_applicable_solution import find_applicable
    from esoi.understanding.find_applicable_solution.lexical_finder import lexical_finder
    entries = [{"id": origin, "kind": "solution", "title": r.get("name", ""), "purpose": r.get("purpose", ""), "approach": r.get("approach", ""), "summary": r.get("description", ""),
                "parameters": r.get("parameters", ""), "refs": []} for origin, r in solutions.items()]
    try:
        find = find_applicable.adopted(finder)
    except find_applicable.FinderNotAdopted:
        find = lexical_finder
    out = []
    for line in lines:
        found = find_applicable.find(entries, line, count=count * 3, finder=find)
        close = [c for c in found if c["likelihood"] >= (CLOSE_IN_ESOI if c["id"].startswith(f"@{rows.PACKAGE}/") else CLOSE)][:count]
        out.append({"answer": line, "candidates": [{"solution": c["id"], **presented(solutions[c["id"]]), "likelihood": round(c["likelihood"], 2)} for c in close]})
    return out


def presented(row: Mapping[str, Any]) -> Dict[str, Any]:
    """What someone who chooses a solution needs of it."""
    items = rows.interface_parameters(row)
    return {"name": row.get("name", ""), "purpose": row.get("purpose", ""), "question": row.get("application_question", ""),
            "parameters": {i.name: i.description for i in items} if items is not None else row.get("parameters", "")}


@dataclass
class DraftedSet:
    """A set of lines as applications: the rows to keep, the new solutions some of them need, what is wrong and what is worth knowing."""
    applications: List[Application] = field(default_factory=list)
    new_solutions: List[Dict[str, str]] = field(default_factory=list)
    problems: List[str] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)


NEW_FIELDS = ("solution_id", "name", "description", "purpose", "approach", "specializes", "application_question", "parameters", "inputs", "outputs", "operator")
ITEM_KEYS = ("answer", "solution", "new", "values", "sources", "problems", "ideals", "operator", "by", "certainty", "candidates")


def new_solution(given: Mapping[str, Any], line: str, values: Mapping[str, Any], out: DraftedSet, types: Sequence[str] = ()) -> Dict[str, str]:
    """The row of a solution nobody has written yet. It has to serve again, so what is true only here belongs in the values and never in its name."""
    row = {k: str(given.get(k) or "").strip() for k in NEW_FIELDS}
    row["solution_id"] = row["solution_id"] or id_of(row["name"], 8)
    parent = parse_origin(row["specializes"])
    if parent is not None and parent.kind == "intent":      # a solution of the same project is named by its id
        row["specializes"] = parent.solution_id
    where = f'"{line}"'
    unknown = sorted(set(given) - set(NEW_FIELDS))
    if unknown:
        out.problems.append(f"{where}: a new solution has no {', '.join(unknown)} here ({', '.join(NEW_FIELDS)})")
    if not row["name"] or not row["purpose"]:
        out.problems.append(f"{where}: a new solution needs a name and a purpose")
    held = [str(v) for v in values.values() if isinstance(v, (str, int)) and len(str(v)) > 2]
    for value in [v for v in held if v.lower() in f"{row['name']} {row['purpose']}".lower()]:
        out.problems.append(f"{where}: the new solution says {value!r}, which is a value of this use; say it so that it can serve again, and keep {value!r} among the values")
    if row["name"] and row["name"].strip(" .").lower() == line.strip(" .").lower():
        out.notes.append(f"{where}: the new solution has the same words as the line. The line is this owner's; the name should fit whoever needs the same")
    if not row["parameters"] and not row["inputs"] and not row["specializes"]:
        out.notes.append(f"{where}: the new solution has no parameters and no inputs, so it can only be used one way")
    out.problems += [f"{where}: {p}" for p in operator_problems(row["operator"], types)]
    if row["parameters"] and not row["application_question"] and not row["specializes"]:
        out.problems.append(f"{where}: the new solution has parameters and no application question that asks for them")
    return row


def lookup_with(new: Mapping[str, Mapping[str, str]], intent_id: str, lookup: Lookup) -> Lookup:
    """``lookup`` that also finds the solutions being drafted, each completed by the one it specializes."""
    from esoi.structure.library_adoption.inheritance import take

    def find(origin: Origin, version: str = "") -> Optional[Mapping[str, Any]]:
        if origin.kind != "intent" or origin.owner != intent_id or origin.solution_id not in new:
            return None
        row = dict(new[origin.solution_id])
        parent = parse_origin(row["specializes"]) or (Origin("intent", "", row["specializes"]) if row["specializes"] else None)      # a bare id is a solution of the same project
        above = lookup(parent, "") if parent else None
        if above is not None:
            take(row, dict(above), f"@{parent.owner}/" if parent.kind != "intent" else "")
        return row
    return chained(find, lookup)


def free_id(wanted: str, taken: Set[str]) -> str:
    found, n = wanted, 2
    while found in taken:
        found, n = f"{wanted}-{n}", n + 1
    taken.add(found)
    return found


def apply_set(items: Iterable[Mapping[str, Any]], intent_id: str, lookup: Lookup, held: Iterable[Mapping[str, Any]] = (), taken: Iterable[str] = (), by: str = DRAFT, certainty: Any = None,
              scope: Optional[IntentScope] = None, containing_parameters: Optional[Iterable[str]] = None, applier_owns_origin: Optional[bool] = None, check_version: bool = True, types: Sequence[str] = ()) -> DraftedSet:
    """A drafted set applied to the intent. Each item is a line (``answer``) with the solution it applies (``solution``, an origin) or a ``new`` one (its fields), the ``values`` read from the line, and
    the intent's own ``problems`` and ``ideals`` it serves; it may say its own ``operator``, ``by`` and ``certainty``. ``held`` are the intent's rows so far (an item that is there already is left as it is) and ``taken`` the ids in use. The same solution
    may be applied by several lines. A parameter that several of them leave open is passed down from the solution the intent carries out, where that one has it."""
    out = DraftedSet()
    listed = list(items)
    new: Dict[str, Dict[str, str]] = {}
    for item in listed:
        if item.get("new"):
            row = new_solution(item["new"], str(item.get("answer") or ""), item.get("values") or {}, out, types)
            if row["solution_id"] in new and row != new[row["solution_id"]]:
                out.problems.append(f"the new solution {row['solution_id']} is written twice, in different words; write it once and name it in the other lines")
            elif row["solution_id"] in set(taken):
                out.problems.append(f"{row['solution_id']} exists already; apply it, or give the new solution another name")
            new.setdefault(row["solution_id"], row)
    find = lookup_with(new, intent_id, lookup)
    ids = set(taken) | set(new) | {str(r.get("applied_id") or "") for r in held}
    there = {(str(r.get("origin") or ""), str(r.get("application_answer") or "").strip()) for r in held}
    above = set(containing_parameters) if containing_parameters is not None else set()
    if scope is not None and scope.solution_ids is not None:
        scope = IntentScope(scope.problem_ids, scope.ideal_ids, scope.solution_ids | set(new))
    for item in listed:
        line = " ".join(str(item.get("answer") or "").split())
        named = str(item.get("solution") or "").strip()
        origin = f"@intent:{intent_id}/{str(item['new'].get('solution_id') or '').strip() or id_of(str(item['new'].get('name') or ''), 8)}" if item.get("new") else \
            f"@intent:{intent_id}/{named}" if named in new else named
        unknown = sorted(set(item) - set(ITEM_KEYS))
        if unknown:
            out.problems.append(f'"{line}": {", ".join(unknown)} is not known; an item has {", ".join(ITEM_KEYS)}')
        if not origin:
            out.problems.append(f'"{line}": nothing says which solution does it: put one of the candidates in "solution", or describe one that others could use too in "new"')
            continue
        if line and (origin, line) in there:
            out.notes.append(f'"{line}": already there')
            continue
        there.add((origin, line))
        asks = str((resolved({"origin": origin}, find, check_version=check_version).applied.read_through or {}).get("application_question") or "").strip()
        if line and not asks:
            out.notes.append(f'"{line}": {origin} asks nothing when it is applied, so these words are not kept, and its own name is shown')
        one = apply_to_intent(origin, intent_id, find, applied_id=free_id(id_of(line, 8) if line and asks else origin.rpartition("/")[2], ids), answer=line if asks else None, values=item.get("values"),
                              sources=item.get("sources"), by=item.get("by") or by, certainty=item.get("certainty") or certainty, keep=True, operator=str(item.get("operator") or ""), types=types, serves_problem_ids=item.get("problems") or (), serves_ideal_ids=item.get("ideals") or (), scope=scope,
                              containing_parameters=containing_parameters, applier_owns_origin=applier_owns_origin, check_version=check_version)
        out.problems += [f'"{line or origin}": {p}' for p in one.problems]
        out.applications.append(one)
    out.new_solutions = list(new.values())
    several = [n for n in dict.fromkeys(c.name for a in out.applications for c in a.open) if sum(any(c.name == n for c in a.open) for a in out.applications) > 1]
    for name in several:
        if name not in above:
            out.notes.append(f"several of these need {name}: ask for it once" + (", as a parameter of the solution this intent carries out, and pass it down" if containing_parameters is not None else ", and give each the same value"))
            continue
        for n, one in enumerate(out.applications):
            if any(c.name == name for c in one.open):
                out.applications[n] = apply_to_intent(str(one.row["origin"]), intent_id, find, held=one.row, values={name: {"from": name}}, sources={name: KNOWN}, by=str(one.row["by"] or by), certainty=one.row["certainty"], keep=True, types=types,
                                                      scope=scope, containing_parameters=containing_parameters, applier_owns_origin=applier_owns_origin, check_version=check_version)
        out.notes.append(f"several of these need {name}: it is passed down from the solution this intent carries out, so it is asked once, there")
    return out
