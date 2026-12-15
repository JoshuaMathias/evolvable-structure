# Field examples

Read this when you write or review the fields of an intent, a problem, an ideal, a solution, an implementation or a metric (its cascading conditionals included). For each field: the template's prompt, then the example its author went through field by field and confirmed. The examples are ESOI's own specifications (so they stay neutral), copied from the ESOI repository's `docs/reference/field-examples.md`, which is generated from them; refresh this file from that page with `esoi skill refresh-examples --source <this skill's folder>`. The examples show a level of care to match, not a length or a number of sentences to copy: how long a one-liner should be is decided by the specification quality metric, and only an approach is best kept to one sentence of careful structure.

## Intent: Evolvable Structure that Optimizes Intent (ESOI) (`esoi`)

### Name

_Prompt: What is a specific phrase which distinguishes the topic of the intent from other intents?_

> Evolvable Structure that Optimizes Intent (ESOI)

### Vision statement

_Prompt: What is this intent manifesting in present tense? e.g. "I am ..." or "The world is ..." Any subject and verb can be used. (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the impact of contributions.

<details><summary>What it replaced</summary>

> Every intention is operationalized as an evolvable structure that optimizes the fulfilling of that intent.

</details>

### Opportunities (optional)

_Prompt: What potential or creativity is inspired by this intent?_

> A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

### Owner (optional)

_Prompt: Who has the intent or is currently responsible for it?_

> Joshua Mathias

### Background (optional)

_Prompt: What information about the intent's creator or current owner, could inform how this intent is specified?_

> Joshua's exceptional expertise is framed here as evolvable structure. He's had a naturally strong desire for this and focus on it throughout his career, demonstrated by his work as an entrepreneur such as Reusability Collaboratory, Writealyze, Cantr, Spiritual Data, his approach to science and personalization, and many other things. Evolvable structure is a central point where his other skills such as recommendation systems, personalization systems, project management, translation systems, and even hypnosis and coaching come together. Consequently, his perspective is a (limited) source of truth which is informing AI how to behave. This perspective provides the intention for which the ESOI is an implementation.

<details><summary>What it replaced</summary>

> Joshua's exceptional expertise is framed here as evolvable structure. He's had a naturally strong desire for this and focus on it throughout his career, demonstrated by his work as an entrepreneur such as Reusability Collaboratory, Writealyze, Cantr, Spiritual Data, his approach to science and personalization, and many other things. This skill is a central point where his other skills such as recommendation systems, personalization systems, project management, translation systems, and even hypnosis and coaching come together. Consequently, his perspective is a (limited) source of truth which is informing AI how to behave. This perspective provides the intention for which the ESOI is an implementation.

</details>

### Solution coherence (optional)

_Prompt: What is a paragraph which describes how all the intent's solutions fit together to accomplish the intent's vision statement?_

> Framework application establishes the framework as the root structure of an intent by putting each of the other four solutions in place, after which the four work with each other directly. It begins with the intent in its owner's words, which Pragmatic understanding turns into an intent specification that others can act on as the owner would. It places that specification, and what is built toward it, in the network of Evolvable structure, where everything implemented has a purpose and the next priority is clear. It gives each solution an authoritative metric through Pragmatic optimization, which determines the best implementation of each and so raises the value of every contribution. It connects those who depend on each solution through Adaptable operation, which puts the selected implementation to use for all of them and so extends the reach of every contribution. Understanding writes, finds and corrects specifications in the network that structure holds, has its own ways of specifying compared by optimization, and receives the best of them through operation. Structure is kept readable and correctable for people by understanding, verifies each metric's tiers and results as optimization reads them, and through operation both verifies each selection and receives the best implementation of its own solutions. Optimization reads each solution, its implementations and its metric from structure, measures every alternative as operation would serve it, and finds through understanding the specifications that a piece of work concerns. Operation reads each solution's selection from structure and lets a dependent verify a newly selected implementation on its own metric through optimization; it draws nothing from understanding directly. An intention that is understood and held in a root structure is operationalized, and the value of each contribution multiplied by its reach is the impact that the vision scales; because the next priority and the measure of better are both specified, an intent owner sees the whole continue to progress with little of their input.

### Solution diagram (optional)

_Prompt: How are solutions connected in the intent's implementation, what is transferred in each edge, and in what direction?_

```mermaid
flowchart LR
    A["Framework application"];
    U["Pragmatic understanding"];
    S["Evolvable structure"];
    O["Pragmatic optimization"];
    R["Adaptable operation"];
    U -->|"An intent specification that others can act on as the owner would"| A;
    S -->|"The network in which everything implemented has a purpose and the next priority is clear"| A;
    O -->|"The best implementation of each solution, determined by its authoritative metric"| A;
    R -->|"The selected implementation, put to use for all who depend on its solution"| A;
    S -->|"The network in which specifications are written, found and corrected"| U;
    O -->|"The comparison of understanding's own ways of specifying"| U;
    R -->|"The best implementation of each of understanding's own solutions"| U;
    U -->|"The readable form of the network, and the corrections people make to it"| S;
    O -->|"Each metric's tiers and results, to be verified"| S;
    R -->|"Each selection as it resolves, and the best implementation of each of structure's own solutions"| S;
    S -->|"Each solution, its implementations and its metric"| O;
    R -->|"Each alternative, served as it would be used, to be measured"| O;
    U -->|"The specifications that a piece of work concerns"| O;
    S -->|"Each solution's selection"| R;
    O -->|"Verification of a newly selected implementation on a dependent's own metric"| R
