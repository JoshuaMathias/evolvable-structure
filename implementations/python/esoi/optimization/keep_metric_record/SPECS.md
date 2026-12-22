# Specifications of keep_metric_record

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

## Solutions

### keep-metric-record

<!-- esoi-base: name=6c31a664 approach=88d3e854 purpose=92f8f35f description=3d930e8e out_of_scope=d254737d measures_of_success=4f02f581 milestones=c2950ff5 knowledge=c02faef6 tags=5c7bc81a parameters=2f762bbc inputs=e517cb86 outputs=6ea8982e effects=b8050926 usage_notes=92bd7184 application_question=8bbd7f82 problem_ids=f4bd6eab ideal_ids=92916a86 metric_ids=c12fd2ba interface_name=1bc9c8ae implementations=976f0c60 selected=976f0c60 authoritative_metric_id=c12fd2ba ideal_ids_limitations=6ae5467c milestones_sentence=8d83373f -->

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

**Parameters:** work_and_request (For one piece of work: the work and the request it serves), metric_reading_means (The means of reading a metric (its latest current result, or a reading made without spending)), reading_time_limit (The time a reading may take)

**Inputs:** work_request (The request for the work), intent_specification (The intent specification), kept_results (The results already kept for the solution's metric)

**Outputs:** before_work (Before the work: the solution the request serves, its next milestone and its metric, for the worker's brief), after_work (After the work: for each metric, its reading before and after, the difference, what the worker reported, and whether the two disagree)

**Effects:** keeps_readings (Keeps the readings of each piece of work), time_limited_reading (A reading made without spending stays within its time limit)

**Usage notes:** Create one `MetricIteration` for each piece of work; call `begin` before the first attempt and `finish` after the last. A request that fits no single solution is given no direction, and a metric that cannot be read at once is given no reading. See docs/how-to/measure-before-and-after.md.

**Application question:** What piece of work do you want done, and what result should it improve?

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

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

### understand-next-focus

<!-- esoi-base: name=ac3abcb3 approach=8b186c80 purpose=10b23abc description=55b8dfcc out_of_scope=24f6e30e measures_of_success=39733653 milestones=ead9b0bd knowledge=1f626460 parameters=38f71004 inputs=754f6eae outputs=f08353dd effects=436e9d2b usage_notes=55ef668f problem_ids=de7c4411 ideal_ids=26a989c7 metric_ids=b1f8e4ae interface_name=a70d35ee implementations=58c36e0d selected=3dcd9d7a authoritative_metric_id=b1f8e4ae milestones_sentence=695a5fa1 -->

> Chosen now: [Needs of the Next Priority](#understand-next-focusneeds-of-the-next-priority) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Understand next focus

**Approach:** Find everything that could be applied now for the recipient's intents, put first what the next priority needs, then what comes earlier in applying ESOI, then what is least certain, and return each as a solution interface to apply.

**Purpose:** Direct present attention where it's most useful.

**Description:** Whoever needs to know what to do next, a person or an AI, should get it by asking for the next step, and the answer is always a solution interface or a measurement to make, never an open list of options. Whose intent is served and who acts on it are different, so a request names the recipient whose attention is directed and, separately, the intent the focus advances, and the same interface answers what the owner should focus on and what an actor should focus on to advance the owner's intent. A person with no intent yet asks through the entry question of start-where-owner-is. `esoi next` is its command line.

**Out of scope:** Doing the focus (the recipient does it, through the solution returned); the entry for a person with no intent (start-where-owner-is).

**Measures of success:** The share of requests for a next focus in which the recipient judges the focus returned to be the best use of their attention for the intent named, for humans and for AIs.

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

**Interface name:** FocusUnderstanding

**Implementations:**
- [esoi-next](#understand-next-focusesoi-next) (esoi next)
- [needs-of-the-next-priority](#understand-next-focusneeds-of-the-next-priority) (Needs of the Next Priority)

**Selected:** [needs-of-the-next-priority](#understand-next-focusneeds-of-the-next-priority) (Needs of the Next Priority)

**Authoritative metric id:** [metric-understand-next-focus](#metric-for-understand-next-focus)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Application question, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### keep-metric-record:library-modules

<!-- esoi-base: name=314a0f83 description=276b5062 advantages=91959ab5 disadvantages=26bc490e artifacts=c1d3d192 solution_id=afdb9271 uses_solution_ids=6db5c83e -->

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

<!-- esoi-base: name=010a0180 description=bdf0016c advantages=44292a90 disadvantages=1c33e6f9 artifacts=78186a94 solution_id=5bb54ed3 uses_solution_ids=06a73317 -->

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

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Work toward the next milestone

<!-- esoi-base: purpose=b171bfe9 cascading_conditionals=8d6612c3 expiration=28d5b20d solution_ids=afdb9271 measuring_solution_ids=554efb0d parameters=3c7b4f97 command=97037595 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=f58b7e95 cascading_conditionals_pass=56f2b5d6 cascading_conditionals_when=d569a936 -->

**Metric id:** metric-keep-metric-record · **Measures:** [keep-metric-record](#keep-metric-record)

> **Formula:** The share of pieces of work that are accounted for, over all work evaluated: a piece of work is accounted for when it was given the right solution and next priority, and the readings kept before an...

**Formula:**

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
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: pieces of work, each with the solution and next priority it belongs to and the value its metric truly had before and after. Pass rule: a piece of work passes when it was given the right solution and next priority and the readings kept before and after it are the values the metric truly had. Ensures: Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work. Limits: It sees whether the right metric was read rightly, not whether the work was worth doing. A metric too costly to read at once leaves a piece of work with one reading or none, which counts against the share although nothing went wrong. A difference between two readings may have a cause other than the work.

**Command:** esoi run keep_metric_record --impl live_record

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-optimize-intent)

**Run policy ids:**
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Switching tier.

### Metric for Understand next focus

<!-- esoi-base: purpose=658ad702 cascading_conditionals=7fe6c816 formula=20e8c6a2 expiration=f6404f4b solution_ids=5bb54ed3 measuring_solution_ids=41a3f478 command=fc96aa97 cascading_conditionals_instruction=4a08722a cascading_conditionals_when=2691ff72 -->

**Metric id:** metric-understand-next-focus · **Measures:** [understand-next-focus](#understand-next-focus)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](../provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Purpose:** The share of requests for a next focus in which the recipient judges the focus returned to be the best use of their attention for the intent named, over all requests evaluated, for humans and for AIs.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely it would direct attention where it is most useful.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Written situations, each made to show one thing an order can get wrong, are answered at no cost and compared with what their writer expects.
  - **When:** After the idea tier passes, and when the rules change.
- one-ask [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=human]
  - **Instruction:** One request is answered and the recipient says whether the focus is the best use of their attention.
  - **When:** After the cases pass.
- thirty-asks [sample=sample:30 | real=yes | tier=4]
  - **Instruction:** Thirty diverse requests, some for AIs and some for humans, are answered the same way.
  - **When:** After one request passes.

**Expiration:** Results expire when the way a focus is chosen changes; a tier's result otherwise stands.

**Solution ids:**
- [understand-next-focus](#understand-next-focus) (Understand next focus)

**Measuring solution ids:**
- [measure-intent-fidelity](../provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Command:** esoi run next_focus --impl needs_first; esoi run next_focus --impl least_certain_first

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Switching tier, Parameters, Parent metric ids, Run policy ids.
