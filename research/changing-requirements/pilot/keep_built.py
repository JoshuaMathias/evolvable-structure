"""Keep what the checks found: ``python keep_built.py FOUND.json [...]`` adds results of ``check_programs.py`` to ``built.json``, without what the programs answered."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def keep(paths):
    path = HERE / "built.json"
    held = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    for name in paths:
        for arm, programs in json.loads(Path(name).read_text(encoding="utf-8")).items():
            for program, rows in programs.items():
                held.setdefault(arm, {})[program] = [{**row, "failed": {kind: [{"name": one["name"]} for one in lost] for kind, lost in row["failed"].items()}} for row in rows]
    path.write_text(json.dumps(held, indent=1, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    keep(sys.argv[1:])
