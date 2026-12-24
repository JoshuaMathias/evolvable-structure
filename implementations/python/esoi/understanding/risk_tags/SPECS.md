# Specifications of risk_tags

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-known-risk-met-unaware

<!-- esoi-base: name=bd6a9491 description=2adf8ffa who_has_it=d1948b67 significance=60c99f37 context=9b0d56aa impediment=d96b56ae constraints=9b9f3cb0 workarounds=066bcc79 solution_ids=b28ddd5b ideal_ids=7e3fcb5c parent_problem_ids=ddb44d9a -->

**Name:** Known risk met unaware

**Description:** Someone works on something that carries a known risk without knowing that it does, or without knowing what has already been learned about that risk, so a known mistake is made again.

**Who has it:** Those who carry out an intent, and the people their mistakes reach.

**Significance:** A few of these mistakes can't be undone: a message sent twice, private data shown, a cost no one agreed to. The rule that would have prevented one often exists already, written after the last time.

**Context:** 2026-12-23 (measured in this repository): Of its 124 solutions, 29 had a tag, and 6 of the tags in use changed nothing for whoever worked on what carried them.

**Impediment:** The risk comes with the circumstances of the work and not with its kind, so it appears in works that are otherwise unrelated, and whoever knows of it is rarely the one doing the work.

**Constraints:** Name a risk with what shows it, so it can be judged. Bring only what follows from the risks present. Never allow anything because a risk was not named.

**Workarounds:** Reading every rule before starting, relying on a reviewer who remembers, and learning from the mistake.

