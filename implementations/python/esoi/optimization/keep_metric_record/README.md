# keep_metric_record

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > keep_metric_record

Part of [Pragmatic Optimization](../README.md)

## [Work toward the next milestone](README.md) ([`keep-metric-record`](SPECS.md#keep-metric-record))

**Purpose:** Direct each piece of work to its solution's next priority, and show what it changed.

**Approach:** Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports.

**Out of scope:** The work itself, and the judgement of whether it was good; this solution gives direction and keeps what the metric showed. It's also not a new measurement of the implementation: a reading takes what can be known at once, and a metric that is costly to run stays unread until running it is worthwhile.

- **Problems:**
  - **[Unaccounted improvement](../SPECS.md#prob-improvement-unaccounted):** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- **Ideals:**
  - **[Trustworthy evidence](../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Realized improvement](../SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Search specifications](../../understanding/spec_search/README.md), [Compare implementations by metric](../leaderboard/README.md), [Check result freshness](../when_metrics_are_run/know_what_a_result_measures/README.md), [Measure implementations on real cases](../measurement_harness/README.md), [Run metrics when they can change a decision](../when_metrics_are_run/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi.run("keep-metric-record", '.')`
- **Selected implementation:** **[Readings Taken by a Program](SPECS.md#keep-metric-recordlibrary-modules):** A program reads the metric before and after each piece of work and calls no model. Before the work, it finds in the intent specification the solution the request serves and that solution's next milestone, and reads the solution's metric from its latest current result or from an offline run within a time limit. After the work, it reads the metric again, writes both readings to a ledger of its own, and sets them beside what the worker reported. The source of the specification, the means of reading and the ledger are each given to it, so each can be replaced alone.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-work-toward-the-next-milestone):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: pieces of work, each with the solution and next priority it belongs to and the value its metric truly had before and after. Pass rule: a piece of work passes when it was given the right solution and next priority and the readings kept before and after it are the values the metric truly had. Ensures: Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work. Limits: It sees whether the right metric was read rightly, not whether the work was worth doing. A metric too costly to read at once leaves a piece of work with one reading or none, which counts against the share although nothing went wrong. A difference between two readings may have a cause other than the work.
- Implemented by: [`implementations/python/esoi/optimization/keep_metric_record/answer_in_place.py`](answer_in_place.py), [`implementations/python/esoi/optimization/keep_metric_record/crisis_lines.json`](crisis_lines.json), [`implementations/python/esoi/optimization/keep_metric_record/first_words.py`](first_words.py), [`implementations/python/esoi/optimization/keep_metric_record/in_danger.py`](in_danger.py), [`implementations/python/esoi/optimization/keep_metric_record/interface.py`](interface.py), [`implementations/python/esoi/optimization/keep_metric_record/iteration.py`](iteration.py), [`implementations/python/esoi/optimization/keep_metric_record/metric_meter.py`](metric_meter.py), [`implementations/python/esoi/optimization/keep_metric_record/metric_results.py`](metric_results.py) and 17 more

### Top implementations of Work toward the next milestone

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_record` | 100% (67 of 67 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-work-toward-the-next-milestone)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Understand next focus](README.md) ([`understand-next-focus`](SPECS.md#understand-next-focus))

**Purpose:** Direct present attention where it's most useful.

**Approach:** Find everything that could be applied now for the recipient's intents, put first what the next priority needs, then what comes earlier in applying ESOI, then what is least certain, and return each as a solution interface to apply.

**Out of scope:** Doing the focus (the recipient does it, through the solution returned); the entry for a person with no intent (start-where-owner-is).

- **Problems:**
  - **[Next step unknown](../SPECS.md#prob-next-step-unknown):** Whoever should act next, a person or an AI, cannot tell which solution interface to use or which measurement to make toward a milestone, so progress waits for someone to decide it.
  - **[Progress waits on people](../../SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
  - **[Missing root structure](../../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Lasting progress](../../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
  - **[Rooted intention](../../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Review the impact of a change](../../structure/intent_registry/review_the_impact_of_a_change/README.md), [Interpret a request](../../structure/intent_registry/interpret_a_request/README.md), [Import existing material](../../structure/intent_registry/import_existing_material/README.md), [Hold intent specifications](../../structure/intent_registry/README.md), [Follow application steps](../../ui/the_steps/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi.run("understand-next-focus", ...)`
- **Selected implementation:** **[Needs of the Next Priority](SPECS.md#understand-next-focusneeds-of-the-next-priority):** Reads a situation stated as plain data: the intents in their owner's order, their solutions, what is held for each, their milestones and the work planned. It finds the next priority, then every candidate (work to carry on, answers that are missing, unconfirmed or aged, milestones to look back at, solutions to take on, and gaps in the specification, each with the solution of this library that fills it), and orders them by three rules one after the other: what the next priority needs, the step of applying ESOI, the least certain. It says when the rules leave a tie and which candidates may ask for attention unasked: a gap in a specification may only when the next priority cannot go on without it, or serves it and no work is left.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-understand-next-focus):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the person rates what is proposed 0.75 or more (I knew, or I had not seen it) against the best other thing they could do now. Perspective: the intent owner. Holder: ai, then human.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-understand-next-focus-attention-where-it-matters):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the judge gives a likelihood of 0.75 or more that attention goes and stays where it is most useful. Perspective: each of the perspectives evaluated. Holder: ai, then human.
- **Metric:** **[Ask skeptics to try it](SPECS.md#metric-for-understand-next-focus-would-they-use-it):** Ensures what would stop people from using a project is found and solved before they meet it.
  - **Formula:** [(ask-skeptics-to-try-it, 1)]
  - **Measured by:**
    - **[Ask skeptics to try it](../provide_measuring_solutions/measuring/SPECS.md#ask-skeptics-to-try-it):** Ensures what would stop people from using a project is found and solved before they meet it.
      - **Parameters:** Containing solution: ESOI. Perspectives: the hundred kept with the cases, drawn at random for three and ten; the first thirty for Tier 4. Failing: a flaw met in their own task that clearly justifies "careless", "novice" or "I can't rely on this", and that no supported way takes care of. Bar: it doesn't fail with 3 of 3, 8 of 10, 24 of 30 and 90 of 100.
- Implemented by: [`implementations/python/esoi/optimization/keep_metric_record/answer_in_place.py`](answer_in_place.py), [`implementations/python/esoi/optimization/keep_metric_record/crisis_lines.json`](crisis_lines.json), [`implementations/python/esoi/optimization/keep_metric_record/first_words.py`](first_words.py), [`implementations/python/esoi/optimization/keep_metric_record/in_danger.py`](in_danger.py), [`implementations/python/esoi/optimization/keep_metric_record/interface.py`](interface.py), [`implementations/python/esoi/optimization/keep_metric_record/next_focus.py`](next_focus.py), [`implementations/python/esoi/optimization/keep_metric_record/next_milestone.py`](next_milestone.py), [`implementations/python/esoi/optimization/keep_metric_record/next_step.py`](next_step.py) and 49 more

### Top implementations of Understand next focus

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `needs_first` | 100% (30 of 30 cases) | free |  |
| 2 | `least_certain_first` | 47% (14 of 30 cases) | free |  |

How sure: the lead of `needs_first` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-understand-next-focus)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Know which scope applies now](README.md) ([`know-scope-for-now`](SPECS.md#know-scope-for-now))

**Purpose:** Keep what is next fitting the time of day and week it is asked in.

**Approach:** Read the actor's own schedule, take the most particular block that holds now, and say nothing when no block does.

**Application question:** Which part of your plans is this time for?

**Out of scope:** Making a schedule. Ordering what lies inside a scope.

- **Problems:**
  - **[What is next ignores the time](SPECS.md#prob-next-ignores-the-time):** What is named as next does not fit the time it is asked in, because the person's schedule is not read.
- **Ideals:**
  - **[Greatest difference first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi.run("know-scope-for-now", ...)`
- **Selected implementation:** **[Shortest Block Holding Now](SPECS.md#know-scope-for-nowshortest-block-holding-now):** Rules: of the actor's blocks that hold the moment, their own before everyone's, then the shortest.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-know-which-scope-applies-now):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
- Implemented by: [`implementations/python/esoi/optimization/keep_metric_record/schedule.py`](schedule.py)

### Top implementations of Know which scope applies now

| Implementation | Result | In use |
|---|---|---|
| Shortest Block Holding Now (`shortest-block-holding-now`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-know-which-scope-applies-now)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Readings Taken by a Program](SPECS.md#keep-metric-recordlibrary-modules)** | `keep-metric-record:library-modules` | A program reads the metric before and after each piece of work and calls no model. Before the work, it finds in the intent specification the solution the request serves and that solution's next milestone, and reads the solution's metric from its latest current result or from an offline run within a time limit. After the work, it reads the metric again, writes both readings to a ledger of its own, and sets them beside what the worker reported. The source of the specification, the means of reading and the ledger are each given to it, so each can be replaced alone. | [`interface.py`](interface.py) | selected | [Search specifications](../../understanding/spec_search/README.md), [Compare implementations by metric](../leaderboard/README.md), [Check result freshness](../when_metrics_are_run/know_what_a_result_measures/README.md), [Measure implementations on real cases](../measurement_harness/README.md), [Run metrics when they can change a decision](../when_metrics_are_run/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[esoi next](SPECS.md#understand-next-focusesoi-next)** | `understand-next-focus:esoi-next` | The command line `esoi next [solution / intent / milestone id]` is the interface: it finds the subject, its first milestone not met, and the first measurement toward it, and prints it, with --json for an AI. No code changes for this specification. | [`next_milestone.py`](next_milestone.py) |  | [Review the impact of a change](../../structure/intent_registry/review_the_impact_of_a_change/README.md), [Interpret a request](../../structure/intent_registry/interpret_a_request/README.md), [Import existing material](../../structure/intent_registry/import_existing_material/README.md) |
| **[Needs of the Next Priority](SPECS.md#understand-next-focusneeds-of-the-next-priority)** | `understand-next-focus:needs-of-the-next-priority` | Reads a situation stated as plain data: the intents in their owner's order, their solutions, what is held for each, their milestones and the work planned. It finds the next priority, then every candidate (work to carry on, answers that are missing, unconfirmed or aged, milestones to look back at, solutions to take on, and gaps in the specification, each with the solution of this library that fills it), and orders them by three rules one after the other: what the next priority needs, the step of applying ESOI, the least certain. It says when the rules leave a tie and which candidates may ask for attention unasked: a gap in a specification may only when the next priority cannot go on without it, or serves it and no work is left. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../../structure/intent_registry/README.md), [Follow application steps](../../ui/the_steps/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Shortest Block Holding Now](SPECS.md#know-scope-for-nowshortest-block-holding-now)** | `know-scope-for-now:shortest-block-holding-now` | Rules: of the actor's blocks that hold the moment, their own before everyone's, then the shortest. | [`schedule.py`](schedule.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-work-toward-the-next-milestone):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_record`, 67 of 67 cases)
- **[Measure the share of tries that turned out right](SPECS.md#metric-for-understand-next-focus):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make. (leader `needs_first`, 30 of 30 cases)
- **[Measure the share of tries that turned out right](SPECS.md#metric-for-understand-next-focus-attention-where-it-matters):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make. (leader `same_ai_alone`, 9 of 30 cases)
- **[Ask skeptics to try it](SPECS.md#metric-for-understand-next-focus-would-they-use-it):** Ensures what would stop people from using a project is found and solved before they meet it. (leader `their_usual_way`, 11 of 30 cases)
- **[Check answers against labels](SPECS.md#metric-for-know-which-scope-applies-now):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

## Problems

- **[What is next ignores the time](SPECS.md#prob-next-ignores-the-time):** What is named as next does not fit the time it is asked in, because the person's schedule is not read.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
