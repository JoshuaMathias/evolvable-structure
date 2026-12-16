# Specifications of reference_set_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### reference-set-check

<!-- esoi-base: name=07dd924d approach=1fe5db70 purpose=cd0cf394 description=e07ca233 out_of_scope=d66e335a measures_of_success=953c3088 milestones=b706628f limitations=cb97fd02 knowledge=e5ca2615 parameters=87f504c4 inputs=675d6b5a outputs=66b179a7 application_question=ea874b9e problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=76dfcd70 implementations=7b0501a3 authoritative_metric_id=76dfcd70 delegates_to=e3b121c9 -->

> No implementation is selected yet.

**Name:** Reference-set check

**Approach:** Judge each returned set against reader-listed needed items, forbidden items and a size cap, and pass it only when it holds every needed item, no forbidden item and no more than the cap.

**Purpose:** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.

**Description:** Gives a pass or fail for each case, so a step that returns a set is judged on what it returned instead of on a general impression. Readers list the needed and forbidden items ahead of time, and a case may need nothing, in which case any returned item fails it. The cap comes from the limit of the step that uses the set, so a set that is too large to use fails even when it holds every needed item. A second reader repeats the lists for a sample of cases, so the check also shows how far its own lists can be trusted. Besides pass or fail it reports which needed items were missed and which forbidden items came back, so a failure can be fixed.

**Out of scope:** Whether a returned item is later used. Any claim about the quality of the step's results beyond the returned set.

**Measures of success:** Readers' lists of needed and forbidden items agree on the sample listed twice. Cases whose verdict an owner accepts on reading the lists. Every failed case names the exact missed or forbidden items. Passed share moves with the measure the step is meant to serve.

**Milestones:** 1. Measurement-quality scale: this method reaches tier 2 (review) on validity, reliability and economy, with the review done by a rater who did not write it.

**Limitations:** A need no reader listed is not seen. Verdicts are only as good as the readers' lists.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-reference-set-check-1 -->

**Parameters:**
- Needed items: For each case, the items the returned set must hold, listed by one reader; a case may need none, and any item returned for it then fails.
- Forbidden items: For each case, the items that must not be returned, listed by one reader.
- Second listing: A sample of cases for which a second reader makes the needed and forbidden lists again, to check the first reader's lists.
- Cap: The most items a returned set may hold, equal to the limit of the step that uses the set.

**Inputs:** Returned set: The items the step returned for each case, matched to that case's needed and forbidden lists.

**Outputs:**
- Case verdicts: Pass or fail for each case; a case passes only when the returned set holds every needed item, no forbidden item and no more than the cap.
- Passed share: The share of cases that passed, from 0 to 1, higher is better.
- Missed items: The needed items not returned, per case, as a list.
- Forbidden items returned: The forbidden items that were returned, per case, as a list.
- Share of needed items returned: The share of needed items that were returned, from 0 to 1, higher is better; a diagnostic, not for a Formula.
- Share of returned items that were needed: The share of returned items that were needed, from 0 to 1, higher is better; a diagnostic, not for a Formula.
- Lists agreement: 1 minus how often the two readers' lists disagree on the sample listed twice, from 0 to 1, higher is better.

**Application question:** Which items must each case's returned set hold, and which must it never hold?

**Problem ids:**
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids:**
- [metric-reference-set-check](#metric-for-reference-set-check)

**Implementations:**
- [listed-items](#reference-set-checklisted-items) (Needed and forbidden items listed per case)

**Authoritative metric id:** [metric-reference-set-check](#metric-for-reference-set-check)

**Delegates to:**
- [second-reading](../../metric_refinement/measurement-quality/second_reading/SPECS.md#second-reading) (Second reading)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### reference-set-check:listed-items

<!-- esoi-base: name=8b0c1235 description=3c6527ea advantages=1ec355ab disadvantages=88fa3e71 solution_id=86d2c9a8 -->

**Name:** Needed and forbidden items listed per case

**Description:** Not yet built. Each case lists its needed and forbidden items, and a returned set passes only when it holds every needed item, no forbidden item and no more than the cap.

**Advantages:** A pass or fail per case that names the item missed or wrongly returned.

**Disadvantages:** A need no one listed is not seen, and listing needs a reader per case.

**Solution id:** [reference-set-check](#reference-set-check) (Reference-set check)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Reference-set check

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 solution_ids=86d2c9a8 measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Metric id:** metric-reference-set-check · **Measures:** [reference-set-check](#reference-set-check)

> **Formula:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Formula:**

> **Measured by:**
>
> - **Measurement quality** ([measure-measurement-quality](../../metric_refinement/measurement-quality/measure_measurement_quality/SPECS.md#measure-measurement-quality)): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [reference-set-check](#reference-set-check) (Reference-set check)

**Measuring solution ids:**
- [measure-measurement-quality](../../metric_refinement/measurement-quality/measure_measurement_quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids:**
- [metric-measurement-quality](../../metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-measure-rating)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
