"""How the alternatives stand on what people noted by hand: which is ahead, how sure that is, and why a person has to decide when the numbers can't.

Each note is one try unless it says that it holds separate answers (a vote), and two alternatives were not tried on the same cases. How sure the
comparison is, is therefore the exact chance that shuffling the same results between the two would give a gap at least as large (a two-sided permutation
test of the averages, corrected for the number of rivals); it needs no assumption about the numbers. Alternatives tried under different conditions are
compared only within the conditions they share.

Results noted by hand never choose by themselves, however clear they are: a gap may come from when each way was used and not from the way (``CAUTION``), which no count of
them can tell. ``esoi select --promote`` proposes and shows them, and a named person decides with ``esoi override``. An alternative with a crossed line, or below a gate or floor of any of the solution's metrics (the
``gate``, ``min-pass-rate``, ``limit`` and ``by`` of ``cascade_stages``), is not proposed whatever its number, and ``Comparison.reasons`` lists what else to weigh. Only a lead that can't well be chance
is proposed (``Comparison.proposed``). Where results were noted at several places, who leads in each comes before any average, and a line crossed at one place can rule a way out only there.
A passed floor says how high the true share that goes wrong could still be, and it is said when every way loses."""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field, replace
from itertools import combinations
from typing import Any, Callable, Dict, List, Optional, Set, Tuple

from esoi.terminal_text import amount
from esoi.optimization.leaderboard import asked_before_a_number, cascade_stages, closed_answers, ways_side_by_side
from esoi.optimization.leaderboard.noted_by_hand import (changed_way, NUMBER, ONLY_THERE, SHARE, Row, Try, answers, bare, component_of, changed_since, counted_as, figure, joined, percent, plain, read_result,
                                                         said_otherwise, says_how_it_went, stands_for, tries, visions_of, was_said, words_of)
from esoi.optimization.leaderboard.stats import highest_share
from esoi.optimization.leaderboard.tried_in_order import one_after_the_other
from esoi.structure.intent_registry.specs import is_archived, retired_ways
from esoi.structure.intent_registry.tables import ids

EXACT = 200_000      # up to this many ways to share out the results, every one is counted; above it, a fixed sample of them
SAMPLED = 20_000
SURE = 0.05
LEAST_TRIES = 4      # of each of two ways: fewer can never tell them apart
PLACES = 12          # the places shown one by one
SHOWN = 6            # the newest results shown with their reasons for each alternative; the log holds them all
Values = List[float]
CAUTION = "the gap may come from when each way was used (on harder days, in a better district), and not from the way itself"


def chance(first: Values, second: Values) -> float:
    """How often sharing out the same results at random between the two gives averages at least as far apart (two-sided)."""
    every, size = first + second, len(first)
    if not first or not second:
        return 1.0
    total = sum(every)

    def gap(picked: float) -> float:
        return abs(picked / size - (total - picked) / len(second))
    seen = gap(sum(first)) - 1e-9
    ways = math.comb(len(every), size)
    if set(every) <= {0.0, 1.0}:   # answers of yes or no: every way to share them out, counted by how many yes the first gets
        yes = int(total)
        return sum(math.comb(yes, k) * math.comb(len(every) - yes, size - k) for k in range(max(0, size + yes - len(every)), min(yes, size) + 1) if gap(k) >= seen) / ways
    if ways <= EXACT:
        return sum(gap(sum(part)) >= seen for part in combinations(every, size)) / ways
    shuffle = random.Random(0)   # the same sample every time, so the same notes always give the same answer
    return (1 + sum(gap(sum(shuffle.sample(every, size))) >= seen for _ in range(SAMPLED))) / (1 + SAMPLED)


def chance_within(parts: List[Tuple[Values, Values]]) -> float:
    """``chance`` over several conditions: results are shuffled only within their condition, and the gap is the average of the conditions' gaps."""
    if len(parts) == 1:
        return chance(*parts[0])
    shuffle = random.Random(0)

    def gap(pairs: List[Tuple[Values, Values]]) -> float:
        return abs(sum(sum(a) / len(a) - sum(b) / len(b) for a, b in pairs) / len(pairs))

    def shuffled(a: Values, b: Values) -> Tuple[Values, Values]:
        every = shuffle.sample(a + b, len(a) + len(b))
        return every[:len(a)], every[len(a):]
    seen = gap(parts) - 1e-9
    return (1 + sum(gap([shuffled(a, b) for a, b in parts]) >= seen for _ in range(SAMPLED))) / (1 + SAMPLED)


def least_chance(parts: List[Tuple[Values, Values]]) -> float:
    """The smallest chance that this many results could ever give."""
    ways = math.prod(math.comb(len(a) + len(b), len(a)) for a, b in parts)
    return (2 if all(len(a) == len(b) for a, b in parts) else 1) / ways


def how_many_more(pairs: Dict[str, List[Tuple[Values, Values]]], rivals: int, alpha: float) -> str:
    """The fewest results that could tell, for the way they were noted: so many of each, or, where each condition holds one of each, so many conditions with both."""
    conditions = len(next(iter(pairs.values())))
    if conditions > 1 and all(len(a) == len(b) == 1 for parts in pairs.values() for a, b in parts):
        enough = next(n for n in range(2, 100) if rivals * 2 / 2 ** n < alpha)
        return f"Note at least {enough} conditions (weeks, places) with {'both' if rivals == 1 else 'all of them'} tried in each; there are {conditions}. That is the least, and may not settle it."
    enough = next(n for n in range(1, 100) if rivals * 2 / math.comb(2 * n, n) ** conditions < alpha)
    return f"Note at least {enough} of each{' under each of the ' + str(conditions) + ' conditions' if conditions > 1 else ''}, which is the least and may not settle it."


@dataclass(frozen=True)
class Verdict:
    """Which alternative is ahead (blank for none), whether that can't well be chance, and both in words."""
    ahead: str
    sure: bool
    text: str
    fair: bool = True
    asks: Optional[asked_before_a_number.Open] = None   # what has to be known before the numbers say more
    level: bool = False    # the best ones are exactly level, so more of the same numbers may never choose
    short: str = ""        # the same for whoever sees what each showed just above it
    means: Dict[str, float] = field(default_factory=dict)      # the figure each alternative was compared by, every place or time counted alike
    once: bool = False     # it is done one time and gets one answer: the person's own sign decides, and no number of tries is asked for


