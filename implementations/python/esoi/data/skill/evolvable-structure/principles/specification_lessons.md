# Specification lessons

Read this before you write or rewrite any field of a specification, and before you propose wording to its owner. Each lesson was drawn from corrections its owner made to AI-written fields; each is followed by a before -> after pair quoted from the repository's `corrections.csv` (`esoi specs corrections`). The pairs show the level of care to match, not words to copy. The writing brief reads the lessons from this file and shows the ones that bear on the field being written.

A new correction goes in the corrections data automatically when a person changes a field over earlier text (`esoi specs set --by person`, `edit`, `apply`); when a pattern shows across several, add or sharpen a lesson here.

1. Write at the level of the intent, in the intent owner's terms. A specification says what is meant, not how the current code does it. Mechanics, tools and product names belong in an implementation's artifacts.
   - `prob-best-alternative-unknown` description: "Most parts of a system can be done several ways (a model tier, a router, a retrieval method), and the one in use was chosen by whoever wrote it" -> "There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives."

2. Who has it names people by their relation to the intent (its owners, those who rely on what it produces), not by job role.
   - `prob-best-alternative-unknown` who_has_it: "Maintainers and AI agents choosing or changing an implementation; Joshua, who wants the best implementation used automatically." -> "Intent owners and those who rely on the product of their intention."

3. Significance states the degree of harm, across its range where there are two ways to fail, not an anecdote.
   - `prob-best-alternative-unknown` significance: "Real examples found once measured: a model priced at the wrong rate, a router kept although a cheaper one scored as well." -> "On one extreme, progress is blocked on analysis paralysis; on the other extreme, there is huge opportunity cost due to not applying a better alternative."

4. Impediment gives the reason inherent to the problem, the one that would remain if today's tools changed.
   - `prob-best-alternative-unknown` impediment: "Model output is noisy, costs swing with caching, good test cases are expensive to write, live runs cost money" -> "It's hard to know what you don't know, the best alternative may not be fully known until costly implementation and measurement"

5. Constraints say what any solution must satisfy, each as a command, tied to the owner's ideals, the scope it must fit, and pragmatic balance.
   - No pair: the field was empty before the owner wrote it. His text: "Ensure the selection of the best alternative applies the relevant ideals of the intent owner and how they would choose if they were omniscient. Fit the scope and specification of the solution and its containing intent."

6. Workarounds are what people already do about the problem in general, not a list of products.
   - `prob-best-alternative-unknown` workarounds: "Ad hoc evaluation scripts, public benchmarks, eval tools (promptfoo, OpenAI Evals, LangSmith)" -> "Brainstorming, debate, seeking alternative perspectives, and comparison on metrics."

7. An ideal's name is the value itself as a noun with an adjective, never the mechanism that serves it.
   - `ideal-review-by-metric` name: "Review by metric" -> "Optimized human value"

8. An ideal's principle states a foundational truth or value descriptively. It is not a command.
   - `ideal-review-by-metric` principle: "People can steer by reviewing problems, ideals, metrics and results alone, without needing to read implementations" -> "An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes."

9. An ideal's state description is an experience the owner notices, told so the reader can step inside it. Imagery and first person are welcome; feelings are implied by word choice.
   - `ideal-review-by-metric` state_description: "Joshua opens one sheet, sees each solution's ideal, metric, current result and verdict, corrects any of them there" -> "I see a complex system of moving gears in front of me, segmented into connected components of smaller gear systems."

10. Hints of measurement say how one would know, and may be a formal, measurable trend.
   - `ideal-review-by-metric` hints_of_measurement: "Every review decision can be made and recorded from the sheet." -> "The posterior probability that a normalized unit of the intent owner's contribution yields the most value (according to the metric of its containing solution, if applicable), estimated across all specifications and implementations' artifacts, shifts towards contributions to metrics ranking higher"

