# Theory-guided Strategy

**Vision statement:** Whoever wants something to change knows what to do next and why it works.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > Theory-guided Strategy

This sub-intent is an implementation of the solution `reach-an-intended-state` of its parent intent [`structure`](../../README.md).

**Opportunities:** A theory that explains one field could become a strategy in it without being rewritten. Every strategy carried out could be a test of the theory it rests on. The best theory and the best strategy could be chosen in the same way, by comparing implementations.

**Owner:** Joshua Mathias

**Description:** A strategy and a theory are one ladder read in two directions. Explain a phenomenon asks what the intended state depends on, and a theory answers with laws. Each law that names something a person can act on is the principle of an ideal, and guides the choice of solutions that move it in the direction the law gives. Where it isn't clear yet how to do one of them, the cause it acts on becomes the next goal, with a theory and solutions of its own, so the effect of a law is always the cause named one level above it. The ladder ends where the person can simply do the step: they know how to begin, and have what it takes. Read downward it says how, and read upward it says why.

**Advantages:** Every step has a reason that a case could contradict, so a strategy that falls short shows which reason to change. The same solution can serve several laws, and a more specific level is added only where someone needs it.

**Disadvantages:** A theory has to be found or written before the strategy, which takes longer than beginning at once. A strategy that rests on a poor theory looks as well reasoned as one that rests on a good theory, so the theory has to be measured too.

**Artifacts:** [docs/explanation/a-strategy-and-its-theory-are-one-ladder.md](../../../../../../docs/explanation/a-strategy-and-its-theory-are-one-ladder.md) | how a strategy and its theory are read as one

## How the solutions fit together

A strategy is as good as the explanation beneath it, so every part serves one explanation. Explain a phenomenon asks the question and compares the theories that Construct theory proposes for it. Each kind narrows it to what the laws of that kind have to state. Explain structure states parts and their arrangement. Explain systems states how parts act on each other. Explain interaction states one effect and how it comes about. Explain change states what turns a before into an after. Explain events states why this and not something else. Explain meaning states what something stands for and to whom. Explain value states what matters to whom. Explain experience states what it is like. Explain evolution narrows Explain change to variation, selection and keeping. With the best theory in hand, Measure scientific utility has said how far to trust it, and Measure fit with theory shows which of its laws a strategy serves least, which is where to look next.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Theory-guided Strategy connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Explain a phenomenon<br/>(explain-a-phenomenon)"]
    s1["Construct theory<br/>(construct-theory)"]
    s1 -->|"theories"| s0
```

The same in words:

- Construct theory gives theories to Explain a phenomenon

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
explanation = explain_a_phenomenon(observations, phenomenon=phenomenon, context=context)
explanation = explain_structure(observations, phenomenon=phenomenon, context=context)
explanation = explain_systems(observations, phenomenon=phenomenon, context=context)
explanation = explain_interaction(observations, phenomenon=phenomenon, context=context)
explanation = explain_change(observations, phenomenon=phenomenon, context=context)
explanation = explain_evolution(observations, phenomenon=phenomenon, context=context)
explanation = explain_events(observations, phenomenon=phenomenon, context=context)
explanation = explain_meaning(observations, phenomenon=phenomenon, context=context)
explanation = explain_value(observations, phenomenon=phenomenon, context=context)
explanation = explain_experience(observations, phenomenon=phenomenon, context=context)
theories = construct_theory(phenomenon, observations, known_theories, kind=kind)
```

## Problems and ideals

**Problems**

- **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.

**Ideals**

- **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.

## Solutions

### [Explain a phenomenon](SPECS.md#explain-a-phenomenon) ([`explain-a-phenomenon`](SPECS.md#explain-a-phenomenon))

**Purpose:** Say why something is as it is, in laws that cases could contradict.

**Approach:** Compare cases that differ, or one case with what would otherwise be expected, and state the fewest laws that account for the difference without contradicting each other or the cases.

**Application question:** What do you want to understand, and when have you seen it happen, or not happen?

