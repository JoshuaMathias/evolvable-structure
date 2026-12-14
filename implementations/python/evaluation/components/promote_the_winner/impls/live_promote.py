"""CURRENT: the live promotion, ``esoi.optimization.promote_the_winner.promote.propose`` and ``esoi.optimization.promote_the_winner.promote.run_cli``, over synthetic results tables and
specifications in a temporary folder. Zero model calls."""
import tempfile
from pathlib import Path

from shared_fixtures.interface import harness_fixture
from esoi.optimization.promote_the_winner.interface import promote_apply, propose
from esoi.structure.intent_registry import registry as registry_module, tables
from esoi.structure.intent_registry.config import Config

SOLUTION = "mini-solution"


def world(root, args):
    """Write the specifications and the results log of one case; returns (config, loaded registry)."""
    harness_fixture.write_results(root / "results.csv", args["rows"])
    selection = ""
    if args.get("table_default"):
        (root / "table.py").write_text('SELECTION = {"mini-solution": {"default": "a", "implementations": {"a": "collections:Counter", '
                                       '"b": "collections:OrderedDict"}}}\n')
        selection = "table.py:SELECTION"
    config = Config(root=root, results="results.csv", structure_dir="specs", evaluation_dir="evaluation/components",
                    selection=selection, switching=args.get("switching", {}))
    selected = args["selected"]
    command = f"esoi run mini --impl {args.get('arm', selected.split('/')[-1].removesuffix('.py').split(':')[-1])}"
    (root / "specs").mkdir()
    tables.write_csv(root / "specs" / "solutions.csv", ["solution_id", "selected", "selected_by", "metric_ids",
                                                       "implementations", "promotion"],
                     [{"solution_id": SOLUTION, "selected": selected, "selected_by": "the only one so far", "metric_ids": "m",
                       "implementations": "a;b", "promotion": args.get("promotion", "")}])
    tables.write_csv(root / "specs" / "metrics.csv", ["metric_id", "command"], [{"metric_id": "m", "command": command}])
    tables.write_csv(root / "specs" / "implementations.csv", ["implementation_id", "solution_id", "filepath"],
                     args.get("records", []))
    return config, registry_module.load(config)


def stale_for(args):
    stale = set(args.get("stale", []))
    return lambda config, component, row, strict: "uncommitted code" if row["impl"] in stale else ""


def decide(args):
    with tempfile.TemporaryDirectory(prefix="esoi_promote_") as tmp:
        config, loaded = world(Path(tmp), args)
        found = propose(config, loaded, today="2026-10-18", stale=stale_for(args))
        command = tables.read_csv(Path(tmp) / "specs" / "metrics.csv")[0]["command"]   # promotion never rewrites it
    if not found:
        return {"count": 0, "status": "none"}
    first = found[0]
    return {"count": len(found), "status": first.status, "winner": first.winner, "selected": first.selected,
            "command": command, "reason": first.reason, "text": first.reason}


def apply(args):
    with tempfile.TemporaryDirectory(prefix="esoi_promote_") as tmp:
        config, loaded = world(Path(tmp), args)
        for proposal in propose(config, loaded, today="2026-10-18", stale=stale_for(args)):
            if proposal.status == "promote":
                promote_apply(config, loaded, proposal)
        solution = tables.read_csv(Path(tmp) / "specs" / "solutions.csv")[0]
        command = tables.read_csv(Path(tmp) / "specs" / "metrics.csv")[0]["command"]
    evidence = all(word in solution["selected_by"] for word in ("2026-10-18", "cases_sha x", "abc1234"))
    return {"applied": solution["selected"] != args["selected"], "selected": solution["selected"], "command": command,
            "evidence": evidence}


def build(meter):
    def run(kind, args):
        return {"decide": decide, "apply": apply}[kind](args)
    return run
