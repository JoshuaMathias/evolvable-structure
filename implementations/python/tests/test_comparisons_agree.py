"""What ``esoi compare``, the leaderboard, the promotion, the cascade, the check and the pages say of a comparison is what a reference in plain Python says (``random_comparisons``, and ``random_notes`` for results noted by hand), on random tables.

A few tables are tried each time. Many, after a change of how results are compared: ``pytest tests/test_comparisons_agree.py --tables 2000 -n 8`` (``--first-table 5000`` for others)."""
import collections

import pytest
import random_notes
from random_comparisons import mismatches, run_mismatches


@pytest.mark.parametrize("mismatches", [mismatches, run_mismatches, random_notes.mismatches], ids=["tables", "runs", "notes"])
def test_every_command_says_of_a_random_comparison_what_is_so(mismatches, tables, tmp_path):
    found = []
    for seed in tables:
        (tmp_path / str(seed)).mkdir()
        found += mismatches(seed, str(tmp_path / str(seed)))
    causes = collections.Counter(cause for cause, _ in found)
    assert not found, "\n".join([f"{n} x {cause}" for cause, n in causes.most_common()] + [f"{cause}: {seen}" for cause, seen in found[:12]])
