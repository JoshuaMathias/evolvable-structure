"""The results, by the rules of the protocol: ``python analyse.py RUN > result.json``. Written before any counted case was run."""
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path


def answers(run: Path, start: str) -> list[tuple[str, dict]]:
    """The readings of one kind, without the practice case."""
    return [(p.stem, d) for p in sorted((run / "answers").glob(f"{start}*.json")) if (d := json.loads(p.read_text(encoding="utf-8")))["case"] != "c00"]


def verdict(readings: list[dict], ours: str) -> float:
    """1, 0 or one half for one case: both orders must agree."""
    said = [d["key"].get(d["rather"], "none") for d in readings]
    return 1.0 if said == [ours] * 2 else 0.0 if len(set(said)) == 1 and len(said) == 2 and said[0] not in (ours, "none", "start") else 0.5


def share(values: list[float], draws: int = 20000) -> dict:
    """The mean, its 95% bootstrap interval and the two-sided sign-flip test around one half."""
    if not values:
        return {"cases": 0}
    rng, n, mean = random.Random(20261224), len(values), sum(values) / len(values)
    boot = sorted(sum(rng.choices(values, k=n)) / n for _ in range(draws))
    far = sum(abs(sum((v - 0.5) * rng.choice((1, -1)) for v in values)) >= abs(sum(v - 0.5 for v in values)) - 1e-9 for _ in range(draws))
    return {"cases": n, "share": round(mean, 3), "interval": [round(boot[int(draws * 0.025)], 3), round(boot[int(draws * 0.975)], 3)], "p": round(far / draws, 4), "won": values.count(1.0), "tied": values.count(0.5), "lost": values.count(0.0)}


def pairs(run: Path, start: str, ours: str, other: str, neutral: bool | None = None) -> dict:
    """The share of cases in which *ours* is rather had than *other*."""
    by_case = defaultdict(list)
    for _, d in answers(run, start):
        if {ours, other} <= set(d["key"].values()) and neutral in (None, d.get("neutral", False)):
            by_case[d["case"]].append(d)
    return share([verdict(two, ours) for two in by_case.values() if len(two) == 2]) | {"readers_disagree": sum(len({d["key"].get(d["rather"]) for d in two}) > 1 for two in by_case.values())}


LEVELS = {"1": 1.0, "2": 0.75, "3": 0.5, "4": 0.25, "5": 0.0, "6": 0.5}    # 6 is "can't tell": counted in the middle, and shown apart in levels_of_the_first


def differs(pairs_of: list[tuple[float, float]], draws: int = 20000) -> dict:
    """The mean difference within cases, its bootstrap interval and the sign-flip test around zero."""
    gaps = [a - b for a, b in pairs_of]
    if not gaps:
        return {"cases": 0}
    rng, n = random.Random(20261224), len(gaps)
    boot = sorted(sum(rng.choices(gaps, k=n)) / n for _ in range(draws))
    far = sum(abs(sum(g * rng.choice((1, -1)) for g in gaps)) >= abs(sum(gaps)) - 1e-9 for _ in range(draws))
    return {"cases": n, "difference": round(sum(gaps) / n, 3), "interval": [round(boot[int(draws * 0.025)], 3), round(boot[int(draws * 0.975)], 3)], "p": round(far / draws, 4)}


def next_things(run: Path) -> dict:
    """What the person said to each proposal for the next thing: by who proposed it and its place in that list."""
    level, clear, unsaid, shares, agree = defaultdict(list), defaultdict(Counter), defaultdict(list), defaultdict(Counter), []
    for _, d in answers(run, "owner-"):
        value = LEVELS[str(d["level"]).strip()[0]]
        level[d["who"], d["place"], d["case"]].append(value)
        if d["place"] == 1:
            shares[d["who"]][str(d["level"]).strip()[0]] += 1
            clear[d["who"]][d.get("made_clear_worth", "nothing")] += 1
            unsaid[d["who"]].append((len(d.get("understood_unsaid", [])), len(d.get("got_wrong", []))))
    mean = {k: sum(v) / len(v) for k, v in level.items()}
    agree = [abs(v[0] - v[1]) <= 0.25 for v in level.values() if len(v) == 2]
    who = sorted({k[0] for k in mean})
    return {"agreement_by_place": {w: {at: round(sum(v) / len(v), 3) for at in (1, 2, 3) if (v := [m for k, m in mean.items() if k[:2] == (w, at)])} for w in who}, "levels_of_the_first": {w: dict(sorted(shares[w].items())) for w in who},
            "first_against": {f"esoi against {o}": differs([(mean["esoi", 1, c], mean[o, 1, c]) for c in sorted({k[2] for k in mean}) if ("esoi", 1, c) in mean and (o, 1, c) in mean]) for o in who if o != "esoi"},
            "first_before_third": {w: differs([(mean[w, 1, c], mean[w, 3, c]) for c in sorted({k[2] for k in mean}) if (w, 1, c) in mean and (w, 3, c) in mean]) for w in who},
            "answering_made_clear": {w: dict(clear[w]) for w in who}, "understood_unsaid_and_got_wrong": {w: [round(sum(x) / len(x), 2) for x in zip(*unsaid[w])] for w in who}, "two_readers_within_one_level": round(sum(agree) / len(agree), 3) if agree else None}


