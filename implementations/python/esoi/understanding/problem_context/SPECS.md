# Specifications of problem_context

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-problems-written-from-belief

<!-- esoi-base: name=5bb0b3af description=68bde6d9 who_has_it=a0cad0e1 significance=b09847b0 context=b461dbe8 impediment=47171272 constraints=9fea8dfc workarounds=31479634 solution_ids=03184911 ideal_ids=3b830847 -->

**Name:** Problems written from belief

**Description:** The problems of an intent are often written from what the writer already believes, so what has happened to people is missing from the set or is added to a problem afterwards to support it.

**Who has it:** Intent owners, and the AIs and people who write problems for them.

**Significance:** Everything after the problems is built for them. A set that leaves out what people met sends the work to the wrong place, and since each problem reads well on its own, the gap shows only when what was built does not help.

**Context:**
- 2026-12-20 (an adopting project): Its first top-level problems described its design. Rewritten from failed conversations, team reports, the owner's corrections and failed tasks, they became twelve problems in terms of what people met.
- 2026-12-20 (an adopting project): The dates and sources of those signals had no field and were written inside significance.
- 2026-12-22 (the author, in chat): "Make sure ESOI library encourages context gathering and leveraging when defining set of problems"

**Impediment:** Signals are spread over conversations, logs and notes, and belong to different people, while a plausible problem can be written at once. A field that asks for evidence can also be filled with a sentence that only sounds like it.

**Constraints:** Ask for nothing where nothing happened: a problem foreseen and not yet seen is a good problem. Keep each signal with the person it came from until they choose to share it. Need no model.

**Workarounds:** Citing an example inside significance, running a survey, or reading support messages now and then.