def by_their_sign(held: Dict[str, List[Try]], untried: List[str], direction: str, words: str) -> Verdict:
    """The verdict on something that is done one time: what each way showed beside the sign the person wrote before, with no chance in it. A way that brought nothing yet is one of the answers."""
    means = {impl: average([v for t in found for v in t.values]) * (-1 if direction == "lower" else 1) for impl, found in held.items()}
    best = max(means, key=lambda i: means[i])
    level = [impl for impl in means if math.isclose(means[impl], means[best], abs_tol=1e-12)]
    failed = all(t.result.kind == SHARE and not t.result.value for t in held[best])
    showed = "; ".join([f"{impl}: {', '.join(t.said for t in found)}" for impl, found in held.items()] + [f"{impl}: nothing yet" for impl in untried])
    ends = "None of them has it, so change a line or look again on another day" if failed and len(level) == len(means) else f"{listed(level)} are level, so choose by what else you care about" if len(level) > 1 else f"That points to “{best}”, unless something you wrote down speaks against it"
    begins = f"it is done one time, so your own sign decides{f': “{words}”' if words else ''}. "
    return Verdict("" if failed or len(level) > 1 else best, False, f"{begins}{showed}. {ends}", once=True, short=begins + ends)


def average(values: Values) -> float:
    return sum(values) / len(values)


def two_ways(found: List[Try]) -> bool:
    """Whether some of the results are separate answers and others one try each, so that an average of them would be of nothing."""
    return len({bool(t.each and t.result.of) for t in found}) > 1


def shared_conditions(held: Dict[str, List[Try]]) -> List[str]:
    """The conditions under which every one of the alternatives was tried."""
    return sorted(set.intersection(*({t.condition for t in found} for found in held.values()))) if held else []


def listed(names: List[str]) -> str:
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


def named(condition: str) -> str:
    return condition or "no condition noted"


def grows_better(held: Dict[str, List[Try]], direction: str) -> bool:
    """Whether the later half of the tries is better than the earlier one for every alternative, each with at least four on different days, and by more than chance would rarely give: practice, or a season
    that helps them all."""
    def halves(found: List[Try]) -> Optional[Tuple[Values, Values]]:
        dated = sorted((t for t in found if t.date), key=lambda t: t.date)
        half = len(dated) // 2
        if len(dated) < 4 or len(dated) < len(found) or dated[half - 1].date == dated[-half].date:
            return None
        early, late = ([v for t in part for v in t.values] for part in (dated[:half], dated[-half:]))
        return (early, late) if (average(late) < average(early) if direction == "lower" else average(late) > average(early)) else None
    parts = [halves(found) for found in held.values()]
    return bool(parts) and None not in parts and chance_within(parts) / 2 < SURE      # half: only getting better counts here, and every one did


LOOKED_OFTEN = "Whoever looks after each new result and stops at a good moment is misled more often than that."


def compare(held: Dict[str, List[Try]], direction: str, alpha: float = SURE, gate: Callable[[Dict[str, List[Try]]], asked_before_a_number.Gate] = asked_before_a_number.Gate) -> Verdict:
    """The verdict on the alternatives' counted tries; ``direction`` is ``lower`` or ``higher``, blank when nobody has said which. ``gate`` says what has to be known before a figure is given for them."""
    if not held:
        return Verdict("", False, "nothing to compare yet")
    if not direction:
        return Verdict("", False, "not ranked: nobody has said whether a bigger number is better or worse")
    if len(held) == 1:
        return Verdict(next(iter(held)), False, f"only {next(iter(held))} has a result that counts, so there is nothing to compare it with yet")
    if mixed := [impl for impl, found in held.items() if two_ways(found)]:
        asks = gate(held).asks
        return Verdict("", False, f"no order can be given, because {listed(mixed)} {'is' if len(mixed) == 1 else 'are'} counted in two ways and so {'has' if len(mixed) == 1 else 'have'} no average. "
                       + (asks.text if asks else "Note every result in one way, with --each-separate or without it; the same note again replaces the first"), asks=asks)
    where = {impl: {t.condition for t in found} for impl, found in held.items()}
    shared = shared_conditions(held)
    if not shared:
        told = "; ".join(f"{impl}: {', '.join(named(c) for c in sorted(found))}" for impl, found in where.items())
        return Verdict("", False, f"this comparison isn't fair: the alternatives were tried under different conditions ({told}). Try them under the same one", False)
    note = f" Compared only where each was tried: {', '.join(named(c) for c in shared)}." if any(found != set(shared) for found in where.values()) else ""
    parts = {impl: [[v for t in found if t.condition == c for v in t.values] for c in shared] for impl, found in held.items()}
    weighed = {impl: average([average(p) for p in found]) for impl, found in parts.items()}
    means = {impl: mean * (-1 if direction == "lower" else 1) for impl, mean in weighed.items()}
    ranked = sorted(means, key=lambda i: (-means[i], i))
    best = ranked[0]
    rivals = len(ranked) - 1

    def stands(ahead: str, sure: bool, text: str, **more: Any) -> Verdict:
        return Verdict(ahead, sure, text + note, means=weighed, **more)
    level = [impl for impl in ranked if math.isclose(means[best], means[impl], abs_tol=1e-12)]
    if len(level) > 1:
        rest = [impl for impl in ranked if impl not in level]
        clear = gate(held) if rest else None
        behind = [impl for impl in rest if clear and not clear.asks and not clear.unfair and chance_within(list(zip(parts[best], parts[impl]))) * rivals < alpha]
        return stands("", False, f"{listed(level)} are level" + (f", and {listed(behind)} {'is' if len(behind) == 1 else 'are'} clearly behind" if behind else "")
                       + ": note more results, or choose by what you care about.", level=True)
    if order := one_after_the_other({impl: [(t.date, f"{t.condition} {t.reason}") for t in found] for impl, found in held.items()}):
        note += f" {order}"
    if grows_better(held, direction):
        note += " Every one of them got better with time, so an average counts the first tries as much as the last. Look at the last tries of each, equally many tries in and at the same time."
    pairs = {impl: list(zip(parts[best], parts[impl])) for impl in ranked[1:]}
    values, counted = [{v for p in found for v in p} for found in parts.values()], all(t.result.kind == NUMBER for found in held.values() for t in found)
    exact = (f"{best} is ahead, and each way gave the same number every time. What isn't known is whether other examples would show it too, so note results from others."
             if all(len(v) == 1 for v in values) and counted and all(sum(map(len, found)) > 1 for found in parts.values()) else "")
    if max(least_chance(p) for p in pairs.values()) * rivals >= alpha:
        return stands(best, False, exact or f"can't tell yet: {best} has the better average so far, and with so few results the next ones may turn that round. {how_many_more(pairs, rivals, alpha)}{' Where the same example gives the same number every time, note other examples.' if counted else ''}")
    passed = gate({impl: [t for t in found if t.condition in shared] for impl, found in held.items()})
    if passed.asks:
        return stands(best, False, f"{best} is ahead so far, and how sure that is can't be said before this is known. {passed.asks.text}", asks=passed.asks)
    if passed.unfair:
        return Verdict("", False, f"this can't count as a fair comparison, because {passed.unfair}." + (" If each was tried in several places or by several teams, say with each result which one it was (--where): they are then compared only where both were tried. One name for all of them changes nothing" if passed.where else " Ask somebody who was there, or choose by what you know"), False)
    if passed.held is not held and sum(map(len, passed.held.values())) < sum(len([t for t in found if t.condition in shared]) for found in held.values()):   # one event noted several times counts once
        return compare(passed.held, direction, alpha)
    odds = min(1.0, max(chance_within(p) for p in pairs.values()) * rivals)   # the least certain of the comparisons, corrected for how many there are
    corrected = f", already multiplied by {rivals} because {best} is compared with {rivals} others" if rivals > 1 else ""
    if odds < alpha:
        times = max(1, round(odds * 100))
        return stands(best, True, exact or f"{best} is ahead, and chance alone would rarely give a gap this large ({'less than once' if odds < 0.005 else f'about {times} time' + ('s' if times > 1 else '')} in 100{corrected}). {LOOKED_OFTEN}")
    return stands(best, False, exact or f"can't tell yet: {best} has the better average so far, and chance alone would give a gap this large about {round(odds * 100)} times in 100{corrected}. More results help only if the same people or teams try each way, in the same places. {LOOKED_OFTEN}")


