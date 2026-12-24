"""Whether an answer may be reused, read from the code: only when everything the code reaches is known to give the same each time."""
import importlib
import sys
import textwrap

import pytest

from esoi.runtime.implementation_selection import settings

HEAD = """
from __future__ import annotations
import ast, configparser, copy, dataclasses, datetime, functools, hashlib, importlib, io, itertools, json, linecache, logging, math, operator, os, pkgutil, random, re, smtplib, statistics, sys, time, uuid
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple
import yard
from yard import other
from yard.other import RULE, TAX

HERE = Path("x")
TABLE = {"a": 1}
LOG = logging.getLogger("yard")
WORD = re.compile("a+")

@dataclass(frozen=True)
class Week:
    days: tuple = ()
    def size(self): return len(self.days)

class Pair(NamedTuple):
    a: int
"""
OTHER = """
import time
from dataclasses import dataclass
from elsewhere import Rule as Foreign
FOREIGN = Foreign(2.0)
TAX = 1
def make(rate):
    clock = time.time
    class Bill:
        def total(self, v): return v * clock()
    return Bill
@dataclass(frozen=True)
class Rule:
    rate: float = 1.0
    def apply(self, v): return v * self.rate
@dataclass(frozen=True)
class Watch:
    def apply(self, v): return time.time()
RULE = Rule()
WATCH = (Watch(),)
def helper(v): return v + TAX
def opens(v): return open(v).read()
"""
SAME = ["return v * TAX", "return helper(v)", "return other.helper(v)", "return RULE.apply(v)", "return Week((v,)).size()", "return json.dumps(sorted({v: TABLE}))", "return math.sqrt(v)",
        "return datetime.date(2026, 1, 1).isoformat()", "return hashlib.sha256(b'a').hexdigest()", "LOG.info('x'); return v", "return WORD.findall(v)", "return v.replace('a', 'b')",
        "return re.match('a', v).group()", "return os.path.join('a', v)", "return random.Random(7).random()", "return str(HERE / v)", "return Pair(v).a", "return [TAX for x in v]",
        "return copy.deepcopy(v)", "held = {}; held.update(a=1); return held", "return getattr(v, 'upper')()", "return functools.reduce(lambda a, b: a + b, v)", "return Counter(v).most_common(1)",
        "raise ValueError(v)", "import json as j\n    return j.loads(v)", "return uuid.uuid5(uuid.NAMESPACE_DNS, v).hex", "return ast.literal_eval(v)", "return statistics.mean(v)",
        "return list(itertools.chain(v, v))", "session: smtplib.SMTP = None\n    return session"]
DIFFERS = {"return open(v).read()": "files", "return HERE.read_text()": "files", "return Path(v).exists()": "files", "return v.rename('b')": "files", "return v.replace('b')": "files",
           "return time.time()": "the clock", "return datetime.datetime.now()": "the clock", "f = datetime.date.today; return f()": "the clock", "return v.astimezone()": "the clock",
           "return time.perf_counter()": "the clock", "return random.random()": "random numbers", "return random.Random().random()": "random numbers", "return uuid.uuid4().hex": "random numbers",
           "smtplib.SMTP('h').sendmail('a', 'b', v)": "the network", "c = configparser.ConfigParser(); c.read('x.ini'); return c": "a part of Python", "return pkgutil.get_data('yard', 'x')": "a part of Python",
           "return linecache.getline('x', 1)": "a part of Python", "return globals()['TAX']": "what `globals` gives", "return importlib.import_module('yard.other').TAX": "a part of Python",
           "return sys.modules['yard.other'].TAX": "the computer", "return vars(other)['TAX']": "what `vars` gives", "return getattr(other, 'TAX')": "a whole module", "return other.opens(v)": "files",
           "s = other; return s.TAX": "a whole module", "return getattr(v, v)": "picked while running", "return helper.__globals__['TAX']": "picked while running", "print(v)": "what `print` gives",
           "return eval(v)": "what `eval` gives", "return hash(v)": "what `hash` gives", "return missing(v)": "can't be found", "TABLE[v] = 1; return 1": "changes for others", "TABLE.update(a=v); return 1": "changes for others",
           "global TAX\n    TAX = v; return v": "changes for others", "return other.WATCH[0].apply(v)": "the clock", "return os.environ['A']": "the computer", "import requests_like\n    return requests_like.get(v)": "can't be found",
           "import pytest\n    return pytest.approx(v)": "another package", "return io.open(v)": "files", "return operator.attrgetter(v)(v)": "a part of Python", "return random.Random(None).random()": "random numbers", "return statistics.NormalDist().samples(3)": "a part of Python",
           "return other.FOREIGN.apply(v)": "another package, elsewhere", "return other.make(5)().total(v)": "the clock"}


@pytest.fixture
def judged(tmp_path, monkeypatch):
    """What is said of an implementation with this body, in a package of its own."""
    monkeypatch.syspath_prepend(str(tmp_path))
    (tmp_path / "yard").mkdir()
    (tmp_path / "elsewhere.py").write_text("from dataclasses import dataclass\n@dataclass(frozen=True)\nclass Rule:\n    rate: float\n    def apply(self, v): return v * self.rate\n")
    (tmp_path / "yard/__init__.py").write_text("")
    (tmp_path / "yard/other.py").write_text(OTHER)

    def judge(body, name="run"):
        for loaded in [one for one in sys.modules if one.split(".")[0] == "yard"]:
            monkeypatch.delitem(sys.modules, loaded)
        importlib.invalidate_caches()
        (tmp_path / "yard/code.py").write_text(HEAD + "from yard.other import helper\n\ndef run(v):\n    " + body + "\n" if name == "run" else HEAD + "from yard.other import helper\n" + textwrap.dedent(body))
        return settings.varying(getattr(importlib.import_module("yard.code"), name))
    sys.dont_write_bytecode = True
    return judge


@pytest.mark.parametrize("body", SAME)
def test_code_that_rests_only_on_its_input_is_reused(judged, body):
    assert judged(body) == ""


@pytest.mark.parametrize("body", DIFFERS)
def test_anything_not_known_to_be_the_same_is_worked_out_again(judged, body):
    assert DIFFERS[body] in judged(body)


@pytest.mark.parametrize("code, sees", [
    ("class Bill:\n    def __init__(self, open=0): self.x = open\n    def total(self, v): return open(v)\ndef go(v): return Bill().total(v)", True),
    ("def go(v):\n    rows = [open for open in [1]]\n    return open(v)", True),
    ("def go(v):\n    def inner(open): return open\n    return open(v)", True),
    ("def go(v, open=max): return open(v)", False),
    ("def go(v):\n    return (lambda open: open)(v)", False),
    ("class Bill:\n    open = 1\n    def total(self, v): return open(v)\ndef go(v): return Bill().total(v)", True),
    ("def go(v):\n    try: return 1\n    except ValueError as open: return open", False)])
def test_a_name_means_what_it_means_to_python_where_it_stands(judged, code, sees):
    assert ("files" in judged(code, "go")) is sees
