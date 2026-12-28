"""CURRENT: the live checker, ``esoi.structure.structure_check.check.check`` (rules S10, S16, S20), run over a synthetic fixture repository, in
strict mode when the case says so; and the run guards that decide whether a measurement is run at all: the ceiling that declines a run
that cannot beat a perfect result already held (``RUN-CEILING``) and the call budget that stops a run at its limit (``RUN-BUDGET``),
each over a mini component in a temporary git repository. Zero model calls."""
import contextlib
import importlib
import io
import subprocess

from shared_fixtures.interface import harness_fixture, repo_fixture

from esoi.optimization.measurement_harness.interface import record_result, run_component
from esoi.optimization.when_metrics_are_run.interface import BudgetExceeded, ceiling_reason, paid_reason
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
from esoi.structure.structure_check.interface import check_all  # noqa: F401  (the live code this arm measures, through the fixture)


def verdict(problems):
    """The checker's answer shape: exit 1 with the problem lines, or exit 0 with none."""
    return {"exit": 1 if problems else 0, "problems": problems}


def decline(args):
    """Whether the ceiling declines to run the paid arm ``spender``: ``recorded`` are the earlier perfect or imperfect results of ``good``
    (``passed`` of 3 cases, ``cost``), ``balance`` the metric's weights when it has any. A refused run is reported as ``RUN-CEILING``."""
    with harness_fixture.mini_component() as (config, name):
        spender = config.evaluation / name / "impls" / "spender.py"
        spender.write_text("PAID = True\n" + spender.read_text())
        for step in (("add", "-A"), ("commit", "-q", "-m", "the spender is paid")):   # a result is current only when recorded on committed code
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *step], cwd=config.root, capture_output=True, check=True)
        if args.get("balance"):
            config.balance = {name: args["balance"]}
        for earlier in args.get("recorded", []):
            summary = dict(component=name, impl=earlier.get("impl", "good"), cases=3, passed=earlier.get("passed", 3), model_calls=0, tokens_in=0,
                           tokens_out=0, cli_reported_cost_usd=earlier.get("cost", 0.0), seconds=earlier.get("seconds", 0.1))
            record_result(summary, config, date="2026-10-16")
        if args.get("change_cases"):   # the recorded result no longer says anything about the cases now on disk
            cases = config.evaluation / name / "cases.json"
            cases.write_text(cases.read_text() + " ")
        reason = ceiling_reason(config, name, "spender", "", paid_reason(config, name, "spender", None), stale_reason)
    return verdict([f"RUN-CEILING {reason}"] if reason else [])


def spend(args):
    """Run the metering arm ``spender`` (one model call per case, three cases) with ``max_calls``: a run that reaches the limit is stopped
    and reported as ``RUN-BUDGET``; a run within it completes and may never have made more calls than the limit."""
    with harness_fixture.mini_component() as (config, name):
        score = importlib.import_module(f"{name}.score")
        limit = args["max_calls"]
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                summary, _ = run_component(name, score.score_case, ["--impl", "spender", "--keep-going", "the limit is what is measured", "--force", "run-past-unsolved-failures: a fixture", "--max-calls", str(limit)], config)
        except BudgetExceeded as error:
            return verdict([f"RUN-BUDGET stopped at the limit of {limit} calls: {error}"])
    if summary["model_calls"] > limit:
        return verdict([f"RUN-BUDGET spent {summary['model_calls']} calls over the limit of {limit}"])
    return verdict([])


def build(meter):
    def run(kind, args):
        if kind == "decline":
            return decline(args)
        if kind == "spend":
            return spend(args)
        return repo_fixture.report(repo_fixture.fresh_repo(args.get("edits", [])), args.get("strict", False))
    return run