@dataclass
class Standing:
    """The results noted for one metric: those that count today, those set aside because the metric, the vision or the purpose was another then, and which way is better."""
    metric: Row
    words: str
    held: Dict[str, List[Try]]
    aside: List[Try]
    direction: str = ""
    why_direction: str = ""
    problem: str = ""      # why the results can't be ranked at all: they are of different kinds
    stages: List[cascade_stages.Stage] = field(default_factory=list)
    verdict: Optional[Verdict] = None   # who is ahead on this metric, and how sure that is
    today: Dict[str, str] = field(default_factory=dict)   # what a result noted today is about (`noted_by_hand.stands_for`)
    unread: str = ""       # what can't be read in the metric's stages, so that a gate written wrongly is never passed over

    @property
    def kind(self) -> str:
        return next((t.result.kind for found in self.held.values() for t in found if t.result.kind), "")

    @property
    def unit(self) -> str:
        units = {t.result.unit for found in self.held.values() for t in found}
        return units.pop() if len(units) == 1 else ""

    @property
    def floor(self) -> Optional[float]:
        return max((s.min_pass_rate for s in self.stages if s.min_pass_rate is not None), default=None)

    @property
    def limit(self) -> Optional[float]:
        """The limit in the metric's own unit: the strictest its stages write."""
        written = [s.limit for s in self.stages if s.limit is not None]
        return (min if self.direction == "lower" else max)(written) if written else None

    @property
    def limit_each(self) -> Optional[float]:
        """The strictest limit that every single reading keeps, and not only the average."""
        written = [s.limit for s in self.stages if s.limit is not None and s.limit_each]
        return (min if self.direction == "lower" else max)(written) if written else None

    @property
    def guarded(self) -> bool:
        """Whether a floor, a limit or a gate says what is acceptable on this metric."""
        return self.floor is not None or self.limit is not None or any(s.gate == "all-pass" for s in self.stages)

    @property
    def ranked_by(self) -> str:
        """The one thing the ways are ranked by."""
        return f"Ranked by {'the number noted with each result' if self.kind == NUMBER else 'how often it went well' if self.direction == 'higher' else 'how often it happened'} and nothing else: a second sign in these words, or what a note tells, doesn't count here"

    def mean(self, impl: str) -> float:
        """What an alternative is compared by: the average that decides, else the plain one."""
        return (self.verdict.means if self.verdict else {}).get(impl, average([v for t in self.held[impl] for v in t.values]))

    def shown(self, impl: str) -> str:
        """An alternative's results in words, with the figure that decides where that isn't their plain average."""
        found, said, mean = self.held[impl], in_words(self.held[impl], self.unit, self.direction), self.mean(impl)
        if math.isclose(mean, average([v for t in found for v in t.values])):
            return said
        mean = 1 - mean if self.direction == "lower" and all(says_how_it_went(t.said) for t in found) else mean
        return f"{said}; compared by {figure(mean, self.unit) if self.kind == NUMBER else percent(mean)}, with {'each place or time' if any(t.condition for t in found) else 'one event'} counted {'alike' if any(t.condition for t in found) else 'once'}"

    def stood_for(self, one: Try) -> Dict[str, str]:
        """What a try set aside was noted under and is said otherwise today."""
        return said_otherwise(one, self.today)

    def went_well(self, values: Values) -> float:
        """The share that went well: the average, or what is left of it when lower is better."""
        return 1 - average(values) if self.direction == "lower" else average(values)

    def limit_command(self) -> str:
        """The command that writes what is acceptable on this metric, in the unit of its results."""
        return f"esoi specs set {self.metric.get('metric_id')} cascading_conditionals \"by-hand [{'limit=NUMBER' if self.kind == NUMBER else 'min-pass-rate=0.6'}]\""

    def falls_short(self, impl: str) -> str:
        """Why an alternative doesn't pass this metric's gates and floor, or blank."""
        every, name = any(s.gate == "all-pass" for s in self.stages), f"“{self.words}”"
        if not self.guarded:
            return ""
        found = self.held.get(impl) or []
        if not found:
            return f"has no result on {name}, which has a {'floor' if self.floor is not None else 'limit' if self.limit is not None else 'gate'}"
        if self.kind == NUMBER and self.limit is not None and self.direction:
            worst = (max if self.direction == "lower" else min)(v for t in found for v in t.values)
            if self.limit_each is not None and (worst > self.limit_each if self.direction == "lower" else worst < self.limit_each):
                return f"has a reading of {figure(worst, self.unit)} on {name}, {'above' if self.direction == 'lower' else 'below'} the limit of {figure(self.limit_each, self.unit)} that every single one keeps"
            mean = average([v for t in found for v in t.values])
            beyond = mean > self.limit if self.direction == "lower" else mean < self.limit
            return f"has {figure(mean, self.unit)} on {name}, {'above' if self.direction == 'lower' else 'below'} its limit of {figure(self.limit, self.unit)}" if beyond else ""
        if self.kind == NUMBER or not self.direction:
            return f"can't be checked against the floor of {name}: a floor is a share that must go well, and these results are plain numbers. Write a limit in their own unit: `{self.limit_command()}`"
        shares = [self.went_well([t.result.value]) for t in found]
        if self.kind != NUMBER and every and min(shares) < 1:
            return f"didn't pass every time on {name}, which asks for that"
        share = self.went_well([v for t in found for v in t.values])
        return f"has {percent(share)} on {name}, below its floor of {percent(self.floor)}" if self.floor is not None and share < self.floor - 1e-9 else ""


    def not_shown_safe(self, impl: str) -> str:
        """For an alternative that passes this metric's floor on too few cases to show it: how high the share that goes wrong could still be. Blank when the floor is shown, not passed or not written."""
        every, found = any(s.gate == "all-pass" for s in self.stages), self.held.get(impl) or []
        if not found or self.kind == NUMBER or not self.direction or not (every or self.floor) or self.falls_short(impl):
            return ""
        if any(not t.result.of and t.result.value not in (0, 1) for t in found):
            return f"{impl} is not shown safe yet on “{self.words}”: a percentage doesn't say of how many. Note it as so many of so many, such as 9/10"
        cases = round(sum(t.result.of or 1 for t in found))
        counted = round(sum(t.result.count if t.result.of else t.result.value for t in found))
        wrong = counted if self.direction == "lower" else cases - counted
        highest = highest_share(wrong, cases)
        if highest <= 1 - (1.0 if every else self.floor):
            return ""
        return f"{impl} is not shown safe yet on “{self.words}”: it went wrong {wrong} time{'s' if wrong != 1 else ''} in {cases}, and with so few cases the true share could still be as high as {percent(highest)}" + (
            ". A floor is about single cases, so each of them counts here; between the ways each note is one try" if any(t.result.of > 1 and not t.each for t in found) else "")

    def places(self, out: Dict[str, List[Try]], there: Dict[str, List[Try]], ahead: str) -> List[str]:
        """Who leads at each place or time where results were noted, when there are several, and which places go the other way than the whole. An alternative struck out everywhere (``out``) never leads, but what it gave there is said."""
        held = {impl: [t for t in found if t.condition] for impl, found in self.held.items()}
        where = sorted({t.condition for found in held.values() for t in found})
        if len(where) < 2 or not self.direction or self.problem or any(map(two_ways, held.values())):
            return []
        lines, turned = [], {}
        for place in where:
            tried = {impl: [v for t in found if t.condition == place for v in t.values] for impl, found in held.items()}
            means = {impl: average(values) for impl, values in tried.items() if values}
            barred = [impl for impl in means if impl in out or any(t.condition == place for t in there.get(impl, []))]
            shown = {impl: figure(mean, self.unit) if self.kind == NUMBER else percent(mean) for impl, mean in means.items()}
            ranked = sorted((impl for impl in means if impl not in barred), key=lambda i: (means[i] * (1 if self.direction == "lower" else -1), i))
            ruled = "".join(f"; {impl} ({shown[impl]}) is ruled out{'' if impl in out else ' there'}" for impl in barred)
            if len(ranked) < 2:
                lines.append(f"  {place}: " + (f"only {ranked[0]} {'is left' if barred else 'was tried'} ({shown[ranked[0]]})" if ranked else "no way is left") + ruled)
            elif math.isclose(means[ranked[0]], means[ranked[1]], abs_tol=1e-12):
                lines.append(f"  {place}: level ({', '.join(f'{i} {shown[i]}' for i in ranked)}){ruled}")
            else:
                few = min(len(tried[i]) for i in ranked[:2]) < LEAST_TRIES
                lines.append(f"  {place}: {ranked[0]} {'has the better average, over few results' if few else 'leads'} ({', '.join(f'{i} {shown[i]}' for i in ranked)}){ruled}")
                if ahead and ranked[0] != ahead:
                    turned.setdefault(ranked[0], []).append((place, min(len(tried[i]) for i in ranked[:2])))
        more = [f"  and {len(lines) - PLACES} more"] if len(lines) > PLACES else []
        told_of = [f"  {' and '.join(p for p, _ in found)} {'goes' if len(found) == 1 else 'go'} the other way: {impl} has the better average there, although {ahead} has it over all."
                   + (" With so few results that may be chance." if min(n for _, n in found) < LEAST_TRIES else "") + " A place can keep its own way: give it a solution of its own." for impl, found in turned.items()]
        return [f"by place, “{self.words or 'how it went'}”:"] + lines[:PLACES] + more + told_of

    def every_way_loses(self) -> str:
        """Said when each of the alternatives is below zero on average, where more is better: the best of them still loses."""
        means = {impl: average([v for t in found for v in t.values]) for impl, found in self.held.items()}
        if self.problem or self.kind != NUMBER or self.direction != "higher" or not means or max(means.values()) >= 0:
            return ""
        return f"every way loses on “{self.words}”: " + ", ".join(f"{impl} {figure(m, self.unit)}" for impl, m in sorted(means.items(), key=lambda x: -x[1])) + ". The best of them is still below zero, so ask first whether to do any of them"


