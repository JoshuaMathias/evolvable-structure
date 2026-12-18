# Specifications of write_the_problems

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-problems-missing-or-untrue

<!-- esoi-base: name=082da2c9 description=9cced207 who_has_it=ed854056 significance=964fd67c impediment=7776bee4 constraints=e566c8c2 workarounds=bef90000 solution_ids=f6242501 ideal_ids=afc462cc -->

**Name:** Problems missing or untrue

**Description:** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.

**Who has it:** Owners and the AIs and people who carry out their intents.

**Significance:** A solution built for a problem that is not true is measured by whether it addresses something that is not true, and the real problem goes unopposed.

**Impediment:** A problem is easier to write as the absence of the solution already in mind, and what already exists is easy to overlook.

**Constraints:** Every sentence is true; the existing structure and knowledge are searched everywhere the product's data lives, not only the repository at hand.

**Workarounds:** A list of tasks, or a complaint written in sweeping terms.

**Solution ids:**
- [write-problems](#write-problems) (Write the problems)

**Ideal ids:**
- [ideal-true-problems](#ideal-true-problems) (True problems)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-true-problems

<!-- esoi-base: name=ad6c3ee4 principle=da28b593 state_description=30a06125 hints_of_measurement=3d51de83 problem_ids=7528e4db solution_ids=f6242501 -->

**Name:** True problems

**Principle:** Each problem says what is true today, so that what is built answers something real.

**State description:** I read the list of problems to someone who works in the field. They nod at each and name nothing that is false or already solved. Beside each problem I can see who has it, how often and at what cost, what makes it hard, and what is already known about it.

**Hints of measurement:** The share of problems a person who knows the field accepts; the number of problems later dropped as false.

**Problem ids:**
- [prob-problems-missing-or-untrue](#prob-problems-missing-or-untrue) (Problems missing or untrue)

**Solution ids:**
- [write-problems](#write-problems) (Write the problems)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### write-problems

<!-- esoi-base: name=894b01fa approach=cee6700e purpose=6f76f636 description=b431c702 out_of_scope=ce292c63 measures_of_success=84267d2a milestones=e457100d limitations=b4b96d95 knowledge=1342ccc1 parameters=7c65a5ef inputs=892fd7a1 outputs=7cbd5300 effects=51110037 usage_notes=2dda7017 application_question=2fe38da5 problem_ids=7528e4db ideal_ids=afc462cc metric_ids=a3c2cfa4 implementations=45f7648e selected=89f7aa3f parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=a3c2cfa4 milestones_sentence=3cdf24e5 -->

> Chosen now: [Gather What Exists, Then Draft and Review](#write-problemsdraft-from-what-exists) (it is the one selected).

**Name:** Write the problems

**Approach:** Write each problem as a plain statement of what is missing, for whom and at what cost, with its difficulties, constraints, workarounds and the knowledge and existing structure already found for it.

**Purpose:** Say what is true today that is not as good as it could be, with what makes it hard and what is already known.

**Description:** A problem written from the solution already in mind is a strawman, and a solution built for it is measured against nothing real. Writing each problem as what is missing, for whom, how often and at what cost, with what makes it hard and what already exists, and reviewing the list after that knowledge is found, means every later specification answers something true. Doing it as an AI step, asking a person only about what cannot be learned from what exists, keeps the owner's attention for the decisions that are theirs.

**Out of scope:** Choosing or describing how a problem will be solved.

**Measures of success:** Whether each problem meets its definition with every sentence true, and the share of problems that a person who knows the field accepts as true and not as a strawman. The weighted measure of written problems: how well each meets its definition (0.6) and the share a reader who knows the field accepts as true and not a strawman (0.4), because a problem can be well formed and false.

**Milestones:**
- problems-true-one [metric=metric-write-problems@tier-3]
  - **Sentence:** One intent's problems are accepted as true by someone who knows the field.
- problems-true-thirty [metric=metric-write-problems@tier-4]
  - **Sentence:** Thirty intents' problems are accepted as true.

**Limitations:** An AI can write a problem that reads as true to those who do not know the field, and only a reader who does can say it is not.

**Knowledge:**
- Problems are written by the AI, which gathers what is known and what exists, and a person is asked only about open questions. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI (Write the problems is an AI step, with difficulties, constraints, workarounds and what is already known).)* <!-- k-write-problems-1 -->
- A Concept AI design that searched only its own repository invented workspaces, projects and datasets that another repository's endpoints already had, so the search covers every repository the product's data lives in. *(lesson; Joshua Mathias, 2026-12-12.)* <!-- k-write-problems-2 -->
- A problem describes today, so every sentence must be true: no sweeping never, nobody or always that a person who knows the field would call false, and no strawman written to make a solution look needed. Say what is missing, for whom, how often and at what cost, in plain words. *(assumption; The author's steps (steps.md), step 5.)* <!-- k-write-problems-3 -->
- What may make this hard (missing knowledge, approvals needed, dependencies, risks) becomes a problem, a piece of knowledge to find, or an open question for a person. A constraint shared by many intents (a spending budget, a privacy rule) is specified once, in the intent it belongs to, and applied where it matters; it never becomes a milestone of each solution it limits. *(assumption; The author's steps (steps.md), step 10.)* <!-- k-write-problems-4 -->
- Look for existing structure to reuse before building any: earlier work of your own, open-source tools, science, data, advice. Link each source to the specifications it affects, and review the problems again in light of what was found: merge, split, reword or drop them. *(assumption; The author's steps (steps.md), steps 6 and 7.)* <!-- k-write-problems-5 -->

**Parameters:** work_size (the size of the work, which sets how many problems and how much detail each has)

**Inputs:** intent (the name, vision, who it serves and timeframe from Define the intent), known (earlier work, open-source tools, science, data and advice found, from every repository the product's data lives in), difficulties (what may make the work hard: missing knowledge, approvals needed, dependencies and risks)

**Outputs:** problems (each with an id, what it is, who has it, its significance, its impediment, its constraints and its workarounds), knowledge (each source linked to the specifications it affects), open_questions (each difficulty that became a question for a person), shared_constraints (constraints held by many intents, each given to the intent it belongs to)

**Effects:** Asks a person only for the open questions it could not answer from what exists.

**Usage notes:** Gather what exists before writing, and review the problems again after.

**Application question:** What is not as good as it could be today, for whom, and what makes it hard to fix?

**Problem ids:**
- [prob-problems-missing-or-untrue](#prob-problems-missing-or-untrue) (Problems missing or untrue)

**Ideal ids:**
- [ideal-true-problems](#ideal-true-problems) (True problems)

**Metric ids:**
- [metric-write-problems](#metric-for-write-the-problems)

**Implementations:**
- [draft-from-what-exists](#write-problemsdraft-from-what-exists) (Gather What Exists, Then Draft and Review)
- [draft-only](#write-problemsdraft-only) (Write Problems From the Owner's Words Alone)

**Selected:** [draft-from-what-exists](#write-problemsdraft-from-what-exists) (Gather What Exists, Then Draft and Review)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-write-problems](#metric-for-write-the-problems)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Interface name, Governs metric ids.

## Implementations

### write-problems:draft-from-what-exists

<!-- esoi-base: name=c4053ea1 description=c0acb318 advantages=f26e4de7 disadvantages=53d4fb0b artifacts=c1c5464c solution_id=f6242501 -->

**Name:** Gather What Exists, Then Draft and Review

**Description:** The AI gathers knowledge and existing structure first, drafts each problem from it with its difficulties and workarounds, and reviews the list again, dropping or rewording what the gathering contradicted.

**Advantages:** Because gathering comes first, problems reflect what is known and what already exists. Because the review follows, a problem the gathering undermined is changed before a solution is built for it.

**Disadvantages:** It costs a search of every repository the product's data lives in, and what the search misses is missing from the problems.

**Artifacts:**
- Applied by hand or by an AI from the section of the skill's steps named Write the problems

**Solution id:** [write-problems](#write-problems) (Write the problems)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### write-problems:draft-only

<!-- esoi-base: name=1b41df84 description=cc17256a advantages=790bb3b9 disadvantages=8b7daba7 solution_id=f6242501 baseline=c3fbb272 -->

**Name:** Write Problems From the Owner's Words Alone

**Description:** The AI writes problems from the owner's words and does not search for knowledge or existing structure.

**Advantages:** It is fast and needs no search.

**Disadvantages:** Existing structure is rebuilt and problems stay unchecked against what is known.

**Solution id:** [write-problems](#write-problems) (Write the problems)

**Baseline:** 2026-12-18: the baseline of writing without gathering, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Write the problems

<!-- esoi-base: cascading_conditionals=7f6ef259 formula=c40c20a1 solution_ids=f6242501 measuring_solution_ids=7a0f7973 run_policy_ids=a8083038 cascading_conditionals_instruction=739a02aa cascading_conditionals_pass=fc8ffed5 cascading_conditionals_when=6d87945d -->

**Metric id:** metric-write-problems · **Measures:** [write-problems](#write-problems)

**Formula:** [(measure-field-rating, 0.6), (measure-success-share, 0.4)]

> **Measured by:**
>
> - **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating)): Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would produce problems that meet their definition and are true.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** The problems of one intent are written and read by someone who knows its field.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-intents [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** The problems of thirty intents are written and read the same way.
  - **Pass:** Every case passes.
  - **When:** After the one-intent stage passes.

**Solution ids:**
- [write-problems](#write-problems) (Write the problems)

**Measuring solution ids:**
- [measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating) (Rate a field against its definition)
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
