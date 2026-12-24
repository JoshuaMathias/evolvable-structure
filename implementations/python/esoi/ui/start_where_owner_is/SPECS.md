# Specifications of start_where_owner_is

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../SPECS.md#ui)

## Solutions

### start-where-owner-is

<!-- esoi-base: name=07712dec approach=188c756b purpose=04717c5f description=92238ecd out_of_scope=dcacf3f9 measures_of_success=1ad09d83 milestones=9eb593f7 parameters=49aecb9c inputs=f37b354b outputs=103eed0d usage_notes=c10aac91 application_question=01c3140d problem_ids=38e35816 ideal_ids=82e33341 metric_ids=234fc041 implementations=8c6ed13d authoritative_metric_id=234fc041 milestones_sentence=fbfdbb3c -->

> Chosen now: [Product ESOI Integration](#start-where-owner-isproduct-esoi-integration) (it is the one selected).

**Name:** Start where the owner is

**Approach:** Take the owner's prompt as the answer to the one question, ask it aloud once and only when nothing was given, and begin from what the owner says they are trying to do now; an empty answer or I don't know goes straight to Life Design, with no second ask.

**Purpose:** Give every intent owner the best entry into the framework for where they are now.

**Description:** What goes first depends on what the owner is trying to do right now, so the entry asks its one application question. A prompt the owner has already sent, with nothing else specified, is the answer, so the question is asked aloud only when nothing was given. Life Design comes first when, the question having been asked once, the owner gives nothing or does not know: the owner's top intentions are specified once, as one integrated self. A new intention is its own top-level intent with no parent; the Specify loop records the link later, when the owner's whole-life intent has a solution it serves. Both are interfaces over the framework's systems and improve as they do.

**Out of scope:** Steps after the entry; the rest of the path belongs to the solution this sub-intent implements.

**Measures of success:** The time and attention an intent owner spends from first stating what they want until it is specified as an intent of their own.

**Milestones:**
- thirty-simulated-owners [metric=metric-start-where-owner-is@tier-4]
  - **Sentence:** Tier 4 of Application effort on 30 simulated intent owners.

**Parameters:** default_entry (the solution applied when the owner does not know or does not say what they want now; Specify an integrated self by default)

**Inputs:**
- owner
- top_of_mind (what the owner has on their mind now: a prompt sent with nothing else specified is bound here, so it is asked aloud only when this is empty; the question is asked once, and an empty answer or I don't know goes straight to the default entry, Life Design, with no re-ask)
- existing_material (optional: for a project under way, what exists already)

**Outputs:** intent (the intent the owner enters at: its own top-level intent with no parent, or the set of top-level intents Life Design proposes)

**Usage notes:** Routes by what the owner has on their mind; the matcher is built: `esoi next --prompt "WORDS"` (or `esoi interpret --person KEY WORDS`) hands the words to the caller's classifier (ESOI_CLASSIFIER, a model or a person; refused when it declares PAID) or, with none, asks one question listing every candidate with its exact command. ESOI reads none of the words, so which candidate fits is chosen by the person or the classifier. My whole life is `esoi intent design NAME --vision V --areas "A;B"` (a dry run until --apply). The same request asked twice with the same input and code returns the kept output, marked "kept: input and code unchanged" (`esoi next` twice is byte-identical; ESOI_REUSE_DIR names where kept outputs live). A new intention is created as its own top-level intent with no parent. A project under way is treated as a new intention, and what exists already is passed as existing_material to the Specify loop. My whole life, or an answer that is not known or not said, goes to Specify an integrated self (specify-integrated-self). An answer that matches none of these gets one clarifying question, and if it is still unmatched it is treated as an unplaced new intention. In a project with no intent yet, a new intention is written with `esoi intent add`: the first intent becomes the top intent and later ones are subfolders. The question is asked once: an empty answer, I don't know or nothing said goes straight to Specify an integrated self, with no re-ask. What the person is asked: "What's top of mind right now?"

**Application question:** Where should someone begin who doesn't know, or doesn't say, what they want now?

**Problem ids:**
- [prob-structure-reinvented](../../SPECS.md#prob-structure-reinvented) (Missing root structure)
- [prob-no-order-to-follow](../the_steps/SPECS.md#prob-no-order-to-follow) (No order to follow)

**Ideal ids:**
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-start-where-owner-is](#metric-for-start-where-the-owner-is)

**Implementations:**
- [product-esoi-integration](#start-where-owner-isproduct-esoi-integration) (Product ESOI Integration)

**Authoritative metric id:** [metric-start-where-owner-is](#metric-for-start-where-the-owner-is)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

### specify-integrated-self

<!-- esoi-base: name=6f0adb4a approach=3ec71f36 purpose=9f1f236c description=0cca5e9f out_of_scope=99cfd603 measures_of_success=8c1e4a79 milestones=837b1266 parameters=18ae572f inputs=b8f03d6c outputs=c8b73acf effects=77601d63 usage_notes=fd502405 application_question=ab8d1810 problem_ids=38e35816 ideal_ids=82e33341 metric_ids=176662c8 implementations=4926be7e authoritative_metric_id=176662c8 milestones_sentence=88d346c2 -->

> Chosen now: [Life design flow](#specify-integrated-selflife-design-flow) (it is the one selected).

**Name:** Specify an integrated self

**Approach:** Start from what they would say at the end of their life, gather everything they want and must do, propose the areas that cover it, and let them reshape and confirm; then create the one top intent with a solution and a placed intent for each confirmed area.

**Purpose:** Give a person one integrated self: a coherent set of top-level intents that what they want and must do all falls under.

**Description:** A person's wants and musts reach work only when they fall under one coherent self, and a person who does not know where to begin needs one place to begin. The person answers what they would say at the end of their life and lists everything they want and must do; the areas of their life are proposed from that (by a model or by them, never from a list that is the same for everyone), and the person reshapes and confirms them before anything is created. What is created is ONE integrated-self top intent whose solutions are those areas, and for each area an intent that implements its solution.

**Out of scope:** What happens after the intents exist (the Specify loop for each intent); placing existing work under the intents; the first piece of work.

**Measures of success:** The share of the person's items covered, the share of proposed areas the person keeps, and the time and attention the person spends to a confirmed set.

**Milestones:**
- one-owner [metric=metric-specify-integrated-self@tier-3]
  - **Sentence:** One real owner completes it and keeps the set.
- thirty-simulated-owners [metric=metric-specify-integrated-self@tier-4]
  - **Sentence:** Tier 4 of Specify an integrated self on 30 simulated owners.

**Parameters:**
- owner (whose meaning is represented, the person)
- suggestion_count (the target number of top intents, about four; more are allowed and the person is reminded gently at five or more)

**Inputs:**
- end_statement (what the person could say at the end of their life to know they're satisfied with it)
- everything (everything they want to do in their life and must do in a day or year, one item per line)
- existing_intents (those already kept)
- feedback (optional: how to change the proposals)

**Outputs:** top_intent (the one integrated-self intent, with one solution for each confirmed area of life, and for each area an intent that implements that solution; every item of everything falls under an area, or is left out on purpose)

**Effects:** After the person confirms, creates the integrated self as one top intent, a solution of it for each confirmed area, and for each area an intent that implements its solution, so each is placed and none is left unplaced. The areas are proposed from what the person gathered, by a model or by them: `esoi intent design NAME --vision TEXT --areas "A;B=vision" --apply` writes the confirmed set (with nothing gathered, `--seed` uses a labelled seed of four areas, and says so). `esoi intent add --implements` and `esoi specs add` add an area later. A name already kept is updated and not duplicated.

**Usage notes:** The areas are proposed from the person's end statement and list, which is a judgement for a model or the person; the deterministic part writes the confirmed list. The rows of data/integrated_self_areas.csv are only a labelled seed for when nothing was gathered, used with --seed and never a default for everyone. An area is a solution of the one top intent, and the intent for it implements that solution: it sits in the top intent's folder with `implements` set, so it is placed. A way to ask the person for their end statement: "At the end of your life, what is one thing you could say to remind yourself that you're satisfied with the life you lived?"

**Application question:** Whose life is it, and about how many main intents should it hold?

**Problem ids:**
- [prob-structure-reinvented](../../SPECS.md#prob-structure-reinvented) (Missing root structure)
- [prob-no-order-to-follow](../the_steps/SPECS.md#prob-no-order-to-follow) (No order to follow)

**Ideal ids:**
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-specify-integrated-self](#metric-for-specify-an-integrated-self)

**Implementations:**
- [life-design-flow](#specify-integrated-selflife-design-flow) (Life design flow)

**Authoritative metric id:** [metric-specify-integrated-self](#metric-for-specify-an-integrated-self)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### start-where-owner-is:product-esoi-integration

<!-- esoi-base: name=75181a3c description=cee86bfc advantages=431c3596 disadvantages=3b25fe98 solution_id=0070cbff uses_solution_ids=ba33a661 -->

**Name:** Product ESOI Integration

**Description:** A product that applies ESOI is where the owner enters. It asks the one entry question of the solution, and when the owner does not know or does not say, Life Design comes first, where the owner's top intentions are specified once through Specify an integrated self. A new intention is created as its own top-level intent with no parent. Both are interfaces of the product over the framework's solutions, so each improves as the solutions beneath it improve.

**Advantages:** Because the top intentions are specified once, no later intention restates them. Because the entry asks one question and a new intention needs no parent chosen first, work can begin small and the link to what the owner wants most is recorded later, when the owner's whole-life intent has a solution it serves.

**Disadvantages:** It is a specification only: no measurement of the time and attention an owner spends before an intent of their own exists has been run for it. An owner who does not know what they want now is taken through Life Design, which asks more than a single new intention needs.

**Solution id:** [start-where-owner-is](#start-where-owner-is) (Start where the owner is)

**Uses solution ids:**
- [specify-integrated-self](#specify-integrated-self) (Specify an integrated self)
- [evolve-way-of-working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Baseline.

### specify-integrated-self:life-design-flow

<!-- esoi-base: name=bd13c9e1 description=0ae990a8 advantages=6bacc613 disadvantages=adc90d28 solution_id=3813a552 uses_solution_ids=5048992d -->

**Name:** Life design flow

**Description:** Translated from the life design flow of a product that applies ESOI: one answer from the end of life, one list of everything wanted and needed, a proposal of about four top-level intents, reshaping by the person with the AI rewriting only the intents that need it, and one batch that creates the confirmed intents. The answers are kept so a changed answer resumes at the first changed step.

**Advantages:** Because the person starts from the end of their life and from everything, the intents cover what they want and not what is easiest to name, and nothing is created until they confirm.

**Disadvantages:** It is a specification only: no owner has been followed through it here. The product's flow states no maximum number of reshaping rounds, so a stopping rule is still to be written, and placing existing work and starting a first piece of work stay outside it.

**Solution id:** [specify-integrated-self](#specify-integrated-self) (Specify an integrated self)

**Uses solution ids:**
- [evolve-way-of-working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Baseline.

## Metrics

### Metric for Start where the owner is

<!-- esoi-base: cascading_conditionals=1fc009a9 formula=731bf5b1 expiration=9b53716f solution_ids=0070cbff measuring_solution_ids=8e9649c6 parent_metric_ids=954550da cascading_conditionals_instruction=397b02b3 cascading_conditionals_pass=84c5c8f8 cascading_conditionals_when=dc55b44a -->

**Metric id:** metric-start-where-owner-is · **Measures:** [start-where-owner-is](#start-where-owner-is)

**Formula:** [(measure-adoption-effort, 1)]

> **Measured by:**
>
> - **Measure application effort** ([measure-adoption-effort](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that every specification answers each required field of its template and that every connection between specifications resolves.
  - **Pass:** Every specification is complete and connected.
  - **When:** After the idea tier passes.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated intent owner is taken from a first statement to a placed intent, and the time and attention spent are recorded against the best alternative path.
  - **Pass:** The effort is below the alternative path's.
  - **When:** After the form tier passes.
- thirty-owners [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse simulated intent owners do the same, stopping at the first failure.
  - **Pass:** All thirty are below the alternative path's.
  - **When:** After one case passes.

**Expiration:** Results expire when the entries an owner can start from change; a tier's result otherwise stands.

**Solution ids:**
- [start-where-owner-is](#start-where-owner-is) (Start where the owner is)

**Measuring solution ids:**
- [measure-adoption-effort](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-apply-the-framework)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.

### Metric for Specify an integrated self

<!-- esoi-base: purpose=4a13ab76 cascading_conditionals=ad3ce71b formula=1e04afb9 expiration=b27ffc2d solution_ids=3813a552 measuring_solution_ids=dc122535 cascading_conditionals_instruction=76050fcc cascading_conditionals_when=dd0c5622 -->

**Metric id:** metric-specify-integrated-self · **Measures:** [specify-integrated-self](#specify-integrated-self)

**Formula:** [(measure-intent-fidelity, 1), (measure-intent-owner-value-efficiency, 1), (measure-adoption-effort, 1)]

> **Measured by:**
>
> - **Measure intent fidelity** ([measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity)): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
> - **Measure intent owner value efficiency** ([measure-intent-owner-value-efficiency](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency)): Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
> - **Measure application effort** ([measure-adoption-effort](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Purpose:** The share of a person's items that fall under a confirmed top-level intent, and the share of proposed intents they keep, averaged over the owners evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely it would give a person one integrated self.
  - **When:** Before an implementation is built.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=human]
  - **Instruction:** One real owner answers the questions, receives the proposals, reshapes them and keeps a set; the items covered and the intents kept are counted.
  - **When:** After the idea tier passes.
- thirty-owners [sample=sample:30 | real=yes | tier=4]
  - **Instruction:** Thirty diverse simulated owners do the same.
  - **When:** After one owner passes.

**Expiration:** Results expire when the questions or the proposal step change; a tier's result otherwise stands.

**Solution ids:**
- [specify-integrated-self](#specify-integrated-self) (Specify an integrated self)

**Measuring solution ids:**
- [measure-intent-fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity) (Measure intent fidelity)
- [measure-intent-owner-value-efficiency](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency) (Measure intent owner value efficiency)
- [measure-adoption-effort](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