PASS_OR_FAIL = "pass and fail say it themselves"      # where the direction comes from when nobody named it
A_FLOOR = "its floor is a share that must go well"


def direction_of(words: str, found: List[Try], floor: bool = False) -> Tuple[str, str]:
    """``(lower or higher, where that comes from)``: what a person said last, with a result or with the metric; else what the results are by themselves. Blank when a person has to say it: no words of the metric are
    read for it."""
    said = [t.direction for t in found if t.direction]
    if said or closed_answers.better(words):
        before = next((d for d in (*said[::-1], closed_answers.better(words)) if d and d != (said or [""])[-1]), "") if said else ""
        return (said[-1], "as noted" + f" last; before that it was {before}" * bool(before)) if said else (closed_answers.better(words), "as written with the metric")
    share = bool(found) and all(t.result.kind != NUMBER for t in found)
    if share and (floor or all(says_how_it_went(t.said) for t in found)):
        return "higher", A_FLOOR if floor else PASS_OR_FAIL
    return "", ""


def takes_now(config: Any, loaded: Any, solution_id: str, found: Optional["Comparison"] = None) -> str:
    """What the next result of a solution has to be said as: ``NUMBER`` or ``SHARE`` (pass and fail too), as the earlier results are, or as the metric's limit or floor is; blank where nothing says it yet."""
    if (found := found or comparison(config, solution_id, loaded)) and found.main.kind:
        return found.main.kind
    stages = [s for m in metrics_of(loaded, solution_id)[:1] for s in cascade_stages.load_stages(config, m)[0]]
    return NUMBER if any(s.limit is not None for s in stages) else SHARE if any(s.min_pass_rate is not None for s in stages) else ""


