# ESOI applied to AI behaviour

**Purpose:** Ensure AI acts by ESOI's principles in its own work.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > ESOI applied to AI behaviour

Part of [ESOI library's understanding tools](../README.md)

## ESOI applied to AI behaviour (`esoi-for-ai`)

- Out of scope: The general ability of an AI; only whether it acts by the principles. It's also not how people learn the framework, and not the judgement of one piece of work, only of how an AI behaves across situations.
- Delegates to: the-standard, spec-search
- Entry call: `esoi.run("esoi-for-ai", '.')`
- Selected implementation: Standing instructions (`skill-as-standing-instructions`)
- Metric: Behaviour adherence
- Implemented by: [`.claude-plugin/marketplace.json`](../../../../../.claude-plugin/marketplace.json), [`implementations/python/esoi/data/skill/evolvable-structure/INDEX.md`](../../data/skill/evolvable-structure/INDEX.md), [`implementations/python/esoi/data/skill/evolvable-structure/SKILL.md`](../../data/skill/evolvable-structure/SKILL.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding.md`](../../data/skill/evolvable-structure/coding.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/components.md`](../../data/skill/evolvable-structure/coding/components.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/concept_ai_quest_qar.md`](../../data/skill/evolvable-structure/coding/concept_ai_quest_qar.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/pipelines_and_experiments.md`](../../data/skill/evolvable-structure/coding/pipelines_and_experiments.md), [`implementations/python/esoi/data/skill/evolvable-structure/coding/registry_and_templates.md`](../../data/skill/evolvable-structure/coding/registry_and_templates.md) and 102 more

### Top implementations of ESOI applied to AI behaviour

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `reference_good` | 100% (52 of 52 cases) | free |  |
| 2 | `reference_bad` | 0% (0 of 52 cases) | n/a |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Behaviour adherence. Ensures an AI's work acts by the intent owner's principles, in restraint as much as in action, as a result of how it was given them.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [ESOI behaviour judge](esoi_behaviour_judge/README.md) (solution with implementations): Judge whether AI work acts by ESOI's principles as the intent owner would.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["ESOI applied to AI behaviour<br/><i>esoi-for-ai</i>"]
    s1["ESOI behaviour judge<br/><i>esoi-behaviour-judge</i>"]
    s1 -->|"A verdict, pass or fail, with its reason in one line"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Standing instructions | `esoi-for-ai:skill-as-standing-instructions` | The author's principles are part of what the AI reads before every task, so they are present whether or not a task appears to call for them, and the AI closes its work with a short account of how it applied them. | [`interface.py`](interface.py) | selected |
| Principles on request | `esoi-for-ai:skill-on-request` | The AI sees only a short description of the principles and reads them in full when it judges that a task concerns design, reuse or how it should behave; that judgement is part of what is measured. | [`skill_on_request.py`](../../../evaluation/components/behave_by_esoi/impls/skill_on_request.py) |  |
| No principles given | `esoi-for-ai:no-skill` | The AI works from its general training and from whatever a person corrects in conversation. | [`no_skill.py`](../../../evaluation/components/behave_by_esoi/impls/no_skill.py) |  |
| Review by perspectives | `esoi-for-ai:perspective-review` | After drafting its work, the AI has it reviewed from several named perspectives, each holding the principles with a different concern, and revises the work by what they find. | no code yet |  |

## Metrics

- Behaviour adherence (`metric-esoi-behaviour-adherence`): Ensures an AI's work acts by the intent owner's principles, in restraint as much as in action, as a result of how it was given them. (leader `reference_good`, 52 of 52 cases)

## Problems

- AI behaviour drifts from principles (`prob-ai-behaviour-drifts-from-principles`): An AI given an intent owner's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.

## Ideals

- Principled behaviour (`ideal-principled-behaviour`): A principle exists to the degree that it is acted on. An AI that holds an intent owner's principles acts by them where they call for action and where they call for restraint, so its work can be trusted without being read.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Down: [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge](esoi_behaviour_judge/README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
