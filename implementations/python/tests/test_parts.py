"""The specification of every function and class, read from its docstring and code (``esoi parts``)."""
import json

from esoi.structure.intent_registry import registry
from esoi.structure.intent_registry.specify_from_code import parts


def test_the_first_sentence_is_the_one_liner():
    assert parts.first_sentence("Plan the week, e.g. from goals. More.\n\nRest.") == "Plan the week, e.g. from goals."
    assert parts.first_sentence("Version 1.2 of\n  the plan") == "Version 1.2 of the plan"
    assert parts.first_sentence(None) == ""


def test_what_a_part_is_for_uses_and_serves_is_read_and_nothing_is_written(cfg):
    folder = cfg.root / "demo"
    (folder / "tools.py").write_text('def clean(name: str) -> str:\n    """Take the spaces around a name away."""\n    return name.strip()\n\n\nclass Bare:\n    pass\n')
    (folder / "one.py").write_text("from demo.tools import clean\nfrom demo import tools\n\n\ndef first(name):\n    return clean(name), tools.Bare()\n")
    before = sorted(p.name for p in cfg.root.rglob("*"))
    loaded = registry.load(cfg)
    found = {p.name: p for p in parts.read(cfg, loaded)}
    clean = found["clean"]
    assert (clean.purpose, clean.takes, clean.gives, clean.used_by) == ("Take the spaces around a name away.", "name: str", "str", 1)
    assert found["Bare"].used_by == 1 and found["Bare"].lacks.startswith("a purpose") and not clean.lacks
    assert found["first"].uses == ["demo.tools.Bare", "demo.tools.clean"]
    lines = []
    assert parts.run_cli(cfg, loaded, "tools.py", say=lines.append) == 0
    assert any(line.startswith("clean: Take the spaces") for line in lines) and any("Worth most next" in line for line in lines)
    assert parts.run_cli(cfg, loaded, "clean", as_json=True, say=lines.append) == 0 and json.loads(lines[-1])[0]["name"] == "clean"
    assert parts.run_cli(cfg, loaded, "nowhere", say=lines.append) == 2
    assert before == sorted(p.name for p in cfg.root.rglob("*"))


def test_a_part_many_solutions_use_and_that_keeps_changing_is_offered_as_a_solution_and_the_most_used_comes_first():
    def part(name, **more):
        return parts.Part(**{**dict(name=name, file="a.py", line=1, purpose="Do it.", takes="", gives="", solution="s"), **more})
    shared, raised, quiet = part("shared", used_by=9, solutions_using=4, changes=5), part("raised", raised=True, used_by=9, solutions_using=4, changes=5), part("quiet", used_by=9, solutions_using=4)
    bare = part("bare", purpose="", used_by=1)
    assert [p.name for p in parts.worth_next([bare, quiet, raised, shared])] == ["shared", "bare"]