def result_blank(config: Any, loaded: Any, solution_id: str, takes: Optional[str] = None) -> str:
    """What stands for the result in a command to copy: ``pass`` only where results are said that way. Where something is counted, as in 8 out of 10, or nothing says yet what a result is, a word that has to be replaced, so that nobody
    saves a pass and loses the number."""
    takes = takes_now(config, loaded, solution_id) if takes is None else takes
    return NUMBER.upper() if takes == NUMBER else "pass" if takes and all(says_how_it_went(t.said) for t in tries(config, solution_id)) else "RESULT"


def settled(words: str, found: List[Try], floor: bool = False) -> List[Try]:
    """The tries with each bare number read as what it is: a share beside results that are written as shares or under a floor, and a plain number everywhere else, once a metric is named or its direction is said."""
    share = floor or any(t.result.kind == SHARE and not bare(t.said) for t in found)
    numbers = any(t.result.kind == NUMBER for t in found) or not share and (bool(words) or any(t.direction for t in found)) and all(bare(t.said) for t in found)
    return [replace(t, result=replace(t.result, kind=NUMBER)) if numbers and t.result.kind != NUMBER and bare(t.said) else t for t in found]


def metrics_of(loaded: Any, solution_id: str) -> List[Row]:
    """The metrics of a solution that measure its alternatives, the deciding one first."""
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), {})
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    listed = [m for m in dict.fromkeys(([row["authoritative_metric_id"]] if row.get("authoritative_metric_id") else []) + list(ids(row.get("metric_ids", "")))) if m in by_id]
    return [by_id[m] for m in listed if not ids(by_id[m].get("measures_metric_ids", ""))]


def standing_of(config: Any, solution_id: str, metric: Row, noted: List[Try], loaded: Any, visions: Dict[str, str]) -> Standing:
    """How the alternatives stand on one metric, from the tries noted for it."""
    words, held, today = words_of(metric), {}, stands_for(loaded, solution_id, metric, visions)
    current = [not changed_since(config, component_of(solution_id), one, today) for one in noted]
    aside = [one for one, counts in zip(noted, current) if not counts]
    stages, errors = cascade_stages.load_stages(config, metric) if metric else ([], [])
    floor = any(s.min_pass_rate is not None for s in stages)
    counted = settled(words, [one for one, counts in zip(noted, current) if counts], floor)
    direction, why = direction_of(words, counted, floor)
    for one in counted:
        held.setdefault(one.impl, []).append(counted_as(one, direction))
    found = Standing(metric, closed_answers.without_better(words), held, aside, direction, why, today=today, stages=stages, unread="; ".join(errors))
    kinds = {t.result.kind for t in counted} - {""}
    if len(kinds) > 1:
        found.problem = "some results are shares and some are plain numbers, which can't be averaged together"
    return found


