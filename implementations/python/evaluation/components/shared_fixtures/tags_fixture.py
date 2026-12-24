"""Runs an arm of the two tag solutions on a case, whose tag table and standards are plain data."""
from esoi.understanding.risk_tags.interface import Found
from esoi.understanding.spec_search.standards_nav import Standard, Tag


def table_of(rows):
    return {name: Tag(name, "", "", (), tuple(row.get("measures", ())), tuple(row.get("settings", ())), tuple(row.get("applies_when", ()))) for name, row in rows.items()}


def finder(find):
    def run(kind, args):
        return {"found": {one.tag: one.because for one in find(args["specifications"], args["files"], table_of(args["table"]))}}
    return run


def applyer(apply):
    def run(kind, args):
        standards = [Standard(name, f"{name}.md", name, tuple(tags), (), "a rule") for name, tags in args["standards"].items()]
        called = apply([Found(tag, "shown") for tag in args["found"]], table_of(args["table"]), standards)
        return {"rules": {standard.id: because.split(": ")[0].removeprefix("the tag ") for standard, because in called.rules},
                "settings": [list(one) for one in called.settings], "measures": list(called.measures)}
    return run
