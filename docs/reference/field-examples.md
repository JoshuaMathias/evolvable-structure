# Field examples

For each field of an intent, a problem, an ideal, a solution and an implementation: the template's prompt, then the example its author went through field by field and confirmed, and under it (collapsed) the AI text it replaced with the lesson that taught. The examples are specifications of this repository, quoted from them by id, so this page is regenerated with the specifications and never drifts (`esoi check --write-docs`). Edit the specification, not this page.

## Implementation: Evolvable Structure that Optimizes Intent (ESOI) (`esoi`)

### Name

_Prompt: What is a specific phrase which distinguishes the topic of the intent from other intents?_

> Evolvable Structure that Optimizes Intent (ESOI)

### Vision statement

_Prompt: What is this intent manifesting in present tense? e.g. "I am ..." or "The world is ..." Any subject and verb can be used. (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the value of contributions.

<details><summary>What it replaced</summary>

> A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the impact of contributions.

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

> Apply the framework walks an intent owner from where they are to a sufficient specification, and puts the other five solutions to work along the way. It starts from Design the framework, which establishes the framework's design decisions in its author's own words. Apply the framework takes the owner's words through Communicate intent, which turns them into an intent specification that those who carry out the intent can act on as the owner would. It places that specification, and what is built toward it, in the structure that Ensure structure keeps, where everything built serves a solution and the next priority is clear. Apply the framework gives each solution an authoritative metric through Optimize intent, which determines the best implementation of each and so scales the value of every contribution. Apply the framework connects every dependent through Operate ESOI, which serves the selected implementation to everyone who depends on its solution, so each improvement reaches them without their doing anything. Because the next priority and the measure of better are both specified, an owner sees the whole keep progressing with little of their input.

### Solution diagram (optional)

_Prompt: How are solutions connected in the intent's implementation, what is transferred in each edge, and in what direction?_

> flowchart LR; n0["Apply the framework"]; n1["Design the framework"]; n2["Communicate intent"]; n3["Ensure structure"]; n4["Optimize intent"]; n5["Operate ESOI"]; n1 -->|"The framework's design decisions, in its author's own words"| n0; n2 -->|"An intent specification that others can act on as the owner would"| n0; n3 -->|"The network in which everything built serves a solution and the next priority is clear"| n0; n4 -->|"The best implementation of each solution, determined by its authoritative metric"| n0; n5 -->|"The selected implementation, served to all who depend on its solution"| n0

### Definitions (optional)

_Prompt: As an intent implements design choices, it may bring in terms that the rest of its specs use. Definitions from parent intents are inherited automatically. Terms are ordered by when they first appear in the intent's fields, including its implementation fields and the specs directly contained by the intent (not implementations of its solutions). Name: The term. Intended meaning: What the term means for the intent. External definition: External definition of the same word(s) that most closely matches the intended meaning. For multi-word terms, prefer to match multiple words but matching on a single word may suffice. References: APA-formatted reference, including URL where available. This is a list, in case multiple definitions are used to cover multiple words or to capture all the intended meaning._

_(this example leaves it empty)_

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

### Context (optional)

_Prompt: What real world signals suggest that the problem is present, and when? This can be a list of many items, with time the context occurred, and may reference relevant text from the intent background._

_(this example leaves it empty)_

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

_Prompt: Use descriptive language to capture what the intent owner notices once the ideal is reached, with their feelings implied by word choice so the reader can step inside the experience. This is embodied writing._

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

## Solution: Optimize intent (`optimize-intent`)

### Name

_Prompt: What's a name that describes the type of solution it is? Use a verb phrase so someone applying this knows what they're doing (not what the author of the solution is doing)._

> Optimize intent

<details><summary>What it replaced</summary>

> Optimization

</details>

### Approach

_Prompt: An inspiring sentence and normative principle which clarifies how the solution solves problems, which applies to every implementation. This is also the solution's human-readable strategy statement. Start with a verb and name no actor (worded in command form like a responsibility). (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides. For an approach, it helps to limit it to one sentence, with careful sentence structure and word choice that summarize the strategy in one coherent flow.)_

> Establish structure that optimizes a metric's representation of the intent owner and then optimizes the operation of the intent through the metric.

<details><summary>What it replaced</summary>

> Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention.

</details>

### Purpose

_Prompt: An inspiring sentence which clarifies the niche of utility that the solution serves without enumerating use cases. Start with a verb and name who or what it serves where relevant. This implicitly clarifies scope relative to other solutions in the same intent. Note: If purpose and approach sound like rephrasings of each other, then the purpose statement should likely be reworded: why did you choose this approach?_

> Scale the value of the intent owner's contributions.

<details><summary>What it replaced</summary>

> Make each solution run the implementation the evidence shows is best, with evidence that is trustworthy, current and worth what it cost.

Lesson: A solution's purpose is short: a verb, and who or what is served.

</details>

### Description

_Prompt: What is the solution's unique value proposition, which justifies its existence? Cover all of its decision decisions. (Consider how it differs from other solutions or potential solutions, without explicitly stating anything about other solutions)_

> Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. A solution's components are not implementations playing different roles at once: They are solutions within a single implementation, which is a sub-intent. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics. Because optimizing on a metric makes implementations converge, every solution's authoritative metric differs from every other's, though the difference may lie only in the parameters of a shared metric solution. Real world value is prioritized through immediate improvement upon learning and a pragmatic balance of exploration vs decision. Automation supports all of these points. Full policies and connotations for pragmatic optimization are described at ESOI's SKILL.md file.

<details><summary>What it replaced</summary>

> Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution. A solution represents a strategic container of improvement; those who depend on the solution trust the interface while implementations inside a solution improve or change to raise scores on the solution's metric. Whichever implementation has the best metric value is automatically selected as the current best, and those who depend on the solution by default benefit from it. A solution's components are not implementations playing different roles at once: They are solutions within a single implementation, which is a sub-intent. Exploration of alternatives is informed through the systematic diversity of consideration and perspective. Metrics use tiers of cascading conditionals to lower cost while exploring and improve metric approaches over time. Reusability of metrics is achieved through metrics also being solutions as part of a metric intent hierarchy separate from the intent of the solution it's used for, and an authoritative metric often combines multiple metrics. Because optimizing on a metric makes implementations converge, every solution's authoritative metric differs from every other's, though the difference may lie only in the parameters of a shared metric solution. Automation supports all of these points.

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

_Prompt: What are the solution's priorities in order? Every solution specifies at least one. Each milestone is either reaching a tier or specific values of outputs from one or more solutions used by the solution's metric. Milestones represent what levels of progress matter to the intent owner. End condition (optional): Condition for the milestone to no longer be a priority (date or other circumstance), at which point it's archived. Met: Whether the milestone has been reached, and when. Target completion time (optional): Planned completion date and time (which other dependent milestones may rely on). May be a date or a specific minute of a date where precision is needed._

> simulated-ai-intent [metric=metric-intent-owner-value-efficiency@tier-4] > humans-indicate-same [metric=metric-intent-owner-value-efficiency@tier-5] > formal-research-study [metric=metric-intent-owner-value-efficiency@tier-final]

<details><summary>What it replaced</summary>

> 1. All of 7 simulated AIs have measureable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines. 2. All of 7 humans indicate the same, and any previous feedback to the contrary has been addressed and re-evaluated on the same person if available. 3. A formal research study of 30 or more participants finds that the efficiency of human value improves as a result of ESOI compared to top alternative frameworks.

</details>

### Limitations (optional)

_Prompt: What are inherent limitations of the solution's approach to achieve its purpose?_

_(this example leaves it empty)_

### Knowledge (optional)

_Prompt: What knowledge informs the solution's definition or implementations? This can be a list of many items, including chosen assumptions, best guesses, evidence, theories, or perspectives which inform the solution or its implementations. This includes feedback associated with specific versions of implementations._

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

_Prompt: What is chosen when incorporating the solution to a new structure? Specify for each: name, decision (explanatory phrase)_

> switching_tier (The lowest tiers of solution metrics that determine switching to the best implementations.)

<details><summary>What it replaced</summary>

> The project folder.

</details>

### Inputs (optional)

_Prompt: What is provided when inputing a new solution? Specify for each: name, contribution (explanatory phrase)_

> intent (the intent to make progress on)
> intent_owner (the person taking part in optimizing the intent this time; what matters is that they take part, not who they are)

<details><summary>What it replaced</summary>

> A project folder.

Lesson: Inputs and outputs are stated at the level of the intent when the solution is structure and not a single call.

</details>

### Outputs (optional)

_Prompt: What does the solution offer? Specify for each: name, offer (explanatory phrase) Note: If input variables are changed but still refer to the same thing, use the same name and let the offer explain the difference._

> best_implementations (The current best implementations of intent solutions.)

<details><summary>What it replaced</summary>

> One read-only report from each part: components measured, what a run costs, the standings, the proposals and the metric readings.

Lesson: Inputs and outputs are stated at the level of the intent when the solution is structure and not a single call.

</details>

### Effects (optional)

_Prompt: What are intended effects outside of outputs, while carrying out the solution? Often nothing, as the impact of outputs doesn't count. Specify for each: name, effect (explanatory phrase)_

> owners_informed (Solution owners are informed of implementation gaps), intent_owners_informed (Intent owners are informed where their contribution would be most valuable)

<details><summary>What it replaced</summary>

> Reads the project's records and results; writes nothing.

</details>

### Usage notes (optional)

_Prompt: Other information on when and how to use the solution_

_(this example leaves it empty)_

<details><summary>What it replaced</summary>

> `esoi.run("optimize-intent", ".")` returns the report of each part.

</details>

### Application question (optional)

_Prompt: What question would prompt the end user or intent owner to choose values for the parameters of the solution's interface? (e.g. "What is your unifying technique?") This is not for asking about inputs. The question should be direct, simple and unique to the particular solution, not a research question. This is how humans interacting with ESOI specify their choices and their uncertainties open to experimentation, and for technical solutions it translates to a function call. Consider the purpose and approach fields when answering. End users who apply solutions to different intents specify values per use of the solution; see edge fields on connecting intents._

> How well proven must something better be before it replaces what you use now?

### Specializes (optional)

_Prompt: A unique identifier to a solution from which this solution inherits all fields, metrics, and current best implementation except where anything different is specified by this specializing solution. It does not inherit its other connections. This is also known as subclassing._

_(this example leaves it empty)_

## Implementation: Pragmatic Optimization (`optimization`)

### Name

_Prompt: What is a specific phrase which distinguishes the topic of the intent from other intents?_

> Pragmatic Optimization

<details><summary>What it replaced</summary>

> Implementations Chosen on Evidence

Lesson: Where the owner writes or picks his own words, they are used verbatim; only clear typos are corrected.

</details>

### Vision statement

_Prompt: What is this intent manifesting in present tense? e.g. "I am ..." or "The world is ..." Any subject and verb can be used. (One-liner: it is shown next to the name wherever specifications are listed. It is not always one sentence nor always more than one, as a mission or vision statement is sometimes more than one sentence; the specification quality metric decides.)_

> The best known implementation of every solution is selected automatically by a metric, and the best metric is selected according to root philosophy.

### Opportunities (optional)

_Prompt: What potential or creativity is inspired by this intent?_

> Because the same tools serve any system, what one system learns could serve every other: a metric refined by one intent owner, or an alternative measured in one project, could become the starting point wherever a like solution appears. Optimization could also reach beyond software to anything a metric can represent, such as a way of teaching or what an organization offers.

### Solution coherence (optional)

_Prompt: What is a paragraph which describes how all the intent's solutions fit together to accomplish the intent's vision statement?_

> These solutions make improvement by metric continuous. Provide measuring solutions gives every metric a measuring solution to apply with its own parameters, held in one hierarchy apart from the intents of the solutions they measure. In that hierarchy, Refine metrics toward owner value holds each metric to its intent owner's judgement, and has Compare implementations by metric compare alternative forms of a metric by the owner's ratings. Explore alternatives widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Test metrics with known-worse implementations supplies deliberately worse implementations, which shows whether a metric rates a worse implementation lower. Replay real use measures an implementation on what people really asked, so a metric is judged on real use. Weigh metric parts folds accuracy, cost and time into one number, with weights from Set measure priorities from ideals, which records why and refuses to decide when its evidence decides nothing. Measure implementations on real cases measures every implementation as it is truly used, keeps each result with what produced it, and settles a case a script can decide with a scripted check before it spends a model call. Run metrics when they can change a decision weighs what a run costs against what it could change. It learns which results still describe what they measured from Check result freshness, and turns for what others have already measured to Grade public evidence. Grade public evidence grades what others report and sets each grade beside the standings that Compare implementations by metric holds. Compare implementations by metric reads each solution, its implementations and its metric from Hold intent specifications, and determines the best implementation tier by tier, stating how certain its lead is. It holds a part to the whole it serves by consulting Confirm against the parent metric. Promote the best implementation makes the implementation that Compare implementations by metric determines best its solution's selection, acting only on a lead stated certain and only on results produced on the same cases. Select implementations by context then serves that selection to all who depend on the solution. Work toward the next milestone finds the solution a request serves through Search specifications, directs the work to that solution's next priority, and shows what the work changed in the metric. It reads the metric's latest result from Compare implementations by metric. It trusts that result only when Check result freshness judges it current. It otherwise makes an offline run, within the limits that Run metrics when they can change a decision sets for it. Plan toward a milestone in periods turns each milestone into goals for shorter periods, so Work toward the next milestone knows what is next down to the day. Choose the highest leverage step names the one thing in a period that would change the most, rated by Measure leverage, and Keep next dates true moves a date that no longer says what comes next. Understand next focus orders from the highest containing solution down, and Know which scope applies now says which part the present moment belongs to.

### Solution diagram (optional)

_Prompt: How are solutions connected in the intent's implementation, what is transferred in each edge, and in what direction?_

> flowchart LR; n0["Provide measuring solutions"]; n1["Explore alternatives"]; n2["Test metrics with known-worse implementations"]; n3["Replay real use"]; n4["Refine metrics toward owner value"]; n5["Compare implementations by metric"]; n6["Weigh metric parts"]; n7["Set measure priorities from ideals"]; n8["Run metrics when they can change a decision"]; n9["Check result freshness"]; n10["Grade public evidence"]; n11["Hold intent specifications"]; n12["Confirm against the parent metric"]; n13["Promote the best implementation"]; n14["Work toward the next milestone"]; n15["Search specifications"]; n5 -->|"The comparison of alternative forms of a metric"| n4; n7 -->|"The priorities decided for each solution's metric"| n6; n9 -->|"Which results still describe what they measured"| n8; n10 -->|"Graded evidence that others measured"| n8; n5 -->|"The standings of one's own results"| n10; n11 -->|"Each solution, its implementations and its metric"| n5; n12 -->|"The result of the whole a part serves"| n5; n5 -->|"The implementation determined best and how certain its lead is"| n13; n15 -->|"The solution a request serves"| n14; n5 -->|"The latest result of a solution's metric"| n14; n9 -->|"Whether that result is still current"| n14; n8 -->|"The limits of an offline run"| n14

### Definitions (optional)

_Prompt: As an intent implements design choices, it may bring in terms that the rest of its specs use. Definitions from parent intents are inherited automatically. Terms are ordered by when they first appear in the intent's fields, including its implementation fields and the specs directly contained by the intent (not implementations of its solutions). Name: The term. Intended meaning: What the term means for the intent. External definition: External definition of the same word(s) that most closely matches the intended meaning. For multi-word terms, prefer to match multiple words but matching on a single word may suffice. References: APA-formatted reference, including URL where available. This is a list, in case multiple definitions are used to cover multiple words or to capture all the intended meaning._

_(this example leaves it empty)_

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

> implementations/python/esoi/optimization/flow.py::OptimizationFlow | the entry that calls each tool in turn;implementations/python/esoi/optimization/ | the tools themselves, one folder per solution;$ esoi run | measures one implementation on a solution's cases;$ esoi leaderboard | ranks the implementations of each solution;$ esoi cascade | shows a metric's tiers and what to run next;$ esoi select | shows or switches the implementation in use;docs/how-to/ | how each tool is applied;`esoi.run("optimize-intent", ".")` | the call from code that returns the report of each tool

## Metric for Optimize intent (`metric-intent-owner-value-efficiency`)

<sub>Applies: Measure intent owner value efficiency</sub>

### Cascading conditionals

_Prompt: This ordered list is used when running the authoritative metric and cheaper or prioritized metrics are earlier in the list to determine whether it's worth running subsequent metrics. Each item (conditional) in the list defines (1) the parameters of one of the solution's metrics (e.g. scale, or simulation vs real) and (2) the required value of the metric in order to move onto the next conditional, and optionally (3) other conditions required before it's worth running the metric for that stage of the list. If the metrics are reused with the same parameters across conditionals (each conditional may combine multiple metrics), then this metric is not rerun when executing the subsequent conditional._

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

### Formula

_Prompt: What is recorded as the metric to compare implementations? Always between 0 and 1 with 1 higher. Format for a weighted sum: [<solution name>, <weight>), (<solution name>.<output name if multiple outputs>, <weight>), ...) with "-" directly in front of weight if it's intended to have negative impact. Note: ESOI provides a weighing measuring solution which standardizes what values within 0 and 1 represent, which ratings and the formula are expected to follow._

