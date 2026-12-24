"""The settings of a solution are found from its declaration, what it specializes, its tags and its code, so nobody has to know them."""
import importlib
import sys

import pytest

from esoi.runtime.assemble_by_name import entry
from esoi.runtime.assemble_by_name.interface import Assembler
from esoi.runtime.implementation_selection import selection_cascade, selection_registry, settings

CODE = '''
import datetime
import os.path
import random
import time
from pathlib import Path
from esoi import implementation, solution

def helper(path):
    return Path(path).read_text()

@solution("general", keep="never")
def general(x): ...

@solution("careful", keep="always")
def careful(x): ...
@implementation("careful", "one")
def careful_one(x): return time.time()

@solution("relaxed", keep="always")
def relaxed(x): ...

@solution("special")
def special(x): ...
@implementation("special", "one")
def special_one(x): return x

@solution("both")
def both(x): ...
@implementation("both", "one")
def both_one(x): return x

@solution("tagged")
def tagged(x): ...
@implementation("tagged", "one")
def tagged_one(x): return x

@solution("reads")
def reads(x): ...
@implementation("reads", "one")
def reads_one(x): return helper(x)

@solution("reads-relaxed")
def reads_relaxed(x): ...
@implementation("reads-relaxed", "one")
def reads_relaxed_one(x): return helper(x)

@solution("dated")
def dated(x): ...
@implementation("dated", "one")
def dated_one(x): return datetime.date.today()

@solution("pure")
def pure(x): ...
@implementation("pure", "one")
def pure_one(x):
    """Reads no file; says today and open only in words."""
    time.sleep(0)
    return os.path.join("a", x)

@solution("seeded")
def seeded(x): ...
@implementation("seeded", "one")
def seeded_one(x): return (random.Random(x).random(), x.size if hasattr(x, "size") else 0)

@solution("unseeded")
def unseeded(x): ...
@implementation("unseeded", "one")
def unseeded_one(x): return random.Random().random()

@solution("caller")
def caller(x): ...
@implementation("caller", "one")
def caller_one(x): return reads(x)
'''
NAMES = ("both", "careful", "special", "tagged", "reads", "reads-relaxed", "dated", "pure", "seeded", "unseeded", "caller")


@pytest.fixture
def project(tmp_path, monkeypatch):
    base = {"special": "general", "both": "relaxed;general", "reads-relaxed": "relaxed"}
    (tmp_path / "esoi" / "standards").mkdir(parents=True)
    (tmp_path / "esoi.toml").write_text('package = "settingspkg"\n')
    (tmp_path / "esoi/intent.csv").write_text("intent_id,name\nsettingspkg,S\n")
    (tmp_path / "esoi/standards/tags.csv").write_text("tag,meaning,settings\noutside-world,It asks something outside,keep=never\n")
    (tmp_path / "esoi/solutions.csv").write_text("solution_id,name,selected,specializes,tags\ngeneral,G,,,\nrelaxed,R,,,\n" + "".join(f"{n},{n},one,{base.get(n, '')},{'outside-world' if n == 'tagged' else ''}\n" for n in NAMES))
    (tmp_path / "esoi/implementations.csv").write_text("implementation_id,solution_id,name,artifacts\n" + "".join(f"{n}:one,{n},one,settingspkg/code.py\n" for n in NAMES))
    (tmp_path / "settingspkg").mkdir()
    (tmp_path / "settingspkg/__init__.py").write_text("")
    (tmp_path / "settingspkg/code.py").write_text(CODE)
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    yield tmp_path, importlib.import_module("settingspkg.code")
    for name in [n for n in sys.modules if n.startswith("settingspkg")]:
        del sys.modules[name]
    for key in [k for k in selection_registry.REGISTRY if k[0] == "settingspkg"]:
        del selection_registry.REGISTRY[key]
    selection_registry.PROJECTS.pop(str(tmp_path.resolve()), None)


def found(module, name):
    return settings.setting("keep", name, "settingspkg", getattr(module, name.replace("-", "_") + "_one"))


@pytest.mark.parametrize("name, value, why", [
    ("careful", "always", "declared"), ("both", "never", "it specializes general, which declares it"), ("special", "never", "it specializes general, which declares it"), ("tagged", "never", "the tag outside-world"),
    ("reads", "never", "its code uses files (`Path(path).read_text` in helper)"), ("dated", "never", "its code uses the clock"), ("pure", "always", "the default"), ("seeded", "always", "the default"),
    ("unseeded", "never", "its code uses random numbers")])
def test_each_place_that_says_something_is_named(project, name, value, why):
    got = found(project[1], name)
    assert got.value == value and got.why.startswith(why), got


def test_a_general_solution_cannot_hide_what_the_code_does(project):
    assert found(project[1], "reads-relaxed").value == "never"


def test_an_answer_that_rests_on_a_file_follows_the_file_without_anything_declared(project):
    root, module = project
    run = entry.runner(Assembler("settingspkg", root / "settingspkg", modules=("settingspkg.code",), records=root))
    note = root / "note.txt"
    note.write_text("first")
    assert run("caller", str(note)) == "first"
    note.write_text("second")
    assert run("caller", str(note)) == "second"
    assert run("pure", "b") == run("pure", "b") and entry.LAST["reused"]


def test_an_installed_package_carries_the_same_facts_in_its_snapshot(project):
    from esoi.structure.intent_registry import config
    kept = selection_cascade.snapshot(config.load(project[0]))
    assert kept["special"]["specializes"] == "general" and kept["tagged"]["tag_settings"] == [["outside-world", "keep", "never"]]