```

<details><summary>Raw text</summary>

```text
flowchart LR; A["Framework application"]; U["Pragmatic understanding"]; S["Evolvable structure"]; O["Pragmatic optimization"]; R["Adaptable operation"]; U -->|"An intent specification that others can act on as the owner would"| A; S -->|"The network in which everything implemented has a purpose and the next priority is clear"| A; O -->|"The best implementation of each solution, determined by its authoritative metric"| A; R -->|"The selected implementation, put to use for all who depend on its solution"| A; S -->|"The network in which specifications are written, found and corrected"| U; O -->|"The comparison of understanding's own ways of specifying"| U; R -->|"The best implementation of each of understanding's own solutions"| U; U -->|"The readable form of the network, and the corrections people make to it"| S; O -->|"Each metric's tiers and results, to be verified"| S; R -->|"Each selection as it resolves, and the best implementation of each of structure's own solutions"| S; S -->|"Each solution, its implementations and its metric"| O; R -->|"Each alternative, served as it would be used, to be measured"| O; U -->|"The specifications that a piece of work concerns"| O; S -->|"Each solution's selection"| R; O -->|"Verification of a newly selected implementation on a dependent's own metric"| R
```

</details>

## Problem: Best alternative unknown (`prob-best-alternative-unknown`)

### Name (optional)

_Prompt: What's a phrase that would remind you of this problem?_

> Best alternative unknown

### Description

_Prompt: What is the problem? (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.

<details><summary>What it replaced</summary>

> Most parts of a system can be done several ways (a model tier, a router, a retrieval method), and the one in use was chosen by whoever wrote it, not by evidence. When a better alternative appears, the evidence that it is better is seldom gathered, and making it the default is a manual change someone has to remember.

Lesson: Write at the level of the intent, in the intent owner's terms. A specification says what is meant, not how the current code does it. Mechanics, tools and product names belong in an implementation's artifacts.

</details>

### Who has it

_Prompt: Who or what has the problem?_

> Intent owners and those who rely on the product of their intention.

<details><summary>What it replaced</summary>

> Maintainers and AI agents choosing or changing an implementation; Joshua, who wants the best implementation used automatically.

Lesson: Who has it names people by their relation to the intent (its owners, those who rely on what it produces), not by job role.

</details>

### Significance

_Prompt: Why does this problem matter and what is the size or degree of impact?_

> On one extreme, progress is blocked on analysis paralysis; on the other extreme, there is huge opportunity cost due to not applying a better alternative.

<details><summary>What it replaced</summary>

> Quality and cost depend on these choices. Real examples found once measured: a model priced at the wrong rate, a router kept although a cheaper one scored as well.

Lesson: Significance states the degree of harm, across its range where there are two ways to fail, not an anecdote.

</details>

### Impediment (optional)

_Prompt: Why was the problem not already resolved?_

> It's hard to know what you don't know, the best alternative may not be fully known until costly implementation and measurement, and the pragmatic balance of exploration vs decision could differ according to the likelihood of gains from further exploration, measurement costs, and the priorities at hand.

<details><summary>What it replaced</summary>

> Model output is noisy, costs swing with caching, good test cases are expensive to write, live runs cost money, and "best" differs per use case.

Lesson: Impediment gives the reason inherent to the problem, the one that would remain if today's tools changed.

</details>

### Constraints (optional)

_Prompt: What do solutions to this problem have to satisfy?_

> Ensure the selection of the best alternative applies the relevant ideals of the intent owner and how they would choose if they were omniscient. Fit the scope and specification of the solution and its containing intent. Explore efficiently through incremental updates to applied knowledge. Leverage a pragmatic balance of exploration cost, opportunity cost, and long-term benefits that are also served by short-term benefits.

### Workarounds (optional)

_Prompt: What solutions or workarounds already attempt to address the problem?_

> Brainstorming, debate, seeking alternative perspectives, and comparison on metrics.

<details><summary>What it replaced</summary>

> Ad hoc evaluation scripts, public benchmarks, eval tools (promptfoo, OpenAI Evals, LangSmith), A/B testing platforms, experiment trackers. They measure, but do not tie the result to which implementation runs.

Lesson: Workarounds are what people already do about the problem in general, not a list of products.

</details>

## Ideal: Optimized human value (`ideal-review-by-metric`)

### Name

_Prompt: What's a combined noun with adjective that represents the ideal's direction of interest?_

> Optimized human value

<details><summary>What it replaced</summary>

> Review by metric

Lesson: An ideal's name is the value itself as a noun with an adjective, never the mechanism that serves it.

</details>

### Principle

_Prompt: What foundational assumed truth or value does this ideal establish? This is a descriptive principle (not a command). (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.

<details><summary>What it replaced</summary>

> People can steer by reviewing problems, ideals, metrics and results alone, without needing to read implementations; anyone may still review or improve an implementation, and that still adds value.

Lesson: An ideal's principle states a foundational truth or value descriptively. It is not a command.

</details>

### State description

_Prompt: Use descriptive language to capture what the intent owner notices once the ideal is reached, with their feelings implied by word choice so the reader can step inside the experience._

> I see a complex system of moving gears in front of me, segmented into connected components of smaller gear systems. At the center is a component labeled metric, and all other components are solutions. A drive gear in the center of the metric component moves the whole system. I notice that outer edges of the metric's gear system are causing a connecting gear between the metric and a solution to get stuck, and I can easily slide gears around and change their speed and size. I change configurations of the metric's gears until it doesn't cause gears connecting components to get stuck. Then I notice I can move around components and create or remove components, and some solutions are built of connecting components surrounding an inner metric. I notice some gears in solutions that aren't making a difference and make changes to the gears to improve their contribution to the overall system. Then I find my perspective zooming out until I see the gear system inside a heart, and then zoom out further to see a body of connected gear components. I realize it's my own body.

<details><summary>What it replaced</summary>

> Joshua opens one sheet, sees each solution's ideal, metric, current result and verdict, corrects any of them there, and the correction reaches the source.

Lesson: An ideal's state description is an experience the owner notices, told so the reader can step inside it. Imagery and first person are welcome; feelings are implied by word choice.

</details>

### Hints of measurement

_Prompt: How would you know this ideal is reached? Note: These inform metrics of solutions, but a solution's scope does not necessarily fulfill everything within the scope of the ideal._

> The posterior probability that a normalized unit of the intent owner's contribution yields the most value (according to the metric of its containing solution, if applicable), estimated across all specifications and implementations' artifacts, shifts towards contributions to metrics ranking higher, with root metrics having the highest eventual value (not necessarily immediate).

<details><summary>What it replaced</summary>

> Posterior probabilities of the likelihood of a normalized unit of value of the intent owner's contribution across all specifications and implementations' artifacts, move towards a higher ranking of metrics, with root metrics having the highest eventual value.

</details>

## Solution: Pragmatic optimization (`esoi-optimization`)

### Name

_Prompt: What's a name that describes the type of solution it is?_

> Pragmatic optimization

<details><summary>What it replaced</summary>

> Optimization

</details>

### Description

_Prompt: What is the solution's unique value proposition, which justifies its existence? (Consider how it differs from other solutions, without explicitly stating anything about other solutions)_

> Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. A solution's components are not implementations playing different roles at once: They are solutions within a single implementation, which is a sub-intent. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics. Because optimizing on a metric makes implementations converge, every solution's authoritative metric differs from every other's, though the difference may lie only in the parameters of a shared metric solution. Automation supports all of these points.

<details><summary>What it replaced</summary>

> Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. Components within a solution are solutions within an implementation that is a sub-intent, not different implementations playing different roles at the same time. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics; since metrics result in convergence, all solutions differ in authoritative metric, but this difference can be through parameters of the same metric solution. ESOI's library of tools supports the automation of all of these points.

</details>

### Purpose

_Prompt: An inspiring sentence which clarifies the niche of utility that the solution serves without enumerating use cases. Start with a verb and name who or what it serves where relevant._

> Scale the value of the intent owner's contributions.

<details><summary>What it replaced</summary>

> Make each solution run the implementation the evidence shows is best, with evidence that is trustworthy, current and worth what it cost.

Lesson: A solution's purpose is short: a verb, and who or what is served.

</details>

### Approach

_Prompt: An inspiring sentence and normative principle which clarifies how the solution solves problems, which applies to every implementation. This is also the solution's human-readable strategy statement. Start with a verb and name no actor (worded in command form like a responsibility). (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides. For an approach, it helps to limit it to one sentence, with careful sentence structure and word choice that summarize the strategy in one coherent flow.)_

> Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs decision.

<details><summary>What it replaced</summary>

> Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention.

</details>

### Out of scope (optional)

_Prompt: What type of use cases is the solution intentionally avoiding, which exclusions aren't otherwise apparent or typical? (Don't explicitly name other solutions that aren't in scope)_

> The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

<details><summary>What it replaced</summary>

> Keeping records true; serving the selected implementation inside a program; teaching.

Lesson: Out of scope says what the solution is not, where that is not obvious. It does not list what its siblings do.

</details>

### Measures of success

_Prompt: What would indicate the solution is successful? Measure every aspect of the approach, and move towards all ideals this solution's scope can address. Note: These are metric solutions, with specific fields defined there. However, humans using ESOI may specify this in natural language, which AI can then translate into fully specified metrics. It also represents the ideal measurement for this solution, which may or may not match exactly to metric solutions._

> The estimated efficiency of intent owner value provided through ESOI's structure.

<details><summary>What it replaced</summary>

> Each solution's selected implementation is the measured winner or a declared tie, on evidence that is current and traceable. Standing conditions: each part reports on a project in one read-only call.

</details>

### Milestones

_Prompt: What are the solution's priorities in order? Every solution specifies at least one. Each milestone is a value or tier of one or more metrics; this doesn't have to be the authoritative metric directly but it should relate to it. End condition (optional): Condition for the milestone to no longer be a priority (date or other circumstance), at which point it's archived. Met: Whether the milestone has been reached, and when. Target completion time (optional): Planned completion date and time (which other dependent milestones may rely on). May be a date or a specific minute of a date where precision is needed._

> 1. All of 7 simulated AI intent owners have measurable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines. 2. All of 7 humans indicate the same, and any previous feedback to the contrary has been addressed and re-evaluated on the same person if available. 3. A formal research study of 30 or more participants finds that the efficiency of human value improves as a result of ESOI compared to top alternative frameworks.

<details><summary>What it replaced</summary>

> 1. All of 7 simulated AIs have measureable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines. 2. All of 7 humans indicate the same, and any previous feedback to the contrary has been addressed and re-evaluated on the same person if available. 3. A formal research study of 30 or more participants finds that the efficiency of human value improves as a result of ESOI compared to top alternative frameworks.

</details>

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

> The lowest tiers of solution metrics that determine switching to the best implementations.

<details><summary>What it replaced</summary>

> The metric and its tiers for each solution.

> The project folder.

</details>

### Inputs (optional)

_Prompt: Inputs_

> An intent, an intent owner.

<details><summary>What it replaced</summary>

> An intent owner, an intent

> A project folder.

Lesson: Inputs and outputs are stated at the level of the intent when the solution is structure and not a single call.

</details>

### Outputs (optional)

_Prompt: Outputs_

> The current best implementations of intent solutions.

<details><summary>What it replaced</summary>

> The optimal fulfilling of the intent

> One read-only report from each part: components measured, what a run costs, the standings, the proposals and the metric readings.

Lesson: Inputs and outputs are stated at the level of the intent when the solution is structure and not a single call.

</details>

### Effects (optional)

_Prompt: Effects (other than outputs)_

> Solution owners are informed of implementation gaps. Intent owners are informed where their contribution would be most valuable.

<details><summary>What it replaced</summary>

> The implementation in use changes to the one its metric ranks best.

> Reads the project's records and results; writes nothing.

</details>

### Usage notes (optional)

_Prompt: Other information on when and how to use the solution_

_(this example leaves it empty)_

<details><summary>What it replaced</summary>

> `esoi.run("esoi-optimization", ".")` returns the report of each part.

</details>

### Application question (optional)

_Prompt: What question would prompt the end user to choose values for the parameters and inputs of the solution's interface? (e.g. "What is your unifying technique?") The question should be direct, simple and unique to the particular solution, not a research question. This is how humans interacting with ESOI specify their choices and their uncertainties open to experimentation, and for technical solutions it translates to a function call. Consider the purpose and approach fields._

> What intent do you want to make progress on, and who will own its progress?

<details><summary>What it replaced</summary>

> What structure would pragmatically scale the value of the intent owner's contribution?

</details>

### Application answer (optional)

_Prompt: Application Answer_

_(this example leaves it empty)_

### Certainty (optional)

_Prompt: Certainty_

_(this example leaves it empty)_

## Implementation: ESOI library's optimization tools (`optimization`)

### Name

_Prompt: What is a specific phrase which distinguishes the topic of the intent from other intents?_

> ESOI library's optimization tools

<details><summary>What it replaced</summary>

> Implementations Chosen on Evidence

Lesson: Where the owner writes or picks his own words, they are used verbatim; only clear typos are corrected.

</details>

### Vision statement

_Prompt: What is this intent manifesting in present tense? e.g. "I am ..." or "The world is ..." Any subject and verb can be used. (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> The best known implementation of every solution is selected automatically by a metric that represents its intent owner, all who depend on the solution benefit by default, and implementations keep improving through immediate improvement and a pragmatic balance of exploration vs decision.

### Opportunities (optional)

_Prompt: What potential or creativity is inspired by this intent?_

> Because the same tools serve any system, what one system learns could serve every other: a metric refined by one intent owner, or an alternative measured in one project, could become the starting point wherever a like solution appears. Optimization could also reach beyond software to anything a metric can represent, such as a way of teaching or what an organization offers.

### Solution coherence (optional)

_Prompt: What is a paragraph which describes how all the intent's solutions fit together to accomplish the intent's vision statement?_

> Each solution here supplies one thing that continuous improvement by metric needs: a metric that represents its intent owner, alternatives worth comparing, results that can be trusted, measuring only where it is worth its cost, a sound determination of the best, its selection by default, and an account of what each piece of work changed. Metric refinement holds each metric to its intent owner's own judgement, and keeps the owner's ratings on the scale that Cascading comparison defines. Alternative exploration widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. Before anything is spent, Real measurement asks whether the run is worth its cost, which Measurement policy decides. Real measurement also shows, by the worse implementations that Discriminating cases supplies, that a metric rates a worse implementation lower, and adds each result to the log that Cascading comparison reads. To decide what is worth measuring, Measurement policy learns which results still describe what they measured from Result currency, and turns for what others have already measured to Public evidence. Public evidence grades what others report and sets each grade beside the standings that Cascading comparison holds. Cascading comparison reads each solution, its implementations and its metric from Intent registry, and determines the best implementation tier by tier, stating how certain its lead is. Automatic promotion makes that implementation its solution's selection, acting only on a lead determined by Cascading comparison and only on results that were produced on the same cases by Real measurement; Contextual selection then serves the selection to all who depend on the solution. Measured improvement finds the solution a request serves through Specification search, directs the work to that solution's next priority, and shows what the work changed in the metric. For each reading, Measured improvement takes the metric's latest result from the log of Cascading comparison when Result currency judges that result current, and otherwise makes an offline run through Real measurement within the limits of Measurement policy. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending.

### Solution diagram (optional)

_Prompt: How are solutions connected in the intent's implementation, what is transferred in each edge, and in what direction?_

```mermaid
flowchart LR
    MR["Metric refinement"];
    AE["Alternative exploration"];
    RM["Real measurement"];
    DC["Discriminating cases"];
    MP["Measurement policy"];
    RC["Result currency"];
    PE["Public evidence"];
    CC["Cascading comparison"];
    AP["Automatic promotion"];
    MI["Measured improvement"];
    IR["Intent registry"];
    CS["Contextual selection"];
    SS["Specification search"];
    CC -->|"The scale on which an intent owner rates a metric"| MR;
    MR -->|"The intent owner's ratings of each metric"| CC;
    IR -->|"Each solution, its implementations and its metric"| CC;
    DC -->|"Whether the metric rated each worse implementation lower"| RM;
    MP -->|"Whether a run is worth its cost"| RM;
    RM -->|"Results kept with what produced them"| CC;
    RC -->|"Which results still describe what they measured"| MP;
    PE -->|"Graded evidence that others measured"| MP;
    CC -->|"The standings of one's own results"| PE;
    CC -->|"The implementation determined best and how certain its lead is"| AP;
    RM -->|"The results behind a determination, on the same cases"| AP;
    SS -->|"The solution a request serves"| MI;
    CC -->|"The latest result of a solution's metric"| MI;
    RC -->|"Whether that result is still current"| MI;
    RM -->|"An offline reading of the metric"| MI;
    MP -->|"The limits of an offline reading"| MI
