# Specifications of specification_writing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-intent-lost-in-specification

<!-- esoi-base: name=a7d78d3c description=89ab1404 who_has_it=e8bb3227 significance=e11176be impediment=cc6c2dc2 constraints=160c94bd workarounds=8de1e0e6 solution_ids=78c76024 ideal_ids=8f7d156a parent_problem_ids=4013cee1 -->

**Name:** Intent lost in its specification

**Description:** A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.

**Who has it:** Intent owners, and the people and AI who act on their specifications.

**Significance:** On one extreme, the intent owner rereads and corrects every specification, so their attention limits how much can be specified; on the other extreme, a specification is trusted because its form is complete, and everything built, rated and selected from it inherits what it misstates.

**Impediment:** How well words represent a meaning can't be read from the words alone: it takes a reader who holds the meaning. Whoever wrote a specification reads into it what they meant to say.

**Constraints:** Apply to every type of specification, with or without tools. Hold each field to the role it serves. Make evident which words fall short, so that what to rewrite is known. Cost little enough to apply to every specification, with more rigor only where more depends on it. Represent the intent owner's meaning, not the writer's own reading of it.

**Workarounds:** The prompts of a template answered and left unjudged, checks of form, the intent owner reading everything, review by a colleague, and asking a reader to restate what they understood.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-owner-corrections-unlearned

<!-- esoi-base: name=b1c7e300 description=0df53809 who_has_it=28c9ff48 significance=49ee5870 impediment=e7727af3 constraints=e96f2620 workarounds=9e6129fb solution_ids=78c76024 ideal_ids=8f7d156a parent_problem_ids=0437d879 -->

**Name:** Corrections repeated

**Description:** A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.

**Who has it:** Intent owners, and those who write specifications on their behalf.

**Significance:** On one extreme, the intent owner makes the same correction again and again, and their most valuable input is spent without accumulating; on the other extreme, the owner stops correcting, and specifications settle at the level their writers reach alone.

**Impediment:** A correction replaces what it corrects, and leaves no trace of what was wrong or why. The intent owner knows the general lesson behind a correction and states only the particular change, and whoever writes next was not present.

**Constraints:** Retain each correction as it is made, without asking more of the intent owner. Bring to a writer only the corrections relevant to what they are writing. Draw the general lesson from the particular change, so that a writer learns the standard behind a correction and does not copy its words. Use the intent owner's own words unchanged wherever they are given.

**Workarounds:** Repeating the correction, guides to style written after the fact, examples of approved work, and memory of what the intent owner prefers.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-problems-missing-or-untrue

<!-- esoi-base: name=082da2c9 description=9cced207 who_has_it=ed854056 significance=964fd67c impediment=7776bee4 constraints=e566c8c2 workarounds=bef90000 solution_ids=78c76024 ideal_ids=afc462cc parent_problem_ids=0437d879 -->

**Name:** Problems missing or untrue

**Description:** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.

**Who has it:** Owners and the AIs and people who carry out their intents.

**Significance:** A solution built for a problem that is not true is measured by whether it addresses something that is not true, and the real problem goes unopposed.

**Impediment:** A problem is easier to write as the absence of the solution already in mind, and what already exists is easy to overlook.

**Constraints:** Every sentence is true; the existing structure and knowledge are searched everywhere the product's data lives, not only the repository at hand.

