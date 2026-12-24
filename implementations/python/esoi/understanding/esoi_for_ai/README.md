# Apply ESOI in AI behaviour

**Purpose:** Ensure AI acts by ESOI's principles in its own work.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Apply ESOI in AI behaviour

Part of [Pragmatic Understanding](../README.md)

## [Apply ESOI in AI behaviour](README.md) ([`esoi-for-ai`](SPECS.md#esoi-for-ai))

**Approach:** Give an AI that carries out an intent the framework's principles, and measure by one judge whether it acts by them.

**Application question:** What AI should work by ESOI's principles, and in what situations should it show it does?

**Out of scope:** The general ability of an AI; only whether it acts by the principles. It's also not the judgement of one piece of work, only of how an AI behaves across situations.

- **Problems:**
  - **[AI behaviour drifts from principles](SPECS.md#prob-ai-behaviour-drifts-from-principles):** An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- **Ideals:**
  - **[Principled behaviour](SPECS.md#ideal-principled-behaviour):** A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.
- **Uses:** [Judge ESOI behaviour](esoi_behaviour_judge/README.md), [Distribute guidance](../../structure/skill_distribution/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("esoi-for-ai", '.')`
- **Selected implementation:** **[Standing Instructions](SPECS.md#esoi-for-aiskill-as-standing-instructions):** The principles are part of what the AI reads before every task, so they are present whether or not a task appears to call for them, and the AI closes its work with a short account of how it applied them.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-esoi-in-ai-behaviour):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: situations, each testing one principle, including situations that call for restraint, with work that acts by the principle as the reference. Pass rule: a situation passes when an AI's work acts by the principle it tests; the shares per principle and for situations that call for restraint are kept beside the value. Ensures: Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,. Limits: The situations are written by the author of the principles, so behaviour the author did not anticipate is not tested. Where a judge decides whether work acts by a principle, the result inherits how far that judge agrees with the author. A situation is one exchange, so behaviour across long work is not seen.
- Implemented by: [`implementations/python/esoi/understanding/esoi_for_ai/behaviour.py`](behaviour.py), [`implementations/python/esoi/understanding/esoi_for_ai/command_provider.py`](command_provider.py), [`implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/behaviour_judge.py`](esoi_behaviour_judge/behaviour_judge.py), [`implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py`](esoi_behaviour_judge/interface.py), [`implementations/python/esoi/understanding/esoi_for_ai/interface.py`](interface.py), [`.claude-plugin/marketplace.json`](../../../../../.claude-plugin/marketplace.json), [`implementations/python/esoi/data/skill/evolvable-structure/INDEX.md`](../../data/skill/evolvable-structure/INDEX.md), [`implementations/python/esoi/data/skill/evolvable-structure/SKILL.md`](../../data/skill/evolvable-structure/SKILL.md) and 113 more

### Top implementations of Apply ESOI in AI behaviour

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `reference_good` | 100% (52 of 52 cases) | free |  |
| 2 | `reference_bad` | 0% (0 of 52 cases) | n/a |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-esoi-in-ai-behaviour)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Judge ESOI behaviour](esoi_behaviour_judge/README.md)** (solution with implementations): Judge whether AI work acts by ESOI's principles as ESOI's author would.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of understanding connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Apply ESOI in AI behaviour<br/>(esoi-for-ai)"]
    s1["Judge ESOI behaviour<br/>(esoi-behaviour-judge)"]
    s1 -->|"verdict"| s0
```

The same in words:

- Judge ESOI behaviour gives verdict to Apply ESOI in AI behaviour

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Standing Instructions](SPECS.md#esoi-for-aiskill-as-standing-instructions)** | `esoi-for-ai:skill-as-standing-instructions` | The principles are part of what the AI reads before every task, so they are present whether or not a task appears to call for them, and the AI closes its work with a short account of how it applied them. | [`interface.py`](interface.py) | selected | [Judge ESOI behaviour](esoi_behaviour_judge/README.md), [Distribute guidance](../../structure/skill_distribution/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Principles on Request](SPECS.md#esoi-for-aiskill-on-request)** | `esoi-for-ai:skill-on-request` | The AI sees only a short description of the principles and reads them in full when it judges that a task concerns design, reuse or how it should behave. | [`skill_on_request.py`](../../../evaluation/components/behave_by_esoi/impls/skill_on_request.py) |  | [Judge ESOI behaviour](esoi_behaviour_judge/README.md), [Distribute guidance](../../structure/skill_distribution/README.md) |
| **[Principles Held by Reviewers](SPECS.md#esoi-for-aiperspective-review)** | `esoi-for-ai:perspective-review` | The principles are given to reviewers and not to the AI that drafts: its work is read from several named perspectives, each holding the principles with a different concern, and revised by what they find. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-apply-esoi-in-ai-behaviour):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `reference_good`, 52 of 52 cases)

## Problems

- **[AI behaviour drifts from principles](SPECS.md#prob-ai-behaviour-drifts-from-principles):** An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.

## Ideals

- **[Principled behaviour](SPECS.md#ideal-principled-behaviour):** A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