```

<details><summary>Raw text</summary>

```text
flowchart LR; MR["Metric refinement"]; AE["Alternative exploration"]; RM["Real measurement"]; DC["Discriminating cases"]; MP["Measurement policy"]; RC["Result currency"]; PE["Public evidence"]; CC["Cascading comparison"]; AP["Automatic promotion"]; MI["Measured improvement"]; IR["Intent registry"]; CS["Contextual selection"]; SS["Specification search"]; CC -->|"The scale on which an intent owner rates a metric"| MR; MR -->|"The intent owner's ratings of each metric"| CC; IR -->|"Each solution, its implementations and its metric"| CC; DC -->|"Whether the metric rated each worse implementation lower"| RM; MP -->|"Whether a run is worth its cost"| RM; RM -->|"Results kept with what produced them"| CC; RC -->|"Which results still describe what they measured"| MP; PE -->|"Graded evidence that others measured"| MP; CC -->|"The standings of one's own results"| PE; CC -->|"The implementation determined best and how certain its lead is"| AP; RM -->|"The results behind a determination, on the same cases"| AP; SS -->|"The solution a request serves"| MI; CC -->|"The latest result of a solution's metric"| MI; RC -->|"Whether that result is still current"| MI; RM -->|"An offline reading of the metric"| MI; MP -->|"The limits of an offline reading"| MI
```

</details>

### Description

_Prompt: What are the implementation's design choices and unique value proposition, to achieve the purpose of its solution? (Consider how it differs from other existing or potential alternatives, without explicitly stating anything about other implementations)_

> An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked.

<details><summary>What it replaced</summary>

> The flow calls the one-line entry of each part of Optimization in turn and gathers what each reports; the parts are typed needs, so each one can be replaced without changing the flow.

Lesson: An implementation's description covers what its solution's specification expects of it, built or not, in that specification's language.

</details>

### Advantages

_Prompt: Advantages_

> The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit. The automation tools and associated documentation make it efficient for AI to continuously iterate on a human intent, while ensuring ESOI is appropriately applied. The automated display of ESOI specifications and tracking of human corrections facilitates human intervention.

<details><summary>What it replaced</summary>

> One call shows what is measured, what it costs, who leads and what would be promoted, and each part can be measured and replaced on its own.

Lesson: Advantages and disadvantages are about the implementation as a whole and what distinguishes it from alternatives. They are read when choosing which implementation to build, so they never describe current status, restate the approach, or describe the metric. What brings each advantage must be clear.

</details>

### Disadvantages

_Prompt: Disadvantages_

> It pursues whatever the metric says, so a metric that misrepresents the owner is optimized just as faithfully. Its automation reaches only what a program can run; elsewhere a person applies the documentation by hand. A project must adopt the library's conventions and specification layout before it benefits.

<details><summary>What it replaced</summary>

> A specification of the order only: it adds no behaviour of its own, so its value is the clarity of the hierarchy.

Lesson: Advantages and disadvantages are about the implementation as a whole and what distinguishes it from alternatives. They are read when choosing which implementation to build, so they never describe current status, restate the approach, or describe the metric. What brings each advantage must be clear.

</details>

### Artifacts (optional)

_Prompt: What are references to the implementation's tangible existence in the real world? Note: Only optional when the implementation is at the idea consideration phase only or for the human writing of specifications. It is not always technical, however, such as a writing technique applied to different parts of an essay._

> implementations/python/esoi/optimization/flow.py::OptimizationFlow | the entry that calls each tool in turn;implementations/python/esoi/optimization/ | the tools themselves, one folder per solution;$ esoi run | measures one implementation on a solution's cases;$ esoi leaderboard | ranks the implementations of each solution;$ esoi cascade | shows a metric's tiers and what to run next;$ esoi select | shows or switches the implementation in use;docs/how-to/ | how each tool is applied;`esoi.run("esoi-optimization", ".")` | the call from code that returns the report of each tool

## Metric: Intent owner value efficiency (`metric-intent-owner-value-efficiency`)

### Name

_Prompt: What's a name that clarifies what is being measured?_

> Intent owner value efficiency

### Purpose

_Prompt: A statement of what the metric ensures, specifically and comprehensively yet simply stated. This statement does not need to enumerate its current implementation, rather it encapsulates an intention to measure. (When a metric is a solution, this is its solution purpose field) (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

<details><summary>What it replaced</summary>

> Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.

</details>

### Record

_Prompt: What is recorded as the metric to compare implementations?_

> The average normalized increase in intent fulfilment divided by the normalized resources spent by the intent owner, over all intent owners evaluated (each intent owner represented as average of multiple intents where applicable).

### Limitations (optional)

_Prompt: What can the metric not see, or what could it reward wrongly?_

> Value and contribution are estimates, so the metric inherits the judgement of whoever estimates them. A simulated owner contributes differently from a person. Value that arrives after the measured period is not seen.

### Cascading conditionals (optional)

_Prompt: If specified, this ordered list is used when running the authoritative metric and cheaper or prioritized metrics are earlier in the list to determine whether it's worth running subsequent metrics. Each item (conditional) in the list defines (1) the parameters of one of the solution's metrics (e.g. scale, or simulation vs real) and (2) the required value of the metric in order to move onto the next conditional, and optionally (3) other conditions required before it's worth running the metric for that stage of the list. If the metrics are reused with the same parameters across conditionals (each conditional may combine multiple metrics), then this metric is not rerun when executing the subsequent conditional._

- **idea** (kind=idea, scale=specification-quality, tier=1)
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an intent owner's contributions fulfill as much of their intent as possible for the resources they spend, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- **form** (sample=full, real=no, gate=all-pass, tier=2)
  - **Instruction**: A check with no cost that each solution has one authoritative metric and that its best-scoring implementation is the one selected.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- **one-owner** (sample=sample:1, real=yes, gate=all-pass, tier=3)
  - **Instruction**: One simulated AI intent owner pursues one intent with ESOI's structure and with the best available baseline.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass**: The value is above the baseline's.
  - **When**: After the form tier passes.
- **thirty-owners** (sample=sample:30, real=yes, gate=all-pass, tier=4)
  - **Instruction**: Thirty diverse simulated AI intent owners do the same, stopping at the first failure, so the first seven passing is reached on the way.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass**: All improve.
  - **When**: After one owner passes; extended beyond thirty where that is worth its cost before people are asked.
- **seven-people** (sample=sample:7, real=yes, gate=all-pass, tier=5, by=human)
  - **Instruction**: Seven people use ESOI's structure and indicate whether the efficiency and value of their contributions improved; any earlier feedback to the contrary is addressed and re-evaluated with the same person where available.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **Pass**: All seven indicate improvement.
  - **When**: After thirty owners pass.
- **study** (sample=sample:30, real=yes, tier=final, by=human)
  - **Instruction**: A formal research study of thirty or more participants compares ESOI with top alternative frameworks.
  - **Rating**: Intent fulfilment is the intent owner's estimate, from none to complete, of how far the intent's ideals are reached. Resources are the owner's own time and attention. Both are normalized against the same owner's estimates for the best available baseline.
  - **When**: After seven people pass.

### Expiration (optional)

_Prompt: When do metrics need to be rerun? Never by default, and ESOI projects can have a default which individual metrics can override._

> Results expire when the structure's standard changes how an intent owner contributes or how solutions are optimized; a tier's result otherwise stands.

## Metric: Specification quality (`metric-specification-quality`)

### Name

_Prompt: What's a name that clarifies what is being measured?_

> Specification quality

### Purpose

_Prompt: A statement of what the metric ensures, specifically and comprehensively yet simply stated. This statement does not need to enumerate its current implementation, rather it encapsulates an intention to measure. (When a metric is a solution, this is its solution purpose field) (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

### Record

_Prompt: What is recorded as the metric to compare implementations?_

> The weighted average of the three ratings (half precision, half efficiency and clarity).

### Limitations (optional)

_Prompt: What can the metric not see, or what could it reward wrongly?_

> It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.

### Cascading conditionals (optional)

_Prompt: If specified, this ordered list is used when running the authoritative metric and cheaper or prioritized metrics are earlier in the list to determine whether it's worth running subsequent metrics. Each item (conditional) in the list defines (1) the parameters of one of the solution's metrics (e.g. scale, or simulation vs real) and (2) the required value of the metric in order to move onto the next conditional, and optionally (3) other conditions required before it's worth running the metric for that stage of the list. If the metrics are reused with the same parameters across conditionals (each conditional may combine multiple metrics), then this metric is not rerun when executing the subsequent conditional._

- **self-rating** (kind=idea, scale=specification-quality, tier=1, by=either)
  - **Instruction**: The writer rates the specification on the specification quality scale, with no blind rater. A whole intent is rated the same way, as all the specifications directly in the intent container; this is the most important measurement.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Each time a specification is written or changed.
- **review** (kind=idea, scale=specification-quality, tier=2, by=either)
  - **Instruction**: A rater that did not write the specification rates it blind on the same scale.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Only when improving the specification is the current task, or the specification is worth it as a foundation for other work expected.
- **trial** (sample=full, real=yes, gate=all-pass, tier=3, by=either)
  - **Instruction**: For the set of specifications being measured, a delegate intent owner is told to apply their understanding of them. The intent owner (AI or human) rates how well it matches how they would apply the specifications. Every correction improves the specification that allowed the mistake before it is applied to the work, so the specifications continually improve.
  - **Rating**: On the metric's scale, how closely a delegate intent owner's application of the specifications matches how the intent owner would apply them. Full: The owner would change nothing. Sound: The owner would change only what is unlikely to affect the outcome. Partial: The owner corrects something likely to affect the outcome. Slight: The owner corrects most of it. Absent: The delegate acted against what the owner meant. The human intent owner's rating most often comes implicitly: Each correction they give to a delegate's work on the intent is translated into a rating of the specifications that work rested on. Where there is no human feedback, an AI intent owner rates instead, from the parent intent's perspective; the highest intent's perspective has the highest priority, and AI can simulate it. A human's rating overrides an AI's.
  - **Pass**: Sound or Full.
  - **When**: Whenever a delegate works from the specifications. No separate run is needed: The work is the trial.
- **confirmation** (sample=full, real=yes, tier=final, by=human)
  - **Instruction**: Human intent owner ratings with optional feedback, or direct confirmation, in which case their words or the prompt they were given is used to translate the confirmation into the rating values. The human or a project-specific policy may also define a non-human intent owner delegate for confirmation.

### Expiration (optional)

_Prompt: When do metrics need to be rerun? Never by default, and ESOI projects can have a default which individual metrics can override._

> Per specification, when the language of its fields is changed.
