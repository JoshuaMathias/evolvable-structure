# Specifications of find_applicable_solution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-applicable-solution-unfound

<!-- esoi-base: name=4cce4578 description=c1bd1a6a who_has_it=c40dc3e0 significance=50f3eb41 impediment=ce26245f constraints=35b215c2 workarounds=857729d2 solution_ids=e56a5b71 ideal_ids=6170bc12 -->

**Name:** Applicable solution unfound

**Description:** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.

**Who has it:** Intent owners, implementers and the AI that writes for them.

**Significance:** A duplicate is written and kept beside the solution it repeats, so every improvement to either misses the other.

**Impediment:** A job is described by the purpose of what is wanted, in words that rarely match the words of the solution that serves it, and an implementer often does not yet know which strategy they want.

**Constraints:** It has to work from the purpose alone, because approach, problems and ideals are often not yet known.

**Workarounds:** Searching specifications by words; asking someone who knows the solutions.

**Solution ids:**
- [find-applicable-solution](#find-applicable-solution) (Find an applicable solution)
- [apply-solution](../apply_solution/SPECS.md#apply-solution) (Apply a solution to an intent)

**Ideal ids:**
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Solutions

### find-applicable-solution

<!-- esoi-base: name=338d6c75 approach=0081bf82 purpose=5700155f description=4615526d out_of_scope=4472b16d measures_of_success=b3b653ea milestones=272712cd limitations=d4f74ce4 parameters=429d2192 inputs=bd091819 outputs=d7dc0408 usage_notes=3cfefce8 application_question=f8f27a35 problem_ids=807576e2 ideal_ids=6170bc12 metric_ids=849d0454 interface_name=c80ecae5 authoritative_metric_id=849d0454 milestones_sentence=5e09fd84 -->

> No implementation is selected yet.

**Name:** Find an applicable solution

**Approach:** Search from the purpose of the job, narrowed by its approach, problems and ideals when given, and return the solutions most likely to apply, each with how to adapt it.

**Purpose:** Let anyone about to create a solution, or to implement a job, find the existing solution that could do it instead.

**Description:** A metric is a solution, so the same search by purpose finds measuring solutions, foundational measures first. Purpose is the primary input, because an implementer often doesn't know yet which strategy they want and the solution they find can supply it. Approach, problems and ideals are optional. Consideration of existing solutions before a new one is written uses this solution. ESOI specifies only the interface and the measure; how candidates are gathered and ordered is each implementation's design choice, so the hub's finder competes here with any other. Tags and similar words may gather candidates, but a candidate's connected problems and ideals are what an implementation orders them by.

**Out of scope:** Creating the new solution when nothing applies.

**Measures of success:** How often the solutions that Measure solution applicability judges applicable come first among the candidates returned.

**Milestones:**
- thirty-jobs-found
  - **Sentence:** Tier 4 on 30 jobs: purposes of solutions across ESOI and two projects that apply it, each searched as if it were new against the solutions that existed before it, plus jobs taken from functions in their code.

**Limitations:** It sees whether a returned candidate applies, not whether an applicable solution was missed from the candidates, so it rewards a finder that returns safe candidates over one that finds the rare fit.

**Parameters:** scope (which libraries and intents to search; the project and every library it adopts, by default), count (how many candidates to return; 5 by default)

**Inputs:** purpose, approach, problems, ideals (all but purpose optional)

**Outputs:** candidates (each with its likelihood of applying and the adapting parameter, if any)

**Usage notes:** Use before writing any new solution, before implementing a job that an existing solution may already do, and for each purpose that a solution's measures of success state, to find a metric solution.

**Application question:** Where should a solution be looked for, and how many candidates do you want to see?

**Problem ids:**
- [prob-applicable-solution-unfound](#prob-applicable-solution-unfound) (Applicable solution unfound)
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)

**Ideal ids:**
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-find-applicable-solution](#metric-for-find-an-applicable-solution)

**Interface name:** find_applicable_solution

**Authoritative metric id:** [metric-find-applicable-solution](#metric-for-find-an-applicable-solution)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Specializes, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Metrics

### Metric for Find an applicable solution

<!-- esoi-base: cascading_conditionals=8775088b formula=8d8f67bd solution_ids=af866d92 measuring_solution_ids=eb739b62 parameters=d6d87480 run_policy_ids=a8083038 cascading_conditionals_instruction=22e18f17 cascading_conditionals_pass=1e439642 cascading_conditionals_when=cccd0a7e -->

**Metric id:** metric-find-applicable-solution · **Measures:** [find-applicable-solution](#find-applicable-solution)

**Formula:** [(measure-solution-applicability, 1)]

> **Measured by:**
>
> - **Measure solution applicability** ([measure-solution-applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability)): Tell those about to create something whether an existing solution could already do the job.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would return the existing solutions that could do a job, each with how to adapt it.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- thirty-jobs [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Each of 30 jobs is searched as if new, against only the solutions that existed before it; the candidates returned are judged by Measure solution applicability and the score is the rank-weighted share judged applicable.
  - **Pass:** The score is above that of the best implementation in use.
  - **When:** After the idea tier passes, with a small model judging and a budget set before the run.

**Solution ids:**
- [find-applicable-solution](#find-applicable-solution) (Find an applicable solution)

**Measuring solution ids:**
- [measure-solution-applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability) (Measure solution applicability)

**Parameters:**

- **Measure solution applicability** ([measure-solution-applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability))
  - **Question:** How many independent judges should say whether a solution could do the job?
  - **Answer:** Judges: two independent judges on each job's candidate pool, to check the judgement itself. Inputs: the job's purpose, and for each candidate returned its purpose with the problems and ideals connected to it. Weighted by rank: each rank's weight is that of a standard discounted gain, 1 over log2 of the rank plus one.

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
