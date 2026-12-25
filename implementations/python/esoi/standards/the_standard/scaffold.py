"""``esoi init``: start a project. ``init_bare`` writes the default, only what is needed to begin: ``esoi.toml`` and the folder of the specifications, with an intent
still to write. ``init`` writes ``esoi init --example``: a small working example, and the words only you can write left empty.

The example is a top intent holding three solutions: ``project-purpose``, the single solution at the top whose
implementation builds on the other two; ``project-structure``, the evolvable structure the project applies, whose
implementation uses esoi (``@esoi/structure-check`` names a solution of another project); and a stand-in for the
project's own work, ``greet-a-person``, declared in code (``@solution`` on the interface, ``@implementation`` on each of its
two implementations, ``plain`` and ``greet``: calling the interface runs the one the specifications select), one ideal, one
problem, a metric and the component rows that own every file. Nothing is measured yet, so the results log is empty; ``plain``
is selected and fails some of the cases, so measuring both and promoting the winner visibly changes what a call answers.

The top intent is why your project exists, in your own words, and the top solution is how it is carried out, so
``intent.csv`` and the ``project-purpose`` specifications are written empty and ``esoi check`` counts them as still to write
until you fill them (with ``--strict`` it fails on them); nothing is filled with text about ESOI. There is no sub-intent: one needs an opportunity that a person names.
Rename the parts, replace the example text with your own, and keep running ``esoi check``.

The specifications carry every field of the shipped intent template. A field the template has that this module has no
sample text for is written empty, so ``esoi check`` names it instead of passing a placeholder.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List

from esoi.optimization.measurement_harness.record_result import RESULT_COLUMNS
from esoi.structure.structure_check.interface import write_docs
from esoi.structure.intent_registry.template_sync.interface import bundled_stamp, template_version
from esoi.structure.intent_registry.config import DEFAULT_STRUCTURE_DIR, Config, from_mapping, load
from esoi.structure.intent_registry.fields import format_tags
from esoi.structure.intent_registry.specify_from_code.package_of_code import package_setting
from esoi.structure.intent_registry.specs import FILES, TEMPLATE_DATA, fields, load_template
from esoi.structure.intent_registry.tables import render_csv

SOLUTION = "greet-a-person"
PURPOSE = "project-purpose"
COMPONENT = "greet_a_person"

SAMPLE: Dict[str, Dict[str, str]] = {
    "problem": {
        "description": "People are greeted by hand, so greetings come out inconsistent and sometimes use the wrong name.",
        "who_has_it": "Anyone who sends a greeting to many people.",
        "significance": "A greeting that gets the name wrong or reads differently each time makes the sender look careless.",
        "impediment": "Names arrive in many shapes, and a quick fix for one shape breaks another.",
        "workarounds": "Typing each greeting by hand, and copy and paste from the last one."},
    "ideal": {
        "name": "Consistent greeting",
        "principle": "Every person is greeted the same way, by their own name.",
        "state_description": "Anyone reading a greeting sees their name, spelled as given, in the same warm form.",
        "hints_of_measurement": "Every sample name comes back inside the greeting, and the form never varies."},
    "solution": {
        "name": "Greet a person",
        "description": "Gives every greeting the same standard form, so a person always sees their own name in it.",
        "purpose": "Greet one person by name in plain text.",
        "approach": "Format the given name into the house greeting.",
        "out_of_scope": "It does not translate or personalise beyond the name.",
        "milestones": "1. Share of sample names that appear in a greeting of the standard form: 100%.",
        "knowledge": "The house style for greetings.",
        "measures_of_success": "Every example case passes.",
        "tags": format_tags([{"tag": "text", "risk_ids": ["greeting-by-hand"]}]),
        "parameters": "None.",
        "inputs": "A name as text.",
        "outputs": "A greeting as text.",
        "effects": "None.",
        "usage_notes": "Call it wherever a greeting is needed instead of building the text inline."},
    "implementation": {
        "name": "",
        "description": "",
        "advantages": "",
        "disadvantages": ""},
    "metric": {
        "name": "Greeting pass rate",
        "purpose": "Ensure the greeting keeps the name and the standard form.",
        "formula": "[(Greeting pass rate, 1)]",
        "cascading_conditionals": "whole [sample=full | real=yes | gate=all-pass | tier=1]",
        "limitations": "It cannot see whether the greeting suits a person's culture or language."},
}
# What each example metric's measuring solution says about itself: written for what it measures, never derived from the metric's id (advisory S68 finds the
# fixed sentences an earlier migration wrote).
MEASURING = {
    "greeting-pass-rate": {
        "description": "A greeting is right only when it keeps the person's name and the standard form, and the same cases decide it for every implementation, so the "
                       "implementations can be compared on what the project means to send.",
        "approach": "Run every implementation on the same greeting cases and count the cases whose greeting keeps the name and the standard form.",
        "measures_of_success": "The share of cases passed, the same for a second run of the same implementation on the same cases.",
        "milestone": "cases-pass", "sentence": "Every greeting case is run through each implementation and the share that keep the name and the standard form is recorded.",
        "application_question": "What greetings have to come out right, and what makes a greeting right?",
        "parameters": "greetings (the greetings that must be right), right_greeting (what makes one greeting right)"},
    "structure-coverage": {
        "description": "A building block of the structure with no recorded run cannot be compared with another, so the structure is only as trustworthy as the share of "
                       "its blocks that have been run.",
        "approach": "Count the solutions the structure's implementation builds on that have a recorded run, and divide by all of the solutions it builds on.",
        "measures_of_success": "Every solution the structure builds on has a recorded run.",
        "milestone": "every-block-run", "sentence": "Each solution the structure builds on has a run recorded for it.",
        "application_question": "What does the structure build on, and what counts as a recorded run of it?",
        "parameters": "parts (the solutions the structure builds on), recorded_run (what counts as the recorded run of one)"},
}
IMPLEMENTATIONS = {
    "plain": ("Name as typed", "Puts the name into the greeting exactly as it was typed.", "The simplest thing that could work.",
              "A name typed in small letters or with stray spaces is greeted that way."),
    "greet": ("Tidied name", "Tidies the name first: no stray spaces, and a capital letter for a name typed in small letters.",
              "Right for a name typed in a hurry.", "Changes a name whose owner writes it in small letters."),
}
# The top intent is why THIS project exists, in its own words, so the scaffold leaves it empty: `esoi check` reports the
# name and the vision statement until the project fills them. The sample below is a stand-in project (greetings) only to
# show the shape; replace it with your own.
SAMPLE["intent"] = {"name": "", "vision_statement": "", "opportunities": ""}
# The starter solution for the evolvable structure the project applies: how its intent is recorded, measured and
# selected. It is a solution inside the top intent, not the top solution; its implementation uses the generic esoi
# solutions, and whatever is specific to this project belongs in the project's own solutions.
STRUCTURE = {
    "problem": {
        "description": "What this project is for has no single written statement, so its parts drift from any shared intent.",
        "who_has_it": "People and AI agents who change the project.",
        "significance": "Without a stated purpose, people judge a change by their own guess at what the project is for, and they disagree.",
        "impediment": "Intent is held in people's heads and changes over time.",
        "workarounds": "A README and chat history."},
    "ideal": {
        "name": "Explicit purpose",
        "principle": "Every part of the project traces up to a stated problem and ideal.",
        "state_description": "Opening any specification, you can follow it up to the project's purpose.",
        "hints_of_measurement": "Every solution is reached from the top solution, through the solutions its implementation builds on."},
    "solution": {
        "name": "Check the project structure",
        "description": "Keeps the project's intent, alternatives and measurements in one checked place.",
        "purpose": "Record the project's intent, measure alternatives and select the best by metric.",
        "approach": "Build on the esoi solutions and hold whatever is specific to this project beside them.",
        "out_of_scope": "It does not say what the project is for: that is the project's own top intent.",
        "milestones": "1. Share of building blocks with a metric: 100%. 2. Share of building blocks with a recorded run: 100%.",
        "knowledge": "The project's own history and goals, and the esoi documentation.",
        "measures_of_success": "Every solution of the project is recorded with a problem, an ideal and a metric, and the check passes.",
        "outputs": "The project's specifications, checked against the rules.",
        "tags": format_tags([{"tag": "records", "risk_ids": ["purpose-unrecorded"]}])},
    "metric": {
        "name": "Coverage by measured solutions",
        "purpose": "Ensure the structure's building blocks each have a recorded run.",
        "formula": "[(Coverage by measured solutions, 1)]",
        "cascading_conditionals": "whole [sample=full | real=yes | gate=all-pass | tier=1]",
        "limitations": "It counts recorded runs, not whether the runs measure anything worth measuring."},
}

CONFIG = '''# esoi configuration for this repository. Every key is optional; see the esoi documentation.
package = "{package}"
layers = ["core"]
code_paths = ["{package}"]

# The version of the ESOI intent template these specifications follow; `esoi check` says when a newer esoi changes the template.
records.template_version = {version}

# Opt-in rules (advisory: `esoi check --findings` lists what they find, nothing here ever fails a check). Turn each on when you
# want it: S36 the project's overall solution network, S37 the one-line entry and the README example, S38 solution coherence,
# S39 the trend of waivers and floors since a base commit, S50 the flow the coherence paragraph describes is written before what it reaches.
# [rules.S36]
# enabled = true
'''
GREET = '''"""The example solution, declared where it lives: the interface, and the alternative the project ships."""
from esoi import implementation, solution


@solution("project-purpose", kind="event", example="Ada")
def purpose(name: str) -> str:
    """Every greeting the project sends is the one it meant to send."""


@implementation("project-purpose", "the-project")
def the_project(name: str) -> str:
    """The project's own answer: greet through the one greeting function."""
    return greet(name)


