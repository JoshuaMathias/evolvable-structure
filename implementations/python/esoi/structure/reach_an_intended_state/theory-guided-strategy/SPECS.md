# Specifications of theory-guided-strategy

**Theory-guided Strategy**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Structure Tools](../../SPECS.md#structure)

## Intent

### theory-guided-strategy

<!-- esoi-base: name=ed8d9173 vision_statement=8ce53f3c opportunities=f6c0c664 owner=e6545957 solution_coherence=b43f6fc5 implements=3e4e0e92 description=9bba9ed4 advantages=80f34b18 disadvantages=7e0fbc8b artifacts=7264027f uses_solution_ids=a39eb9bf -->

**Name:** Theory-guided Strategy

**Vision statement:** Whoever wants something to change knows what to do next and why it works.

**Opportunities:** A theory that explains one field could become a strategy in it without being rewritten. Every strategy carried out could be a test of the theory it rests on. The best theory and the best strategy could be chosen in the same way, by comparing implementations.

**Owner:** Joshua Mathias

**Solution coherence:** A strategy is as good as the explanation beneath it, so every part serves one explanation. Explain a phenomenon asks the question and compares the theories that Construct theory proposes for it. Each kind narrows it to what the laws of that kind have to state. Explain structure states parts and their arrangement. Explain systems states how parts act on each other. Explain interaction states one effect and how it comes about. Explain change states what turns a before into an after. Explain events states why this and not something else. Explain meaning states what something stands for and to whom. Explain value states what matters to whom. Explain experience states what it is like. Explain evolution narrows Explain change to variation, selection and keeping. With the best theory in hand, Measure scientific utility has said how far to trust it, and Measure fit with theory shows which of its laws a strategy serves least, which is where to look next.

**Implements:** [reach-an-intended-state](../SPECS.md#reach-an-intended-state) (Reach an intended state)

**Description:** A strategy and a theory are one ladder read in two directions. Explain a phenomenon asks what the intended state depends on, and a theory answers with laws. Each law that names something a person can act on is the principle of an ideal, and guides the choice of solutions that move it in the direction the law gives. Where it isn't clear yet how to do one of them, the cause it acts on becomes the next goal, with a theory and solutions of its own, so the effect of a law is always the cause named one level above it. The ladder ends where the person can simply do the step: they know how to begin, and have what it takes. Read downward it says how, and read upward it says why.

**Advantages:** Every step has a reason that a case could contradict, so a strategy that falls short shows which reason to change. The same solution can serve several laws, and a more specific level is added only where someone needs it.

**Disadvantages:** A theory has to be found or written before the strategy, which takes longer than beginning at once. A strategy that rests on a poor theory looks as well reasoned as one that rests on a good theory, so the theory has to be measured too.

**Artifacts:**
- [docs/explanation/a-strategy-and-its-theory-are-one-ladder.md](../../../../../../docs/explanation/a-strategy-and-its-theory-are-one-ladder.md) | how a strategy and its theory are read as one

**Uses solution ids:**
- [measure-scientific-utility](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility) (Measure scientific utility)
- [measure-fit-with-theory](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-fit-with-theory) (Measure fit with theory)
- [brainstorm-specifications](../../../understanding/brainstorm_specifications/SPECS.md#brainstorm-specifications) (Brainstorm specifications)
- [leaderboard](../../../optimization/leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)

> Not filled in (add a line such as `**Background:** text` to fill one): Background, Solution diagram, Definitions.

## Problems

### prob-strategy-without-theory

<!-- esoi-base: name=286d14c7 description=e119de49 who_has_it=96cfab64 significance=94f2e04a impediment=6e37ac1f constraints=4c5a3073 workarounds=b2bce691 solution_ids=09e28bb1 ideal_ids=624188dc parent_problem_ids=70d75155 -->

**Name:** Strategy without a theory

**Description:** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.

**Who has it:** People who want something to change, and those who explain why things happen.

**Significance:** On one extreme, effort goes on for years into what could not have worked; on the other extreme, a good explanation stays on the page and changes little of what anyone does.

**Impediment:** What to do and why it works are written by different people in different forms. An explanation is judged by whether it is true, a strategy by whether it was carried out, so neither corrects the other.

**Constraints:** Let a person begin with what they already do. Keep what is true apart from what is worth wanting, which only the owner decides. Break a strategy down only as far as the person needs in order to act.

**Workarounds:** Following an expert's program, copying what worked for someone else, trying things until something works, and reading explanations without acting on them.

**Solution ids:**
- [explain-a-phenomenon](#explain-a-phenomenon) (Explain a phenomenon)
- [explain-structure](#explain-structure) (Explain structure)
- [explain-systems](#explain-systems) (Explain systems)
- [explain-interaction](#explain-interaction) (Explain interaction)
- [explain-change](#explain-change) (Explain change)
- [explain-evolution](#explain-evolution) (Explain evolution)
- [explain-events](#explain-events) (Explain events)
- [explain-meaning](#explain-meaning) (Explain meaning)
- [explain-value](#explain-value) (Explain value)
- [explain-experience](#explain-experience) (Explain experience)
- [construct-theory](#construct-theory) (Construct theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

**Parent problem ids:**
- [prob-effort-apart-from-intention](../../SPECS.md#prob-effort-apart-from-intention) (Effort apart from intention)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-every-step-has-its-reason

<!-- esoi-base: name=61c4f579 principle=329061bb state_description=9762ff74 hints_of_measurement=b1e6a222 problem_ids=c633e36b solution_ids=109da15e -->

**Name:** Reasoned action

**Principle:** What someone does works to the extent that it acts on what the result depends on.

**State description:** You know what to do this morning, and why it helps. When something doesn't work, you see which reason was wrong, change that one, and keep the rest.

**Hints of measurement:** For every step the person can say which cause it acts on, and results that fall short change one reason and not the whole plan.

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)
- [prob-effort-apart-from-intention](../../SPECS.md#prob-effort-apart-from-intention) (Effort apart from intention)
- [prob-worth-known-only-afterwards](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#prob-worth-known-only-afterwards) (Worth known only afterwards)

**Solution ids:**
- [reach-an-intended-state](../SPECS.md#reach-an-intended-state) (Reach an intended state)
- [explain-a-phenomenon](#explain-a-phenomenon) (Explain a phenomenon)
- [explain-structure](#explain-structure) (Explain structure)
- [explain-systems](#explain-systems) (Explain systems)
- [explain-interaction](#explain-interaction) (Explain interaction)
- [explain-change](#explain-change) (Explain change)
- [explain-evolution](#explain-evolution) (Explain evolution)
- [explain-events](#explain-events) (Explain events)
- [explain-meaning](#explain-meaning) (Explain meaning)
- [explain-value](#explain-value) (Explain value)
- [explain-experience](#explain-experience) (Explain experience)
- [construct-theory](#construct-theory) (Construct theory)
- [measure-scientific-utility](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility) (Measure scientific utility)
- [measure-fit-with-theory](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-fit-with-theory) (Measure fit with theory)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [explain-a-phenomenon](#explain-a-phenomenon): Compare cases that differ, or one case with what would otherwise be expected, and state the fewest laws that account for the difference without contradicting each other or the cases. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (it is the one selected).
> - [explain-structure](#explain-structure): State its parts and how they are arranged. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-systems](#explain-systems): State the parts, how they act on each other, and any feedback between them. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-interaction](#explain-interaction): State what acts, what is affected, and how the effect comes about. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-change](#explain-change): State the state before, what drives the change, and the state after. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-evolution](#explain-evolution): State what varies, what selects among it, and how what is selected is kept. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-events](#explain-events): State what led to it, and why this happened and not something else that could have. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-meaning](#explain-meaning): State what it stands for, to whom, and in what context. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-value](#explain-value): State what matters, to whom, and compared with what. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [explain-experience](#explain-experience): State for whom, and what stays the same from person to person. Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).
> - [construct-theory](#construct-theory): Find the theories that already answer the question, then propose others that would account for the cases those leave unexplained, each as laws that differ from the others in some case. Chosen now: [Proposals for What a Search Leaves Uncovered](../../../understanding/brainstorm_specifications/SPECS.md#brainstorm-specificationspropose-from-context) (inherited from brainstorm-specifications until this solution selects its own).

### explain-a-phenomenon

<!-- esoi-base: name=cc3b6744 approach=32d6eda5 purpose=ff7463c6 description=bda22e3c out_of_scope=85f64256 measures_of_success=c5a60bed milestones=ce18d58c limitations=97d98fb4 parameters=3c86b1a5 inputs=0e708d1f outputs=7986faee usage_notes=683ea20f application_question=ac9b2061 problem_ids=7677992a ideal_ids=624188dc metric_ids=8633155f implementations=a03ab71c selected=a03ab71c authoritative_metric_id=8633155f milestones_sentence=a56d64af -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (it is the one selected).

**Name:** Explain a phenomenon

**Approach:** Compare cases that differ, or one case with what would otherwise be expected, and state the fewest laws that account for the difference without contradicting each other or the cases.

**Purpose:** Say why something is as it is, in laws that cases could contradict.

**Description:** The question is the solution, such as why some gardens survive a drought. Each theory that answers it is one implementation, written as an intent. Each solution inside a theory explains one part and gives one law: a statement of what goes with, makes up or follows from what, specific enough that cases could contradict it. Where it is a matter of degree, the law also says in which direction and how strongly. The laws of a theory together are its explanation.

**Out of scope:** Choosing what to do about it, and deciding whether it is worth wanting.

**Measures of success:** How well the explanation holds in cases it was not made from, and how much it says.

**Milestones:**
- one-question [metric=metric-scientific-utility@tier-3]
  - **Sentence:** For one question, the measure picks the better of two theories.

**Limitations:** An explanation can hold in every case seen and still be wrong. It says what follows from what, and never what ought to be wanted.

**Parameters:** phenomenon (what is to be explained), context (the conditions it is to be explained for, set by whoever asks; optional)

**Inputs:** observations (cases of the phenomenon, and cases without it, each with how reliable it is)

**Outputs:** explanation (the laws of the theory)

**Usage notes:** Take the kind whose required statements come closest to what the question asks for, and the most specific one if several do. If none comes close, use this solution itself. A sentence that tells someone what to do is not a law, however kindly it is put: it is a solution, or a way of doing one. A sentence that says what is worth wanting is a value, and belongs to an owner. One that praises something and also makes a claim is sorted by the claim.

**Application question:** What do you want to understand, and when have you seen it happen, or not happen?

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

**Metric ids:**
- [metric-scientific-utility](#metric-for-explain-a-phenomenon)

**Implementations:**
- [laws-from-cases](#explain-a-phenomenonlaws-from-cases) (Laws from Cases that Differ)

**Selected:** [laws-from-cases](#explain-a-phenomenonlaws-from-cases) (Laws from Cases that Differ)

**Authoritative metric id:** [metric-scientific-utility](#metric-for-explain-a-phenomenon)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Specializes, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### explain-structure

<!-- esoi-base: name=7f5f1cca approach=971a2fa4 purpose=22d1d105 description=56789739 application_question=e9739144 specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain structure

**Approach:** State its parts and how they are arranged.

**Purpose:** Say what something is made of.

**Description:** It answers the question: What is it made of? Its laws state parts and arrangement, which no other kind has to. An example of such a law: Water is made of two hydrogen atoms bound to one oxygen atom.

**Measures of success:**

**Milestones:**

**Application question:** What is it made of?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-systems

<!-- esoi-base: name=ee856099 approach=ffdaa6da purpose=4651b7fe description=68e10c7c application_question=c1356907 specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain systems

**Approach:** State the parts, how they act on each other, and any feedback between them.

**Purpose:** Say how parts together do what none does alone.

**Description:** It answers the question: How do its parts together do what none of them does alone? Its laws state what the parts do to each other, where the kind for structure states only what they are. An example of such a law: The more a room cools below the setting, the longer the heater runs, which brings the room back to the setting.

**Measures of success:**

**Milestones:**

**Application question:** How do its parts together do what none of them does alone?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-interaction

<!-- esoi-base: name=8a60b90b approach=65c4401a purpose=f9564b63 description=3ff37a74 application_question=b5b9b6c2 specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain interaction

**Approach:** State what acts, what is affected, and how the effect comes about.

**Purpose:** Say how one thing affects another.

**Description:** It answers the question: How does one thing affect another? Its laws state one effect and its way of coming about, where the kind for systems states a whole that its parts keep up. An example of such a law: Salt draws water out of a slice of eggplant, because water moves toward where more is dissolved.

**Measures of success:**

**Milestones:**

**Application question:** How does one thing affect another?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-change

<!-- esoi-base: name=8c8b29ba approach=4a0379f2 purpose=91578309 description=23b40695 application_question=8c51f9a3 specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain change

**Approach:** State the state before, what drives the change, and the state after.

**Purpose:** Say how one thing becomes different over time.

**Description:** It answers the question: How does one thing become different over time? Its laws need the same thing observed at different times. An example of such a law: The longer a dough rests in the cold, the more flavour its yeast has given it.

**Measures of success:**

**Milestones:**

**Application question:** How does one thing become different over time?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-evolution

<!-- esoi-base: name=11ca5cf0 approach=d8023c66 purpose=4941b8da description=a03fa691 application_question=23082456 specializes=ffd7e3bc problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain evolution

**Approach:** State what varies, what selects among it, and how what is selected is kept.

**Purpose:** Say how a population becomes different over generations.

**Description:** It answers the question: How do the varying members of a population become different over generations? It is a change with one form of driver: variation, selection and keeping. It is contradicted when the variants that spread are not those that selection favours. An example of such a law: Beetles that match the bark are eaten less often, and their young share their colour, so each generation matches it more.

**Measures of success:**

**Milestones:**

**Application question:** How do the varying members of a population become different over generations?

**Specializes:** explain-change

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-events

<!-- esoi-base: name=4e524e68 approach=56c814f5 purpose=c200e868 description=0c35f01a application_question=fabffd18 specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain events

**Approach:** State what led to it, and why this happened and not something else that could have.

**Purpose:** Say why one thing happened when it did.

**Description:** It answers the question: Why did this happen, this once? Its laws account for one case, so what would otherwise be expected takes the place of cases to compare. An example of such a law: The bridge closed that morning because the night's frost widened a crack that the last inspection had recorded.

**Measures of success:**

**Milestones:**

**Application question:** Why did this happen, this once?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-meaning

<!-- esoi-base: name=8c06e3eb approach=aacdcb87 purpose=d57832f3 description=a15b7fe3 application_question=4bd5c94b specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain meaning

**Approach:** State what it stands for, to whom, and in what context.

**Purpose:** Say what something signifies.

**Description:** It answers the question: What does it signify? Its laws hold for someone in a context, and are contradicted when those people take it to mean something else. An example of such a law: To sailors at the time, a yellow flag on a ship at anchor said that there was illness aboard.

**Measures of success:**

**Milestones:**

**Application question:** What does it signify?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-value

<!-- esoi-base: name=57a53c90 approach=b11dff0f purpose=e7a9d49e description=c3bdcaa9 application_question=c735a2d0 specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain value

**Approach:** State what matters, to whom, and compared with what.

**Purpose:** Say why something matters to those it matters to.

**Description:** It answers the question: Why does it matter? Its laws say what people hold as worth wanting, which cases can contradict. What ought to be wanted is not explained but decided by an owner. An example of such a law: People who grew their own vegetables as children give up more for a garden than people who did not.

**Measures of success:**

**Milestones:**

**Application question:** Why does it matter?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### explain-experience

<!-- esoi-base: name=7d0f70da approach=d7c5c7fc purpose=ba250e2f description=391ede91 application_question=4e9ae2c8 specializes=06165596 problem_ids=7677992a ideal_ids=624188dc -->

> Chosen now: [Laws from Cases that Differ](#explain-a-phenomenonlaws-from-cases) (inherited from explain-a-phenomenon until this solution selects its own).

> Inherited, and not written here: inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon.

**Name:** Explain experience

**Approach:** State for whom, and what stays the same from person to person.

**Purpose:** Say what something is like for whoever lives it.

**Description:** It answers the question: What is it like? Its laws rest on what people report of their own experience, which no one else can observe. An example of such a law: People who lose track of time while climbing also report no thought of themselves.

**Measures of success:**

**Milestones:**

**Application question:** What is it like?

**Specializes:** explain-a-phenomenon

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

### construct-theory

<!-- esoi-base: name=d18f22d0 approach=3474f745 purpose=79977786 description=12ef9fe8 out_of_scope=429e9cb7 measures_of_success=c2ea3e06 milestones=d42f175a limitations=1d8efdfe parameters=91fc5df4 inputs=b8d27129 outputs=294a32fb application_question=3dd05c35 specializes=79552eed problem_ids=7677992a ideal_ids=624188dc milestones_sentence=82e36dfc -->

> Chosen now: [Proposals for What a Search Leaves Uncovered](../../../understanding/brainstorm_specifications/SPECS.md#brainstorm-specificationspropose-from-context) (inherited from brainstorm-specifications until this solution selects its own).

> Inherited, and not written here: effects, knowledge, metrics, usage notes, the current best implementation (propose-from-context) from brainstorm-specifications.

**Name:** Construct theory

**Approach:** Find the theories that already answer the question, then propose others that would account for the cases those leave unexplained, each as laws that differ from the others in some case.

**Purpose:** Put every theory worth comparing in front of whoever has to explain something.

**Description:** The first explanation that comes to mind is seldom compared with another. Theories already held are found first, then new ones are proposed for what they leave unexplained, each written as laws so that it can be compared.

**Out of scope:** Choosing among the theories, which Measure scientific utility informs.

**Measures of success:** How often the theory that proves best had not been named before.

**Milestones:**
- one-theory-unnamed
  - **Sentence:** For one question, a theory that no one had named explains the cases better than those that were.

**Limitations:** A theory that needs an idea none of its sources hold is not proposed.

**Parameters:** kind (the kind of explanation wanted; it sets what is proposed: implementations of that solution)

**Inputs:** phenomenon (what is to be explained), observations (its cases), known_theories (those already held; optional)

**Outputs:** theories (each a new implementation of the solution that asks the question, with its laws)

**Application question:** What explanations have you already considered, and what do they leave unexplained?

**Specializes:** brainstorm-specifications

**Problem ids:**
- [prob-strategy-without-theory](#prob-strategy-without-theory) (Strategy without a theory)

**Ideal ids:**
- [ideal-every-step-has-its-reason](#ideal-every-step-has-its-reason) (Reasoned action)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Usage notes, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Perspective, Holder.

## Implementations

### explain-a-phenomenon:laws-from-cases

<!-- esoi-base: name=242dd278 description=ba9b96a3 advantages=daf72610 disadvantages=c510d9f1 artifacts=da3db11d solution_id=06165596 uses_solution_ids=34964a85 -->

**Name:** Laws from Cases that Differ

**Description:** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.

**Advantages:** Every law can be traced to the cases it came from, and anyone can look for a case against it.

**Disadvantages:** What goes together in the cases at hand may do so by chance or because of something not recorded, so a law holds only as far as cases it was not made from support it.

**Artifacts:**
- in words: set cases that differ side by side, state what goes with the difference, and look for a case against it

**Solution id:** [explain-a-phenomenon](#explain-a-phenomenon) (Explain a phenomenon)

**Uses solution ids:**
- [construct-theory](#construct-theory) (Construct theory)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Explain a phenomenon

<!-- esoi-base: cascading_conditionals=f4103037 formula=01cddd04 expiration=2aadb7b0 solution_ids=06165596 measuring_solution_ids=7a8ac90f cascading_conditionals_instruction=678eff7f cascading_conditionals_pass=f740f3c9 cascading_conditionals_when=efdfb7ee parameters=29a992ae -->

**Metric id:** metric-scientific-utility · **Measures:** [explain-a-phenomenon](#explain-a-phenomenon)

**Formula:** [(measure-scientific-utility, 1)]

> **Measured by:**
>
> - **Measure scientific utility** ([measure-scientific-utility](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility)): Tell which theory explains the cases best.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before a theory is worked out.
- one-question [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** For one question, the theory is scored beside another theory that is known to be worse.
  - **Pass:** The better theory scores higher.
  - **When:** After the idea tier passes.
- thirty-questions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** The same for thirty questions across all the kinds.
  - **Pass:** The better theory scores higher for each.
  - **When:** After one question passes.
- hundred-questions [sample=sample:100 | real=yes | gate=all-pass | tier=5]
  - **Instruction:** The same for a hundred questions, covering the kinds, fields and sorts of evidence that matter.
  - **Pass:** The better theory scores higher for each.
  - **When:** After thirty questions pass.

**Expiration:** Results expire when the theory's laws change or a new reliable case is known.

**Solution ids:**
- [explain-a-phenomenon](#explain-a-phenomenon) (Explain a phenomenon)

**Measuring solution ids:**
- [measure-scientific-utility](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility) (Measure scientific utility)

**Parameters:**

- **Measure scientific utility** ([measure-scientific-utility](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility))
  - **Question:** What could explain this, and what have you seen that those explanations were not made from?
  - **Answer:** Theory: the implementation compared. Observations: cases that the theory was not made from.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Parent metric ids, Run policy ids.
