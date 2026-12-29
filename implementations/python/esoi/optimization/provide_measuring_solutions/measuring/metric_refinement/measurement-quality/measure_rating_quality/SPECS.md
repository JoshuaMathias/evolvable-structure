# Specifications of measure_rating_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### measure-rating-quality

<!-- esoi-base: name=0c8132fa approach=1cdb4113 purpose=e458ce65 description=75cd11fe measures_of_success=0429b94c milestones=2c2f39b5 limitations=a90c6083 parameters=66e480a2 application_question=7b0b63e7 specializes=585c7005 milestones_sentence=d2669d6e -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Rate scale levels

**Approach:** Improve a scale by rating its levels with a reason for each and checking them against how two raters rate the same items.

**Purpose:** Give people who rely on a rating scale levels they can trust to guide their decisions.

**Description:** A rating is only as useful as its scale. The levels should be degrees of how likely the rated thing is to fulfil its role, so each level means something different. They should keep apart the decisions the ratings feed, so that two different decisions never share a level. They should also be read the same way by two raters. The scale's own text is rated on three qualities: validity (the levels measure what they claim), reliability (raters read them alike) and economy (no level or word is wasted). Where two raters rate the same items, how far they agree is shown beside that rating. A scale is therefore improved before anyone relies on its ratings. Its area weights, level steps and pass bar are never written as a bare number: each comes with a recorded reason from the weighing of values.

**Measures of success:** Two raters give the same level to the same items on the scale. A second rater gives the scale's text the same level as the first. The scale's levels keep apart the decisions its ratings feed.

**Milestones:**
- every-scale-self-rated
  - **Sentence:** Share of scales naming this solution that carry a rating with a reason for each level from whoever specified them: 100%.
- every-scale-reviewed
  - **Sentence:** Share of those scales also rated by a rater who did not specify them, with both ratings kept: 100%.
- raters-agree
  - **Sentence:** Agreement between two raters on the same items for one scale: at or above the scale's pass bar.
- weighing-sourced
  - **Sentence:** Share of those scales whose area weights, level steps and pass bar each carry a recorded reason: 100%.

**Limitations:** Rates the scale's text, and rater agreement on real items is stronger evidence when it exists. Two raters who share training or bias can agree and still both be wrong.

**Parameters:** rated_scale (the rating scale being rated), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** Which rating scale do you want rated?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.
