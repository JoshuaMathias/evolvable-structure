# Specifications of provide_evolvable_approaches

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Solutions

### provide-evolvable-approaches

<!-- esoi-base: name=beccee36 approach=15c8889a purpose=5822cb46 description=92fe36f4 out_of_scope=b2edeb36 measures_of_success=3e5dbdbb milestones=e879878b parameters=5d4857c7 inputs=e25c0348 outputs=01e57fa1 usage_notes=5b77d108 application_question=7d79cc51 problem_ids=ccecca51 ideal_ids=eef9597a metric_ids=fd2e0c76 implementations=9dcd4c7b selected=ade27077 authoritative_metric_id=fd2e0c76 milestones_sentence=ff6f3e4e -->

> Chosen now: [Approach Functions with a Report](#provide-evolvable-approachesapproach-functions-with-report) (it is the one selected).

**Name:** Provide evolvable approaches

**Approach:** Hold each approach to staying changeable once, as a solution that implementations apply, and show which solutions have an implementation that applies one and which do not.

**Purpose:** Give every solution an approach that lets its implementations change without effort or risk for those who depend on it.

**Description:** A solution promises that its implementations can change without effort or risk for whoever depends on it, and what keeps that promise differs with what the solution is made of: a function can be swapped behind its interface, while stored data, a design or a document has no interface unless one is given to it. Each approach is held once, in one hierarchy beneath this solution, and an implementation names the ones it applies among its dependencies. A solution that finds no approach that fits shows that one is missing.

**Out of scope:** Requiring a solution to name an approach, and measuring how much of its benefit a structure keeps through a change, which Measure evolvability does.

**Measures of success:** The share of solutions that name the approach that keeps them changeable.

**Milestones:**
- every-solution-here-names-one [metric=metric-provide-evolvable-approaches@tier-2]
  - **Sentence:** Tier 2 passes: every solution of this repository names an approach whose chain reaches Evolve without breaking dependents, so other projects have an example to follow.

**Parameters:** solution (the solution whose implementations must stay free to change)

**Inputs:** material (what the solution is made of, such as code, stored data, a design, words or a way of working)

**Outputs:** evolvable_approach (the id of the approach the solution's implementation applies, or none when one is missing)

**Usage notes:** Ask of the solution: what is it made of, and what would break for those who depend on it if its implementation changed tomorrow?

**Application question:** What must stay free to change?

**Problem ids:**
- [prob-change-reach-unknown](../SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)
- [prob-change-breaks-dependents](evolvability/SPECS.md#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](evolvability/SPECS.md#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-provide-evolvable-approaches](#metric-for-provide-evolvable-approaches)

**Implementations:**
- [evolvability](evolvability/SPECS.md#evolvability) (Evolvable Approaches)
- [approach-tags](#provide-evolvable-approachesapproach-tags) (Approach Tags)
- [inherited-interface](#provide-evolvable-approachesinherited-interface) (Inherited Interface)
- [approach-functions](#provide-evolvable-approachesapproach-functions) (Approach Functions)
- [approach-functions-with-report](#provide-evolvable-approachesapproach-functions-with-report) (Approach Functions with a Report)

**Selected:** [approach-functions-with-report](#provide-evolvable-approachesapproach-functions-with-report) (Approach Functions with a Report)

**Authoritative metric id:** [metric-provide-evolvable-approaches](#metric-for-provide-evolvable-approaches)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Specializes, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### provide-evolvable-approaches:approach-tags

<!-- esoi-base: name=359d2a7e description=5fe37171 advantages=02fe0ecb disadvantages=c4400ce6 solution_id=066b6e42 -->

**Name:** Approach Tags

**Description:** Each kind of material has a tag that names the risk it carries when it changes, and a solution lists the tags that apply to it. Whoever changes the solution is shown the guidance for its tags at that moment.

**Advantages:** A solution made of several materials takes several tags. Tags are familiar, and the guidance arrives when a change is about to be made.

**Disadvantages:** A tag classifies and doesn't build: what keeps the solution changeable is still carried out by hand each time. What an approach asks isn't part of the solution's own specification.

**Solution id:** [provide-evolvable-approaches](#provide-evolvable-approaches) (Provide evolvable approaches)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### provide-evolvable-approaches:inherited-interface

<!-- esoi-base: name=4dbc762a description=278b9ef3 advantages=0a4fe9f0 disadvantages=9825ac81 solution_id=066b6e42 -->

**Name:** Inherited Interface

**Description:** An approach is an abstract class that declares the parts every solution of its kind must have, with working behavior where that is common to all. A solution extends the class, inherits its interface and behavior, and supplies what is missing.

**Advantages:** The approach takes effect because it is in the code that runs, and a part left out is refused. Improving the class improves every solution that extends it.

**Disadvantages:** A change to the class reaches every solution that extends it, wanted or not. Combining two approaches means extending two classes whose parts may conflict. It says nothing for a solution that isn't code.

**Solution id:** [provide-evolvable-approaches](#provide-evolvable-approaches) (Provide evolvable approaches)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### provide-evolvable-approaches:approach-functions

<!-- esoi-base: name=a2a6a42d description=48aa5cc5 advantages=d676edca disadvantages=8bf48e9a solution_id=066b6e42 -->

**Name:** Approach Functions

**Description:** An approach is itself a solution with an interface. Its parameters are the decisions it asks for, such as which questions readers ask of the data and which stored shapes exist, and what it returns is the changeable solution, ready to use. An implementation applies an approach by filling in its parameters, so the link is read from the code that makes it, and one approach's result can be handed to another. For a solution that isn't code, the same parameters are the questions put to whoever builds it, and the approach's checks are what their answers are held to.

**Advantages:** Taking up an approach and carrying it out are the same act wherever the solution is code. Approaches combine without extending one another, and improving one improves every solution made with it.

**Disadvantages:** Each approach has to be built before it helps, and one with poorly chosen parameters is worked around. For what is not code, following the approach still rests on the person or AI who answers.

**Solution id:** [provide-evolvable-approaches](#provide-evolvable-approaches) (Provide evolvable approaches)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### provide-evolvable-approaches:approach-functions-with-report

<!-- esoi-base: name=1a3a1f55 description=98aca46e advantages=3819594c disadvantages=58c93e25 artifacts=369a9419 solution_id=066b6e42 uses_solution_ids=5048992d -->

**Name:** Approach Functions with a Report

**Description:** An approach is a solution with an interface, and all approaches specialize a common one that asks what stays stable, what may change, how dependents are bound to the stable part, how a change reaches them and what shows that they still work. An approach's parameters are its own form of those questions. Where the solution is code, the approach is a function: filling in its parameters returns the changeable solution, ready to use, and the link between the two is read from that code. Where it isn't code, or the approach isn't built yet, the implementation names the approach among its dependencies, and the approach's questions are put to whoever builds it and its checks are applied to their answers. An implementation made of several materials applies several approaches. One report lists every solution with its approaches, whether each is carried out in code or only named, and the solutions that have none.

**Advantages:** Taking up an approach and carrying it out are the same act wherever the solution is code, and the report shows where it is so far only a name. It covers every kind of solution, and an approach can be used before it is built.

**Disadvantages:** A named approach can stay a name for long, which the report shows and nothing prevents. Each approach has to be built well, since one with poorly chosen parameters is worked around.

**Artifacts:**
- [implementations/python/esoi/structure/provide_evolvable_approaches/evolvability/interface.py](evolvability/interface.py)
- [implementations/python/esoi/structure/library_adoption/evolvability.py](../library_adoption/evolvability.py)
- $ esoi evolvability | lists each solution with its approach and whether its code carries it out

**Solution id:** [provide-evolvable-approaches](#provide-evolvable-approaches) (Provide evolvable approaches)

**Uses solution ids:**
- [evolve-way-of-working](evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Provide evolvable approaches

<!-- esoi-base: cascading_conditionals=50523a15 formula=83c74dba expiration=5dd87620 solution_ids=066b6e42 measuring_solution_ids=f9af250c cascading_conditionals_instruction=f0748945 cascading_conditionals_pass=419b9c49 cascading_conditionals_when=1ef6397c parameters=fd7112f2 -->

**Metric id:** metric-provide-evolvable-approaches · **Measures:** [provide-evolvable-approaches](#provide-evolvable-approaches)

**Formula:** [(scripted-check, 1)]

> **Measured by:**
>
> - **Check promises with scripts** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check)): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- named [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** `esoi evolvability` follows every solution to the approach its implementation applies.
  - **Pass:** Every chain reaches Evolve without breaking dependents.
  - **When:** After the idea tier passes.

**Expiration:** Results expire when a solution or an approach is added, removed or renamed.

**Solution ids:**
- [provide-evolvable-approaches](#provide-evolvable-approaches) (Provide evolvable approaches)

**Measuring solution ids:**
- [scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)

**Parameters:**

- **Check promises with scripts** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check))
  - **Question:** Which written promises must be checked by script?
  - **Answer:** Promises: every solution names an approach that exists; every approach reaches Evolve without breaking dependents. Scripts: `esoi evolvability`. A solution that names none lowers the share and fails no check.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Parent metric ids, Run policy ids.
