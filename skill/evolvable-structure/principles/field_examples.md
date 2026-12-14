# Field examples

Read this when you write or review the fields of a problem, an ideal or a solution. For each field: the template's prompt, then the example its author went
through field by field and confirmed. The examples are ESOI's own records (so they stay neutral), copied from the ESOI repository's
`docs/reference/field-examples.md`, which is generated from them; when a record changes, refresh this file from that page. The examples show a level of
care to match, not a length or a number of sentences to copy: how long a one-liner should be is decided by the specification quality metric, and only an
approach is best kept to one sentence of careful structure.

## Problem: Best alternative unknown (`prob-best-alternative-unknown`)

### Name (optional)

_Prompt: What's a phrase that would remind you of this problem?_

> Best alternative unknown

### Description

_Prompt: What is the problem? (One-liner: it is shown next to the name wherever records are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.

### Who has it

_Prompt: Who or what has the problem?_

> Intent owners and those who rely on the product of their intention.

### Significance

_Prompt: Why does this problem matter and what is the size or degree of impact?_

> On one extreme, progress is blocked on analysis paralysis; on the other extreme, there is huge opportunity cost due to not applying a better alternative.

### Impediment (optional)

_Prompt: Why was the problem not already resolved?_

> It's hard to know what you don't know, the best alternative may not be fully known until costly implementation and measurement, and the pragmatic balance of exploration vs decision could differ according to the likelihood of gains from further exploration, measurement costs, and the priorities at hand.

### Constraints (optional)

_Prompt: What do solutions to this problem have to satisfy?_

> Ensure the selection of the best alternative applies the relevant ideals of the intent owner and how they would choose if they were omniscient. Fit the scope and specification of the solution and its containing intent. Explore efficiently through incremental updates to applied knowledge. Leverage a pragmatic balance of exploration cost, opportunity cost, and long-term benefits that are also served by short-term benefits.

### Workarounds (optional)

_Prompt: What solutions or workarounds already attempt to address the problem?_

> Brainstorming, debate, seeking alternative perspectives, and comparison on metrics.

## Ideal: Optimized human value (`ideal-review-by-metric`)

### Name

_Prompt: What's a combined noun with adjective that represents the ideal's direction of interest?_

> Optimized human value

### Principle

_Prompt: What foundational assumed truth or value does this ideal establish? This is a descriptive principle (not a command). (One-liner: it is shown next to the name wherever records are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.

### State description

_Prompt: Use descriptive language to capture what the intent owner notices once the ideal is reached, with their feelings implied by word choice so the reader can step inside the experience._

> I see a complex system of moving gears in front of me, segmented into connected components of smaller gear systems. At the center is a component labeled metric, and all other components are solutions. A drive gear in the center of the metric component moves the whole system. I notice that outer edges of the metric's gear system are causing a connecting gear between the metric and a solution to get stuck, and I can easily slide gears around and change their speed and size. I change configurations of the metric's gears until it doesn't cause gears connecting components to get stuck. Then I notice I can move around components and create or remove components, and some solutions are built of connecting components surrounding an inner metric. I notice some gears in solutions that aren't making a difference and make changes to the gears to improve their contribution to the overall system. Then I find my perspective zooming out until I see the gear system inside a heart, and then zoom out further to see a body of connected gear components. I realize it's my own body.

### Hints of measurement

_Prompt: How would you know this ideal is reached? Note: These inform metrics of solutions, but a solution's scope does not necessarily fulfill everything within the scope of the ideal._

> Posterior probabilities of the likelihood of a normalized unit of value of the intent owner's contribution across all specifications and implementations' artifacts, move towards a higher ranking of metrics, with root metrics having the highest eventual value.

## Solution: Pragmatic optimization (`esoi-optimization`)

### Name

_Prompt: What's a name that describes the type of solution it is?_

> Pragmatic optimization

### Description

_Prompt: What is the solution's unique value proposition, which justifies its existence? (Consider how it differs from other solutions, without explicitly stating anything about other solutions)_

> Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. Components within a solution are solutions within an implementation that is a sub-intent, not different implementations playing different roles at the same time. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics; since metrics result in convergence, all solutions differ in authoritative metric, but this difference can be through parameters of the same metric solution. ESOI's library of tools supports the automation of all of these points.

### Purpose

_Prompt: An inspiring sentence which clarifies the niche of utility that the solution serves without enumerating use cases. Start with a verb and name who or what it serves where relevant._

> Scale the value of the intent owner's contributions.

### Approach

_Prompt: An inspiring sentence and normative principle which clarifies how the solution solves problems, which applies to every implementation. This is also the solution's human-readable strategy statement. Start with a verb and name no actor (worded in command form like a responsibility). (One-liner: it is shown next to the name wherever records are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides. For an approach, it helps to limit it to one sentence, with careful sentence structure and word choice that summarize the strategy in one coherent flow.)_

> Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention.

### Application question (optional)

_Prompt: What question would prompt the user to choose an implementation of the solution's approach? (e.g. "What is your unifying technique?") The question should be direct, simple and unique to the particular solution, not a research question. This is how humans interacting with ESOI specify their choices and their uncertainties open to experimentation. Consider the purpose and approach fields._

> What structure would pragmatically scale the value of the intent owner's contribution?

### Application answer (optional)

_Prompt: Application Answer_

_(this example leaves it empty)_

### Certainty (optional)

_Prompt: Certainty_

_(this example leaves it empty)_

### Out of scope (optional)

_Prompt: What type of use cases is the solution intentionally avoiding, which exclusions aren't otherwise apparent or typical? (Don't explicitly name other solutions that aren't in scope)_

> The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

### Measures of success

_Prompt: What would indicate the solution is successful? Measure every aspect of the approach, and move towards all ideals this solution's scope can address. Note: These are metric solutions, with specific fields defined there. However, humans using ESOI may specify this in natural language, which AI can then translate into fully specified metrics. It also represents the ideal measurement for this solution, which may or may not match exactly to metric solutions._

> The estimated efficiency of intent owner value provided through ESOI's structure.

### Milestones

_Prompt: What are the solution's priorities in order? Every solution specifies at least one. Each milestone is a value or tier of one or more metrics; this doesn't have to be the authoritative metric directly but it should relate to it. End condition (optional): Condition for the milestone to no longer be a priority (date or other circumstance), at which point it's archived. Met: Whether the milestone has been reached, and when. Target completion time (optional): Planned completion date and time (which other dependent milestones may rely on). May be a date or a specific minute of a date where precision is needed._

> 1. All of 7 simulated AIs have measureable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines. 2. All of 7 humans indicate the same, and any previous feedback to the contrary has been addressed and re-evaluated on the same person if available. 3. A formal research study of 30 or more participants finds that the efficiency of human value improves as a result of ESOI compared to top alternative frameworks.

### Knowledge (optional)

_Prompt: What knowledge informs the solution's definition or implementations? This can be a list of many items, including chosen assumptions, best guesses, evidence, theories, or perspectives which inform the solution or its implementations._

- Whether to keep exploring alternatives or act on the best known one is a trade-off with a mathematical treatment, so the balance can be reasoned about instead of guessed. _(theory; Exploration versus exploitation in multi-armed bandits: Robbins 1952; Sutton and Barto, Reinforcement Learning, 2018)_
- A measurement is worth running only when what it could change in the decision is worth more than it costs. _(theory; Value of information: Howard, Information Value Theory, 1966)_
- A measure used as a target drifts from what it stood for, so a metric's representation of the intent owner must itself keep being improved. _(theory; Goodhart 1975; Campbell 1979)_
- Screening many alternatives cheaply and spending more only on those that survive finds the best one at a fraction of the cost of measuring all of them fully. _(evidence; Successive halving and Hyperband: Jamieson and Talwalkar 2016; Li et al. 2018)_
- Decisions hold up better against one combined criterion fixed before alternatives are compared than against several metrics weighed after the results are seen. _(evidence; Overall evaluation criterion: Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments, 2020)_
- Those who depend on a part can trust its interface while what is inside it changes. _(theory; Information hiding: Parnas, On the Criteria To Be Used in Decomposing Systems into Modules, 1972)_
- A system's structure can be guided over time by automated measures of what it is meant to achieve. _(perspective; Fitness functions: Ford, Parsons and Kua, Building Evolutionary Architectures, 2017)_
- What an intent owner values for one solution can be approximated well enough by a single weighted metric to choose between implementations. _(assumption; Chosen by the author; principle 2 and the Metric definition in the skill)_

### Tags (optional)

_Prompt: What classifications may be necessary to avoid risk? Risk Addressed: Every tag should name what risk it mitigates, which are linked problems, whether from the same intent as the solution or from other intents (such as R1-R4 below which are problems defined for ESOI). Tags are not problems themselves; they help mitigate structural problems such as through tagging topics or types of technology used. Note: Possible risks (structural problems): R1 (duplication): Adding a new solution that duplicates an existing one. R2 (opportunity): Not leveraging the benefits of an existing solution, such as partial overlap of purpose. R3 (dependency): Not being aware of solutions that need to change definition or implementation due to something else changing. R4 (mistake): Using a solution when it should not be for the particular use case._

- measurement: mitigates prob-duplicate-solution, prob-existing-solution-unused
- selection: mitigates prob-duplicate-solution, prob-existing-solution-unused
- root-structure: mitigates prob-dependents-unaware-of-change
- human-interaction: mitigates prob-solution-misused

### Parameters (optional)

_Prompt: Parameters_

> The project folder.

### Inputs (optional)

_Prompt: Inputs_

> An intent owner, an intent

### Outputs (optional)

_Prompt: Outputs_

> The optimal fulfilling of the intent

### Effects (optional)

_Prompt: Effects (other than outputs)_

> Reads the project's records and results; writes nothing.

### Usage notes (optional)

_Prompt: Other information on when and how to use the solution_

> `esoi.run("esoi-optimization", ".")` returns the report of each part.