11. A solution's description is its unique value proposition: the claims that make it worth having, as one coherent account. It is not a list of what the code does.
   - `esoi-optimization` description: "It runs the shipped code on fixed cases, proves the cases can fail, decides when a run is worth its cost" -> "Scaling value is achieved through optimizing solutions based on one holistic, authoritative metric per solution."

12. A solution's purpose is short: a verb, and who or what is served.
   - `esoi-optimization` purpose: "Make each solution run the implementation the evidence shows is best, with evidence that is trustworthy, current and worth what it cost." -> "Scale the value of the intent owner's contributions."

13. A solution's approach is one sentence, starting with a verb and naming no actor, with careful structure so the strategy reads in one flow.
   - `esoi-optimization` approach: "Compose the harness that measures, the decision of when to measure, the leaderboard that judges, the promotion that switches and the record of each piece of work." -> "Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs decision."

14. Out of scope says what the solution is not, where that is not obvious. It does not list what its siblings do.
   - `esoi-optimization` out_of_scope: "Keeping records true; serving the selected implementation inside a program; teaching." -> "The instance of the metric and implementation itself; this solution is structure and adaptable standard."

15. Milestones are evidence of rising rigor toward the measure of success, each a value or tier of a metric, compared with the best available baseline.
   - `esoi-optimization` milestones: "1. The coherence of this container's intent: one paragraph and one diagram that explain its parts as the code builds them" -> "1. All of 7 simulated AI intent owners have measurable improvements to the combined efficiency and value of their contributions as a result of ESOI's pragmatic optimization, compared to the best available baselines."

16. Inputs and outputs are stated at the level of the intent when the solution is structure and not a single call.
   - `esoi-optimization` outputs: "One read-only report from each part: components measured, what a run costs" -> "The optimal fulfilling of the intent"

17. An implementation's description covers what its solution's specification expects of it, built or not, in that specification's language.
   - `optimization` description: "The flow calls the one-line entry of each part of Optimization in turn and gathers what each reports" -> "An open-source library of automation tools and documentation, applicable to any system and intent."

18. Advantages and disadvantages are about the implementation as a whole and what distinguishes it from alternatives. They are read when choosing which implementation to build, so they never describe current status, restate the approach, or describe the metric. What brings each advantage must be clear.
   - `optimization` advantages: "One call shows what is measured, what it costs, who leads and what would be promoted, and each part can be measured and replaced on its own." -> "The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit."

19. A one-liner is not a sentence count. Like a mission statement it is sometimes more than one sentence; the specification quality metric decides. Only the approach is best held to one sentence.
   - `ideal-review-by-metric` principle: "People can steer by reviewing problems, ideals, metrics and results alone, without needing to read implementations; anyone may still review or improve an implementation, and that still adds value." -> "An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric."

20. Specifications are written as a connected set: a problem, the ideal that opposes it and the solution that addresses it name each other.
   - No text pair: the owner's change here is to the link columns (the ideal now names its solutions), which are ids, not words.

21. Knowledge is a short list for people: one claim saying what it implies for the solution, its kind, its source.
   - No text pair: knowledge is kept as a list of items (`knowledge.csv`), not as one field's text.

22. Before proposing wording to the owner, improve it as far as the specification quality metric allows, and say what still holds it below Full.
   - No text pair: this is how to propose, not what the owner changed.

23. Where the owner writes or picks his own words, they are used verbatim; only clear typos are corrected.
   - `optimization` name: "Implementations Chosen on Evidence" -> "ESOI library's optimization tools"
24. The final wording of a specification, and every rating of one, comes from the strongest model the owner has available; cheaper models gather, build and prepare drafts.
   - No text pair: this is how the work is divided, not what the owner changed in a field.
25. After a label and a colon, the sentence that follows starts with a capital letter ("Trial: For the set of specifications...").
   - No text pair: a writing standard the owner stated while reviewing the root metric's tiers.
