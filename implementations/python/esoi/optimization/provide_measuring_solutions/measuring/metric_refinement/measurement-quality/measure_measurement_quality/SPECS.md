# Specifications of measure_measurement_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### measure-measurement-quality

<!-- esoi-base: name=d8fdf12f approach=01e03725 purpose=7b77cf71 description=661af24c out_of_scope=e3ded93a measures_of_success=0ac3d0cd milestones=5fa7bae5 limitations=61fbd903 parameters=ad8e06a0 application_question=4c33a00d specializes=585c7005 milestones_sentence=8d585e11 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure measurement quality

**Approach:** Rate each measure's validity, reliability and economy, each with a reason, and combine the three ratings into one weighted number that passes or fails.

**Purpose:** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

**Description:** A measure is relied on only as far as its result shows whether the solution it measures fulfils its role, and that can be judged from the measure's written specification before anyone runs it. Rating each measure this way questions it before the cost of running it, and holds every metric that uses the measure to the same questions. The importance of each area, the steps of each level and the passing line are taken from the recorded reasons in the Weighing solution, and none is written as a bare number.

**Out of scope:** Judging a measure from the results of running it.

**Measures of success:** How closely a second rater's level agrees with the first rater's on each area. How much more often measures rated low later disagree with intent owners than measures rated high. How often the weighted number can be reproduced from the three area ratings.

**Milestones:**
- every-measure-self-rated
  - **Sentence:** Every measure that names this solution has been rated on the scale by whoever specified it, with a reason for each level.
- every-measure-reviewed
  - **Sentence:** A rater who did not specify the measure rates it, and the two ratings are kept beside each other.
- weighing-sourced
  - **Sentence:** Every scale that names this solution takes its area weights, level steps and pass bar from a reason recorded by Weighing.

**Limitations:** Judges a measure's specification only, so it cannot show how the measure behaves on real results.

**Parameters:** rated_measure (the measure being rated), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** Which measure is being rated?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.