@solution("greet-a-person", kind="event", example="Ada")
def greet(name: str) -> str:
    """Greet one person by name in plain text."""


@implementation("greet-a-person", "plain")
def plain(name: str) -> str:
    """The simplest way: the name exactly as it was typed."""
    return f"Hello, {name}!"


@implementation("greet-a-person", "greet")
def standard_greeting(name: str) -> str:
    """Tidy the name first: no stray spaces, and a capital letter for a name typed in small letters."""
    words = [word.capitalize() if name.islower() else word for word in name.split()]
    return f"Hello, {' '.join(words)}!"
'''
INIT = '''"""{package}: replace this docstring with what the package is for."""
from pathlib import Path

from esoi import Assembler, entry

here = Path(__file__).resolve().parent
# One call reaches every solution and the project itself: {package}.run("greet-a-person", "Ada").
run = entry.runner(Assembler("{package}", here, modules=("{package}.greet",), records=here.parent if (here.parent / "esoi.toml").is_file() else None))
'''
README = '''# {package}

Replace this line with what the project is for.

One call reaches any solution of the project by its id (the interface it declares, built from the implementation the specifications select):

```pycon
>>> import {package}
>>> {package}.run("greet-a-person", "Ada")
'Hello, Ada!'
```
'''
SCORE = '''"""Score one greeting case against its declarative ``expect``."""
from esoi import expect