> [(measure-intent-owner-value-efficiency, 1)]

### Expiration (optional)

_Prompt: When do metrics need to be rerun? Never by default, and ESOI projects can have a default which individual metrics can override._

> Results expire when the structure's standard changes how an intent owner contributes or how solutions are optimized; a tier's result otherwise stands.

## Metric for Write specifications (`metric-specification-quality`)

<sub>Applies: Measure content representation</sub>

### Cascading conditionals

_Prompt: This ordered list is used when running the authoritative metric and cheaper or prioritized metrics are earlier in the list to determine whether it's worth running subsequent metrics. Each item (conditional) in the list defines (1) the parameters of one of the solution's metrics (e.g. scale, or simulation vs real) and (2) the required value of the metric in order to move onto the next conditional, and optionally (3) other conditions required before it's worth running the metric for that stage of the list. If the metrics are reused with the same parameters across conditionals (each conditional may combine multiple metrics), then this metric is not rerun when executing the subsequent conditional._

- **self-rating** (kind=idea, scale=specification-quality, tier=1, by=either)
  - **Instruction**: The writer rates the specification on the specification quality scale, with no blind rater. A whole intent is rated the same way, as all the specifications directly in the intent container; this is the most important measurement.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Each time a specification is written or changed.
- **review** (kind=idea, scale=specification-quality, tier=2, by=either)
  - **Instruction**: A rater that did not write the specification rates it blind on the same scale, representing the intent owner's perspective: The rater is given the intent owner's previous feedback, which the knowledge of the relevant solutions holds, and context about the intent owner where possible.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Only when improving the specification is the current task, or the specification is worth it as a foundation for other work expected.
