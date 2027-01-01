"""The score a row is ranked by and the order of rows: pass rate or balanced score first, then cost, with the figures shown beside a result."""
from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Tuple

from esoi.optimization.leaderboard.results_log import OUTDATED, Row, Rows, counting, is_partial


def pass_rate(row: Row) -> float:
    """The score a row is ranked by. A row recorded with a balanced score (its component sets ``[balance.<component>]``,
    see ``esoi.optimization.measurement_harness.balance``) ranks by that, so accuracy bought with a large price in money or time does not win by itself. Otherwise passed over cases."""
    return float(row["balanced"]) if str(row.get("balanced") or "").strip() else accuracy(row)


def result_words(row: Row) -> str:
    """The result as it is shown: the number that decides, and beside a score how many cases passed; of repeated runs of one version, all of them."""
    passed, runs = (f"{row['passed_total']}/{row['cases_total']}", f" in {row['runs']} runs") if row.get("runs") else (f"{row.get('passed') or '?'}/{row.get('cases') or '?'}", "")
    return f"score {'not known' if row.get('not_known') else format(pass_rate(row), '.3g')} ({passed} passed{runs})" if row.get("not_known") or str(row.get("balanced") or "").strip() else passed + runs


def passed_words(row: Row) -> str:
    """How many cases passed, as a page says it."""
    cases = f"{str(row.get('cases') or '').strip() and int(float(row['cases'])) or '?'} cases"
    return f"{row['passed_total']} of {row['cases_total']} in {row['runs']} runs of {cases}" if row.get("runs") else f"{passes(row) if str(row.get('passed') or '').strip() else '?'} of {cases}"


def dollars(row: Row) -> float:
    """The recorded dollar cost; a model-calling run whose cost is blank (no price known) counts as unbounded, never
    as free."""
    if cost_known(row):
        return float(row["cost_usd"])
    return float("inf") if is_sampled(row) else 0.0


def cost_known(row: Row) -> bool:
    """Whether the row records a dollar cost (a blank cell means the price was unknown; 0 is a real zero)."""
    return row.get("cost_usd") is not None and str(row["cost_usd"]).strip() != ""


def shown(history: Dict[str, List[Row]]) -> Rows:
    """The result each implementation is shown and ordered by: of the newest cases it was run on, the newest run of the most of them. Named cases count only where there is nothing else, and results
    that don't count today only where none does (``results_log.counting``)."""
    out: Rows = {}
    for impl, rows in history.items():
        whole = counting([r for r in rows if not is_partial(r)] or rows)
        out[impl] = max(enumerate(r for r in whole if r.get("cases_sha") == whole[-1].get("cases_sha")), key=lambda at: (int(float(at[1].get("cases") or 0)), at[0]))[1]
    return out


def passed_over(history: Dict[str, List[Row]]) -> List[Row]:
    """The results on more cases than the ones ``shown`` instead of them, because they don't count today: whoever remembers such a number is told why it isn't there."""
    seen = shown(history)
    unmarked = shown({impl: [{k: v for k, v in r.items() if k != OUTDATED} for r in rows] for impl, rows in history.items()})
    more = {impl: row for impl, row in unmarked.items() if int(float(row.get("cases") or 0)) > int(float(seen[impl].get("cases") or 0))}
    return [next(r for r in reversed(history[impl]) if {**r, OUTDATED: ""} == {**row, OUTDATED: ""}) for impl, row in sorted(more.items())]


def rank(rows: Rows) -> List[Row]:
    """Best first: pass rate, then cost (lower is better). One whose score isn't known comes last."""
    return sorted(rows.values(), key=lambda r: (bool(r.get("not_known")), -pass_rate(r), dollars(r), r["impl"]))


SIMULATED = "simulated"


def accuracy(row: Row) -> float:
    """The share of cases passed (the totals of a pool of repeated runs, ``stage_standings.pooled_row``, else its own counts), never the balanced score: what a pass bar
    (``all-pass``, ``min-pass-rate``) reads."""
    passed, cases = ("passed_total", "cases_total") if float(row.get("runs") or 0) > 1 else ("passed", "cases")
    return float(row.get(passed) or 0) / max(float(row.get(cases) or 0), 1)


def is_simulated(row: Row) -> bool:
    """A run of an arm that declared itself a deterministic stand-in for a model (model ``simulated``)."""
    return (row.get("model") or "").strip() == SIMULATED


def is_sampled(row: Row) -> bool:
    """A run that called a model: its pass rate and tokens move between re-runs of the same code. A simulated run
    counts the calls a model would make but is deterministic."""
    return int(float(row.get("model_calls") or 0)) > 0 and not is_simulated(row)


def higher(row: Row, other: Row) -> bool:
    """True when ``row`` has the strictly better point estimate on the authoritative metric. A screen for cascading stages, never a
    reason to switch the selected arm (that takes ``decisions``)."""
    return estimate(row) > estimate(other)


def passes(row: Row) -> int:
    return int(float(row.get("passed") or 0))


def cost_per_passing(row: Row) -> Optional[Tuple[str, float]]:
    """``(unit, amount)`` per passing case, shown beside a result: dollars when the cost is recorded, else model calls; ``None``
    with no passing case. It informs a reader; it decides nothing (cost and speed count only inside the authoritative metric)."""
    if passes(row) <= 0:
        return None
    if cost_known(row):
        return "usd", float(row["cost_usd"]) / passes(row)
    calls = float(row.get("model_calls") or 0)
    return ("calls", calls / passes(row)) if calls > 0 else None


def estimate(row: Row) -> Fraction:
    """The point estimate on the authoritative metric: the balanced score when the run has one, else the pass rate."""
    return Fraction(pass_rate(row)).limit_denominator(10000)


def uses_balanced(own: Row, other: Row) -> bool:
    return bool(str(own.get("balanced") or "").strip() and str(other.get("balanced") or "").strip())


def tokens_label(row: Row) -> str:
    """Tokens in and out, compact (``1.29M``, ``610k``, ``0``): the number spend verdicts are decided on."""
    total = float(row.get("tokens_in") or 0) + float(row.get("tokens_out") or 0)
    return f"{total / 1e6:.2f}M" if total >= 1e6 else f"{total / 1e3:.0f}k" if total >= 1e3 else f"{total:.0f}"
