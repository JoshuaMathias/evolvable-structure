# Measured improvement

**Purpose:** Direct each piece of work to its solution's next priority, and show what it changed.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > Measured improvement

Part of [ESOI library's optimization tools](../README.md)

## Measured improvement (`keep-metric-record`)

- Out of scope: The work itself, and the judgement of whether it was good; this solution gives direction and keeps what the metric showed. It's also not a new measurement of the implementation: a reading takes what can be known at once, and a metric that is costly to run stays unread until running it is worthwhile.
- Delegates to: spec-search
- Entry call: `esoi.run("keep-metric-record", '.')`
- Selected implementation: Readings taken by a program (`library-modules`)
- Metric: Improvement accounting
- Implemented by: [`implementations/python/esoi/optimization/keep_metric_record/interface.py`](interface.py), [`implementations/python/esoi/optimization/keep_metric_record/iteration.py`](iteration.py), [`implementations/python/esoi/optimization/keep_metric_record/metric_meter.py`](metric_meter.py), [`implementations/python/esoi/optimization/keep_metric_record/metric_results.py`](metric_results.py), [`implementations/python/esoi/optimization/keep_metric_record/spec_slice.py`](spec_slice.py), [`implementations/python/evaluation/components/keep_metric_record/__init__.py`](../../../evaluation/components/keep_metric_record/__init__.py), [`implementations/python/evaluation/components/keep_metric_record/broken/__init__.py`](../../../evaluation/components/keep_metric_record/broken/__init__.py), [`implementations/python/evaluation/components/keep_metric_record/broken/naive_claims.py`](../../../evaluation/components/keep_metric_record/broken/naive_claims.py) and 5 more

### Top implementations of Measured improvement

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_record` | 100% (67 of 67 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Improvement accounting. Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Readings taken by a program | `keep-metric-record:library-modules` | A program stands around each piece of work and calls no model. Before the work, it finds in the intent specification the solution the request serves and that solution's next milestone, and reads the solution's metric from its latest current result or from an offline run within a time limit. After the work, it reads the metric again, writes both readings to a ledger of its own, and sets them beside what the worker reported. The source of the specification, the means of reading and the ledger are each given to it, so each can be replaced alone. | [`interface.py`](interface.py) | selected |
| Values the worker reports | `keep-metric-record:worker-reported` | Whoever does the work states in their own closing account which solution and priority the work served and what the metric was before and after, and a reviewer verifies the account when they choose to. | no code yet |  |

## Metrics

- Improvement accounting (`metric-keep-metric-record`): Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work. (leader `live_record`, 67 of 67 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
