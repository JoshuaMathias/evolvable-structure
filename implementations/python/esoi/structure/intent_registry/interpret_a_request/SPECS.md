# Specifications of interpret_a_request

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Solutions

### interpret-a-request

<!-- esoi-base: name=d58d4e15 approach=1cf52018 purpose=903ffc29 description=1c7a2fac out_of_scope=5b0b2131 measures_of_success=71e486ba milestones=ddd9ee1c parameters=45c21090 inputs=9ef1b1e9 outputs=be1adee7 effects=7536ee86 usage_notes=cf9eb7d6 problem_ids=fffaecf2 ideal_ids=82e33341 metric_ids=ac9f14e8 implementations=d8a59809 authoritative_metric_id=ac9f14e8 milestones_sentence=39999155 -->

> Chosen now: [One question with the candidates as commands](#interpret-a-requestquestion-with-commands) (it is the one selected).

**Name:** Interpret a request

**Approach:** Give the text and the candidates to the caller's classifier, accept only an answer that names a candidate, and otherwise ask one question whose choices are exact commands.

**Purpose:** Take a request in the person's own words to the act or solution it means, without ESOI reading the words.

**Description:** A person says what they want in their own words, and the same request worded another way should reach the same place. ESOI does not read the words: it hands the text, with the candidates (the acts open for the person, and the intents and solutions of the project as ids, names and purposes), to a classifier the caller supplies and records which arm answered. With no classifier, or when the classifier is a paid one that was not approved, or its answer names nothing offered, it asks one question with every candidate as an exact command, which reads nothing of the words.

**Out of scope:** Understanding the words (the classifier's), and doing what the request asks (the chosen act's).

**Measures of success:** The share of requests that reach the act the person meant, and the share of reworded requests that reach the same one as the first wording.

**Milestones:**
- model-free-question
  - **Sentence:** A request worded two ways gets the same question, with every candidate as an exact command.
- classifier-arm
  - **Sentence:** A caller's classifier chooses among the candidates and its arm is recorded.

**Parameters:**
- classifier (module:function named by ESOI_CLASSIFIER; none by default)
- paid_ok (a classifier declared PAID = True is refused without it)

**Inputs:**
- person (an opaque key supplied by the caller)
- text (the person's words)
- candidates (the open acts, and the intents and solutions, as ids, names, purposes and commands)

**Outputs:**
- chosen (a candidate and its command) or question (the candidates as exact commands)
- arm (which arm answered)

**Effects:** Writes one line to the person's interaction record: when, the arm, what it chose and a digest of the text (not the text).

**Usage notes:** With no classifier the person is asked: which of these do you mean?

**Problem ids:**
- [prob-request-reaches-no-act](../../SPECS.md#prob-request-reaches-no-act) (Request reaches no act)
- [prob-progress-waits-on-people](../../../SPECS.md#prob-progress-waits-on-people) (Progress waits on people)

**Ideal ids:**
- [ideal-adoptable-structure](../../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-interpret-a-request](#metric-for-interpret-a-request)

**Implementations:**
- [question-with-commands](#interpret-a-requestquestion-with-commands) (One question with the candidates as commands)

**Authoritative metric id:** [metric-interpret-a-request](#metric-for-interpret-a-request)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### interpret-a-request:question-with-commands

<!-- esoi-base: name=709bd679 description=542bd095 advantages=db0696b0 disadvantages=910c42c2 artifacts=ec9fb740 solution_id=73f7580f uses_solution_ids=b4c2e16c -->

**Name:** One question with the candidates as commands

**Description:** `esoi interpret --person KEY TEXT` builds the candidates from the person's open acts and `esoi focus`, calls the classifier named by ESOI_CLASSIFIER when there is one and it is allowed, and otherwise prints the question and a numbered list of exact commands.

**Advantages:** Nothing in ESOI reads the words, so a wrong guess from a word list cannot happen, and a classifier can be swapped without changing ESOI.

**Disadvantages:** Without a classifier the person picks from the whole list, which is long in a large project; the classifier arm needs a model the caller pays for.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/interpret_a_request/interpret.py](interpret.py)

**Solution id:** [interpret-a-request](#interpret-a-request) (Interpret a request)

**Uses solution ids:**
- [evolve-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Interpret a request

<!-- esoi-base: purpose=2a9a4a1f cascading_conditionals=9b27496d formula=740fdc59 expiration=d21eac61 solution_ids=73f7580f measuring_solution_ids=f9028ead parameters=06ad5e86 cascading_conditionals_instruction=beb974e3 -->

**Metric id:** metric-interpret-a-request · **Measures:** [interpret-a-request](#interpret-a-request)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of requests that reach the act the person meant, with reworded requests reaching the same act as the first wording.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would take a request to what it means without ESOI reading the words.
- question [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One request worded two ways is asked of the model-free arm and gets the same question.
- thirty [sample=sample:30 | real=yes | tier=4 | perspective=domain-expert]
  - **Instruction:** Thirty requests, each worded two ways, are classified by the caller's classifier and each is read back by the person who made it.

**Expiration:** Results expire when the candidates or the question change; a tier's result otherwise stands.

**Solution ids:**
- [interpret-a-request](#interpret-a-request) (Interpret a request)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the request reaches the act the person meant, however it is worded. Perspective: the person who asked.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
