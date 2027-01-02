# plan_in_periods

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > plan_in_periods

Part of [Pragmatic Optimization](../README.md)

## [Plan toward a milestone in periods](README.md) ([`plan-toward-a-milestone-in-periods`](SPECS.md#plan-toward-a-milestone-in-periods))

**Purpose:** Show what to reach in each period, from now until a milestone is due.

**Approach:** Divide the distance from today's readings to the milestone into goals for shorter periods, each a condition on the same outputs and due within the milestone's target time.

**Application question:** What stretches of time do you plan in?

**Out of scope:** Choosing the milestone or its target time, which are the solution's priorities; the actions taken to meet a goal, which are applications of solutions.

- **Problems:**
  - **[Unaccounted improvement](../SPECS.md#prob-improvement-unaccounted):** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- **Ideals:**
  - **[Realized improvement](../SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure the share of tries that turned out right](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share.share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a goal of a period is met by the end of that period. Period: the period planned in. Perspective: the person whose goal it is.
- Implemented by: [`implementations/python/evaluation/components/plan_toward_a_milestone_in_periods/cases.csv`](../../../evaluation/components/plan_toward_a_milestone_in_periods/cases.csv)

### Top implementations of Plan toward a milestone in periods


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Choose the highest leverage step](README.md) ([`choose-highest-leverage`](SPECS.md#choose-highest-leverage))

**Purpose:** Keep what would change the most from being crowded out of a period by what merely presses.

**Approach:** Name the one thing in scope with the most leverage, say why, and give its next small step a near date that the person confirms.

**Application question:** What would change the most if it were done this period?

**Out of scope:** Dividing a milestone into goals. Ordering the other work. Writing anything without a confirmation.

- **Problems:**
  - **[The period fills with what presses](SPECS.md#prob-period-filled-by-urgency):** What is urgent or easy is done first in a period, and the step that would change the most has no near date of its own, so it waits.
- **Ideals:**
  - **[Greatest difference first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Measure leverage](../provide_measuring_solutions/measuring/leverage/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi.run("choose-highest-leverage", ...)`
- **Selected implementation:** **[Top of the Leverage Ranking](SPECS.md#choose-highest-leveragetop-of-leverage-rating):** Takes the first place of Measure leverage, and dates its next small step as many days ahead as the rating said it needs, never after the period ends.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-choose-the-highest-leverage-step):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Cases: a period's candidates and what matters. Accepted answer: the step the person added.
- Implemented by: [`implementations/python/esoi/optimization/plan_in_periods/interface.py`](interface.py)

### Top implementations of Choose the highest leverage step

| Implementation | Result | In use |
|---|---|---|
| Top of the Leverage Ranking (`top-of-leverage-rating`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-choose-the-highest-leverage-step)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Keep next dates true](README.md) ([`keep-next-dates-true`](SPECS.md#keep-next-dates-true))

**Purpose:** Keep the order of what comes next right without asking a person to maintain it.

**Approach:** Move a date only when it no longer says what comes next, move a person's own date only for a clear reason, and show every move with why and a way back.

**Application question:** Which of these dates no longer says what comes next?

**Out of scope:** Choosing how items without a date are ordered. Deciding what a milestone says. Ordering between items that share a date.

- **Problems:**
  - **[Dates stop saying what is next](SPECS.md#prob-dates-stop-saying-what-is-next):** Dates are set once and then pass or fall out of order, so they no longer say what to do next, and keeping them right is work or a stream of questions.
- **Ideals:**
  - **[Greatest difference first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi.run("keep-next-dates-true", ...)`
- **Selected implementation:** **[One Call Guarded by Who Set It](SPECS.md#keep-next-dates-trueone-call-guarded-by-who-set-it):** One model call sees every dated item and proposes moves. Code then drops any move of a person's date that neither passed nor changes its order with the item named as the reason.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-keep-next-dates-true):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Cases: a set of dated items and what matters. Accepted answer: the moves the person leaves standing.
- Implemented by: [`implementations/python/esoi/optimization/plan_in_periods/keep_dates.py`](keep_dates.py)

### Top implementations of Keep next dates true

| Implementation | Result | In use |
|---|---|---|
| One Call Guarded by Who Set It (`one-call-guarded-by-who-set-it`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-keep-next-dates-true)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Settle what is next in a period](README.md) ([`settle-what-is-next-in-a-period`](SPECS.md#settle-what-is-next-in-a-period))

**Purpose:** Let anyone look at any length of time and leave knowing what comes first in it.

**Approach:** Settle one focus from several perspectives, what each branch is responsible for, and the purpose of each shorter stretch one level down, and leave everything else until that stretch begins.

**Application question:** What comes first for you in this period?

**Out of scope:** Dividing a measured milestone into goals. What is done inside a shorter stretch. Writing anything without a confirmation.

- **Problems:**
  - **[Too much to face at once](SPECS.md#prob-long-period-too-much-to-face):** The longer the period, the more has gathered to decide in it, so its review is put off or ends without one clear thing that comes first.
  - **[The period fills with what presses](SPECS.md#prob-period-filled-by-urgency):** What is urgent or easy is done first in a period, and the step that would change the most has no near date of its own, so it waits.
- **Ideals:**
  - **[Greatest difference first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi.run("settle-what-is-next-in-a-period", ...)`
- **Selected implementation:** **[One Call Checked Against What Was Given](SPECS.md#settle-what-is-next-in-a-periodone-call-checked-against-what-was-given):** One model call settles focus, branches and parts against each other, and a second reads the draft against what was given and mends only what does not hold. Code drops every branch, part, person and source that was not given, lets one branch lead, keeps the first step near, and lists what was forgotten. A redraft changes what was asked and what follows from it, and says what changed.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-settle-what-is-next-in-a-period):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Cases: lives with what is known of them, at every level of period. Accepted answer: all settled, every claim found in what was given.
- Implemented by: [`implementations/python/esoi/optimization/plan_in_periods/settle_period.py`](settle_period.py)

### Top implementations of Settle what is next in a period

| Implementation | Result | In use |
|---|---|---|
| One Call Checked Against What Was Given (`one-call-checked-against-what-was-given`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-settle-what-is-next-in-a-period)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Top of the Leverage Ranking](SPECS.md#choose-highest-leveragetop-of-leverage-rating)** | `choose-highest-leverage:top-of-leverage-rating` | Takes the first place of Measure leverage, and dates its next small step as many days ahead as the rating said it needs, never after the period ends. | [`interface.py`](interface.py) | selected | [Measure leverage](../provide_measuring_solutions/measuring/leverage/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[One Call Guarded by Who Set It](SPECS.md#keep-next-dates-trueone-call-guarded-by-who-set-it)** | `keep-next-dates-true:one-call-guarded-by-who-set-it` | One model call sees every dated item and proposes moves. Code then drops any move of a person's date that neither passed nor changes its order with the item named as the reason. | [`keep_dates.py`](keep_dates.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[One Call Checked Against What Was Given](SPECS.md#settle-what-is-next-in-a-periodone-call-checked-against-what-was-given)** | `settle-what-is-next-in-a-period:one-call-checked-against-what-was-given` | One model call settles focus, branches and parts against each other, and a second reads the draft against what was given and mends only what does not hold. Code drops every branch, part, person and source that was not given, lets one branch lead, keeps the first step near, and lists what was forgotten. A redraft changes what was asked and what follows from it, and says what changed. | [`settle_period.py`](settle_period.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-choose-the-highest-leverage-step):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
- **[Check answers against labels](SPECS.md#metric-for-keep-next-dates-true):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
- **[Check answers against labels](SPECS.md#metric-for-settle-what-is-next-in-a-period):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

## Problems

- **[The period fills with what presses](SPECS.md#prob-period-filled-by-urgency):** What is urgent or easy is done first in a period, and the step that would change the most has no near date of its own, so it waits.
- **[Dates stop saying what is next](SPECS.md#prob-dates-stop-saying-what-is-next):** Dates are set once and then pass or fall out of order, so they no longer say what to do next, and keeping them right is work or a stream of questions.
- **[Too much to face at once](SPECS.md#prob-long-period-too-much-to-face):** The longer the period, the more has gathered to decide in it, so its review is put off or ends without one clear thing that comes first.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