@dataclass
class Comparison:
    """How a solution's alternatives stand on everything noted for it."""
    solution_id: str
    standings: List[Standing]      # the deciding metric's first
    crossed: Dict[str, List[Try]]
    short: Dict[str, List[str]]    # alternative -> the gates and floors it doesn't pass
    verdict: Verdict
    reasons: List[str]             # what a person weighs before choosing, the gravest first
    there: Dict[str, List[Try]] = field(default_factory=dict)   # lines crossed that rule an alternative out only where it happened
    never: str = ""                # what must not happen to anyone, as a person answered it
    retired: Set[str] = field(default_factory=set)   # shown with what was noted, and no choice any more
    using: Tuple[str, ...] = ()    # the ways that are done side by side, where there are several

    @property
    def main(self) -> Standing:
        return self.standings[0]

    @property
    def unchecked(self) -> List[str]:
        """What must not happen stands in words, which are compared with no number: how a number that holds for this sign is set."""
        one = self.main
        if not self.never or one.guarded or one.kind != NUMBER or not one.direction or not one.metric.get("metric_id"):
            return []
        return [f"  Not compared with these numbers: “{self.never}” is kept as words. If this sign has a number to keep to ({'at most' if one.direction == 'lower' else 'at least'}), set it:", f"    {one.limit_command()}"]

    @property
    def ahead(self) -> str:
        return self.verdict.ahead

    @property
    def worth(self) -> List[str]:
        """Where several ways are done side by side: whether each was worth it, which comes before their order."""
        said, command = ways_side_by_side.worth_it(self, self.using) if self.using else ("", "")
        return ([f"{self.solution_id}: {said}"] if said else []) + ([f"  {command}"] if command else [])

    def lines(self, selected: str = "", reasons: bool = False) -> List[str]:
        """The comparison as lines to print, a crossed line first; with ``reasons`` each result with what was said about it."""
        out = [f"{self.solution_id}: {impl} crossed a line: " + "; ".join(harm_in_words(t) + (f", raised by {t.by}" if t.by else "") for t in found) for impl, found in sorted({**self.there, **self.crossed}.items())]
        out += [f"{self.solution_id}: {t.impl}: “{(t.happened or t.crossed).removesuffix(ONLY_THERE)}” ({t.date}): {t.taken_back}" for one in self.standings for found in [*one.held.values(), one.aside] for t in found if t.taken_back]
        out += [self.unknown_prevention] if self.unknown_prevention else []
        out += self.worth
        out += [f"must not happen: {self.never}"] if self.never else []
        out += [line for one in self.standings if (line := one.every_way_loses())]
        for one in self.standings:
            out += one.places(self.crossed, self.there, one.verdict.ahead if one.verdict else "")
        for one in self.standings:
            out += self.table(one, selected, reasons)
        return out + self.how_sure() + self.unchecked + ([f"  Note: {CAUTION}"] if reasons and self.ahead and len(self.main.held) > 1 else [])

    @property
    def unknown_prevention(self) -> str:
        """What nobody knows after a harm: whether another way would have prevented it."""
        others = [impl for impl in dict.fromkeys(i for one in self.standings for i in one.held) if impl not in self.crossed and impl not in self.there and impl not in self.retired]
        if not others or not (self.crossed or self.there):
            return ""
        return f"It is not known whether {' or '.join(others)} would have prevented that. Ask those who were there before you choose {others[0] if len(others) == 1 else 'one of them'}."

    @property
    def proposed(self) -> str:
        """The alternative the numbers can propose to a person: one that is ahead beyond chance, not ruled out anywhere, and that doesn't lose. Blank otherwise."""
        return self.verdict.ahead if self.verdict.sure and self.verdict.ahead not in self.there and not self.main.every_way_loses() else ""

    def showed(self, ways: List[str]) -> str:
        """What each alternative showed on the deciding metric, those without a result too."""
        one = self.main
        return "; ".join(f"{impl}: {one.shown(impl) if one.held.get(impl) else 'no result'}" + (" (crossed a line)" if impl in self.crossed else "")
                         for impl in dict.fromkeys(list(one.held) + ways))

    def how_sure(self) -> List[str]:
        """How sure the comparison is, one line for each metric, which it names when there are several."""
        return [f"  How sure{f', “{one.words}”' if len(self.standings) > 1 else ''}: {(one.verdict or self.verdict).text}" for one in self.standings]

    def table(self, one: Standing, selected: str, reasons: bool) -> List[str]:
        turn = 0 if any(map(two_ways, one.held.values())) else {"lower": -1, "higher": 1}.get(one.direction, 0)      # in no order while nobody said which way is better, or one has no average
        better = f"{one.direction} counts as better ({one.why_direction})" if one.direction else "which way is better isn't known yet"
        out = [f"{self.solution_id}, noted by hand: {one.words or 'how it went'}; {better}", *([f"  {one.ranked_by}"] if turn and one.held else [])]
        width = max((len(i) for i in one.held), default=0)
        for impl in sorted(one.held, key=lambda i: (i in self.crossed, -turn * one.mean(i), i)):
            mark = selected and impl in (selected, *self.using)
            marks = (["crossed a line"] if impl in self.crossed else []) + (["below a floor"] if impl in self.short else []) + (["retired"] if impl in self.retired else [])
            out.append(f"  {'*' if mark else ' '} {impl:<{width}}  {one.shown(impl)}" + (f"  [{', '.join(marks)}]" if marks else ""))
            if reasons:
                out += [f"      {told(t)}" for t in one.held[impl][-SHOWN:]]
                out += [f"      and {len(one.held[impl]) - SHOWN} earlier"] if len(one.held[impl]) > SHOWN else []
        out += [f"  {line}" for impl in one.held if (line := one.not_shown_safe(impl))]
        if one.problem:
            out.append(f"  Not ranked: {one.problem}")
        for impl in sorted({t.impl for t in one.aside}):
            old = [t for t in one.aside if t.impl == impl]
            words = one.stood_for(old[-1])
            under = f"from before, when {' and '.join(was_said(what, was) for what, was in words.items())}"
            out.append(f"  Set aside: {len(old)} result{'s' if len(old) > 1 else ''} of {impl} {under}: {newest(old)}. Not averaged with new ones. If they still count: "
                       f"`esoi attest {self.solution_id} {impl} --reason \"WHY THEY STILL COUNT\"`")
        votes = [t for found in one.held.values() for t in found if t.result.of]
        if votes:
            tried = [t for t in votes if not t.each]
            example = (tried or votes)[-1]
            out.append(f"  Counted as: {example.said} is one try, not {figure(example.result.of)} separate answers" + (f"; {amount(len(votes) - len(tried), 'other')} as separate answers" if len(tried) < len(votes) else "")
                       + ". If it was a vote or the like, repeat the same note with --each-separate added, which replaces it" if tried else f"  Counted as: {example.said} is {figure(example.result.of)} separate answers, as noted" + (f", and {amount(len(votes) - 1, 'other result')} in the same way" if len(votes) > 1 else ""))
        return out


def harm_in_words(one: Try) -> str:
    """A crossed line with its day, and its place when it has one: ``a cook quit (2026-12-24, at mall)``."""
    return f"{one.crossed.removesuffix(ONLY_THERE)} ({one.date}" + (f", at {one.condition}" + ("; ruled out only there" if one.only_there else "") if one.condition else "") + ")"


def told(one: Try) -> str:
    """One result with what was said about it: ``9/10 on 2026-12-24, in the north: two were hard to wake``."""
    return f"{one.said} on {one.date}" + (f", {one.condition}" if one.condition else "") + (f": {one.reason}" if one.reason else "") + (f" [crossed: {one.crossed}{f', raised by {one.by}' if one.by else ''}]" if one.crossed else "") + (f" [happened meanwhile: {one.happened}]" if one.happened else "") + (f" [{one.taken_back}]" if one.taken_back else "")


def newest(found: List[Try]) -> str:
    """The newest results as they were noted, and that they are not all."""
    return (f"the last {SHOWN}: " if len(found) > SHOWN else "") + ", ".join(t.said for t in found[-SHOWN:])


