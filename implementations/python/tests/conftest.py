"""Shared test fixtures: a scaffolded repository that passes every rule."""
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation" / "components"))
from esoi.structure.intent_registry import config
from shared_fixtures import measured_example as scaffold

TEMPLATE_REPO = {}


def pytest_addoption(parser):
    parser.addoption("--stories", type=int, default=0, help="Play this many long random stories (test_stories.py)")
    parser.addoption("--stories-from", type=int, default=0, help="The seed of the first one, to play the same again")
    parser.addoption("--tables", type=int, default=5, help="how many random tables tests/test_comparisons_agree.py tries (5; at least 1000 after a change of how results are compared)")
    parser.addoption("--first-table", type=int, default=0, help="the number of the first of them (0); the same number is always the same table")


def pytest_generate_tests(metafunc):
    """The random tables, five to a test, so that several processes share them."""
    if "tables" in metafunc.fixturenames:
        first = metafunc.config.getoption("--first-table")
        every = range(first, first + metafunc.config.getoption("--tables"))
        metafunc.parametrize("tables", [every[at:at + 5] for at in range(0, len(every), 5)], ids=lambda some: f"{some[0]}-{some[-1]}")


@pytest.fixture(autouse=True)
def own_output_store(tmp_path_factory, monkeypatch):
    """Each test keeps its outputs in a store of its own, never the ``.esoi_cache`` of the folder pytest runs in: a kept output there answers the next run
    without calling the part, so a test that counts calls would pass once and fail ever after."""
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path_factory.mktemp("outputs")))


@pytest.fixture(autouse=True, scope="module")
def no_packages_left_registered(tmp_path_factory):
    """A package a test file made in a temporary folder is forgotten when that file ends. On 2027-01-01 four left behind by other files declared
    ``greet-a-person`` too, and a test that ran after them could no longer tell which one was meant."""
    from esoi.runtime.implementation_selection import selection_registry
    before = set(selection_registry.REGISTRY)
    yield
    temporary = str(tmp_path_factory.getbasetemp().resolve())
    sys.path[:] = [entry for entry in sys.path if not str(Path(entry or ".").resolve()).startswith(temporary)]
    made = {name.split(".")[0] for name, module in list(sys.modules.items())
            if getattr(module, "__file__", None) and str(Path(module.__file__).resolve()).startswith(temporary)}
    for key in [k for k in selection_registry.REGISTRY if k not in before and k[0].split(".")[0] in made]:
        selection_registry.REGISTRY.pop(key)
    for scope in [s for s in selection_registry.PROJECTS if s.split(".")[0] in made]:
        selection_registry.PROJECTS.pop(scope)
    for name in [n for n in sys.modules if n.split(".")[0] in made]:
        sys.modules.pop(name)


@pytest.fixture(autouse=True)
def run_by_a_person(monkeypatch):
    """The tests say the same whether a person or an AI agent runs them: the variables an agent sets are taken away, and a test of them sets its own."""
    from esoi.structure.intent_registry.who_writes import AGENT_VARIABLES
    for name in AGENT_VARIABLES:
        monkeypatch.delenv(name, raising=False)


@pytest.fixture(autouse=True)
def adopted_finder(request):
    """Adopt the test double finder for every test; a test of the hook itself asks for ``no_finder`` to release it."""
    from esoi.understanding.find_applicable_solution import find_applicable
    from finder_double import finder
    find_applicable.adopt(None if "no_finder" in request.keywords else finder)
    yield
    find_applicable.adopt(None)


