"""CURRENT: the live reader, ``esoi.structure.intent_registry.template_sync.template`` (``parse``, ``render_template_csv`` and ``stale_against_source``),
and the carrying of existing specifications across a renamed or added field, ``esoi.structure.intent_registry.fields.rename_folder``, over a specification
file written to a temporary folder. Zero model calls."""
import tempfile
from pathlib import Path

from esoi.structure.intent_registry import fields
from esoi.structure.intent_registry.tables import read_csv, read_header, write_csv
from esoi.structure.intent_registry.template_sync import template
from esoi.structure.intent_registry.config import Config


def keys_of(rows):
    out = {}
    for row in rows:
        if row["group"] == "meta":
            continue
        out.setdefault(row["entity"], {"required": [], "interface": []})
        out[row["entity"]]["required" if row["group"] == "specify" else "interface"].append(row["field_key"])
    return out


def carry(args):
    """Carry one specification file across the changes of ``renames`` (``[[old, new]]``, an empty old adding the column empty), the way
    ``esoi fields rename --apply`` does it: the header and the rows after, and how many files a second run would change."""
    name = args.get("file", "problems.csv")
    renames = {name: [tuple(pair) for pair in args["renames"]]}
    order = {fields.FILE_ENTITY[name]: [{"field_key": key, "group": "specify"} for key in args["order"]]}
    with tempfile.TemporaryDirectory(prefix="esoi_carry_") as tmp:
        path = Path(tmp) / name
        write_csv(path, args["header"], args["rows"])
        first = fields.rename_folder(Path(tmp), renames, order, apply=True)
        header, rows = read_header(path), read_csv(path)
        again = fields.rename_folder(Path(tmp), renames, order, apply=True)
    return {"header": header, "rows": rows, "changed": len(first), "again": len(again)}


def build(meter):
    def read(kind, args):
        if kind == "carry":
            return carry(args)
        rows, notes = template.parse(args["text"])
        if kind == "parse":
            return {"keys": keys_of(rows), "text": " | ".join(notes)}
        with tempfile.TemporaryDirectory(prefix="esoi_tpl_") as tmp:
            source = Path(tmp) / "SKILL.md"
            source.write_text(args["text"])
            config = Config(root=Path(tmp), template_source="SKILL.md")
            config.structure.mkdir(parents=True)
            committed = template.render_template_csv(rows)
            if args.get("committed") == "edited":
                committed = committed.replace("problem,", "problem_x,", 1)
            template.template_csv_path(config).write_text(committed)
            return {"stale": bool(template.stale_against_source(config))}
    return read