def score_case(fn, case):
    return expect.score_kind_case(fn, case)
'''
CASES = ('[{"id": "G-1", "kind": "greet", "area": "as typed", "args": {"name": "Ada"}, "expect": {"eq": {"text": "Hello, Ada!"}}},\n'
         ' {"id": "G-2", "kind": "greet", "area": "as typed", "args": {"name": "Ludwig van Beethoven"}, "expect": {"eq": {"text": "Hello, Ludwig van Beethoven!"}}},\n'
         ' {"id": "G-3", "kind": "greet", "area": "in a hurry", "args": {"name": "grace"}, "expect": {"eq": {"text": "Hello, Grace!"}}},\n'
         ' {"id": "G-4", "kind": "greet", "area": "in a hurry", "args": {"name": "  Alan "}, "expect": {"eq": {"text": "Hello, Alan!"}}},\n'
         ' {"id": "G-5", "kind": "greet", "area": "in a hurry", "args": {"name": "mary jackson"}, "expect": {"eq": {"text": "Hello, Mary Jackson!"}}}]\n')
TEST = '''"""Pins the example greeting."""
from {package}.greet import greet


def test_greet_uses_the_name():
    assert greet("Ada") == "Hello, Ada!"
'''


def python_name(text: str) -> str:
    name = re.sub(r"[^0-9a-zA-Z]+", "_", text).strip("_").lower() or "mypackage"
    return name if not name[0].isdigit() else "pkg_" + name


def record(entity: str, template, sample: Dict[str, str], **fixed: str) -> Dict[str, str]:
    row = {key: sample.get(key, "") for key in fields(template, entity, True)}
    row.update(fixed)
    return row


def files_for(package: str, template) -> Dict[str, str]:
    """Every file of the example repository, by relative path."""
    command = "; ".join(f"esoi run {COMPONENT} --impl {name}" for name in IMPLEMENTATIONS)
    structure = DEFAULT_STRUCTURE_DIR

    def sol_cols(extra: List[str]) -> List[str]:
        return list(dict.fromkeys(["solution_id"] + fields(template, "solution", True) + extra))

    solution = record("solution", template, SAMPLE["solution"], solution_id=SOLUTION, problem_ids="greeting-by-hand",
                      ideal_ids="consistent-greeting", metric_ids="greeting-pass-rate", interface_name="greet",
                      implementations=";".join(IMPLEMENTATIONS), selected=next(iter(IMPLEMENTATIONS)))
    structure_solution = record("solution", template, STRUCTURE["solution"], solution_id="project-structure",
                                problem_ids="purpose-unrecorded", ideal_ids="explicit-purpose", metric_ids="structure-coverage",
                                implementations="esoi-specs", selected="esoi-specs")
    # A metric is carried out by a solution: its name, purpose and limitations are the measuring solution's (the template's metric note), the metric keeps the rest.
    def measuring_solution(metric_id: str, measured: str, sample: Dict[str, str]) -> Dict[str, str]:
        mid = "measure-" + metric_id
        words = MEASURING[metric_id]
        return record("solution", template, {"name": sample["name"], "purpose": sample["purpose"], "limitations": sample["limitations"],
                                              "description": words["description"], "approach": words["approach"],
                                              "measures_of_success": words["measures_of_success"], "milestones": words["milestone"],
                                              "application_question": words["application_question"], "parameters": words["parameters"]},
                      solution_id=mid, specializes="@esoi/measure-by-perspective", milestones_sentence=json.dumps({words["milestone"]: words["sentence"]}))

    measuring_rows = [measuring_solution("greeting-pass-rate", SOLUTION, SAMPLE["metric"]), measuring_solution("structure-coverage", "project-structure", STRUCTURE["metric"])]
    # The single solution at the top: why the project exists is the project's own, so every cell is left for it to write
    # and `esoi check` reports each one. Its implementation builds on the project's other solutions.
    purpose_solution = record("solution", template, {}, solution_id=PURPOSE, implementations="the-project;by-hand",
                              selected="the-project", interface_name="purpose")
    impl_rows = []
    for ident, (name, description, advantages, disadvantages) in IMPLEMENTATIONS.items():
        impl_rows.append(record("implementation", template, dict(name=name, description=description, advantages=advantages,
                                disadvantages=disadvantages), implementation_id=f"{SOLUTION}:{ident}", solution_id=SOLUTION, artifacts=f"{package}/greet.py", uses_solution_ids="@esoi/evolve-python-code"))
    impl_rows.append(record("implementation", template, dict(name="Specifications and checks with esoi", description="The project's intent specifications, checked and selected by metric with esoi, plus the solutions of this project.",
                                                             advantages="Reuses the generic esoi solutions instead of building them again.",
                                                             disadvantages="Depends on esoi; no rival has been compared yet.", artifacts="The intent specifications of this project and the checks that read them"),
                            implementation_id="project-structure:esoi-specs", solution_id="project-structure",
                            uses_solution_ids="@esoi/structure-check;@esoi/evolve-way-of-working"))
    impl_rows.append(record("implementation", template, {}, implementation_id=f"{PURPOSE}:the-project", solution_id=PURPOSE,
                            artifacts=f"{package}/greet.py", uses_solution_ids=f"{SOLUTION};project-structure;@esoi/evolve-without-breaking-dependents"))
    impl_rows.append(record("implementation", template, dict(name="Greet by hand", description="Each person writing a greeting types it themselves.",
                                                             advantages="Needs no code.", disadvantages="Greetings come out different every time."),
                            implementation_id=f"{PURPOSE}:by-hand", solution_id=PURPOSE))
    out: Dict[str, str] = {}
    out[f"{structure}/intent.csv"] = render_csv(
        ["intent_id"] + fields(template, "intent", True) + ["implements"],
        [record("intent", template, SAMPLE["intent"], intent_id=package.replace("_", "-"))])
    out[f"{structure}/problems.csv"] = render_csv(
        list(dict.fromkeys(["problem_id", "name"] + fields(template, "problem", True))) + ["solution_ids", "ideal_ids", "parent_problem_ids", "parent_ideal_ids"],
        [record("problem", template, SAMPLE["problem"], problem_id="greeting-by-hand", name="Greetings written by hand",
                solution_ids=SOLUTION, ideal_ids="consistent-greeting"),
         record("problem", template, STRUCTURE["problem"], problem_id="purpose-unrecorded", name="Purpose not written in one place",
                solution_ids="project-structure", ideal_ids="explicit-purpose")])
    out[f"{structure}/ideals.csv"] = render_csv(
        ["ideal_id"] + fields(template, "ideal", True) + ["problem_ids", "parent_ideal_ids"],
        [record("ideal", template, SAMPLE["ideal"], ideal_id="consistent-greeting", problem_ids="greeting-by-hand"),
         record("ideal", template, STRUCTURE["ideal"], ideal_id="explicit-purpose", problem_ids="purpose-unrecorded")])
    out[f"{structure}/solutions.csv"] = render_csv(
        sol_cols(["problem_ids", "ideal_ids", "metric_ids", "interface_name", "implementations", "selected", "specializes",
                  "authoritative_metric_id", "parent_problem_ids", "parent_ideal_ids", "milestones_sentence"]),
        [solution, structure_solution, purpose_solution] + measuring_rows)
    out[f"{structure}/implementations.csv"] = render_csv(
        ["implementation_id", "solution_id"] + fields(template, "implementation", True)
        + ["sub_intent", "uses_solution_ids"], impl_rows)
    out[f"{structure}/metrics.csv"] = render_csv(
        ["metric_id"] + fields(template, "metric", True) + ["solution_ids", "measuring_solution_ids", "command", "parent_metric_ids",
                                                           "cascading_conditionals_instruction"],
        [record("metric", template, SAMPLE["metric"], metric_id="greeting-pass-rate", solution_ids=SOLUTION, measuring_solution_ids="measure-greeting-pass-rate", command=command,
                cascading_conditionals_instruction='{"whole": "Every greeting case is run through the implementation."}'),
         record("metric", template, STRUCTURE["metric"], metric_id="structure-coverage", solution_ids="project-structure", measuring_solution_ids="measure-structure-coverage",
                cascading_conditionals_instruction='{"whole": "Every solution the structure builds on is checked for a recorded run."}')])
    COMPONENT_NAMES = {"package": "Package code", "evaluation": "Evaluation arms", "tests": "Test suite",
                       "structure-registry": "Intent specifications", "project-files": "Root files"}
    components = [
        ("package", "core", f"{package}/**", "The package's code.", SOLUTION),
        ("evaluation", "evaluation", "evaluation/**", "Cases, scorers and implementations the harness runs.", SOLUTION),
        ("tests", "tests", "tests/**", "Tests that pin the package.", SOLUTION),
        ("structure-registry", "docs", f"{structure}/**", "The intent specifications and the placement map.", SOLUTION),
        ("project-files", "docs", "*", "Files at the repository root.", SOLUTION)]
    out[f"{structure}/components.csv"] = render_csv(
        ["component_id", "name", "layer", "path", "role", "solutions"],
        [dict(zip(["component_id", "name", "layer", "path", "role", "solutions"], (c[0], COMPONENT_NAMES[c[0]]) + tuple(c[1:])))
         for c in components])
    out[f"{structure}/waivers.csv"] = render_csv(["rule", "path", "reason"], [])
    out[f"{structure}/esoi_template.csv"] = TEMPLATE_DATA.read_text(encoding="utf-8")
    out[f"{structure}/standards/tags.csv"] = render_csv(["tag", "mitigates", "meaning", "keywords", "applies_when", "settings", "measuring_solution_ids"], [
        {"tag": "text", "mitigates": "greeting-by-hand", "meaning": "Risk of a greeting that gets a name wrong because it was written by hand", "keywords": "greeting;greet;name",
         "applies_when": f"{package}/greet.py", "measuring_solution_ids": "measure-greeting-pass-rate"},
        {"tag": "records", "mitigates": "purpose-unrecorded", "meaning": "Risk of work that serves no purpose because the purpose is not written where the work is done",
         "keywords": "purpose;intent;specification", "applies_when": f"{structure}/*.csv", "measuring_solution_ids": "measure-structure-coverage"}])
    out["esoi.toml"] = CONFIG.format(package=package, version=max(template_version(bundled_stamp()), 1))
    out[".gitignore"] = "__pycache__/\n.esoi_cache/\n"
    out[f"{package}/__init__.py"] = INIT.format(package=package)
    out[f"{package}/greet.py"] = GREET
    out["README.md"] = README.format(package=package)
    out["tests/test_greet.py"] = TEST.format(package=package)
    base = f"evaluation/components/{COMPONENT}"
    out[f"{base}/__init__.py"] = ""
    out[f"{base}/score.py"] = SCORE
    out[f"{base}/cases.json"] = CASES
    out["evaluation/components/results.csv"] = render_csv(RESULT_COLUMNS, [])   # nothing has run yet, so nothing is recorded
    return out


BARE_CONFIG = """# esoi configuration for this project. Every key is optional; see the esoi documentation.
{package}records.template_version = {version}
"""
# Without a package the file says where one goes, so a project that has code, now or later, finds the line it needs.
NO_PACKAGE = """# If the project has Python code, name the folder of its package, so esoi reads the solutions the code declares:
# package = "my_package"
"""
INTENT_HEADER = "intent_id,name,vision_statement,opportunities,owner,background,solution_coherence,solution_diagram,implements\n"


def write_pages(config: Config, force: bool) -> None:
    """The pages that show the specifications, so a new project starts in step with them. A file that was there before is kept as it was, unless ``force``."""
    folder = config.structure
    before = {} if force or not folder.is_dir() else {path: path.read_bytes() for path in folder.rglob("*") if path.is_file()}
    write_docs(config, say=lambda text: None)
    for path, content in before.items():
        if path.read_bytes() != content:
            path.write_bytes(content)


def init_bare(root: Path, force: bool = False, say=print, package: str = "") -> List[str]:
    """``esoi init``: a clean ``esoi.toml`` and an empty ``esoi/intent.csv`` (a header only), with no example, no code and no evaluation folder, for every kind of project.
    ``package`` names the Python package of a project with code. The first intent is then written with ``esoi next``."""
    root = Path(root).resolve()
    written = []
    config_text = BARE_CONFIG.format(version=max(template_version(bundled_stamp()), 1), package=package_setting(root, package) + "\n" if package else NO_PACKAGE)
    for rel, text in (("esoi.toml", config_text), (f"{DEFAULT_STRUCTURE_DIR}/intent.csv", INTENT_HEADER)):
        path = root / rel
        if path.exists() and not force:
            say(f"Kept the {rel} that was there.")
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(rel)
    write_pages(load(root), force)
    return written


def init(root: Path, package: str = "", force: bool = False, say=print) -> List[str]:
    """Write the example repository under ``root``; returns the files written. Existing files are never overwritten
    unless ``force`` is set."""
    root = Path(root).resolve()
    package = python_name(package or root.name)
    template = load_template()
    contents = files_for(package, template)
    written, skipped = [], []
    for rel, text in contents.items():
        path = root / rel
        if path.exists() and not force:
            skipped.append(rel)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(rel)
    config = from_mapping({"package": package, "layers": ["core"], "structure_dir": DEFAULT_STRUCTURE_DIR}, root)
    write_pages(config, force)
    for rel in skipped:
        say(f"Kept the {rel} that was there.")
    return written