**Solution ids:**
- [find-risk-tags](#find-risk-tags) (Find the risk tags)
- [apply-risk-tags](#apply-risk-tags) (Apply the risk tags)

**Ideal ids:**
- [ideal-known-risk-met-prepared](#ideal-known-risk-met-prepared) (Prepared for known risks)

**Parent problem ids:**
- [prob-structure-rules-decay](../../structure/structure_check/SPECS.md#prob-structure-rules-decay) (Structure rules decay)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-known-risk-met-prepared

<!-- esoi-base: name=da741d95 principle=4a5d421f state_description=24c5f0e5 hints_of_measurement=f3ac724a problem_ids=e1640ae1 solution_ids=b28ddd5b parent_ideal_ids=808eae03 -->

**Name:** Prepared for known risks

**Principle:** What one person learns from a mistake protects everyone who comes after, when it reaches them at the moment the same risk is present, and only then.

**State description:** I am new to this place, and today I change how it writes to the people it serves. As I open the work, two lines are beside it: this reaches real people, and a message can't be taken back. Under each is what those before me learned, in a sentence I can act on. I make the change, and the check they left tells me it holds. Next I change how a list is sorted, and nothing is beside it, because nothing there can hurt anyone. I have never read the whole book of rules, and I have never needed to.

**Hints of measurement:** The share of works exposed to a known risk whose author had its lesson before finishing approaches one, and so does the share of lessons shown that applied. Mistakes of a known kind stop recurring.

**Problem ids:**
- [prob-known-risk-met-unaware](#prob-known-risk-met-unaware) (Known risk met unaware)

**Solution ids:**
- [find-risk-tags](#find-risk-tags) (Find the risk tags)
- [apply-risk-tags](#apply-risk-tags) (Apply the risk tags)

**Parent ideal ids:**
- [ideal-structural-integrity](../../structure/structure_check/SPECS.md#ideal-structural-integrity) (Structural integrity)

## Solutions

### find-risk-tags

<!-- esoi-base: name=cb343180 approach=edfa01e5 purpose=f03e1e18 description=686e6858 out_of_scope=c33082aa measures_of_success=96397b30 milestones=5799e61c limitations=3e3e4dda parameters=893bc58c inputs=665b1e84 outputs=cf792345 effects=f4599032 usage_notes=c55610af application_question=607cbbfd problem_ids=1a31409c ideal_ids=2a55af41 metric_ids=3b5702dc interface_name=4633fa5d implementations=ce37df8d selected=ec145cd7 authoritative_metric_id=3b5702dc milestones_sentence=979f9b2f -->

> Chosen now: [Stated Tags and Conditions](#find-risk-tagsstated_and_conditions) (it is the one selected and the metric determines it best, 11 of 11 cases).

**Name:** Find the risk tags

**Approach:** Read the tags stated on the solution, on what it specializes and on the approaches its implementation applies, and add each tag whose condition a file or a word in it meets, naming what shows it.

**Purpose:** Name every known risk that a solution or a change is exposed to, without its author having to think of it.

**Description:** Some risks come with the circumstances of a job and not with its kind: it writes to people, it can't be undone, it handles private data. Such a circumstance appears in solutions that are otherwise unrelated, so nothing they specialize can say it. A tag names it once, with the risk it mitigates. The tags of a solution are found from what its specification says, from the general solutions it specializes, and from its files, each with what shows it, so nobody has to remember which tags exist.

**Out of scope:** What a tag brings about, which Apply the risk tags does. Saying what kind of solution it is, which specializing does. Finding similar or connected solutions, which search and the links between specifications do.

**Measures of success:** The share of the risks a solution is exposed to that are named, and the share of named risks it is exposed to.

**Milestones:**
- cases-pass [metric=metric-risk-tags-found@tier-2]
  - **Sentence:** Every example is given exactly the tags it is exposed to.

**Limitations:** A condition written as words finds the risk only where those words are used. A model finds more, at a cost for each question and with some mistakes; another library can add it as an implementation.

**Parameters:** table (the tag table of the project, which decides the tags that exist and when each applies)

**Inputs:**
- specifications (the solution's specification, then those of what it specializes, the nearest first)
- files (each path with the text being written)
- table (the tags of the project, each with the risk it mitigates, when it applies and what it calls for)

**Outputs:** found (each tag that applies, with what shows it)

**Effects:** None: it reads what it is given and changes nothing.

**Usage notes:** Write a tag on a solution only for what is true of the job and not of its kind. Give a tag a condition in the tag table when a path or a word in the code shows it, so nobody has to write it. Ask of the job each time: which of its circumstances bring a risk that its kind does not already say?

**Application question:** Where is the table of the risk tags your project uses?

**Problem ids:**
- [prob-known-risk-met-unaware](#prob-known-risk-met-unaware) (Known risk met unaware)
- [prob-structure-rules-decay](../../structure/structure_check/SPECS.md#prob-structure-rules-decay) (Structure rules decay)

**Ideal ids:**
- [ideal-known-risk-met-prepared](#ideal-known-risk-met-prepared) (Prepared for known risks)
- [ideal-structural-integrity](../../structure/structure_check/SPECS.md#ideal-structural-integrity) (Structural integrity)

**Metric ids:**
- [metric-risk-tags-found](#metric-for-find-the-risk-tags)

**Interface name:** find_tags

**Implementations:**
- [stated_only](#find-risk-tagsstated_only) (Stated Tags)
- [stated_and_conditions](#find-risk-tagsstated_and_conditions) (Stated Tags and Conditions)

**Selected:** [stated_and_conditions](#find-risk-tagsstated_and_conditions) (Stated Tags and Conditions)

**Authoritative metric id:** [metric-risk-tags-found](#metric-for-find-the-risk-tags)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

### apply-risk-tags

<!-- esoi-base: name=815efde9 approach=7f68480b purpose=93f6f24a description=7de02fc3 out_of_scope=64288828 measures_of_success=7a4187e9 milestones=7cd511ae limitations=4fe9f223 parameters=2e5d76a6 inputs=9148a9d7 outputs=7f279a23 effects=894ba678 usage_notes=7638cfe0 application_question=3c46cc87 problem_ids=1a31409c ideal_ids=2a55af41 metric_ids=11491834 interface_name=005ce9cf implementations=7883a2e3 selected=7883a2e3 authoritative_metric_id=11491834 milestones_sentence=76a2bbeb -->

> Chosen now: [Tag Table](#apply-risk-tagsfrom_the_tag_table) (it is the one selected and the metric determines it best, 6 of 6 cases).

**Name:** Apply the risk tags

**Approach:** Collect the rules, settings and measures that the tags of a solution call for, each with the tag and what showed it.

**Purpose:** Bring what is known about a risk to whoever works on a solution exposed to it, at the moment it matters.

**Description:** A tag helps only through what follows from it. Each tag calls for rules that have to hold, for settings such as never reusing an old answer, or for the solutions that judge the work, and whoever does the work receives them with the reason. A rule that holds in many places, such as one of a design or a principle, is written once and reaches every solution that has its tag.

**Out of scope:** Deciding which tags apply, which Find the risk tags does. Judging whether a rule was held, which the measuring solutions do.

**Measures of success:** The share of works exposed to a risk whose author received its rule before finishing, and the share of rules received that applied.

**Milestones:**
- cases-pass [metric=metric-risk-tags-applied@tier-2]
  - **Sentence:** Every example receives exactly what its tags call for, each with its reason.

**Limitations:** A tag can only add a rule, a measure or caution. It never allows what is otherwise not allowed, so a tag found wrongly costs attention and nothing else.

**Parameters:** table (the tag table of the project, which decides what each tag calls for)

**Inputs:**
- found (the tags that apply, with what shows each)
- table (what each tag calls for)
- standards (the rules of the project, each with its tags)

**Outputs:** called (the rules with why each applies, the settings, and the solutions that judge the work)

**Effects:** None: it returns what the tags call for, and the caller shows it or sets it.

**Usage notes:** Give each tag at least one thing that follows from it: a standard that lists it, a setting, or a measuring solution. `esoi check` names the tags that change nothing. Ask of the work each time: what has to be done differently because of this risk?

**Application question:** Where is the table that says what each risk tag calls for in your project?

**Problem ids:**
- [prob-known-risk-met-unaware](#prob-known-risk-met-unaware) (Known risk met unaware)
- [prob-structure-rules-decay](../../structure/structure_check/SPECS.md#prob-structure-rules-decay) (Structure rules decay)

**Ideal ids:**
- [ideal-known-risk-met-prepared](#ideal-known-risk-met-prepared) (Prepared for known risks)
- [ideal-structural-integrity](../../structure/structure_check/SPECS.md#ideal-structural-integrity) (Structural integrity)

**Metric ids:**
- [metric-risk-tags-applied](#metric-for-apply-the-risk-tags)

**Interface name:** apply_tags

**Implementations:**
- [from_the_tag_table](#apply-risk-tagsfrom_the_tag_table) (Tag Table)

**Selected:** [from_the_tag_table](#apply-risk-tagsfrom_the_tag_table) (Tag Table)

**Authoritative metric id:** [metric-risk-tags-applied](#metric-for-apply-the-risk-tags)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### find-risk-tags:stated_and_conditions

<!-- esoi-base: name=e1945a5f description=94115c30 advantages=6ee45f2b disadvantages=9775018c artifacts=45854409 solution_id=f47818f2 uses_solution_ids=06474cab -->

**Name:** Stated Tags and Conditions

**Description:** The tags written on the specification, those of the general solutions it specializes, and each tag whose condition is met: a pattern the path of a file matches, or a word in the text being written. The conditions are written once, in the tag's row.

**Advantages:** A risk is found in work whose author never heard of the tag, at no cost, and what showed it is named.

**Disadvantages:** Words can be used without the risk, and the risk can be there in other words. Each project writes its own conditions.

**Artifacts:**
- [implementations/python/esoi/understanding/risk_tags/interface.py::stated_and_conditions](interface.py)
- [implementations/python/esoi/understanding/risk_tags/find_tags.py](find_tags.py)

**Solution id:** [find-risk-tags](#find-risk-tags) (Find the risk tags)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### apply-risk-tags:from_the_tag_table

<!-- esoi-base: name=8c14d88c description=6d1b94b7 advantages=de30cf51 disadvantages=e13b506d artifacts=38124a99 solution_id=d193ce2f uses_solution_ids=06474cab -->

**Name:** Tag Table

**Description:** The rules are the standards that have the tag. The settings and the solutions that judge the work are in the tag's row.

**Advantages:** What a tag brings is read and changed in one place, and reaches all that have the tag at once.

**Disadvantages:** A tag with no rule, setting or measure brings nothing until someone writes one; the check names these.

**Artifacts:**
- [implementations/python/esoi/understanding/risk_tags/interface.py::from_the_tag_table](interface.py)
- [implementations/python/esoi/understanding/risk_tags/apply_tags.py](apply_tags.py)
- [implementations/python/esoi/understanding/risk_tags/report.py](report.py)

**Solution id:** [apply-risk-tags](#apply-risk-tags) (Apply the risk tags)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### find-risk-tags:stated_only

<!-- esoi-base: name=a05ea73e description=e5623f50 advantages=1d2afc7d disadvantages=ee892ac3 artifacts=8e56f9b1 solution_id=f47818f2 baseline=8a798890 -->

**Name:** Stated Tags

**Description:** The tags written on the solution's own specification.

**Advantages:** Nothing is found that the author did not mean.

**Disadvantages:** A risk its author did not think of is missed, which is the usual way a risk is met.

**Artifacts:**
- [implementations/python/esoi/understanding/risk_tags/interface.py::stated_only](interface.py)

**Solution id:** [find-risk-tags](#find-risk-tags) (Find the risk tags)

**Baseline:** yes

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Find the risk tags

<!-- esoi-base: purpose=c85e9d06 cascading_conditionals=25aabab3 formula=0099c5fa expiration=404af6dc solution_ids=f47818f2 measuring_solution_ids=554efb0d command=a64ded4c run_policy_ids=a8083038 cascading_conditionals_instruction=52050372 cascading_conditionals_pass=b3f9dc5d cascading_conditionals_when=703ceb69 parameters=66caea47 -->

**Metric id:** metric-risk-tags-found · **Measures:** [find-risk-tags](#find-risk-tags)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of examples that are given every tag they are exposed to and no other.

**Cascading conditionals:**
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Each example is given to the implementation and its answer is compared with what was expected.
  - **Pass:** All pass.
  - **When:** When the implementation changes.
- one-project [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** The past changes of one project are read, and for each it is judged whether the change was exposed to a risk that has a tag.
  - **Pass:** The value is above the baseline's.
  - **When:** After the cases pass, once the project has written at least three tags with a rule.

**Expiration:** Results expire when the implementation or the cases change; a tier's result otherwise stands.

**Solution ids:**
- [find-risk-tags](#find-risk-tags) (Find the risk tags)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Command:** esoi run find_risk_tags --impl stated_and_conditions

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: solutions and files, each with the tags it is exposed to; some state a tag, some inherit it, some show it in a file and some only look as if they do. Pass rule: a case passes when exactly the expected tags are found, each with what shows it. Ensures: Ensures that a known risk is named for an author who does not know the tag. Limits: The examples are written by hand, so they show that the implementation does what it says and not how often a real risk is found.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent metric ids.

### Metric for Apply the risk tags

<!-- esoi-base: purpose=e2a3a06c cascading_conditionals=25aabab3 formula=0099c5fa expiration=404af6dc solution_ids=d193ce2f measuring_solution_ids=554efb0d command=8d1d601e run_policy_ids=a8083038 cascading_conditionals_instruction=52050372 cascading_conditionals_pass=b3f9dc5d cascading_conditionals_when=703ceb69 parameters=7de3be11 -->

**Metric id:** metric-risk-tags-applied · **Measures:** [apply-risk-tags](#apply-risk-tags)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of examples that receive exactly the rules, settings and measures their tags call for, each with its reason.

**Cascading conditionals:**
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Each example is given to the implementation and its answer is compared with what was expected.
  - **Pass:** All pass.
  - **When:** When the implementation changes.
- one-project [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** The past changes of one project are read, and for each it is judged whether the change was exposed to a risk that has a tag.
  - **Pass:** The value is above the baseline's.
  - **When:** After the cases pass, once the project has written at least three tags with a rule.

**Expiration:** Results expire when the implementation or the cases change; a tier's result otherwise stands.

**Solution ids:**
- [apply-risk-tags](#apply-risk-tags) (Apply the risk tags)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Command:** esoi run apply_risk_tags --impl from_the_tag_table

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: sets of found tags, a tag table and standards, each with what has to follow. Pass rule: a case passes when nothing is missing and nothing is added. Ensures: Ensures that what is known about a risk reaches the work exposed to it. Limits: Whether the author then follows the rule is outside it.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent metric ids.
