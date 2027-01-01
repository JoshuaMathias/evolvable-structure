# Measuring Solutions

**Vision statement:** Every metric applies a measuring solution with its own parameters, and no measure is written twice.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > Measuring Solutions

This sub-intent is an implementation of the solution `provide-measuring-solutions` of its parent intent [`optimization`](../../README.md).

**Opportunities:** A foundational measure improved once could improve every metric that applies it, and a measure that many metrics apply could be found by what it measures.

**Owner:** Joshua Mathias

**Description:** Every measuring solution is held in this one hierarchy, with Measurement quality as the sub-intent that refines them. A metric of any intent names one of its solutions and gives parameters, and the solution's own specification says what each parameter means.

**Advantages:** Every measure is found in one place, so a new metric sees what exists before it writes a measure, and an improvement to one measuring solution reaches every metric that applies it.

**Disadvantages:** A reader of a solution's intent has to go to another hierarchy to read how its metric measures, and the hierarchy grows with every measure that is not consolidated.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Measuring Solutions connect
    accDescr: 3 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Measure change quality<br/>(measure-change-quality)"]
    s1["Measure screen quality<br/>(measure-screen-quality)"]
    s2["Measure structure fit<br/>(measure-structure-fit)"]
    s1 -->|"understood, arranged, worded, passed, says, mend"| s0
    s2 -->|"belongs, builds, score, passed"| s0
```

The same in words:

- Measure screen quality gives understood, arranged, worded, passed, says, mend to Measure change quality
- Measure structure fit gives belongs, builds, score, passed to Measure change quality

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
measure_exploration_yield(sources=sources, effort_unit=effort_unit, perspective=perspective, holder=holder)
measure_case_discrimination(likely_faults=likely_faults, rating_metrics=rating_metrics, perspective=perspective, holder=holder)
measure_provenance_completeness(repeated_results=repeated_results, repeater=repeater, observed_outcome=observed_outcome, perspective=perspective, holder=holder)
measure_adoption_effort(followed_intent=followed_intent, later_change=later_change, baseline=baseline, perspective=perspective, holder=holder)
measure_intent_fidelity(delegated_decisions=delegated_decisions, same_decision=same_decision, perspective=perspective, holder=holder)
measure_evolvability(followed_change=followed_change, retained_benefit=retained_benefit, perspective=perspective, holder=holder)
measure_intent_owner_value_efficiency(resources=resources, fulfilment=fulfilment, perspective=perspective, holder=holder)
measure_contribution_reach(followed_improvement=followed_improvement, dependents=dependents, perspective=perspective, holder=holder)
measure_structure_cost_against_catches(period=period, counted_changes=counted_changes, resource_unit=resource_unit, perspective=perspective, holder=holder)
measure_steps_followed(step_order=step_order, midway_change=midway_change, perspective=perspective, holder=holder)
likelihood, reason, adapting_parameter = measure_solution_applicability(purpose, candidate, approach, problems, ideals, judges=judges)
count, progress, periods_reached = measure_count_against_target(occurrences, counted_thing=counted_thing, target=target, period=period)
share, tries_counted = measure_success_share(tries, right_outcome=right_outcome, period=period, perspective=perspective, holder=holder)
current_streak, longest_streak = measure_daily_streak(days, done_definition=done_definition, rest_days=rest_days)
reached, reached_on = measure_outcome_by_date(evidence, outcome=outcome, deadline=deadline)
part_likelihoods, verdict, questions = measure_field_rating(field_definition, value, sufficient_line=sufficient_line, perspective=perspective, holder=holder)
result = measure_perspective_coverage(heard, uses=uses, perspectives=perspectives, new_enough=new_enough)
measure_structure_completeness(scenarios=scenarios, flows=flows, perspective=perspective, holder=holder)
measure_by_agent_trial(trial=trial, result_form=result_form, pass_rule=pass_rule, perspective=perspective, holder=holder)
measure_by_perspective(perspective=perspective, holder=holder)
compare_with_alternatives(containing_solution=containing_solution, research_question=research_question, hypotheses=hypotheses, audience=audience, alternatives=alternatives, benchmark=benchmark, deciding_measure=deciding_measure, held_constant=held_constant)
ask_skeptics_to_try_it(containing_solution=containing_solution, perspectives=perspectives, failing=failing, bar=bar)
score, weakest_law, untested_laws = measure_scientific_utility(theory, observations, perspective=perspective, holder=holder)
score, weakest_law, unexplained_solutions, harmful_solutions = measure_fit_with_theory(strategy, theory=theory)
measure_idea_quality(perspective=perspective, holder=holder)
measure_artifact_quality(perspective=perspective, holder=holder)
measure_primary_use(perspective=perspective, holder=holder)
measure_diverse_perspectives(perspective=perspective, holder=holder)
measure_comprehensive_perspectives(perspective=perspective, holder=holder)
measure_scaled_robustness(perspective=perspective, holder=holder)
measure_reality(perspective=perspective, holder=holder)
passed, refused_by, owed, advice = measure_change_quality(selection, shown, made, deciding=deciding)
ranked, step = measure_leverage(candidates, context, medium=medium, owner=owner, audience=audience, area_meanings=area_meanings)
owner_rating, ordering_disagreements = metric_refinement(metric_specification, solution_specification, ordered_implementations, metric=metric, rating_scale=rating_scale)
understood, arranged, worded, passed, says, mend = measure_screen_quality(person, purpose, opened_by, frames, rules=rules, model=model, draws=draws, redraws=redraws)
belongs, builds, score, passed = measure_structure_fit(change, solution, next_priority, exists, places=places, words=words)
```

