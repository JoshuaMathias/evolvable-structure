# Records of specification_writing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-intent-lost-in-specification

<!-- esoi-base: name=a7d78d3c description=89ab1404 who_has_it=e8bb3227 significance=e11176be impediment=cc6c2dc2 constraints=610dd39d workarounds=602a4113 solution_ids=78c76024 ideal_ids=8f7d156a parent_problem_ids=4013cee1 -->

**Name**: Intent lost in its specification

**Description**: A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.

**Who has it**: Intent owners, and the people and AI who act on their specifications.

**Significance**: On one extreme, the intent owner rereads and corrects every specification, so their attention limits how much can be specified; on the other extreme, a specification is trusted because its form is complete, and everything built, rated and selected from it inherits what it misstates.

**Impediment**: How well words represent a meaning can't be read from the words alone: it takes a reader who holds the meaning. Whoever wrote a specification reads into it what they meant to say.

**Constraints**: Apply to every type of specification, with or without tools. Judge each field by the role it serves. Give every judgement a defined meaning and a reason that names the words at fault. Cost little enough to apply to every specification, with more rigor only where more depends on it. Represent the intent owner's meaning, not the writer's own reading of it.

**Workarounds**: The prompts of a template, checks of form, the intent owner reading everything, and review by a colleague.

