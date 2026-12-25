"""The command line of the one-line check: ``python -m esoi.runtime.assemble_by_name.entry_cli [root] [--readme [--installed]] [--gate]``."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, Optional, Sequence

from esoi.runtime.assemble_by_name.entry_check import check_entries
from esoi.runtime.assemble_by_name.entry_outcome import ANSWERING, OUTCOMES
from esoi.runtime.assemble_by_name.readme_example import readme_check, run_block


def parser() -> argparse.ArgumentParser:
    """The argument parser of the one-line check."""
    ap = argparse.ArgumentParser(prog="esoi.runtime.assemble_by_name.entry_cli", description="One line for any solution or intent: check that each runs.")
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--readme", action="store_true", help="Run the README's first example that calls <package>.run (rule S37)")
    ap.add_argument("--installed", action="store_true", help="With --readme: build the wheel, install it in a temporary venv, run it there")
    ap.add_argument("--readme-block", default="", help="Run the doctest block in this file (used by the installed stage)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--workers", type=int, default=None, help="Worker processes (default: ESOI_ENTRY_WORKERS, else min(4, cpu count)); 1 is one process")
    ap.add_argument("--only", default="", help="Check only these ids (comma separated); used by the workers")
    ap.add_argument("--among", default="", help="Check only these ids (comma separated), in as many processes as it takes; ID=SECONDS says how long one took the last time")
    ap.add_argument("--trace", action="store_true", help="With --json: say what each id rests on (Python 3.12 or later), as {\"rows\": [...], \"loading\": {...}}")
    ap.add_argument("--gate", action="store_true", help="Exit 1 unless every id answers (ok, pending-key, pending-install or pending-network)")
    return ap


def named(ids: str) -> Optional[list]:
    """The ids of a comma separated list; None when none is given, which means all."""
    return [one for one in ids.split(",") if one] or None


def timed(ids: str) -> Optional[Dict[str, float]]:
    """The ids of a comma separated list, each with the seconds after its ``=`` (0 when none are given); None when no id is given."""
    pairs = [one.partition("=") for one in ids.split(",") if one]
    return {name: float(seconds or 0) for name, _, seconds in pairs} or None


def print_rows(rows: list) -> None:
    """The text report: one line per id, then the summary."""
    for r in rows:
        print(f"{r['outcome']:16s} {r['level']:8s} {r['id']} ({r['kind'] or 'no kind'}): {r['detail']}")
    answering = sum(r["outcome"] in ANSWERING for r in rows)
    counts = ", ".join(f"{o} {sum(r['outcome'] == o for r in rows)}" for o in OUTCOMES if any(r["outcome"] == o for r in rows))
    print(f"Summary: {answering} of {len(rows)} ids answer ({counts}); share {round(answering / (len(rows) or 1), 3)}")


def readme_main(args: argparse.Namespace, root: Path) -> int:
    """``--readme``: check the README example and print the result."""
    found = readme_check(root, installed=args.installed, trace=args.trace)
    if args.json:
        print(json.dumps(found))
    else:
        print("\n".join(found["problems"] + found["pending"]) or "README: ok")
    return 1 if (args.gate and found["problems"]) else 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parser().parse_args(argv)
    if args.readme_block:
        found = run_block(Path(args.readme_block).read_text(encoding="utf-8"))
        print(json.dumps(found))
        return 1 if found["problems"] else 0
    root = Path(args.root).resolve()
    if args.readme:
        return readme_main(args, root)
    trace: Optional[dict] = {} if args.trace else None
    rows = check_entries(root, args.workers, named(args.only), timed(args.among), trace)
    if args.json:
        print(json.dumps(rows if trace is None else {"rows": rows, "loading": trace}, default=str))
    else:
        print_rows(rows)
    return 1 if args.gate and any(r["outcome"] not in ANSWERING for r in rows) else 0


if __name__ == "__main__":   # run through the imported module, so its classes are the ones the entries raise
    import sys
    from esoi.runtime.assemble_by_name import entry_cli
    sys.exit(entry_cli.main())
