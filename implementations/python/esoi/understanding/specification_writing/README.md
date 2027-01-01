# Write specifications

**Purpose:** Represent the intent owner's meaning exactly in every specification.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Write specifications

Part of [Pragmatic Understanding](../README.md)

## [Write specifications](README.md) ([`specification-writing`](SPECS.md#specification-writing))

**Approach:** Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing. For problems, ideals and solutions, decide the set (with candidates from Brainstorm specifications), write each, link them with the check that every critical problem is opposed by an ideal, reuse where an existing one serves, and iterate until a pass adds or changes nothing. For a solution, combine the metric solutions that Brainstorm specifications applied into the solution's one authoritative metric, with equal shares at each level of its structure unless a reason is stated, write its cases and its cascade, and check that the metric tells a worse implementation from a better one.

**Application question:** What do you want put into words, and who can say whether it's what you meant?

**Out of scope:** Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, not a means of choosing between implementations, and not the specifications of an intent or of an implementation, which Define the intent and Write implementations write.

- **Problems:**
  - **[Intent lost in its specification](SPECS.md#prob-intent-lost-in-specification):** A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
  - **[Corrections repeated](SPECS.md#prob-owner-corrections-unlearned):** A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.
  - **[Problems missing or untrue](SPECS.md#prob-problems-missing-or-untrue):** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.
  - **[Ideals leave problems unopposed](SPECS.md#prob-ideals-leave-problems-unopposed):** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.
  - **[Solution reinvented or underspecified](SPECS.md#prob-solution-reinvented-or-underspecified):** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.
  - **[Best undefined before build](SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.
  - **[Intent lost in translation](../../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **Ideals:**
  - **[Exact specification](SPECS.md#ideal-exact-specification):** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.
  - **[True problems](SPECS.md#ideal-true-problems):** Each problem says what is true today, so that what is built answers something real.
  - **[Every critical problem opposed](SPECS.md#ideal-every-critical-problem-opposed):** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.
  - **[Solution ready to carry out](SPECS.md#ideal-solution-ready-to-carry-out):** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.
  - **[Best decided first](SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Define rating scales](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/README.md), [Hold intent specifications](../../structure/intent_registry/README.md), [Display specifications readably](../readable_specs/README.md), [Distribute guidance](../../structure/skill_distribution/README.md), [Brainstorm specifications](../brainstorm_specifications/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Follow application steps](../../ui/the_steps/README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("specification-writing", '.')`
- **Selected implementation:** **[Rated Writing Taught by Corrections](SPECS.md#specification-writingrate-and-rewrite):** One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. For problems, ideals and solutions it also decides, writes and links the set, in the order problems, ideals, solutions. It decides each set from the candidates that Brainstorm specifications proposes, and gives a part its own solution only where its definition of best differs. It writes and rates each specification as above, links them, and checks that every critical problem is opposed by an ideal. It writes only the candidates that Brainstorm specifications marks new, since it has already found and applied the existing ones for solutions. What reuse finds, such as the problems and ideals an existing solution came from or a need already met, can change the set of an earlier type, so it returns there until a pass adds or changes nothing or the owner says it is done. It asks the owner only for the open questions, to confirm the ideals and where a choice sets direction.
- **Metric:** **[Measure content representation](SPECS.md#metric-for-write-specifications-specification-quality):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
  - **Formula:** [(content-representation, 1)]
  - **Measured by:**
    - **[Measure content representation](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/README.md):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
      - **Parameters:** Medium: words, as the specification-quality application of the content-representation measure. Owner: the intent owner whose meaning each specification states. Audience: a reader holding only the specification's words. Areas: Precision, Efficiency and Clarity (the last two together are revising), each rated field by field by a rater who did not write the specification, the three combined into one rating whose weights, level steps and pass bar Weighing records. Was the solution Specification quality (measure-specification-quality), now only these parameters. Purpose: Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original. Approach: A specification is judged by what a reader holding only its words can recover of the owner's meaning, field by field. Precision asks whether the words state that meaning and nothing else. Revising asks whether every word earns its place and the field is understood at first read. Padding does not raise the result. Measures of success: Precision: the share of fields whose stated content matches the owner's meaning, as judged by a blind rater. Efficiency: the share of fields in which a blind rater finds every word carrying meaning. Clarity: the share of fields a blind rater understands at first read. Combined rating: the share of specifications that pass. Delegation: the share of rated fields on which a delegate given only the specification acts as the owner would. Limitations: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.
- **Metric:** **[Rate a field against its definition](SPECS.md#metric-for-write-specifications-specification-set):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.25), (measure-success-share, 0.25), (measure-solution-applicability, 0.25), (measure-perspective-coverage, 0.25)]
  - **Measured by:**
    - **[Rate a field against its definition](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
      - **Parameters:** Field definition: the template's question, parts and what it is not, for each field of each specification written, whatever its type.
    - **[Measure the share of tries that turned out right](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: for problems, a problem that a person who knows the field accepts as true and not a strawman; for ideals, a critical problem opposed by an ideal or moved to the list of what will not be done, with its reason. Tries: the problems or critical problems of the set.
    - **[Measure solution applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability):** Tell those about to create something whether an existing solution could already do the job.
      - **Parameters:** Judges: one. Inputs: for each need of the intent, the purpose and the existing solutions found, and whether one was applied. Used for the solutions type only.
    - **[Measure perspective coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage):** Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.
      - **Parameters:** Subject: the full specifications written, at the owner's feedback on them, and the metric written for each solution. Perspectives: those that bear on the subject, from the framework's judgement of what counts as known. Counted: a perspective that contributed or was named as missing.
- Implemented by: [`implementations/python/esoi/understanding/specification_writing/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_writing/learning.py`](learning.py), [`implementations/python/esoi/structure/intent_registry/corrections.py`](../../structure/intent_registry/corrections.py), [`skill/evolvable-structure/principles/specification_lessons.md`](../../../../../skill/evolvable-structure/principles/specification_lessons.md), [`skill/evolvable-structure/principles/specification_quality.md`](../../../../../skill/evolvable-structure/principles/specification_quality.md)

### Top implementations of Write specifications

| Implementation | Result | In use |
|---|---|---|
| Rated Writing Taught by Corrections (`rate-and-rewrite`) | not measured | selected |
| Owner Reading and Teaching (`owner-reads-every-spec`) | not measured |  |
| Each Type Written Once, in Order (`write-once-in-order`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure content representation](SPECS.md#metric-for-write-specifications-specification-quality)**. Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rated Writing Taught by Corrections](SPECS.md#specification-writingrate-and-rewrite)** | `specification-writing:rate-and-rewrite` | One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. For problems, ideals and solutions it also decides, writes and links the set, in the order problems, ideals, solutions. It decides each set from the candidates that Brainstorm specifications proposes, and gives a part its own solution only where its definition of best differs. It writes and rates each specification as above, links them, and checks that every critical problem is opposed by an ideal. It writes only the candidates that Brainstorm specifications marks new, since it has already found and applied the existing ones for solutions. What reuse finds, such as the problems and ideals an existing solution came from or a need already met, can change the set of an earlier type, so it returns there until a pass adds or changes nothing or the owner says it is done. It asks the owner only for the open questions, to confirm the ideals and where a choice sets direction. | [`interface.py`](interface.py) | selected | [Define rating scales](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/README.md), [Hold intent specifications](../../structure/intent_registry/README.md), [Display specifications readably](../readable_specs/README.md), [Distribute guidance](../../structure/skill_distribution/README.md), [Brainstorm specifications](../brainstorm_specifications/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Owner Reading and Teaching](SPECS.md#specification-writingowner-reads-every-spec)** | `specification-writing:owner-reads-every-spec` | The intent owner reads each specification against what they mean, corrects it until precision, efficiency and clarity hold, and tells its writer the reason for each correction, so the writer brings it to the next. | no code yet |  | none |
| **[Each Type Written Once, in Order](SPECS.md#specification-writingwrite-once-in-order)** | `specification-writing:write-once-in-order` | The AI writes the problems, then the ideals, then the solutions once each from the owner's words, without generating candidates, checking that every critical problem is opposed, looking for an existing solution or returning to an earlier type. | no code yet |  | none |

## Metrics

- **[Measure content representation](SPECS.md#metric-for-write-specifications-specification-quality):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
- **[Rate a field against its definition](SPECS.md#metric-for-write-specifications-specification-set):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

## Problems

- **[Intent lost in its specification](SPECS.md#prob-intent-lost-in-specification):** A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
- **[Corrections repeated](SPECS.md#prob-owner-corrections-unlearned):** A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.
- **[Problems missing or untrue](SPECS.md#prob-problems-missing-or-untrue):** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.
- **[Ideals leave problems unopposed](SPECS.md#prob-ideals-leave-problems-unopposed):** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.
- **[Solution reinvented or underspecified](SPECS.md#prob-solution-reinvented-or-underspecified):** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.
- **[Best undefined before build](SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.

## Ideals

- **[Exact specification](SPECS.md#ideal-exact-specification):** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.
- **[True problems](SPECS.md#ideal-true-problems):** Each problem says what is true today, so that what is built answers something real.
- **[Every critical problem opposed](SPECS.md#ideal-every-critical-problem-opposed):** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.
- **[Solution ready to carry out](SPECS.md#ideal-solution-ready-to-carry-out):** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.
- **[Best decided first](SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