- **trial** (sample=full, real=yes, gate=all-pass, tier=3, by=either)
  - **Instruction**: For the set of specifications being measured, a delegate intent owner is told to apply their understanding of them. The intent owner (AI or human) rates how well it matches how they would apply the specifications. Every correction improves the specification that allowed the mistake before it is applied to the work, so the specifications continually improve.
  - **Rating**: On the metric's scale, how closely a delegate intent owner's application of the specifications matches how the intent owner would apply them. Full: The owner would change nothing. Sound: The owner would change only what is unlikely to affect the outcome. Partial: The owner corrects something likely to affect the outcome. Slight: The owner corrects most of it. Absent: The delegate acted against what the owner meant. The human intent owner's rating most often comes implicitly: Each correction they give to a delegate's work on the intent is translated into a rating of the specifications that work rested on. Where there is no human feedback, an AI intent owner rates instead, from the parent intent's perspective; the highest intent's perspective has the highest priority, and AI can simulate it. A human's rating overrides an AI's.
  - **Pass**: Sound or Full.
  - **When**: Whenever a delegate works from the specifications. No separate run is needed: The work is the trial.
- **confirmation** (sample=full, real=yes, tier=final, by=human)
  - **Instruction**: Human intent owner ratings with optional feedback, or direct confirmation, in which case their words or the prompt they were given is used to translate the confirmation into the rating values. The human or a project-specific policy may also define a non-human intent owner delegate for confirmation.

### Formula

_Prompt: What is recorded as the metric to compare implementations? Always between 0 and 1 with 1 higher. Format for a weighted sum: [<solution name>, <weight>), (<solution name>.<output name if multiple outputs>, <weight>), ...) with "-" directly in front of weight if it's intended to have negative impact. Note: ESOI provides a weighing measuring solution which standardizes what values within 0 and 1 represent, which ratings and the formula are expected to follow._

> [(content-representation, 1)]

### Expiration (optional)

_Prompt: When do metrics need to be rerun? Never by default, and ESOI projects can have a default which individual metrics can override._

> Per specification, when the language of its fields is changed.
