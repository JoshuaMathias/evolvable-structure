"""Work out the result as the protocol says: ``python analyse.py score RUN PROBLEMS`` scores every kept program (what is scored already is skipped), ``python analyse.py result RUN`` prints the tests, the estimates and
the rows of the chart as JSON. Nothing here looks at a result to decide how to go on."""
import json
import random
import sys
from pathlib import Path

SEED, DRAWS = 20261224, 10_000


def wins(first: dict, second: dict) -> float:
    """The share of hidden inputs on which the first program does better: a tie counts half, and an answer that doesn't count loses."""
    sign = 1 if first["better"] == "maximize" else -1
    each = [0.5 if a == b else float(b < 0 or (a >= 0 and sign * a > sign * b)) for a, b in zip(first["each"], second["each"])]
    return sum(each) / len(each)


def sign_flip(values: list[float]) -> float:
    """The two-sided chance of a mean this far from zero if the arms were equal: all patterns up to 16 values, else 100,000 random ones."""
    seen, n = abs(sum(values)) - 1e-12, len(values)
    if n <= 16:
        return sum(abs(sum(v if bits >> i & 1 else -v for i, v in enumerate(values))) >= seen for bits in range(2**n)) / 2**n
    draw = random.Random(SEED)
    hits = sum(abs(sum(v if draw.random() < 0.5 else -v for v in values)) >= seen for _ in range(100_000))
    return (hits + 1) / 100_001


def interval(values: list[float]) -> list[float]:
    """The 95% bootstrap interval of the mean over problems."""
    draw = random.Random(SEED)
    means = sorted(sum(draw.choices(values, k=len(values))) / len(values) for _ in range(DRAWS))
    return [means[int(0.025 * DRAWS)], means[int(0.975 * DRAWS) - 1]]


def told(values: list[float]) -> dict:
    """The mean, its interval and the number of problems."""
    return {"mean": sum(values) / len(values), "interval": interval(values), "problems": len(values)} if values else {"problems": 0}


def score_all(run: Path, problems: Path) -> None:
    """Score each kept program, one after the other."""
    from score_program import score
    for kept in sorted((run / "kept").glob("*/*/*"), key=lambda k: ([4, 12, 8].index(int(k.name)) if int(k.name) in (4, 12, 8) else 3, k)):    # the deciding ones first
        arm, name, n = kept.parts[-3:]
        out = run / "scored" / f"{arm}-{name}-{n}.json"
        if not out.exists():
            out.parent.mkdir(exist_ok=True)
            out.write_text(json.dumps(score(problems / name, kept / "main.cpp", run / "scoring" / f"{arm}-{name}-{n}", workers=4)), encoding="utf-8")


def result(run: Path) -> dict:
    """Everything the report states."""
    scored = {tuple(p.stem.rsplit("-", 1)[0].split("-", 1)) + (int(p.stem.rsplit("-", 1)[1]),): json.loads(p.read_text(encoding="utf-8")) for p in (run / "scored").glob("*.json")}
    sessions = [json.loads(line) for line in (run / "sessions.jsonl").read_text(encoding="utf-8").splitlines()]
    cost: dict = {}
    for s in sessions:
        cost[s["arm"], s["problem"], s["session"]] = cost.get((s["arm"], s["problem"], s["session"]), 0) + (s["cost"] or 0)

    def against(other: str, n: int, only: set | None = None) -> dict[str, float]:
        """ESOI's share of won inputs on each problem after n sessions, minus one half."""
        names = sorted(p for a, p, k in scored if a == "esoi" and k == n and (other, p, n) in scored)
        return {p: wins(scored["esoi", p, n], scored[other, p, n]) - 0.5 for p in names if only is None or p in only}

    def spent(arm: str, name: str, n: int) -> float:
        return sum(cost.get((arm, name, k), 0) for k in range(1, n + 1))

    def equal_cost(name: str, n: int = 4) -> float | None:
        """The same share when each arm may spend only what the cheaper one spent."""
        most = min(spent("esoi", name, n), spent("instructions", name, n))
        last = {arm: max((k for k in range(1, n + 1) if spent(arm, name, k) <= most + 1e-9), default=None) for arm in ("esoi", "instructions")}
        return wins(scored["esoi", name, last["esoi"]], scored["instructions", name, last["instructions"]]) - 0.5 if all(last.values()) else None

    main = against("instructions", 4)
    longest = {p for a, p, k in scored if a == "esoi" and k == 12 and ("instructions", p, 12) in scored}
    later = against("instructions", 12)
    grows = [later[p] - main[p] for p in sorted(longest) if p in main]
    clean = [v for p, v in main.items() if not scored["esoi", p, 4]["failed"] and not scored["instructions", p, 4]["failed"]]
    first = sign_flip(list(main.values())) if main else None
    out = {"main": {**told(list(main.values())), "p": first, "each": main}, "without_failures": told(clean),
           "by_session": {n: told(list(against("instructions", n, set(main)).values())) for n in range(1, 5)},
           "longer": {n: told(list(against("instructions", n, longest).values())) for n in range(1, 13) if longest},
           "grows": {**told(grows), "p": sign_flip(grows) if grows and first < 0.05 and sum(main.values()) > 0 else "not tested: the main test comes first"},
           "at_equal_cost": told([v for v in map(equal_cost, main) if v is not None]),
           "against_none": {n: told(list(against("none", n).values())) for n in (4, 8, 12)},
           "cost_of_four_sessions": {arm: told([spent(arm, p, 4) for p in main]) for arm in ("esoi", "instructions")},
           "sessions": {arm: {"run": sum(s["arm"] == arm and not s["failed"] for s in sessions), "ended by the clock": sum(s["arm"] == arm and s["code"] == "timeout" for s in sessions),
                              "failed and run again": sum(s["arm"] == arm and s["failed"] for s in sessions), "most programs at once": max((s["most_at_once"] for s in sessions if s["arm"] == arm), default=0)}
                        for arm in ("esoi", "instructions", "none")}}
    return out


if __name__ == "__main__":
    if sys.argv[1] == "score":
        score_all(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve())
    else:
        print(json.dumps(result(Path(sys.argv[2])), indent=1))
