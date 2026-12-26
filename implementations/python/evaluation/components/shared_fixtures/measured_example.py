"""The example of ``esoi init --example`` after somebody has measured it, for the evaluation cases and tests of what comes after measuring: a selected implementation the package ships (``live`` in the harness), a rival
(``shout``) kept as an arm of its own, and a recorded result for each. ``esoi init --example`` itself records nothing, so a new project claims no result it has not seen."""
import subprocess
from pathlib import Path

from esoi.optimization.leaderboard import case_identity
from esoi.standards.the_standard import scaffold
from esoi.structure.intent_registry import config, tables
from esoi.structure.structure_check import check

#: The columns of a results log from before ``balanced`` and ``sample``, so the tests also hold for a log of that age.
RESULT_COLUMNS = "date,component,impl,cases,passed,dev,heldout,model_calls,tokens_in,tokens_out,cost_usd,seconds,git_sha,cases_sha,model,details".split(",")
COMPONENT, SOLUTION = scaffold.COMPONENT, scaffold.SOLUTION
python_name = scaffold.python_name

STANDARD = '''@implementation("greet-a-person", "greet")
def standard_greeting(name: str) -> str:
    """The standard greeting. The project default is the solution's `selected` in the specifications, not a copy here."""
    return f"Hello, {name}!"
'''
LIVE = '''"""CURRENT: the live greeting function, called through the harness."""
from {package}.greet import greet


def build(meter):
    def run(kind, args):
        return {{"text": greet(args["name"])}}
    return run
'''
SHOUT = '''"""ALTERNATIVE: shouts the greeting in capitals, a rival the live function is measured against."""


def build(meter):
    def run(kind, args):
        return {"text": f"HELLO, {args['name'].upper()}!"}
    return run
'''
CASES = ('[{"id": "G-1", "kind": "greet", "area": "form", "args": {"name": "Ada"}, "expect": {"max_len": 20}},\n'
         ' {"id": "G-2", "kind": "greet", "area": "form", "args": {"name": "Grace"}, "expect": {"eq": {"text": "Hello, Grace!"}}}]\n')
WORDS = {"greet": ("Package function", "Formats the name into the standard greeting.", "Simple and matches the house style.", "Only one language."),
         "live": ("Live arm", "Calls the package function through the harness so the measured code is the shipped code.", "Measures what ships.", "Adds nothing of its own."),
         "shout": ("Shouting baseline", "Upper-cases the whole greeting, a floor someone might plausibly ship.", "Trivial to write.", "Breaks the standard form.")}


def edit(path, change):
    rows, columns = tables.read_csv(path), tables.read_header(path)
    tables.write_csv(path, columns, change(rows) or rows)


def init(root, package="", force=False, say=print):
    """``scaffold.init``, then the measured example in place of the one nothing has measured (left alone when the folder already held a project)."""
    root = Path(root).resolve()
    held = (root / "esoi.toml").is_file()
    written = scaffold.init(root, package, force, say)
    return written if held and not force else measure(root, written)


def measure(root, written=()):
    """Turn the example ``esoi init --example`` wrote under ``root`` into the measured one."""
    root = Path(root).resolve()
    cfg = config.load(root)
    code = root / cfg.package / "greet.py"
    text = code.read_text(encoding="utf-8")
    code.write_text(text[:text.index('@implementation("greet-a-person", "plain")')] + STANDARD, encoding="utf-8")
    impls = cfg.evaluation / COMPONENT / "impls"
    impls.mkdir()
    (impls / "__init__.py").write_text("", encoding="utf-8")
    (impls / "live.py").write_text(LIVE.format(package=cfg.package), encoding="utf-8")
    (impls / "shout.py").write_text(SHOUT, encoding="utf-8")
    (cfg.evaluation / COMPONENT / "cases.json").write_text(CASES, encoding="utf-8")
    places = {"greet": f"{cfg.package}/greet.py", "live": f"{cfg.evaluation_dir}/{COMPONENT}/impls/live.py", "shout": f"{cfg.evaluation_dir}/{COMPONENT}/impls/shout.py"}

    def solutions(rows):
        next(r for r in rows if r["solution_id"] == SOLUTION).update(implementations=";".join(places.values()), selected=places["greet"])

    def implementations(rows):
        mine = [{**dict.fromkeys(rows[0], ""), "implementation_id": f"{SOLUTION}:{name}", "solution_id": SOLUTION, "artifacts": place,
                 **dict(zip(("name", "description", "advantages", "disadvantages"), WORDS[name]))} for name, place in places.items()]
        return mine + [r for r in rows if r["solution_id"] != SOLUTION]

    def metrics(rows):
        next(r for r in rows if r["metric_id"] == "greeting-pass-rate").update(command=f"esoi run {COMPONENT} --impl live")
    edit(cfg.structure / "solutions.csv", solutions)
    edit(cfg.structure / "implementations.csv", implementations)
    edit(cfg.structure / "metrics.csv", metrics)
    base = {**dict.fromkeys(RESULT_COLUMNS, ""), "date": "2026-01-01", "component": COMPONENT, "heldout": "0/0", "model_calls": "0", "tokens_in": "0", "tokens_out": "0", "cost_usd": "0.0",
            "seconds": "0.0", "git_sha": "scaffold", "cases_sha": case_identity.cases_digest(COMPONENT, cfg.evaluation), "model": "none", "cases": "2"}
    tables.write_csv(cfg.results_path, RESULT_COLUMNS, [dict(base, impl="live", passed="2", dev="2/2"), dict(base, impl="shout", passed="1", dev="1/2")])
    check.write_docs(cfg, say=lambda text: None)
    return [*written, *(f"{cfg.evaluation_dir}/{COMPONENT}/impls/{name}" for name in ("__init__.py", "live.py", "shout.py"))]


def commit(root):
    """Commit everything in the folder, a git repository or not yet one; the short id of the commit."""
    def git(*args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=root, check=True, capture_output=True, text=True).stdout.strip()
    git("init", "-q")
    git("add", "-A")
    git("commit", "-q", "--allow-empty", "-m", "measured")
    return git("rev-parse", "--short", "HEAD")


def under_git(root):
    """Commit the project and make its results those of that commit. The example's own rows name no commit, so nobody can say whether the code is the one they measured; after this they are current."""
    results = config.load(Path(root)).results_path
    named = commit(root)
    results.write_text(results.read_text(encoding="utf-8").replace("scaffold", named), encoding="utf-8")
