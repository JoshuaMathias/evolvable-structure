# Specifications of plan_in_periods

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

## Solutions

### plan-toward-a-milestone-in-periods

<!-- esoi-base: name=155c3c55 approach=a7e5f54d purpose=5fbbdb34 description=2d6385ca out_of_scope=8b00fde7 measures_of_success=9664c8d7 milestones=38cc9a26 parameters=d2fc0bf5 inputs=dd6606cb outputs=035063d2 effects=dc937b59 usage_notes=3ed336a3 application_question=5d7c3c27 problem_ids=f4bd6eab ideal_ids=8c793225 metric_ids=c3cc166d interface_name=fb71c7a4 authoritative_metric_id=c3cc166d milestones_sentence=5484390d specializes=5048992d -->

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

**Application question:** In which periods should the milestone be planned, and how should the distance be divided?

**Problem ids:**
- [prob-improvement-unaccounted](../SPECS.md#prob-improvement-unaccounted) (Unaccounted improvement)

**Ideal ids:**
- [ideal-best-available-implementation](../SPECS.md#ideal-best-available-implementation) (Realized improvement)

**Metric ids:**
- [metric-period-goals-met-on-time](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods)

**Interface name:** PeriodPlanning

**Authoritative metric id:** [metric-period-goals-met-on-time](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods)

**Specializes:** evolve-way-of-working

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.
