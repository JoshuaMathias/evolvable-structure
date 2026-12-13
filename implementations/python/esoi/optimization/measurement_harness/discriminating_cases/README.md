# Discriminating Cases

**Purpose:** Prove that a solution's cases can tell a sound implementation from a naive one, even when only one implementation exists.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Implementations Chosen on Evidence](../../README.md) > [Measurement Harness](../README.md) > Discriminating Cases

Part of [Measurement Harness](../README.md)

## Discriminating Cases (`discriminating-cases`)

- Out of scope: Inventing rivals that exist only to lose a comparison.
- Entry call: `esoi.run("discriminating-cases", '.')`
- Selected implementation: Broken baselines (`broken-baselines`)
- Metric: Case discrimination
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/discriminating_cases/interface.py`](interface.py)

### Top implementations of Discriminating Cases

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Case discrimination. Share of solutions with a single implementation whose naive baselines all fail the cases.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Broken baselines | `discriminating-cases:broken-baselines` | Each solution with a single implementation keeps naive implementations in its `broken/` folder, and one test proves each fails the cases. | [`interface.py`](interface.py) | selected |
| Mutants of the selected implementation | `discriminating-cases:mutation-testing` | Changes the selected implementation automatically, one small mutation at a time, and counts the mutants the cases fail to catch. | no code yet |  |

## Metrics

- Case discrimination (`metric-case-discrimination`): Share of solutions with a single implementation whose naive baselines all fail the cases. One test proves each baseline fails its cases; the share itself is not reported by a run.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Implementations Chosen on Evidence](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