26. A limitation names what the metric cannot do as designed. Something the metric already provides for (such as a blind rater) is not a limitation, though its cost can be.
   - `metric-specification-quality` limitations: "A writer is lenient with its own record until a blind rating says so." -> "Requires a blind rater to be objective, which may be costly."
27. A metric's record states the number that is compared, plainly.
   - `metric-specification-quality` record: "Per record: a level and a reason for each question, the score, and who rated. ..." -> "The weighted average of the three ratings (half precision, half efficiency and clarity)."
28. A metric's purpose says what it ensures for the intent owner, in terms of the outcome that matters.
   - `metric-specification-quality` purpose: "Ensures every specification says all its owner means and nothing else, in the fewest words a reader can act on alone." -> "Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original."
29. The words are the author's: one filled-in template is a specification (or spec), the form is a specification template, the whole set for an intent is the intent specification. "Record" is kept for what a metric records and for recorded results. A fundamental term is put to the owner before it is adopted.
   - No text pair: a vocabulary decision, made after the library had called specifications "records" throughout.
30. Write a specification for what should be, not for what is, and make the improvements a changed specification implies. A specification is never weakened to fit what is built today: what is too large to do now is carried as an unmet milestone or as an implementation that is still an idea, and nothing is marked met or described as existing that is not. The owner's words: "Make sure improvements implied by the spec changes, happen, and specs are written for what should be rather than what is where applicable".
   - No pair from the corrections data: the owner stated this as a rule. A neutral illustration, a metric's purpose: "Ensures the check of a page passes on the pages written today" -> "Ensures a first-time reader understands an intent at a glance", with the tiers that need a reader kept as unmet milestones and the check the new purpose implied added in the same pass.
31. Milestones say what to do next. The owner's words: "Milestones are how an intent owner or delegate knows what to do next (to carry it out)". A solution's milestones are read in order, and the first one not yet met is the next thing to do: it names the tier or value of a metric to reach, in words a delegate can act on, and nothing already done sits unmarked before it. A milestone doesn't report status, and it doesn't name a number with no path to it. Where the next step is to build what a later milestone needs (a check, a set of cases, a way to measure), that step is itself the first unmet milestone.
   - No pair from the corrections data: the owner stated this as a rule. A neutral illustration, a solution's first unmet milestone: "The check is not built yet; 30 of 30 cases will pass." -> "Tier 2 of the solution's metric passes: a check with no cost exists and every case made for it passes."
32. Sentence order matters. When text is added to an existing field, place it where it belongs in the field's line of thought and adjust what is around it; appending it at the end is a sign of poor writing. The owner's words: "Sentence order matters, just tacking on text is a red flag for poor writing".
   - `esoi-optimization` description: "... the parameters of a shared metric solution. Automation supports all of these points. Full policies ... SKILL.md file. Real world value is prioritized through immediate improvement and a pragmatic balance of exploration vs decision." -> "... the parameters of a shared metric solution. Real world value is prioritized through immediate improvement upon learning and a pragmatic balance of exploration vs decision. Automation supports all of these points. Full policies ... SKILL.md file."

33. Parameters are only what is chosen when the solution is incorporated into a new structure, and each can be chosen without carrying the solution out (not necessarily at the start). What comes from going through it is an output, what arrives at each use is an input, and delivery, format or scheduling details belong to an implementation. Whatever the solution helps someone determine is an output, never a parameter. Sort each item with `principles/interfaces.md`.
   - No pair from the corrections data: the owner stated this while correcting interfaces. A neutral illustration, a training solution's parameters: "number of sessions; worksheet format; the agenda the team wants" -> "the meeting type it is adopted for".
34. An interface is written under the template's own field names (parameters, inputs, outputs, effects), for every solution in a flow, never under invented labels.
   - No pair from the corrections data: the owner stated this. A neutral illustration, an interface heading: "Goes in / Comes out" -> "Inputs / Outputs".