**Out of scope:** Choosing what to do about it, and deciding whether it is worth wanting.

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Uses:** [Construct theory](SPECS.md#construct-theory)
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric:** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.
  - **Formula:** [(measure-scientific-utility, 1)]
  - **Measured by:**
    - **[Measure scientific utility](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility):** Tell which theory explains the cases best.
      - **Parameters:** Theory: the implementation compared. Observations: cases that the theory was not made from.

#### Top implementations of Explain a phenomenon

| Implementation | Result | In use |
|---|---|---|
| Laws from Cases that Differ (`laws-from-cases`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon)**. Tell which theory explains the cases best.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Explain structure](SPECS.md#explain-structure) ([`explain-structure`](SPECS.md#explain-structure))

**Purpose:** Say what something is made of.

**Approach:** State its parts and how they are arranged.

**Application question:** What is it made of?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain systems](SPECS.md#explain-systems) ([`explain-systems`](SPECS.md#explain-systems))

**Purpose:** Say how parts together do what none does alone.

**Approach:** State the parts, how they act on each other, and any feedback between them.

**Application question:** How do its parts together do what none of them does alone?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain interaction](SPECS.md#explain-interaction) ([`explain-interaction`](SPECS.md#explain-interaction))

**Purpose:** Say how one thing affects another.

**Approach:** State what acts, what is affected, and how the effect comes about.

**Application question:** How does one thing affect another?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain change](SPECS.md#explain-change) ([`explain-change`](SPECS.md#explain-change))

**Purpose:** Say how one thing becomes different over time.

**Approach:** State the state before, what drives the change, and the state after.

**Application question:** How does one thing become different over time?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain evolution](SPECS.md#explain-evolution) ([`explain-evolution`](SPECS.md#explain-evolution))

**Purpose:** Say how a population becomes different over generations.

**Approach:** State what varies, what selects among it, and how what is selected is kept.

**Application question:** How do the varying members of a population become different over generations?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain events](SPECS.md#explain-events) ([`explain-events`](SPECS.md#explain-events))

**Purpose:** Say why one thing happened when it did.

**Approach:** State what led to it, and why this happened and not something else that could have.

**Application question:** Why did this happen, this once?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain meaning](SPECS.md#explain-meaning) ([`explain-meaning`](SPECS.md#explain-meaning))

**Purpose:** Say what something signifies.

**Approach:** State what it stands for, to whom, and in what context.

**Application question:** What does it signify?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain value](SPECS.md#explain-value) ([`explain-value`](SPECS.md#explain-value))

**Purpose:** Say why something matters to those it matters to.

**Approach:** State what matters, to whom, and compared with what.

**Application question:** Why does it matter?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Explain experience](SPECS.md#explain-experience) ([`explain-experience`](SPECS.md#explain-experience))

**Purpose:** Say what something is like for whoever lives it.

**Approach:** State for whom, and what stays the same from person to person.

**Application question:** What is it like?

**Out of scope (inherited from explain-a-phenomenon):** Choosing what to do about it, and deciding whether it is worth wanting.

**Inherited:** inputs, limitations, measures of success, metrics, milestones, out of scope, outputs, parameters, usage notes, the current best implementation (laws-from-cases) from explain-a-phenomenon

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Reach an intended state](../README.md)
- **Entry call:** No entry declared
- **Selected implementation (inherited from explain-a-phenomenon):** **[Laws from Cases that Differ](SPECS.md#explain-a-phenomenonlaws-from-cases):** Cases that have more of something are set beside cases that have less, or one case beside what would otherwise be expected. What goes with the difference becomes a law, and a law that a reliable case contradicts is changed or dropped.
- **Metric (inherited from explain-a-phenomenon):** **[Measure scientific utility](SPECS.md#metric-for-explain-a-phenomenon):** Tell which theory explains the cases best.

### [Construct theory](SPECS.md#construct-theory) ([`construct-theory`](SPECS.md#construct-theory))

**Purpose:** Put every theory worth comparing in front of whoever has to explain something.

**Approach:** Find the theories that already answer the question, then propose others that would account for the cases those leave unexplained, each as laws that differ from the others in some case.

**Application question:** What explanations have you already considered, and what do they leave unexplained?

**Out of scope:** Choosing among the theories, which Measure scientific utility informs.

**Inherited:** effects, knowledge, metrics, usage notes, the current best implementation (propose-from-context) from brainstorm-specifications

- **Problems:**
  - **[Strategy without a theory](SPECS.md#prob-strategy-without-theory):** A strategy is chosen because it is familiar or recommended, and why it should work is seldom said. When it falls short, people can't tell which part was wrong, and what is known of why things happen stays apart from what is done.
- **Ideals:**
  - **[Reasoned action](SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Used by:** [Explain a phenomenon](SPECS.md#explain-a-phenomenon), [Reach an intended state](../README.md)
- **Entry call:** `esoi run-flow understanding --apply`
- **Selected implementation (inherited from brainstorm-specifications):** **[Proposals for What a Search Leaves Uncovered](../../../understanding/brainstorm_specifications/SPECS.md#brainstorm-specificationspropose-from-context):** First, the existing specifications of the type that could apply are found: for solutions with Find an applicable solution, foundational and library solutions first, and for problems or ideals the reusable ones from the library, if any. For solutions only, each found candidate is then applied with Apply a solution to an intent and marked applies, does not apply, or applies but needs a new one. Each solution's measures of success are broken into purpose statements, and a metric solution is found for each purpose with Find an applicable solution and applied, or a new one is proposed from the purpose. Last, from the question the type exists to answer, read from the template data by the parameter, and the intent's vision, background, what is already specified and, for problems, the signals from Ground problems in context that no problem explains yet, many new candidates are proposed, only for what is still uncovered, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, marked reused or new, and the choice is left to the owner or to Write specifications. All of this can be worked out by anyone from what is given; one step has a required operator, the intent's owner (human): choosing what to keep, cut, change or add. For solutions, `esoi apply --to INTENT` with the drafted lines hands over what may already do each, and with `--drafts` keeps the set as a draft, each line marked applied or new.
- **Metric (inherited from brainstorm-specifications):** **[Measure exploration yield](../../../understanding/brainstorm_specifications/SPECS.md#metric-for-brainstorm-specifications):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there.

- **[Explain a phenomenon](SPECS.md#explain-a-phenomenon)**: Say why something is as it is, in laws that cases could contradict.
- **[Explain structure](SPECS.md#explain-structure)**: Say what something is made of.
- **[Explain systems](SPECS.md#explain-systems)**: Say how parts together do what none does alone.
- **[Explain interaction](SPECS.md#explain-interaction)**: Say how one thing affects another.
- **[Explain change](SPECS.md#explain-change)**: Say how one thing becomes different over time.
- **[Explain evolution](SPECS.md#explain-evolution)**: Say how a population becomes different over generations.
- **[Explain events](SPECS.md#explain-events)**: Say why one thing happened when it did.
- **[Explain meaning](SPECS.md#explain-meaning)**: Say what something signifies.
- **[Explain value](SPECS.md#explain-value)**: Say why something matters to those it matters to.
- **[Explain experience](SPECS.md#explain-experience)**: Say what something is like for whoever lives it.
- **[Construct theory](SPECS.md#construct-theory)**: Put every theory worth comparing in front of whoever has to explain something.

## Specification files

- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
