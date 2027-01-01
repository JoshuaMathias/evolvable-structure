# Specifications of measuring

**Measuring Solutions**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Pragmatic Optimization](../../SPECS.md#optimization)

**Sub-intents**:
- [measurement-quality](metric_refinement/measurement-quality/SPECS.md#measurement-quality) (Measurement Quality)

## Intent

### measuring

<!-- esoi-base: name=410f0617 vision_statement=b08fdbff opportunities=1cc1ee2c owner=e6545957 implements=4fec6b35 description=c744aba0 advantages=787bc069 disadvantages=f13d96d6 uses_solution_ids=36721a58 -->

**Name:** Measuring Solutions

**Vision statement:** Every metric applies a measuring solution with its own parameters, and no measure is written twice.

**Opportunities:** A foundational measure improved once could improve every metric that applies it, and a measure that many metrics apply could be found by what it measures.

**Owner:** Joshua Mathias

**Implements:** [provide-measuring-solutions](../SPECS.md#provide-measuring-solutions) (Provide measuring solutions)

**Description:** Every measuring solution is held in this one hierarchy, with Measurement quality as the sub-intent that refines them. A metric of any intent names one of its solutions and gives parameters, and the solution's own specification says what each parameter means.

**Advantages:** Every measure is found in one place, so a new metric sees what exists before it writes a measure, and an improvement to one measuring solution reaches every metric that applies it.

**Disadvantages:** A reader of a solution's intent has to go to another hierarchy to read how its metric measures, and the hierarchy grows with every measure that is not consolidated.

**Uses solution ids:**
- [metric-refinement](metric_refinement/SPECS.md#metric-refinement) (Refine metrics toward owner value)
- [apply-philosophy](../../../standards/apply_philosophy/SPECS.md#apply-philosophy) (Apply philosophy)
- [evolve-without-breaking-dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Background:** text` to fill one): Background, Solution coherence, Solution diagram, Definitions, Artifacts.

## Problems

### prob-measure-restated-per-metric

<!-- esoi-base: name=9f879c38 description=429a5fea who_has_it=65606912 significance=a6eaa6de impediment=98d41efc constraints=17e2e934 workarounds=60f4203e solution_ids=fef02c84 ideal_ids=4a4d2e68 -->

**Name:** Measure restated per metric

**Description:** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.

**Who has it:** Intent owners and metric authors.

**Significance:** Every copy has to be rated and improved separately, and a better measure in one place does not reach the metrics that restate it.

**Impediment:** A measure written beside the solution it measures is easy to start and its parameters are hard to see as parameters.

**Constraints:** A metric must still be free to give its own parameters.

**Workarounds:** Consideration of existing solutions before a new one is written.

**Solution ids:**
- [metric-refinement](metric_refinement/SPECS.md#metric-refinement) (Refine metrics toward owner value)
- [provide-measuring-solutions](../SPECS.md#provide-measuring-solutions) (Provide measuring solutions)
- [compare-with-alternatives](#compare-with-alternatives) (Compare with alternatives)
- [ask-skeptics-to-try-it](#ask-skeptics-to-try-it) (Ask skeptics to try it)
- [measure-idea-quality](#measure-idea-quality) (Measure idea quality)
- [measure-artifact-quality](#measure-artifact-quality) (Measure artifact quality)
- [measure-primary-use](#measure-primary-use) (Measure primary use)
- [measure-diverse-perspectives](#measure-diverse-perspectives) (Measure diverse perspectives)
- [measure-comprehensive-perspectives](#measure-comprehensive-perspectives) (Measure comprehensive perspectives)
- [measure-scaled-robustness](#measure-scaled-robustness) (Measure scaled robustness)
- [measure-reality](#measure-reality) (Measure reality)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

### prob-worth-known-only-afterwards

<!-- esoi-base: name=2c6fc27c description=24d3a532 who_has_it=726c6849 significance=e200ed7d impediment=90466a40 constraints=517a7365 workarounds=4050d824 solution_ids=55ab2804 ideal_ids=624188dc -->

**Name:** Worth known only afterwards

**Description:** How good an explanation or a strategy is becomes clear only after someone has relied on it, although the cases already known and the reasons already given say much of it beforehand.

**Who has it:** Those who choose what to believe or what to do before results exist.

**Significance:** On one extreme, months go into a strategy that left out what its own reasons called for; on the other extreme, a confident explanation is preferred to a tested one.

**Impediment:** An explanation that sounds complete and a strategy that has many parts both look good at a glance. Which cases a claim was tested on, and which reason no part serves, has to be asked for.

**Constraints:** Use what is already known, at little cost. Say plainly that a rating beforehand is not a result.

**Workarounds:** Asking an expert, choosing the most convincing account, and trying it to see.

**Solution ids:**
- [measure-scientific-utility](#measure-scientific-utility) (Measure scientific utility)
- [measure-fit-with-theory](#measure-fit-with-theory) (Measure fit with theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](../../../structure/reach_an_intended_state/theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason) (Reasoned action)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-measure-defined-once

<!-- esoi-base: name=2df4ae87 principle=9b07ae1c state_description=d14b6301 hints_of_measurement=7cad7f1c problem_ids=2371ee41 solution_ids=fef02c84 -->

**Name:** Measure defined once

**Principle:** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.

**State description:** You ask what a metric should measure and find the measure already there, with the parameters that make it yours. A better measure reaches every metric that applies it, and nothing you read says the same thing twice.

**Hints of measurement:** Every metric names a measuring solution and gives its parameters, and no measuring solution restates another with fixed parameters.

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Solution ids:**
- [metric-refinement](metric_refinement/SPECS.md#metric-refinement) (Refine metrics toward owner value)
- [provide-measuring-solutions](../SPECS.md#provide-measuring-solutions) (Provide measuring solutions)
- [compare-with-alternatives](#compare-with-alternatives) (Compare with alternatives)
- [ask-skeptics-to-try-it](#ask-skeptics-to-try-it) (Ask skeptics to try it)
- [measure-idea-quality](#measure-idea-quality) (Measure idea quality)
- [measure-artifact-quality](#measure-artifact-quality) (Measure artifact quality)
- [measure-primary-use](#measure-primary-use) (Measure primary use)
- [measure-diverse-perspectives](#measure-diverse-perspectives) (Measure diverse perspectives)
- [measure-comprehensive-perspectives](#measure-comprehensive-perspectives) (Measure comprehensive perspectives)
- [measure-scaled-robustness](#measure-scaled-robustness) (Measure scaled robustness)
- [measure-reality](#measure-reality) (Measure reality)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [measure-exploration-yield](#measure-exploration-yield): Count the alternatives proposed that were not already among the solution's implementations and that pass the first tier of its metric, and divide by the effort spent exploring. No implementation is selected yet.
> - [measure-case-discrimination](#measure-case-discrimination): Present each metric with implementations made deliberately worse in ways that matter to the intent owner, and count those it rates below the implementation in use. No implementation is selected yet.
> - [measure-provenance-completeness](#measure-provenance-completeness): Produce each result again from what was kept with it, by someone who did not make the first, and compare both with the outcome observed where the implementation is used. No implementation is selected yet.
> - [measure-adoption-effort](#measure-adoption-effort): Follow each owner from first stating an intent until the structure holds and one later change is carried through, count the time and attention spent, and divide it by what the same intent costs with the best available baseline. No implementation is selected yet.
> - [measure-intent-fidelity](#measure-intent-fidelity): Have delegates decide from the intent specification alone, have the owner judge each decision against what they would have decided, and divide the match rate by the attention both spent reaching understanding. No implementation is selected yet.
> - [measure-evolvability](#measure-evolvability): Carry each change of an intent through its structure, estimate the share of earlier benefit that remains, and divide it by the human input the change required. No implementation is selected yet.
> - [measure-intent-owner-value-efficiency](#measure-intent-owner-value-efficiency): Divide the normalized increase in an intent's fulfilment by the normalized resources its owner spent, and average over owners, each owner over their intents. No implementation is selected yet.
> - [measure-contribution-reach](#measure-contribution-reach): Follow each improvement of a solution to every known dependent, and count the dependents that benefit without changing against those that fail because of it. No implementation is selected yet.
> - [measure-structure-cost-against-catches](#measure-structure-cost-against-catches): Set the owner's estimate of what prevented mistakes would have cost and what opened opportunities are worth against what the structure added to the changes made over the same period, in one unit of resources. No implementation is selected yet.
> - [measure-steps-followed](#measure-steps-followed): Have each person apply the standard through its order of steps with one change made partway, and count the steps completed without asking what comes next and without omitting one silently, scoring an incorrect application as zero. No implementation is selected yet.
> - [measure-solution-applicability](#measure-solution-applicability): Judge how likely an existing solution, given a parameter to adapt it to the new context, does the job described, weighing shared problems first and then shared ideals. No implementation is selected yet.
> - [measure-count-against-target](#measure-count-against-target): Count the occurrences of the counted thing within each period and compare the count with the target for that period. No implementation is selected yet.
> - [measure-success-share](#measure-success-share): Divide the number of tries that turned out right, as the person defined it, by the number of tries counted. No implementation is selected yet.
> - [measure-daily-streak](#measure-daily-streak): Record each day as done or not done against the person's definition of done, and count the consecutive days done up to the latest day. No implementation is selected yet.
> - [measure-outcome-by-date](#measure-outcome-by-date): Record whether the named outcome is reached and when, and answer yes when it was reached on or before the deadline and no when the deadline has passed without it. No implementation is selected yet.
> - [measure-field-rating](#measure-field-rating): Take the field's definition (its question, its parts, its "What it's not"). For each part, give the likelihood that the value meets it as a probability, calibrated on labelled values. Give a question, in the field's own words, for each part that fails. No implementation is selected yet.
> - [measure-perspective-coverage](#measure-perspective-coverage): List the kinds of use and the kinds of perspective, and have someone who hasn't seen the lists make their own, to find what is missing. Hear the kind heard least until every kind was heard. An argument for a better option is answered when that option is compared with the others, or when evidence shows it wrong. Chosen now: [Every Kind on Two Lists](#measure-perspective-coverageevery-kind-on-two-lists) (it is the one selected).
> - [measure-structure-completeness](#measure-structure-completeness): Have an agent that has only the repository walk each scenario through the structure with its real next command and specifications, and count the scenarios in which every step has a named handler and nothing is ambiguous or contradictory. No implementation is selected yet.
> - [measure-by-agent-trial](#measure-by-agent-trial): Print one self-contained brief for the agent, have it submit its result in a fixed form, reject a malformed result with how to fix it, and score the stored results. No implementation is selected yet.
> - [measure-by-perspective](#measure-by-perspective): Carry the perspective and the holder as optional parameters of the class, each resolved from the tier that places the solution, then the classes the solution specializes, then the default of this class. No implementation is selected yet.
> - [compare-with-alternatives](#compare-with-alternatives): Write the protocol first: question, alternatives, tasks, one deciding measure, analysis and limits. Try the setup on tasks that are never counted, freeze what is measured, run every alternative on the same tasks, analyse as written, have reviewers who weren't involved look for faults, and publish a report and one chart. No implementation is selected yet.
> - [ask-skeptics-to-try-it](#ask-skeptics-to-try-it): Choose perspectives that differ in expertise, need and patience, including people who won't understand it. Draw them at random, and write each one's task before they start. Give each a copy of its own and no word of what others said, and hide known faults in the copies of a few who don't count, to see whether faults are noticed. Ask three, then ten, then thirty, then a hundred, and go back after a miss with everything fixed and with new people. No implementation is selected yet.
> - [measure-scientific-utility](#measure-scientific-utility): Score each tested law by how likely it is to hold in the next case it speaks about, times how much it says, then weigh the average by how much of what was observed the theory accounts for. No implementation is selected yet.
> - [measure-fit-with-theory](#measure-fit-with-theory): For each law, rate how far all the parts of the strategy together move the cause it names, then average over the laws by the strength each one states. No implementation is selected yet.
> - [measure-idea-quality](#measure-idea-quality): Put the alternatives side by side, look for one that nobody has proposed yet, and rate each from its specification with a level and a reason. No implementation is selected yet.
> - [measure-artifact-quality](#measure-artifact-quality): Run every free check that applies, then read the artifact against its specification as its strongest critic would, and answer each objection with evidence or a change. No implementation is selected yet.
> - [measure-primary-use](#measure-primary-use): Take the most typical use, go through the interface alone from start to finish, and judge the result by what the user came for. No implementation is selected yet.
> - [measure-diverse-perspectives](#measure-diverse-perspectives): List the kinds of use and the kinds of perspective, take at least one case of each kind, and spread the rest evenly over them. No implementation is selected yet.
> - [measure-comprehensive-perspectives](#measure-comprehensive-perspectives): Cover both lists, and answer every argument for a better option by comparing it or by evidence. Show beside the result how much the last perspectives still brought that was new. No implementation is selected yet.
> - [measure-scaled-robustness](#measure-scaled-robustness): Keep the shares of the kinds as they are in use, raise the number, and look at the rare failures one by one and not only at the average. No implementation is selected yet.
> - [measure-reality](#measure-reality): Name beforehand the outcome that would show the ideal was reached, observe it where the solution is used, and compare it with what the earlier tiers foretold. No implementation is selected yet.
> - [measure-change-quality](change_quality/SPECS.md#measure-change-quality): Find what applies to a change from its files, hand that over before the work, and judge the work by the same finding. Chosen now: [Each Rule, Then Together](change_quality/SPECS.md#measure-change-qualityeach-rule-then-together) (it is the one selected).
> - [measure-leverage](leverage/SPECS.md#measure-leverage): Rate every candidate against the others on how large, how lasting and how enabling its effect is, and keep urgency out of the rating. Chosen now: [Rating of All Candidates Together](leverage/SPECS.md#measure-leveragerate-all-together) (it is the one selected).
> - [metric-refinement](metric_refinement/SPECS.md#metric-refinement): Hold each metric to its intent owner's own judgement of what it should value, compare alternative forms of the metric by that judgement, and refine it wherever its results and that judgement differ. Chosen now: [Fit Rated by the Intent Owner](metric_refinement/SPECS.md#metric-refinementowner-rated-fit) (it is the one selected).
> - [measure-screen-quality](screen_quality/SPECS.md#measure-screen-quality): Look at each changed screen as the person who meets it for the first time and then as an expert designer, and let no single weakness hide behind the rest. Chosen now: [Rating after a First Look](screen_quality/SPECS.md#measure-screen-qualitylook-first-then-rate) (it is the one selected).
> - [measure-structure-fit](structure_fit/SPECS.md#measure-structure-fit): Judge each change to a structure by whether it belongs where it is and whether it makes later progress easier, after every check that needs no judgement. Chosen now: [Two Questions in One Reading](structure_fit/SPECS.md#measure-structure-fittwo-questions-one-call) (it is the one selected).

### measure-exploration-yield

<!-- esoi-base: name=bacd0fa0 approach=e2d7fb3d purpose=1fee3a04 description=d3610400 measures_of_success=e5e82f81 milestones=9d75cc5d limitations=d3b209ca parameters=9bfba814 application_question=6175e5ae specializes=585c7005 milestones_sentence=167d5e28 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure exploration yield

**Approach:** Count the alternatives proposed that were not already among the solution's implementations and that pass the first tier of its metric, and divide by the effort spent exploring.

**Purpose:** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

**Description:** A solution improves by alternatives its contributors had not thought of, and exploring costs effort, so exploring is worth what it brings per unit of effort. The alternatives proposed that were not already implementations and that pass the first tier of the solution's metric are counted and divided by the effort spent finding them, so an explorer is judged by what passes a test and not by how many ideas were proposed.

**Measures of success:** The number of new alternatives passing the first tier per unit of effort, and the share of them that go on to pass the tiers beyond it.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a new alternative and as effort spent is written so that two counters give the same figures for one recorded exploration.
- one-solution-explored
  - **Sentence:** One solution is explored, and its new alternatives that pass the first tier are counted against the effort spent.
- thirty-solutions-explored
  - **Sentence:** Thirty solutions are explored and the yield per unit of effort is above that of the explorers' usual ways.
- owners-confirm
  - **Sentence:** Three owners say that the alternatives counted were ones they had not considered.

**Limitations:** It counts alternatives that pass a first tier, not those that prove best once built, so it can reward many plausible ideas over the one that matters. It can't see an alternative that no source of exploration reached. Effort is the explorer's own estimate, so an explorer who underestimates it raises the value.

**Parameters:** sources (what explores the solution), effort_unit (how the effort spent is counted), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** Where do new ideas for this come from?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-case-discrimination

<!-- esoi-base: name=98b0c2f9 approach=690e8749 purpose=3b48ab6f description=f4b18b4e measures_of_success=7df8b8ba milestones=16b67cc6 limitations=463b168a parameters=1a25b3c3 application_question=84bbbb85 specializes=585c7005 milestones_sentence=03976c08 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure metric discrimination

**Approach:** Present each metric with implementations made deliberately worse in ways that matter to the intent owner, and count those it rates below the implementation in use.

**Purpose:** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

**Description:** A metric deserves trust only when its result is lower for a worse implementation, and a metric that passes everything looks the same as one that is satisfied. Each metric is shown implementations made deliberately worse in ways that matter to the intent owner, and the share it rates below the implementation in use is counted, so what a metric fails to notice is found and is where the metric improves next.

**Measures of success:** The share of implementations known to be worse that a metric rates below the implementation in use, and the share of mistakes that reached real use that the metric would have rated lower.

**Milestones:**
- baselines-kept
  - **Sentence:** Every metric has deliberately worse implementations kept beside its cases, and each is rated lower by the metric at no cost.
- one-metric-discriminates
  - **Sentence:** For one real metric, every implementation made worse in a way that truly occurred in its solution's history is rated lower.
- thirty-metrics-discriminate
  - **Sentence:** Thirty metrics in five diverse projects rate every such implementation lower, and each one a metric missed has improved that metric.
- in-use-confirmed
  - **Sentence:** Mistakes that reached real use are each rated lower by the metric that was relied on when they were made.

**Limitations:** It sees only the kinds of worse that someone thought to make, so a metric can pass and still miss a fault no one imagined. It cannot see whether a metric rewards the right thing, only that it does not reward everything. A deliberately worse implementation may be cruder than the mistakes that truly occur. Crude faults are the easiest to rate lower, so a high value from made-up faults says less than one from mistakes that truly occurred.

**Parameters:** likely_faults (what a hurried first attempt at the solution would get wrong), rating_metrics (the metrics that should rate those faults lower), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What would a hurried first attempt at the solution get wrong, and which of those faults does each metric rate lower?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-provenance-completeness

<!-- esoi-base: name=0d543ea2 approach=9e5a1b8e purpose=540bc802 description=64d82c62 measures_of_success=cc271291 milestones=2f52d08b limitations=84a66e35 parameters=46d4d441 application_question=1f813944 specializes=585c7005 milestones_sentence=7d0c11f6 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Reproduce results from kept records

**Approach:** Produce each result again from what was kept with it, by someone who did not make the first, and compare both with the outcome observed where the implementation is used.

**Purpose:** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

**Description:** A measurement result is useful only when it describes the implementation as those who depend on the solution experience it, and when anyone can produce it again. Each result is produced again from what was kept with it by someone who did not make the first, and both are compared with the outcome observed where the implementation is used, so a result that cannot be reproduced or does not match use is found before a decision rests on it.

**Measures of success:** The share of results that are confirmed, meaning produced from the implementation in use, produced again from what was kept, and agreeing with the observed outcome.

**Milestones:**
- cases-measured
  - **Sentence:** Every case made for the metric, each a run with a known right outcome, is measured at no cost: a result is kept with what produced it, what a run spends is counted, and a run that may spend money or is simulated is treated as such.
- one-solution-confirmed
  - **Sentence:** One implementation of one real solution has its result produced again by someone who did not make it, and both agree with the outcome observed in use.
- thirty-results-confirmed
  - **Sentence:** Thirty results across five or more diverse real solutions are all confirmed.
- owners-confirm
  - **Sentence:** Thirty results of five or more intent owners' own solutions are marked by them as matching what they then experienced in use.

**Limitations:** Real use is observed only in the cases sampled, so a disagreement that would show elsewhere is not seen. A case made for the metric confirms that a result is kept with what produced it, not that the cases resemble real use. Agreement with real use is an estimate wherever the real outcome is itself a judgement.

**Parameters:** repeated_results (which results are produced again), repeater (who produces them again), observed_outcome (the outcome they are compared with), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** Who could arrive at your result again from what you wrote down?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-adoption-effort

<!-- esoi-base: name=f366a368 approach=a56a49fe purpose=35274c02 description=70252993 measures_of_success=10dcf55e milestones=825e6084 limitations=abb2246e parameters=11193770 application_question=e3f8e661 specializes=585c7005 milestones_sentence=9ff87b1e -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure application effort

**Approach:** Follow each owner from first stating an intent until the structure holds and one later change is carried through, count the time and attention spent, and divide it by what the same intent costs with the best available baseline.

**Purpose:** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Description:** An intent owner's own time and attention is the scarce resource that adopting a structure spends, so a structure justifies itself only when it costs less of it than the alternative. Each owner is followed from first stating an intent until ESOI is its root structure and one later change has been carried through, and what they spend is set against what the same owner spends to bring the same intent to the same state with the best available baseline, so the number shows a saving and not only a spend.

**Measures of success:** The share of owners whose effort is below the baseline's, the agreement of a second counter with the first on the effort of the same recorded owner, and the agreement of estimated effort with observed effort where an owner was observed.

**Milestones:**
- form-checked
  - **Sentence:** The four statements that make ESOI an intent's root structure, and what counts as time and attention, are written so that two counters give the same effort for one recorded owner.
- one-owner-followed
  - **Sentence:** One owner is followed from stating an intent until the four statements hold and one later change is carried through, and the effort is divided by the baseline's for the same intent.
- thirty-owners-followed
  - **Sentence:** Thirty owners are followed in the same way and the average ratio is below 1.
- people-confirm
  - **Sentence:** Seven people who own real intents say, from the kept record, that the effort counted is the effort they spent.
- study-completed
  - **Sentence:** A study of thirty real owners finds the ratio below 1, and each owner whose effort the metric misjudged has improved how effort is counted.

**Limitations:** It follows one later change, so what an intent gains or loses over many changes is not seen. Each of the four statements is judged as holding or not, so an intent that barely satisfies one counts the same as an intent that satisfies it well. A simulated owner meets different obstacles than a person. Time and attention are estimates wherever they are not observed directly, and least certain where a person estimates an alternative they did not attempt.

**Parameters:** followed_intent (the intent the owner carries through), later_change (the change they make to it later), baseline (the framework whose effort it is divided by), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What would you try it on first, and what might you change about that later?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-intent-fidelity

<!-- esoi-base: name=f7d298dd approach=b33a6cf1 purpose=0f62621b description=bbb6f514 measures_of_success=4332ebfb milestones=9164d55b limitations=e06d34a4 parameters=9cf5c79a application_question=cfaeca23 specializes=585c7005 milestones_sentence=5ef3f74a -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure intent fidelity

**Approach:** Have delegates decide from the intent specification alone, have the owner judge each decision against what they would have decided, and divide the match rate by the attention both spent reaching understanding.

**Purpose:** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Description:** Delegation works only when those who carry out an intent decide as its owner would, and an owner cannot watch every decision. Fidelity is therefore judged on the decisions delegates make from the intent specification alone, and the owner's match rate is divided by the attention both spent reaching understanding, so a specification that matches only by taking a great deal of the owner's time does not look as good as one that matches by itself.

**Measures of success:** The average match of delegates' decisions with the owner's, divided by attention, above that of delegates given the best available baseline description, and a second judge agreeing with the owner on a sample of matches.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a matching decision and as attention spent is written so that two judges give the same match for one recorded decision.
- one-delegate-followed
  - **Sentence:** One delegate decides from the specification alone, the owner judges each decision, and the match rate is divided by attention.
- thirty-delegates-followed
  - **Sentence:** Thirty delegates do the same and the average is above that of the best available baseline.
- people-confirm
  - **Sentence:** Seven owners say, from the kept record, that the matches judged are the matches they would give.
- study-completed
  - **Sentence:** A study of thirty real intents finds the average above the baseline's, and each mismatch the owner found that the metric missed has improved how matches are judged.

**Limitations:** Fidelity is seen only in the decisions sampled, so a misunderstanding that would show in another situation is not seen. Dividing by attention can reward a specification too thin to cover what was not sampled. A simulated owner or delegate understands differently from a person. The owner judges each match, so the metric inherits what the owner notices.

**Parameters:** delegated_decisions (the decisions delegates make), same_decision (what the owner counts as the same decision), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What do others decide for you, and when have they decided it the way you would?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-evolvability

<!-- esoi-base: name=89d5aff4 approach=060f0456 purpose=6740f3b1 description=6e6c4b38 measures_of_success=02ce7686 milestones=4593d596 limitations=25236b94 parameters=50ca5db7 application_question=a0c06d93 specializes=585c7005 milestones_sentence=71f8afbd -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure evolvability

**Approach:** Carry each change of an intent through its structure, estimate the share of earlier benefit that remains, and divide it by the human input the change required.

**Purpose:** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

**Description:** A structure earns its keep when what it held survives change, and most of what change costs is the human input it takes. Each change of an intent is carried through its structure, the share of earlier benefit that remains is estimated, and it is divided by the human input the change required, so a structure that survives change only by being rebuilt by hand does not look as good as one that carries it.

**Measures of success:** The average of benefit retained per unit of human input over the changes, and a second estimator agreeing with the first on the benefit retained in a sample of changes.

**Milestones:**
- form-checked
  - **Sentence:** What counts as benefit and as human input is written so that two estimators give the same figures for one recorded change.
- one-change-followed
  - **Sentence:** One change of one intent is carried through its structure, with the benefit retained estimated and the human input counted.
- thirty-changes-followed
  - **Sentence:** Thirty changes are carried through and the average is above that of the best available baseline structure.
- people-confirm
  - **Sentence:** Seven owners say, from the kept record, that the benefit retained is the benefit they kept.
- study-completed
  - **Sentence:** A study of thirty real changes finds the average above the baseline's, and each change whose benefit the metric misjudged has improved how benefit is estimated.

**Limitations:** A change that was simulated or chosen for evaluation may be easier or harder than those an intent truly meets. Benefit retained is an estimate, so the metric inherits the judgement of whoever estimates it. A change that should have happened and did not is not seen.

**Parameters:** followed_change (the change of the intent that is carried through), retained_benefit (what its owner counts as the benefit kept), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What is likely to change, and what must you still have afterwards?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-intent-owner-value-efficiency

<!-- esoi-base: name=3a6ad14f approach=184a8a1f purpose=61c380c0 description=8924b3ce measures_of_success=f6a93cac milestones=825e6084 limitations=9d2e39f1 parameters=022d82ba application_question=2770c319 specializes=585c7005 milestones_sentence=0f6e5390 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name [human]:** Measure intent owner value efficiency

**Approach:** Divide the normalized increase in an intent's fulfilment by the normalized resources its owner spent, and average over owners, each owner over their intents.

**Purpose [human]:** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

**Description:** An owner's resources are finite, so what matters is how much of an intent is fulfilled for each unit they spend, not how much they spend or how much is fulfilled alone. The owner's contributions are followed through the structure and the normalized increase in fulfilment is divided by the normalized resources spent, so a structure that raises fulfilment only by taking more of the owner does not look better than one that raises it for less.

**Measures of success:** The average increase in fulfilment per unit of resources over owners, above the same owners' with the best available baseline, and a second estimator agreeing with the first on the increase in a sample of intents.

**Milestones:**
- form-checked
  - **Sentence:** What counts as fulfilment and as resources is written so that two estimators give the same figures for one recorded owner.
- one-owner-followed
  - **Sentence:** One owner's contributions to one intent are followed, with the increase in fulfilment estimated and the resources counted.
- thirty-owners-followed
  - **Sentence:** Thirty owners are followed in the same way and the average is above that of the best available baseline.
- people-confirm
  - **Sentence:** Seven people who own real intents say that the increase and the resources counted match what they experienced.
- study-completed
  - **Sentence:** A study of thirty real owners finds the average above the baseline's, and each owner whose value the metric misjudged has improved how value is estimated.

**Limitations [human]:** Value and contribution are estimates, so the metric inherits the judgement of whoever estimates them. A simulated owner contributes differently from a person. Value that arrives after the measured period is not seen.

**Parameters:** resources (what the owner spends), fulfilment (how the fulfilment of the intent is read at the start and the end), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What do you spend on this, and how do you tell you're getting closer?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-contribution-reach

<!-- esoi-base: name=958bba50 approach=4bad4bf4 purpose=1c8f657b description=594bc0c3 measures_of_success=bf7ded07 milestones=49f6dfe0 limitations=ad6743a4 parameters=0c17619c application_question=830c7a71 specializes=585c7005 milestones_sentence=95e47b23 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure contribution reach

**Approach:** Follow each improvement of a solution to every known dependent, and count the dependents that benefit without changing against those that fail because of it.

**Purpose:** Ensures an improvement to a solution benefits all who depend on it, without them changing.

**Description:** An improvement that reaches only some of those who depend on a solution leaves the rest behind, and one that breaks a dependent costs more than it gives. Each improvement is followed to every known dependent, and the dependents that benefit without changing are set against those that fail, so an improvement is valued by whom it reaches and not by who made it.

**Measures of success:** The share of known dependents that benefit minus the share that fail, averaged over improvements, and the share of dependents found by an independent inspection that the count also found.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a dependent that benefits, and as one that fails, is written so that two counters give the same counts for one recorded improvement.
- one-improvement-followed
  - **Sentence:** One improvement is followed to every known dependent of its solution, with those that benefit and those that fail counted.
- thirty-improvements-followed
  - **Sentence:** Thirty improvements are followed in the same way and the average is above that of the best available baseline.
- people-confirm
  - **Sentence:** Seven owners of real systems say, from the kept record, that the dependents counted are the ones they have.
- study-completed
  - **Sentence:** A study of thirty real improvements finds the average above the baseline's, and each dependent that was missed has improved how dependents are found.

**Limitations:** It counts whom an improvement reaches, not how much each gains. A dependent the improvement could not have helped counts as not reached, which understates reach. A dependent that is not known cannot be counted. A simulated system has fewer and simpler dependents than one in real operation.

**Parameters:** followed_improvement (the improvement that is followed), dependents (how those who depend on the solution are found), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What did you improve, and who relies on it?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-structure-cost-against-catches

<!-- esoi-base: name=296967c2 approach=95ccc17e purpose=dd6210ab description=095a1ec5 measures_of_success=3928d6ec milestones=e8651f6b limitations=f3048974 parameters=bef18d36 application_question=6891f94c specializes=585c7005 milestones_sentence=257a2395 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure structure return for cost

**Approach:** Set the owner's estimate of what prevented mistakes would have cost and what opened opportunities are worth against what the structure added to the changes made over the same period, in one unit of resources.

**Purpose:** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.

**Description:** A structure that costs more than it returns will be dropped, yet what it returns, the mistakes it prevented and the opportunities it opened, is seldom counted against what it cost on each change. The owner's estimate of what those mistakes would have cost and what the opportunities were worth is set against what the structure added to the changes made over the same period, in one unit of resources, so a structure is kept for what it returns and not for how much it checks.

**Measures of success:** The average ratio of return to cost over intents above 1, and an owner who reads the mistakes prevented agreeing that each would have happened.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a mistake prevented, an opportunity opened and a cost added is written so that two estimators give the same figures for one recorded period.
- one-intent-estimated
  - **Sentence:** One intent's owner estimates the return of its structure and what it added to its changes over one period, and the ratio is recorded.
- three-intents-estimated
  - **Sentence:** Three intents are estimated in the same way and the average ratio is above 1.
- people-confirm
  - **Sentence:** Seven people say, from the kept record, that the mistakes counted as prevented would have happened and the costs counted were spent.

**Limitations:** What a prevented mistake would have cost is an estimate, so the metric inherits the judgement of whoever estimates it. A mistake that a rule deterred from being attempted is not seen. Returns of structure other than prevented mistakes, such as understanding, are not counted.

**Parameters:** period (the time counted), counted_changes (the changes counted), resource_unit (the unit the return and the cost are stated in), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What stretch of work do you want to look back on?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-steps-followed

<!-- esoi-base: name=c688c9ff approach=4af5c722 purpose=6d2e1104 description=b5a1dbe6 measures_of_success=90d92c97 milestones=86ddb8fa limitations=6d8a4f8f parameters=ccc00b29 application_question=6d8ed2bb specializes=585c7005 milestones_sentence=a22e5a29 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure steps followed

**Approach:** Have each person apply the standard through its order of steps with one change made partway, and count the steps completed without asking what comes next and without omitting one silently, scoring an incorrect application as zero.

**Purpose:** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Description:** An order of steps helps only when whoever follows it knows the next step at every point and arrives at a correct application without help. Each person applies the standard through the order, with one change made partway, and the steps they complete without asking what comes next and without silently omitting one are counted, so an order that is short because it leaves out what the person needs does not look as good as one that carries them through.

**Measures of success:** The average share of steps completed over trials above that of the best available baseline order, and a second reader of the record counting the same steps completed.

**Milestones:**
- coverage-checked
  - **Sentence:** Every step of the order is either completed in a recorded trial or listed as not yet reached, and what counts as a silent omission is written so that two readers count the same ones.
- one-trial-followed
  - **Sentence:** One person applies the standard through the order with a change made partway, and the share of steps completed is recorded, zero if the application is not correct.
- thirty-trials-followed
  - **Sentence:** Thirty trials are followed in the same way and the average share is above that of the best available baseline order.
- people-confirm
  - **Sentence:** Five people who applied the standard say that the steps counted as completed are the steps they completed.

**Limitations:** A step completed is not a step done well: the quality of what each step produced is seen only in whether the whole application is correct. A simulated trial hesitates and omits differently from a person. An order with fewer steps has less to omit, which the metric could reward wrongly on work where a correct application comes easily. A correct application is judged by the form of what was specified and by one check of its metric, which is less than the intent owner judging it.

**Parameters:** step_order (the order of steps that is followed), midway_change (the change made partway), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What steps should people get through, and what might change on the way?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-solution-applicability

<!-- esoi-base: name=8a3a0dc2 approach=d7c550d3 purpose=a6e23fa9 description=96abfbb6 out_of_scope=aa7c4798 measures_of_success=d67ce36e milestones=4f747229 parameters=645dca3c inputs=f7c40cae outputs=7e4e0f4c specializes=585c7005 problem_ids=2f79f6c2 ideal_ids=6170bc12 milestones_sentence=3dee17e1 -->

> No implementation is selected yet.

> Inherited, and not written here: application question, knowledge, limitations, metrics from measure-by-perspective.

**Name:** Measure solution applicability

**Approach:** Judge how likely an existing solution, given a parameter to adapt it to the new context, does the job described, weighing shared problems first and then shared ideals.

**Purpose:** Tell those about to create something whether an existing solution could already do the job.

**Description:** The job is described mainly by a purpose, from the drafted fields of a new solution or from any job an implementer faces, such as a function to write, since every implementation is an intent even before it's specified as one. A candidate is applicable when it does the job as it is or with a parameter, so no new solution is needed. The candidate's own problems and ideals, in the intent that created it, are the main evidence beside its purpose; tags and similar words only suggest candidates. Each judgement gives a likelihood with a one-sentence reason and, where a parameter would adapt the candidate, that parameter. AI judges carry it out on enough samples for each tier, and judges that did not see each other's answers are compared to check the judgement itself.

**Out of scope:** Whether the job is worth doing.

**Measures of success:** How often its judgements match what a diverse panel would eventually agree on, and how often a solution it judged applicable turns out to serve the job when used.

**Milestones:**
- thirty-pairs-second-read
  - **Sentence:** Tier 4 of Second reading on 30 job and candidate pairs.

**Parameters:** judges (how many independent judges; one by default, two where the judgement itself is being checked)

**Inputs:** purpose (of the job), candidate (an existing solution, with the problems and ideals connected to it in the intent that created it), approach, problems, ideals (optional, of the job)

**Outputs:** likelihood (that the candidate can do the job), reason (one sentence), adapting_parameter (the candidate's parameters, by the names of its interface, and the values that would fit the job, if any would adapt it)

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-duplicate-solution](../../../SPECS.md#prob-duplicate-solution) (Duplicate solution)
- [prob-solution-misused](../../../SPECS.md#prob-solution-misused) (Solution misused)

**Ideal ids:**
- [ideal-declared-once](../../../SPECS.md#ideal-declared-once) (Leveraged structure)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Usage notes, Application question, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-count-against-target

<!-- esoi-base: name=e9be36fd approach=0a0094f5 purpose=1faa15a1 description=6d6f9728 out_of_scope=670e664d measures_of_success=4575fb88 milestones=fec458ff limitations=78eae7fd parameters=31542cd0 inputs=38cd484b outputs=e8a73e96 application_question=7c2cd107 specializes=585c7005 milestones_sentence=121d4c45 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure a count against a target

**Approach:** Count the occurrences of the counted thing within each period and compare the count with the target for that period.

**Purpose:** Ensures a person can see how far the occurrences they count have come toward the number they set for each period.

**Description:** Many goals are a number of times something is done or happens in a span of time, such as sessions held in a week or pages written in a month. The occurrences that fall within each period are counted and set beside the target the person chose, so progress is the same kind of number for any goal of this shape.

**Out of scope:** Whether the target is a good one, and the quality of each occurrence.

**Measures of success:** The count of each period and its share of the target, and in how many periods the target was reached.

**Milestones:**
- form-checked
  - **Sentence:** What counts as one occurrence and where each period begins and ends are written so that two counters give the same count from one record.
- owners-confirm
  - **Sentence:** Three people who set a count goal say the number shows what they meant by progress.

**Limitations:** It counts occurrences, not their quality, so many hasty occurrences can look like progress. It is only as accurate as the record of occurrences, and it cannot say whether the person's target was well chosen.

**Parameters:** counted_thing (what is counted as one occurrence), target (the number of occurrences the person aims for in one period), period (the span of time each count covers, such as a day, a week or a month)

**Inputs:** occurrences (each with the moment it happened)

**Outputs:** count (occurrences in the current period), progress (the count as a share of the target), periods_reached (how many finished periods reached the target)

**Application question:** What do you count, how many do you aim for, and over what period?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-success-share

<!-- esoi-base: name=cf611e9b approach=0e6a2efb purpose=65de69e2 description=f7e55845 out_of_scope=973d2d97 measures_of_success=f66c0b0e milestones=fec458ff limitations=a7fced21 parameters=03e89ac3 inputs=7bb4355c outputs=8a535dba application_question=8bb6fa7d specializes=585c7005 milestones_sentence=6404ccdc -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure the share of tries that turned out right

**Approach:** Divide the number of tries that turned out right, as the person defined it, by the number of tries counted.

**Purpose:** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Description:** Some goals are about getting better at something that is tried repeatedly, such as answering correctly, finishing a draft without a rework or keeping a calm tone. The tries that turned out right are divided by all the tries counted, so a person sees a rate that does not rise just because they tried more often.

**Out of scope:** Why a try went wrong, and whether trying more often is itself worth doing.

**Measures of success:** The share of counted tries that turned out right, with the number of tries it rests on shown beside it.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a try and as turning out right are written so that two readers mark the same tries as right from one record.
- owners-confirm
  - **Sentence:** Three people who track a rate of tries say the share matches how well they think they are doing.

**Limitations:** A share over few tries moves a great deal with one try, so it is shown with the number of tries. It depends on the person's own judgement of what turned out right and can drift if that judgement changes. It cannot tell an easy try from a hard one.

**Parameters:** right_outcome (what makes one try count as turned out right), period (the span of time whose tries are counted; optional, all recorded tries by default), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Inputs:** tries (each with whether it turned out right)

**Outputs:** share (tries that turned out right divided by tries counted), tries_counted (the number of tries the share rests on)

**Application question:** What counts as a try, and what makes one turn out right?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-daily-streak

<!-- esoi-base: name=2f502c18 approach=53152ab6 purpose=29cf4393 description=3661dd01 out_of_scope=f3a973fc measures_of_success=697ae747 milestones=fec458ff limitations=53c9e8f9 parameters=fc46de44 inputs=4de3367f outputs=249bab96 application_question=9fe955ce specializes=585c7005 milestones_sentence=5dbeb03f -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure days done in a row

**Approach:** Record each day as done or not done against the person's definition of done, and count the consecutive days done up to the latest day.

**Purpose:** Ensures a person can see how many days in a row they have done a daily practice.

**Description:** Some goals are a practice meant to happen every day, where what matters is not breaking the chain. Each day is recorded as done or not, and the run of consecutive days done is counted, so a person sees how long they have kept it up and how long they kept it up at best.

**Out of scope:** How well the practice was done on a day it counted, and whether the practice is worth doing.

**Measures of success:** The length of the current run of days done and of the longest run so far.

**Milestones:**
- form-checked
  - **Sentence:** What makes a day done and how rest days are skipped are written so that two counters give the same run from one record.
- owners-confirm
  - **Sentence:** Three people who keep a daily practice say the run length shows what they meant by keeping it up.

**Limitations:** It rewards never missing a day over doing the practice well, and one missed day resets the current run however long it was, which can discourage. It relies on the person recording each day honestly.

**Parameters:** done_definition (what makes a day count as done), rest_days (days that do not break the run, such as days the practice is not expected; optional, none by default)

**Inputs:** days (each with whether the practice was done)

**Outputs:** current_streak (consecutive days done up to the latest day), longest_streak (the longest run recorded)

**Application question:** What must happen for a day to count as done, and are there days that should not break the run?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-outcome-by-date

<!-- esoi-base: name=b479f9a9 approach=48111cf3 purpose=f3afb6dc description=6de0ad50 out_of_scope=57c3cab3 measures_of_success=e9572ffd milestones=fec458ff limitations=492dc78d parameters=eec51d62 inputs=1917636f outputs=4c91c095 application_question=1c8431d5 specializes=585c7005 milestones_sentence=0ff8843c -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure an outcome reached by a date

**Approach:** Record whether the named outcome is reached and when, and answer yes when it was reached on or before the deadline and no when the deadline has passed without it.

**Purpose:** Ensures a person can see whether a result they named was reached by the date they set.

**Description:** Some goals are a single result to reach by a set date, such as submitting an application or finishing a course. The result is either reached by the date or it is not, and the answer is recorded with when it was reached, so the goal is judged by one clear yes or no.

**Out of scope:** Progress toward the outcome before the deadline, and whether the deadline was a good one.

**Measures of success:** Whether the outcome was reached by the deadline, and how long before or after it the outcome was reached.

**Milestones:**
- form-checked
  - **Sentence:** What counts as reached and the deadline's moment are written so that two readers give the same answer from one record.
- owners-confirm
  - **Sentence:** Three people who set a date goal say the yes or no is what they meant by success.

**Limitations:** It says nothing about progress until the answer is known, and a yes or no hides how near a miss was. It depends on the person stating clearly what reaching the outcome means.

**Parameters:** outcome (the result that must be reached, in words that say when it counts as reached), deadline (the date by which it must be reached)

**Inputs:** evidence (what shows the outcome was reached, with the date)

**Outputs:** reached (yes or no by the deadline), reached_on (the date the outcome was reached, if it was)

**Application question:** What result must be reached, and by what date?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-field-rating

<!-- esoi-base: name=3f16a324 approach=7895660d purpose=7e17ad11 description=c4e6e687 out_of_scope=d450a719 measures_of_success=2daa01fa milestones=770d1bba limitations=0d3223b7 parameters=d0488197 inputs=310b6af0 outputs=4835aa4d application_question=55d409f0 specializes=585c7005 milestones_sentence=921bf471 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Rate a field against its definition

**Approach:** Take the field's definition (its question, its parts, its "What it's not"). For each part, give the likelihood that the value meets it as a probability, calibrated on labelled values. Give a question, in the field's own words, for each part that fails.

**Purpose:** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

**Description:** A field's definition says what a good value is: its question, its parts and its "What it's not". A value is rated against that definition part by part, so a reader sees which part is met, how likely, and what to ask for where one is not, in the field's own words. The likelihood of each part is calibrated on labelled values, so a line read from the labelled cases can say when a rating is sufficient.

**Out of scope:** Whether the definition itself is a good one, and how a failing value should be rewritten beyond the question asked.

**Measures of success:** The share of labelled values whose verdict equals the label (labelled-answer-check), and the Brier score or calibration of the likelihoods against the labels.

**Milestones:**
- form-checked
  - **Sentence:** What counts as a part of a definition and as a failing part is written so that two raters name the same parts for one field and value.
- labelled-values-checked
  - **Sentence:** On labelled values for one field, the verdict equals the label for most values and the likelihoods are calibrated against the labels.

**Limitations:** A rating is only as good as its labelled cases. A line read from a few cases moves with them. A score is not a probability until it is calibrated against labels.

**Parameters:** sufficient_line (the line at which a rating counts as sufficient, read from labelled cases), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Inputs:** field_definition (the field's question, its parts and its "What it's not"), value (what is rated)

**Outputs:** part_likelihoods (the likelihood that the value meets each part), verdict (sufficient or not, from the overall rating and the line), questions (one for each failing part, in the field's own words)

**Application question:** How good does something written have to be before you'd leave it as it is?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-perspective-coverage

<!-- esoi-base: name=5bbcf091 approach=0700f7bf purpose=31b2fa68 description=a6bf4b07 out_of_scope=1d00fb99 measures_of_success=1fbef82d milestones=fec458ff limitations=59a8b0e6 knowledge=c27b953f parameters=9025eb7a inputs=4864c613 outputs=1107819d usage_notes=c3013058 application_question=51068ae3 specializes=585c7005 problem_ids=6f893b60 ideal_ids=7260319a interface_name=b81d83dd implementations=e5102729 selected=e5102729 milestones_sentence=f55c8867 -->

> Chosen now: [Every Kind on Two Lists](#measure-perspective-coverageevery-kind-on-two-lists) (it is the one selected).

> Inherited, and not written here: metrics from measure-by-perspective.

**Name:** Measure perspective coverage

**Approach:** List the kinds of use and the kinds of perspective, and have someone who hasn't seen the lists make their own, to find what is missing. Hear the kind heard least until every kind was heard. An argument for a better option is answered when that option is compared with the others, or when evidence shows it wrong.

**Purpose:** Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.

**Description:** A set of specifications, a metric or a result reflects the positions of those who made it unless the positions that bear on it are looked for. So two lists are made before anyone is heard, the kinds of use it has and the kinds of perspective that would judge it differently. Each perspective is asked whether it would argue that there is a better option than all the existing alternatives, justified by data or evidence that has not been proven wrong. What is shown is the share of both lists that was heard, what is missing, and each argument nobody has answered yet, so a missing position is visible and not a hidden bias.

**Out of scope:** Whether a perspective's view is right, and how much weight each perspective carries, which the weighing decides.

**Measures of success:** The share of the problems that several real users meet which the perspectives heard had already named, and the share of better options found later that one of them had argued for.

**Milestones:**
- form-checked
  - **Sentence:** The perspectives listed and what counts as contributing or named as missing are written so that two readers mark the same perspectives from one subject.
- owners-confirm
  - **Sentence:** Three people who review a subject say the share shows which positions it still lacks.

**Limitations:** A kind that neither list maker thought of is seen only when a voice fits none of the kinds. It sees that a perspective was heard and not how well, and perspectives taken by one model share its blind spots.

**Knowledge:**
- Perspectives become a measure through the interpretive framework: the weighing solution's Apply philosophy path decides which perspectives and differences count as known and turns them into structure and shares, so this measure traces from a perspective, to the interpretive framework, to this share. The weighing decisions are not changed here. *(assumption; person:Joshua Mathias, 2026-12-18, in chat, decided how perspectives enter ESOI (through metrics, not as a step).)* <!-- k-measure-perspective-coverage-1 -->
- Review from other perspectives: read the specifications as the people served, the people who maintain the work, a critic looking for risk, and someone a year from now. Add the problems, ideals and cases they would add. Read each solution's implementation list for purpose and specificity: arms that do different jobs mean a mis-defined solution. Check each against its siblings for overlap and for who owns what it excludes. *(assumption; The author's steps (steps.md), step 15; carried here as this measure's guidance and not as a step of its own.)* <!-- k-measure-perspective-coverage-2 -->
- The tiers already formalize applying diverse perspectives. What was missing is a formal way to know that the perspectives are systematically comprehensive, for all relevant types of use cases and contexts, and for all relevant types of perspectives. The question to each is: would this perspective argue that there's a better option compared to all the existing alternatives, justified by data or evidence that hasn't yet been proven wrong? *(perspective; owner:2027-01-01)* <!-- k-measure-perspective-coverage-3 -->
- 78 people of 13 kinds, all played by AI, tried one project and reported 429 findings, which one AI grouped into 271 distinct ones. Of the 71 that at least two of them met, 10 people chosen at random had named 33%, 20 had 55%, 30 had 72% and 48 had 91%. 35 people from four fields of expertise only (technical, business, science, philosophy) had named 75%, and 35 at random 78%. Spreading people evenly over the 13 kinds, or going where the most was new, found no more than choosing at random. After all 78, 48% of the next findings would still be new. *(evidence; The reviews of evaluation/components/would_they_use_it (reviews.json), analysed on 2027-01-01. One reader grouped the findings, and the people looked at different versions of the project.)* <!-- k-measure-perspective-coverage-4 -->

**Parameters:**
- uses (the kinds of use the subject has)
- perspectives (the kinds of perspective that would judge it differently, such as the people served, the people who maintain the work, experts of each field it touches, someone new to it, a critic looking for risk and someone a year from now)
- new_enough (optional: the chance that the next finding is a new one, at or below which enough was heard)
- second_look (the kinds of use and of perspective named by someone who hadn't seen the lists, by the lists' names where they mean the same; without it nothing is complete)

**Inputs:** heard (each perspective: who, its kind, the kinds of use it spoke for, what it found, and the better option it argues for with its evidence and how it was answered)

**Outputs:**
- share (kinds heard divided by kinds listed)
- missing_uses and missing_kinds (the kinds nobody was heard from)
- unlisted (kinds the second look named that the lists lack)
- fits_nowhere (who fitted none of the kinds)
- standing (each argument for a better option that is not answered)
- chance_of_new (how likely the next finding is one nobody brought yet)
- complete, why and next_kind (whether it is complete for these lists, why not, and whom to hear next)

**Usage notes:** Who is heard is the caller's choice: a list by hand, real people, or a system that searches a space of meanings. Begin with one of each kind, and always list those new to the subject as a kind, also where the other kinds are fields of expertise. How many: in the one project this was studied in, with 78 people played by AI, 30 of them had named seven in ten of the problems that at least two met, and 48 nine in ten. Don't wait until nobody brings anything new: after all 78, about half of what came next still was.

**Application question:** What do you want to be sure about, and whose points of view matter for it?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-perspectives-unrecorded](metric_refinement/measurement-quality/SPECS.md#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids:**
- [ideal-whole-evidence](metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence) (Whole evidence in context)

**Interface name:** PerspectiveCoverageMeasuring

**Implementations:**
- [every-kind-on-two-lists](#measure-perspective-coverageevery-kind-on-two-lists) (Every Kind on Two Lists)

**Selected:** [every-kind-on-two-lists](#measure-perspective-coverageevery-kind-on-two-lists) (Every Kind on Two Lists)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Metric ids, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-structure-completeness

<!-- esoi-base: name=cc47ade4 approach=71c79f4d purpose=b095e595 description=41aa71cd out_of_scope=6540afca measures_of_success=e046a3ad milestones=c82f26c2 limitations=a02b3293 parameters=c18fc534 application_question=3233a416 specializes=54ae9b14 milestones_sentence=da270e68 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective; tags from measure-by-agent-trial.

**Name:** Measure structure completeness

**Approach:** Have an agent that has only the repository walk each scenario through the structure with its real next command and specifications, and count the scenarios in which every step has a named handler and nothing is ambiguous or contradictory.

**Purpose:** Ensures everything people can do through a structure has a named handler at every step, with nothing ambiguous or contradictory.

**Description:** A structure is complete only when everything people can do through it has a place that handles it. A held-out set of scenarios, the owner's definition of everything people can do, is walked step by step by an agent that knows nothing but the repository's own specifications and its next command, and a scenario passes only when every step has a named handler, nothing is ambiguous and nothing contradicts, so a gap is found by a walk and not by a person who already knows where to look.

**Out of scope:** Whether a handler does its work well, and whether the scenarios cover everything people will do.

**Measures of success:** The share of scenarios that pass, with each failure naming the step, the document section, the missing handler and a suggested fix, and a second blind walker agreeing with the first on the verdict of a sample of scenarios.

**Milestones:**
- walks-defined
  - **Sentence:** Every scenario states what a pass requires and the walk is given to an agent as one self-contained brief.
- one-scenario-walked
  - **Sentence:** One scenario is walked by an agent through the real next command and its trial result is stored in the fixed schema.
- all-scenarios-walked
  - **Sentence:** Every scenario is walked and the share that pass is recorded.
- second-walker-agrees
  - **Sentence:** A second agent on a different model walks a sample and agrees with the first on the verdicts.

**Limitations:** It sees only the scenarios someone thought to define, so a gap no scenario reaches is not seen. A step marked proposed or not built counts as addressed when what the person sees is fully specified, so it can pass a structure whose handlers do not yet exist. A walking agent reads differently from a person, and one agent's verdict on an ambiguity may differ from another's.

**Parameters:** scenarios (what defines everything people can do), flows (the flow each is walked through), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** Which scenarios define everything people can do, and which flow is each walked through?

**Specializes:** measure-by-agent-trial

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-by-agent-trial

<!-- esoi-base: name=bdf935fa approach=53612b6c purpose=c9d65ba4 description=dc4a940a measures_of_success=9e69f798 milestones=e3a7194b limitations=cf739134 tags=e6920423 parameters=9f3b0911 application_question=cbbef356 specializes=585c7005 milestones_sentence=735187fd perspective=5ff941e0 holder=32e83e92 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure by an agent trial

**Approach:** Print one self-contained brief for the agent, have it submit its result in a fixed form, reject a malformed result with how to fix it, and score the stored results.

**Purpose:** Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated.

**Description:** Some measures are trials that an AI agent can carry out alone: it is given one brief, does the work with the real commands, and submits a result in a fixed form that is checked before it is kept. A measure of this class names the commands, the result form and the pass rule, so any agent is handed the same work and any result is read the same way.

**Measures of success:** The share of trials an agent completed with a valid result.

**Milestones:**
- brief-printed
  - **Sentence:** One command prints a self-contained brief for the agent: the purpose, the pass rule, the case and the exact commands.
- result-validated
  - **Sentence:** A submitted result in the fixed form is kept, and a malformed one is rejected with how to fix it.
- results-scored
  - **Sentence:** The stored results are scored like any other arm's, so the leaderboard and the cascade read them.

**Limitations:** It covers trials an agent can do from the repository alone; a trial that needs a person's own situation is of another class.

**Tags:** [{"tag": "judged-each-time", "risk_ids": ["prob-known-risk-met-unaware"]}]

**Parameters:** trial (what is handed to the agent), result_form (the form in which it returns its result), pass_rule (what makes one result a pass), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** What should an AI be able to do here on its own, and how will you tell that it did?

**Specializes:** measure-by-perspective

**Perspective:** blind-walker

**Holder:** ai

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-by-perspective

<!-- esoi-base: name=7533d985 approach=e9813b2d purpose=745e45e9 description=1970a6b3 measures_of_success=80b67179 milestones=a4372b3d limitations=f197479f knowledge=4fe2accb parameters=b1672d0c application_question=9a7241c8 metric_ids=20132675 authoritative_metric_id=20132675 milestones_sentence=5402958d perspective=3c1a5654 holder=5694d08a -->

> No implementation is selected yet.

**Name:** Measure from a perspective

**Approach:** Carry the perspective and the holder as optional parameters of the class, each resolved from the tier that places the solution, then the classes the solution specializes, then the default of this class.

**Purpose:** Ensures everyone who applies a measuring solution is told from which perspective and by whom.

**Description:** Every measuring solution is applied from some perspective and held by someone. The perspective is what the measure is applied from: nothing at all for code that needs no one, an actor of a solution, the intent owner, a named person or rep, or a domain expert. The holder is who applies it: code, an AI or a human, each optionally named. This class is the parent that all measuring solutions specialize. It carries two optional parameters, perspective and holder, with a few documented defaults for kinds of metric, so a tier that places a solution can state either and a class below can set the defaults for its kind of measure.

**Measures of success:** How often a measuring solution scores the better of two higher, for what it is there to compare. The share of acts that name the perspective they are carried out from and who holds them.

**Milestones:**
- perspective-named
  - **Sentence:** Every act that `esoi next` returns for a tier names the perspective and the holder and, when one is named, who.

**Limitations:** It names the perspective and the holder and does not check that they were as named; the submission of a trial may state the holder that actually did it.

**Knowledge:**
- The actor serves as someone responsible for improving results on a metric, so the actor's focus is on measurable results; an actor is one perspective a metric can be applied from. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-7 -->
- Both the owner's perspective and the actor's involve creativity, but they are a different type of focus: the owner's is on what is wanted, the actor's on what moves a measure. *(perspective; Joshua, 2026-12-19)* <!-- k-understand-next-focus-8 -->

**Parameters:**
- perspective (the perspective the measuring solution is applied from, written kind or kind:name, for example blind-walker or domain-expert:a-named-person; the kind list is open and the name optional; automated, which needs no one, by default)
- holder (who applies the measuring solution, written ai, human or code, each optionally followed by :name, for example ai:haiku or human:a-named-person; the list is open; code by default)

**Application question:** Through whose eyes should this be judged, and who does the judging?

**Metric ids:**
- [metric-measure-by-perspective](#metric-for-measure-from-a-perspective)

**Authoritative metric id:** [metric-measure-by-perspective](#metric-for-measure-from-a-perspective)

**Perspective:** automated

**Holder:** code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Tags, Inputs, Outputs, Effects, Usage notes, Specializes, Problem ids, Ideal ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### compare-with-alternatives

<!-- esoi-base: name=451d181c approach=d9a40c90 purpose=d6a2cb3b description=a5fe4f67 out_of_scope=498ecc58 measures_of_success=3a7eb481 milestones=9b09c8f3 limitations=9c6de945 parameters=07e5253d application_question=8d9d906c specializes=585c7005 problem_ids=2371ee41 ideal_ids=4a4d2e68 milestones_sentence=0a52acfc perspective=3c1a5654 holder=5694d08a -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Compare with alternatives

**Approach:** Write the protocol first: question, alternatives, tasks, one deciding measure, analysis and limits. Try the setup on tasks that are never counted, freeze what is measured, run every alternative on the same tasks, analyse as written, have reviewers who weren't involved look for faults, and publish a report and one chart.

**Purpose:** Ensures people deciding whether to use something can see what it does better or worse than their alternatives, on work like theirs.

**Description:** People deciding whether to use something ask what it does better than what they would use otherwise, on a task like theirs. So a whole project, or any solution, is set beside its real alternatives, the one people use now and the strongest simple one among them, on a benchmark others made and trust where there is one. The question, the measure, the analysis and what would count as no effect are written down before the result can be known, and the result is shown where people first meet the project, whichever way it went.

**Out of scope:** Choosing between implementations inside a solution day to day, which the solution's own metric does; finding what puts people off, which is `ask-skeptics-to-try-it`.

**Measures of success:** The share of readers from the intended audience who, after a minute with the chart and its summary, state the result correctly and say that the tasks resemble theirs; and whether a repetition by others gives an effect inside the interval reported.

**Milestones:**
- protocol-first
  - **Sentence:** The protocol is written, dated and hashed before any counted run.
- alternatives-run
  - **Sentence:** Every alternative has done every counted task under the same conditions, and no run is left out without being named.
- report-reviewed
  - **Sentence:** Reviewers who took no part have looked for faults, and each remark is answered in the report or changes it.
- repeated-by-others
  - **Sentence:** Someone else repeats it from what is published and finds an effect inside the reported interval.

**Limitations:** A benchmark is a stand-in for the reader's own work. An alternative is only as strong as the one who set it up, and a project's own author has reason to set it up weakly, so the setup is published.

**Parameters:**
- containing_solution (the project or solution whose worth is in question)
- research_question (one sentence, fixed before any counted run: when WHO work on KIND OF TASK over HOW LONG, does SOLUTION lead to better OUTCOME than ALTERNATIVES?)
- hypotheses (what is expected if the solution does what it is for, each with the measure that could show it wrong; one is the main one)
- audience (who decides whether to use it)
- alternatives (what they would use otherwise: at least the usual way, and the strongest simple alternative)
- benchmark (the tasks, preferably made by others, and why they resemble the audience's work)
- deciding_measure (the one number that decides, and the difference that would matter to them)
- held_constant (what is the same for every alternative, such as the model and the harness)

**Application question:** Who is deciding whether to use this, and what would they use otherwise?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

**Perspective:** automated

**Holder:** code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### ask-skeptics-to-try-it

<!-- esoi-base: name=14c52b5d approach=2a199279 purpose=38c41093 description=4dfcda91 out_of_scope=397ae1fe measures_of_success=03df2a06 milestones=d31925ff limitations=2de372e9 parameters=faee3a4d application_question=2b13f4f8 specializes=54ae9b14 problem_ids=2371ee41 ideal_ids=4a4d2e68 milestones_sentence=f47e5a00 perspective=e5624e31 holder=32e83e92 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective; tags from measure-by-agent-trial.

**Name:** Ask skeptics to try it

**Approach:** Choose perspectives that differ in expertise, need and patience, including people who won't understand it. Draw them at random, and write each one's task before they start. Give each a copy of its own and no word of what others said, and hide known faults in the copies of a few who don't count, to see whether faults are noticed. Ask three, then ten, then thirty, then a hundred, and go back after a miss with everything fixed and with new people.

**Purpose:** Ensures what would stop people from using a project is found and solved before they meet it.

**Description:** Before real people meet a project, others try it as they would: each with a real task of their own, a usual way they are content with, a doubt, and an AI that can read and run everything. Each does their task as far as they really would and tells the author what they noticed, with what they did and what happened. Judges who don't know the project weigh each finding, and the project fails with a person who met a flaw that clearly makes it look careless or unreliable. What they find is fixed where the owner would have changed it, had they thought of it, and checked before the next round. Whether they would use it is a second number, asked afterwards.

**Out of scope:** Showing that a project does better than an alternative, which is `compare-with-alternatives`.

**Measures of success:** The share of issues that stop real newcomers in their first hour that a round had already found, and the agreement of the skeptics' decision with that of real people like them.

**Milestones:**
- bar-set-first
  - **Sentence:** The rule, the numbers, the perspectives and the tasks are written before anyone looks.
- dozen-asked
  - **Sentence:** Three and then ten have tried it, and it failed with no more of them than the bar allows.
- thirty-asked
  - **Sentence:** Thirty have tried one version in one run.
- hundred-asked
  - **Sentence:** A hundred have, the thirty among them.
- people-asked
  - **Sentence:** Real people like them have decided, and their decision is compared with the skeptics'.

**Limitations:** AI taking a perspective decides what someone would do and not what they did, and those of one model family share blind spots, so a hundred of them are not a hundred people. Improving after each round makes later rounds easier for the same perspectives.

**Parameters:**
- containing_solution (the project or solution they try)
- perspectives (who, their case, usual way and doubt)
- failing (which flaw makes the project fail with a person, who weighs it, and what excuses it)
- bar (how many people of each round it must not fail with, set before anyone looks)

**Application question:** Who would be hardest to convince, and what would they try first?

**Specializes:** measure-by-agent-trial

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

**Perspective:** skeptic

**Holder:** ai

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-scientific-utility

<!-- esoi-base: name=dce5fa60 approach=cf386b52 purpose=2ee5e123 description=64a40bbc out_of_scope=0754610f measures_of_success=06e5d814 milestones=956174e3 limitations=b63d9e33 inputs=0d0b3da1 outputs=057e39dd usage_notes=c604e97a application_question=8743023b specializes=585c7005 problem_ids=8b518aa4 ideal_ids=624188dc milestones_sentence=82271c6a -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics, parameters from measure-by-perspective.

**Name:** Measure scientific utility

**Approach:** Score each tested law by how likely it is to hold in the next case it speaks about, times how much it says, then weigh the average by how much of what was observed the theory accounts for.

**Purpose:** Tell which theory explains the cases best.

**Description:** A theory is useful when it says something definite and keeps holding. Each law that a case has tested is scored for how likely it is to hold in the next case it speaks about, times how much it says. The average over those laws is multiplied by the share of the observations that the theory accounts for, so a theory gains nothing from a bold law that no case has tested, or from leaving out what it can't explain.

**Out of scope:** Whether the phenomenon matters, and what to do about it.

**Measures of success:** How often the theory that scored higher also holds better in cases that became known later.

**Milestones:**
- hundred-theories-compared
  - **Sentence:** In each of a hundred cases that cover the kinds of explanation, the better theory scores higher.

**Limitations:** It sees only the observations given. A theory that no case has tested yet has no score, even if it is right.

**Inputs:** theory (its laws), observations (cases the theory was not made from, each with how reliable it is, from 0 to 1)

**Outputs:** score (from 0 to 1), weakest_law (the law that lowers the score most), untested_laws (the predictions still to test)

**Usage notes:** A law speaks about a case in which the cause it names is present or changes. How likely it is to hold is the share of those cases that agree with it, each counted as much as it is reliable. A law is read as a tendency unless it says always, every, only or never, and one contradiction of reliability 0.8 or more brings a law that says so to 0. How much a law says is 0 when it rules nothing out, 0.5 when it gives a direction or a category, and 1 when it also gives how much, so that a number could be wrong. An observation is accounted for when a law speaks about it and agrees with it, and counts as much as it is reliable. A law that no case speaks about is left out and listed as a prediction still to test, so it neither helps nor harms. A theory with no tested law has no score yet. That one thing has no effect on another can count against a theory, and explains nothing itself.

**Application question:** What could explain this, and what have you seen that those explanations were not made from?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-worth-known-only-afterwards](#prob-worth-known-only-afterwards) (Worth known only afterwards)

**Ideal ids:**
- [ideal-every-step-has-its-reason](../../../structure/reach_an_intended_state/theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Parameters, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-fit-with-theory

<!-- esoi-base: name=6a92f7d0 approach=28d5b406 purpose=7981aae6 description=45e74ae2 out_of_scope=c7704966 measures_of_success=f552b02e milestones=b985bb3e limitations=69f06a38 parameters=ff5e4a69 inputs=60db30fd outputs=1381baad usage_notes=ee17ffea application_question=092bb1c1 specializes=585c7005 problem_ids=8b518aa4 ideal_ids=624188dc milestones_sentence=625a53d3 -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge, metrics from measure-by-perspective.

**Name:** Measure fit with theory

**Approach:** For each law, rate how far all the parts of the strategy together move the cause it names, then average over the laws by the strength each one states.

**Purpose:** Show how fully a strategy acts on the causes its theory names, and where it is weakest.

**Description:** Before a strategy has results, the theory it rests on already says what it should act on. Each law is read as a question: which part of the strategy moves the cause this law names, and how far? What no part moves is where the strategy is weakest, and a part that moves no cause of the theory is either not needed or shows what the theory has missed.

**Out of scope:** Whether the theory is right, which Measure scientific utility tells, and whether the strategy worked, which only results tell.

**Measures of success:** How often the strategy that scored higher reached its intended state more often.

**Milestones:**
- hundred-strategies-read
  - **Sentence:** In each of a hundred cases, the law served least and the parts no law explains are the ones an expert names.

**Limitations:** A full fit with a weak theory says little, so the theory's scientific utility is stated beside the score.

**Parameters:** theory (the laws the strategy is read against)

**Inputs:** strategy (its solutions, or what a person does)

**Outputs:** score (from 0 to 1), weakest_law (the law served least; of several, the one that states the strongest relationship), unexplained_solutions (the parts that move no cause any law names), harmful_solutions (the parts that move a cause the wrong way)

**Usage notes:** Rate each law 0 when nothing moves its cause, the parts cancel out or they move it the wrong way, 0.5 when they move it but not enough for the intended state, and 1 when they move it enough. The score is never above that of a cause the theory calls necessary. A law that the owner has marked as served elsewhere is left out and listed, and a part that moves only its cause is still explained. A part that moves a cause the wrong way is listed as harmful, not as unexplained.

**Application question:** What do you do that acts on this cause, and how fully does it?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-worth-known-only-afterwards](#prob-worth-known-only-afterwards) (Worth known only afterwards)

**Ideal ids:**
- [ideal-every-step-has-its-reason](../../../structure/reach_an_intended_state/theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### measure-idea-quality

<!-- esoi-base: name=a354b8ea approach=5eb2e2b7 purpose=65392f95 description=3964efcb out_of_scope=55cb33b4 measures_of_success=8f8ccced milestones=2e047f74 limitations=ddcabc76 knowledge=85127f0a usage_notes=58e59fa9 application_question=3c7ab5db specializes=585c7005 problem_ids=2371ee41 ideal_ids=4a4d2e68 milestones_sentence=8054e094 perspective=98fa8fc1 holder=32e83e92 -->

> No implementation is selected yet.

> Inherited, and not written here: metrics, parameters from measure-by-perspective.

**Name:** Measure idea quality

**Approach:** Put the alternatives side by side, look for one that nobody has proposed yet, and rate each from its specification with a level and a reason.

**Purpose:** Ensures effort goes into the alternatives most worth trying.

**Description:** Tier 1, before anything is built. Every alternative that could be implemented or used is put side by side, what people do today and doing nothing among them, and each is rated on how likely it would achieve the purpose, solve each problem and bring about each ideal. It costs minutes, so an idea that isn't worth trying is found before anyone has worked on it.

**Out of scope:** Whether what is built matches the idea, and how it does in use.

**Measures of success:** How often the alternative rated highest before anything was built is still the best once two or more of them have been tried.

**Milestones:**
- alternatives-first
  - **Sentence:** Every rating in one project was made with at least three alternatives side by side, doing nothing among them.
- rated-best-is-best
  - **Sentence:** Of 30 choices where two or more alternatives were tried later, the one rated highest here was the best in at least 20.

**Limitations:** A well described idea is rated higher than a good one described badly.

**Knowledge:**
- ESOI can have a solution for every defined tier, the final one included, which provides defaults and guidance. Tier 1: consider which alternatives to implement or use; is it worth trying? Tier 2: critical thinking; is the implementation itself high quality? Tier 3: testing on the solution interface; does it work for its primary use case? *(perspective; owner:2027-01-01)* <!-- k-tier-solutions-1 -->

**Usage notes:** Start with Explore alternatives when fewer than three are known, and with the first-tier questions of ESOI for the rating. For a choice of approach use the scale of Choose approaches by likelihood. The intent owner's explicit choice stands until a higher tier says otherwise. Defaults of a stage that applies it: tier 1, a rating on ESOI's default scale, by an AI acting as the intent owner. What the stage writes itself wins.

**Application question:** Is it worth trying?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

**Perspective:** intent-owner

**Holder:** ai

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Inputs, Outputs, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-artifact-quality

<!-- esoi-base: name=882ea491 approach=00bbbcd8 purpose=6a2d103a description=57a0d548 out_of_scope=63bddcbe measures_of_success=324619f4 milestones=95fc6986 limitations=738b1030 knowledge=85127f0a usage_notes=75bb709c application_question=c5189f73 specializes=585c7005 problem_ids=2371ee41 ideal_ids=4a4d2e68 milestones_sentence=f924ffae perspective=db113508 holder=32e83e92 -->

> No implementation is selected yet.

> Inherited, and not written here: metrics, parameters from measure-by-perspective.

**Name:** Measure artifact quality

**Approach:** Run every free check that applies, then read the artifact against its specification as its strongest critic would, and answer each objection with evidence or a change.

**Purpose:** Ensures an implementation is good work in itself before anyone relies on it.

**Description:** Tier 2, on what was built, before it is used. Critical thinking decides it: what the artifact claims is held against evidence and against the perspectives most likely to disagree, and every free check that applies has run, such as a test, a syntax check or a policy. It finds work that is careless, incomplete or beside its specification while mending it is still cheap.

**Out of scope:** Whether the idea was worth building, and whether it works for someone.

**Measures of success:** The share of faults found later in use that could have been seen in the artifact and were named here.

**Milestones:**
- critic-answered
  - **Sentence:** For one artifact, every objection of a critic who didn't make it is answered with evidence or a change.
- little-slips-through
  - **Sentence:** Of 30 faults found in use that the artifact showed, at least 24 had been named here.

**Limitations:** Good work can still be of no use to anyone, which only trying it shows.

**Knowledge:**
- ESOI can have a solution for every defined tier, the final one included, which provides defaults and guidance. Tier 1: consider which alternatives to implement or use; is it worth trying? Tier 2: critical thinking; is the implementation itself high quality? Tier 3: testing on the solution interface; does it work for its primary use case? *(perspective; owner:2027-01-01)* <!-- k-tier-solutions-1 -->

**Usage notes:** ESOI's measures for this: the critical-thinking scale for a judgement, Measure change quality for a change, Measure structure fit for where it belongs, Measure screen quality for a screen, Rate a field against its definition for a specification. Defaults of a stage that applies it: tier 2, every case, at no cost, and each has to pass; from the perspective of a critic. What the stage writes itself wins.

**Application question:** Is the implementation itself high quality?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

**Perspective:** critic

**Holder:** ai

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Inputs, Outputs, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-primary-use

<!-- esoi-base: name=f591a32e approach=a690b949 purpose=aedcf684 description=d1580dfd out_of_scope=9159ac2b measures_of_success=1922dda1 milestones=7d7ddfbd limitations=4c02b0c3 knowledge=85127f0a usage_notes=47cacbde application_question=d211b68c specializes=585c7005 problem_ids=2371ee41 ideal_ids=4a4d2e68 milestones_sentence=ec47cdeb perspective=715f82d2 holder=32e83e92 -->

> No implementation is selected yet.

> Inherited, and not written here: metrics, parameters from measure-by-perspective.

**Name:** Measure primary use

**Approach:** Take the most typical use, go through the interface alone from start to finish, and judge the result by what the user came for.

**Purpose:** Ensures a solution does the job it exists for.

**Description:** Tier 3, the happy path. The solution is used through its interface, as the person or program it is mainly for would use it, from start to finish, with nothing replaced that matters to its purpose. One real case shows what no reading of the artifact does: whether the parts work together and the result is what was wanted.

**Out of scope:** Unusual uses and people, which the next tiers bring.

**Measures of success:** How often a solution that passed here does its main job for the next person who uses it that way.

**Milestones:**
- one-use-through
  - **Sentence:** One typical user reached what they came for through the interface alone.
- next-users-too
  - **Sentence:** Of 30 solutions passed here, at least 27 did their main job for the next typical user as well.

**Limitations:** One case that works says little about the others.

**Knowledge:**
- ESOI can have a solution for every defined tier, the final one included, which provides defaults and guidance. Tier 1: consider which alternatives to implement or use; is it worth trying? Tier 2: critical thinking; is the implementation itself high quality? Tier 3: testing on the solution interface; does it work for its primary use case? *(perspective; owner:2027-01-01)* <!-- k-tier-solutions-1 -->

**Usage notes:** Use the interface and not what is behind it, so the case holds for every implementation. A simulated user counts as real; a simulated part of the solution does not. Measure by an agent trial hands the case to an AI. Defaults of a stage that applies it: tier 3, one real case, which has to pass; from the perspective of an end user, taken by an AI. What the stage writes itself wins.

**Application question:** Does it work for its primary use case?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

**Perspective:** end-user

**Holder:** ai

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Inputs, Outputs, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-diverse-perspectives

<!-- esoi-base: name=db9580a8 approach=bf5b7713 purpose=e6d9e7d7 description=d09d219f out_of_scope=792be469 measures_of_success=407caae2 milestones=4a59c10a limitations=8d74e2b6 knowledge=5bc2ab1b usage_notes=68a5b287 application_question=aab48179 specializes=585c7005 problem_ids=30084d6c ideal_ids=f6c561ad milestones_sentence=137dac3e perspective=db2a3069 holder=32e83e92 -->

> No implementation is selected yet.

> Inherited, and not written here: metrics, parameters from measure-by-perspective.

**Name:** Measure diverse perspectives

**Approach:** List the kinds of use and the kinds of perspective, take at least one case of each kind, and spread the rest evenly over them.

**Purpose:** Ensures a solution serves people and situations that differ from those its author had in mind.

**Description:** Tier 4. Thirty cases that differ as much as the users and their situations do, or the edge cases of something that always answers the same way. They are chosen to differ and not at random, so that few cases find most of what goes wrong.

**Out of scope:** Every relevant kind, which the next tier covers.

**Measures of success:** The share of the problems that several real users meet which these cases had already shown.

**Milestones:**
- kinds-listed-first
  - **Sentence:** The kinds of use and of perspective were listed before the thirty cases were chosen, and each has a case.
- shows-what-users-meet
  - **Sentence:** Of the problems that at least two real users of a solution met, at least seven in ten had been shown here.

**Limitations:** Thirty cases can miss a rare kind altogether, and thirty simulated by one model share its blind spots.

**Knowledge:**
- ESOI can have a solution for every defined tier, the final one included, which provides defaults and guidance. Tier 1: consider which alternatives to implement or use; is it worth trying? Tier 2: critical thinking; is the implementation itself high quality? Tier 3: testing on the solution interface; does it work for its primary use case? *(perspective; owner:2027-01-01)* <!-- k-tier-solutions-1 -->
- The tiers already formalize applying diverse perspectives. What was missing is a formal way to know that the perspectives are systematically comprehensive, for all relevant types of use cases and contexts, and for all relevant types of perspectives. The question to each is: would this perspective argue that there's a better option compared to all the existing alternatives, justified by data or evidence that hasn't yet been proven wrong? *(perspective; owner:2027-01-01)* <!-- k-measure-perspective-coverage-3 -->
- 78 people of 13 kinds, all played by AI, tried one project and reported 429 findings, which one AI grouped into 271 distinct ones. Of the 71 that at least two of them met, 10 people chosen at random had named 33%, 20 had 55%, 30 had 72% and 48 had 91%. 35 people from four fields of expertise only (technical, business, science, philosophy) had named 75%, and 35 at random 78%. Spreading people evenly over the 13 kinds, or going where the most was new, found no more than choosing at random. After all 78, 48% of the next findings would still be new. *(evidence; The reviews of evaluation/components/would_they_use_it (reviews.json), analysed on 2027-01-01. One reader grouped the findings, and the people looked at different versions of the project.)* <!-- k-measure-perspective-coverage-4 -->

**Usage notes:** Measure perspective coverage says which kinds are missing and which to take next. Ask skeptics to try it applies this to a whole project. Defaults of a stage that applies it: tier 4, 30 real cases, of which 90% have to pass. What the stage writes itself wins.

**Application question:** Does it hold for people and situations that differ?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)
- [prob-perspectives-unrecorded](metric_refinement/measurement-quality/SPECS.md#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)
- [ideal-whole-evidence](metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence) (Whole evidence in context)

**Perspective:** diverse

**Holder:** ai

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Inputs, Outputs, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-comprehensive-perspectives

<!-- esoi-base: name=aa6a135d approach=92da75c0 purpose=469efba2 description=b0bb0b91 out_of_scope=932c2881 measures_of_success=2accf5e5 milestones=b2768fbb limitations=a8745292 knowledge=5bc2ab1b usage_notes=25d64379 application_question=5bec82b8 specializes=585c7005 problem_ids=30084d6c ideal_ids=f6c561ad milestones_sentence=9f814bdd perspective=4994ad9e holder=32e83e92 -->

> No implementation is selected yet.

> Inherited, and not written here: metrics, parameters from measure-by-perspective.

**Name:** Measure comprehensive perspectives

**Approach:** Cover both lists, and answer every argument for a better option by comparing it or by evidence. Show beside the result how much the last perspectives still brought that was new.

**Purpose:** Ensures no relevant use or point of view is left out without anyone knowing.

**Description:** Tier 5. The cases cover every relevant kind of use and every relevant kind of perspective by a documented way of choosing them, at least one for each kind and more for the common ones, a hundred by default. Each perspective is asked whether it would argue for a better option than all the existing alternatives, with evidence that hasn't been proven wrong.

**Out of scope:** How it holds at a larger scale, and what happens in reality.

**Measures of success:** How often a use or a point of view turns up later that none of the cases stood for, and how often a better option turns up that nobody had argued for.

**Milestones:**
- lists-checked
  - **Sentence:** Someone who hadn't seen the two lists made their own, and every kind on it is covered.
- nothing-left-out
  - **Sentence:** In a season of use, no more than one in ten new users belongs to a kind that had no case.

**Limitations:** It is complete only for the kinds someone thought to list, so a voice that fits none of them is a sign that the lists lack one.

**Knowledge:**
- ESOI can have a solution for every defined tier, the final one included, which provides defaults and guidance. Tier 1: consider which alternatives to implement or use; is it worth trying? Tier 2: critical thinking; is the implementation itself high quality? Tier 3: testing on the solution interface; does it work for its primary use case? *(perspective; owner:2027-01-01)* <!-- k-tier-solutions-1 -->
- The tiers already formalize applying diverse perspectives. What was missing is a formal way to know that the perspectives are systematically comprehensive, for all relevant types of use cases and contexts, and for all relevant types of perspectives. The question to each is: would this perspective argue that there's a better option compared to all the existing alternatives, justified by data or evidence that hasn't yet been proven wrong? *(perspective; owner:2027-01-01)* <!-- k-measure-perspective-coverage-3 -->
- 78 people of 13 kinds, all played by AI, tried one project and reported 429 findings, which one AI grouped into 271 distinct ones. Of the 71 that at least two of them met, 10 people chosen at random had named 33%, 20 had 55%, 30 had 72% and 48 had 91%. 35 people from four fields of expertise only (technical, business, science, philosophy) had named 75%, and 35 at random 78%. Spreading people evenly over the 13 kinds, or going where the most was new, found no more than choosing at random. After all 78, 48% of the next findings would still be new. *(evidence; The reviews of evaluation/components/would_they_use_it (reviews.json), analysed on 2027-01-01. One reader grouped the findings, and the people looked at different versions of the project.)* <!-- k-measure-perspective-coverage-4 -->

**Usage notes:** Measure perspective coverage decides when this tier is complete; the hundred is where to begin and not where to stop. Include the cases of the tier before and don't run them again. Defaults of a stage that applies it: tier 5, 100 real cases with those of the tier before among them, of which 90% have to pass. What the stage writes itself wins.

**Application question:** Is any kind of use or any point of view left out?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)
- [prob-perspectives-unrecorded](metric_refinement/measurement-quality/SPECS.md#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)
- [ideal-whole-evidence](metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence) (Whole evidence in context)

**Perspective:** comprehensive

**Holder:** ai

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Inputs, Outputs, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-scaled-robustness

<!-- esoi-base: name=0faca034 approach=a1c3deed purpose=25ec8bc1 description=c578a28d out_of_scope=1446b32e measures_of_success=a63a04d7 milestones=51137080 limitations=6f563731 knowledge=85127f0a usage_notes=ecbfffbd application_question=6f2cc04c specializes=585c7005 problem_ids=2371ee41 ideal_ids=4a4d2e68 milestones_sentence=752ea968 perspective=3c1a5654 holder=5694d08a -->

> No implementation is selected yet.

> Inherited, and not written here: metrics, parameters from measure-by-perspective.

**Name:** Measure scaled robustness

**Approach:** Keep the shares of the kinds as they are in use, raise the number, and look at the rare failures one by one and not only at the average.

**Purpose:** Ensures a solution that many rely on keeps holding when rare things happen and use grows.

**Description:** Tiers 6 and up, where being wrong is costly enough to pay for it. Three hundred cases, then a thousand, show failures too rare for a hundred to hold, and how cost and time grow with use.

**Out of scope:** New kinds of use, which belong in the tier before.

**Measures of success:** How close the rate of failures and the cost for each use measured here are to those seen in use.

**Milestones:**
- rare-failures-read
  - **Sentence:** Each failure among three hundred cases was looked at, and its cause is named.
- foretells-use
  - **Sentence:** The rate of failures in the first thousand real uses lies within the range foretold here.

**Limitations:** It costs the most of all simulated tiers, and a thousand cases from one source repeat its gaps.

**Knowledge:**
- ESOI can have a solution for every defined tier, the final one included, which provides defaults and guidance. Tier 1: consider which alternatives to implement or use; is it worth trying? Tier 2: critical thinking; is the implementation itself high quality? Tier 3: testing on the solution interface; does it work for its primary use case? *(perspective; owner:2027-01-01)* <!-- k-tier-solutions-1 -->

**Usage notes:** Needs the owner's word or a policy, since it costs more than it teaches for most solutions. Say beforehand at which failures a run stops. Defaults of a stage that applies it: tier 6, 300 real cases, of which 90% have to pass. Most solutions that need this tier need a higher bar; write it. What the stage writes itself wins.

**Application question:** Does it keep holding at a larger scale?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

**Perspective:** automated

**Holder:** code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Inputs, Outputs, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### measure-reality

<!-- esoi-base: name=f733192c approach=dfa8b412 purpose=a619a37c description=776de7d3 out_of_scope=2ec379e0 measures_of_success=0362bb02 milestones=c3a5f1ff limitations=af3e5d37 knowledge=85127f0a usage_notes=6eec77df application_question=b8fc3d4e specializes=585c7005 problem_ids=2371ee41 ideal_ids=4a4d2e68 milestones_sentence=08fee8b0 perspective=7551b9f0 holder=79a54787 -->

> No implementation is selected yet.

> Inherited, and not written here: metrics, parameters from measure-by-perspective.

**Name:** Measure reality

**Approach:** Name beforehand the outcome that would show the ideal was reached, observe it where the solution is used, and compare it with what the earlier tiers foretold.

**Purpose:** Ensures a solution is judged in the end by what it changed for the people it is for.

**Description:** The final tier. What happened when people relied on the solution in their own lives and work, seen as directly and as free of anyone's judgement as the solution's scope allows. It is also what every tier before it is checked against.

**Out of scope:** Choosing between ideas quickly, for which it comes too late.

**Measures of success:** The share of outcomes that someone with no stake would record in the same way, and how often the results of earlier tiers matched them.

**Milestones:**
- outcome-named-first
  - **Sentence:** The outcome that would show success was written down before anyone relied on the solution.
- earlier-tiers-checked
  - **Sentence:** For 30 uses, what the earlier tiers foretold stands beside what happened, and the metric was mended where they differ.

**Limitations:** Outcomes come late and have other causes as well.

**Knowledge:**
- ESOI can have a solution for every defined tier, the final one included, which provides defaults and guidance. Tier 1: consider which alternatives to implement or use; is it worth trying? Tier 2: critical thinking; is the implementation itself high quality? Tier 3: testing on the solution interface; does it work for its primary use case? *(perspective; owner:2027-01-01)* <!-- k-tier-solutions-1 -->

**Usage notes:** Observe outcomes of results keeps how people treated each result. Where the earlier tiers foretold something else, mend the metric first. Defaults of a stage that applies it: the final tier, every case there is, seen by people. It has no default bar: what would be good enough in reality is the owner's to say. What the stage writes itself wins.

**Application question:** What happens when people really rely on it?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-restated-per-metric](#prob-measure-restated-per-metric) (Measure restated per metric)

**Ideal ids:**
- [ideal-measure-defined-once](#ideal-measure-defined-once) (Measure defined once)

**Perspective:** real-user

**Holder:** human

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Inputs, Outputs, Effects, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### measure-perspective-coverage:every-kind-on-two-lists

<!-- esoi-base: name=81c07a52 description=ffac0d76 advantages=6519a71a disadvantages=a52c260a artifacts=2dc7084c solution_id=ec51846d uses_solution_ids=06474cab -->

**Name:** Every Kind on Two Lists

**Description:** Two lists given by the caller, the kinds of use and the kinds of perspective. A voice that fits neither shows that a list lacks a kind. An argument with evidence stands until its option is among those compared or evidence shows it wrong. How much would still be new is estimated from how many findings one voice and two voices brought (Chao and Jost 2012). It calls no model: it gives the question to ask and reads the answer.

**Advantages:** It says whom to hear next and which argument to answer next, and gives the same result for the same answers.

**Disadvantages:** Findings have to be given the same name when they are the same, which takes a reader.

**Artifacts:**
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/perspective_coverage/interface.py::EveryKindOnTwoLists](perspective_coverage/interface.py)

**Solution id:** [measure-perspective-coverage](#measure-perspective-coverage) (Measure perspective coverage)

**Uses solution ids:**
- [evolve-python-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Measure from a perspective

<!-- esoi-base: purpose=e4c6c37d limitations=fdfd98d2 cascading_conditionals=4999ea3a formula=740fdc59 expiration=934dad1e solution_ids=585c7005 measuring_solution_ids=f9028ead run_policy_ids=a8083038 cascading_conditionals_instruction=970f6216 cascading_conditionals_pass=ae6429b2 cascading_conditionals_when=7de91da9 parameters=d9117d9c -->

**Metric id:** metric-measure-by-perspective · **Measures:** [measure-by-perspective](#measure-by-perspective)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of pairs in which a measuring solution scores the better one higher, over pairs whose better one is known and which differ in what the measuring solution is there to compare.

**Limitations:** It sees only differences someone thought to put in a pair. It shows that the order is right and not that the distance between two scores is.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective, with one thing to look for: given two of what it compares, would its result put the better one higher, and for the reason it is there to notice?
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- known-pairs [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Pairs kept beside the measuring solution, each with a deliberately worse one, are scored at no cost where code can score them.
  - **Pass:** The better one is scored higher in every pair.
  - **When:** After the idea tier passes.
- simulated-pairs [sample=sample:3 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** Three simulated pairs are scored, each differing in one thing the measuring solution is there to notice, without telling the scorer which is better.
  - **Pass:** The better one is scored higher in every pair.
  - **When:** After the known pairs pass, when a decision depends on the measuring solution.
- thirty-pairs [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction:** Thirty simulated or real pairs across diverse uses are scored in the same way, some of them close.
  - **Pass:** The better one is scored higher in at least 27 of 30 pairs.
  - **When:** After the simulated pairs pass, when a decision depends on the measuring solution.
- in-use [sample=sample:30 | real=yes | tier=final]
  - **Instruction:** Thirty or more pairs whose real outcome became known later are traced back to the scores given before it was known.
  - **When:** As outcomes become known. No separate run is needed.

**Expiration:** Results expire for a measuring solution when what it reads, asks or scores changes.

**Solution ids:**
- [measure-by-perspective](#measure-by-perspective) (Measure from a perspective)

**Measuring solution ids:**
- [measure-success-share](#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the measuring solution scores the better of a pair higher, for what it is there to compare. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Command:** text` to fill one): Command, Parent metric ids.
