# Specifications of specification_writing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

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
- [specification-writing](#specification-writing) (Specification writing)

**Ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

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
- [specification-writing](#specification-writing) (Specification writing)

**Ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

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
- [specification-writing](#specification-writing) (Specification writing)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### specification-writing

<!-- esoi-base: name=34db89e6 approach=d6baace2 purpose=84e06a5f description=8001a78d out_of_scope=e43343a7 measures_of_success=e5208bc5 milestones=7dc79f13 knowledge=de58029e tags=ec591713 parameters=0eae91cd inputs=674d34f6 outputs=4202faeb effects=e07d3159 usage_notes=e58530ad application_question=d0245ac4 problem_ids=d693590e ideal_ids=8f7d156a metric_ids=d7e91467 interface_name=a9ca4842 implementations=00dabe44 selected=58276dcc parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 authoritative_metric_id=d7e91467 delegates_to=60d570a9 change_driver=59e094f3 milestones_sentence=b058ca2b -->

> Chosen now: [Rated writing taught by corrections](#specification-writingrate-and-rewrite) (it is the one selected).

**Name:** Specification writing

**Approach:** Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing.

**Purpose:** Represent the intent owner's meaning exactly in every specification.

**Description:** A specification is worth building on only when it says what its intent owner means, and words can't be assumed to do so because they are complete. Every specification is judged against the meaning it stands for in three areas held together: precision, that each field answers its role with all that is meant and nothing else; efficiency, that every word carries meaning; and clarity, that a reader with only the specification understands it as the owner would. Each judgement has a defined meaning and a reason naming the words at fault, so a rating directs its own rewrite. Rigor rises only where more depends on a specification: the writer's own rating first, then a rater who did not write it, then the work of a delegate who acts from it, and finally the intent owner. Each correction the owner makes is retained with what it replaced and brought to whoever next writes a field of that kind, so the owner's standard is learned and not asked for twice.

**Out of scope:** Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, and not a means of choosing between implementations.

**Measures of success:** The quality with which specifications represent their intent owner, as the owner would judge it.

**Milestones:**
- self-rating-passes
  - **Sentence:** Self-rating passes for every specification of this library's top intent: Sound or Full in all three areas.
- review-passes-specification
  - **Sentence:** Review passes for every specification of that intent that other work builds on, and for the intent as a whole.
- trial-trials-delegate
  - **Sentence:** Trial: In all of 7 trials, a delegate holding only the specifications applies them as the intent owner would (Sound or Full), and closer than a delegate given specifications written from the template prompts alone.
- confirmation-intent-owner
  - **Sentence:** Confirmation: The intent owner confirms the intent specification, and across the 30 specifications written next, no correction of a kind already made recurs.

**Knowledge:**
- Useful context can be lost when consciousness is translated into words, so a specification is judged against the meaning it came from and not by its own completeness. *(assumption; Chosen by the author; the definition of Intent in the skill)* <!-- k-specification-writing-1 -->
- Writers and speakers overestimate how well their words convey what they meant, so the objective rating of a specification comes from a rater that did not write it. *(evidence; Keysar and Henly, Speakers' Overestimation of Their Effectiveness, 2002)* <!-- k-specification-writing-2 -->
- A rating can be reviewed and repeated only when every level it can take is defined in observable terms and each rating gives its reason. *(evidence; Behaviourally anchored rating scales: Smith and Kendall, Retranslation of Expectations, 1963)* <!-- k-specification-writing-3 -->
- Each correction the intent owner made of an AI-written field has been drawn into a general lesson and kept with the correction that taught it, so a writer is shown the lessons that bear on the field at hand and need not rediscover them. *(evidence; The lessons drawn from the author's corrections: principles/specification_lessons.md in the skill)* <!-- k-specification-writing-4 -->
- A field prompt asks one question; a prompt joined by ', and' or asking two things is two fields. *(lesson; person:Joshua, 2026-12-15: "I'm not sure about context being two questions, the ', and' should have been a hint of this")* <!-- k-specification-writing-5 -->
- Specs are an art form and formal definition standards do not apply, so a term is clear when a reader who searches its words on the web, with their most likely connotations, would understand it as intended; a word is fixed or glossed only where its likely meaning differs from the intended one or the search would mislead, and plain or standard terms are left alone, with no padding by definitions. *(perspective; person:the owner, 2026-12-16 (relayed): specs are an art form, APA-style definitions do not apply; the clarity test for a word is whether a web search of the words, with their likely connotations, would be understood appropriately.)* [perspective: owner] <!-- k-specification-writing-6 -->

**Tags:** [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters:** The specification rated, the intent owner's own words where there are any, and who rates, and whether as writer, blind reviewer or intent owner.

**Inputs:** One specification of any type, with the specifications it connects to

**Outputs:** For each specification rated, a level and a reason in each area, and whether it passes; for whoever writes next, what the intent owner's corrections teach

**Effects:** Each rating is recorded; a person's change over earlier text is retained as a correction.

**Usage notes:** Rate when a specification is written or changed, and rewrite before building on one that does not pass.

**Application question:** What specification do you want rated against what you mean, and who should rate it?

**Problem ids:**
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)
- [prob-owner-corrections-unlearned](#prob-owner-corrections-unlearned) (Corrections repeated)

**Ideal ids:**
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Metric ids:**
- [metric-specification-quality](#metric-for-specification-writing)

**Interface name:** SpecificationWriting

**Implementations:**
- [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rated writing taught by corrections)
- [owner-reads-every-spec](#specification-writingowner-reads-every-spec) (Owner reads and teaches)

**Selected:** [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rated writing taught by corrections)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Authoritative metric id:** [metric-specification-quality](#metric-for-specification-writing)

**Delegates to:**
- [structure-check](../../structure/structure_check/SPECS.md#structure-check) (Structure check)
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)

**Change driver:** alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Governs metric ids.

### measure-specification-quality

<!-- esoi-base: name=d5d4eb8f approach=9baf8754 purpose=b3f0292f description=ca959b93 measures_of_success=892d2a5e milestones=829590b0 limitations=606d9043 application_question=3e7f0f91 milestones_sentence=f535a721 -->

> No implementation is selected yet.

**Name [human]:** Specification quality

**Approach:** A specification is judged by what a reader holding only its words can recover of the owner's meaning, field by field. Precision asks whether the words state that meaning and nothing else. Revising asks whether every word earns its place and the field is understood at first read. Padding does not raise the result.

**Purpose [human]:** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

**Description:** A specification is worth what the delegate of its owner can do with it, and the words are all the delegate has. Each field is rated against the role it serves, using the owner's stated meaning. Precision is what the specification states: all the owner means and nothing else. Efficiency and Clarity together are revising, the owner's word to confirm. Revising is changing what precision states so that it reaches the reader: every word carries meaning, and the field is understood at first read. The three ratings become one, so better wording raises it and extra length does not. A rater who did not write the specification and has seen only its fields gives the rating. Weighing records the area weights, the level steps and the pass bar, each with its reason.

**Measures of success:** Precision: the share of fields whose stated content matches the owner's meaning, as judged by a blind rater. Efficiency: the share of fields in which a blind rater finds every word carrying meaning. Clarity: the share of fields a blind rater understands at first read. Combined rating: the share of specifications that pass. Delegation: the share of rated fields on which a delegate given only the specification acts as the owner would.

**Milestones:**
- self-rated
  - **Sentence:** Every specification is rated by its author on the specification-quality scale.
- reviewed-blind
  - **Sentence:** A rater who did not write the specification and does not know its author's rating gives the same pass or fail on every specification.
- trial-carried
  - **Sentence:** A delegate given only the specification acts as the owner would on every field rated.
- owner-confirmed
  - **Sentence:** The intent owner says that each rated specification represents their meaning.
- weighing-sourced
  - **Sentence:** Every scale that names this solution takes its area weights, level steps and pass bar from a reason recorded by Weighing.

**Limitations [human]:** It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.

**Application question:** Which specifications do you want rated?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### specification-writing:rate-and-rewrite

<!-- esoi-base: name=a18b237a description=8811a72b advantages=6e2feceb disadvantages=9c782693 artifacts=0542cbe2 solution_id=78c76024 uses_solution_ids=98d5dd60 -->

**Name:** Rated writing taught by corrections

**Description:** One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated.

**Advantages:** Because the writer rates as they write, every specification is judged at almost no cost, by hand as well as with tools. Because each reason quotes the words at fault, a rating says what to rewrite. Because corrections are retained as they are made, the intent owner corrects a fault once, and their standard accumulates.

**Disadvantages:** A writer is lenient with their own words, so objectivity depends on a rater that did not write the specification, which costs attention or AI calls each time. Learning reaches only the kinds of field the intent owner has already corrected, and drawing a general lesson from a particular change is itself a judgement that can be wrong.

**Artifacts:**
- [implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite](interface.py)
- [implementations/python/esoi/understanding/specification_writing/learning.py](learning.py) | selects the example, correction and lesson shown for a field, and checks raters against the pairs
- [implementations/python/esoi/structure/intent_registry/corrections.py](../../structure/intent_registry/corrections.py) | retains each correction as it is made
- [skill/evolvable-structure/principles/specification_quality.md](../../../../../skill/evolvable-structure/principles/specification_quality.md) | the metric as a writer reads it
- [skill/evolvable-structure/principles/specification_lessons.md](../../../../../skill/evolvable-structure/principles/specification_lessons.md) | the lessons drawn from the owner's corrections
- $ esoi specs corrections | lists the corrections retained, and with --calibrate checks raters against them

**Solution id:** [specification-writing](#specification-writing) (Specification writing)

**Uses solution ids:**
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Intent registry)
- [readable-specs](../readable_specs/SPECS.md#readable-specs) (Readable specifications)
- [skill-distribution](../the_standard/skill_distribution/SPECS.md#skill-distribution) (Guidance distribution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### specification-writing:owner-reads-every-spec

<!-- esoi-base: name=50dab593 description=849577a6 advantages=d1030d52 disadvantages=11ac0d49 solution_id=78c76024 -->

**Name:** Owner reads and teaches

**Description:** The intent owner reads each specification against what they mean, corrects it until precision, efficiency and clarity hold, and tells its writer the reason for each correction, so the writer brings it to the next.

**Advantages:** Because the intent owner holds the meaning, each judgement is made at its source and needs no interpretation.

**Disadvantages:** It spends the intent owner's attention on every specification, so it limits how much can be specified, most of all when AI writes more than a person can read. The owner also reads their own meaning into words that would not carry it to another reader, and a reason told to one writer does not reach the next.

**Solution id:** [specification-writing](#specification-writing) (Specification writing)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Specification writing

<!-- esoi-base: purpose=e439558d cascading_conditionals=6a1b5b28 expiration=a42bf60b solution_ids=78c76024 measuring_solution_ids=21b026e4 cascading_conditionals_instruction=04487549 cascading_conditionals_rating=a4aeebff cascading_conditionals_pass=b7886a2f cascading_conditionals_when=0953d3a2 -->

**Metric id:** metric-specification-quality · **Measures:** [specification-writing](#specification-writing)

> **Formula:** The weighted average of the three ratings (half precision, half efficiency and clarity).

**Formula:**

> **Measured by:**
>
> - **Specification quality** ([measure-specification-quality](#measure-specification-quality)): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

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
- [specification-writing](#specification-writing) (Specification writing)

**Measuring solution ids:**
- [measure-specification-quality](#measure-specification-quality) (Specification quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
