# Specifications of apply_solution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Solutions

### apply-solution

<!-- esoi-base: name=23a505c9 approach=ba8a6099 purpose=98bda3ea description=d3a71c59 out_of_scope=9af9b1c0 measures_of_success=caba458b milestones=90ac1b90 inputs=3d523e46 outputs=6bfd9e2e usage_notes=664c6a21 operator=49a7caaf problem_ids=8e2ffc27 ideal_ids=6170bc12 metric_ids=d408b402 interface_name=d301a8d0 implementations=55791829 selected=3e2a3193 authoritative_metric_id=d408b402 milestones_sentence=1a0364c3 -->

> Chosen now: [Applied Row Read Through to Its Origin](#apply-solutionapplied-row) (it is the one selected).

**Name:** Apply a solution to an intent

**Approach:** Present the solution's application question and parameters once, when it is added to the intent, and keep the answer, the values it chooses and the solution's origin.

**Purpose:** Let an intent use a solution that already exists, in its own terms, instead of writing a new one.

**Description:** Applying keeps one definition of a solution that serves many intents, so an improvement to its implementations reaches all of them. The applying intent states only its parameter values, and its coherence describes the reused solution's role like any other. When a more reusable solution appears later, it can take over a solution's role in an intent through parameters. The answer to its application question becomes the one-liner of the solution in that intent, so an intent reads in its owner's words, and the same solution can be applied several times in it. A whole intent can be drafted this way: one line for each thing it needs, each matched to a solution that exists, to a near one it specializes, or to a new one written so that others can use it too.

**Out of scope:** Deciding whether the solution applies.

**Measures of success:** How often an applied solution serves the intent as well as a solution written for it would.

**Milestones:**
- real-intent-applies [metric=metric-apply-solution@tier-3]
  - **Sentence:** Tier 3 on one real intent of an adopting application: the intent owner rates an applied solution as serving the intent as well as one written for it.

**Inputs:** solution (the solution to apply, or a set of drafted lines with the solution of each), intent (the intent applying it), answer (the answer to its application question with the parameter values it chooses: stated by the intent's owner, implied by what they said, or suggested when nothing they said is behind it)

**Outputs:** applied_solution (the solution as one of the intent's solutions, with its parameter values and origin)

**Usage notes:** Decide first whether a solution applies, with Find an applicable solution; then apply it here. It asks no question of its own: it presents the application question of the solution being applied, once, when that solution is added to an intent. Only a required parameter that is still open is asked for, and its inputs are asked for at each use, never here. When building an intent, take what its owner says, in any order, and fill in all it answers at once: every line with its values, how it is done, who does it and how to tell that it works, each with where it comes from. The owner sees all of it together and keeps, cuts, changes or adds in one reply. Only a required parameter that is still open after that is asked for, one solution at a time. How sure they are is kept where their words show it. What several of them need is asked once, at the solution that contains the intent. What belongs to one person or case is a parameter value or an input, never part of a solution's name. What is learned later changes a value, the implementation or the solution's knowledge; nothing keeps a diary.

**Operator:** the intent's owner (human)

**Problem ids:**
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)
- [prob-applicable-solution-unfound](../find_applicable_solution/SPECS.md#prob-applicable-solution-unfound) (Applicable solution unfound)

**Ideal ids:**
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-apply-solution](#metric-for-apply-a-solution-to-an-intent)

**Interface name:** ApplySolution

**Implementations:**
- [applied-row](#apply-solutionapplied-row) (Applied Row Read Through to Its Origin)
- [copy-into-intent](#apply-solutioncopy-into-intent) (Copied Solution in the Intent)

**Selected:** [applied-row](#apply-solutionapplied-row) (Applied Row Read Through to Its Origin)

**Authoritative metric id:** [metric-apply-solution](#metric-for-apply-a-solution-to-an-intent)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Parameters, Effects, Application question, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### apply-solution:applied-row

<!-- esoi-base: name=0a9b8c9f description=b41fb2be advantages=15c7cb2e disadvantages=ffbbbf25 artifacts=552dddde solution_id=8f928627 uses_solution_ids=06474cab -->

**Name:** Applied Row Read Through to Its Origin

**Description:** The intent keeps one row for each solution it applies. The row names the solution it uses (its origin) and the version policy, and holds the parameter values the intent binds, its answer to the solution's application question and the problems and ideals of its own that the use serves. Everything the solution itself says is read from the origin each time, so an improvement to the origin reaches every intent that applies it. The structure check (rule S70) reports an origin that does not resolve, a binding that names nothing in the solution's interface, a required parameter left unbound and any text copied from the origin. `esoi apply` shows the solution's question and parameters, takes an answer or a draft, or a whole drafted set, and writes the rows after a preview. Steps, each with what it takes and gives: (1) say what is on your mind (gives the person's words as they are; operator: the intent's owner (human, required)); (2) fill in what the words answer (takes the words, what is open and the solutions there are; gives lines with their values, each stated, implied or suggested); (3) confirm, change or add (takes all of it, shown together; gives one reply; operator: the intent's owner (human, required)); (4) take the reply apart (takes the reply and what is drafted or open; gives every change it means, written together, and a contradiction with both answers); (5) carry the line out (takes its values, how and the inputs of this time; gives how it went; operator: the solution's own); (6) look at what didn't work (takes what happened; gives another value, another way or something to know next time). A step without an operator can be worked out by anyone from what it takes. `esoi answer` does steps 2, 4 and 6 in one call each. A draft has no certainty until the intent's owner has seen it. No model is called: whoever fills in says which values the words choose.

**Advantages:** Because only the intent's own values are kept, one definition serves many intents and an improvement reaches all of them. Because the origin is read each time, a copy cannot drift from it.

**Disadvantages:** An origin that cannot be read leaves the row unresolved until it can. A solution that changes its interface can leave bindings that no longer fit, which the check reports and a person then repairs.

**Artifacts:**
- [implementations/python/esoi/understanding/apply_solution/interface.py::AppliedRow](interface.py) | the arm that reads each applied row through to its origin
- [implementations/python/esoi/structure/library_adoption/applied.py::apply_solution](../../structure/library_adoption/applied.py) | the row, its origin read through a lookup and its bindings checked
- [implementations/python/esoi/structure/library_adoption/applied_repo.py](../../structure/library_adoption/applied_repo.py) | a repository's lookup and scopes
- [implementations/python/esoi/structure/library_adoption/apply_to_intent.py](../../structure/library_adoption/apply_to_intent.py) | the question and choices presented, an answer or a drafted set turned into rows
- [implementations/python/esoi/structure/library_adoption/apply_in_project.py](../../structure/library_adoption/apply_in_project.py) | the same for a project: `esoi apply` and what `esoi next` asks
- [implementations/python/esoi/structure/library_adoption/stated_values.py](../../structure/library_adoption/stated_values.py) | values the project states already, read from its metrics and its code
- [implementations/python/esoi/structure/structure_check/rules/applied_rules.py](../../structure/structure_check/rules/applied_rules.py) | rule S70

**Solution id:** [apply-solution](#apply-solution) (Apply a solution to an intent)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### apply-solution:copy-into-intent

<!-- esoi-base: name=82eb9df1 description=dedc0e22 advantages=11c2a540 disadvantages=06b79c31 solution_id=8f928627 baseline=f24b5ea5 -->

**Name:** Copied Solution in the Intent

**Description:** The intent receives a copy of the solution's fields and edits them to fit, so it holds its own definition of the solution.

**Advantages:** It needs no lookup, and the intent can change the copy freely.

**Disadvantages:** The copy and its origin drift apart, so an improvement to one never reaches the other, and the same job is specified and measured twice.

**Solution id:** [apply-solution](#apply-solution) (Apply a solution to an intent)

**Baseline:** 2026-12-18: the workaround of copying a solution into an intent, kept to measure against, not an implementation of the approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Apply a solution to an intent

<!-- esoi-base: cascading_conditionals=7f6ef259 formula=20e8c6a2 solution_ids=8f928627 measuring_solution_ids=41a3f478 run_policy_ids=a8083038 cascading_conditionals_instruction=e6a279b5 cascading_conditionals_pass=4b0e0783 cascading_conditionals_when=6d87945d parameters=aa49fa45 -->

**Metric id:** metric-apply-solution · **Measures:** [apply-solution](#apply-solution)

**Formula:** [(measure-intent-fidelity, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would let an intent use an existing solution with only its own parameter values and answer.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The structure check (rule S70) reports no problem in the applied solutions of the repository; this costs no model call.
  - **Pass:** The structure check reports no problem in applied solutions.
  - **When:** After the idea stage passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real intent applies a solution and its owner rates how well it serves the intent.
  - **Pass:** The owner rates it Sound or Full.
  - **When:** After the form stage passes.
- thirty-intents [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty applications are rated the same way.
  - **Pass:** Every case passes.
  - **When:** After the one-intent stage passes.

**Solution ids:**
- [apply-solution](#apply-solution) (Apply a solution to an intent)

**Measuring solution ids:**
- [measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity))
  - **Question:** What do others decide for you, and when have they decided it the way you would?
  - **Answer:** Owner: the owner of the intent that applies the solution. Specification: the intent's specifications with the applied solution. Decisions: how the applied solution serves the intent, rated by the owner against a solution written for it.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