def presented(run: Path) -> dict:
    """The same first proposal with and without why it comes next and how to begin."""
    seen = {kind: defaultdict(list) for kind in ("owner-", "bare-")}
    clear = {kind: defaultdict(Counter) for kind in seen}
    for kind in seen:
        for _, d in answers(run, kind):
            if d["place"] == 1 and d["who"] in ("esoi", "alone"):
                seen[kind][d["who"], d["case"]].append(LEVELS[str(d["level"]).strip()[0]])
                clear[kind][d["who"]].update([f"why clear: {d.get('why_is_clear')}", f"could begin: {d.get('could_begin')}"])
    both = sorted(set(seen["owner-"]) & set(seen["bare-"]))
    return {"with_why_and_how_against_bare": {w: differs([(sum(a) / len(a), sum(b) / len(b)) for k in both if k[0] == w for a, b in [(seen["owner-"][k], seen["bare-"][k])]]) for w in ("esoi", "alone")}, "understood": {kind: {w: dict(c) for w, c in by.items()} for kind, by in clear.items()}}


def corrections(run: Path) -> dict:
    """Points by kind and what became of them, for each arm, as means over cases of the mean of two readers."""
    kinds, done = defaultdict(lambda: defaultdict(list)), defaultdict(Counter)
    for _, d in answers(run, "said-"):
        count = Counter(p["kind"] for p in d["points"])
        for kind in ("already", "again", "answer", "unknown", "new"):
            kinds[d["arm"]][kind].append(count[kind])
        for p in d["points"]:
            if p["kind"] in ("already", "again", "unknown") and p.get("carried_out") in ("fully", "partly", "no"):
                done[d["arm"]].update([p["carried_out"], "held" if p.get("held") else "not held", *(["spoiled"] if p.get("spoiled") else [])])
    return {arm: {"points_per_case": {k: round(sum(v) / len(v), 2) for k, v in kinds[arm].items()}, "carried_out": dict(done[arm])} for arm in kinds}


def solutions(run: Path) -> dict:
    """What the readers found about the solutions of each arm, as means over readings."""
    out = {}
    for arm in ("alone", "esoi"):
        rows = [d for _, d in answers(run, "solved-") if d["arm"] == arm]
        all_of = [s for d in rows for s in d["solutions"]]
        if all_of:
            n = len(all_of)
            out[arm] = {"readings": len(rows), "solutions_per_case": round(n / len(rows), 2), "there_to_the_end": round(sum(s["last_session"] == 6 for s in all_of) / n, 3), "ways_each": round(sum(len(s["ways"]) for s in all_of) / n, 2),
                        "alternatives_weighed": round(sum(bool(s["alternatives_weighed"]) for s in all_of) / n, 3), "can_tell_if_it_works": round(sum(bool(s["can_tell_if_it_works"]) for s in all_of) / n, 3),
                        "learned_and_used_per_case": round(sum(len(s["learned"]) for s in all_of) / len(rows), 2), "started_again": round(sum(bool(s["started_again"]) for s in all_of) / n, 3), "behind_no_gain": round(sum(not s["gains"] for s in all_of) / n, 3),
                        **{f"{k}_per_case": round(sum(len(d["at_the_change"].get(k, [])) for d in rows) / len(rows), 2) for k in ("should_change", "did_change", "changed_without_need", "left_wrong")}, "missing_per_case": round(sum(len(d["missing"]) for d in rows) / len(rows), 2)}
    return out


def costs(run: Path) -> dict:
    """Sessions, minutes and list price by arm; nobody was billed by it."""
    total = defaultdict(lambda: [0, 0.0, 0.0])
    for line in (run / "sessions.jsonl").read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        if not d["tag"].startswith("c00") and not d["failed"]:
            row = total[d["tag"].split("-", 1)[1].rsplit("-", 1)[0]]
            row[0], row[1], row[2] = row[0] + 1, row[1] + d["seconds_by_clock"] / 60, row[2] + (d["cost"] or 0)
    return {arm: {"sessions": a, "minutes_each": round(b / a, 2), "list_price_each": round(c / a, 3)} for arm, (a, b, c) in sorted(total.items())}


if __name__ == "__main__":
    run = Path(sys.argv[1])
    print(json.dumps({"worth_later": pairs(run, "6-", "esoi", "alone", False), "worth_later_plain_words": pairs(run, "6-", "esoi", "alone", True), "advice_against_alone": pairs(run, "6-", "advice", "alone"), "alone_again_against_alone": pairs(run, "6-", "again", "alone"),
                      "next": next_things(run), "next_presented": presented(run), "choice_carried_out": {f"{a} against {b}": pairs(run, "choice-", a, b) for a, b in (("esoi", "alone"), ("esoi", "reader"), ("alone", "reader"))},
                      "successors": {f"{arm}: whole against {less}": pairs(run, "successor-", f"{arm}/7-whole", f"{arm}/7-{less}") for arm in ("alone", "esoi") for less in ("bare", "unsolved")},
                      "corrections": corrections(run), "solutions": solutions(run), "costs": costs(run)}, indent=1))
