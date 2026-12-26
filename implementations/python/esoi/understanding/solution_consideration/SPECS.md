# Specifications of solution_consideration

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-solution-skipped-in-a-broad-pass

<!-- esoi-base: name=906cefcd description=b5c8d4bd who_has_it=65af6158 significance=c798c9b7 impediment=4e14a789 constraints=64fd501a workarounds=396de0ec solution_ids=f0784809 ideal_ids=a874d6ad parent_problem_ids=4013cee1 -->

**Name:** Uninformed judgement

**Description:** A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.

**Who has it:** Intent owners, and the people and AI who judge a matter (a change, a proposal or a request) on their behalf.

**Significance:** On one extreme, what was already measured is measured again, and an alternative that already lost is adopted on its reputation; on the other extreme, everything known is read for every matter, and attention is exhausted before judgement begins.

**Impediment:** What a solution has learned accumulates across its specifications, results and knowledge, and whoever judges a matter sees the matter and not what surrounds it. Everything known about every solution exceeds the attention one judgement can hold.

**Constraints:** Inform the judgement of each solution a matter concerns with what that solution has specified, measured and learned, and treat each level of a hierarchy as a scope of its own. Bring what decides the judgement first, within the attention available, and say what was left out. Stay as current as the specifications.

**Workarounds:** One broad review of everything, reading a solution's summary, asking whoever knows its history, and notes prepared by hand for the few solutions judged most often.

