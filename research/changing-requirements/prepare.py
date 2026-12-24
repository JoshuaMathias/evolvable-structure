"""Prepare a run: ``python prepare.py BENCH PROBLEMS RUN ARMS PROBLEM...`` writes the task of every arm, problem and checkpoint with the benchmark's own templates into RUN, makes the work folders and the
command that keeps a snapshot, and prints the programs in an order drawn by lot. Run it with the Python of the benchmark's runner. ARMS is any of A (just-solve), B (anti_slop) and C (just-solve and ESOI)."""
import json
import random
import shutil
import sys
from pathlib import Path

import yaml
from slop_code.common.render import render_prompt

PROMPTS = {"A": "just-solve", "B": "anti_slop", "C": "just-solve"}
SNAP = """# keep the program as it is after a checkpoint, without its virtual environment
set -e
mkdir -p {run}/built/$1/$2/checkpoint_$3/snapshot
rsync -a --exclude .venv --exclude venv --exclude __pycache__ --exclude .git --exclude .pytest_cache {run}/work/$1/$2/ {run}/built/$1/$2/checkpoint_$3/snapshot/
"""


def main(bench, problems, run, arms, names):
    out = []
    for name in names:
        spec = yaml.safe_load((problems / name / "config.yaml").read_text(encoding="utf-8"))
        for arm in arms:
            template = (bench / f"configs/prompts/{PROMPTS[arm]}.jinja").read_text(encoding="utf-8")
            work = run / "work" / arm / name
            work.mkdir(parents=True, exist_ok=True)
            for asset in (spec.get("static_assets") or {}).values():
                source = problems / name / asset["path"]
                (shutil.copytree if source.is_dir() else shutil.copy)(source, work / asset["path"], **({"dirs_exist_ok": True} if source.is_dir() else {}))
            (run / "tasks" / arm).mkdir(parents=True, exist_ok=True)
            for n in range(1, len(spec["checkpoints"]) + 1):
                text = render_prompt(spec_text=(problems / name / f"checkpoint_{n}.md").read_text(encoding="utf-8"), context={"is_continuation": n > 1}, prompt_template=template,
                                     entry_file=f"{spec['entry_file']}.py", entry_command=f"python {spec['entry_file']}.py")
                (run / "tasks" / arm / f"{name}-{n}.md").write_text(text, encoding="utf-8")
            out.append({"arm": arm, "problem": name, "from": 1, "to": len(spec["checkpoints"])})
    (run / "unused").mkdir(exist_ok=True)
    (run / "snap.sh").write_text(SNAP.format(run=run), encoding="utf-8")
    random.Random(20261224).shuffle(out)
    print(json.dumps(out))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:4]), sys.argv[4], sys.argv[5:])