**Workarounds:** A list of tasks, or a complaint written in sweeping terms.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Ideal ids:**
- [ideal-true-problems](#ideal-true-problems) (True problems)

**Parent problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-ideals-leave-problems-unopposed

<!-- esoi-base: name=a60f1f16 description=c2f4c61f who_has_it=b9ae3ef4 significance=80c21885 impediment=b46d3ede constraints=d3fb20f4 workarounds=1d35d39b solution_ids=78c76024 ideal_ids=a833e6b6 parent_problem_ids=0437d879 -->

**Name:** Ideals leave problems unopposed

**Description:** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.

**Who has it:** Owners, and the AIs and people who write solutions toward the ideals.

**Significance:** A critical problem with no ideal has no measure of progress, so solutions tend to be chosen by what is easy to build, and a means written as an ideal makes a solution that differs seem wrong.

**Impediment:** A means is easier to name than a state, and a problem that no ideal opposes is not flagged.

**Constraints:** Absolutes are expected in an ideal; the owner confirms each ideal, since it sets the direction.

**Workarounds:** A wish list of features.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Ideal ids:**
- [ideal-every-critical-problem-opposed](#ideal-every-critical-problem-opposed) (Every critical problem opposed)

**Parent problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-solution-reinvented-or-underspecified

<!-- esoi-base: name=f65a5e8a description=ff8b0719 who_has_it=d3f8670d significance=7ab85b5d impediment=3f423ac3 constraints=9aac106b workarounds=5d7f17f8 solution_ids=78c76024 ideal_ids=47b65ad6 parent_problem_ids=0437d879 -->

**Name:** Solution reinvented or underspecified

**Description:** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.

**Who has it:** Owners, and the AIs and people who carry out their solutions.

**Significance:** Rebuilt structure is a second thing to maintain and measure, and a solution without milestones or an interface cannot be carried out or changed safely.

**Impediment:** Existing solutions are specified in other intents and are hard to find from the need, and writing a new one is more direct than looking.

**Constraints:** An existing solution is applied before a new one is written; each field is written as the template asks; the inputs and outputs are named so that they connect.

**Workarounds:** Searching by memory, and describing a solution as a task list.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Ideal ids:**
- [ideal-solution-ready-to-carry-out](#ideal-solution-ready-to-carry-out) (Solution ready to carry out)

**Parent problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-best-undefined-before-build

<!-- esoi-base: name=e802a1c9 description=f01febf3 who_has_it=2b2d7057 significance=a8b84f58 impediment=c2c38fcb constraints=a2c31113 workarounds=a5c9975e solution_ids=78c76024 ideal_ids=ee1385f8 parent_problem_ids=0437d879 -->

**Name:** Best undefined before build

**Description:** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.

**Who has it:** Owners, and the AIs and people who build and choose between implementations.

**Significance:** A metric written after an implementation favors it, and a metric written new repeats work that a foundational measure already does and checks.

**Impediment:** Building feels like progress, and a measure written after the build costs less thought at the time.

**Constraints:** The owner confirms each metric and its cases; the metric is a formula over foundational measures that exist, so that it is checked where they are.

**Workarounds:** Judging by impression, or by the metric of the nearest solution.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Ideal ids:**
- [ideal-best-decided-first](#ideal-best-decided-first) (Best decided first)

**Parent problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-exact-specification

<!-- esoi-base: name=830da3c2 principle=9270555a state_description=f8ecfbce hints_of_measurement=4ef8b583 problem_ids=d693590e solution_ids=78c76024 parent_ideal_ids=ade3d4a6 -->

**Name:** Exact specification

**Principle:** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.

**State description:** I cut a paper pattern for a coat and send it to a tailor I will not meet. Every line on it is one she will cut along, and where a seam turns I have drawn the turn and nothing beside it. Months later a photograph arrives: the coat hangs on its wearer as it hung in my mind, and she made it alone, without writing to ask. She mentions only a sleeve I drew a finger too long. I trim the paper, and as I do, I notice that my hand has already drawn the sleeves of my next pattern true. I lay her note with the few others. There are fewer each year, and the patterns have not grown larger.

**Hints of measurement:** The probability that a reader with only the specification acts as its intent owner would approaches one, while the owner's corrections per specification decline, corrections of a kind already made decline toward none, and specifications do not lengthen.

**Problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)
- [prob-owner-corrections-unlearned](#prob-owner-corrections-unlearned) (Corrections repeated)

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

### ideal-true-problems

<!-- esoi-base: name=ad6c3ee4 principle=da28b593 state_description=30a06125 hints_of_measurement=3d51de83 problem_ids=7528e4db solution_ids=78c76024 parent_ideal_ids=8f7d156a -->

**Name:** True problems

**Principle:** Each problem says what is true today, so that what is built answers something real.

**State description:** I read the list of problems to someone who works in the field. They nod at each and name nothing that is false or already solved. Beside each problem I can see who has it, how often and at what cost, what makes it hard, and what is already known about it.

**Hints of measurement:** The share of problems a person who knows the field accepts; the number of problems later dropped as false.

**Problem ids:**
- [prob-problems-missing-or-untrue](#prob-problems-missing-or-untrue) (Problems missing or untrue)

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Parent ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

### ideal-every-critical-problem-opposed

<!-- esoi-base: name=64a87487 principle=1ff63053 state_description=bb82e756 hints_of_measurement=115e8f57 problem_ids=b27cb8a8 solution_ids=78c76024 parent_ideal_ids=8f7d156a -->

**Name:** Every critical problem opposed

**Principle:** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.

**State description:** I lay the problems on one side of a table and the ideals on the other and draw a line from each critical problem to an ideal that opposes it. No critical problem is without a line. Each ideal reads as a place I would like to be, and none names a tool I would have to use to get there.

**Hints of measurement:** The share of critical problems opposed by an ideal; the number of ideals later found to be means.

**Problem ids:**
- [prob-ideals-leave-problems-unopposed](#prob-ideals-leave-problems-unopposed) (Ideals leave problems unopposed)

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Parent ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

### ideal-solution-ready-to-carry-out

<!-- esoi-base: name=04e208a3 principle=f6e6d176 state_description=95990372 hints_of_measurement=c6082658 problem_ids=03f12a45 solution_ids=78c76024 parent_ideal_ids=8f7d156a -->

**Name:** Solution ready to carry out

**Principle:** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.

**State description:** I hand a solution to someone who has not met the work. Its milestones, in order, tell them what to do next, its interface says what to give it and what comes back, and it names the existing solutions it builds on and the parameters it set on them. Nothing in it duplicates what the library already holds.

**Hints of measurement:** The share of needs for which an existing solution that could do the job was found; whether a delegate can say what to do next from the solution alone.

**Problem ids:**
- [prob-solution-reinvented-or-underspecified](#prob-solution-reinvented-or-underspecified) (Solution reinvented or underspecified)

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Parent ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

### ideal-best-decided-first

<!-- esoi-base: name=d0b88582 principle=cb623c82 state_description=b73eb520 hints_of_measurement=ba521c32 problem_ids=19a3b051 solution_ids=78c76024 parent_ideal_ids=8f7d156a -->

**Name:** Best decided first

**Principle:** What is best is decided, as a number, before anything is built to be the best.

**State description:** Before a line of anything is written, I can read what the solution's metric is made of, the cases it will run on and the value each stage needs. When an implementation is later built, nobody asks how it should be judged, and when two are built, the number says which is better.

**Hints of measurement:** The share of solutions whose metric was confirmed before their first implementation; the share of metrics that reuse a foundational measure.

**Problem ids:**
- [prob-best-undefined-before-build](#prob-best-undefined-before-build) (Best undefined before build)

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Parent ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

## Solutions

### specification-writing

<!-- esoi-base: name=7ac888fa approach=c8c239ec purpose=84e06a5f description=30a5fd3e out_of_scope=af0a825e measures_of_success=2be5d815 milestones=1e3ad0b6 limitations=3b25d006 knowledge=e2817468 tags=ec591713 parameters=52145e6f inputs=764cbb4d outputs=898ea82c effects=3253dac9 usage_notes=5894ecef application_question=85988320 problem_ids=1fe79458 ideal_ids=c6c0f8e5 metric_ids=0681a33b interface_name=a9ca4842 implementations=0b0deedc selected=58276dcc parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 authoritative_metric_id=d7e91467 milestones_sentence=9acd41dc -->

> Chosen now: [Rated Writing Taught by Corrections](#specification-writingrate-and-rewrite) (it is the one selected).

**Name:** Write specifications

**Approach:** Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing. For problems, ideals and solutions, decide the set (with candidates from Brainstorm specifications), write each, link them with the check that every critical problem is opposed by an ideal, reuse where an existing one serves, and iterate until a pass adds or changes nothing. For a solution, combine the metric solutions that Brainstorm specifications applied into the solution's one authoritative metric, with equal shares at each level of its structure unless a reason is stated, write its cases and its cascade, and check that the metric tells a worse implementation from a better one.

**Purpose:** Represent the intent owner's meaning exactly in every specification.

**Description:** A specification is worth building on only when it says what its intent owner means, and words can't be assumed to do so because they are complete. Every specification is judged against the meaning it stands for in three areas held together: precision, that each field answers its role with all that is meant and nothing else; efficiency, that every word carries meaning; and clarity, that a reader with only the specification understands it as the owner would. Each judgement has a defined meaning and a reason naming the words at fault, so a rating directs its own rewrite. Rigor rises only where more depends on a specification: the writer's own rating first, then a rater who did not write it, then the work of a delegate who acts from it, and finally the intent owner. Each correction the owner makes is retained with what it replaced and brought to whoever next writes a field of that kind, so the owner's standard is learned and not asked for twice. The same solution also writes the problems, ideals and solutions of an intent, with the type as a parameter: it decides the set, writes each specification, links them, reuses what exists and returns to an earlier type when reuse changes its set, until a pass adds or changes nothing. Without it, problems become strawmen, ideals leave problems unopposed and solutions are rebuilt.

**Out of scope:** Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, not a means of choosing between implementations, and not the specifications of an intent or of an implementation, which Define the intent and Write implementations write.

**Measures of success:** The quality with which specifications represent their intent owner, as the owner would judge it. For a set, how well each specification meets its definition and whether the set is true, opposed and reuses what exists.

**Milestones:**
- self-rating-passes
  - **Sentence:** Self-rating passes for every specification of this library's top intent: Sound or Full in all three areas.
- review-passes-specification
  - **Sentence:** Review passes for every specification of that intent that other work builds on, and for the intent as a whole.
- trial-trials-delegate
  - **Sentence:** Trial: In all of 7 trials, a delegate holding only the specifications applies them as the intent owner would (Sound or Full), and closer than a delegate given specifications written from the template prompts alone.
- confirmation-intent-owner
  - **Sentence:** Confirmation: The intent owner confirms the intent specification, and across the 30 specifications written next, no correction of a kind already made recurs.
- set-accepted-one [metric=metric-specification-set@tier-3]
  - **Sentence:** One intent's problems, ideals and solutions are written by this flow and accepted by the intent owner.
- set-accepted-thirty [metric=metric-specification-set@tier-4]
  - **Sentence:** Thirty intents' sets are accepted, each with every critical problem opposed and an existing solution applied where one fit.

**Limitations:** An AI can write a problem that reads as true to those who do not know the field, and only a reader who does can say it is not. A check that every problem is opposed cannot say whether the opposing ideal is the right one. Finding an existing solution depends on how well the existing solutions are specified, and an applicable one that is poorly described is missed.

**Knowledge:**
- Useful context can be lost when consciousness is translated into words, so a specification is judged against the meaning it came from and not by its own completeness. *(assumption; Chosen by the author; the definition of Intent in the skill)* <!-- k-specification-writing-1 -->
- Writers and speakers overestimate how well their words convey what they meant, so the objective rating of a specification comes from a rater that did not write it. *(evidence; Keysar and Henly, Speakers' Overestimation of Their Effectiveness, 2002)* <!-- k-specification-writing-2 -->
- A rating can be reviewed and repeated only when every level it can take is defined in observable terms and each rating gives its reason. *(evidence; Behaviourally anchored rating scales: Smith and Kendall, Retranslation of Expectations, 1963)* <!-- k-specification-writing-3 -->
- Each correction the intent owner made of an AI-written field has been drawn into a general lesson and kept with the correction that taught it, so a writer is shown the lessons that bear on the field at hand and need not rediscover them. *(evidence, not checked; The lessons drawn from the author's corrections: principles/specification_lessons.md in the skill)* <!-- k-specification-writing-4 -->
- A field prompt asks one question; a prompt joined by ', and' or asking two things is two fields. *(lesson; person:Joshua, 2026-12-15: "I'm not sure about context being two questions, the ', and' should have been a hint of this")* <!-- k-specification-writing-5 -->
- Specs are an art form and formal definition standards do not apply, so a term is clear when a reader who searches its words on the web, with their most likely connotations, would understand it as intended; a word is fixed or glossed only where its likely meaning differs from the intended one or the search would mislead, and plain or standard terms are left alone, with no padding by definitions. *(perspective; person:the owner, 2026-12-16 (relayed): specs are an art form, APA-style definitions do not apply; the clarity test for a word is whether a web search of the words, with their likely connotations, would be understood appropriately.)* [perspective: owner] <!-- k-specification-writing-6 -->
- The current state of an application is not the text of any problem, and its purpose is not the purpose of a particular problem: each problem states what is true of its own part and each solution its own purpose. *(lesson; person:the author, 2026-12-02 (said once))* <!-- k-specification-writing-7 -->
- An application's current state, purpose and preferences inform the specifications written for it, and they are not the same text: they are read and applied, never copied into a specification. *(lesson; person:the author, 2026-12-02 (said once))* <!-- k-specification-writing-8 -->
- Problems are written by the AI, which gathers what is known and what exists, and a person is asked only about open questions. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI (writing the problems is an AI step, with difficulties, constraints, workarounds and what is already known).)* <!-- k-specification-writing-9 -->
- A Concept AI design that searched only its own repository invented workspaces, projects and datasets that another repository's endpoints already had, so the search for what exists covers every repository the product's data lives in. *(lesson; Joshua Mathias, 2026-12-12.)* <!-- k-specification-writing-10 -->
- A problem describes today, so every sentence must be true: no sweeping never, nobody or always that a person who knows the field would call false, and no strawman written to make a solution look needed. Say what is missing, for whom, how often and at what cost, in plain words. *(assumption; The author's steps (steps.md), step 5.)* <!-- k-specification-writing-11 -->
- What may make the work hard (missing knowledge, approvals needed, dependencies, risks) becomes a problem, a piece of knowledge to find, or an open question for a person. A constraint shared by many intents (a spending budget, a privacy rule) is specified once, in the intent it belongs to, and applied where it matters; it never becomes a milestone of each solution it limits. *(assumption; The author's steps (steps.md), step 10.)* <!-- k-specification-writing-12 -->
- Look for existing structure to reuse before building any: earlier work of your own, open-source tools, science, data, advice. Link each source to the specifications it affects, and review the problems again in light of what was found: merge, split, reword or drop them. *(assumption; The author's steps (steps.md), steps 6 and 7.)* <!-- k-specification-writing-13 -->
- Writing the ideals is a step for the owner, with the coverage check: an AI drafts it and asks. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI (ideals are a human step with the coverage check that every critical problem is opposed; a separate coverage step is dropped).)* <!-- k-specification-writing-14 -->
- An ideal is the state you want, seen by whoever is affected; absolutes are expected here, since it is the limit case. It is never a means: a tool, mechanism, component or role (use one router, build a dashboard) is a solution. *(assumption; The author's steps (steps.md), step 8.)* <!-- k-specification-writing-15 -->
- Every critical problem is opposed by at least one ideal. A problem left uncovered gets a new ideal, or moves to probably-won't-be-done with a reason. *(assumption; The author's steps (steps.md), step 9.)* <!-- k-specification-writing-16 -->
- Solutions are written by an AI that takes from Brainstorm specifications the existing solutions found and applied (Find an applicable solution, Apply a solution to an intent) and then writes the rest with its interface, milestones and knowledge. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI.)* <!-- k-specification-writing-17 -->
- Give a part its own solution only when it has a different definition of best that could impact the intent's success. A sub-intent also needs an opportunity that does not emerge from its parent, worth its upkeep before the next milestone; risks and uncertainties alone never justify one. *(assumption; The author's steps (steps.md), step 11, and SKILL.md, When to split into sub-intents.)* <!-- k-specification-writing-18 -->
- Build on a solution that already serves the need. A solution holds alternatives that do the SAME job; arms with different purposes split by purpose. Scope its role against its siblings. *(assumption; The author's steps (steps.md), step 11.)* <!-- k-specification-writing-19 -->
- Milestones are ordered priorities, each a value of a metric related to the authoritative one; a condition that must keep holding belongs in measures of success, or in its own intent when shared. *(assumption; The author's steps (steps.md), step 11.)* <!-- k-specification-writing-20 -->
- Choose which solutions to have by critical thinking, not impression: before a candidate has runs, rate it on approach-choice for a forecast that outcomes later test. *(assumption; The author's steps (steps.md), step 11.)* <!-- k-specification-writing-21 -->
- Write the interface (parameters, inputs, outputs, effects) so implementations can change behind it without breaking what depends on it, and decide which parts are meant to stay stable and which are meant to change, from the purpose and what is likely to change next: this is the structure's niche of changeability. *(assumption; The author's steps (steps.md), step 12.)* <!-- k-specification-writing-22 -->
- Problems, ideals and solutions are written by one solution with the type as a parameter, extended from this one by decision (extend before adding a solution). Its flow for each type is: decide the set, write each, link them, reuse where an existing one serves, and iterate. The types run in the order problems, ideals, solutions because each needs the earlier. Reuse is on for solutions and off for problems and ideals until they have reuse. What reuse finds, such as an existing solution's own problems and ideals or a need already met, can change the set of an earlier type, and the passes repeat until one adds or changes nothing or the owner says it is done, with no invented limit on the passes. *(assumption; person:Joshua Mathias, 2026-12-18, in chat, decided by ESOI principles to extend this solution and fold the separate writing solutions into it.)* <!-- k-specification-writing-23 -->
- Metrics come before implementations so that best is decided before anything is built to win it. *(assumption; The author's steps: the order goes from why to what to how.)* <!-- k-specification-writing-24 -->
- Every metric outputs a number, so there are no kinds of metric: a rule that holds or does not is a pass rate, combinable with cost and time. A solution with more than one metric names one as authoritative, measuring the distance to its ideals. Write the cases now, including cases where the right result is to do less. The main solution's metric measures the outcome in the real world, not only task completion. Write down what the metric cannot see. *(assumption; The author's steps (steps.md), step 13.)* <!-- k-specification-writing-25 -->
- Where it costs to run, order its cascading conditionals cheapest first, each with the value needed to move on: a stage that costs nothing, then one case or an end-to-end run, then more cases, and last the most objective measure. Every stage is the same single number at higher fidelity. A person confirms each metric and its cases. *(assumption; The author's steps (steps.md), step 13.)* <!-- k-specification-writing-26 -->
- Decide when the metric is run, and for any run that costs money write the estimate, a staged sample (3, then 10, then 30 cases) and who approves the spend. Say what makes a result expire, such as an implementation that changed or a dataset that aged. *(assumption; The author's steps (steps.md), step 14.)* <!-- k-specification-writing-27 -->

**Tags:** [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters:** rated_specification (The specification rated), owner_words (The intent owner's own words where there are any), rater (Who rates, and whether as writer, blind reviewer or intent owner), specification_type (problems, ideals or solutions: which set is being decided and written; it is set when the solution is placed in the structure, and the question the type exists to answer is read from the template data by it)

**Inputs:** specification (One specification of any type, with the specifications it connects to), intent (the name, vision, who it serves and timeframe, from Define the intent), known (earlier work, open-source tools, science, data and advice found, from every repository the product's data lives in), difficulties (what may make the work hard: missing knowledge, approvals needed, dependencies and risks), earlier_specifications (the problems and ideals already decided, for the types after problems), existing_solutions (candidates for the need, each with its purpose, problems and ideals), confirmed_candidates (the one-liners the owner kept from Brainstorm specifications, each marked reused, applied or new)

**Outputs:** ratings (For each specification rated, a level and a reason in each area, and whether it passes), owner_lessons (For whoever writes next, what the intent owner's corrections teach), specifications (the set of the type, each with every field its template asks for), links (each specification's links to the others and, for each critical problem, the ideals that oppose it), wont_do (each problem moved to the list of what will probably not be done, with its reason), knowledge (each source linked to the specifications it affects), open_questions (each difficulty that became a question for a person), shared_constraints (constraints held by many intents, each given to the intent it belongs to), applied_solutions (each existing solution applied, with the parameter values that fit it, as marked reused by Brainstorm specifications), split_decision (whether a part became a sub-intent or a separate solution, and why), reuse_findings (what reuse found that changes the set of an earlier type), metric (for each solution, the authoritative metric as a formula over the applied measuring solutions with this solution's values, its cases, its cascade, when it is run and what makes a result expire, and what it cannot see)

**Effects:** records_ratings (Each rating is recorded), retains_corrections (A person's change over earlier text is retained as a correction), asks_the_owner (a person is asked only for the open questions, to confirm each ideal and any problem moved to the list of what will not be done, and where a choice sets direction)

**Usage notes:** Rate when a specification is written or changed, and rewrite before building on one that does not pass. To write a set, run the flow for problems, then ideals, then solutions, each needing the one before: decide the set (Brainstorm specifications finds and applies what exists and proposes the rest, each candidate marked reused or new; a separate solution only where its definition of best differs), write only the new specifications, link them, reuse where an existing one serves (on for solutions now, off for problems and ideals until they have reuse), and iterate: what reuse finds can change the set of an earlier type, so return to it until a pass adds or changes nothing or the owner says it is done. The metric of a solution is written once its measures are applied, before any implementation. The owner's feedback comes at the end of every iteration of the Specify loop, on the one-liners from Brainstorm specifications and then on the full specifications this solution writes, only for the one-liners the owner kept and only for the new ones. Problems are an AI step that asks only about open questions, ideals are for the owner (an AI drafts and asks) and a solution is chosen by Choose approaches by likelihood. Learn ESOI explains a type when the context-sufficiency judge says the person lacks what it needs.

**Application question:** What do you want put into words, and who can say whether it's what you meant?

**Problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)
- [prob-owner-corrections-unlearned](#prob-owner-corrections-unlearned) (Corrections repeated)
- [prob-problems-missing-or-untrue](#prob-problems-missing-or-untrue) (Problems missing or untrue)
- [prob-ideals-leave-problems-unopposed](#prob-ideals-leave-problems-unopposed) (Ideals leave problems unopposed)
- [prob-solution-reinvented-or-underspecified](#prob-solution-reinvented-or-underspecified) (Solution reinvented or underspecified)
- [prob-best-undefined-before-build](#prob-best-undefined-before-build) (Best undefined before build)

**Ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)
- [ideal-true-problems](#ideal-true-problems) (True problems)
- [ideal-every-critical-problem-opposed](#ideal-every-critical-problem-opposed) (Every critical problem opposed)
- [ideal-solution-ready-to-carry-out](#ideal-solution-ready-to-carry-out) (Solution ready to carry out)
- [ideal-best-decided-first](#ideal-best-decided-first) (Best decided first)

**Metric ids:**
- [metric-specification-quality](#metric-for-write-specifications-specification-quality)
- [metric-specification-set](#metric-for-write-specifications-specification-set)

**Interface name:** SpecificationWriting

**Implementations:**
- [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rated Writing Taught by Corrections)
- [owner-reads-every-spec](#specification-writingowner-reads-every-spec) (Owner Reading and Teaching)
- [write-once-in-order](#specification-writingwrite-once-in-order) (Each Type Written Once, in Order)

**Selected:** [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rated Writing Taught by Corrections)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Authoritative metric id:** [metric-specification-quality](#metric-for-write-specifications-specification-quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Specializes:** text` to fill one): Specializes, Governs metric ids.

## Implementations

### specification-writing:rate-and-rewrite

<!-- esoi-base: name=84f58e2c description=a952f8cc advantages=a21b0bbb disadvantages=3cc249f7 artifacts=0542cbe2 solution_id=78c76024 uses_solution_ids=52773b43 -->

**Name:** Rated Writing Taught by Corrections

**Description:** One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. For problems, ideals and solutions it also decides, writes and links the set, in the order problems, ideals, solutions. It decides each set from the candidates that Brainstorm specifications proposes, and gives a part its own solution only where its definition of best differs. It writes and rates each specification as above, links them, and checks that every critical problem is opposed by an ideal. It writes only the candidates that Brainstorm specifications marks new, since it has already found and applied the existing ones for solutions. What reuse finds, such as the problems and ideals an existing solution came from or a need already met, can change the set of an earlier type, so it returns there until a pass adds or changes nothing or the owner says it is done. It asks the owner only for the open questions, to confirm the ideals and where a choice sets direction.

**Advantages:** Because the writer rates as they write, every specification is judged at almost no cost, by hand as well as with tools. Because each reason quotes the words at fault, a rating says what to rewrite. Because corrections are retained as they are made, the intent owner corrects a fault once, and their standard accumulates. Because the set is decided before any specification is written, what is written answers something true, and because reuse is tried before a new solution is written, structure is not rebuilt.

**Disadvantages:** A writer is lenient with their own words, so objectivity depends on a rater that did not write the specification, which costs attention or AI calls each time. Learning reaches only the kinds of field the intent owner has already corrected, and drawing a general lesson from a particular change is itself a judgement that can be wrong. Deciding a set costs a search of every repository the product's data lives in, and what the search misses is missing from the set; passes repeat while reuse keeps finding something; and which problems are critical is for the owner alone to confirm.

**Artifacts:**
- [implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite](interface.py)
- [implementations/python/esoi/understanding/specification_writing/learning.py](learning.py) | selects the example, correction and lesson shown for a field, and checks raters against the pairs
- [implementations/python/esoi/structure/intent_registry/corrections.py](../../structure/intent_registry/corrections.py) | retains each correction as it is made
- [skill/evolvable-structure/principles/specification_quality.md](../../../../../skill/evolvable-structure/principles/specification_quality.md) | the metric as a writer reads it
- [skill/evolvable-structure/principles/specification_lessons.md](../../../../../skill/evolvable-structure/principles/specification_lessons.md) | the lessons drawn from the owner's corrections
- $ esoi specs corrections | lists the corrections retained, and with --calibrate checks raters against them

**Solution id:** [specification-writing](#specification-writing) (Write specifications)

**Uses solution ids:**
- [rating-scales](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [readable-specs](../readable_specs/SPECS.md#readable-specs) (Display specifications readably)
- [skill-distribution](../../structure/skill_distribution/SPECS.md#skill-distribution) (Distribute guidance)
- [brainstorm-specifications](../brainstorm_specifications/SPECS.md#brainstorm-specifications) (Brainstorm specifications)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Baseline:** text` to fill one): Baseline, Sub intent.

### specification-writing:owner-reads-every-spec

<!-- esoi-base: name=68637ffc description=849577a6 advantages=d1030d52 disadvantages=11ac0d49 solution_id=78c76024 -->

**Name:** Owner Reading and Teaching

**Description:** The intent owner reads each specification against what they mean, corrects it until precision, efficiency and clarity hold, and tells its writer the reason for each correction, so the writer brings it to the next.

**Advantages:** Because the intent owner holds the meaning, each judgement is made at its source and needs no interpretation.

**Disadvantages:** It spends the intent owner's attention on every specification, so it limits how much can be specified, most of all when AI writes more than a person can read. The owner also reads their own meaning into words that would not carry it to another reader, and a reason told to one writer does not reach the next.

**Solution id:** [specification-writing](#specification-writing) (Write specifications)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Baseline, Sub intent, Uses solution ids.

## Baselines

### specification-writing:write-once-in-order

<!-- esoi-base: name=f4ec64ce description=4acbb1d4 advantages=790bb3b9 disadvantages=35ca9bd0 solution_id=78c76024 baseline=c6c7b5ef -->

**Name:** Each Type Written Once, in Order

**Description:** The AI writes the problems, then the ideals, then the solutions once each from the owner's words, without generating candidates, checking that every critical problem is opposed, looking for an existing solution or returning to an earlier type.

**Advantages:** It is fast and needs no search.

**Disadvantages:** Problems stay unchecked against what is known, a critical problem can be left unopposed without anyone noticing, and existing structure is rebuilt.

**Solution id:** [specification-writing](#specification-writing) (Write specifications)

**Baseline:** 2026-12-18: the baseline of writing each type once without reuse or iteration, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Write specifications (specification-quality)

<!-- esoi-base: purpose=e439558d cascading_conditionals=6a1b5b28 formula=f212feb6 expiration=a42bf60b solution_ids=78c76024 measuring_solution_ids=130eea87 cascading_conditionals_instruction=04487549 cascading_conditionals_rating=a4aeebff cascading_conditionals_pass=b7886a2f cascading_conditionals_when=0953d3a2 parameters=7f610865 -->

**Metric id:** metric-specification-quality · **Measures:** [specification-writing](#specification-writing)

**Formula:** [(content-representation, 1)]

> **Measured by:**
>
> - **Measure content representation** ([content-representation](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/SPECS.md#content-representation)): Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

**Purpose [human]:** The weighted average of the three ratings (half precision, half efficiency and clarity).

**Cascading conditionals [human]:**
- self-rating [kind=idea | scale=specification-quality | tier=1 | by=either]
  - **Instruction:** The writer rates the specification on the specification quality scale, with no blind rater. A whole intent is rated the same way, as all the specifications directly in the intent container; this is the most important measurement.
  - **Pass:** Sound or Full in all three areas.
  - **When:** Each time a specification is written or changed.
- review [kind=idea | scale=specification-quality | tier=2 | by=either]
  - **Instruction:** A rater that did not write the specification rates it blind on the same scale, representing the intent owner's perspective: The rater is given the intent owner's previous feedback, which the knowledge of the relevant solutions holds, and context about the intent owner where possible.
  - **Pass:** Sound or Full in all three areas.
  - **When:** Only when improving the specification is the current task, or the specification is worth it as a foundation for other work expected.
- trial [sample=full | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction:** For the set of specifications being measured, a delegate intent owner is told to apply their understanding of them. The intent owner (AI or human) rates how well it matches how they would apply the specifications. Every correction improves the specification that allowed the mistake before it is applied to the work, so the specifications continually improve.
  - **Rating:** On the metric's scale, how closely a delegate intent owner's application of the specifications matches how the intent owner would apply them. Full: The owner would change nothing. Sound: The owner would change only what is unlikely to affect the outcome. Partial: The owner corrects something likely to affect the outcome. Slight: The owner corrects most of it. Absent: The delegate acted against what the owner meant. The human intent owner's rating most often comes implicitly: Each correction they give to a delegate's work on the intent is translated into a rating of the specifications that work rested on. Where there is no human feedback, an AI intent owner rates instead, from the parent intent's perspective; the highest intent's perspective has the highest priority, and AI can simulate it. A human's rating overrides an AI's.
  - **Pass:** Sound or Full.
  - **When:** Whenever a delegate works from the specifications. No separate run is needed: The work is the trial.
- confirmation [sample=full | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owner ratings with optional feedback, or direct confirmation, in which case their words or the prompt they were given is used to translate the confirmation into the rating values. The human or a project-specific policy may also define a non-human intent owner delegate for confirmation.

**Expiration [human]:** Per specification, when the language of its fields is changed.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Measuring solution ids:**
- [content-representation](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/SPECS.md#content-representation) (Measure content representation)

**Parameters:**

- **Measure content representation** ([content-representation](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/SPECS.md#content-representation))
  - **Question:** What content do you make, for whom, and what must it convey?
  - **Answer:** Medium: words, as the specification-quality application of the content-representation measure. Owner: the intent owner whose meaning each specification states. Audience: a reader holding only the specification's words. Areas: Precision, Efficiency and Clarity (the last two together are revising), each rated field by field by a rater who did not write the specification, the three combined into one rating whose weights, level steps and pass bar Weighing records. Was the solution Specification quality (measure-specification-quality), now only these parameters. Purpose: Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original. Approach: A specification is judged by what a reader holding only its words can recover of the owner's meaning, field by field. Precision asks whether the words state that meaning and nothing else. Revising asks whether every word earns its place and the field is understood at first read. Padding does not raise the result. Measures of success: Precision: the share of fields whose stated content matches the owner's meaning, as judged by a blind rater. Efficiency: the share of fields in which a blind rater finds every word carrying meaning. Clarity: the share of fields a blind rater understands at first read. Combined rating: the share of specifications that pass. Delegation: the share of rated fields on which a delegate given only the specification acts as the owner would. Limitations: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.

### Metric for Write specifications (specification-set)

<!-- esoi-base: cascading_conditionals=7f6ef259 formula=416a2eee solution_ids=78c76024 measuring_solution_ids=fc359349 run_policy_ids=a8083038 cascading_conditionals_instruction=a6775bc9 cascading_conditionals_pass=fc8ffed5 cascading_conditionals_when=6d87945d parameters=17fa3a05 -->

**Metric id:** metric-specification-set · **Measures:** [specification-writing](#specification-writing)

**Formula:** [(measure-field-rating, 0.25), (measure-success-share, 0.25), (measure-solution-applicability, 0.25), (measure-perspective-coverage, 0.25)]

> **Measured by:**
>
> - **Rate a field against its definition** ([measure-field-rating](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating)): Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
> - **Measure solution applicability** ([measure-solution-applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability)): Tell those about to create something whether an existing solution could already do the job.
> - **Measure perspective coverage** ([measure-perspective-coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage)): Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would produce a set whose specifications meet their definitions, are true and opposed, and reuse what exists.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** The problems, ideals and solutions of one intent are written and read by someone who knows its field and by its owner.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-intents [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** The sets of thirty intents are written and read the same way.
  - **Pass:** Every case passes.
  - **When:** After the one-intent stage passes.

**Solution ids:**
- [specification-writing](#specification-writing) (Write specifications)

**Measuring solution ids:**
- [measure-field-rating](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating) (Rate a field against its definition)
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)
- [measure-solution-applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability) (Measure solution applicability)
- [measure-perspective-coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage) (Measure perspective coverage)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Rate a field against its definition** ([measure-field-rating](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating))
  - **Question:** How good does something written have to be before you'd leave it as it is?
  - **Answer:** Field definition: the template's question, parts and what it is not, for each field of each specification written, whatever its type.
- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: for problems, a problem that a person who knows the field accepts as true and not a strawman; for ideals, a critical problem opposed by an ideal or moved to the list of what will not be done, with its reason. Tries: the problems or critical problems of the set.
- **Measure solution applicability** ([measure-solution-applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability))
  - **Question:** What do you measure, and what counts as success?
  - **Answer:** Judges: one. Inputs: for each need of the intent, the purpose and the existing solutions found, and whether one was applied. Used for the solutions type only.
- **Measure perspective coverage** ([measure-perspective-coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage))
  - **Question:** What do you want to be sure about, and whose points of view matter for it?
  - **Answer:** Subject: the full specifications written, at the owner's feedback on them, and the metric written for each solution. Perspectives: those that bear on the subject, from the framework's judgement of what counts as known. Counted: a perspective that contributed or was named as missing.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