## Problems and ideals

**Problems**

- **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **[Worth known only afterwards](SPECS.md#prob-worth-known-only-afterwards):** How good an explanation or a strategy is becomes clear only after someone has relied on it, although the cases already known and the reasons already given say much of it beforehand.
- **[A rule that is written and not met](change_quality/SPECS.md#prob-rule-known-and-not-met):** The rules that apply to a change are written down somewhere, and whoever makes the change is not told which they are, so a fault that a rule already forbids is made again.
- **[Leverage goes unjudged](leverage/SPECS.md#prob-urgent-crowds-out-leverage):** Nothing judges how much each thing that could be done would change in the long run, so it cannot be weighed against what has a date.
- **[A screen that passes and confuses](screen_quality/SPECS.md#prob-screen-passes-and-confuses):** A screen can follow every written rule and pass every script while the person who meets it cannot tell what it is, why it is there or what it wants.
- **[Progress lost behind a good result](structure_fit/SPECS.md#prob-metric-blind-to-structure):** A metric reads what an implementation does now, so work that passes can sit in the wrong place, repeat what exists or have to be redone for the next change, and nothing in its result shows it.

**Ideals**

- **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **[Foretold judgement](change_quality/SPECS.md#ideal-told-what-it-is-judged-by):** Work goes well when those who do it are told beforehand exactly what it will be judged by, and nothing that does not concern it.
- **[Greatest difference first](leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **[Self-explaining screens](screen_quality/SPECS.md#ideal-screen-explains-itself):** A screen is good when the person it is for understands it without the person who made it.
- **[Foresighted measurement](structure_fit/SPECS.md#ideal-metric-sees-the-next-change):** A result is worth more when the next one can be built on it, and a measure that sees only the first rewards work that has to be done again.

## Solutions

### [Measure exploration yield](SPECS.md#measure-exploration-yield) ([`measure-exploration-yield`](SPECS.md#measure-exploration-yield))

**Purpose:** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

**Approach:** Count the alternatives proposed that were not already among the solution's implementations and that pass the first tier of its metric, and divide by the effort spent exploring.

**Application question:** Where do new ideas for this come from?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure metric discrimination](SPECS.md#measure-case-discrimination) ([`measure-case-discrimination`](SPECS.md#measure-case-discrimination))

**Purpose:** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

**Approach:** Present each metric with implementations made deliberately worse in ways that matter to the intent owner, and count those it rates below the implementation in use.

**Application question:** What would a hurried first attempt at the solution get wrong, and which of those faults does each metric rate lower?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Reproduce results from kept records](SPECS.md#measure-provenance-completeness) ([`measure-provenance-completeness`](SPECS.md#measure-provenance-completeness))

**Purpose:** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

**Approach:** Produce each result again from what was kept with it, by someone who did not make the first, and compare both with the outcome observed where the implementation is used.

**Application question:** Who could arrive at your result again from what you wrote down?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure application effort](SPECS.md#measure-adoption-effort) ([`measure-adoption-effort`](SPECS.md#measure-adoption-effort))

**Purpose:** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Approach:** Follow each owner from first stating an intent until the structure holds and one later change is carried through, count the time and attention spent, and divide it by what the same intent costs with the best available baseline.

**Application question:** What would you try it on first, and what might you change about that later?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure intent fidelity](SPECS.md#measure-intent-fidelity) ([`measure-intent-fidelity`](SPECS.md#measure-intent-fidelity))

**Purpose:** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Approach:** Have delegates decide from the intent specification alone, have the owner judge each decision against what they would have decided, and divide the match rate by the attention both spent reaching understanding.

**Application question:** What do others decide for you, and when have they decided it the way you would?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure evolvability](SPECS.md#measure-evolvability) ([`measure-evolvability`](SPECS.md#measure-evolvability))

**Purpose:** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

**Approach:** Carry each change of an intent through its structure, estimate the share of earlier benefit that remains, and divide it by the human input the change required.

**Application question:** What is likely to change, and what must you still have afterwards?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md), [Provide evolvable approaches](../../../structure/provide_evolvable_approaches/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure intent owner value efficiency](SPECS.md#measure-intent-owner-value-efficiency) ([`measure-intent-owner-value-efficiency`](SPECS.md#measure-intent-owner-value-efficiency))

**Purpose:** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

**Approach:** Divide the normalized increase in an intent's fulfilment by the normalized resources its owner spent, and average over owners, each owner over their intents.

**Application question:** What do you spend on this, and how do you tell you're getting closer?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure contribution reach](SPECS.md#measure-contribution-reach) ([`measure-contribution-reach`](SPECS.md#measure-contribution-reach))

**Purpose:** Ensures an improvement to a solution benefits all who depend on it, without them changing.

**Approach:** Follow each improvement of a solution to every known dependent, and count the dependents that benefit without changing against those that fail because of it.

**Application question:** What did you improve, and who relies on it?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure structure return for cost](SPECS.md#measure-structure-cost-against-catches) ([`measure-structure-cost-against-catches`](SPECS.md#measure-structure-cost-against-catches))

**Purpose:** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.

**Approach:** Set the owner's estimate of what prevented mistakes would have cost and what opened opportunities are worth against what the structure added to the changes made over the same period, in one unit of resources.

**Application question:** What stretch of work do you want to look back on?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure steps followed](SPECS.md#measure-steps-followed) ([`measure-steps-followed`](SPECS.md#measure-steps-followed))

**Purpose:** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Approach:** Have each person apply the standard through its order of steps with one change made partway, and count the steps completed without asking what comes next and without omitting one silently, scoring an incorrect application as zero.

**Application question:** What steps should people get through, and what might change on the way?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure solution applicability](SPECS.md#measure-solution-applicability) ([`measure-solution-applicability`](SPECS.md#measure-solution-applicability))

**Purpose:** Tell those about to create something whether an existing solution could already do the job.

**Approach:** Judge how likely an existing solution, given a parameter to adapt it to the new context, does the job described, weighing shared problems first and then shared ideals.

**Application question (inherited from measure-by-perspective):** Through whose eyes should this be judged, and who does the judging?

**Out of scope:** Whether the job is worth doing.

**Inherited:** application question, knowledge, limitations, metrics from measure-by-perspective

- **Problems:**
  - **[Duplicate solution](../../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Solution misused](../../../SPECS.md#prob-solution-misused):** A solution is applied to a case it was not meant for.
- **Ideals:**
  - **[Leveraged structure](../../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure a count against a target](SPECS.md#measure-count-against-target) ([`measure-count-against-target`](SPECS.md#measure-count-against-target))

**Purpose:** Ensures a person can see how far the occurrences they count have come toward the number they set for each period.

**Approach:** Count the occurrences of the counted thing within each period and compare the count with the target for that period.

**Application question:** What do you count, how many do you aim for, and over what period?

**Out of scope:** Whether the target is a good one, and the quality of each occurrence.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure the share of tries that turned out right](SPECS.md#measure-success-share) ([`measure-success-share`](SPECS.md#measure-success-share))

**Purpose:** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Approach:** Divide the number of tries that turned out right, as the person defined it, by the number of tries counted.

**Application question:** What counts as a try, and what makes one turn out right?

**Out of scope:** Why a try went wrong, and whether trying more often is itself worth doing.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure days done in a row](SPECS.md#measure-daily-streak) ([`measure-daily-streak`](SPECS.md#measure-daily-streak))

**Purpose:** Ensures a person can see how many days in a row they have done a daily practice.

**Approach:** Record each day as done or not done against the person's definition of done, and count the consecutive days done up to the latest day.

**Application question:** What must happen for a day to count as done, and are there days that should not break the run?

**Out of scope:** How well the practice was done on a day it counted, and whether the practice is worth doing.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure an outcome reached by a date](SPECS.md#measure-outcome-by-date) ([`measure-outcome-by-date`](SPECS.md#measure-outcome-by-date))

**Purpose:** Ensures a person can see whether a result they named was reached by the date they set.

**Approach:** Record whether the named outcome is reached and when, and answer yes when it was reached on or before the deadline and no when the deadline has passed without it.

**Application question:** What result must be reached, and by what date?

**Out of scope:** Progress toward the outcome before the deadline, and whether the deadline was a good one.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Rate a field against its definition](SPECS.md#measure-field-rating) ([`measure-field-rating`](SPECS.md#measure-field-rating))

**Purpose:** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

**Approach:** Take the field's definition (its question, its parts, its "What it's not"). For each part, give the likelihood that the value meets it as a probability, calibrated on labelled values. Give a question, in the field's own words, for each part that fails.

**Application question:** How good does something written have to be before you'd leave it as it is?

**Out of scope:** Whether the definition itself is a good one, and how a failing value should be rewritten beyond the question asked.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure perspective coverage](SPECS.md#measure-perspective-coverage) ([`measure-perspective-coverage`](SPECS.md#measure-perspective-coverage))

**Purpose:** Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.

**Approach:** List the kinds of use and the kinds of perspective, each with a place for what fits none of them. Hear the kind heard least until every kind on both lists was heard. An argument for a better option is answered when that option is compared with the others, or when evidence shows it wrong.

**Application question:** What do you want to be sure about, and whose points of view matter for it?

**Out of scope:** Whether a perspective's view is right, and how much weight each perspective carries, which the weighing decides.

**Inherited:** metrics from measure-by-perspective

- **Problems:**
  - **[Perspectives unrecorded](metric_refinement/measurement-quality/SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- **Ideals:**
  - **[Whole evidence in context](metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
- **Uses:** [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** `esoi.run("measure-perspective-coverage", ...)`
- **Selected implementation:** **[Every Kind on Two Lists](SPECS.md#measure-perspective-coverageevery-kind-on-two-lists):** Two lists given by the caller, the kinds of use and the kinds of perspective. A voice that fits neither shows that a list lacks a kind. An argument with evidence stands until its option is among those compared or evidence shows it wrong. How much would still be new is estimated from how many findings one voice and two voices brought (Chao and Jost 2012). It calls no model: it gives the question to ask and reads the answer.
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure structure completeness](SPECS.md#measure-structure-completeness) ([`measure-structure-completeness`](SPECS.md#measure-structure-completeness))

**Purpose:** Ensures everything people can do through a structure has a named handler at every step, with nothing ambiguous or contradictory.

**Approach:** Have an agent that has only the repository walk each scenario through the structure with its real next command and specifications, and count the scenarios in which every step has a named handler and nothing is ambiguous or contradictory.

**Application question:** Which scenarios define everything people can do, and which flow is each walked through?

**Out of scope:** Whether a handler does its work well, and whether the scenarios cover everything people will do.

**Inherited:** knowledge, metrics from measure-by-perspective; tags from measure-by-agent-trial

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure by an agent trial](SPECS.md#measure-by-agent-trial) ([`measure-by-agent-trial`](SPECS.md#measure-by-agent-trial))

**Purpose:** Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated.

**Approach:** Print one self-contained brief for the agent, have it submit its result in a fixed form, reject a malformed result with how to fix it, and score the stored results.

**Application question:** What should an AI be able to do here on its own, and how will you tell that it did?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure from a perspective](SPECS.md#measure-by-perspective) ([`measure-by-perspective`](SPECS.md#measure-by-perspective))

**Purpose:** Ensures everyone who applies a measuring solution is told from which perspective and by whom.

**Approach:** Carry the perspective and the holder as optional parameters of the class, each resolved from the tier that places the solution, then the classes the solution specializes, then the default of this class.

**Application question:** Through whose eyes should this be judged, and who does the judging?

- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the measuring solution scores the better of a pair higher, for what it is there to compare. Holder: code.

#### Top implementations of Measure from a perspective


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Compare with alternatives](SPECS.md#compare-with-alternatives) ([`compare-with-alternatives`](SPECS.md#compare-with-alternatives))

**Purpose:** Ensures people deciding whether to use something can see what it does better or worse than their alternatives, on work like theirs.

**Approach:** Write the protocol first: question, alternatives, tasks, one deciding measure, analysis and limits. Try the setup on tasks that are never counted, freeze what is measured, run every alternative on the same tasks, analyse as written, have reviewers who weren't involved look for faults, and publish a report and one chart.

**Application question:** Who is deciding whether to use this, and what would they use otherwise?

**Out of scope:** Choosing between implementations inside a solution day to day, which the solution's own metric does; finding what puts people off, which is `ask-skeptics-to-try-it`.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Ask skeptics to try it](SPECS.md#ask-skeptics-to-try-it) ([`ask-skeptics-to-try-it`](SPECS.md#ask-skeptics-to-try-it))

**Purpose:** Ensures what would stop people from using a project is found and solved before they meet it.

**Approach:** Choose perspectives that differ in expertise, need and patience, including people who won't understand it. Draw them at random, and write each one's task before they start. Give each a copy of its own and no word of what others said, and hide known faults in the copies of a few who don't count, to see whether faults are noticed. Ask three, then ten, then thirty, then a hundred, and go back after a miss with everything fixed and with new people.

**Application question:** Who would be hardest to convince, and what would they try first?

**Out of scope:** Showing that a project does better than an alternative, which is `compare-with-alternatives`.

**Inherited:** knowledge, metrics from measure-by-perspective; tags from measure-by-agent-trial

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure scientific utility](SPECS.md#measure-scientific-utility) ([`measure-scientific-utility`](SPECS.md#measure-scientific-utility))

**Purpose:** Tell which theory explains the cases best.

**Approach:** Score each tested law by how likely it is to hold in the next case it speaks about, times how much it says, then weigh the average by how much of what was observed the theory accounts for.

**Application question:** What could explain this, and what have you seen that those explanations were not made from?

**Out of scope:** Whether the phenomenon matters, and what to do about it.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Worth known only afterwards](SPECS.md#prob-worth-known-only-afterwards):** How good an explanation or a strategy is becomes clear only after someone has relied on it, although the cases already known and the reasons already given say much of it beforehand.
- **Ideals:**
  - **[Reasoned action](../../../structure/reach_an_intended_state/theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Provide measuring solutions](../README.md), [Reach an intended state](../../../structure/reach_an_intended_state/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure fit with theory](SPECS.md#measure-fit-with-theory) ([`measure-fit-with-theory`](SPECS.md#measure-fit-with-theory))

**Purpose:** Show how fully a strategy acts on the causes its theory names, and where it is weakest.

**Approach:** For each law, rate how far all the parts of the strategy together move the cause it names, then average over the laws by the strength each one states.

**Application question:** What do you do that acts on this cause, and how fully does it?

**Out of scope:** Whether the theory is right, which Measure scientific utility tells, and whether the strategy worked, which only results tell.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Problems:**
  - **[Worth known only afterwards](SPECS.md#prob-worth-known-only-afterwards):** How good an explanation or a strategy is becomes clear only after someone has relied on it, although the cases already known and the reasons already given say much of it beforehand.
- **Ideals:**
  - **[Reasoned action](../../../structure/reach_an_intended_state/theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Provide measuring solutions](../README.md), [Reach an intended state](../../../structure/reach_an_intended_state/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure idea quality](SPECS.md#measure-idea-quality) ([`measure-idea-quality`](SPECS.md#measure-idea-quality))

**Purpose:** Ensures effort goes into the alternatives most worth trying.

**Approach:** Put the alternatives side by side, look for one that nobody has proposed yet, and rate each from its specification with a level and a reason.

**Application question:** Is it worth trying?

**Out of scope:** Whether what is built matches the idea, and how it does in use.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure artifact quality](SPECS.md#measure-artifact-quality) ([`measure-artifact-quality`](SPECS.md#measure-artifact-quality))

**Purpose:** Ensures an implementation is good work in itself before anyone relies on it.

**Approach:** Run every free check that applies, then read the artifact against its specification as its strongest critic would, and answer each objection with evidence or a change.

**Application question:** Is the implementation itself high quality?

**Out of scope:** Whether the idea was worth building, and whether it works for someone.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure primary use](SPECS.md#measure-primary-use) ([`measure-primary-use`](SPECS.md#measure-primary-use))

**Purpose:** Ensures a solution does the job it exists for.

**Approach:** Take the most typical use, go through the interface alone from start to finish, and judge the result by what the user came for.

**Application question:** Does it work for its primary use case?

**Out of scope:** Unusual uses and people, which the next tiers bring.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure diverse perspectives](SPECS.md#measure-diverse-perspectives) ([`measure-diverse-perspectives`](SPECS.md#measure-diverse-perspectives))

**Purpose:** Ensures a solution serves people and situations that differ from those its author had in mind.

**Approach:** List the kinds of use and the kinds of perspective, take at least one case of each kind, and spread the rest evenly over them.

**Application question:** Does it hold for people and situations that differ?

**Out of scope:** Every relevant kind, which the next tier covers.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
  - **[Perspectives unrecorded](metric_refinement/measurement-quality/SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
  - **[Whole evidence in context](metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure comprehensive perspectives](SPECS.md#measure-comprehensive-perspectives) ([`measure-comprehensive-perspectives`](SPECS.md#measure-comprehensive-perspectives))

**Purpose:** Ensures no relevant use or point of view is left out without anyone knowing.

**Approach:** Cover both lists, and answer every argument for a better option by comparing it or by evidence. Show beside the result how much the last perspectives still brought that was new.

**Application question:** Is any kind of use or any point of view left out?

**Out of scope:** How it holds at a larger scale, and what happens in reality.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
  - **[Perspectives unrecorded](metric_refinement/measurement-quality/SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
  - **[Whole evidence in context](metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure scaled robustness](SPECS.md#measure-scaled-robustness) ([`measure-scaled-robustness`](SPECS.md#measure-scaled-robustness))

**Purpose:** Ensures a solution that many rely on keeps holding when rare things happen and use grows.

**Approach:** Keep the shares of the kinds as they are in use, raise the number, and look at the rare failures one by one and not only at the average.

**Application question:** Does it keep holding at a larger scale?

**Out of scope:** New kinds of use, which belong in the tier before.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure reality](SPECS.md#measure-reality) ([`measure-reality`](SPECS.md#measure-reality))

**Purpose:** Ensures a solution is judged in the end by what it changed for the people it is for.

**Approach:** Name beforehand the outcome that would show the ideal was reached, observe it where the solution is used, and compare it with what the earlier tiers foretold.

**Application question:** What happens when people really rely on it?

**Out of scope:** Choosing between ideas quickly, for which it comes too late.

**Inherited:** knowledge, metrics, parameters from measure-by-perspective

- **Problems:**
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
- **Ideals:**
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Measure change quality](change_quality/README.md) ([`measure-change-quality`](change_quality/SPECS.md#measure-change-quality))

**Purpose:** Ensures a change holds the rules that apply to it, and that whoever makes it knows them first.

**Approach:** Find what applies to a change from its files, hand that over before the work, and judge the work by the same finding.

**Application question:** What would you stop the work for?

**Out of scope:** Choosing or writing the rules. Whether the change does what was asked. How the work is carried out.

- **Problems:**
  - **[A rule that is written and not met](change_quality/SPECS.md#prob-rule-known-and-not-met):** The rules that apply to a change are written down somewhere, and whoever makes the change is not told which they are, so a fault that a rule already forbids is made again.
- **Ideals:**
  - **[Foretold judgement](change_quality/SPECS.md#ideal-told-what-it-is-judged-by):** Work goes well when those who do it are told beforehand exactly what it will be judged by, and nothing that does not concern it.
- **Uses:** [Search specifications](../../../understanding/spec_search/README.md), [Measure structure fit](structure_fit/README.md), [Measure screen quality](screen_quality/README.md), [Map parts to purposes](../../../structure/ownership_map/README.md), [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** `esoi.run("measure-change-quality")`
- **Selected implementation:** **[Each Rule, Then Together](change_quality/SPECS.md#measure-change-qualityeach-rule-then-together):** A model reads the rules in one call and says of each whether it holds, is broken, or cannot be seen, naming the words that break it. Code then makes one result with the measures already made.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](change_quality/SPECS.md#metric-for-measure-change-quality):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled work: sound and poor. Accepted answers: whether each rule holds. Limits: a house rule says little about work made elsewhere.

### [Measure leverage](leverage/README.md) ([`measure-leverage`](leverage/SPECS.md#measure-leverage))

**Purpose:** Ensures the steps with the most lasting effect are seen as such by whoever decides what to do next.

**Approach:** Rate every candidate against the others on how large, how lasting and how enabling its effect is, and keep urgency out of the rating.

**Application question:** What are you trying to bring about, and what could you do toward it?

**Out of scope:** Dates and urgency. The order of the work. Whether a step was done well.

**Inherited:** knowledge, parameters from content-representation

- **Problems:**
  - **[Leverage goes unjudged](leverage/SPECS.md#prob-urgent-crowds-out-leverage):** Nothing judges how much each thing that could be done would change in the long run, so it cannot be weighed against what has a date.
- **Ideals:**
  - **[Greatest difference first](leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Define rating scales](metric_refinement/measurement-quality/rating_scales/README.md), [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Choose the highest leverage step](../../plan_in_periods/README.md), [Provide measuring solutions](../README.md)
- **Entry call:** `esoi.run("measure-leverage", ...)`
- **Selected implementation:** **[Rating of All Candidates Together](leverage/SPECS.md#measure-leveragerate-all-together):** One call to a model with every candidate listed and every level of the three questions defined, so each is judged against the others. The reply also carries each candidate's reason and next small step.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](leverage/SPECS.md#metric-for-measure-leverage):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled cases: a scope's candidates and what matters to its owner. Accepted answer: the candidate ranked first.

### [Refine metrics toward owner value](metric_refinement/README.md) ([`metric-refinement`](metric_refinement/SPECS.md#metric-refinement))

**Purpose:** Refine each metric toward what its intent owner values.

**Approach:** Hold each metric to its intent owner's own judgement of what it should value, compare alternative forms of the metric by that judgement, and refine it wherever its results and that judgement differ.

**Application question:** What do you measure now that doesn't quite capture what you value?

**Out of scope:** What the intent owner should value; this solution represents their judgement and does not form it. It's also not a metric of a metric without end: the owner's own rating is where it stops.

- **Problems:**
  - **[Metric measures a stand-in](../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
  - **[Measure restated per metric](SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
  - **[Best alternative unknown](../../../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **Ideals:**
  - **[Faithful measurement](../../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
  - **[Humble selection](../../SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
  - **[Measure defined once](SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Uses:** [Define rating scales](metric_refinement/measurement-quality/rating_scales/README.md), [Evolve without breaking dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Provide measuring solutions](../README.md)
- **Entry call:** `esoi.record_tier_one`
- **Selected implementation:** **[Fit Rated by the Intent Owner](metric_refinement/SPECS.md#metric-refinementowner-rated-fit):** The intent owner, or an AI acting as them whom a person can override, rates each metric on a scale whose every value is defined: how fully it covers the solution's purpose, how well it resists being satisfied without serving that purpose, and how representative its cases are. Where a solution has alternative metrics, the ratings say which is used. The ratings are held by a metric of the metric, which names the metrics it rates, and rating stops there: that metric has no metric of its own.
- **Latest result:** not measured yet
- **Metric:** **[Prefer outputs pairwise](metric_refinement/SPECS.md#metric-for-refine-metrics-toward-owner-value):** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.
  - **Formula:** [(pairwise-preference, 1)]
  - **Measured by:**
    - **[Prefer outputs pairwise](../../measurement_harness/pairwise_preference/README.md):** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.
      - **Parameters:** Criterion: which implementation the intent owner values more. Cases: pairs of implementations of one solution. Reader: the intent owner, judging each pair directly. Repeat sample: pairs the owner judges again, to count their agreement with themselves. The share of pairs the metric orders as the owner did is the result. Was the solution Owner representation (measure-owner-representation), now only these parameters. Purpose: Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values. Approach: Have the intent owner judge pairs of implementations directly, and count the pairs the metric orders as the owner did. Measures of success: The share of pairs the metric orders as the owner does, over all pairs judged, and the agreement of the owner with themselves when they judge the same pair again. Limitations: The owner's direct judgement is limited by what they can observe of an implementation, so a metric can be right where the owner is mistaken. Direct judgement costs the owner's attention, so only a sample of pairs is ever judged. A value the owner holds goes unseen where no two compared implementations differ in it.

### [Measure screen quality](screen_quality/README.md) ([`measure-screen-quality`](screen_quality/SPECS.md#measure-screen-quality))

**Purpose:** Ensures a screen makes sense to the person who meets it before its owner or anyone else is shown it.

**Approach:** Look at each changed screen as the person who meets it for the first time and then as an expert designer, and let no single weakness hide behind the rest.

**Application question:** What design rules does your product follow?

**Out of scope:** Whether the screen works. Whether the work sits in the right place in a structure. Motion, sound and use over time.

- **Problems:**
  - **[A screen that passes and confuses](screen_quality/SPECS.md#prob-screen-passes-and-confuses):** A screen can follow every written rule and pass every script while the person who meets it cannot tell what it is, why it is there or what it wants.
- **Ideals:**
  - **[Self-explaining screens](screen_quality/SPECS.md#ideal-screen-explains-itself):** A screen is good when the person it is for understands it without the person who made it.
- **Uses:** [Define rating scales](metric_refinement/measurement-quality/rating_scales/README.md), [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Measure change quality](change_quality/README.md), [Provide measuring solutions](../README.md)
- **Entry call:** `esoi.run("measure-screen-quality", ...)`
- **Selected implementation:** **[Rating after a First Look](screen_quality/SPECS.md#measure-screen-qualitylook-first-then-rate):** One call to a strong model that can see. It first answers as the person, from the pictures, and lists what it could not explain and what is said more than once. Then it rates the three questions with every level defined, told that small faults are normal and that a failing level needs a fault most people would trip on.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](screen_quality/SPECS.md#metric-for-measure-screen-quality):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled cases: pictures of screens with a brief. Accepted answers: whether the screen passes, and for a planted fault which question finds it. Limits: a public page is called sound because many people use it, not because anyone proved it.

### [Measure structure fit](structure_fit/README.md) ([`measure-structure-fit`](structure_fit/SPECS.md#measure-structure-fit))

**Purpose:** Ensures a metric prefers the work that later progress can build on.

**Approach:** Judge each change to a structure by whether it belongs where it is and whether it makes later progress easier, after every check that needs no judgement.

**Application question:** What are the places a change can go in your project, and what is each one for?

**Out of scope:** Whether the change works. How well a whole structure divides its work, which is read from the code without a rating. How clearly a specification is written.

- **Problems:**
  - **[Progress lost behind a good result](structure_fit/SPECS.md#prob-metric-blind-to-structure):** A metric reads what an implementation does now, so work that passes can sit in the wrong place, repeat what exists or have to be redone for the next change, and nothing in its result shows it.
- **Ideals:**
  - **[Foresighted measurement](structure_fit/SPECS.md#ideal-metric-sees-the-next-change):** A result is worth more when the next one can be built on it, and a measure that sees only the first rewards work that has to be done again.
- **Uses:** [Define rating scales](metric_refinement/measurement-quality/rating_scales/README.md), [Check the structure rules](../../../structure/structure_check/README.md), [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Measure change quality](change_quality/README.md), [Provide measuring solutions](../README.md)
- **Entry call:** `esoi.run("measure-structure-fit", ...)`
- **Selected implementation:** **[Two Questions in One Reading](structure_fit/SPECS.md#measure-structure-fittwo-questions-one-call):** A table says how each of the thirteen principles is applied: by rules the structure check already runs, by the ratings of metrics and specifications that already exist, or by one of two questions, Belongs and Builds. Free checks come first and a brief that lacks a part is not rated. Both questions are asked in one short prompt that says what each level means in a few words. The number orders by Belongs, and by Builds only among equals.
- **Latest result:** `refuses_everything`, 58% (15 of 26 cases), 2026-12-22
- **Metric:** **[Check answers against labels](structure_fit/SPECS.md#metric-for-measure-structure-fit):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled cases: changes to a structure whose mistake is known because it was later mended or was written with one fault. Accepted answers: whether the change passes, and which question finds the fault. Parts: cases the wording was adjusted on, and cases held out. Limits: a mistake is described by someone who knows it is one, so the brief states what the author may not have seen.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there.

- **[Measurement Quality](metric_refinement/measurement-quality/README.md)** (sub-intent): All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.
- **[Measure exploration yield](SPECS.md#measure-exploration-yield)**: Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
- **[Measure metric discrimination](SPECS.md#measure-case-discrimination)**: Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
- **[Reproduce results from kept records](SPECS.md#measure-provenance-completeness)**: Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- **[Measure application effort](SPECS.md#measure-adoption-effort)**: Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **[Measure intent fidelity](SPECS.md#measure-intent-fidelity)**: Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **[Measure evolvability](SPECS.md#measure-evolvability)**: Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- **[Measure intent owner value efficiency](SPECS.md#measure-intent-owner-value-efficiency)**: Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- **[Measure contribution reach](SPECS.md#measure-contribution-reach)**: Ensures an improvement to a solution benefits all who depend on it, without them changing.
- **[Measure structure return for cost](SPECS.md#measure-structure-cost-against-catches)**: Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
- **[Measure steps followed](SPECS.md#measure-steps-followed)**: Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
- **[Measure solution applicability](SPECS.md#measure-solution-applicability)**: Tell those about to create something whether an existing solution could already do the job.
- **[Measure a count against a target](SPECS.md#measure-count-against-target)**: Ensures a person can see how far the occurrences they count have come toward the number they set for each period.
- **[Measure the share of tries that turned out right](SPECS.md#measure-success-share)**: Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
- **[Measure days done in a row](SPECS.md#measure-daily-streak)**: Ensures a person can see how many days in a row they have done a daily practice.
- **[Measure an outcome reached by a date](SPECS.md#measure-outcome-by-date)**: Ensures a person can see whether a result they named was reached by the date they set.
- **[Rate a field against its definition](SPECS.md#measure-field-rating)**: Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
- **[Measure perspective coverage](SPECS.md#measure-perspective-coverage)**: Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.
- **[Measure structure completeness](SPECS.md#measure-structure-completeness)**: Ensures everything people can do through a structure has a named handler at every step, with nothing ambiguous or contradictory.
- **[Measure by an agent trial](SPECS.md#measure-by-agent-trial)**: Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated.
- **[Measure from a perspective](SPECS.md#measure-by-perspective)**: Ensures everyone who applies a measuring solution is told from which perspective and by whom.
- **[Compare with alternatives](SPECS.md#compare-with-alternatives)**: Ensures people deciding whether to use something can see what it does better or worse than their alternatives, on work like theirs.
- **[Ask skeptics to try it](SPECS.md#ask-skeptics-to-try-it)**: Ensures what would stop people from using a project is found and solved before they meet it.
- **[Measure scientific utility](SPECS.md#measure-scientific-utility)**: Tell which theory explains the cases best.
- **[Measure fit with theory](SPECS.md#measure-fit-with-theory)**: Show how fully a strategy acts on the causes its theory names, and where it is weakest.
- **[Measure idea quality](SPECS.md#measure-idea-quality)**: Ensures effort goes into the alternatives most worth trying.
- **[Measure artifact quality](SPECS.md#measure-artifact-quality)**: Ensures an implementation is good work in itself before anyone relies on it.
- **[Measure primary use](SPECS.md#measure-primary-use)**: Ensures a solution does the job it exists for.
- **[Measure diverse perspectives](SPECS.md#measure-diverse-perspectives)**: Ensures a solution serves people and situations that differ from those its author had in mind.
- **[Measure comprehensive perspectives](SPECS.md#measure-comprehensive-perspectives)**: Ensures no relevant use or point of view is left out without anyone knowing.
- **[Measure scaled robustness](SPECS.md#measure-scaled-robustness)**: Ensures a solution that many rely on keeps holding when rare things happen and use grows.
- **[Measure reality](SPECS.md#measure-reality)**: Ensures a solution is judged in the end by what it changed for the people it is for.
- **[Measure change quality](change_quality/README.md)** (solution with implementations): Ensures a change holds the rules that apply to it, and that whoever makes it knows them first.
- **[Measure leverage](leverage/README.md)** (solution with implementations): Ensures the steps with the most lasting effect are seen as such by whoever decides what to do next.
- **[Measure screen quality](screen_quality/README.md)** (solution with implementations): Ensures a screen makes sense to the person who meets it before its owner or anyone else is shown it.
- **[Measure structure fit](structure_fit/README.md)** (solution with implementations): Ensures a metric prefers the work that later progress can build on.

## Specification files

- Specifications beside the code: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/change_quality](change_quality/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/leverage](leverage/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](metric_refinement/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/screen_quality](screen_quality/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit](structure_fit/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
