# Specifications of solution_placement

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Solutions

### solution-placement

<!-- esoi-base: name=512ddaed approach=8eec36da purpose=7177274d description=256c2015 out_of_scope=6d0dd850 measures_of_success=f1306726 milestones=e2e3f15c parameters=69ee5e83 inputs=a530d08a outputs=59b744bf usage_notes=f200eb7a application_question=e226a329 problem_ids=fc1ea85a ideal_ids=d485be77 metric_ids=3884b950 implementations=df9f05bc selected=df9f05bc authoritative_metric_id=3884b950 milestones_sentence=7553df78 -->

> Chosen now: [Implementing Intent of the Match](#solution-placementimplementing-intent-of-match) (it is the one selected).

**Name:** Place a new solution

**Approach:** Propose the implementing intent of a matching solution as the home of a new solution, naming the problems and ideals that made it match.

**Purpose:** Put each new solution in the intent that implements the solution it belongs beneath.

**Description:** A new solution often belongs beneath a solution that already exists, as part of what an implementation of that solution is built from, and written beside its siblings it would sit in the wrong intent and be found by no one who needs it. When consideration finds a solution whose problems and ideals the new one shares and that already has an implementing intent, that intent is proposed as the new solution's home, with what made it a match, and the person or AI creating the solution accepts it or keeps the solution where it was being written.

**Out of scope:** Ordering the candidates, which Solution consideration does, and moving solutions that already exist.

**Measures of success:** How often the owner of the intent would place a new solution where it is proposed, and how often a solution placed elsewhere is later moved.

**Milestones:**
- owner-would-place [metric=metric-solution-placement@tier-2]
  - **Sentence:** Tier 2 of Intent fidelity passes: on sample new solutions, the owner of the proposed intent would place each one where it is proposed.

**Parameters:** intents (the intents a new solution may be placed in; the whole tree by default)

**Inputs:**
- new_solution (its problems, ideals and purpose)
- candidates (the ranked candidates from Solution consideration)

**Outputs:**
- intent (the implementing intent proposed, or none when no match has one)
- match (the solution it belongs beneath, with the problems and ideals shared)

**Usage notes:** What it settles for each new solution: which solution it belongs beneath.

**Application question:** Where may a new solution be placed?

**Problem ids:**
- [prob-relevant-solutions-not-named](../solution_relevance/SPECS.md#prob-relevant-solutions-not-named) (Relevant solutions unknown)
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)

**Ideal ids:**
- [ideal-no-solution-skipped](../solution_relevance/SPECS.md#ideal-no-solution-skipped) (Relevant awareness)
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-solution-placement](#metric-for-place-a-new-solution)

**Implementations:**
- [implementing-intent-of-match](#solution-placementimplementing-intent-of-match) (Implementing Intent of the Match)

**Selected:** [implementing-intent-of-match](#solution-placementimplementing-intent-of-match) (Implementing Intent of the Match)

**Authoritative metric id:** [metric-solution-placement](#metric-for-place-a-new-solution)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Specializes, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### solution-placement:implementing-intent-of-match

<!-- esoi-base: name=c1aed975 description=7a681f18 advantages=2304a4fa disadvantages=bd4576fd artifacts=49429082 solution_id=f181bb55 uses_solution_ids=248f5014 -->

**Name:** Implementing Intent of the Match

**Description:** The best-ranked candidate from Solution consideration that has an implementing sub-intent, and shares both a problem and an ideal with the new solution, is proposed as its home; when the candidates share only problems, or none has a sub-intent, no intent is proposed and the new solution stays beside its siblings.

**Advantages:** A new solution lands where those who need its parent will look, and nothing is proposed when the match is weak.

**Disadvantages:** It is only as good as the ranking the repository adopted, and a match with no sub-intent proposes nothing even where one should be made.

**Artifacts:**
- in words: the person or AI writing a solution applies it with the ranked candidates

**Solution id:** [solution-placement](#solution-placement) (Place a new solution)

**Uses solution ids:**
- [solution-consideration](../solution_consideration/SPECS.md#solution-consideration) (Consider existing solutions)
- [evolve-way-of-working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Metrics

### Metric for Place a new solution

<!-- esoi-base: cascading_conditionals=c64952e5 formula=20e8c6a2 expiration=06d1d62c solution_ids=f181bb55 measuring_solution_ids=41a3f478 parent_metric_ids=954550da cascading_conditionals_instruction=f7ea7770 cascading_conditionals_pass=d319f11d cascading_conditionals_when=5c3a9172 parameters=9a6ca582 -->

**Metric id:** metric-solution-placement · **Measures:** [solution-placement](#solution-placement)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that every proposed intent exists and implements a solution the new solution shares a problem or ideal with.
  - **Pass:** Every proposal names an existing intent and the match.
  - **When:** After the idea tier passes.
- thirty-cases [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty new solutions are placed, and the owner of each proposed intent judges whether they would place it there.
  - **Pass:** At least 90 percent of placements match what the owner would do.
  - **When:** After the form tier passes.

**Expiration:** Results expire when the way candidates are ranked changes; a tier's result otherwise stands.

**Solution ids:**
- [solution-placement](#solution-placement) (Place a new solution)

**Measuring solution ids:**
- [measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-apply-the-framework)

**Parameters:**

- **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity))
  - **Question:** Which decisions do delegates make, and what does the owner count as the same decision?
  - **Answer:** Owner: the owner of the intent a new solution is proposed for. Specification: the intent's specifications. Decisions: where each new solution is placed, rated by the owner against where they would place it.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.