def in_words(found: List[Try], unit: str = "", direction: str = "") -> str:
    """One alternative's results in words."""
    count = f"{len(found)} result{'s' if len(found) != 1 else ''}"
    values = [v for t in found for v in t.values]
    said = newest(found)
    if all(t.each and t.result.of for t in found):
        return f"{figure(sum(values))} of {figure(len(values))} ({percent(average(values))}; {count}: {said})"
    if direction == "lower" and set(values) <= {0.0, 1.0} and all(says_how_it_went(t.said) for t in found):
        return f"{figure(len(values) - sum(values))} of {figure(len(values))} went well"
    if set(values) <= {0.0, 1.0} and not any(t.result.of for t in found):
        if any(t.result.kind == NUMBER for t in found):   # an amount of 0 or 1 each time: a count, never pass or fail
            return f"{figure(sum(values), unit)} in {len(values)} {'try' if len(values) == 1 else 'tries'}"
        return f"{figure(sum(values))} of {len(values)}" + (" went well" if direction != "lower" else "")
    if two_ways(found):
        apart, whole = [t for t in found if t.each and t.result.of], [t for t in found if not (t.each and t.result.of)]
        return f"not averaged, because they are counted in two ways ({count}): {', '.join(t.said for t in apart)} as separate answers, {', '.join(t.said for t in whole)} as one try{' each' if len(whole) > 1 else ''}"
    if (amounts := [t for t in found if t.result.kind == NUMBER]) and (shares := [t for t in found if t.result.kind == SHARE]):      # 52 and 50%: an average of the two would be of nothing
        return f"not averaged, because {', '.join(t.said for t in shares)} {'are shares' if len(shares) > 1 else 'is a share'} and {', '.join(t.said for t in amounts)} {'are amounts' if len(amounts) > 1 else 'is an amount'} ({count})"
    mean = figure(average(values), unit) if any(t.result.kind == NUMBER for t in found) else percent(average(values))
    in_time = sorted(found, key=lambda t: t.date)
    ends = f"; the first was {in_time[0].said} on {in_time[0].date}, the latest {in_time[-1].said} on {in_time[-1].date}" if len(found) > 1 else ""      # an average hides practice and a change, so both ends stand beside it
    return f"{mean}" + (" on average" if len(found) > 1 else "") + f" ({count}: {said})" + ends + asked_before_a_number.pooled(found)


def person_reasons(standings: List[Standing], crossed: Dict[str, List[Try]], short: Dict[str, List[str]], verdict: Verdict) -> List[str]:
    """What leaves the choice to a person, the gravest first."""
    main = standings[0]
    out = [f"{impl} crossed a line ({'; '.join(t.crossed for t in found)}), and no number makes up for that" for impl, found in sorted(crossed.items())]
    if loses := main.every_way_loses():
        out.append(loses)
    if main.problem:
        out.append(main.problem)
    if not main.direction and main.held:
        out.append("nobody has said which way is better: say it with the next result, --lower-is-better or --higher-is-better")
    for one in standings:
        if one.unread:
            out.append(f"the stages of “{one.words}” can't be read ({one.unread})")
        if waiting := [s.name for s in one.stages if s.by == "human"]:
            out.append(f"“{one.words}” asks for a person's decision (stage {', '.join(waiting)})")
        if len(standings) > 1 and not one.guarded:
            out.append(f"No {'limit' if one.kind == NUMBER else 'floor'} is written for “{one.words}”, so only people can weigh it against the other: `{one.limit_command()}` writes one")
        out += [line for impl in one.held if impl not in crossed and (line := one.not_shown_safe(impl))]
    if len(leaders := {one.verdict.ahead: one.words for one in standings if one.verdict and one.verdict.ahead and len(one.held) > 1}) > 1:
        out.insert(len(crossed), "one is traded for the other: " + ", ".join(f"{impl} is ahead on “{words}”" for impl, words in leaders.items()))
    if short and not main.problem:
        out.append("not every alternative passes: " + "; ".join(f"{impl} {why[0]}" for impl, why in sorted(short.items()) if impl not in crossed) if set(short) - set(crossed) else "")
    if verdict.asks:
        out.append(f"one thing has to be known first ({verdict.asks.label[:1].lower()}{verdict.asks.label[1:]}), as asked above")
    if verdict.once:
        out.append("it is done one time, so your own sign decides and not a number of tries")
    elif not verdict.sure and not out and main.direction:
        out.append("the best ones are level, so the numbers don't choose between them" if verdict.level else "the numbers can't tell yet" if verdict.fair else "the comparison isn't fair")
    return [reason for reason in out if reason]


def undirected(config: Any, solution_id: str, loaded: Any, found: Optional[Comparison] = None) -> str:
    """The words of the deciding metric when the next result has to say which way is better, else blank."""
    if found:
        return "" if found.main.direction else found.main.words
    words = words_of((metrics_of(loaded, solution_id) or [{}])[0])
    return "" if not words or closed_answers.better(words) else words


def comparison(config: Any, solution_id: str, loaded: Any = None) -> Optional[Comparison]:
    """How a solution's hand-noted alternatives stand, or None when nobody noted a result."""
    noted = tries(config, solution_id)
    if not noted:
        return None
    if loaded is None:
        from esoi.structure.intent_registry import registry
        loaded = registry.load(config)
    from esoi.optimization.leaderboard.switching_policy import policy_for
    metrics, visions = metrics_of(loaded, solution_id) or [{}], visions_of(config)
    known = {m.get("metric_id", "") for m in metrics}
    apart = {m.get("metric_id", ""): [t for t in noted if t.metric_id == m.get("metric_id", "") or (m is metrics[0] and t.metric_id not in known)] for m in metrics}
    standings = [standing_of(config, solution_id, m, apart[m.get("metric_id", "")], loaded, visions) for m in metrics
                 if m is metrics[0] or apart[m.get("metric_id", "")] or any(s.min_pass_rate is not None or s.limit is not None or s.gate == "all-pass" or s.by == "human" for s in cascade_stages.load_stages(config, m)[0])]
    crossed: Dict[str, List[Try]] = {}
    there: Dict[str, List[Try]] = {}
    for one in noted:   # whatever the metric is called today, what must not happen did
        if one.crossed:
            (there if one.only_there else crossed).setdefault(one.impl, []).append(one)
    everyone = dict.fromkeys(t.impl for t in noted)
    short = {impl: why for impl in everyone if (why := [w for s in standings if (w := s.falls_short(impl))])}
    main = standings[0]
    barred, retired = {(impl, t.condition) for impl, found in there.items() for t in found}, retired_ways(loaded.implementations, solution_id)

    def allowed(one: Standing) -> Dict[str, List[Try]]:
        """The results of the alternatives not struck out, without those of a place where one is ruled out."""
        kept = {impl: [t for t in found if (impl, t.condition) not in barred] for impl, found in one.held.items() if impl not in crossed and impl not in retired}
        return {impl: found for impl, found in kept.items() if found}
    said, alpha = answers(config, solution_id), policy_for(config, solution_id).alpha
    never = said.get("never", "")
    untried = [way for i in loaded.implementations if i.get("solution_id") == solution_id and not is_archived(i) and (way := i.get("implementation_id", "").split(":", 1)[-1]) not in (*everyone, *retired)]

    def gate(held: Dict[str, List[Try]]) -> asked_before_a_number.Gate:
        return asked_before_a_number.gate(config, solution_id, held, never)
    using = tuple(both) if len(both := ways_side_by_side.in_use(loaded, solution_id)) > 1 else ()
    left = {impl: found for impl, found in allowed(main).items() if impl not in short}
    if main.problem:
        verdict = Verdict("", False, f"not ranked: {main.problem}")
    elif main.held and not left:
        verdict = Verdict("", False, ("no alternative with a result is left to choose, and not tried yet: " + ", ".join(untried) + ". " if untried else "no alternative is left to choose: ") + "; ".join([f"{i} was retired" for i in sorted(retired) if i in main.held] + [f"{i} crossed a line" for i in sorted(crossed) if i in main.held] + [f"{i} {short[i][0]}" for i in sorted(short) if i not in crossed]))
    elif not using and left and main.direction and closed_answers.pace(said.get("often", "")) == closed_answers.ONCE and all(len(found) == 1 and not found[0].each for found in main.held.values()) and len(left) + len(untried) > 1:
        verdict = by_their_sign(left, untried, main.direction, main.words)
    elif not using and len(left) == 1 and len(main.held) > 1:
        verdict = Verdict(next(iter(left)), False, f"{next(iter(left))} is the only one left to choose, so there is nothing to compare it with" if not untried else
                          f"{next(iter(left))} is the only one left that has a result. Not tried yet: {', '.join(untried)}")
    elif using:
        order = compare(left, main.direction, alpha)
        verdict = Verdict("", False, order.text if not order.means or len(left) < 2 else f"{order.ahead} brought more, and chance alone would rarely give such a gap" if order.sure else "their order may be chance. That matters only if one of them has to go", means=order.means)
    else:
        verdict = compare(left, main.direction, alpha, gate)
    for one in standings:
        one.verdict = verdict if one is main else Verdict("", False, f"not ranked: {one.problem}") if one.problem else compare(
            allowed(one), one.direction, alpha, *([] if using else [gate]))
    reasons = person_reasons(standings, crossed, short, verdict)
    reasons[len(crossed):len(crossed)] = [f"{impl} is ruled out at {', '.join(sorted({t.condition for t in found}))} ({'; '.join(t.crossed.removesuffix(ONLY_THERE) for t in found)}), so it can't be the one way for every place"
                                          for impl, found in sorted(there.items()) if impl not in crossed]
    return Comparison(solution_id, standings, crossed, short, verdict, reasons, there, never, retired, using)


