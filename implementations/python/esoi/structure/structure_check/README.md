# Structure Check

**Purpose:** Run every structural rule on each change and report each finding by rule and path with its next action, quickly enough that nobody skips it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [A Project's Records and Code as One Structure](../README.md) > Structure Check

Part of [A Project's Records and Code as One Structure](../README.md)

## Structure Check (`structure-check`)

- Out of scope: Deciding whether a rule earns its place; judging quality beyond the rules.
- Delegates to: structure-budget, ownership-map
- Entry call: `esoi.run("structure-check", '.')`
- Selected implementation: Rule script (`rule-script`)
- Metric: Violation detection, Check dependability
- Implemented by: [`.github/workflows/publish.yml`](../../../../../.github/workflows/publish.yml), [`implementations/python/LICENSE`](../../../LICENSE), [`implementations/python/NOTICE`](../../../NOTICE), [`implementations/python/conftest.py`](../../../conftest.py), [`implementations/python/docs/configuration.md`](../../../docs/configuration.md), [`implementations/python/docs/evaluation-components.md`](../../../docs/evaluation-components.md), [`implementations/python/docs/rules.md`](../../../docs/rules.md), [`implementations/python/esoi/__main__.py`](../../__main__.py) and 202 more

### Top implementations of Structure Check

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (76 of 76 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Violation detection. Share of injected violations reported by the right rule and path.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Rule script | `structure-check:rule-script` | `esoi check` runs every registered rule group, the numbered rule modules, over the tree, registry and results, with strict mode, disabled ids, plugins and waivers; each finding is led by its rule id and path and says its next action. | [`interface.py`](interface.py) | selected |
| Rules as linter plugins | `structure-check:linter-plugins` | Runs each rule as a plugin of a linter people already use, so violations show in the editor and in existing hooks. | no code yet |  |
| Rules in prose | `structure-check:prose-rules` | The rules written in the standard document and followed by whoever read it, with code review as the check. | no code yet |  |

## Metrics

- Violation detection (`metric-violation-detection`): Share of injected violations reported by the right rule and path. It does not show the mistake behind each rule or what each rule has caught since. (leader `live_checker`, 76 of 76 cases)
- Check dependability (`metric-check-dependability`): Whether a clean tree is never flagged, an exception that no longer applies is reported, and how long the check takes. (leader `live_checker`, 76 of 76 cases)

## Problems

- Structure rules decay (`prob-structure-rules-decay`): Rules written in prose (where files go, which way imports point, what must be documented) are followed by whoever read them and broken by the next agent, and generated documents drift from what they describe.

## Ideals

- Self-evolving structure (`ideal-self-evolving-structure`): The structure notices where it falls short and improves itself at the moment a change makes it worse.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [A Project's Records and Code as One Structure](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