**Solution ids:**
- [solution-consideration](#solution-consideration) (Consider existing solutions)

**Ideal ids:**
- [ideal-each-solution-considered](#ideal-each-solution-considered) (Informed judgement)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-each-solution-considered

<!-- esoi-base: name=6e662c96 principle=47110648 state_description=16bb7a76 hints_of_measurement=19af9042 problem_ids=099e2742 solution_ids=f0784809 parent_ideal_ids=66e0fcc4 -->

**Name:** Informed judgement

**Principle:** A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.

**State description:** I come to an old grove with a question about one dry year. I don't look across the canopy, where every tree is green. I walk to the three trees that stood in that year's path, and at each I lay my hand on a core drawn from its trunk. Under my thumb is the narrow ring of the dry year, and beside it a season I had forgotten. I read outward only as far as I need, and I can see where the core ends and the tree keeps the rest. No tree answers for another. When I have read all three, I climb the ridge, where the grove shows as one shape, and I see what the three rings mean together.

**Hints of measurement:** The share of judgements that agree with what a solution's own specifications, results and knowledge support rises, most of all where the deciding fact is held nowhere else, while the attention spent on what did not bear on the judgement declines.

**Problem ids:**
- [prob-solution-skipped-in-a-broad-pass](#prob-solution-skipped-in-a-broad-pass) (Uninformed judgement)
- [prob-solution-misused](../../SPECS.md#prob-solution-misused) (Solution misused)

**Solution ids:**
- [solution-consideration](#solution-consideration) (Consider existing solutions)

**Parent ideal ids:**
- [ideal-right-spec-at-the-right-time](../spec_search/SPECS.md#ideal-right-spec-at-the-right-time) (Focused attention)

## Solutions

### solution-consideration

<!-- esoi-base: name=10ef26b7 approach=4c353aa1 purpose=baf8aa44 description=9a4238f1 out_of_scope=ef4b98bb measures_of_success=384c1f25 milestones=95ac2615 knowledge=52e1a44d parameters=f97964c7 inputs=daaf45bf outputs=07d5d323 effects=a1b66ba3 usage_notes=ccfac065 problem_ids=099e2742 ideal_ids=ac14523b metric_ids=5b7be2b8 interface_name=ef988755 implementations=16239721 selected=0f08a6b8 authoritative_metric_id=0a12fff7 ideal_ids_limitations=5f6a6478 milestones_sentence=0046a941 -->

> Chosen now: [Network by Closeness](#solution-considerationnetwork_tiered) (it is the one selected and it leads the metric, 22 of 22 cases).

**Name:** Consider existing solutions

**Approach:** Prepare, for each solution a matter concerns, a briefing of what that solution has specified, measured and learned, placing what decides the judgement first within the attention available, and for each new solution list the existing and the more foundational candidates in order of the similarity of their problems and then their ideals.

**Purpose:** Inform every judgement about a solution, and everyone who carries it out, with what that solution has already learned.

**Description:** A judgement is only as good as what informs it, and what best informs a judgement about a solution is what that solution already knows. Each solution a matter concerns is considered on its own, from a briefing of what it has specified, measured and learned, with what decides the judgement first and whatever did not fit named. A parent is considered as a scope of its own, on how its children combine. A new solution, a measuring solution included, is considered the same way before it is written: the existing solutions and the more foundational ones that could exist, with more dependents than a solution in the intent it would join, are listed in order of the similarity of their problems first and then of their ideals, and the decision is recorded (a new solution, a measure applied with parameters, or a solution placed beneath a match). ESOI specifies no algorithm for that order; the repository adopts a ranking, and with none adopted the consideration says so instead of ordering by words. Because a briefing is drawn from the specifications themselves, it is as current as they are, and every solution has one.

**Out of scope:** Reaching the verdict; this solution prepares what whoever judges reads, and they decide. It's also not the choice of which solutions a matter concerns. How candidates are found and ordered is Find an applicable solution's, whose implementation the repository adopts.

**Measures of success:** The share of judgements that reach the verdict a solution's own specifications, results and knowledge support, for the attention spent.

**Milestones:**
- tier-consideration-soundness [metric=metric-solution-consideration@tier-2 | met=2026-11-08]
  - **Sentence:** Tier 2 of Consideration soundness passes: on all of 22 cases whose deciding fact is held only in the network of specifications, the briefing holds that fact within the attention allowed, where the solution's specification alone, the best available baseline, holds it on 1.
- ai-fast-tier [met=2026-11-08]
  - **Sentence:** An AI of the fast tier reaches the supported verdict from the briefing on a real case more often than from the solution's specification alone.
- cases-drawn-from
  - **Sentence:** On 10 cases drawn from intents other than ESOI's own, the supported verdict is reached more often from the briefing than from the specification alone.
- final-tier-people [metric=metric-solution-consideration@tier-final]
  - **Sentence:** The final tier: all of 5 people who judge matters across many solutions indicate that a briefing brought them a deciding fact they would otherwise have missed.

**Knowledge:**
- Each solution is an area that deserves its own depth of focus, and each level of a hierarchy is a different scope with value of its own, such as how its children combine; so each is judged in a pass of its own. *(assumption; Chosen by the author; the skill's principles, Each solution gets its own consideration (principles/patterns_consideration.md))* <!-- k-solution-consideration-1 -->
- One broad review rated an outside alternative strongest by its reputation when the solution's own results already showed it had lost, a fact held only in those results; so what a solution has measured is placed in front of whoever judges for it. *(evidence, not checked; The occasion that motivated this solution, reproduced as the first cases of its metric)* <!-- k-solution-consideration-2 -->
- An AI uses what is placed at the start of a long context more reliably than what is placed in its middle, so what decides a judgement is placed first. *(evidence; Liu et al., Lost in the Middle: How Language Models Use Long Contexts, 2023)* <!-- k-solution-consideration-3 -->
- Showing what is most needed first and deferring the rest keeps attention on what matters, so a briefing is filled in order of closeness and what is cut is named. *(perspective; Progressive disclosure: Nielsen, Nielsen Norman Group, 2006)* <!-- k-solution-consideration-4 -->
- Given a solution's specification alone, the deciding fact was present in 1 of 22 cases, against 22 of 22 for the briefing formed from the network; so a solution's specification alone does not suffice to judge for it. *(evidence; result:solution_consideration/definition_only@2026-11-08)* <!-- k-solution-consideration-5 -->
- When a solution is expected to have different implementations for different use cases, it is specialized for each of them, as one would copy and edit a function for a new use instead of calling it: one authoritative metric picks one best implementation, so a best that depends on the use can't be found by ranking them together. Each narrower solution is judged by its own idea of success, and the general one by how well the individual uses succeed. *(assumption; Chosen by the author; docs/explanation/a-solution-inherits-from-the-one-it-specializes.md, When to specialize)* <!-- k-solution-consideration-6 -->

**Parameters:** briefing_attention (How much text a briefing may hold; 24000 characters by default)

**Inputs:** solution (A solution), matter (The matter to judge), intent_knowledge (The intent's specifications, recorded results and findings awaiting action), new_solution_inputs (For a new solution, its problems and ideals and the implementation of Find an applicable solution the repository adopts)

**Outputs:** briefing (The briefing), overflow (What did not fit in it), solution_relations (The solution's parent and children), offered_knowledge (The knowledge offered with it), new_solution_outputs (For a new solution, the ranked candidates, the more foundational solutions that could exist, and the consideration record to write)

**Effects:** reads_only (It reads, and changes nothing)

**Usage notes:** Use before judging any matter that concerns a solution, one solution at a time. Also use before carrying a solution out: whoever operates it reads what is known about it, the problems and ideals it serves and how its result is measured. A solution whose operators need more specializes this one. Say of each matter: what needs judging, and which solution it concerns, or that it is a new one.

**Problem ids:**
- [prob-solution-skipped-in-a-broad-pass](#prob-solution-skipped-in-a-broad-pass) (Uninformed judgement)
- [prob-solution-misused](../../SPECS.md#prob-solution-misused) (Solution misused)

**Ideal ids:**
- [ideal-each-solution-considered](#ideal-each-solution-considered) (Informed judgement)
  - **Limitations:** Attention spent on what did not bear on a judgement is seen only through the limit each case sets on the size of a briefing.
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)
  - **Limitations:** Whether a solution is then leveraged, or kept from a use it was not meant for, is outside the measurement, which sees only whether the judgement was informed.

**Metric ids:**
- [metric-solution-consideration](#metric-for-consider-existing-solutions)
- [metric-solution-consideration-fit](#metric-for-consider-existing-solutions-fit)

**Interface name:** consider_solution

**Implementations:**
- [network_tiered](#solution-considerationnetwork_tiered) (Network by Closeness)
- [definition_only](#solution-considerationdefinition_only) (Specification Alone)
- [all_knowledge](#solution-considerationall_knowledge) (All Knowledge Included)
- [no_knowledge](#solution-considerationno_knowledge) (No Knowledge Included)

**Selected:** [network_tiered](#solution-considerationnetwork_tiered) (Network by Closeness)

**Authoritative metric id:** [metric-solution-consideration](#metric-for-consider-existing-solutions)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Application question, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### solution-consideration:network_tiered

<!-- esoi-base: name=57f9053b description=c2b0b2a7 advantages=0688ce3e disadvantages=36a3afdb artifacts=d0f62e98 solution_id=f0784809 uses_solution_ids=8784ed2c -->

**Name:** Network by Closeness

**Description:** A briefing is assembled from the network of specifications in rings of closeness to the solution: first its definition, its recorded results and which implementation is selected; then its metric, problems, ideals, implementations and the findings awaiting action on it; then its parent in brief, its children and the solutions it depends on by purpose and interface, and the solutions that depend on it by what they rely on. A solution with children adds how they combine. The rings fill the attention allowed in order, and what is cut is named. The solution's knowledge items are offered with the briefing: those that share rare words with the matter, with what is contradicted or expired left out.

**Advantages:** Because it follows connections that already exist, nothing is written per solution, and every solution has a briefing that is current. Because the closest ring fills first, what decides a judgement is read first and survives when attention is short.

**Disadvantages:** It reaches only what is connected: a finding kept in prose, or connected to no solution, is not seen. Closeness in the network stands in for bearing on the matter, so a distant fact that decides this matter can be cut.

**Artifacts:**
- [implementations/python/esoi/understanding/solution_consideration/fan_out.py](fan_out.py)

**Solution id:** [solution-consideration](#solution-consideration) (Consider existing solutions)

**Uses solution ids:**
- [solution-relevance](../solution_relevance/SPECS.md#solution-relevance) (Identify relevant solutions)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### solution-consideration:all_knowledge

<!-- esoi-base: name=c1d8fc0b description=1e0f1afd advantages=5b54ad2c disadvantages=d73221f5 artifacts=72ca1541 solution_id=f0784809 -->

**Name:** All Knowledge Included

**Description:** A briefing drawn from the solution's network of specifications, with every knowledge item of the solution written into it, those contradicted or expired labelled as such.

**Advantages:** Because nothing is chosen, no knowledge item the solution holds can be missed by a mistaken choice.

**Disadvantages:** Items with no bearing on the matter compete for attention with those that decide it, and contradicted or expired items sit beside current ones. It grows with everything the solution learns.

**Artifacts:**
- [implementations/python/evaluation/components/solution_consideration/impls/all_knowledge.py](../../../evaluation/components/solution_consideration/impls/all_knowledge.py)

**Solution id:** [solution-consideration](#solution-consideration) (Consider existing solutions)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

### solution-consideration:no_knowledge

<!-- esoi-base: name=bdba1bb5 description=53524cc5 advantages=cc8c164b disadvantages=a4cc96de artifacts=40ef3f94 solution_id=f0784809 -->

**Name:** No Knowledge Included

**Description:** A briefing drawn from the solution's network of specifications, with no knowledge item of the solution.

**Advantages:** Because knowledge is left out, the briefing is the same for every matter and the smallest of those formed from the network.

**Disadvantages:** A knowledge item that the judgement depends on is absent.

**Artifacts:**
- [implementations/python/evaluation/components/solution_consideration/impls/no_knowledge.py](../../../evaluation/components/solution_consideration/impls/no_knowledge.py)

**Solution id:** [solution-consideration](#solution-consideration) (Consider existing solutions)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### solution-consideration:definition_only

<!-- esoi-base: name=f8372634 description=ccbd8594 advantages=7734a665 disadvantages=fc683d12 artifacts=b135430d solution_id=f0784809 baseline=d824a183 -->

**Name:** Specification Alone

**Description:** The solution's own specification and nothing connected to it, cut to the attention allowed.

**Advantages:** Because it's the smallest briefing, it costs the least attention to read.

**Disadvantages:** It holds no result, finding, parent or child, so a judgement that depends on what the solution has measured or learned is made without it.

**Artifacts:**
- [implementations/python/evaluation/components/solution_consideration/impls/definition_only.py](../../../evaluation/components/solution_consideration/impls/definition_only.py)

**Solution id:** [solution-consideration](#solution-consideration) (Consider existing solutions)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Consider existing solutions

<!-- esoi-base: purpose=10dbcfc7 cascading_conditionals=a0f15fc3 formula=0099c5fa expiration=e00eb3c9 solution_ids=f0784809 measuring_solution_ids=554efb0d parameters=083a052d command=c227a198 parent_metric_ids=19500e18 run_policy_ids=a8083038 cascading_conditionals_instruction=bc062603 cascading_conditionals_pass=67d6bc41 cascading_conditionals_when=4251a02c -->

**Metric id:** metric-solution-consideration · **Measures:** [solution-consideration](#solution-consideration)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The balanced score of an implementation over all cases: the share of cases in which the briefing holds the facts the supported verdict depends on and leaves out what the case says to leave out (where an AI judges, the share in which the supported verdict is reached), balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15).

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would inform a judgement about a solution with what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- free [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost: for each case a briefing is formed, from an intent constructed for the check or from ESOI's own specifications, and checked for the facts it has to hold and those it has to leave out.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and whenever the way a briefing is formed changes.
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** An AI of the fast tier judges one real case given the briefing, and given the solution's specification alone as the best available baseline, and each verdict is compared with the one the specifications support. On a case about knowledge it is given the knowledge offered for the matter, every knowledge item, and none.
  - **Pass:** The supported verdict is reached from the briefing, and no other implementation judged on the same case has a higher balanced score.
  - **When:** After the free tier passes, once a person has approved the model calls.
- sample [sample=sample:10 | real=yes | gate=competitive]
  - **Instruction:** Ten cases whose deciding fact is held only in the network of specifications, drawn from intents other than ESOI's own, are judged in the same way.
  - **Pass:** The supported verdict is reached more often from the briefing than from the specification alone, and no other implementation judged on the same cases has a higher balanced score.
  - **When:** After one case passes, within an approved budget.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people who judge matters across many solutions use briefings in their own work and indicate whether one brought them a deciding fact they would otherwise have missed.
  - **When:** After the ten cases pass.

**Expiration:** Results expire when the way a briefing is formed changes; a tier's result otherwise stands.

**Solution ids:**
- [solution-consideration](#solution-consideration) (Consider existing solutions)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: cases, each with the facts a supported verdict depends on and what to leave out, and where an AI judges, the supported verdict. Pass rule: a case passes when the briefing holds the facts the verdict depends on and leaves out what the case says to leave out (where an AI judges, when the supported verdict is reached); the result is balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else. Limits: Where no one judges (tier 2), it sees whether the deciding fact is present, not whether a reader uses it. Most cases are constructed after one real occasion or drawn from ESOI's own specifications, so other intents may differ. The cases on knowledge are few and were written alongside the selection they test.

**Command:** esoi run solution_consideration --impl network_tiered; esoi run solution_consideration --impl definition_only; esoi run solution_consideration --impl all_knowledge; esoi run solution_consideration --impl no_knowledge; esoi run consideration_verdicts --impl network_prompt_model; esoi run consideration_verdicts --impl spec_alone_model

**Parent metric ids:**
- [metric-spec-search](../spec_search/SPECS.md#metric-for-search-specifications)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Measures metric ids.

### Metric for Consider existing solutions (fit)

<!-- esoi-base: purpose=ff259f30 cascading_conditionals=2f544929 formula=acf0d50a expiration=dc7d225a solution_ids=05e2b5f9 measuring_solution_ids=4cab97d8 parameters=f7dbb7d5 parent_metric_ids=d7e91467 measures_metric_ids=4a72db84 cascading_conditionals_instruction=132df637 cascading_conditionals_rating=901ce246 cascading_conditionals_pass=5e8bdae7 cascading_conditionals_when=71cb5a39 -->

**Metric id:** metric-solution-consideration-fit · **Measures:** [solution-consideration](#solution-consideration)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** The intent owner's rating of one metric on one question of validity, a level from 0 to 1. Each metric listed under Measures metric ids is rated on its own.

**Cascading conditionals:**
- idea [kind=idea | scale=metric-fit | tier=1]
  - **Instruction:** The intent owner, or an AI acting as them whom a person can override, reads the metric's specification, its solution's specifications and what its runs have covered, and answers how validly the metric measures what its solution needs: the whole of the solution's purpose covered, resistant to being scored well on without doing the job, and on cases like those the solution meets.
  - **Rating:** 0 means the metric measures something other than what its solution needs, or can be scored well on without doing the job. 0.33 means it measures part of what its solution needs: a major part of the purpose is unmeasured, or a way to score well without doing that part is open. 0.67 means its design measures the whole of what its solution needs and closes the ways to score well without doing the job, and no recorded run is on cases representative of those the solution meets. 1 means the same, and recorded runs on representative cases show it.
  - **Pass:** At least 0.67.
  - **When:** When the metric is defined, and again when its record, cases or tiers change.

**Expiration:** A rating expires when the language of the metric it rates is changed.

**Solution ids:**
- [solution-consideration](#solution-consideration) (Consider existing solutions)
- [solution-relevance](../solution_relevance/SPECS.md#solution-relevance) (Identify relevant solutions)
- [structure-quality](../../structure/structure_quality/SPECS.md#structure-quality) (Assess how a structure divides work)

**Measuring solution ids:**
- [measure-rating](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: the metric of a solution whose implementations may call an AI, one at a time (the metrics named under Measures metric ids). Role: what its solution needs. Rater: the intent owner. Scale: the metric-fit scale (the measure-rating arm metric-fit), one question of validity, a level from 0 to 1. Was the solution Metric fit (measure-solution-consideration-fit), now only these parameters. Purpose: Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it. Approach: Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1. Measures of success: The share of the listed metrics rated by their intent owner, and the agreement of a second rater with the owner on the level given to a sample of them. Limitations: It is one judgement at one time, of the metric's design and of what its runs have covered. It runs no case itself, so a fault that shows only when implementations are scored is not seen.

**Parent metric ids:**
- [metric-specification-quality](../specification_writing/SPECS.md#metric-for-write-specifications-specification-quality)

**Measures metric ids:**
- [metric-solution-consideration](#metric-for-consider-existing-solutions)
- [metric-solution-relevance](../solution_relevance/SPECS.md#metric-for-identify-relevant-solutions)
- [metric-structure-quality-agreement](../../structure/structure_quality/SPECS.md#metric-for-assess-how-a-structure-divides-work)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Run policy ids.
