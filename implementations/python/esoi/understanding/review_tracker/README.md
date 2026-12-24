# Review intents with their results

**Purpose:** Bring the whole of an intent and its latest results before its owner for review.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Review intents with their results

Part of [Pragmatic Understanding](../README.md)

## [Review intents with their results](README.md) ([`review-tracker`](SPECS.md#review-tracker))

**Approach:** Bring each specification of an intent before its owner beside its latest result, where they already review, and keep what they note with the specification it concerns.

**Application question:** What intent do you want to review, and what kinds of its specifications do you want to see?

**Out of scope:** Judging whether a result passes; this solution shows that judgement and keeps the reviewer's response to it. It's also not where a specification is written or corrected.

- **Problems:**
  - **[Review requires reading implementations](SPECS.md#prob-review-needs-implementations):** An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- **Ideals:**
  - **[Optimized human value](../../SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](../../structure/structure_check/README.md), [Follow application steps](../../ui/the_steps/README.md), [Ensure structure](../../README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("review-tracker", '.')`
- **Selected implementation:** **[Spreadsheet of the Whole Network](SPECS.md#review-trackertracker-and-sheet):** The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), one row for each specification with its latest result and whether it passed, and mirrored to a spreadsheet where the reviewer reads, sorts and writes in columns of their own. Rows are matched by the id of the specification, so the reviewer's columns are kept each time the tables are generated, and are stored beside the specifications; every other column is generated again.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-review-intents-with-their-results):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: review decisions, each made by a simulated or real intent owner from what is shown alone; where no one reviews (the offline tier) a decision is a case: a specification found beside its latest result, or a note found again after what is shown is refreshed. Pass rule: a decision passes when it is made from what is shown alone with the note on each kept; the value is the share of decisions that pass, over all decisions evaluated. Ensures: Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept. Limits: It sees whether a decision could be made and a note was kept, not whether the decision was a good one, nor whether the owner's contributions move toward the parts of the structure where they yield the most value. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.
- Implemented by: [`implementations/python/esoi/understanding/review_tracker/field_merge.py`](field_merge.py), [`implementations/python/esoi/understanding/review_tracker/interface.py`](interface.py), [`implementations/python/esoi/understanding/review_tracker/results_sheet.py`](results_sheet.py), [`implementations/python/esoi/understanding/review_tracker/sheets.py`](sheets.py), [`implementations/python/esoi/understanding/review_tracker/tracker.py`](tracker.py), [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/structure/structure_check/rules/generated.py`](../../structure/structure_check/rules/generated.py) and 8 more

### Top implementations of Review intents with their results

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_tracker` | 100% (10 of 10 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-review-intents-with-their-results)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Spreadsheet of the Whole Network](SPECS.md#review-trackertracker-and-sheet)** | `review-tracker:tracker-and-sheet` | The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), one row for each specification with its latest result and whether it passed, and mirrored to a spreadsheet where the reviewer reads, sorts and writes in columns of their own. Rows are matched by the id of the specification, so the reviewer's columns are kept each time the tables are generated, and are stored beside the specifications; every other column is generated again. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Pull Request Review](SPECS.md#review-trackerpull-request-review)** | `review-tracker:pull-request-review` | Each change proposed to a system is shown with a generated summary of the specifications and results it changes, and the reviewer responds there. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-review-intents-with-their-results):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_tracker`, 10 of 10 cases)

## Problems

- **[Review requires reading implementations](SPECS.md#prob-review-needs-implementations):** An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
