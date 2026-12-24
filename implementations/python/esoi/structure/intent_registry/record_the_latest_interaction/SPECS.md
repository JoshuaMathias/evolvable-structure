# Specifications of record_the_latest_interaction

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Problems

### prob-asked-twice-or-stale

<!-- esoi-base: name=d7551589 description=61ed7673 who_has_it=0747e7a6 significance=7725c808 impediment=e0351fad constraints=bc57c547 workarounds=d7c5319c solution_ids=8b153c2e ideal_ids=357834a0 -->

**Name:** Asked twice or answered stale

**Description:** A person is asked the same question again, or answers a question about specifications that have since changed, so effort is repeated and answers are applied to what they were not about.

**Who has it:** Any person offered acts through a terminal, a chat or an app, and the owners whose specifications the answers change.

**Significance:** Repeated questions teach people to ignore the questions; a stale answer written over changed specifications destroys work the person did not mean to touch.

**Impediment:** Several places may offer the same act at the same moment, and the specifications may be changed by someone else between the offer and the answer.

**Constraints:** Keep only the latest offer and answer per person and act; refuse an answer whose specifications changed; ask nothing already answered.

**Workarounds:** Asking again every time, or applying whatever answer arrives.

**Solution ids:**
- [record-the-latest-interaction](#record-the-latest-interaction) (Record the latest interaction)

**Ideal ids:**
- [ideal-lasting-progress](../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Solutions

### record-the-latest-interaction

<!-- esoi-base: name=f2d178b4 approach=f9be4f56 purpose=d59ce603 description=6cbc58eb out_of_scope=a85aab1b measures_of_success=ed12bb32 milestones=5d6aff57 parameters=1b160bc2 inputs=b8b4469b outputs=0f4f9d3d effects=9e174135 application_question=3a6e6a9c problem_ids=d2d03984 ideal_ids=357834a0 metric_ids=89c032a1 implementations=701ff57c authoritative_metric_id=89c032a1 milestones_sentence=b6e22eaa -->

> Chosen now: [File store](#record-the-latest-interactionfile-store) (it is the one selected).

**Name:** Record the latest interaction

**Approach:** Record each act offered to a person key with the digest of the specifications it rests on; accept an answer by choice id only while that digest holds; close the act for everyone on the first authorized answer.

**Purpose:** Keep what was last offered to a person, and what became of it, so nothing is asked twice and one authorized answer closes an act for everyone.

**Description:** A person who is offered an act and answers it later, or in another place, should not be asked again, and an answer from one owner should close the act for the others. ESOI keeps, for each person key a caller supplies, the acts it offered, what they were offered against (the digest of the specifications), whether each is open, answered, deferred or stale, who answered and what. It does not talk to the person and does not read free text: a caller (a chat, a task runner, a user interface) owns the conversation, and chooses a choice id of the act. The person is an opaque key; ESOI never resolves identity.

**Out of scope:** The conversation, the words, and who the person is (the caller's); interpreting free text.

**Measures of success:** The share of offered acts answered once and never offered again after the answer, and the share of answers refused because the specifications had changed that were offered again.

**Milestones:**
- one-person-round-trip
  - **Sentence:** One person is offered an act, defers it, is offered it again when due, and answers it once.
- two-owners-one-act
  - **Sentence:** Two owners are offered one act; the first answer closes it for both and the second's different answer is kept as a disagreement.

**Parameters:**
- focus (what to offer about: an intent or a solution id, from the caller; the last focus is only the default)
- store (the file store by default; ESOI_INTERACTION_STORE=module:factory names another)

**Inputs:**
- person (an opaque key supplied by the caller)
- act (the act `esoi next` returned)
- choice (one of the act's choice ids)

**Outputs:**
- record (the acts with their status)
- answer (what was applied, and by whom)

**Effects:** Writes esoi/interactions/PERSON.json, the answer's own change (for example a placement), and knowledge on the solution when an answer teaches; refuses an answer without a person key or against changed specifications.

**Application question:** What do you want to be asked about first?

**Problem ids:**
- [prob-asked-twice-or-stale](#prob-asked-twice-or-stale) (Asked twice or answered stale)

**Ideal ids:**
- [ideal-lasting-progress](../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

**Metric ids:**
- [metric-latest-interaction](#metric-for-record-the-latest-interaction)

**Implementations:**
- [file-store](#record-the-latest-interactionfile-store) (File store)

**Authoritative metric id:** [metric-latest-interaction](#metric-for-record-the-latest-interaction)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### record-the-latest-interaction:file-store

<!-- esoi-base: name=ec737c1d description=40afbea6 advantages=c8d247d7 disadvantages=ddb506e9 artifacts=73de2a26 solution_id=8b153c2e uses_solution_ids=623144ea -->

**Name:** File store

**Description:** One JSON file per person key in `esoi/interactions/`, beside the specifications and committed-optional, read and written through a small store interface (`load`, `save`, `keys`) so a deployment can name a durable store with ESOI_INTERACTION_STORE.

**Advantages:** It needs nothing installed, can be read by a person, and travels with the repository when the owner wants it to.

**Disadvantages:** Two writers at once can overwrite each other (the record carries a revision so a stale write is refused, but the file is not locked), and the keys must never be real names.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/record_the_latest_interaction/interactions.py](interactions.py)

**Solution id:** [record-the-latest-interaction](#record-the-latest-interaction) (Record the latest interaction)

**Uses solution ids:**
- [evolve-data-model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) (Evolve a data model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Record the latest interaction

<!-- esoi-base: purpose=9a85a588 cascading_conditionals=4c72a453 formula=740fdc59 expiration=778674bf solution_ids=8b153c2e measuring_solution_ids=f9028ead parameters=cb6a7716 cascading_conditionals_instruction=d76a83cb -->

**Metric id:** metric-latest-interaction · **Measures:** [record-the-latest-interaction](#record-the-latest-interaction)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of offered acts that were answered once and never offered again after the answer, over the acts evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would stop an act being asked twice.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One person and then two owners are offered an act, and each is answered, deferred or refused as the specifications say.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty acts are offered and answered across people; none is offered again after its answer.

**Expiration:** Results expire when the record's schema changes; a tier's result otherwise stands.

**Solution ids:**
- [record-the-latest-interaction](#record-the-latest-interaction) (Record the latest interaction)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: an offered act is answered once and never offered again after the answer. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