def fill_top_intent(root):
    """The scaffold leaves the top intent and the top solution to the project; the fixture writes the stand-in project's own."""
    from esoi.structure.intent_registry import tables
    folder = Path(root) / "esoi"

    def edit(name, change):
        rows, cols = tables.read_csv(folder / name), tables.read_header(folder / name)
        for row in rows:
            change(row)
        tables.write_csv(folder / name, cols + [k for k in (rows[0] if rows else {}) if k not in cols], rows)   # a column the change adds

    edit("intent.csv", lambda r: r.update(name="Consistent greetings", vision_statement="Every person is greeted by their own name.", implements="@life-design/greet-people",
                                         solution_coherence="Greetings sent (project-purpose) is the purpose, greet-a-person does the greeting, and project-structure records how."))
    edit("solutions.csv", lambda r: r["solution_id"] == "project-purpose" and r.update(
        name="Greetings sent", description="Every greeting the project sends is the one it meant to send.",
        purpose="Greet people for this project.", approach="Send each greeting through the one greeting function.",
        out_of_scope="Anything that is not a greeting.", tags='[{"tag": "greetings", "risk_ids": ["greeting-by-hand"]}]',
        milestones="1. Share of greetings in the standard form: 100%.", knowledge="The house style for greetings.",
        measures_of_success="The greeting cases pass.", problem_ids="greeting-by-hand", ideal_ids="consistent-greeting",
        metric_ids="purpose-met"))
    edit("implementations.csv", lambda r: r["implementation_id"] == "project-purpose:the-project" and r.update(
        name="The project", description="The greeting function and the structure that records and checks it.",
        advantages="One place to start.", disadvantages="Nothing rival has been compared."))
    edit("problems.csv", lambda r: r["problem_id"] == "greeting-by-hand" and r.update(
        solution_ids=r["solution_ids"] + ";project-purpose", context="2026-12-01 (a person greeted): \"My name was spelled wrong in the greeting.\""))
    path = folder / "metrics.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    if not any(r["metric_id"] == "purpose-met" for r in rows):
        rows.append({**{col: "" for col in cols}, "metric_id": "purpose-met", "measuring_solution_ids": "measure-purpose-met",
                     "formula": "[(Purpose met, 1)]", "cascading_conditionals": "whole [sample=full | real=yes | gate=all-pass | tier=1]", "solution_ids": "project-purpose",
                     "cascading_conditionals_instruction": '{"whole": "A reviewer reads the greetings the project sends."}'})
    tables.write_csv(path, cols, rows)
    solutions_path = folder / "solutions.csv"
    solutions, solution_cols = tables.read_csv(solutions_path), tables.read_header(solutions_path)
    if not any(r["solution_id"] == "measure-purpose-met" for r in solutions):
        solutions.append({**{col: "" for col in solution_cols}, "solution_id": "measure-purpose-met", "name": "Purpose met",
                          "purpose": "Ensure the greetings the project sends are the ones it meant to send.",
                          "limitations": "It is reviewed by hand, so it sees only what the reviewer looks at.",
                          "description": "A reviewer reads the greetings the project sends and says whether each is the one it meant to send.",
                          "approach": "Read each greeting against the purpose it was sent for and record whether it is the one that was meant.",
                          "measures_of_success": "Every greeting sampled is marked as the one meant or not.", "milestones": "greetings-reviewed",
                          "milestones_sentence": '{"greetings-reviewed": "A sample of the greetings sent has been read and marked."}'})
        tables.write_csv(solutions_path, solution_cols, solutions)
    from esoi.structure.structure_check import check
    check.write_docs(config.load(root), say=lambda text: None)


@pytest.fixture
def repo(tmp_path_factory):
    """A fresh copy of the scaffolded example repository (built once per session)."""
    if "root" not in TEMPLATE_REPO:
        root = tmp_path_factory.mktemp("scaffold") / "demo"
        root.mkdir()
        scaffold.init(root, "demo", say=lambda text: None)
        fill_top_intent(root)
        TEMPLATE_REPO["root"] = root
    copy = tmp_path_factory.mktemp("case") / "demo"
    shutil.copytree(TEMPLATE_REPO["root"], copy)
    forget_demo_package(copy)      # what a test without this fixture left behind
    yield copy
    forget_demo_package(copy)


def forget_demo_package(root):
    """Each copy of the example repository is a package named ``demo`` at a different path. A command run in one (``records sync``)
    imports it and registers its solutions; left behind, the next copy would find this copy's ``demo`` modules and registry entries
    instead of its own, and fail with a missing module."""
    from esoi.runtime.implementation_selection import selection_registry
    for name in [n for n in sys.modules if n.split(".")[0] in ("demo", "greet_a_person")]:    # from any folder: what is registered is forgotten for all
        sys.modules.pop(name)
    sys.path[:] = [entry for entry in sys.path if not str(entry).startswith(str(root))    # or the next copy would import this one's code
                   and not any((folder / "demo" / "greet.py").is_file() for folder in (Path(entry or "."), *Path(entry or ".").parents[:2]))]
    for key in [k for k in selection_registry.REGISTRY if k[0] == "demo"]:
        selection_registry.REGISTRY.pop(key)
    selection_registry.PROJECTS.clear()


@pytest.fixture
def cfg(repo):
    return config.load(repo)
