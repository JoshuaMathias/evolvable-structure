# Choosing by metric

The point of keeping alternatives is that the authoritative metric, chosen by the solution's definition, picks the one
that runs, so nobody has to settle it by reading and debating each alternative. Judgment and other perspectives still
matter: they define the problems, ideals and metric, and they propose and improve the alternatives the metric compares.

The metric is one number that says which alternative is best across all factors, and a cascade estimates that same number at rising
cost: [a cascade runs one criterion](a-cascade-runs-one-criterion.md) ([how to write one](../how-to/write-a-cascade-that-stays-one-number.md)).

What a metric should include (outcome, cost, time, risk gates, abstention, freshness) and three ways to lean on other people's or a
foundation's metrics are in [what a metric includes](what-a-metric-includes.md).

## Run alternatives on the same cases

A metric is a set of cases and a way to score an implementation on them. Each implementation is run on the same cases and
the result is recorded with the commit, a hash of the case files and the sample (blank for the full set). For a program, only results
with the same case hash and the same sample are compared, because running both on the same cases is always possible: 458 of 1,137
cases is not comparable with 12 of a 40-case sample.

Two groups of different people can't be the same cases, and they are still evidence when chance and the conditions are the same for both. Note each group with
[`esoi attest --each-separate`](../reference/attest.md#noting-a-result-by-hand), which compares the two counts and says how sure the difference is.

## A metric is carried out by a solution

A metric is a specification tied to one particular solution (`solution_ids`, the one it measures), and a solution carries it out: the metric's name,
purpose and limitations are the fields of that measuring solution, named in the metric's `measuring_solution_ids`. The metric keeps its `record`, its
cascading conditionals, its `switching_tier` and its `expiration`, and gives the measuring solutions' parameters its answers to their application questions
(`parameters`, a JSON object from solution id to answer, or plain text for one). A metric that still holds name, purpose and limitations itself keeps working
(advisory S68); `esoi migrate metrics` moves them. See [the metric template](../reference/templates/metric.md).

A foundational measuring solution is a way of measuring, not a thing measured. Scoring a case set as a share passed with its interval, a judge reading
output against written criteria, a scripted check of a contract and pooling outside evidence by its past agreement are ways of measuring: metrics in
unrelated domains use them, each with its own parameters. What a project measures (how often an assistant handles a request right, how often a search finds
what an answer needs) is the metric of one of its solutions, which names those ways of measuring and answers their application questions. The test for a
proposed foundation: would a metric in an unrelated domain use it with different parameters? If its text names the objects of one domain, it is that
domain's metric, and its measuring solutions are the ways of measuring it combines. A way of measuring that holds in any domain belongs in this library; one
that holds only for one kind of system (a model judge for AI systems, for example) belongs in the library for that kind of system.

### Whose cases they are

Cases belong to a solution's metric, and measuring solutions use them:

- **A case** is a situation one solution has to handle, such as "a guest books for two nights in April".
- **A measuring solution** is a way to measure that many metrics use. It says what a case must look like, how many there are, how they are chosen and how each is scored. It holds none of the cases of the solutions it measures.
- **A metric** puts the two together: this measuring solution, with these parameters, on these cases.

Change the cases and you ask something else of this one solution. Improve the measuring solution and every metric that uses it measures better.

A measuring solution is a solution too, so its own metric has cases of its own: pairs where it is known which one is better, to see whether it scores that one higher. Cases can also be used again, by a narrower solution from the one it specializes, and by a metric that builds on another.

## Every metric outputs a number

Every metric outputs a number, so they are all the same kind. A rule that holds or does not, such as "a write stays inside
its folder", is measured as the pass rate on its cases. Implementations are ranked by the metric. When a solution has more
than one metric, its `authoritative_metric_id` names the one that decides which implementation is best; the others can be
combined with it, for example with cost or time.

A solution with a single implementation has nothing to be compared with, so its cases must be able to fail: it keeps a
deliberately naive baseline in its component's `broken/` folder, and the cases must fail it. That proves the cases can tell
good from naive.

A solution none of whose metrics has a command that records a run (`esoi run <component> --impl <name>`) is a specification: defined, with alternatives, but not measured
yet. That is derived from the missing run and never declared. Its next step is a milestone, a value of its metric.

## Who beats whom: the highest result wins, and the verdict says how sure we are

The authoritative metric decides, and it is responsible for everything that matters to the solution. If cost, speed or simplicity
matter, they belong inside the metric (a balanced score with written weights is one way), not in a separate rule here.

The library's rule is one sentence: **the arm with the highest result on the authoritative metric at the latest comparable stage
wins and is selected, significant or not.** Repeated runs of the same code count as one result. When a lead is no larger than chance,
[a rating of how well each fits the structure](../how-to/judge-structure-fit.md#steps) can settle it afterwards; nothing waits for that. A new solution with no end users yet should still use the best thing it has, and so
should a solution whose lead is measured at a cheap stage because the costly stages have not been reached. Exactly equal results
keep the selected arm. What changes with the evidence is the wording of the verdict, never the choice:

- **Significant lead.** "b is better than a (0.75 against 0.5; two-sided exact McNemar test, p=0.00635,
  12 of 40 cases disagree)". Here b alone passes 11 of the 12 and a alone passes 1.
- **Best guess.** "b is ahead of a, but not by enough to expect the same on other cases (0.7 against 0.567; two-sided exact McNemar test, p=0.125,
  4 of 30 cases disagree); more cases would settle it". Here b alone
  passes all 4.

When both arms have per-case results on the same cases (`esoi run --record` keeps them in `per_case.csv`), the leaderboard asks
the question a scientist would:

1. **Look only at the cases where the two arms differ.** A case both handle the same way says nothing about which is better.
2. **Is the split of those cases one that a fair coin would rarely give?** For pass or fail per case this is the exact paired McNemar test. For a
   metric that is a score per case (the balanced score), it is the same question asked of the size of each difference, so that one large lead can outweigh several small ones: how often would the differences add up to this much if the sign of each were a coin flip? With very many different scores the figure comes from 100,000 random flips, and the verdict says so. When the scorer gives every case a `score` between 0 and 1, those are what is compared. The test is two-sided: the arm that leads
   is read from the same data, so the p-value allows for a lead either way (4 cases to 0 gives p=0.125, not 0.0625). With several rivals,
   Holm's correction raises the p-values so that looking at many rivals does not manufacture a significant lead. Looking again at another
   sample size of the same cases also costs: the significance level, 0.05 by default, is shared among the looks, and p must be below
   0.0304 at the first look, 0.0076 at the second and 0.00338 at the third. Nothing is corrected when cases are added to the set, runs are repeated, or results noted by hand, and somebody looks after each and stops at a good moment: that misleads more often than the figure says (in a trial with two
   equal ways, about 6 times in 100 over ten looks at a growing set, about 9 over ten repeated runs, and about 10 in 100 over 30 notes each), so decide beforehand how many there will be. The verdict says it where cases or runs were added.
3. **Only totals?** If per-case rows are missing but both arms have pass counts on the same cases and sample, Fisher's exact
   two-sided test on the two totals is used instead. It is unpaired: it cannot use the fact that both arms saw the same cases, so it usually
   needs a bigger gap. The verdict names the test it used and says that it is unpaired.
4. **No test possible?** A figure with no case counts (a balanced score recorded as one number, a public figure, one judgement) is
   compared on the point estimate and labelled a best guess.

**The case is the unit of evidence.** Running the same five cases three times gives five cases, not fifteen. Repeats steady the estimate of each case, so
they are averaged within the case and the test still counts each case once. They are compared over the same number of runs of both arms; when the log no longer
holds every run of a case, its newest outcome is used. Where the scores count more runs than p does, the verdict says which of the two did better in the runs that p compares. A run that only replays earlier results is no new run and is not counted at all. To
learn more, add cases.

**The cases are taken as independent.** The p-value cannot see that they are not. When AI judges of one model family score the cases, they share blind spots, so thirty
judgements carry less than thirty independent people would, and p is too small. A cascade stage marked `by=ai` or `by=both` with a `lead=significant` requirement says so in its
verdict; for any other metric judged by an AI, read p with that in mind and check the judges against people.

Where cases belong together, such as the hours of one day, give each a `together` (in `esoi compare`, `--together COLUMN`): the leads of a group are added up, and each group is one in the test.

One procedure decides everywhere: a cascade stage that asks for `lead=significant:0.05` uses the same test, with the same corrections, as `esoi leaderboard`.

Every pass rate is shown with its 95% Wilson interval, and every verdict with the difference between the two arms, which shows how little a small sample says.

### Size the highest stage so a difference can reach significance

A best guess turns into evidence by measuring more cases, never by a margin. So size the highest cascade stage so that a meaningful
difference between arms could be significant there. The library invents no power threshold: the verdict's p and its count of
disagreeing cases show when a stage cannot settle it. If a stage keeps returning "4 of 30 cases disagree", the stage is too small
for the differences that matter, and the next stage should be larger. A solution whose highest stage always reads "best guess"
is telling you its metric cannot yet separate its arms. For a new solution that is fine: it uses the leader meanwhile.

### Stricter policy for production, optional

A solution with production end users may not want to move on a best guess. In `esoi.toml`, a `[switching]` table sets the project's
policy and a `[switching.<solution id>]` table sets one solution's, which overrides the project:

```
[switching]
alpha = 0.01                  # what counts as significant (a lower level than 0.05)
[switching.my-solution]
require_significance = true   # the selected arm stays until a rival is significantly better
min_cases = 30                # shared cases needed before a lead can count as significant
require_stage = "whole"       # a cascade stage the winner must have a result at (checked when promoting)
```

