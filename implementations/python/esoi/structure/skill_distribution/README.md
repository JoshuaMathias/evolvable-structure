# Distribute guidance

**Purpose:** Deliver an author's current guidance, whole and safe, to all who would apply it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Distribute guidance

Part of [Structure Tools](../README.md)

## [Distribute guidance](README.md) ([`skill-distribution`](SPECS.md#skill-distribution))

**Approach:** Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive.

**Application question:** Where do you keep your guidance, what of it is for others, and what must stay private?

**Out of scope:** What the guidance says; its author decides that. It's also not where a shared copy is hosted, nor who may receive it.

- **Problems:**
  - **[Guidance unsafe to share](SPECS.md#prob-skill-cannot-be-reached-safely):** Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.
- **Ideals:**
  - **[Faithful guidance](SPECS.md#ideal-installable-skill):** Guidance serves when those who apply it hold what its author means now, whole, and nothing the author did not mean for them.
- **Uses:** [Evolve documentation](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation)
- **Used by:** [Convey framework guidance](../../standards/the_standard/README.md), [Follow application steps](../../ui/the_steps/README.md), [Apply ESOI in AI behaviour](../../understanding/esoi_for_ai/README.md), [Write specifications](../../understanding/specification_writing/README.md), [Design the framework](../../README.md), [Ensure structure](../../README.md), [Apply the framework](../../README.md)
- **Entry call:** `esoi.run("skill-distribution", '.')`
- **Selected implementation:** **[Generated Public Copy](SPECS.md#skill-distributiongenerated-public-copy):** The author lists which files of the source are meant for others and marks any private passage within them. The shared copies are generated from that list, and a verification compares each copy with what the source would generate now and searches it for private terms, paths and addresses before anything is published. The copy is packaged so that receiving it takes one step.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-distribute-guidance):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: copies of an author's guidance: sound, stale, differing from another copy, holding planted private content, and a fresh installation beside the published copy. Pass rule: a case passes when verification answers correctly: a sound copy passes, a copy that is stale, differs or holds private content is caught, and a fresh installation equals the published copy. Ensures: Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it. Limits: It sees only the kinds of difference and of private content its cases plant, so private content of a kind the author did not name is not seen. A copy already in someone's hands that has since fallen behind is not seen.
- Implemented by: [`implementations/python/esoi/structure/skill_distribution/interface.py`](interface.py), [`implementations/python/esoi/structure/skill_distribution/skill.py`](skill.py), [`.claude-plugin/marketplace.json`](../../../../../.claude-plugin/marketplace.json), [`implementations/python/esoi/data/skill/evolvable-structure/INDEX.md`](../../data/skill/evolvable-structure/INDEX.md), [`implementations/python/esoi/data/skill/evolvable-structure/SKILL.md`](../../data/skill/evolvable-structure/SKILL.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding.md`](../../data/skill/evolvable-structure/coding.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/components.md`](../../data/skill/evolvable-structure/coding/components.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/concept_ai_quest_qar.md`](../../data/skill/evolvable-structure/coding/concept_ai_quest_qar.md) and 78 more

### Top implementations of Distribute guidance

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_skill` | 100% (26 of 26 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-distribute-guidance)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Generated Public Copy](SPECS.md#skill-distributiongenerated-public-copy)** | `skill-distribution:generated-public-copy` | The author lists which files of the source are meant for others and marks any private passage within them. The shared copies are generated from that list, and a verification compares each copy with what the source would generate now and searches it for private terms, paths and addresses before anything is published. The copy is packaged so that receiving it takes one step. | [`interface.py`](interface.py) | selected | [Evolve documentation](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation) |
| **[Copy Made by Hand](SPECS.md#skill-distributionhand-copied-folder)** | `skill-distribution:hand-copied-folder` | The author copies what is meant for others into a public place, leaves out what is private while copying, so the copy itself is never edited afterwards, and rereads the copy against the source before sharing it, each time the guidance changes. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-distribute-guidance):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_skill`, 26 of 26 cases)

## Problems

- **[Guidance unsafe to share](SPECS.md#prob-skill-cannot-be-reached-safely):** Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.

## Ideals

- **[Faithful guidance](SPECS.md#ideal-installable-skill):** Guidance serves when those who apply it hold what its author means now, whole, and nothing the author did not mean for them.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
