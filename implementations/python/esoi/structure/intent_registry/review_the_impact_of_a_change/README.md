# Review the impact of a change

**Purpose:** Make sure what depends on a specification is looked at when it changes.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > Review the impact of a change

Part of [intent_registry](../README.md)

## [Review the impact of a change](README.md) ([`review-the-impact-of-a-change`](SPECS.md#review-the-impact-of-a-change))

**Approach:** Walk the links from the changed specification to what depends on it, nearest first, record a review on each dependent solution and intent with why, and close each with what was decided.

**Out of scope:** Deciding what to change in a dependent, and the change itself.

- **Problems:**
  - **[Reach of a change unknown](../../SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
  - **[Unseen dependencies](../../../SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Lasting progress](../../../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Evolve code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Understand next focus](../../../optimization/keep_metric_record/README.md), [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Link walk with recorded reviews](SPECS.md#review-the-impact-of-a-changelink-walk):** `esoi affects ID [--why TEXT --apply]` follows the link columns outward to four steps, `esoi reviewed ID --of CHANGED --why TEXT --apply` closes a review, and `esoi next` returns the open review as an act.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-review-the-impact-of-a-change):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a dependent of a changed specification was reviewed and the decision recorded. Holder: code.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/review_the_impact_of_a_change/trace.py`](trace.py)

### Top implementations of Review the impact of a change

| Implementation | Result | In use |
|---|---|---|
| Link walk with recorded reviews (`link-walk`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-review-the-impact-of-a-change)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Link walk with recorded reviews](SPECS.md#review-the-impact-of-a-changelink-walk)** | `review-the-impact-of-a-change:link-walk` | `esoi affects ID [--why TEXT --apply]` follows the link columns outward to four steps, `esoi reviewed ID --of CHANGED --why TEXT --apply` closes a review, and `esoi next` returns the open review as an act. | [`trace.py`](trace.py) | selected | [Evolve code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-review-the-impact-of-a-change):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
