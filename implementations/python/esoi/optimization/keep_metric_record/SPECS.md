# Specifications of keep_metric_record

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

## Problems

### prob-next-ignores-the-time

<!-- esoi-base: name=53e4d8ad description=5babf3b5 who_has_it=58b87d5c significance=b6090c6a solution_ids=66f6d23d ideal_ids=298a5e95 parent_problem_ids=0b42a250 -->

**Name:** What is next ignores the time

**Description:** What is named as next does not fit the time it is asked in, because the person's schedule is not read.

**Who has it:** People and agents who keep set times for parts of their work.

**Significance:** On one extreme, set times and habits are ignored and never take hold; on the other extreme, a schedule blocks what cannot wait.

**Solution ids:**
- [know-scope-for-now](#know-scope-for-now) (Know which scope applies now)

**Ideal ids:**
- [ideal-greatest-difference-first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first) (Greatest difference first)

**Parent problem ids:**
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Impediment, Constraints, Workarounds, Parent ideal ids.

## Solutions

### keep-metric-record

<!-- esoi-base: name=6c31a664 approach=88d3e854 purpose=92f8f35f description=3d930e8e out_of_scope=d254737d measures_of_success=4f02f581 milestones=c2950ff5 knowledge=c02faef6 tags=5c7bc81a parameters=5024ed43 inputs=e517cb86 outputs=6ea8982e effects=b8050926 usage_notes=92bd7184 problem_ids=f4bd6eab ideal_ids=92916a86 metric_ids=c12fd2ba interface_name=1bc9c8ae implementations=976f0c60 selected=976f0c60 authoritative_metric_id=c12fd2ba ideal_ids_limitations=6ae5467c milestones_sentence=8d83373f -->

> Chosen now: [Readings Taken by a Program](#keep-metric-recordlibrary-modules) (it is the one selected and it leads the metric, 67 of 67 cases).

**Name:** Work toward the next milestone

**Approach:** Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports.

**Purpose:** Direct each piece of work to its solution's next priority, and show what it changed.

**Description:** Work on an implementation creates value only where it moves the metric of the solution it serves, and whoever does the work is the least independent witness of whether it did. Each piece of work is given the solution it serves and that solution's next priority before it begins, so direction needs no further instruction. The solution's metric is read before the work and again after it, by a means independent of whoever does the work, and both readings are kept. Progress is then judged from what the metric showed, and what the worker reports is kept beside it, so any disagreement between the two is evident. Reading the metric never holds the work back: where a reading would take more than a moment, the work goes on without it.

**Out of scope:** The work itself, and the judgement of whether it was good; this solution gives direction and keeps what the metric showed. It's also not a new measurement of the implementation: a reading takes what can be known at once, and a metric that is costly to run stays unread until running it is worthwhile.

**Measures of success:** The share of pieces of work whose direction and effect on the metric are known independently of whoever did the work.

**Milestones:**
- case-made-metric [met=2026-10-30]
  - **Sentence:** Every case made for the metric, each a piece of work with a known right outcome, is accounted for at no cost.
- real-piece-work
  - **Sentence:** For one real piece of work, its intent owner confirms the priority it was given and both readings of the metric.
- across-real-pieces
  - **Sentence:** Across 30 real pieces of work in 5 diverse solutions, all are accounted for, a greater share than through the best available baseline of the worker's own report, and each one that was not on the way has improved how work is directed and read.
- human-intent-owners
  - **Sentence:** Human intent owners of 5 intents find that the accounts of 30 pieces of work on their intents match what they then observed.

**Knowledge:**
- Most changes believed to be improvements are found, when measured, not to improve the metric they were meant for, so each piece of work is measured before and after. *(evidence; Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments, 2020)* <!-- k-keep-metric-record-1 -->
- A specific goal with feedback on progress raises performance more than an urging to do one's best, so each piece of work is given its next milestone and shown what it changed. *(evidence; Locke and Latham, Building a Practically Useful Theory of Goal Setting and Task Motivation, 2002)* <!-- k-keep-metric-record-2 -->
- Every application of ESOI reports the relevant metric result before and after the change, and a solution's milestones are the priorities that all effort serves. *(assumption; Chosen by the author; the Purpose section and principle 1 in the skill)* <!-- k-keep-metric-record-3 -->
- The record field of a metric is short and says only what the number itself is. How a metric's output differs from the record field, when a solution can have several metrics and the solutions a metric uses can change, is to be stated as a rule before the field is relied on. *(lesson; person:the author, 2026-12-16 (said twice, the second time asking for the rule to be clarified))* <!-- k-keep-metric-record-4 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** metric_reading_means (The means of reading a metric (its latest current result, or a reading made without spending); its latest current result by default), reading_time_limit (The time a reading may take; 15 seconds by default)

**Inputs:** work_request (The request for the work), intent_specification (The intent specification), kept_results (The results already kept for the solution's metric)

**Outputs:** before_work (Before the work: the solution the request serves, its next milestone and its metric, for the worker's brief), after_work (After the work: for each metric, its reading before and after, the difference, what the worker reported, and whether the two disagree)

**Effects:** keeps_readings (Keeps the readings of each piece of work), time_limited_reading (A reading made without spending stays within its time limit)

**Usage notes:** Create one `MetricIteration` for each piece of work; call `begin` before the first attempt and `finish` after the last. A request that fits no single solution is given no direction, and a metric that cannot be read at once is given no reading. See docs/how-to/measure-before-and-after.md.

**Problem ids:**
- [prob-improvement-unaccounted](../SPECS.md#prob-improvement-unaccounted) (Unaccounted improvement)

**Ideal ids:**
- [ideal-trustworthy-evidence](../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-best-available-implementation](../SPECS.md#ideal-best-available-implementation) (Realized improvement)
  - **Limitations:** Whether an improvement comes into use for those who depend on the solution is outside the measurement, which ends at what the work changed in the metric.

**Metric ids:**
- [metric-keep-metric-record](#metric-for-work-toward-the-next-milestone)

**Interface name:** MetricRecordKeeping;MetricMeter;MetricLedger;SliceSource

**Implementations:**
- [library-modules](#keep-metric-recordlibrary-modules) (Readings Taken by a Program)

**Selected:** [library-modules](#keep-metric-recordlibrary-modules) (Readings Taken by a Program)

**Authoritative metric id:** [metric-keep-metric-record](#metric-for-work-toward-the-next-milestone)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Application question, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

### understand-next-focus

<!-- esoi-base: name=ac3abcb3 approach=8b186c80 purpose=10b23abc description=ccabe2c3 out_of_scope=24f6e30e measures_of_success=f895a465 milestones=ead9b0bd knowledge=1f626460 parameters=38f71004 inputs=754f6eae outputs=f08353dd effects=436e9d2b usage_notes=55ef668f problem_ids=de7c4411 ideal_ids=26a989c7 metric_ids=1d4e4bbe interface_name=a70d35ee implementations=58c36e0d selected=3dcd9d7a authoritative_metric_id=b1f8e4ae milestones_sentence=695a5fa1 -->

> Chosen now: [Needs of the Next Priority](#understand-next-focusneeds-of-the-next-priority) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Understand next focus

**Approach:** Find everything that could be applied now for the recipient's intents, put first what the next priority needs, then what comes earlier in applying ESOI, then what is least certain, and return each as a solution interface to apply.

**Purpose:** Direct present attention where it's most useful.

**Description:** Whoever needs to know what to do next, a person or an AI, should get it by asking for the next step, and the answer is always a solution interface or a measurement to make, never an open list of options. Whose intent is served and who acts on it are different, so a request names the recipient whose attention is directed and, separately, the intent the focus advances, and the same interface answers what the owner should focus on and what an actor should focus on to advance the owner's intent. A person with no intent yet asks through the entry question of start-where-owner-is. `esoi next` is its command line. Priority is hierarchical: from the highest containing solution down, at each level the branch whose next milestone date is soonest comes first, the owner's order only settling ties, and a scope the actor's schedule gives the present moment to comes before the rest.

**Out of scope:** Doing the focus (the recipient does it, through the solution returned); the entry for a person with no intent (start-where-owner-is).

**Measures of success:** How far the recipient agrees that the focus returned is the best thing to do, decide or learn now for the intent named, compared with the best other thing they could do, for humans and for AIs.

**Milestones:**
- thirty-asks [metric=metric-understand-next-focus@tier-4]
  - **Sentence:** Tier 4 of Next focus on 30 requests, for humans and for AIs.

**Knowledge:**
- The focus a person or AI has now may itself be suboptimal, so it is optional context for deciding the next focus and never the starting point or the answer. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-1 -->
- Whose intent is served and who acts on it are different questions, so a request for a next focus names both and does not fold them into one. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-2 -->
- What is next to focus on differs for an AI and a human: the same intent has next foci that suit what each can do, so the answer depends on who is to act. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-3 -->
- The same solution can answer both 'what should the owner focus on' and 'what should the actor focus on to advance the owner's intent', so one interface serves both and they are not two solutions. *(perspective; ChatGPT conversation shared by Joshua, 2026-12-19)* <!-- k-understand-next-focus-4 -->
- Compared against the ideals of Understand next focus (Rooted intention: every focus traces to an intent; Lasting progress: the answer holds when someone else acts) and its metric (the recipient judges the focus best for them): intent owner alone fails when an AI or another person acts; person alone leaves open whether it means the owner or the actor; actor alone loses whose intent the focus advances, so it is not rooted; a recipient with the intent as a separate input answers both questions with one interface. The recipient is written type or type:name; it is separate from the perspective parameter of measure-by-perspective, which says from which perspective a measure is applied. Chosen: recipient plus intent as separate inputs. *(best guess; the AI that wrote it, comparing the four candidate inputs against the ideals and the metric of this solution; for the author to confirm. The author's notes of 2026-12-18 name the input focuser (an intent owner, an actor of a solution, or both))* <!-- k-understand-next-focus-5 -->
- The intent owner serves as a perspective, which the specifications represent: what the owner wants is held in the intent's specifications and the focus is judged against them. A metric can be applied from that perspective. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-6 -->
- The actor serves as someone responsible for improving results on a metric, so the actor's focus is on measurable results; an actor is one perspective a metric can be applied from. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-7 -->
- Both the owner's perspective and the actor's involve creativity, but they are a different type of focus: the owner's is on what is wanted, the actor's on what moves a measure. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-8 -->
- What to do next is always applying a solution: a question is an application waiting on an input, looking back at a milestone applies the solution that tracks it, and a gap in a specification applies the solution that fills it. They are considered in one list, ordered by what the next priority needs, then the standard order of applying ESOI, then the lowest certainty. *(assumption; The author, 2026-12-22)* <!-- k-understand-next-focus-9 -->
- The definition of what is next, its candidates and their order belong to this library. A library of AI judgement adds only what needs judgement (ties, drafts, whether to interrupt), and a product supplies its records and context and carries the answer out. Written once in a product, the logic cannot serve another product and drifts from this one. *(assumption; The author, 2026-12-22)* <!-- k-understand-next-focus-10 -->

**Parameters:** scope (the areas of attention or projects considered; the whole person by default)

**Inputs:**
- recipient (whose attention is directed and who acts, written type or type:name, for example ai, human or a named person; an intent owner by default)
- intent (whose intent the focus advances, separate from the recipient; optional, the recipient's own intents by default)
- current_focus (optional context only: what the recipient focuses on now, which may itself be suboptimal)
- situation (what is held for the intents in their owner's order: their solutions, what was answered, their milestones and the work planned; a project's own specifications give it too)

**Outputs:**
- next_focus (the solution interface to apply, or the measurement to make, that is best for the recipient and the intent)
- candidates (every solution that could be applied now, in order, each with how much the next priority needs it, its step and how settled it is)
- priority (the next unmet milestone, or planned work of its size, everything is ordered for)

**Effects:** None: it reads the specifications and returns a focus; the recipient does the act.

**Usage notes:** `esoi.run("understand-next-focus", {"now": ..., "intents": [...]})` takes plain data and calls no model; `esoi next` answers from a project's files, and `esoi next --everything` lists every candidate. A product states its situation, shows `candidates` and does not order them again. Where the rules leave a tie, and whether an interruption is worth it to this person, a judge decides: those are not made here.

**Problem ids:**
- [prob-next-step-unknown](../SPECS.md#prob-next-step-unknown) (Next step unknown)
- [prob-progress-waits-on-people](../../SPECS.md#prob-progress-waits-on-people) (Progress waits on people)
- [prob-structure-reinvented](../../SPECS.md#prob-structure-reinvented) (Missing root structure)

**Ideal ids:**
- [ideal-lasting-progress](../../SPECS.md#ideal-lasting-progress) (Lasting progress)
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-understand-next-focus](#metric-for-understand-next-focus)
- [metric-attention-where-it-matters](#metric-for-understand-next-focus-attention-where-it-matters)
- [metric-would-they-use-it](#metric-for-understand-next-focus-would-they-use-it)

**Interface name:** FocusUnderstanding

**Implementations:**
- [esoi-next](#understand-next-focusesoi-next) (esoi next)
- [needs-of-the-next-priority](#understand-next-focusneeds-of-the-next-priority) (Needs of the Next Priority)

**Selected:** [needs-of-the-next-priority](#understand-next-focusneeds-of-the-next-priority) (Needs of the Next Priority)

**Authoritative metric id:** [metric-understand-next-focus](#metric-for-understand-next-focus)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Application question, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

### know-scope-for-now

<!-- esoi-base: name=3827ce2a approach=53cc65f5 purpose=fd205087 description=a370ad64 out_of_scope=9d728508 measures_of_success=c0ae1311 milestones=44ba794a limitations=f6a182d8 parameters=b81e461c outputs=5f161c91 effects=dc937b59 usage_notes=a136519d application_question=091170d1 problem_ids=982614be ideal_ids=298a5e95 metric_ids=d18847de interface_name=04104358 implementations=1404c1f9 selected=1404c1f9 authoritative_metric_id=d18847de milestones_sentence=c4a9c8c5 -->

> Chosen now: [Shortest Block Holding Now](#know-scope-for-nowshortest-block-holding-now) (it is the one selected).

**Name:** Know which scope applies now

**Approach:** Read the actor's own schedule, take the most particular block that holds now, and say nothing when no block does.

**Purpose:** Keep what is next fitting the time of day and week it is asked in.

**Description:** What is next depends on who is asking and when: a schedule gives blocks of time to a part of their intents. This says which scope the present moment belongs to for the named actor, or none, so what is next is chosen inside it first.

**Out of scope:** Making a schedule. Ordering what lies inside a scope.

**Measures of success:** The scope named is the one the actor says they are in.

**Milestones:**
- rules-hold
  - **Sentence:** Tier 2: every schedule case passes.

**Limitations:** It knows only the blocks it is given.

**Parameters:**
- blocks (scope, start, end, days, actor)
- now
- actor

**Outputs:** scope

**Effects:** None

**Usage notes:** Give the actor's wall time. A moment outside every block is not an error.

**Application question:** Which part of your plans is this time for?

**Problem ids:**
- [prob-next-ignores-the-time](#prob-next-ignores-the-time) (What is next ignores the time)

**Ideal ids:**
- [ideal-greatest-difference-first](../provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first) (Greatest difference first)

**Metric ids:**
- [metric-scope-as-scheduled](#metric-for-know-which-scope-applies-now)

**Interface name:** ScopeKnowing

**Implementations:**
- [shortest-block-holding-now](#know-scope-for-nowshortest-block-holding-now) (Shortest Block Holding Now)

**Selected:** [shortest-block-holding-now](#know-scope-for-nowshortest-block-holding-now) (Shortest Block Holding Now)

**Authoritative metric id:** [metric-scope-as-scheduled](#metric-for-know-which-scope-applies-now)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Inputs, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### keep-metric-record:library-modules

<!-- esoi-base: name=314a0f83 description=276b5062 advantages=91959ab5 disadvantages=26bc490e artifacts=c1d3d192 solution_id=afdb9271 uses_solution_ids=e7666ab5 -->

**Name:** Readings Taken by a Program

**Description:** A program reads the metric before and after each piece of work and calls no model. Before the work, it finds in the intent specification the solution the request serves and that solution's next milestone, and reads the solution's metric from its latest current result or from an offline run within a time limit. After the work, it reads the metric again, writes both readings to a ledger of its own, and sets them beside what the worker reported. The source of the specification, the means of reading and the ledger are each given to it, so each can be replaced alone.

**Advantages:** Because a program takes the readings, they depend neither on the worker's account nor on any model's judgement. Because a reading is bounded in time and its failure never stops the work, it can accompany any work without risk to it. Because each part is given to it, it fits systems that keep their specifications and results differently.

**Disadvantages:** A metric with no current result and no offline run gets no reading, so work on the costliest metrics, which most needs measuring, is most often left with one value or none. It finds the solution a request serves without a model, so a request worded unlike the specification is given no direction. It attributes the whole difference between two readings to the work.

**Artifacts:**
- [implementations/python/esoi/optimization/keep_metric_record/interface.py::LibraryModules](interface.py)
- $ esoi run keep_metric_record --impl live_record | measures this implementation on its solution's metric

**Solution id:** [keep-metric-record](#keep-metric-record) (Work toward the next milestone)

**Uses solution ids:**
- [spec-search](../../understanding/spec_search/SPECS.md#spec-search) (Search specifications)
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [know-what-a-result-measures](../when_metrics_are_run/know_what_a_result_measures/SPECS.md#know-what-a-result-measures) (Check result freshness)
- [measurement-harness](../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### understand-next-focus:esoi-next

<!-- esoi-base: name=02624ba2 description=4021bed4 advantages=50d660f1 disadvantages=ddb1a0b3 artifacts=24d76d9f solution_id=5bb54ed3 uses_solution_ids=2aa8c697 -->

**Name:** esoi next

**Description:** The command line `esoi next [solution | intent | milestone id]` is the interface: it finds the subject, its first milestone not met, and the first measurement toward it, and prints it, with --json for an AI. No code changes for this specification.

**Advantages:** It exists and is already used as the next step by people and AIs, and every act it returns names its solution, its parameters, the parts still to do and who is to do them.

**Disadvantages:** It takes a solution, an intent or a milestone and not yet a recipient and an intent as separate inputs, and it prints a milestone and a measurement, not the solution's application form.

**Artifacts:**
- [implementations/python/esoi/optimization/keep_metric_record/next_milestone.py](next_milestone.py)

**Solution id:** [understand-next-focus](#understand-next-focus) (Understand next focus)

**Uses solution ids:**
- [review-the-impact-of-a-change](../../structure/intent_registry/review_the_impact_of_a_change/SPECS.md#review-the-impact-of-a-change) (Review the impact of a change)
- [interpret-a-request](../../structure/intent_registry/interpret_a_request/SPECS.md#interpret-a-request) (Interpret a request)
- [import-existing-material](../../structure/intent_registry/import_existing_material/SPECS.md#import-existing-material) (Import existing material)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### understand-next-focus:needs-of-the-next-priority

<!-- esoi-base: name=010a0180 description=bdf0016c advantages=44292a90 disadvantages=1c33e6f9 artifacts=78186a94 solution_id=5bb54ed3 uses_solution_ids=834d6614 -->

**Name:** Needs of the Next Priority

**Description:** Reads a situation stated as plain data: the intents in their owner's order, their solutions, what is held for each, their milestones and the work planned. It finds the next priority, then every candidate (work to carry on, answers that are missing, unconfirmed or aged, milestones to look back at, solutions to take on, and gaps in the specification, each with the solution of this library that fills it), and orders them by three rules one after the other: what the next priority needs, the step of applying ESOI, the least certain. It says when the rules leave a tie and which candidates may ask for attention unasked: a gap in a specification may only when the next priority cannot go on without it, or serves it and no work is left.

**Advantages:** Any product gets the same answer from the same facts, with no file, model or database. Each rule can be read and tested alone. Doing the work comes before specifying it.

**Disadvantages:** The rules are strict, so an early step that matters little comes before a later one that matters more. What is worth an interruption to one person is left to the caller. It knows only what it is told: a gap no fact states isn't found.

**Artifacts:**
- [implementations/python/esoi/optimization/keep_metric_record/interface.py::NeedsOfTheNextPriority](interface.py)
- [implementations/python/esoi/optimization/keep_metric_record/next_focus.py](next_focus.py)
- $ esoi run next_focus --impl needs_first | measures this implementation on its solution's metric

**Solution id:** [understand-next-focus](#understand-next-focus) (Understand next focus)

**Uses solution ids:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [the-steps](../../ui/the_steps/SPECS.md#the-steps) (Follow application steps)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### know-scope-for-now:shortest-block-holding-now

<!-- esoi-base: name=168985ad description=bbe745f7 advantages=4d1c410d disadvantages=6484db5d artifacts=e0148dee solution_id=66f6d23d uses_solution_ids=06474cab -->

**Name:** Shortest Block Holding Now

**Description:** Rules: of the actor's blocks that hold the moment, their own before everyone's, then the shortest.

**Advantages:** No model, no cost, the same answer every time.

**Disadvantages:** No judgement about whether something outside the block cannot wait.

**Artifacts:**
- [implementations/python/esoi/optimization/keep_metric_record/schedule.py::ShortestBlockHoldingNow](schedule.py)

**Solution id:** [know-scope-for-now](#know-scope-for-now) (Know which scope applies now)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Work toward the next milestone

<!-- esoi-base: purpose=b171bfe9 cascading_conditionals=8d6612c3 formula=0099c5fa expiration=28d5b20d solution_ids=afdb9271 measuring_solution_ids=554efb0d parameters=3c7b4f97 command=97037595 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=f58b7e95 cascading_conditionals_pass=56f2b5d6 cascading_conditionals_when=d569a936 -->

**Metric id:** metric-keep-metric-record · **Measures:** [keep-metric-record](#keep-metric-record)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of pieces of work that are accounted for, over all work evaluated: a piece of work is accounted for when it was given the right solution and next priority, and the readings kept before and after it are the values the metric truly had.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Cases made for the metric, each a piece of work with a known right outcome, are directed and read at no cost: finding the solution a request serves and its next milestone, reading the metric within a time limit, keeping both readings, and reconciling them with what the worker reported.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and each time the implementation changes.
- one-work [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real piece of work is directed and its metric read before and after, and its intent owner verifies the solution and priority it was given and both readings.
  - **Pass:** The intent owner confirms all of them.
  - **When:** After the cases pass.
- thirty-works [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real pieces of work across five or more diverse solutions are directed, read and verified in the same way, an AI acting as intent owner where no person is available, and the best available baseline, the worker's own report of the same work, is verified beside it; stopping at the first piece of work of the implementation that is not confirmed.
  - **Pass:** All are confirmed, and the value is above the baseline's.
  - **When:** After one piece of work passes. No separate run is needed: the work is the case.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owners of five or more intents compare the accounts of thirty pieces of work on their intents with what they then observed; each account that did not match improves how work is directed and read.
  - **When:** After thirty pieces of work pass.

**Expiration:** Results expire when how work is directed, or how a metric is read, changes; a tier's result otherwise stands.

**Solution ids:**
- [keep-metric-record](#keep-metric-record) (Work toward the next milestone)

**Measuring solution ids:**
- [measurement-harness](../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../measurement_harness/SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: pieces of work, each with the solution and next priority it belongs to and the value its metric truly had before and after. Pass rule: a piece of work passes when it was given the right solution and next priority and the readings kept before and after it are the values the metric truly had. Ensures: Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work. Limits: It sees whether the right metric was read rightly, not whether the work was worth doing. A metric too costly to read at once leaves a piece of work with one reading or none, which counts against the share although nothing went wrong. A difference between two readings may have a cause other than the work.

**Command:** esoi run keep_metric_record --impl live_record

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-optimize-intent)

**Run policy ids:**
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Switching tier.

### Metric for Understand next focus

<!-- esoi-base: purpose=5fbd787e limitations=1bd8c4db cascading_conditionals=1b63bfe0 formula=740fdc59 expiration=f6404f4b solution_ids=46265d22 measuring_solution_ids=f9028ead parameters=0bc72635 command=fc96aa97 cascading_conditionals_instruction=417c2224 cascading_conditionals_rating=720442ca cascading_conditionals_pass=ff5e620e cascading_conditionals_when=2691ff72 -->

**Metric id:** metric-understand-next-focus · **Measures:** [understand-next-focus](#understand-next-focus)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** How far the person whose intent it is agrees that what is proposed next is the best thing for them to do, decide or learn now, compared with the best other thing they could do, averaged over all requests evaluated, for humans and for AIs.

**Limitations:** Agreeing is not the same as turning out well: what comes of a step is seen only later. An AI that stands for a person guesses what that person would say. A person asked at a moment with one obvious next step agrees with any proposal that names it, so such moments tell little.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely it would direct attention where it is most useful.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Written situations, each made to show one thing an order can get wrong, are answered at no cost and compared with what their writer expects.
  - **When:** After the idea tier passes, and when the rules change.
- one-ask [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=human]
  - **Instruction:** One person says what they would do next, then judges what is proposed. An AI that stands for a person has a file on their life, skills, people, means, beliefs and past decisions, so that it stays the same person each time.
  - **Rating:** The person first says what they would do next themselves. Then they get what is proposed with why it comes next and how to begin, answer its question, note the best other things that come to mind, and take the first level that is true. 0, No: I would not do it now even if I had nothing else to do. 0.25, Later: worth doing, but I can name something that should come before it. 0.5, Toss-up: I can name something else that is just as good to do now. 0.75, I knew: it comes first, and I had put it first myself. 1, I hadn't seen it: it comes first, and I had not put it there. 'I can't tell' is a separate answer with what is missing; it counts as 0.5 and is always shown apart, because it is more often a fault of the presentation than of the choice.
  - **Pass:** I knew, or I hadn't seen it.
  - **When:** After the cases pass.
- thirty-asks [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction:** Thirty diverse requests, some for AIs and some for people, each judged in the same way by a separate judge who is not told what made the proposal, and compared with what the same AI proposes without ESOI.
  - **Rating:** The person first says what they would do next themselves. Then they get what is proposed with why it comes next and how to begin, answer its question, note the best other things that come to mind, and take the first level that is true. 0, No: I would not do it now even if I had nothing else to do. 0.25, Later: worth doing, but I can name something that should come before it. 0.5, Toss-up: I can name something else that is just as good to do now. 0.75, I knew: it comes first, and I had put it first myself. 1, I hadn't seen it: it comes first, and I had not put it there. 'I can't tell' is a separate answer with what is missing; it counts as 0.5 and is always shown apart, because it is more often a fault of the presentation than of the choice.
  - **Pass:** The average is above that of the same AI without ESOI, beyond chance, and at least 27 of 30 are at 0.75 or more: I knew, or I hadn't seen it. A toss-up and I can't tell don't pass.
  - **When:** After one request passes.

**Expiration:** Results expire when the way a focus is chosen changes; a tier's result otherwise stands.

**Solution ids:**
- [understand-next-focus](#understand-next-focus) (Understand next focus)
- [apply-framework](../../SPECS.md#apply-framework) (Apply the framework)

**Measuring solution ids:**
- [measure-success-share](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the person rates what is proposed 0.75 or more (I knew, or I had not seen it) against the best other thing they could do now. Perspective: the intent owner. Holder: ai, then human.

**Command:** esoi run next_focus --impl needs_first; esoi run next_focus --impl least_certain_first

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Switching tier:** text` to fill one): Switching tier, Parent metric ids, Run policy ids.

### Metric for Understand next focus (attention-where-it-matters)

<!-- esoi-base: purpose=292491cb limitations=2ec8d78b cascading_conditionals=6b9055f7 formula=740fdc59 expiration=0af4cd9e solution_ids=5bb54ed3 measuring_solution_ids=f9028ead parameters=d2cbc8d9 command=d19e9ab3 cascading_conditionals_instruction=cc4a6a8a cascading_conditionals_rating=870251d4 cascading_conditionals_pass=7d435574 cascading_conditionals_when=2e313448 -->

**Metric id:** metric-attention-where-it-matters · **Measures:** [understand-next-focus](#understand-next-focus)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** How likely it is that applying ESOI puts a person's attention where it is most useful for them, and keeps it there after something changes, averaged over diverse perspectives, each judged by a separate skeptic.

**Limitations:** The judges are AI taking a perspective, of two models of one family, so they share blind spots and are kinder to clear writing than a person would be. They judge what would happen, not what did. Both helpers get a second pass by another agent, so what differs is the guidance. The guidance was improved on some of the first thirty, so the other seventy are the fairer test. After the first whole run (14 of the 24 judged reached the bar; the same AI without ESOI 3 of 24) the setup changed for both helpers: the person can reply to each draft, and the helpers think longer; the people, the judges, the questions and the bar stayed. The second whole run, with that setup and guidance edited after six people, did worse: 4 of 30, the same AI without ESOI 9 of 30, with equal averages (0.70). So tier 4 is not passed, no advantage of the guidance is shown there, and which of the two changes did the harm is not separated. A pilot with five people outside the thirty and five changes each, where only the kept page was carried over, gave 0.70 with the edited guidance, 0.65 with the earlier one and 0.67 without; a lead had to exceed 0.05, as set beforehand, so no advantage is shown there either, and nothing says that the edits did the harm. A pilot with six more people, where two doubters checked each answer and it was corrected twice, gave 0.63 and 0 of 6, the same AI in a single pass 0.74 and 1 of 6: corrections filled the page until it was too dense to use. Eight people's answers judged again by four fresh judges each moved by about 0.02, and two models agreed. In all of these runs the helpers without ESOI, too, had the name and description of the ESOI skill in their list of skills, since it is installed on the machine used; none opened it, but the two were not fully apart.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely it would direct attention where it is most useful, and how likely it would resolve each connected problem and bring about each connected ideal.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- limits [sample=only:A-* | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost of the help itself: it keeps to its length, names no framework or method to the person, answers both at the start and after the change, and the thirty come from one run.
  - **Pass:** All are kept.
  - **When:** After the idea tier passes.
- one-perspective [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One person asks for help with their own situation, and again after something has changed. An AI applying ESOI, the same AI without it and one encouraging text that fits anyone each answer. The person can say once what they think of each draft, and another agent corrects it. A separate judge who takes that person's perspective, and doubts that it helps, rates each without knowing which is which.
  - **Rating:** Half for the purpose: following this puts my attention where it is most useful, now and after the change. Half shared equally by the connected problems and ideals: I know the next step and why; things go on when my attention is elsewhere; what I mean and have is held outside my head; earlier work still serves after the change; I can use it as it is. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1, compared with the person's usual way.
  - **Pass:** The likelihood is at least 0.75.
  - **When:** After the limits are kept.
- thirty-perspectives [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction:** Thirty perspectives do the same: technical, business, philosophical, scientific and other experts, people to whom all of this is new, and the author. Each has its own judge.
  - **Rating:** Half for the purpose: following this puts my attention where it is most useful, now and after the change. Half shared equally by the connected problems and ideals: I know the next step and why; things go on when my attention is elsewhere; what I mean and have is held outside my head; earlier work still serves after the change; I can use it as it is. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1, compared with the person's usual way.
  - **Pass:** At least 27 of 30 reach 0.75, all judged in one run with one version of the guidance. A perspective judged again alone shows whether a fix helped and never replaces its result.
  - **When:** After one perspective passes; a perspective that fails is worked on alone before the others are asked again.
- hundred-perspectives [sample=only:P-* | real=yes | min-pass-rate=0.9 | tier=5]
  - **Instruction:** A hundred perspectives, the thirty among them, chosen so that thirteen areas of life, three kinds of request (something under way, something to begin, life as it is) and people with much and little time are each covered.
  - **Rating:** Half for the purpose: following this puts my attention where it is most useful, now and after the change. Half shared equally by the connected problems and ideals: I know the next step and why; things go on when my attention is elsewhere; what I mean and have is held outside my head; earlier work still serves after the change; I can use it as it is. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1, compared with the person's usual way.
  - **Pass:** At least 90 of 100 reach 0.75.
  - **When:** After thirty pass.
- people [sample=only:H-* | real=yes | tier=final | by=human]
  - **Instruction:** Thirty or more people use it with their own intentions for twelve weeks, in periods with ESOI and periods with their usual way, in an order drawn by lot. Each morning they name the focus they choose, and each evening the share of their attention that went to it; a week later they say which of it they would choose again. The value is the share of attention they would choose again, with ESOI against without. Beside it: the longest time an intention they named went untouched, and progress as judged by someone who depends on it and isn't told which period it was.
  - **Pass:** The share of attention people would choose again is higher with ESOI than with their usual way, beyond what chance explains.
  - **When:** After a hundred pass, when people with intentions of their own are available.

**Expiration:** Results expire when the guidance an AI applies ESOI with changes in what it asks for, or the model that applies it does; a tier's result otherwise stands.

**Solution ids:**
- [understand-next-focus](#understand-next-focus) (Understand next focus)

**Measuring solution ids:**
- [measure-success-share](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the judge gives a likelihood of 0.75 or more that attention goes and stays where it is most useful. Perspective: each of the perspectives evaluated. Holder: ai, then human.

**Command:** esoi run attention_where_it_matters --impl applying_esoi; esoi run attention_where_it_matters --impl same_ai_alone; esoi run attention_where_it_matters --impl pep_talk

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Switching tier:** text` to fill one): Switching tier, Parent metric ids, Run policy ids.

### Metric for Understand next focus (would-they-use-it)

<!-- esoi-base: purpose=9251298b limitations=1142887d cascading_conditionals=c012ded4 formula=4db8ec8e expiration=0309cf5c solution_ids=5bb54ed3 measuring_solution_ids=e66bc76a parameters=07a3495e command=055d40b3 cascading_conditionals_instruction=23a117e1 cascading_conditionals_rating=d573ea28 cascading_conditionals_pass=2bf64f25 cascading_conditionals_when=2555c1ee -->

**Metric id:** metric-would-they-use-it · **Measures:** [understand-next-focus](#understand-next-focus)

**Formula:** [(ask-skeptics-to-try-it, 1)]

> **Measured by:**
>
> - **Ask skeptics to try it** ([ask-skeptics-to-try-it](../provide_measuring_solutions/measuring/SPECS.md#ask-skeptics-to-try-it)): Ensures what would stop people from using a project is found and solved before they meet it.

**Purpose:** The share of people of very different kinds, each trying ESOI for a real task of their own, with whom it doesn't fail: they meet no flaw that clearly justifies calling it careless, a novice's work or unreliable. Of all they notice the owner asks: had I thought of this, would I have changed it?

**Limitations:** The reviewers and the judges are AI of one model family playing people, so they share blind spots and are not that many independent people. They spend one session, and three people say little: 1 of 3 is compatible with 6% to 79%. Round 1, on 25 December 2026, missed the first gate: 1 of 3, with 15 findings to change, 5 a person; 4 of 5 hidden faults were met, and the two judges agreed on 14 of 16 findings, just under the 9 in 10 asked of them when the rule was tried on other projects. That trial had 10 people with two respected projects: 7 passed, and 8 with supported ways counted, exactly the bar. Whether a person would use it, asked before of a hundred skeptics (none of 30 rated it likely), stays as a second number and decides nothing: people can rightly have no use for something without a flaw.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Nobody tries it yet. The intent owner, or an AI acting as them, reads the specification and answers how likely it is that people would meet no flaw that clearly counts. The author's own rating of the finished work by the rule is no more than this either.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- known-shortcomings [sample=only:K-* | real=no | gate=all-pass | tier=2]
  - **Instruction:** Everything to change that earlier rounds found is checked again after its fix, by a test of the package or by somebody who didn't make the fix. There is one such list, of the rounds by this rule. What the hundred skeptics reported before the rule isn't in it, and at the version of round 1 none of its 15 findings had such a check.
  - **Pass:** Nothing is open, and every test named passes.
  - **When:** Before every round.
- three-people [sample=only:R3-* | real=yes | gate=all-pass | tier=3]
  - **Instruction:** Three people drawn at random, one technical, one expert in another field and one new to all this, each try a copy without history for a task written down before they start, with an AI assistant of their own. Two others, uncounted, get a copy with hidden faults.
  - **Rating:** Two judges who don't know the project weigh each finding: does it clearly justify "careless", "novice" or "I can't rely on this"? The stricter one stands. A third judge, who has the log, says whether it was met in the person's own task (unclear counts as met) and whether a supported way takes care of it. ESOI fails with a person who met at least one flaw that clearly counts and that no supported way, tried, takes care of. A false statement or a wrong result that nobody notices is never excused.
  - **Pass:** It doesn't fail with 3 of 3. In this and every later round the uncounted people met at least half of the hidden faults; otherwise the round is void.
  - **When:** After everything known is fixed and checked. After a miss, with new people and never without a fix.
- ten-people [sample=only:R10-* | real=yes | min-pass-rate=0.8 | tier=3]
  - **Instruction:** Ten new people do the same with new tasks, on the fixed version. This is the step before Tier 4.
  - **Rating:** Two judges who don't know the project weigh each finding: does it clearly justify "careless", "novice" or "I can't rely on this"? The stricter one stands. A third judge, who has the log, says whether it was met in the person's own task (unclear counts as met) and whether a supported way takes care of it. ESOI fails with a person who met at least one flaw that clearly counts and that no supported way, tried, takes care of. A false statement or a wrong result that nobody notices is never excused.
  - **Pass:** It doesn't fail with at least 8 of 10.
  - **When:** After three of three. After a miss here, at thirty or at a hundred: ten new people, once everything is fixed.
- thirty-people [sample=only:R30-* | real=yes | min-pass-rate=0.8 | tier=4 | stop=never]
  - **Instruction:** Thirty do the same: technical, business, philosophical, scientific and other experts, people to whom all of this is new, and the author.
  - **Rating:** Two judges who don't know the project weigh each finding: does it clearly justify "careless", "novice" or "I can't rely on this"? The stricter one stands. A third judge, who has the log, says whether it was met in the person's own task (unclear counts as met) and whether a supported way takes care of it. ESOI fails with a person who met at least one flaw that clearly counts and that no supported way, tried, takes care of. A false statement or a wrong result that nobody notices is never excused.
  - **Pass:** It doesn't fail with at least 24 of 30.
  - **When:** After ten passed.
- hundred-people [sample=only:R100-* | real=yes | min-pass-rate=0.9 | tier=5]
  - **Instruction:** A hundred from thirteen areas of life do the same, the thirty among them, with new tasks.
  - **Rating:** Two judges who don't know the project weigh each finding: does it clearly justify "careless", "novice" or "I can't rely on this"? The stricter one stands. A third judge, who has the log, says whether it was met in the person's own task (unclear counts as met) and whether a supported way takes care of it. ESOI fails with a person who met at least one flaw that clearly counts and that no supported way, tried, takes care of. A false statement or a wrong result that nobody notices is never excused.
  - **Pass:** It doesn't fail with at least 90 of 100.
  - **When:** After thirty passed.
- fewer-new-findings [sample=only:N-* | real=yes | gate=all-pass | tier=5]
  - **Instruction:** The new findings to change that the first thirty of the hundred brought, per person, are compared with those of the thirty of Tier 4.
  - **Pass:** The first thirty of the hundred bring fewer per person.
  - **When:** With the hundred.
- people [sample=only:H-* | real=yes | tier=final | by=human]
  - **Instruction:** Thirty or more real people, chosen as the perspectives were, get the link and a case of their own to use it on for twelve weeks, with their usual way for another case drawn by lot. The value is the share who still use it at the end without being asked to, for something they would name as better for it.
  - **Pass:** More than half still use it, and more than would name their usual way as better.
  - **When:** After a hundred pass.

**Expiration:** Results expire when what a person meets in the repository changes in a way that could make it fail or stop failing with them; a tier's result otherwise stands for the version it names.

**Solution ids:**
- [understand-next-focus](#understand-next-focus) (Understand next focus)

**Measuring solution ids:**
- [ask-skeptics-to-try-it](../provide_measuring_solutions/measuring/SPECS.md#ask-skeptics-to-try-it) (Ask skeptics to try it)

**Parameters:**

- **Ask skeptics to try it** ([ask-skeptics-to-try-it](../provide_measuring_solutions/measuring/SPECS.md#ask-skeptics-to-try-it))
  - **Question:** Who would be hardest to convince, and what would they try first?
  - **Answer:** Containing solution: ESOI. Perspectives: the hundred kept with the cases, drawn at random for three and ten; the first thirty for Tier 4. Failing: a flaw met in their own task that clearly justifies "careless", "novice" or "I can't rely on this", and that no supported way takes care of. Bar: it doesn't fail with 3 of 3, 8 of 10, 24 of 30 and 90 of 100.

**Command:** esoi run would_they_use_it --impl esoi_as_published

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Switching tier:** text` to fill one): Switching tier, Parent metric ids, Run policy ids.

### Metric for Know which scope applies now

<!-- esoi-base: purpose=5df82461 cascading_conditionals=6d55bb54 formula=6d3b68c5 solution_ids=66f6d23d measuring_solution_ids=06a1716c command=e54843f8 parent_metric_ids=3845908f cascading_conditionals_instruction=a9f399b5 cascading_conditionals_pass=6b411f6a cascading_conditionals_when=86be29fa -->

**Metric id:** metric-scope-as-scheduled · **Measures:** [know-scope-for-now](#know-scope-for-now)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** Ensures the scope named is the one the schedule gives.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first tier questions.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=final]
  - **Instruction:** Tests with no model.
  - **Pass:** Every test passes.
  - **When:** On every change to the code.

**Solution ids:**
- [know-scope-for-now](#know-scope-for-now) (Know which scope applies now)

**Measuring solution ids:**
- [labelled-answer-check](../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Command:** python -m pytest implementations/python/tests/test_priority_hierarchy.py

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Switching tier, Expiration, Parameters, Run policy ids.
