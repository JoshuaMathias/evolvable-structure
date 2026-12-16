# skill_distribution

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's understanding tools](../../README.md) > [the_standard](../README.md) > skill_distribution

Part of [the_standard](../README.md)

## Guidance distribution (`skill-distribution`)

Deliver an author's current guidance, whole and safe, to all who would apply it.

- Out of scope: What the guidance says; its author decides that. It's also not where a shared copy is hosted, nor who may receive it.
- Entry call: `esoi.run("skill-distribution", '.')`
- Selected implementation: Generated public copy (`generated-public-copy`)
- Metric: none yet
- Implemented by: [`.claude-plugin/marketplace.json`](../../../../../../.claude-plugin/marketplace.json), [`implementations/python/esoi/data/skill/evolvable-structure/INDEX.md`](../../../data/skill/evolvable-structure/INDEX.md), [`implementations/python/esoi/data/skill/evolvable-structure/SKILL.md`](../../../data/skill/evolvable-structure/SKILL.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding.md`](../../../data/skill/evolvable-structure/coding.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/components.md`](../../../data/skill/evolvable-structure/coding/components.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/concept_ai_quest_qar.md`](../../../data/skill/evolvable-structure/coding/concept_ai_quest_qar.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/pipelines_and_experiments.md`](../../../data/skill/evolvable-structure/coding/pipelines_and_experiments.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/registry_and_templates.md`](../../../data/skill/evolvable-structure/coding/registry_and_templates.md) and 76 more

### Top implementations of Guidance distribution

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_skill` | 100% (26 of 26 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Shared copy fidelity. Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Shared copy fidelity (`measure-skill-copy-agreement`)

Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Generated public copy | `skill-distribution:generated-public-copy` | The author lists which files of the source are meant for others and marks any private passage within them. The shared copies are generated from that list, and a verification compares each copy with what the source would generate now and searches it for private terms, paths and addresses before anything is published. The copy is packaged so that receiving it takes one step. | [`interface.py`](interface.py) | selected |
| Copy made by hand | `skill-distribution:hand-copied-folder` | The author copies what is meant for others into a public place, leaves out what is private while copying, so the copy itself is never edited afterwards, and rereads the copy against the source before sharing it, each time the guidance changes. | no code yet |  |

## Metrics

- Shared copy fidelity (`metric-skill-copy-agreement`): Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it. (leader `live_skill`, 26 of 26 cases)

## Problems

- Guidance unsafe to share (`prob-skill-cannot-be-reached-safely`): Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.

## Ideals

- Faithful guidance (`ideal-installable-skill`): Guidance serves when those who apply it hold what its author means now, whole, and nothing the author did not mean for them.

## Where to go next

- Up: [implementations/python/esoi/understanding/the_standard](../README.md)
- Intent: [ESOI library's understanding tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