**Solution ids**:
- [specification-writing](#specification-writing) (Specification writing)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-owner-corrections-unlearned

<!-- esoi-base: name=b1c7e300 description=0df53809 who_has_it=28c9ff48 significance=49ee5870 impediment=e7727af3 constraints=7ef517e7 workarounds=9e6129fb solution_ids=78c76024 ideal_ids=8f7d156a parent_problem_ids=0437d879 -->

**Name**: Corrections repeated

**Description**: A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.

**Who has it**: Intent owners, and those who write specifications on their behalf.

**Significance**: On one extreme, the intent owner makes the same correction again and again, and their most valuable input is spent without accumulating; on the other extreme, the owner stops correcting, and specifications settle at the level their writers reach alone.

**Impediment**: A correction replaces what it corrects, and leaves no trace of what was wrong or why. The intent owner knows the general lesson behind a correction and states only the particular change, and whoever writes next was not present.

**Constraints**: Retain each correction as it is made, without asking more of the intent owner. Bring to a writer only the corrections relevant to what they are writing. Draw the general lesson from the particular change, and convey the level of care to match, not words to copy. Use the intent owner's own words unchanged wherever they are given.

**Workarounds**: Repeating the correction, guides to style written after the fact, examples of approved work, and memory of what the intent owner prefers.

**Solution ids**:
- [specification-writing](#specification-writing) (Specification writing)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids**:
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-exact-specification

<!-- esoi-base: name=830da3c2 principle=f8724a87 state_description=f8ecfbce hints_of_measurement=4ef8b583 problem_ids=d693590e solution_ids=78c76024 parent_ideal_ids=ade3d4a6 -->

**Name**: Exact specification

**Principle**: A specification is exact when it says all its intent owner means and nothing else, in words that carry that meaning to a reader who has nothing more. Exactness is reached through correction, and a correction once understood need not be made again.

**State description**: I cut a paper pattern for a coat and send it to a tailor I will not meet. Every line on it is one she will cut along, and where a seam turns I have drawn the turn and nothing beside it. Months later a photograph arrives: the coat hangs on its wearer as it hung in my mind, and she made it alone, without writing to ask. She mentions only a sleeve I drew a finger too long. I trim the paper, and as I do, I notice that my hand has already drawn the sleeves of my next pattern true. I lay her note with the few others. There are fewer each year, and the patterns have not grown larger.

**Hints of measurement**: The probability that a reader with only the specification acts as its intent owner would approaches one, while the owner's corrections per specification decline, corrections of a kind already made decline toward none, and specifications do not lengthen.

**Problem ids**:
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)
- [prob-owner-corrections-unlearned](#prob-owner-corrections-unlearned) (Corrections repeated)

**Solution ids**:
- [specification-writing](#specification-writing) (Specification writing)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### specification-writing

<!-- esoi-base: name=34db89e6 description=8001a78d purpose=84e06a5f approach=d6baace2 application_question=ff3623b4 out_of_scope=e43343a7 measures_of_success=e5208bc5 milestones=2ff9d472 knowledge=857f2f50 tags=ec591713 parameters=8935da39 inputs=674d34f6 outputs=13638972 effects=e07d3159 usage_notes=6025f539 problem_ids=d693590e ideal_ids=8f7d156a metric_ids=d7e91467 interface_name=a9ca4842 implementations=4b877a3e selected=58276dcc parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 authoritative_metric_id=d7e91467 delegates_to=2bf7d23b change_driver=59e094f3 -->

> Chosen now: [Rate and rewrite](#specification-writingrate-and-rewrite) (it is the one selected).

**Name**: Specification writing

**Description**: A specification is worth building on only when it says what its intent owner means, and words can't be assumed to do so because they are complete. Every specification is judged against the meaning it stands for in three areas held together: precision, that each field answers its role with all that is meant and nothing else; efficiency, that every word carries meaning; and clarity, that a reader with only the specification understands it as the owner would. Each judgement has a defined meaning and a reason naming the words at fault, so a rating directs its own rewrite. Rigor rises only where more depends on a specification: the writer's own rating first, then a rater who did not write it, then the work of a delegate who acts from it, and finally the intent owner. Each correction the owner makes is retained with what it replaced and brought to whoever next writes a field of that kind, so the owner's standard is learned and not asked for twice.

**Purpose**: Represent the intent owner's meaning exactly in every specification.

**Approach**: Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing.

**Application question**: How will you know a specification says what its intent owner means?

**Out of scope**: Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, and not a means of choosing between implementations.

**Measures of success**: The quality with which specifications represent their intent owner, as the owner would judge it.

**Milestones**:
1. Every specification of ESOI's own intent passes its writer's self-rating: Sound or Full in all three areas.
2. Every specification of ESOI's own intent that other work builds on passes review by a rater that did not write it.
3. In all of 7 trials, a delegate holding only the specifications applies them as the intent owner would (Sound or Full), and closer than a delegate given specifications written from the template prompts alone.
4. The intent owner confirms ESOI's intent specification, and across the 30 specifications written next, no correction of a kind already made recurs.

**Knowledge**:
- Useful context can be lost when consciousness is translated into words, so a specification is judged against the meaning it came from and not by its own completeness. *(assumption; Chosen by the author; the definition of Intent in the skill)* <!-- k-specification-writing-1 -->
- Writers and speakers overestimate how well their words convey what they meant, so the objective rating of a specification comes from a rater that did not write it. *(evidence; Keysar and Henly, Speakers' Overestimation of Their Effectiveness, 2002)* <!-- k-specification-writing-2 -->
- A rating can be reviewed and repeated only when every level it can take is defined in observable terms and each rating gives its reason. *(evidence; Behaviourally anchored rating scales: Smith and Kendall, Retranslation of Expectations, 1963)* <!-- k-specification-writing-3 -->
- Write at the level of the intent, in the intent owner's terms. A record says what is meant, not how the current code does it. Mechanics, tools and product names belong in an implementation's artifacts. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: prob-best-alternative-unknown/description))* <!-- k-specification-writing-lesson-1 -->
- Who has it names people by their relation to the intent (its owners, those who rely on what it produces), not by job role. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: prob-best-alternative-unknown/who_has_it))* <!-- k-specification-writing-lesson-2 -->
- Significance states the degree of harm, across its range where there are two ways to fail, not an anecdote. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: prob-best-alternative-unknown/significance))* <!-- k-specification-writing-lesson-3 -->
- Impediment gives the reason inherent to the problem, the one that would remain if today's tools changed. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: prob-best-alternative-unknown/impediment))* <!-- k-specification-writing-lesson-4 -->
- Constraints say what any solution must satisfy, each as a command, tied to the owner's ideals, the scope it must fit, and pragmatic balance. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-5 -->
- Workarounds are what people already do about the problem in general, not a list of products. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: prob-best-alternative-unknown/workarounds))* <!-- k-specification-writing-lesson-6 -->
- An ideal's name is the value itself as a noun with an adjective, never the mechanism that serves it. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: ideal-review-by-metric/name))* <!-- k-specification-writing-lesson-7 -->
- An ideal's principle states a foundational truth or value descriptively. It is not a command and carries no hedge. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: ideal-review-by-metric/principle))* <!-- k-specification-writing-lesson-8 -->
- An ideal's state description is an experience the owner notices, told so the reader can step inside it. Imagery and first person are welcome; feelings are implied by word choice. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: ideal-review-by-metric/state_description))* <!-- k-specification-writing-lesson-9 -->
- Hints of measurement say how one would know, and may be a formal, measurable trend. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: ideal-review-by-metric/hints_of_measurement))* <!-- k-specification-writing-lesson-10 -->
- A solution's description is its unique value proposition: the claims that make it worth having, as one coherent account. It is not a list of what the code does. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: esoi-optimization/description))* <!-- k-specification-writing-lesson-11 -->
- A solution's purpose is short: a verb, and who or what is served. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: esoi-optimization/purpose))* <!-- k-specification-writing-lesson-12 -->
- A solution's approach is one sentence, starting with a verb and naming no actor, with careful structure so the strategy reads in one flow. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: esoi-optimization/approach))* <!-- k-specification-writing-lesson-13 -->
- Out of scope says what the solution is not, where that is not obvious. It does not list what its siblings do. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: esoi-optimization/out_of_scope))* <!-- k-specification-writing-lesson-14 -->
- Milestones are evidence of rising rigor toward the measure of success, each a value or tier of a metric, compared with the best available baseline. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: esoi-optimization/milestones))* <!-- k-specification-writing-lesson-15 -->
- Inputs and outputs are stated at the level of the intent when the solution is structure and not a single call. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: esoi-optimization/outputs))* <!-- k-specification-writing-lesson-16 -->
- An implementation's description covers what its solution's specification expects of it, built or not, in that specification's language. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: optimization/description))* <!-- k-specification-writing-lesson-17 -->
- Advantages and disadvantages are about the implementation as a whole and what distinguishes it from alternatives. They are read when choosing which implementation to build, so they never describe current status, restate the approach, or describe the metric. What brings each advantage must be clear. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: optimization/advantages))* <!-- k-specification-writing-lesson-18 -->
- A one-liner is not a sentence count. Like a mission statement it is sometimes more than one sentence; the specification quality metric decides. Only the approach is best held to one sentence. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: ideal-review-by-metric/principle))* <!-- k-specification-writing-lesson-19 -->
- Records are written as a connected set: a problem, the ideal that opposes it and the solution that addresses it name each other. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-20 -->
- Knowledge is a short list for people: one claim saying what it implies for the solution, its kind, its source. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-21 -->
- Before proposing wording to the owner, improve it as far as the specification quality metric allows, and say what still holds it below Full. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-22 -->
- Where the owner writes or picks his own words, they are used verbatim; only clear typos are corrected. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md; corrections.csv: optimization/name))* <!-- k-specification-writing-lesson-23 -->
- The final wording of a specification, and every rating of one, comes from the strongest model the owner has available; cheaper models gather, build and prepare drafts. *(lesson; the author's rule for his specifications, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-24 -->
- After a label and a colon, the sentence that follows starts with a capital letter ("Trial: For the set of records..."). *(lesson; the author's writing standard, stated while reviewing the root metric's tiers, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-25 -->
- A limitation names what the metric cannot do as designed. Something the metric already provides for (such as a blind rater) is not a limitation, though its cost can be. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-26 -->
- A metric's record states the number that is compared, plainly. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-27 -->
- A metric's purpose says what it ensures for the intent owner, in terms of the outcome that matters. *(lesson; the author's corrections of AI-written fields, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-28 -->
- The words are the author's: one filled-in template is a specification (or spec), the form is a specification template, the whole set for an intent is the intent specification. "Record" is kept for what a metric records and for recorded results. A fundamental term is put to the owner before it is adopted. *(lesson; the author's vocabulary decision, 2026-12-13 (principles/specification_lessons.md))* <!-- k-specification-writing-lesson-29 -->

**Tags**: [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters**: The specification rated, the intent owner's own words where there are any, and who rates in which role.

**Inputs**: One specification of any type, with the specifications it connects to

**Outputs**: A brief for whoever writes or rates, a level and a reason in each area, and whether the specification passes

**Effects**: Each rating is recorded; a person's change over earlier text is retained as a correction.

**Usage notes**: The metric is described in the skill's principles/specification_quality.md and the lessons in principles/specification_lessons.md. Rate when a specification is written or changed, and rewrite before building on one that does not pass.

**Problem ids**:
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)
- [prob-owner-corrections-unlearned](#prob-owner-corrections-unlearned) (Corrections repeated)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Metric ids**:
- [metric-specification-quality](#metric-specification-quality) (Specification quality)

**Interface name**: SpecificationWriting

**Implementations**:
- [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rate and rewrite)
- [template-questions-alone](#specification-writingtemplate-questions-alone) (Template prompts alone)
- [form-check-only](#specification-writingform-check-only) (Check of form)
- [owner-reads-every-record](#specification-writingowner-reads-every-record) (Owner reads every specification)
- [fresh-reader-restatement](#specification-writingfresh-reader-restatement) (Restatement by a fresh reader)
- [learn-from-corrections](#specification-writinglearn-from-corrections) (Learning from corrections)

**Selected**: [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rate and rewrite)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

**Authoritative metric id**: [metric-specification-quality](#metric-specification-quality) (Specification quality)

**Delegates to**:
- [structure-check](../../structure/structure_check/RECORDS.md#structure-check) (Structure check)
- [the-steps](../the_standard/the_steps/RECORDS.md#the-steps) (Application steps)
- [the-standard](../the_standard/RECORDS.md#the-standard) (Framework guidance)
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Cascading comparison)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Governs metric ids.

## Implementations

### specification-writing:rate-and-rewrite

<!-- esoi-base: solution_id=78c76024 name=c4452de2 description=7bd5fb23 advantages=3f227b02 disadvantages=22909239 artifacts=f918083c uses_solution_ids=33efde59 -->

**Solution id**: [specification-writing](#specification-writing) (Specification writing)

**Name**: Rate and rewrite

**Description**: The writer rates each specification in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Where more depends on a specification, a rater that did not write it rates it blind, then the work of a delegate who acts from it serves as a trial, and the intent owner confirms.

**Advantages**: Because the writer rates as they write, every specification is judged at almost no cost, by hand as well as with tools. Because each reason quotes the words at fault, a rating says what to rewrite.

**Disadvantages**: A writer is lenient with their own words, so its first tier is only as objective as the writer. Objectivity comes from a rater that did not write the specification, which costs attention or model calls each time.

**Artifacts**:
- [implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite](interface.py)

**Uses solution ids**:
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### specification-writing:template-questions-alone

<!-- esoi-base: solution_id=78c76024 name=dc884587 description=5dd8a44f advantages=ff9f39ec disadvantages=9a058052 -->

**Solution id**: [specification-writing](#specification-writing) (Specification writing)

**Name**: Template prompts alone

**Description**: The writer answers the prompt of each field of the specification template, and the specification stands as written, judged by no one.

**Advantages**: Because nothing follows the writing, it adds no cost and a specification is ready at once.

**Disadvantages**: Whether an answer represents the intent owner's meaning stays unknown, so a fault remains until work built on it reveals it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:form-check-only

<!-- esoi-base: solution_id=78c76024 name=7bd57a43 description=b12d2626 advantages=b7b8c4ef disadvantages=d4116cff -->

**Solution id**: [specification-writing](#specification-writing) (Specification writing)

**Name**: Check of form

**Description**: A specification is accepted when every required field is filled, every connection resolves, and no word from a list of vague or absolute words appears.

**Advantages**: Because it's automatic, it costs nothing and gives the same answer every time, for any number of specifications.

**Disadvantages**: It sees whether words are present, not what they mean, so a specification that misstates its intent in complete, well-formed fields passes.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:owner-reads-every-record

<!-- esoi-base: solution_id=78c76024 name=f8306539 description=d0cc97a3 advantages=d1030d52 disadvantages=59c21798 -->

**Solution id**: [specification-writing](#specification-writing) (Specification writing)

**Name**: Owner reads every specification

**Description**: The intent owner reads each specification and corrects it before anything is built from it.

**Advantages**: Because the intent owner holds the meaning, each judgement is made at its source and needs no interpretation.

**Disadvantages**: It spends the intent owner's attention on every specification, so it limits how much can be specified, most of all when AI writes more than a person can read. The owner also reads their own meaning into words that would not carry it to another reader.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:fresh-reader-restatement

<!-- esoi-base: solution_id=78c76024 name=b889a43c description=d781bc57 advantages=d8f88683 disadvantages=aff152af -->

**Solution id**: [specification-writing](#specification-writing) (Specification writing)

**Name**: Restatement by a fresh reader

**Description**: A reader who holds only the specifications states what they would do from them, and the intent owner compares that statement with what they mean.

**Advantages**: Because it observes a reader acting alone, it tests directly what a specification is for, including what the reader assumed where the words were silent.

**Disadvantages**: Each specification costs a reader's full attention, and a difference shows that something was misunderstood without naming the words at fault.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:learn-from-corrections

<!-- esoi-base: solution_id=78c76024 name=5f1a4891 description=3ef15e5f advantages=f591bfa5 disadvantages=e67dd3db artifacts=45d1cfdf -->

**Solution id**: [specification-writing](#specification-writing) (Specification writing)

**Name**: Learning from corrections

**Description**: Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. Whoever next writes a field of that kind is shown the intent owner's confirmed example, the nearest correction and the general lesson drawn from it, within a small budget of attention. The same pairs serve as labelled cases for raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated.

**Advantages**: Because corrections are retained as they are made, the intent owner corrects a fault once, and their standard accumulates. Because examples, corrections and lessons are data, more are added simply by correcting, and the same pairs calibrate raters at no further cost.

**Disadvantages**: It improves writing only in the kinds of field the intent owner has already corrected, and a few corrections can be mistaken for the owner's whole standard. Drawing a general lesson from a particular change is itself a judgement that can be wrong. It informs the writer and judges nothing, so a fault of a new kind passes.

**Artifacts**:
- [implementations/python/esoi/understanding/specification_writing/learning.py](learning.py) | selects the example, correction and lesson shown for a field, and checks raters against the pairs
- [implementations/python/esoi/structure/intent_registry/corrections.py](../../structure/intent_registry/corrections.py) | retains each correction as it is made
- $ esoi records corrections | lists the corrections retained
- with --calibrate, checks raters against them

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-specification-quality

<!-- esoi-base: name=d5d4eb8f purpose=b3f0292f record=e439558d limitations=606d9043 cascading_conditionals=6a1b5b28 expiration=a42bf60b solution_ids=78c76024 cascading_conditionals_instruction=db564d84 cascading_conditionals_rating=a4aeebff cascading_conditionals_pass=b7886a2f cascading_conditionals_when=0953d3a2 -->

**Name**: Specification quality

**Purpose**: Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

**Record**: The weighted average of the three ratings (half precision, half efficiency and clarity).

**Limitations**: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.

**Cascading conditionals**:
- self-rating [kind=idea | scale=specification-quality | tier=1 | by=either]
  - **Instruction**: The writer rates the specification on the specification quality scale, with no blind rater. A whole intent is rated the same way, as all the specifications directly in the intent container; this is the most important measurement.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Each time a specification is written or changed.
- review [kind=idea | scale=specification-quality | tier=2 | by=either]
  - **Instruction**: A rater that did not write the specification rates it blind on the same scale.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Only when improving the specification is the current task, or the specification is worth it as a foundation for other work expected.
- trial [sample=full | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction**: For the set of specifications being measured, a delegate intent owner is told to apply their understanding of them. The intent owner (AI or human) rates how well it matches how they would apply the specifications. Every correction improves the specification that allowed the mistake before it is applied to the work, so the specifications continually improve.
  - **Rating**: On the metric's scale, how closely a delegate intent owner's application of the specifications matches how the intent owner would apply them. Full: The owner would change nothing. Sound: The owner would change only what is unlikely to affect the outcome. Partial: The owner corrects something likely to affect the outcome. Slight: The owner corrects most of it. Absent: The delegate acted against what the owner meant. The human intent owner's rating most often comes implicitly: Each correction they give to a delegate's work on the intent is translated into a rating of the specifications that work rested on. Where there is no human feedback, an AI intent owner rates instead, from the parent intent's perspective; the highest intent's perspective has the highest priority, and AI can simulate it. A human's rating overrides an AI's.
  - **Pass**: Sound or Full.
  - **When**: Whenever a delegate works from the specifications. No separate run is needed: The work is the trial.
- confirmation [sample=full | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owner ratings with optional feedback, or direct confirmation, in which case their words or the prompt they were given is used to translate the confirmation into the rating values. The human or a project-specific policy may also define a non-human intent owner delegate for confirmation.

**Expiration**: Per specification, when the language of its fields is changed.

**Solution ids**:
- [specification-writing](#specification-writing) (Specification writing)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Parent metric ids, Run policy ids.
