# Specifications of contextual_knowledge

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### contextual-knowledge

<!-- esoi-base: name=f6edec36 approach=e6464fb4 purpose=aa7c195b description=012d1c50 out_of_scope=1db87ea3 measures_of_success=a819c911 milestones=30bc208d knowledge=dfe8c8db parameters=eb942419 inputs=22b15ef5 outputs=57b22616 application_question=726714af problem_ids=af20471b ideal_ids=7260319a metric_ids=c633076f interface_name=e0f89587 implementations=da717c0c selected=da717c0c parent_problem_ids=97efeebd authoritative_metric_id=c633076f -->

> Chosen now: [A Context Column in knowledge.csv](#contextual-knowledgecontext-field) (it is the one selected).

**Name:** Hold knowledge in context

**Approach:** Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective.

**Purpose:** Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.

**Description:** Every knowledge row can state the perspective (whose view) and the context (which population, conditions or time) in which its claim holds, as two separate fields, so conflicting rows are weighed by perspective and context and a claim is applied only where it holds.

**Out of scope:** Deciding which context is right; contexts are compared by the solution's metric.

**Measures of success:** Share of knowledge rows with a stated perspective and context; conflicts resolved by context rather than discarded.

**Milestones:**
1. The knowledge reader carries optional perspective and context columns (2026-12-15, met).
2. Conflicting knowledge rows are compared by context before source.

**Knowledge:**
- ESOI's specification structure carries Joshua's epistemology (objectivity relative and contextual; as much data as reasonably possible; quantitative comparison of alternatives; alternative perspectives) through the intent as context, knowledge and cascades, the solution and implementation split with one metric, and perspectives as implementations; three gaps were found and specified: knowledge context, data coverage, perspectives considered. *(assumption; person:Joshua, 2026-12-15: "Explain how my epistemology is applied to the ESOI spec structure", then "Specify all three" for the gaps.)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-9 -->
- Knowledge specification fields are defined by the library, not the template; context is one of them. *(assumption; person:Joshua, 2026-12-15: "Keep it AI-defined")* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-10 -->
- Each knowledge item holds one perspective, a person's or a domain's; similar claims from distinct perspectives are separate items, each written from its own perspective. *(lesson; person:Joshua, 2026-12-15: "each knowledge item represents the perspective, so if there are multiple perspectives saying something similar they can be separate knowledge items written from the distinct perspective. Also in many cases it's a specific person but in other cases it may be a domain as with my dissertation and concept AI")* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-11 -->

**Parameters:** knowledge_row (The knowledge row), context (Its context)

**Inputs:** claim (A claim), kind (Its kind), source (Its source)

**Outputs:** row_with_context (The row with its context)

**Application question:** Where, and for whom, has this held true?

**Problem ids:**
- [prob-knowledge-context-unstated](../SPECS.md#prob-knowledge-context-unstated) (Knowledge without its context)
- [prob-perspectives-unrecorded](../SPECS.md#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids:**
- [ideal-whole-evidence](../SPECS.md#ideal-whole-evidence) (Whole evidence in context)

**Metric ids:**
- [metric-contextual-knowledge](#metric-for-hold-knowledge-in-context)

**Interface name:** knowledge

**Implementations:**
- [context-field](#contextual-knowledgecontext-field) (A Context Column in knowledge.csv)

**Selected:** [context-field](#contextual-knowledgecontext-field) (A Context Column in knowledge.csv)

**Parent problem ids:**
- [prob-measurements-untrusted](../../../../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

**Authoritative metric id:** [metric-contextual-knowledge](#metric-for-hold-knowledge-in-context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Effects, Usage notes, Specializes, Parent ideal ids, Governs metric ids.

## Implementations

### contextual-knowledge:context-field

<!-- esoi-base: name=4830b18c description=36eb7eab advantages=63ff8daf disadvantages=69365624 solution_id=0e0a0a4e uses_solution_ids=623144ea -->

**Name:** A Context Column in knowledge.csv

**Description:** `perspective` and `context` columns read by the knowledge reader and shown in generated pages. Built (2026-12-15): the reader, the SPECS.md bullets, `esoi knowledge add --perspective/--context` and the library's knowledge template carry it; a row without it stays valid, with no finding yet. Selected because: the only implementation.

**Advantages:** One field, read everywhere knowledge is read.

**Disadvantages:** Adds a field to every knowledge row; old rows start without it.

**Solution id:** [contextual-knowledge](#contextual-knowledge) (Hold knowledge in context)

**Uses solution ids:**
- [evolve-data-model](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) (Evolve a data model)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

## Metrics

### Metric for Hold knowledge in context

<!-- esoi-base: purpose=d719a782 cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=0e0a0a4e measuring_solution_ids=4cab97d8 parameters=9d9393e6 parent_metric_ids=2d3a7ac8 -->

**Metric id:** metric-contextual-knowledge · **Measures:** [contextual-knowledge](#contextual-knowledge)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per intent: a level and reason for validity, reliability and economy on the measurement-quality scale for how well its knowledge rows' perspective and context let conflicting rows be weighed; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]

**Solution ids:**
- [contextual-knowledge](#contextual-knowledge) (Hold knowledge in context)

**Measuring solution ids:**
- [measure-rating](../measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: the knowledge rows of an intent, through their perspective and context fields. Intended measurement: which of two conflicting rows holds here. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

**Parent metric ids:**
- [metric-owner-representation](../../SPECS.md#metric-for-refine-metrics-toward-owner-value)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
