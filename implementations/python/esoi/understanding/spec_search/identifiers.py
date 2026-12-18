"""Splitting a name or a sentence into its words, for exact matching of names and for the keywords of a card. This finds nothing: ESOI specifies only the interface of Find an applicable solution
(``find_applicable``), and a word list is only what an exact match of a name against a specification, or a card's keyword field, needs."""
from __future__ import annotations

import re
from typing import List

TOKEN = re.compile(r"[a-z0-9]+")
STOP = frozenset("a an and are as at be by for from has have in is it its of on or that the their this to was were which "
                 "with without not no but can may use used uses when what who why how into than then them they there so "
                 "such each every any all one more most only also other another own same too very if over under up out "
                 "about after before between both do does done get gets via per".split())


def tokens(text: str) -> List[str]:
    """Lowercase words of at least three letters (or a digit) that are not stop words, a plural taken as its singular."""
    out = []
    for word in TOKEN.findall((text or "").lower()):
        if word in STOP or (len(word) < 3 and not word.isdigit()):
            continue
        if len(word) > 4 and word.endswith("ies"):
            word = word[:-3] + "y"
        elif len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
            word = word[:-1]
        out.append(word)
    return out
