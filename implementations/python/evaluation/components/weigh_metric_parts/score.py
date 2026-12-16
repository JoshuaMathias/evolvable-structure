"""Score a weighing case: the share of the owner's stated pairs (more valued, less valued) that the weights order the same way, and a refusal where the evidence
decides nothing. ``aggregate`` reports pass counts per kind. A row's ``score`` is that share (1 or 0 for a refusal), so the metric shows how closely the
weights reproduce the owner's ranking and not only whether every pair held."""
from esoi.optimization.measurement_harness.scripted_check import expect

TOLERANCE = 1e-9


def adapt(implementation, meter):
    """``fn(kind, args)`` for a declared implementation, which takes ``parts`` and ``evidence``."""
    return lambda kind, args: implementation(parts=args["parts"], evidence=args["evidence"])


def score_case(fn, case):
    kind = case["kind"]
    try:
        out = fn(kind, case["args"])
    except ValueError as exc:
        reason = str(exc)
        held = kind == "refuse" and bool(reason)
        return dict(ok=held, got=kind, score=1.0 if held else 0.0, note="refused: " + reason[:120] if held else f"refused where the evidence decides: {reason[:160]}")
    except Exception as exc:   # anything but a named refusal fails the case
        if type(exc).__name__ == "BudgetExceeded":
            raise
        return dict(ok=False, got=kind, score=0.0, note=f"raised {type(exc).__name__}: {exc}")
    if kind == "refuse":
        return dict(ok=False, got=kind, score=0.0, note=f"returned weights {out.get('weights')} where the evidence decides nothing")
    weights = out.get("weights") or {}
    problems = []
    if set(weights) != set(case["args"]["parts"]) or abs(sum(weights.values()) - 1.0) > 1e-6 or any(w < 0 for w in weights.values()):
        problems.append(f"weights {weights} are not shares of the parts summing to 1")
    if not isinstance(out.get("source"), str) or not out["source"].strip():
        problems.append("no source says how the weights were decided")
    pairs = case["owner_pairs"]
    held = [bool(weights) and weights.get(more, 0.0) > weights.get(less, 0.0) + TOLERANCE for more, less in pairs]
    problems += [f"{more} is not weighted above {less}" for (more, less), ok in zip(pairs, held) if not ok]
    return dict(ok=not problems, got=kind, score=sum(held) / len(held), note="ok" if not problems else "; ".join(problems))


def aggregate(rows):
    return expect.aggregate_by_kind(rows)
