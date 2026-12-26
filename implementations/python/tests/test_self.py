"""This repository's own structure: ESOI applied to itself, and the hygiene rules of a public repository."""
import re
import subprocess
import sys
import tokenize
from pathlib import Path

import pytest

from esoi.structure.structure_check import check, hygiene
from esoi.structure.intent_registry import config

REPO = Path(__file__).resolve().parents[3]
PACKAGE = REPO / "implementations" / "python"
pytestmark = pytest.mark.skipif(not (REPO / "esoi.toml").exists(), reason="not run from a checkout of the repository")


def tracked():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=REPO, capture_output=True, text=True)
    return [REPO / f for f in out.stdout.splitlines() if (REPO / f).is_file()]


def test_the_repository_follows_its_own_structure():
    assert check.check(config.load(REPO)) == []


def test_the_repository_is_clean_for_a_public_repo():
    assert hygiene.scan_repo(REPO, allow=hygiene.allowances_from(config.load(REPO).hygiene)) == []


def test_no_em_dashes_anywhere():
    bad = [str(p.relative_to(REPO)) for p in tracked() if chr(0x2014) in p.read_text(errors="ignore")]
    assert bad == []


def test_no_underscore_prefixed_names_in_the_python_implementation():
    pattern = re.compile(r"\b(?:def|class)\s+_[A-Za-z]\w*|(?<![\w.])_[a-z]\w*\s*=(?!=)|\bself\._[a-z]\w*|\b\w+\._[a-z]\w*\(")
    bad = []
    for path in (p for p in tracked() if p.suffix == ".py" and PACKAGE in p.parents):   # not an ignored .venv or build folder
        for number, line in enumerate(path.read_text().splitlines(), 1):
            if pattern.search(line) and not line.lstrip().startswith("#"):
                bad.append(f"{path.relative_to(REPO)}:{number}: {line.strip()[:70]}")
    assert bad == []


def test_adopters_are_named_only_in_the_examples_and_the_rules_about_editing():
    allowed = {REPO / "CLAUDE.md", Path(__file__).resolve(), REPO / "docs" / "explanation" / "esoi-in-quest.md",   # the one page about an adopter that Joshua allowed (2026-12-13), named in CLAUDE.md
               REPO / "esoi" / "SPECS.md", REPO / "esoi" / "README.md", REPO / "docs" / "reference" / "field-examples.md",
               REPO / "docs" / "README.md"}   # the docs index links the one page about an adopter that Joshua allowed   # the top intent's Background is the author's own Background from his skill, verbatim, which names his own work
    names = re.compile(r"(?i:\bqar\b|quest[-_ ]ai[-_ ]runner|quest[-_]backend|spiritual ?data)|\bQuest\b")   # the names, not the words "quest" and "spiritual" of ordinary speech
    bad = [str(p.relative_to(REPO)) for p in tracked()
           if (REPO / "examples") not in p.parents and (REPO / "skill") not in p.parents and PACKAGE / "esoi" / "data" / "skill" not in p.parents
           and p not in allowed and not p.name.endswith(".csv") and names.search(p.read_text(errors="ignore"))]
    assert bad == []


@pytest.mark.skipif(sys.version_info < (3, 12), reason="an older Python refuses such a file by itself")
def test_no_text_with_values_holds_its_own_quote_which_python_3_11_cannot_read():
    bad = []
    for path in (PACKAGE / "esoi").rglob("*.py"):
        inside = []
        with open(path, encoding="utf-8") as file:
            for token in tokenize.generate_tokens(file.readline):
                kind = tokenize.tok_name[token.type]
                quote = token.string.lstrip("rRfFbBuU") if kind == "FSTRING_START" else token.string.lstrip("rRfFbBuU")[:1]
                if inside and kind in ("STRING", "FSTRING_START") and (quote in inside or (kind == "STRING" and "\\" in token.string)):
                    bad.append(f"{path.relative_to(REPO)}:{token.start[0]}")
                if kind == "FSTRING_START":
                    inside.append(quote)
                elif kind == "FSTRING_END":
                    inside.pop()
    assert bad == []
