# Specifications of plan_in_periods

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

## Problems

### prob-period-filled-by-urgency

<!-- esoi-base: name=62ada1b6 description=5992afb5 who_has_it=e428dc49 significance=eb20b713 impediment=ac10dcb3 constraints=eb0a23cb workarounds=d5918cef solution_ids=35e02505 ideal_ids=298a5e95 parent_problem_ids=0b42a250 -->

**Name:** The period fills with what presses

**Description:** What is urgent or easy is done first in a period, and the step that would change the most has no near date of its own, so it waits.

**Who has it:** People and teams planning a period, and whoever plans it for them.

**Significance:** On one extreme, a step that would pay off for good is put off year after year while upkeep fills every week; on the other extreme, everything else waits while one large thing is chased with no near step.

**Impediment:** Urgency has a date and leverage does not, and the thing with the most leverage is often hard and easy to put off.

**Constraints:** Name one thing, show why, and never write a step or a date without the person.

**Workarounds:** Importance and urgency grids filled in by hand, and advice to do the hardest thing first.

**Solution ids:**
- [choose-highest-leverage](#choose-highest-leverage) (Choose the highest leverage step)

**Ideal ids:**
- [ideal-greatest-difference-first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first) (Greatest difference first)

**Parent problem ids:**
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-dates-stop-saying-what-is-next

<!-- esoi-base: name=11c9d067 description=cf33adf5 who_has_it=8b893305 significance=265c4f0e impediment=d8d72ed9 constraints=464f58bc workarounds=d75627ba solution_ids=e8aed9a0 ideal_ids=298a5e95 parent_problem_ids=0b42a250 -->

**Name:** Dates stop saying what is next

**Description:** Dates are set once and then pass or fall out of order, so they no longer say what to do next, and keeping them right is work or a stream of questions.

**Who has it:** People and teams who plan by date, and the AI that plans for them.

**Significance:** On one extreme, every date is stale and nothing says what is next; on the other extreme, dates move on their own and a promise a person made is silently lost.

**Impediment:** Moving dates by hand costs attention, and moving them automatically overrides what people decided.

**Constraints:** Never move a person's date without a clear reason, show every move with a way back, and ask for nothing.

**Workarounds:** Bulk rescheduling by hand, rolling every overdue item to today, and reminders that ask what to do.

**Solution ids:**
- [keep-next-dates-true](#keep-next-dates-true) (Keep next dates true)

**Ideal ids:**
- [ideal-greatest-difference-first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first) (Greatest difference first)

**Parent problem ids:**
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Solutions

### plan-toward-a-milestone-in-periods

<!-- esoi-base: name=155c3c55 approach=a7e5f54d purpose=5fbbdb34 description=2d6385ca out_of_scope=8b00fde7 measures_of_success=9664c8d7 milestones=38cc9a26 parameters=d2fc0bf5 inputs=dd6606cb outputs=035063d2 effects=dc937b59 usage_notes=3ed336a3 application_question=e3a99ad0 problem_ids=f4bd6eab ideal_ids=8c793225 metric_ids=c3cc166d interface_name=fb71c7a4 authoritative_metric_id=c3cc166d milestones_sentence=5484390d -->

> No implementation is selected yet.

**Name:** Plan toward a milestone in periods

**Approach:** Divide the distance from today's readings to the milestone into goals for shorter periods, each a condition on the same outputs and due within the milestone's target time.

**Purpose:** Show what to reach in each period, from now until a milestone is due.

**Description:** A milestone says what to reach and by when, but not what to reach this month or today. A goal is a condition on the same outputs the milestone uses (a raw value or the normalized score) for one period: a quarter, month, week or day, nested in the goal of the longer period that contains it. The milestone's completion is the last goal, scheduled at its target completion time. A specialization chooses how the distance is divided, for example evenly, front-loaded or by available capacity. The next goal is the unmet goal of the current shortest period, so what is next is known down to the day.

**Out of scope:** Choosing the milestone or its target time, which are the solution's priorities; the actions taken to meet a goal, which are applications of solutions.

**Measures of success:** How often each period's goals are met, and whether meeting them meets the milestone by its target time.

**Milestones:**
- plans-one-milestone [metric=metric-period-goals-met-on-time@tier-3]
  - **Sentence:** Tier 3: one real quest's milestone is planned into goals down to the day, and each period's goals step to the milestone's values by its target time.

**Parameters:**
- periods (decision: which shorter periods to plan in; quarter, month, week and day by default)
- division (decision: how the distance is divided among the periods; evenly over the time left by default)

**Inputs:**
- milestone (contribution: the tier or output values to reach, with its target completion time)
- readings (contribution: the current values of those outputs)

**Outputs:** goals (offer: one condition per period on the same outputs, each nested in the goal of the period that contains it, the last one due at the milestone's target time)

**Effects:** None

**Usage notes:** A product applies it by making its own goals these goals and specializes it when it divides time in another way. Applications of solutions are what meet a goal; they are planned against the goal of the current shortest period.

**Application question:** What stretches of time do you plan in?

**Problem ids:**
- [prob-improvement-unaccounted](../SPECS.md#prob-improvement-unaccounted) (Unaccounted improvement)

**Ideal ids:**
- [ideal-best-available-implementation](../SPECS.md#ideal-best-available-implementation) (Realized improvement)

**Metric ids:**
- [metric-period-goals-met-on-time](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods)

**Interface name:** PeriodPlanning

**Authoritative metric id:** [metric-period-goals-met-on-time](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Specializes, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### choose-highest-leverage

<!-- esoi-base: name=7ff208ef approach=15fd9d3e purpose=be76a9fe description=4cc9d0ff out_of_scope=ff1d999f measures_of_success=6542fd8b milestones=e95fd579 limitations=92a15270 inputs=76c0c64e outputs=5adc9842 effects=dc937b59 usage_notes=fa1219a9 application_question=5711eb98 problem_ids=4980dd62 ideal_ids=298a5e95 metric_ids=26aa5475 interface_name=473f463a implementations=fd972b27 selected=fd972b27 authoritative_metric_id=26aa5475 milestones_sentence=cace8425 -->

> Chosen now: [Top of the Leverage Ranking](#choose-highest-leveragetop-of-leverage-rating) (it is the one selected).

**Name:** Choose the highest leverage step

**Approach:** Name the one thing in scope with the most leverage, say why, and give its next small step a near date that the person confirms.

**Purpose:** Keep what would change the most from being crowded out of a period by what merely presses.

**Description:** When a period is being planned or reviewed, one thing in scope is named as the one that would change the most, with why, and its next small step is proposed with a date inside the period. Nothing is written until the person confirms, and they may change the step or the date, or refuse it. The things next after it are offered to whoever disagrees. Because the step has a near date, it is met by date order like anything else, with no separate list of urgent and important things.

**Out of scope:** Dividing a milestone into goals. Ordering the other work. Writing anything without a confirmation.

**Measures of success:** The person keeps the step, does it within its period, and names it later as worth having done first.

**Milestones:**
- one-review-names-it
  - **Sentence:** Tier 3: one real period review names the thing, its reason and a dated step, and the person confirms it.

**Limitations:** It chooses among what is written down, so a thing nobody has listed is not named.

**Inputs:**
- candidates (the goals, milestones and open matters in scope)
- context (what the person is trying to bring about and what they said matters)
- period (its last day, and today)

**Outputs:**
- chosen (the one thing, why, and its next small step)
- by (the date proposed for that step)
- others (the two next after it)

**Effects:** None

**Usage notes:** Offer it at the start of a period and in its review, one per scope. Show why. Never write the step or a date without the person.

**Application question:** What would change the most if it were done this period?

**Problem ids:**
- [prob-period-filled-by-urgency](#prob-period-filled-by-urgency) (The period fills with what presses)

**Ideal ids:**
- [ideal-greatest-difference-first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first) (Greatest difference first)

**Metric ids:**
- [metric-highest-leverage-kept](#metric-for-choose-the-highest-leverage-step)

**Interface name:** HighestLeverageChoosing

**Implementations:**
- [top-of-leverage-rating](#choose-highest-leveragetop-of-leverage-rating) (Top of the Leverage Ranking)

**Selected:** [top-of-leverage-rating](#choose-highest-leveragetop-of-leverage-rating) (Top of the Leverage Ranking)

**Authoritative metric id:** [metric-highest-leverage-kept](#metric-for-choose-the-highest-leverage-step)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Parameters, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

### keep-next-dates-true

<!-- esoi-base: name=14af2ad7 approach=32ebfb14 purpose=f25438da description=bc39e998 out_of_scope=5d3ec61d measures_of_success=acb143c8 milestones=a3746a2c limitations=1ce2c0ec parameters=0ae78699 outputs=64ec0e51 effects=dc937b59 usage_notes=df7a947e application_question=2f21b2ff problem_ids=c1354c41 ideal_ids=298a5e95 metric_ids=eae06943 interface_name=5f7ea612 implementations=9379db27 selected=9379db27 authoritative_metric_id=eae06943 milestones_sentence=78257acd -->

> Chosen now: [One Call Guarded by Who Set It](#keep-next-dates-trueone-call-guarded-by-who-set-it) (it is the one selected).

**Name:** Keep next dates true

**Approach:** Move a date only when it no longer says what comes next, move a person's own date only for a clear reason, and show every move with why and a way back.

**Purpose:** Keep the order of what comes next right without asking a person to maintain it.

**Description:** What comes next is read from the dates of the next milestones, so a date that has passed or now puts the wrong thing first is moved, with why. Who set a date decides how freely it moves: a date the AI set moves whenever a better one exists, a date a person set, or of unknown origin, only if it passed or keeping it puts the wrong thing first. Each move is listed with the old date and why, so it can be undone. It chooses the moves and writes nothing: whoever uses it applies them for a person who asked to have their dates handled, and offers them to anyone else.

**Out of scope:** Choosing how items without a date are ordered. Deciding what a milestone says. Ordering between items that share a date.

**Measures of success:** The person leaves the moved dates as they are, meets more of the dates, and is asked for nothing.

**Milestones:**
- one-review-keeps-the-move
  - **Sentence:** Tier 3: on one real set of dates every move has a reason the person accepts and none is undone.

**Limitations:** It judges from the milestones' own words and what the person said matters, so a commitment made outside them can be moved unless the person set its date.

**Parameters:**
- items (each with its date and who set it)
- context
- today

**Outputs:** moves (old date, new date, why, the reason allowed)

**Effects:** None

**Usage notes:** Keep who set each date, and count unknown as a person. Never override a date the person just put back. Never turn a move into a request for attention.

**Application question:** Which of these dates no longer says what comes next?

**Problem ids:**
- [prob-dates-stop-saying-what-is-next](#prob-dates-stop-saying-what-is-next) (Dates stop saying what is next)

**Ideal ids:**
- [ideal-greatest-difference-first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first) (Greatest difference first)

**Metric ids:**
- [metric-moves-left-standing](#metric-for-keep-next-dates-true)

**Interface name:** DateKeeping

**Implementations:**
- [one-call-guarded-by-who-set-it](#keep-next-dates-trueone-call-guarded-by-who-set-it) (One Call Guarded by Who Set It)

**Selected:** [one-call-guarded-by-who-set-it](#keep-next-dates-trueone-call-guarded-by-who-set-it) (One Call Guarded by Who Set It)

**Authoritative metric id:** [metric-moves-left-standing](#metric-for-keep-next-dates-true)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Inputs, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### choose-highest-leverage:top-of-leverage-rating

<!-- esoi-base: name=cbfdf3d4 description=a0b861c3 advantages=2a41c370 disadvantages=371966de artifacts=519da574 solution_id=35e02505 uses_solution_ids=f9f8fa38 -->

**Name:** Top of the Leverage Ranking

**Description:** Takes the first place of Measure leverage, and dates its next small step as many days ahead as the rating said it needs, never after the period ends.

**Advantages:** One call, and the reason shown is the one the rating was given for.

**Disadvantages:** It names what the rating ranks first even when the difference from the second is small.

**Artifacts:**
- [implementations/python/esoi/optimization/plan_in_periods/interface.py::TopOfLeverageRating](interface.py)

**Solution id:** [choose-highest-leverage](#choose-highest-leverage) (Choose the highest leverage step)

**Uses solution ids:**
- [measure-leverage](../provide_measuring_solutions/measuring/leverage/SPECS.md#measure-leverage) (Measure leverage)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### keep-next-dates-true:one-call-guarded-by-who-set-it

<!-- esoi-base: name=21ab1ec8 description=eec6e1bd advantages=a911544c disadvantages=7482df6c artifacts=c6f34c64 solution_id=e8aed9a0 uses_solution_ids=06474cab -->

**Name:** One Call Guarded by Who Set It

**Description:** One model call sees every dated item and proposes moves. Code then drops any move of a person's date that neither passed nor changes its order with the item named as the reason.

**Advantages:** One call, and what a person's date is protected from does not depend on the model obeying.

**Disadvantages:** Whether the named item really matters more is still the model's judgement.

**Artifacts:**
- [implementations/python/esoi/optimization/plan_in_periods/keep_dates.py::OneCallGuardedByWhoSetIt](keep_dates.py)

**Solution id:** [keep-next-dates-true](#keep-next-dates-true) (Keep next dates true)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Choose the highest leverage step

<!-- esoi-base: purpose=d8e89c9e cascading_conditionals=b9357e3c formula=6d3b68c5 solution_ids=35e02505 measuring_solution_ids=06a1716c command=fef0e32b parent_metric_ids=3845908f cascading_conditionals_instruction=5bf03307 cascading_conditionals_pass=8757d4af cascading_conditionals_when=6a7c5d7a parameters=4cb4732a -->

**Metric id:** metric-highest-leverage-kept · **Measures:** [choose-highest-leverage](#choose-highest-leverage)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** Ensures the step named is one the person takes on and does within its period.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first tier questions.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Tests with no model: the date stays within the period and after today.
  - **Pass:** Every test passes.
  - **When:** On every change to the code.
- one-review [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real period review.
  - **Pass:** The person confirms the step.
  - **When:** After the form tier passes.
- kept [sample=full | real=yes | tier=final | by=human]
  - **Instruction:** Over the adopting product's reviews, the share of named steps the person adds and completes in the period.
  - **Pass:** More than half of named steps are done within their period.
  - **When:** After a season of reviews.

**Solution ids:**
- [choose-highest-leverage](#choose-highest-leverage) (Choose the highest leverage step)

**Measuring solution ids:**
- [labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Command:** python -m pytest implementations/python/tests/test_leverage.py

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

**Parameters:**

- **Check answers against labels** ([labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** What would you accept as a right answer in each of your cases?
  - **Answer:** Cases: a period's candidates and what matters. Accepted answer: the step the person added.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Run policy ids.

### Metric for Keep next dates true

<!-- esoi-base: purpose=f4887fc4 cascading_conditionals=b9357e3c formula=6d3b68c5 solution_ids=e8aed9a0 measuring_solution_ids=06a1716c command=35134495 parent_metric_ids=3845908f cascading_conditionals_instruction=18bcf2b8 cascading_conditionals_pass=bf3eb093 cascading_conditionals_when=ee707ffa parameters=55703c16 -->

**Metric id:** metric-moves-left-standing · **Measures:** [keep-next-dates-true](#keep-next-dates-true)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** Ensures a moved date is one the person would have moved.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first tier questions.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Tests with no model: a person's date moves only when passed or reordering.
  - **Pass:** Every test passes.
  - **When:** On every change to the code.
- one-review [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real set of dates.
  - **Pass:** No move is undone.
  - **When:** After the form tier passes.
- kept [sample=full | real=yes | tier=final | by=human]
  - **Instruction:** Over the adopting product's moves, the share the person neither undoes nor changes.
  - **Pass:** More than nine in ten moves are left standing.
  - **When:** After a month of moves.

**Solution ids:**
- [keep-next-dates-true](#keep-next-dates-true) (Keep next dates true)

**Measuring solution ids:**
- [labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Command:** python -m pytest implementations/python/tests/test_keep_dates.py

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

**Parameters:**

- **Check answers against labels** ([labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** What would you accept as a right answer in each of your cases?
  - **Answer:** Cases: a set of dated items and what matters. Accepted answer: the moves the person leaves standing.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Run policy ids.