MAY_GO_ON = "WHY IT MAY GO ON, AND WHAT KEEPS IT SAFE"


@dataclass(frozen=True)
class Harm:
    """A crossed line of the way that is in use, which nobody has answered yet."""
    solution_id: str
    impl: str
    what: str
    owners: str
    name: str = ""      # what a person called the way
    using: Tuple[str, ...] = ()      # the ways done side by side, where there are several

    @property
    def text(self) -> str:
        return (f"{self.impl}, {'one of the ways' if self.using else 'the way'} in use for {self.solution_id}, crossed a line: {self.what}. Stop it, keep it or change it? "
                f"{self.owners or 'Whoever answers for it'} decides, before it is used again.")

    def command(self, implementation: str, why: str) -> str:
        return f'esoi override {self.solution_id} --implementation {implementation} --why "{why}" --by NAME --apply'

    @property
    def keep(self) -> str:
        return self.command(self.impl, MAY_GO_ON)

    @property
    def stop(self) -> str:
        return ways_side_by_side.stop_command(self.solution_id, self.impl).replace("WHY\"", "WHAT HAPPENED\"")

    @property
    def changed(self) -> str:
        """The command that adds the same way without what crossed the line."""
        return "".join(changed_way(self.solution_id, self.name or self.impl)[1:])


TAKEN_BACK = "no longer held since "   # what `selected_by` says once a person took their choice back: then nobody has answered the crossed line any more
KNOWING = "knowing that it crossed a line: "   # what a choice made after a crossing says, which answers it


def crossed_since(config: Any, loaded: Any, solution_id: str, impl: str, every: bool = False) -> List[str]:
    """What crossed a line while ``impl`` was used, except what the recorded choice of it already names, unless ``every``."""
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), {})
    said = (row.get("selected_by") or "").rpartition(KNOWING)[2] if KNOWING in (row.get("selected_by") or "") else ""
    answered = said if selected_name(loaded, solution_id) == impl and TAKEN_BACK not in said else str((ways_side_by_side.beside(loaded, solution_id).get(impl) or {}).get("reason") or "").rpartition(KNOWING)[2]
    found = comparison(config, solution_id, loaded)
    harms = [t for t in (found.crossed.get(impl, []) + found.there.get(impl, []) if found else [])]
    return [harm_in_words(t) for t in harms if every or harm_in_words(t) not in answered and f"{t.crossed} ({t.date})" not in answered]


def harms_in_use(config: Any, loaded: Any = None) -> List[Harm]:
    """Every harm noted against a way that is in use and not answered since: what ``esoi check`` and ``esoi next`` say before anything else."""
    from esoi.optimization.leaderboard.noted_by_hand import any_noted
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.record_the_latest_interaction.interactions import owners_for
    if not any_noted(config):
        return []
    loaded = loaded or registry.load(config)
    out = []
    for sid in dict.fromkeys(r.get("solution_id", "") for r in loaded.every_solution()):
        using = ways_side_by_side.in_use(loaded, sid)
        for impl in using:
            if what := crossed_since(config, loaded, sid, impl):
                name = next((i.get("name") or impl for i in loaded.implementations if i.get("implementation_id") == f"{sid}:{impl}"), impl)
                out.append(Harm(sid, impl, "; ".join(what), ", ".join(owners_for(config, sid)[1]), name, tuple(using) if len(using) > 1 else ()))
    return out


def selected_name(loaded: Any, solution_id: str) -> str:
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), {})
    return (row.get("selected") or "").split(":", 1)[-1]


def report(config: Any, solution_id: str, loaded: Any, reasons: bool = False) -> List[str]:
    """The comparison of a solution's hand-noted alternatives as lines to print, with the selection of the specifications marked."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.stale_reasons import stale_reason
    found = comparison(config, solution_id, loaded)
    older = {impl: why for impl, row in joined(config, solution_id).items() if (why := stale_reason(config, component_of(solution_id), row))}
    return found.lines(selected_name(loaded, solution_id), reasons) + [f"  ~ {impl}: {why}. To note how it does now: `esoi attest {solution_id} {impl} --result RESULT`" for impl, why in older.items()] if found else []
