# Records of specification_writing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-intent-lost-in-specification

<!-- esoi-base: name=a7d78d3c description=6323d281 who_has_it=b8d1ebaf significance=9e26afd6 impediment=4ab88098 constraints=48aee7d1 workarounds=786218cc solution_ids=78c76024 ideal_ids=8f7d156a parent_problem_ids=4013cee1 -->

**Name**: Intent lost in its specification

**Description**: A specification can pass every check of form and still misstate its owner's intent: vague where the intent is specific, padded, silent where a reader needs it, or adding what was not meant.

**Who has it**: Owners whose intent an AI specifies, and whoever builds on the records.

**Significance**: Builds, ratings and selections read the record, not the owner, so a misstated record misdirects the work built on it and a padded one costs every reader time, in every project that uses ESOI.

**Impediment**: Fidelity to an intent cannot be read from a record's form, and judging it takes a reader for every record.

**Constraints**: Any record type, with or without tools; cheap enough for every record; no number without defined levels.

**Workarounds**: The template's field questions; the structure check and its advisory word rules; the owner reading each record, which fails once AI writes more records than the owner can read.

**Solution ids**:
- [specification-writing](#specification-writing) (Specification Writing)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-owner-corrections-unlearned

<!-- esoi-base: name=adba9c19 description=805d156c who_has_it=38cd07e9 significance=a25592ba impediment=fca360e9 constraints=e6c0cd45 workarounds=2122eca9 solution_ids=78c76024 ideal_ids=8f7d156a -->

**Name**: Owner corrections unlearned

**Description**: An AI repeats a specification fault its owner already corrected, because the correction is not kept or shown to the next writer.

**Who has it**: Intent owners, and whoever writes their specifications.

**Significance**: Each repeated fault costs the owner the same correction again, so the owner's effort does not accumulate and trust in AI-written records falls.

**Impediment**: A correction changes the record and leaves no trace of what it replaced or why.

**Constraints**: Keep each correction as it is made, without asking anyone to record it; show the next writer only what bears on the field it writes.

**Workarounds**: The owner repeats the correction; a writer reads the owner's earlier records for examples.

**Solution ids**:
- [specification-writing](#specification-writing) (Specification Writing)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-exact-specification

<!-- esoi-base: name=830da3c2 principle=609a4895 state_description=6c699fc2 hints_of_measurement=dafdb52b problem_ids=d693590e solution_ids=78c76024 parent_ideal_ids=ade3d4a6 -->

**Name**: Exact specification

**Principle**: Every specification says exactly what its owner means: enough for a reader to act alone, and no more.

**State description**: A reader who was not there opens a record and understands it as its owner does. They act without asking, and the owner finds the result is what they meant.

**Hints of measurement**: A reader holding only the records restates the intent and the owner agrees. Questions back to the owner and the owner's corrections become fewer while records do not lengthen.

**Problem ids**:
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)
- [prob-owner-corrections-unlearned](#prob-owner-corrections-unlearned) (Owner corrections unlearned)

**Solution ids**:
- [specification-writing](#specification-writing) (Specification Writing)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

## Solutions

### specification-writing

<!-- esoi-base: name=4c1dd29f description=f4b72ebc purpose=cfb79e32 approach=2c7cb7b1 out_of_scope=48bf63ad measures_of_success=49509f7b milestones=8ecc5685 knowledge=ad96df0a parameters=33d0bf04 inputs=e342b578 outputs=0dc65556 effects=5a437170 usage_notes=1279d69c problem_ids=d693590e ideal_ids=8f7d156a metric_ids=d7e91467 interface_name=a9ca4842 implementations=4b877a3e selected=58276dcc parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 authoritative_metric_id=d7e91467 delegates_to=2bf7d23b change_driver=59e094f3 -->

> Chosen now: [Rate and rewrite](#specification-writingrate-and-rewrite) (it is the one selected).

**Name**: Specification Writing

**Description**: Rates each specification for precision, efficiency and clarity against its owner's words, and rewrites it until it passes.

**Purpose**: Help any writer of specifications, an AI above all, say exactly what the owner means, briefly, so a reader can act on it alone.

**Approach**: Judge each specification against the intent it stands for before work proceeds from it.

**Out of scope**: Whether fields are filled and links resolve; whether the intent is worthwhile; how well an implementation or a metric fits its solution.

**Measures of success**: A reader holding only the records acts as the owner would; every record others build on passes; the owner's corrections per record fall.

**Milestones**:
1. Specification quality: every record of this solution passes before anything is built from it.
2. Reliability: ten answers compared with a person's blind rating of the same record, agreement (weighted kappa) at least 0.4.
3. Specification quality: one trial passes: an agent holding only the records acts as the owner meant.

**Knowledge**:
- Useful context can be lost when an intent is translated into written records. *(perspective; the author's skill, definition of Intent)* <!-- k-specification-writing-1 -->
- AI-written records are usually published without a person reading each one, so their content is judged by no one unless the writer judges it. *(assumption; the author's practice in his own projects, 2026-10)* <!-- k-specification-writing-2 -->
- A rating is reviewable only when every level it can take is defined and each answer gives a reason. *(lesson; the tier 1 standard of 0.14.0, 2026-12-12)* <!-- k-specification-writing-3 -->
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

**Parameters**: The record rated, the owner's own words where there are any, and who rates in which role.

**Inputs**: One specification record of any type, with the records it links to.

**Outputs**: A brief for the rater; a level and a reason per question, the computed score, and whether the record passes.

**Effects**: A row in the ratings file per rating; the writer rewrites a record that does not pass.

**Usage notes**: See the skill's principles/specification_quality.md. Rate when a record is written or changed, and rewrite before building on a record that does not pass.

**Problem ids**:
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)
- [prob-owner-corrections-unlearned](#prob-owner-corrections-unlearned) (Owner corrections unlearned)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Metric ids**:
- [metric-specification-quality](#metric-specification-quality) (Specification quality)

**Interface name**: SpecificationWriting

**Implementations**:
- [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rate and rewrite)
- [template-questions-alone](#specification-writingtemplate-questions-alone) (Template questions alone)
- [form-check-only](#specification-writingform-check-only) (Form check only)
- [owner-reads-every-record](#specification-writingowner-reads-every-record) (Owner reads every record)
- [fresh-reader-restatement](#specification-writingfresh-reader-restatement) (Fresh reader restatement)
- [learn-from-corrections](#specification-writinglearn-from-corrections) (Learn from corrections)

**Selected**: [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rate and rewrite)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

**Authoritative metric id**: [metric-specification-quality](#metric-specification-quality) (Specification quality)

**Delegates to**:
- [structure-check](../../structure/structure_check/RECORDS.md#structure-check) (Structure Check)
- [the-steps](../the_standard/the_steps/RECORDS.md#the-steps) (The ESOI Steps)
- [the-standard](../the_standard/RECORDS.md#the-standard) (The Standard)
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Governs metric ids.

## Implementations

### specification-writing:rate-and-rewrite

<!-- esoi-base: solution_id=78c76024 name=c4452de2 description=58e88415 advantages=b158fe9c disadvantages=84ae0726 artifacts=f918083c uses_solution_ids=6a86dd61 -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Rate and rewrite

**Description**: The writer rates each record on the metric's three questions, each reason quoting the words in the record that hold it at its level, and rewrites what falls below the pass level; a rater that did not write it rates blind where much else rests on the record.

**Advantages**: Seconds per record, usable by hand, and each rating leaves a reason the next writer learns from. Selected because: a declared decision pending measurement: it alone judges content at a cost every record can bear.

**Disadvantages**: A writer is lenient with its own record until a blind rating says so.

**Artifacts**:
- [implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite](interface.py)

**Uses solution ids**:
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### specification-writing:template-questions-alone

<!-- esoi-base: solution_id=78c76024 name=8c99d8a0 description=a3b121e4 advantages=aa2a1908 disadvantages=03589a7f -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Template questions alone

**Description**: The writer answers the template's field questions and stops.

**Advantages**: No added cost.

**Disadvantages**: Nothing judges the answers, so the problem stays as it is.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:form-check-only

<!-- esoi-base: solution_id=78c76024 name=5b5f8df8 description=2c514018 advantages=c7f61847 disadvantages=c7609850 -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Form check only

**Description**: The structure check and its advisory word rules stand in for judging content.

**Advantages**: Free and automatic.

**Disadvantages**: Sees form and a word list, not meaning.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:owner-reads-every-record

<!-- esoi-base: solution_id=78c76024 name=a71bef81 description=91787fd8 advantages=11af81bd disadvantages=c544f5f0 -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Owner reads every record

**Description**: The owner reads and corrects each record before anything is built from it.

**Advantages**: Judges the meaning at its source.

**Disadvantages**: Costs the owner's attention on every record, and fails once AI writes more records than the owner can read.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:fresh-reader-restatement

<!-- esoi-base: solution_id=78c76024 name=8ddcf415 description=79fcbe00 advantages=87c81c40 disadvantages=391ff69a -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Fresh reader restatement

**Description**: An agent holding only the records restates what it would build, and that is compared with the owner's words.

**Advantages**: Tests directly whether a reader can act alone.

**Disadvantages**: A model call per record; not built or measured yet.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### specification-writing:learn-from-corrections

<!-- esoi-base: solution_id=78c76024 name=f37bdc2b description=f910f049 advantages=949e9adf disadvantages=cffca4ff artifacts=9fd11ca2 -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Learn from corrections

**Description**: Each time a person changes a field over earlier text, the before and after pair is kept; the writing brief shows, for the field written, the author's confirmed example, the nearest correction and its lesson, and the pairs are labelled cases for the metric's raters.

**Advantages**: The owner corrects a fault once. Examples and lessons are data, so more are added by naming a record or making a correction.

**Disadvantages**: Corrections are few, so lessons come from a handful of records until more accumulate.

**Artifacts**:
- [implementations/python/esoi/understanding/specification_writing/learning.py](learning.py)
- [implementations/python/esoi/structure/intent_registry/corrections.py](../../structure/intent_registry/corrections.py)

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
- [specification-writing](#specification-writing) (Specification Writing)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Parent metric ids, Run policy ids.