**Solution ids:**
- [ground-problems-in-context](#ground-problems-in-context) (Ground problems in context)

**Ideal ids:**
- [ideal-problems-people-recognise](#ideal-problems-people-recognise) (Recognised problems)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-problems-people-recognise

<!-- esoi-base: name=b65f737c principle=b1a45c29 state_description=68b0c059 hints_of_measurement=282a7826 problem_ids=1b517415 solution_ids=03184911 -->

**Name:** Recognised problems

**Principle:** The problems an intent sets out to solve are the ones people meet.

**State description:** I read the problems and remember the days they happened. Each one brings back a conversation, a failed attempt, a thing I had to do twice. The one at the top is the one I would have named, and there is one I had stopped noticing. The two that have not happened yet say so. When someone asks why we are working on this, I show them what was said and when.

**Hints of measurement:** People who have the problems recognise each one as theirs, signals gathered later fall under problems already in the set, and fewer problems are added after something built from the set falls short.

**Problem ids:**
- [prob-problems-written-from-belief](#prob-problems-written-from-belief) (Problems written from belief)

**Solution ids:**
- [ground-problems-in-context](#ground-problems-in-context) (Ground problems in context)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### ground-problems-in-context

<!-- esoi-base: name=6e5804e6 approach=6b2d7d5d purpose=535bafe6 description=89563bf2 out_of_scope=c5f646df measures_of_success=fadde973 milestones=9d52104d limitations=f8dd12e9 knowledge=b0cb7a67 parameters=d06d96c0 inputs=e341c0d4 outputs=3e98d4a2 effects=65f87650 usage_notes=e39031e5 application_question=11e30f6f problem_ids=1b517415 ideal_ids=3b830847 metric_ids=8d89b762 interface_name=32f8bda1 implementations=882ad12b selected=f97cb937 authoritative_metric_id=8d89b762 milestones_sentence=f3759b57 -->

> Chosen now: [Occasions Read From The Record](#ground-problems-in-contextread-recorded-signals) (it is the one selected).

**Name:** Ground problems in context

**Approach:** Gather what happened before deciding what the problems are, and account for every signal in the set.

**Purpose:** Direct an intent to the problems people meet, so the work that follows is spent where it is needed.

**Description:** The signals decide the set instead of decorating it. Each signal is one occasion with its time and its source, and it ends in the context of a problem or is set aside with a reason, so a signal that no problem explains shows a problem that is missing. The problems are then ordered by separate occasions, separate sources and how recent they are, which informs their significance and leaves the judgement to the owner. A problem with no signal is marked as assumed and is not penalised, which removes the reason to invent one. When the newest signal is old, the question returns: was it solved, or did people stop reporting it?

**Out of scope:** Reading the places where signals are found, which needs access and judgement, deciding whether something said is a signal, and setting the significance of a problem.

**Measures of success:** The share of gathered signals that a problem explains or that are set aside with a reason, and how many of the problems the owner accepts came from signals they had not named. Nothing is gained by adding an item where nothing happened.

**Milestones:**
- readings-pass [metric=metric-ground-problems-in-context@tier-2]
  - **Sentence:** Every case of a set and its signals is read as its writer expects.
- one-set-grounded [metric=metric-ground-problems-in-context@tier-3]
  - **Sentence:** One intent's problems are decided from signals gathered first, every signal is accounted for, and its owner accepts a problem they had not named.
- thirty-sets-grounded [metric=metric-ground-problems-in-context@tier-4]
  - **Sentence:** Thirty intents do the same.

**Limitations:** It sees only the signals someone gathered, so a place nobody looked leaves no trace. It checks that an item has a date and a source, and cannot check that it is true.

**Knowledge:**
- The library encourages gathering context and using it when a set of problems is defined, as was done for the top-level problems of an adopting project. *(assumption; person:Joshua Mathias, 2026-12-22, in chat.)* <!-- k-ground-problems-1 -->
- A problem's context can be a list of many items, with the time each occurred, and may reference relevant text from the intent background. *(assumption; person:Joshua Mathias, 2026-12-22, the Context field in SKILL.md.)* <!-- k-ground-problems-2 -->
- Grounding is its own solution and not a step of Brainstorm specifications, because its definition of best differs: a brainstorm rewards coverage and surprise and accepts wrong candidates, while grounding rewards accounting for what happened and accepts none that did not. *(assumption; AI, 2026-12-22, by the extend-before-adding test.)* <!-- k-ground-problems-3 -->
- A problem with no signal must cost nothing in the number and in the check, or the field is filled with invented events. The control in the metric that penalises an empty context fails its cases. *(assumption; AI, 2026-12-22, from the author's rule against filler.)* <!-- k-ground-problems-4 -->
- Occasions are counted and not items, so writing more lines about one event does not raise a problem. *(assumption; AI, 2026-12-22.)* <!-- k-ground-problems-5 -->

**Parameters:** stale_after_days (how long a problem may go with no new signal before it is asked about; 180 unless the project says otherwise)

**Inputs:** problems (the problems of one intent, each with its context), gathered_signals (what was gathered before the set was decided, each with when, source and what was seen, and where it was placed or why it was set aside), background (what the intent says about its owner, which a signal may quote)

**Outputs:** ordered_problems (each problem with its separate occasions, its sources, its first and newest signal and whether it is current, past, untraceable or assumed), unexplained_signals (the signals no problem explains, each a possible missing problem), open_questions (what an item leaves open), accounted_share (the share of gathered signals explained or set aside, and nothing when none were gathered)

**Effects:** writes_nothing (it reads and reports)

**Usage notes:** Use it when a set of problems is first decided, before Brainstorm specifications proposes candidates for the rest, and when the set is reviewed. Gather by hand or with an AI, following the skill's principles/problem_context.md, then run `esoi problem-context INTENT_ID --signals FILE`. Give an AI the unexplained signals as the context to brainstorm problems from. Ask of each problem: what has happened that shows it is present, and when?

**Application question:** After how many days without a new sign should you be asked whether a problem is still there?

**Problem ids:**
- [prob-problems-written-from-belief](#prob-problems-written-from-belief) (Problems written from belief)

**Ideal ids:**
- [ideal-problems-people-recognise](#ideal-problems-people-recognise) (Recognised problems)

**Metric ids:**
- [metric-ground-problems-in-context](#metric-for-ground-problems-in-context)

**Interface name:** ProblemContext

**Implementations:**
- [read-recorded-signals](#ground-problems-in-contextread-recorded-signals) (Occasions Read From The Record)
- [count-the-items](#ground-problems-in-contextcount-the-items) (Items Counted As Written)

**Selected:** [read-recorded-signals](#ground-problems-in-contextread-recorded-signals) (Occasions Read From The Record)

**Authoritative metric id:** [metric-ground-problems-in-context](#metric-for-ground-problems-in-context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### ground-problems-in-context:read-recorded-signals

<!-- esoi-base: name=2910aa81 description=26b457eb advantages=643e93f2 disadvantages=84ce472a artifacts=6988b01a solution_id=03184911 uses_solution_ids=af416560 -->

**Name:** Occasions Read From The Record

**Description:** A person or an AI gathers the signals and writes them as lines, one per occasion. A reader with no model counts separate occasions and sources, dates each problem, orders the set, and returns every signal that no problem explains.

**Advantages:** The same signals give the same order, at no cost, so it can run on every review. Repeating an event does not raise a problem. An empty context costs nothing.

**Disadvantages:** It counts occasions and does not weigh their harm, so one grave event ranks below several small ones until the owner says so. Two sources that describe one event in different words count as two occasions.

**Artifacts:**
- [implementations/python/esoi/understanding/problem_context/interface.py::RecordedSignals](interface.py) | reads the context of every problem
- [implementations/python/esoi/understanding/problem_context/grounding.py](grounding.py) | the counting and the order
- $ esoi problem-context | shows the report

**Solution id:** [ground-problems-in-context](#ground-problems-in-context) (Ground problems in context)

**Uses solution ids:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [evolve-way-of-working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### ground-problems-in-context:count-the-items

<!-- esoi-base: name=f002f749 description=0f453209 advantages=8c96549e disadvantages=e71cd1d6 artifacts=37d33b94 solution_id=03184911 baseline=622499b7 -->

**Name:** Items Counted As Written

**Description:** Every line of a context counts as one signal, and more lines mean a larger problem.

**Advantages:** Nothing about the form of an item has to be read.

**Disadvantages:** It rewards writing more lines, hides what is old, and shows no signal that was left over.

**Artifacts:**
- [implementations/python/evaluation/components/ground_problems/impls/count_the_items.py](../../../evaluation/components/ground_problems/impls/count_the_items.py) | the count

**Solution id:** [ground-problems-in-context](#ground-problems-in-context) (Ground problems in context)

**Baseline:** 2026-12-22: the simplest reading, kept to measure against.

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Ground problems in context

<!-- esoi-base: limitations=0ed16030 cascading_conditionals=8599011f formula=b199e258 solution_ids=03184911 measuring_solution_ids=ccc7c0d9 command=82bc4113 run_policy_ids=a8083038 cascading_conditionals_instruction=9635e6cb cascading_conditionals_pass=b1758153 cascading_conditionals_when=12ddc782 parameters=60a88b69 -->

**Metric id:** metric-ground-problems-in-context · **Measures:** [ground-problems-in-context](#ground-problems-in-context)

**Formula:** [(measure-success-share, 0.5), (measure-exploration-yield, 0.5)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
> - **Measure exploration yield** ([measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield)): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

**Limitations:** It rewards accounting for what was gathered, so a gathering that skipped an uncomfortable place scores as well as a thorough one.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would bring the set of problems closer to what people meet without asking for signals that do not exist.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- readings [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Small sets of problems with their signals, each written to show one thing a reading can get wrong, are read and compared with what their writer expects. This needs no model.
  - **Pass:** Every case passes.
  - **When:** After the idea stage passes, and when the reader changes.
- one-set [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** The signals of one real intent are gathered before its problems are decided, and the owner decides the set with them in front of them.
  - **Pass:** Every gathered signal is explained or set aside with a reason, and the owner accepts at least one problem they had not named.
  - **When:** After the readings stage passes, the next time an intent's problems are decided.
- thirty-sets [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real intents do the same.
  - **Pass:** Every set passes.
  - **When:** After the one-set stage passes.

**Solution ids:**
- [ground-problems-in-context](#ground-problems-in-context) (Ground problems in context)

**Measuring solution ids:**
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)
- [measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield) (Measure exploration yield)

**Command:** esoi run ground_problems --impl recorded_signals

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: a gathered signal that is in the context of a problem in the set, or set aside with a reason. Tries: the signals gathered before the set was decided. No number when none were gathered.
- **Measure exploration yield** ([measure-exploration-yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield))
  - **Question:** Which sources explore the solution, and how is the effort spent counted?
  - **Answer:** Alternatives: the problems the gathered signals suggested. Considered before: the problems the owner had named. Counted: a problem in the final set that had not been named.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Expiration, Parent metric ids.