`require_significance = true` is the opt-in: with it, a lead that is not significant is a TIE and the verdict says so ("b is not
shown better than a (p=0.125, 4 of 30 cases disagree); more cases would settle it"). `alpha` and `min_cases` set what counts as
significant, so by themselves they only change the wording of a verdict; with `require_significance` they decide whether the
selected arm stays. A looser value than ESOI's own is refused when the configuration is read. The verdict names the requirement that kept the
selected arm, for example "it is significant at alpha 0.05 but the solution requires alpha 0.01".

### Keep cases out of the choice, optional

Whoever picks the best of many ways picks partly the luckiest, so its result on the same cases is too high. A share of the cases can be kept out of the choice:

```
[selection]
holdout = 0.3                 # from 0 (the default, no case kept out) to below 1
```

The leader is then chosen on the other cases, and the verdict's figures are of the cases held out ("0.9 against 0.5 on the 12 cases held out"), while the lines
beside it show each result on all cases. A switch needs a lead on both parts. Each result has to be recorded case by case (`esoi run --record`); without that, or with no
case in one of the parts, there is no verdict. A case stays in its part when cases are added.

### Switch at a tier that is sufficient for you, optional

Higher tiers can be expensive or slow. An end user of a solution may state which tier is sufficient for switching to the best implementation, in
the `esoi.toml` of the project that uses it (`[switching]` for every solution, `[switching.<solution id>]` for one, which overrides the project):

```
[switching.my-solution]
sufficient_tier = "staged"    # a stage name, a tier number ("2") or "final"
```

A metric may mark a default in its own list (`sufficient=yes` on one stage, for example `staged [sample=sample | real=yes | gate=competitive | sufficient=yes]`),
checked where the list is read; the solutions that use the metric take it, and a `sufficient_tier` the end user states always overrides it. Without either, the latest tier ever
run decides: the best implementation is the one with the highest unexpired result at the latest tier run. An implementation that leads at an earlier tier and has no result at the
latest one does not replace it. For example, if the old implementation A passed tiers 1 to 4 and the new B beat it on tier 1 only, callers keep A, and `esoi cascade` and `esoi leaderboard`
report B as the challenger ("B leads A at tier 1 and is not yet measured at tier 4") and name the tier worth running on it next. B replaces A once it is run at the later tier and leads
there, or at once when a sufficient tier at or below tier 1 is stated. The one exception protects the selected implementation: when it scored higher than the leader at an earlier tier
they share and has not itself been run at the latest tier, it is kept until measured at that tier (an archived implementation is never kept). With a stated tier, the best implementation is decided at that tier among the implementations that
have a result there, even when a later tier has only been run on the selected one. A later tier's results still supersede when they exist for the same
versions of the code (the same commit, `stage_standings.same_code`) of two or more of those implementations; results at a later tier on older code do not. A tier the cascade
does not have is an error where the setting is read. `esoi cascade` says "decided at <tier>, the tier stated as sufficient for switching", and the
page line reads "The metric's leader at <tier>, the tier stated as sufficient for switching, is ...".

A slice verdict for one circumstance (see [measure per circumstance](../how-to/measure-per-circumstance.md)) always requires
significance, because an add-on must show its marginal value over the baseline.

`esoi select --promote` follows the same verdict. The mathematics is in `esoi/optimization/leaderboard/stats.py`, standard library only.

Whether a consumer takes a new selection the day it ships is the consumer's choice, not the library's: see
[pin selections for production and update on your schedule](../how-to/pin-selections-for-production.md).

## Verdicts

For a selected implementation, comparing it with its rivals on the same cases gives one of four verdicts.

| Verdict | Meaning |
|---|---|
| WIN | It has the highest result; the verdict says whether the lead is significant or a best guess |
| TIE | Exactly equal to a rival, or the policy requires significance and no lead is significant; the selection stays, and the verdict says what would settle it |
| LOSS | A rival has a higher result (significant, or a best guess); adopt it or write down why not |
| UNMEASURED | No rival was measured on the same cases |

## Adopting the winner

A LOSS is a decision, and `esoi select --promote` makes it from the evidence: it switches the solution's `selected` and writes
the reason beside it, or, where the solution's `promotion` cell says `proposal`, prints exactly that for a person (empty means the metric decides). It only acts on rows with a
`cases_sha`, scored on the same cases and sample, whose results are current. See
[declare, call, measure, promote](graceful-selection.md).

A person's override comes first: what someone chose with `esoi override` stays selected until a person lifts it (`esoi override ID --lift
--why TEXT --apply`), and results that disagree only propose a switch, with the recorded reason. The results it was decided on are written beside it, and `esoi check` is content with it
until one of them changes; then the same command decides again. A waiver of S10 or S33 excuses the finding until somebody removes it. Results that people noted by hand
never select by themselves; a person decides with them in view ([when the results choose](../reference/attest.md#when-the-results-choose-and-when-a-person-does)).

## Stand-ins

A metric must be meaningfully real (see [a metric must be meaningfully real](metrics-must-be-real.md), rule S31): a stand-in
arm is for unit-testing plumbing and for the harness's own tests, and `esoi check` reports a metric whose arm declares
`SIMULATED = True`.

An arm that meters a deterministic stand-in for a model declares `SIMULATED = True`: it spends nothing, so it records cost 0.0
and model `simulated`, and it is compared on model calls. A missing price alone never makes an arm free or paid.

## Reference arms

Some implementations are not rivals. An **ablation** is part of a candidate measured alone, and a **validity** arm checks the
metric itself, so neither is offered as the thing to adopt. Mark each by the first word of its description. There is no baseline
mark: a simple arm someone might plausibly ship is an ordinary implementation that competes on the one balanced metric, and wins
when the metric says so (if it should not win, the metric lacks a factor).

## Cascading conditionals

A metric that costs to run lists its stages, cheapest first, in its `cascading_conditionals` field. A stage names which
results belong to it (`sample`, `real`), what a result must show before the next stage is worth running (`gate`,
`min-pass-rate`) and when a result expires (`max-age-days`), all machine-read keys in one bracket:

```
offline [sample=full | real=no | gate=all-pass] > staged [sample=sample | real=yes | gate=competitive | max-age-days=90] > whole [sample=full | real=yes]
```

A conditional's own text (what it does, how its rating is defined, what passing means in words, and only the condition it is
worth running under) is never crammed into the bracket, since prose can hold ` > `, ` | ` or `]`: see [a cascading
conditional's fields](../reference/cascading-conditional-fields.md) for `instruction`, `rating`, `pass` and the narrowed
`when`, and where they are stored, shown and edited.

`esoi cascade [SOLUTION]` shows, for every implementation, the result at each stage (a stage that was not run says so; it
is never estimated), which implementation the cascade chooses, and the next stage worth running with the `esoi run` line
that records it. Downstream users take the implementation with the highest result at the latest stage that has been run,
unless the selected implementation scored higher at an earlier stage it shares with that leader and has not been run at the latest one: it
is kept until measured there. Another implementation that merely led an earlier stage is reported as a challenger and chosen only once it is run at the latest stage. A result expires when the measured code or the cases changed, or when it is older than the
stage allows; an expired result counts as not run. Rule S32 checks that the list can be read and S33 that `selected` is the
implementation the cascade chooses.

A stage with `kind=idea` and a `scale` needs no implementation: qualitative questions about an idea are answered and converted to
a number by ratings or weights. It evaluates ideas before anything is built; like `public` it claims no results row and needs no
gate.

**No number without a defined meaning.** This holds wherever a judgement becomes a number: a tier 1 rating, an expert review's level,
a rating in a findings file (rule S60), a public evidence grade. Nobody, an AI least of all, writes a rating as a bare number. The
metric's `scale` states what is judged and defines every value a rating can take; each question is answered with one defined level and
a reason, and the number is computed from the levels by their rank (0 for the worst, 1 for the best, in the scale's stated direction),
weighted by the metric's own questions (`esoi.optimization.leaderboard.rating_scale`). A recorded rating that is a bare number, a level
the scale does not define, or answers to other questions or weights than the metric's own, never counts.

A scale is `;`-separated parts, read exactly or not at all: `construct:`, `object:`, `domain:`, `levels because:` (why this many levels),
`direction:`, one `<value> means <meaning>` per level (optionally with a representative phrase, `<value> (<Phrase>) means <meaning>`), `n/a means <...>` for the unscored answer "the domain says too little to judge",
`questions: <question> = <weight>, ...` with `weights because:` (or `questions: cases`, one equally weighted question per case of the
metric's component; without either, ESOI's default questions apply: half the weight on the metric's purpose, half shared by the
solution's problems and ideals), `areas: <Area>, ...` naming each question's rating area with `<value> for <Area> (<Phrase>) means <meaning>` for
what a value means in that area (below), and `pass: <level>`. `default`, `metric-fit`, `content-quality` (the root foundation for content in any medium), `writing-quality` (built on it) and `specification-quality` (the root scale for any
specification, built on `writing-quality`; the chain exists because precision, efficiency and clarity do not depend on words). A second, separate hierarchy is for effective measurement: `measurement-quality` (validity, reliability, economy of a measure) is its root and `rating-quality` builds on it to judge a rating scale only (`esoi.rate_scale(scale, [(level, reason), ...])` rates one); `metric-fit` follows under `measurement-quality` once it is re-rated on five levels are named scales, and a named scale may add parts
(`scale=default; pass: 0.75`). A scale that starts with `content-quality` or `writing-quality` replaces the parts it writes instead of repeating them, so each application
gives its own object and its own meaning for every value in every area; the values stay the base's and `pass:` and `floor:` may only be raised. The `default` levels, for a "How likely would ..." question about an implementation's specification:

| Level | Meaning |
|---|---|
| 0 | Its specification leaves out or contradicts what the question names: nothing in it would bring that about. |
| 0.25 | Its specification touches what the question names only in part or in passing, with no mechanism for the rest. |
| 0.5 | Its specification gives a plausible mechanism for what the question names, but a major part of it is left open. |
| 0.75 | Its specification gives a concrete mechanism for every part of what the question names, and only details are left open. |
| 1 | Its specification gives a concrete mechanism for every part of what the question names and shows, within the domain, why it works. |
| n/a | Not scored: the specifications in the domain say too little about what the question names to judge it. |

**Every rating is made from an intent's perspective.** A rater acts as the owner of an intent: by default the intent the rated specification
belongs to, which is assumed and not recorded, so an ordinary rating carries no extra data. A rating made from a parent intent's
perspective names that intent (`perspective=`; it must be the specification's own intent or one above it), and the brief opens by naming the
intent the rater acts for, with its vision statement. Which judgement counts: a person's over an AI's, then a parent intent's
perspective over a child's (the skill's principle 10: the perspective of a parent intent's owner can override the design choices,
ratings or specifications of a child), then the newest.

**Passing tier 1 is defined levels or a decision, never a free number.** The judgement that counts is the owner's (an AI acting as
owner, or a person, whose rating is the owner's unless it says `role="rater"`): a person's over an AI's, and within each the newest,
rating or choice alike, so a person's later rating undoes an AI's choice. A rater's rating and a blind rating are data the owner weighs. It passes when it is a rating with no
answer `n/a` (that means "cannot judge yet"), no answer below the scale's `floor:` level (so a weak answer cannot hide in the average;
a scale that passes on balance over several questions without a `floor:` is rule S32's finding, and a floor above the pass is refused),
and the weighted answers at least the `pass:` level's position on balance; or when it is the intent owner's explicit choice,
`esoi.tier_one_choose(cfg, metric_id, arm, reason, ...)`, a decision with its reason that claims no likelihood. A choice made over a
counted rating that does not pass records that it overrides it, and rule S63 lists it. An idea stage with `min-pass-rate` is rule S32's
finding. A metric's metric rates on the `metric-fit` scale: one holistic question on construct validity (the solution's purpose covered,
resistance to being won without doing the job, cases like the ones the solution meets), four levels each describing all of it, its
domain including the metric's recorded runs (the brief lists them, each marked current or stale), and a pass at "valid in design but not
yet shown". Its boundaries are one test each: whether the design measures what the solution needs at all, whether it measures all of
it and closes the ways to score well without the job, and whether runs on representative cases show it. A rating counts only against
the anchors the scale has now; when a scale's levels are rewritten, its ratings are made again, and S63 says why a rating stopped
counting.

**A value means the same thing in every rating area, and each area says what that is for it.** When a scale's questions rate
different areas (precision, efficiency and clarity of a specification, say), the base levels state the principle of each value: what
0.75 represents on the scale, whatever is rated. That is what makes values comparable across areas, so they can be weighed together
and a floor can hold for all of them. Each area then gives its own description of every value, following that principle in its own
terms, because a description written for one area misdescribes another ("every word carries meaning" describes efficiency, not precision).
An area's descriptions say how much of the quality is present, in the same terms at every level, so the wording rises with the value
(few, about half, most, nearly every, every) and never switches to describing the fault. A rater reads the area's description; the brief shows the base beside it. Every value also carries a representative phrase, often
one word (`0.75 (Sound) means ...`, `0.75 for Efficiency (Dense) means ...`), so a level is understood at a glance; the
base phrase is neutral across areas and each area has its own. This is the standard for any metric with more than one rating: a
scale that declares several questions declares their areas, names every base value and describes every value for every area, and a
scale that does not is rule S32's finding (the owner, 2026-12-12: "the values are comparable across ratings. But each need
their own description that follows the principle of what each value represents on the scale").

**Every rating has a scope, and every level covers all of it.** A scale states what psychometrics asks of a rating scale before its
levels, and each level is an anchor that describes the whole construct at that level for the object, not one facet of it, so two raters
reading the same level picture the same overall state. A scale with no construct is refused; one missing its object, domain or
`levels because:` is rule S32's finding.

| Psychometrics expects | Where ESOI specifies it |
|---|---|
| Construct definition | `construct:` in the scale |
| Object of measurement | `object:` in the scale |
| Content domain | `domain:` in the scale, and the brief, which shows the rater exactly that evidence |
| Anchored levels, holistic | every value with a meaning written for the whole construct, and for each rating area where the questions rate different areas; no other value accepted; `n/a` unscored |
| Rater instructions | the brief: construct, object, domain, every level, the metric's questions with their weights and the reason for them |
| Granularity | `levels because:`, the fewest levels that separate the implementations selection must choose between (S63 finds ties) |
| Reliability | `tier_one.pooled_agreement`: quadratic weighted kappa with a 95 percent bootstrap interval (`stats.CONFIDENCE`, the one level every interval of the library shares) between the owner's rating and a blind second rating of the same specification (one made without seeing the owner's answers, `blind=True`), pooled over every metric that rates on the same scale, a person's blind ratings (reliability) apart from a second AI's (consistency between models, never reliability). A scale stays "reliability untested" in S63 until ten pooled comparisons with a person's blind ratings exist, and S63 lists one below 0.4. A blind rating that falls on the other side of the pass level from the owner's holds tier 1: a person's blind dissent until a person's judgement answers it, a second AI's until the owner re-rates naming it (`answering=`) or a person judges. Re-recording the same levels lifts nothing |
| Validity | `esoi.tier_one_validity`: Spearman's rank correlation between tier 1 scores and the highest tier each implementation reached, over the implementations that ran above tier 1 (one the tier 1 gate held back would be scored by the gate itself). Below three such implementations, validity is untested and reported as such; under a gate that runs only what tier 1 passed, it is restricted to those. A metric's metric has no higher tier, so its validity is untested |

**What a rating costs.** Writing a scale is a one-time cost per metric, and most metrics write none: `default` (an implementation's
specification) and `metric-fit` (a metric's validity) are named scales a metric names, adding only its `pass:` and, where it matters,
`floor:`. A rating costs one answer per question: ESOI's default questions are one per linked problem and ideal plus the purpose,
`metric-fit` is one, and a metric whose levels describe a share of its cases asks one question per kind of case (`questions: case
kinds`), not one per case. An AI rating reads a brief of a few thousand tokens. A person rates only to override, or blind for
reliability on a few implementations, never every rating. The checks add well under a tenth of a second to `esoi check`; a gate
decision reads results and their staleness once per state of the repository (`tiers.remembered`), so repeated decisions in one process
take a fraction of a second.

**How many levels a scale has is chosen, not fixed.** The right number is the fewest that separate the implementations the metric
must choose between. Too few, and implementations that differ land on one level, so the rating cannot choose; too many, and the levels
claim a precision no rater applies reliably, so the score carries noise. `default` is a starting point only. Advisory rule S63 finds the
first case in the ratings themselves: implementations of one solution answered at the same level on every question, where a level
needs splitting. Write a level for each distinction that would change which implementation is selected, and no more.

### Standard tiers

Every stage has a tier, the skill's standard for cascading conditionals (principle 10). Write it as `tier=N` or `tier=final`, or
leave it to be inferred: an idea stage is tier 1, a free stage (`real=no`) tier 2, a later free stage on the full set tier 4 (the
sufficient edge cases of a deterministic solution), fewer than 30 sampled cases tier 3, any other
stage tier 4, never below the stage before it, and the last stage `final` once an earlier stage is tier 4. Several stages may share a
tier (one, three and ten cases are all tier 3); a tier is passed when every stage of it passed. Written tiers never fall, `final`
is the last stage, and public evidence has no tier.

| Tier | What it measures | The question it answers | Stops at a failing case by default |
|---|---|---|---|
| 1 | The idea, before implementation: ESOI's default questions, each answered with a defined level of the scale and a reason (`scale=default`), half the weight on the metric's purpose and half shared by the solution's problems and ideals | How likely would the implementation achieve the purpose of this metric through implementing the solution? | never |
| 2 | Free checks on the implementation: unit tests, a formal review, a syntax check, a policy | How likely is it that the implementation correctly implements its specification? | never |
| 3 | A real case end to end, mocking nothing relevant to the purpose ([what counts as real](metrics-must-be-real.md#what-real-means)) | How likely is it that the implementation works as intended? | never |
| 4 | 30 diverse representative cases, or sufficient edge cases when deterministic | How likely does the implementation correctly handle a diverse set of cases? | yes, while one implementation is under consideration |
| 5 | 100 cases that cover every relevant kind of use and of perspective, chosen by a documented way | | never |
| 6+ | Whatever lies between, as needed: 300 cases, then 1,000 | | never |
| final | As objective as possible, within the solution's scope | | never |

**Each tier has a solution of its own, with its defaults and guidance.** A stage that names it in `applies=` needs no other word, and whatever the stage does write wins:

```
primary-use [applies=measure-primary-use] > diverse [applies=measure-diverse-perspectives | sample=sample:50]
```

The first is one real case that has to pass, from the perspective of an end user. The second is tier 4 with 50 cases in place of 30, of which 90% have to pass.

| Tier | It asks, in plain words | Solution |
|---|---|---|
| 1 | Is it worth trying? | [Measure idea quality](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-idea-quality): the alternatives side by side, before anything is built |
| 2 | Is the implementation itself high quality? | [Measure artifact quality](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-artifact-quality): critical thinking and the free checks |
| 3 | Does it work for its primary use case? | [Measure primary use](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-primary-use): tried through the solution's interface |
| 4 | Does it hold for people and situations that differ? | [Measure diverse perspectives](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-diverse-perspectives) |
| 5 | Is any kind of use or any point of view left out? | [Measure comprehensive perspectives](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-comprehensive-perspectives) |
| 6+ | Does it keep holding at a larger scale? | [Measure scaled robustness](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scaled-robustness) |
| final | What happens when people really rely on it? | [Measure reality](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-reality) |

`esoi cascade` names the solution of every tier a metric has, and `esoi next` that of the next measurement, also for a stage that applies nothing.

**When the perspectives are complete** is settled by [Measure perspective coverage](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage). List the kinds of use and the kinds of perspective first, and have someone who hasn't seen the lists make their own. Ask each perspective: would it argue
that there is a better option than all the existing alternatives, justified by data or evidence that has not been proven wrong? They are complete when the second look finds no kind missing, every kind on both lists was heard, and each such argument is answered,
by comparing its option or by evidence that shows it wrong. A voice that fits no kind shows that a list lacks one. In code: `esoi.run("measure-perspective-coverage", {"uses": ..., "perspectives": ..., "heard": ..., "second_look": ...})`.

A tier's question is what its stage's result answers. Tiers 2 to 4 answer it with measured results against the stage's bar, never by
someone writing a number; a stage that is itself a judgement (a formal review, an expert model) answers each question with a level of a
defined scale and a reason, as tier 1 does (the expert review of Structure Quality uses four levels, each describing a whole dimension).

**A tier is a quality gate.** A stage is passed when its accuracy (cases passed over cases, pooled over repeats; never the balanced
score, which mixes in cost and time) clears an absolute bar, `gate=all-pass` or `min-pass-rate`, and
meets every other condition its gate states: `competitive` (no other implementation has a strictly better comparable result at the
stage) and `inherits` (the foundation's stage passed). A stage that states no absolute bar is never passed, whatever its result,
so a cascade that should gate work writes one on every stage, the final one included (`esoi cascade` lists the stages that state
none). An expired or stale result counts as not run. When an arm's latest result at a stage covers other cases or another sample than the reference run (the one scored on the most cases), the arm is compared on its most recent counting result at that stage that was scored on the same cases and sample, and the decision notes say which row. Stages that share a tier gate each other in order: a stage may run only when
every stage before it passed. A solution that names an `authoritative_metric_id` is gated by that metric alone.

**Tier 1** is the intent owner's perspective with the full specification in view. In most work an AI acts as the intent owner and
makes the call; a person can override it. `esoi.tier_one_brief(cfg, metric_id, arm)` gives the rater the intent, the solution with
its problems and ideals, the specification rated, the questions with their weights and the scale, and the overrides people made to
earlier AI ratings of the metric, so the AI learns from them. A rating is recorded with
`esoi.record_tier_one(cfg, metric_id, arm, [(level, reason), ...], judge="ai" | "human", role="owner" | "rater", by=...,
evidence=...)`, one defined level and reason per question, in `tier_one_ratings.csv` beside the results log. The rating keeps every
answer with its level's meaning and its reason, the score they come to, and the digest of the specification rated: it counts only while
that specification is unchanged. Tier 1 passes when the counted rating clears the idea stage's `min-pass-rate`, or, with none written, when
the owner chose the implementation explicitly (every answer at the scale's top level in the `owner` role, an AI's or a person's). It is overridden only by a higher tier that
passed: a failing result above it does not override the owner's rejection.

**Whose judgement it is.** Every judgement recorded for a metric, a tier 1 rating or a correction of a case, carries the same
provenance, so what came from a person and what came from an AI are always told apart (`esoi.optimization.leaderboard.provenance`):
`judge` (`ai` or `human`), `role` (`owner` or `rater`), `by`, `evidence` and `date`. A person's judgement overrides an AI's and
counts when it names who (`by`) and where their own words are (`evidence`). A program that must not take a written claim on trust,
such as a study's policy gate, names a verifier that checks a person's evidence at its source (`[tier_one] verifier =
"module:function"` in `esoi.toml` or `[tool.esoi.tier_one]`); only an answer of exactly `(True, ...)` accepts. A gate whose policy
needs a person's decision, not an AI's, also sets `owner = "human"` in that table: then only a verified person's judgement in the
owner role decides, for tier 1 (whether by explicit choice or by clearing the floor) and for case corrections alike. `owner =
"human"` without a `verifier` is refused, since a required person's word that nobody checks would be a written claim taken on trust. A rater's judgement, AI or person, is data the owner weighs and
decides nothing.
`provenance.counts(rows)` says how much came from people and how much from an AI.

**Stopping and who performs a stage.** `stop=failure`, `stop=failures:N` (after N failing cases), `stop=failure-if-one` or
`stop=never` overrides the stop default. `by=ai`, `by=human`, `by=both` (the two together) or `by=either` (an AI or a person,
whichever is available) says who performs a stage; `esoi cascade` shows it. On
the tier 1 stage, `by=human` requires a person's decision: an AI's rating, even as owner, does not pass it, no higher result
stands in for the person, and the metric's case corrections need a person's decision too. Like `owner = "human"`, it needs a
`[tier_one] verifier`; without one the tiers refuse, with the reason. `esoi run` refuses the cases of a tier while an earlier stage has not passed for the
implementation ([gate work by tier](../how-to/gate-work-by-tier.md)). A recorded run (`esoi run --record`)
follows the stop rule of the stage it is a run of; when it stops, its row is recorded with a `stopped` column and no slice or
per-case rows, and is never a stage's result or a ranking's evidence, so its stage is not passed. Where a run
may spend money it stops at its first failure under every stage except one that says `stop=never` or is the final tier; `--keep-going "reason"` runs every case
([when that pays](when-metrics-are-run.md#when-to-run-every-case-past-its-failures)).

Other programs read tiers through `esoi.passed_tier`, `esoi.tier_allowed` and `esoi.tier_status`
([gate work by tier](../how-to/gate-work-by-tier.md)); `esoi cascade` prints each stage's tier.

### Where metric recursion stops

A metric is itself an implementation, and a solution may have several alternative metrics; the intent owner chooses among them
(principle 4). A metric's metric is a `metrics.csv` row naming the metrics it evaluates in `measures_metric_ids`: its arms are
those metric ids, its cascade is by default one tier 1 stage the intent owner rates, and those ratings say which metric fits the
solution. It needs no command and no `solution_ids`. Where recursion stops depends on the solution:

- A solution that calls a model (a recorded run of its arms called one, or an arm declares it may) has its metric checked: by a
  metric's metric, or by a validity arm (the metric's own offline check that it tells good from bad), which is a higher tier of that
  check.
- A metric's metric stops at tier 1.
- A solution that calls no model stops at a single metric, with no metric's metric.

Owners and people also improve a metric through its dataset, by labelling cases and choosing which cases count. They record it in
`case_corrections.csv` beside the component's cases, one row per correction (`case_id,field,value,judge,role,by,evidence,date`,
the standard provenance above, so an AI's relabelling and a person's are told apart): a `field`
(dotted for a nested one, such as `expect.eq.answer`) takes the person's `value` when the cases load, and `field=include` with
`no` takes a case out of the metric. The labels as written stay in the case file, so the AI's labels and the people's corrections
are both kept (`case_corrections.pairs` lists them side by side for whatever learns to label better). A person's correction counts
under the same rule as any person's judgement; only the owner's rows apply, a rater's being kept to learn from; and
`esoi.tier_status` lists each case taken out with whose judgement took it out. A correction names a field the case already has; one that adds a field says so with a leading `+`. A row with `field=confirmed` (`esoi labels --confirm`) says that a person found a label right; it changes no case, so results keep counting. Otherwise the file is part of the case
set, so a correction stales every result recorded before it; a row that fails any of this stops the run.
Advisory rule S62 informs where the
specifications depart from this default, and when the owner has not rated a metric a metric's metric names; it never fails the check.

### Which changes need rescoring

Which code changes make a result stale is the repository's staleness rule ([choose when a result is
stale](../how-to/choose-when-a-result-is-stale.md)). A metric may narrow it: `rescore_ignores` on `metrics.csv` lists file globs
(joined by `;`) whose changes never require rescoring that metric's results, such as notes or fixtures outside the cases. Results
belong to a component, so a file is ignored only when every metric that runs the component ignores it, and never when it is code
being measured: a file any implementation specification of the component's solutions names, or one the `import_closure` rule counts
for the arm. A stale
result is rerun only when what it teaches is worth its cost (the metric run policy, `esoi run --stale --for-decision`).

### Archived implementations

An implementation that may have become inaccessible, or that is simply no longer a candidate, is archived rather than deleted:
write a date and the reason in an optional `archived` column of `implementations.csv` (`2026-12-11 superseded by the index`).
Its specification and its results stay, for history. No metric run is expected of it (`esoi run --stale` skips it), the cascade and rule
S10 never choose it, the tiers refuse it, rule S33 reports a solution whose `selected` is archived, and it is not counted among the
implementations under consideration (which decides tier 4's stop on failure). The tiers decide per solution; the cascade's choice
leaves out an arm name only when every specification naming it is archived.

### What lead a challenger needs

By default the highest result at the stage the choice rests on wins, however small its lead. A stage may declare the lead a
challenger needs instead, with three more keys in the same `[key=value | key=value]` brackets (no specification field is added, and a
stage without them behaves as before):

```
whole [sample=full | real=yes | lead=significant:0.05 | lead-on=code:margin:0.1 | tie-break=cost_usd:low,seconds:low]
```

| Key | Value | Meaning |
|---|---|---|
| `lead` | `any` (default), `margin:<x>`, `significant:<alpha>`, joined by `+` when all must hold | What the arm with the highest result needs over another arm to beat it. `margin:<x>` is an absolute difference in the stage's score (the balanced score, else the pass rate). `significant:<alpha>` needs a higher result that is significant at `alpha` by the leaderboard's own test ([above](#who-beats-whom-the-highest-result-wins-and-the-verdict-says-how-sure-we-are)): two-sided, paired by case, corrected for the other arms and for earlier looks. Repeated runs of a case count as one case and replayed runs count for nothing. Without per-case results the test is unpaired, and the output says so. |
| `lead-on` | `<part>:<requirement>`, several joined by `,` | The same requirement scoped to a part of the cases, which must also hold. A part is a circumstance of the project (`circumstances.csv`: a filter on a case's kind, tag or any other field of a case), whose derived rows the harness already records for every run, so a part is tested the same way, on its own cases. An arm with no recorded rows for the part has not shown its lead there. Rule S32 reports a part that is not a circumstance of the component. |
| `tie-break` | `<field>:<low\|high>`, several joined by `,` | Used when the leader's lead is not shown over some arms. The leader and those arms are contenders, and the one best on the first field per case wins, then the next. A field is `cost_usd`, `seconds`, `model_calls`, `tokens_in` or `tokens_out`, divided by the cases of a run; a figure the row does not record is never read as zero and sorts last. With no tie-break the selected arm stays when it is a contender (the conservative choice), else the leader is chosen. |
| `requires` | `<component>[@<key>][:<floor>[:<runs>]]` (floor a pass rate or `peer`), several joined by `,` | Gates the stage on other components' recorded rows (another metric's cases, or this one's). An arm is selectable only with a counting result of each named component that has at least `runs` repeated runs and a pooled pass rate of at least `floor` (a blank floor asks for runs only). With `@<key>` the arm is judged by the component's run made with it as a variant (`base@key=arm`), which is how a child solution's arm is held to its parent's whole result. While no arm has the runs yet the requirement is skipped, so a measurement nobody has made yet blocks nobody. With the floor `peer` (`<component>[@<key>]:peer[:<runs>]`) the arm needs no number: it is selectable unless its pooled pass rate is significantly lower than the best arm's with a counting result there (two-sided exact Fisher test on the pass counts of one run, averaged over its repeats, so each case counts once; it is unpaired and not corrected for several arms; at the stage's `lead=significant:<alpha>` alpha, else 0.05); a single arm with a result meets it, and the blocked message names both rates and p. Prefer `peer` to an absolute floor: a floor set at a target no arm has reached blocks every arm, so the metric chooses nothing and a hand-set default stays. |

The metric as a whole is judged by its deciding stage, the latest stage that has a counting result, so the requirement on that
stage is the one that applies. One function (`stage_standings.decide`, reached through `decision_for`) makes the choice for rule
S10, rule S33, `esoi cascade`, `esoi leaderboard` and `esoi select`, so they cannot disagree, and each says in a short phrase why the
selected arm stands, for example `lead 25/27 vs 24/27 not significant at 0.05; b cheaper per case`. The choice is not transitive in
general: contenders are the arms the leader has no shown lead over, not arms that tie with each other.

### Expiration

A metric's optional `expiration` field answers "when do metrics need to be rerun?": `never` (the default when nothing is set),
a number of days such as `90 days`, or a sentence such as "when the wording changes". ESOI counts days. It can't watch a sentence, so whoever wrote it decides when it has come true. A project sets a default for all its metrics in `esoi.toml`, which a metric overrides:

```
[expiration]
default = "180 days"
```

Precedence, most specific first: the stage's `max-age-days`, the metric's `expiration`, the project's `[expiration] default`, and
with none of them a result never expires by age (`cascade.load_stages` applies it). A metric can say `never` against a project
default. Expiration is not staleness: a result whose implementation, cases or measured code changed is stale and counts as not run
whatever the expiration says (which files count as measured code is the staleness rule, see
[When metrics are run](when-metrics-are-run.md#staleness-and-expiration)); a stale row informs and is re-run when a decision depends on it. Expiration only decides when a result that
is still current is asked for again, and it applies through the cascade (a metric with no `cascading_conditionals` has no stages to
expire). Expiring the costly later stages lets an improved implementation be selected quickly from the earlier, cheaper ones; that
is not recommended for a high-stakes production system, which should instead require a significant gain
(`require_significance`, above) and pin its selections with [`esoi lock`](../how-to/pin-selections-for-production.md).

Guidance: the expected order of the stages is in [the first stage needs no model](first-stage-needs-no-model.md).

## When to run

Running a metric costs time and sometimes money, and a result only supports a decision while it is current. See
[when-metrics-are-run.md](when-metrics-are-run.md).

## Humility

We do not know what is best, so we let metrics decide, and even then a metric is a limited approximation of an intent
that words express imperfectly, and the intent itself may or may not be worthwhile. When the metric and your judgment
disagree, treat the disagreement as information: about the metric, and possibly about the intent. A metric can itself be
a solution with alternative implementations (including versions of its cases), so refine it, and keep the old version
so past results stay comparable. Perspectives are implementations too: collaboration and other points of view are how
better alternatives arrive.

Before a candidate has a result of its own, which candidates are worth building is a judgement too: the
`approach-choice` measure (a child of `critical-thinking`, in `understanding/approach_choice/`) forecasts each one's
likelihood from three parts, its effectiveness (the evidence for its kind, read in the intent's context), the perspectives
considered and the skill of what carries it, and the metric's results later test that forecast. It is never added to the metric's result.
