# Specifications of start_where_owner_is

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../SPECS.md#ui)

## Solutions

### start-where-owner-is

<!-- esoi-base: name=07712dec approach=b898c0a6 purpose=04717c5f description=5a7abd9b out_of_scope=dcacf3f9 measures_of_success=a681353c milestones=9eb593f7 parameters=36ec7d7e inputs=28ecc748 outputs=72a01aac application_question=2cc6854d problem_ids=38e35816 ideal_ids=82e33341 metric_ids=234fc041 implementations=0c74e777 authoritative_metric_id=234fc041 milestones_sentence=fbfdbb3c -->

> No implementation is selected yet.

**Name:** Start where the owner is

**Approach:** Begin from what the owner wants for their whole life, and start each new intention underneath the intention it serves.

**Purpose:** Give every intent owner the best entry into the framework for where they are now.

**Description:** Life Design comes first: the owner's top intentions are specified once. After that, Quest creation starts each new intention underneath the top intention it serves, so it has a place before any work begins. Both are interfaces over the framework's systems and improve as they do.

**Out of scope:** Steps after the entry; the rest of the path belongs to the solution this sub-intent implements.

**Measures of success:** The time and attention an intent owner spends from first stating an intent until it has its place underneath the intention it serves.

**Milestones:**
- thirty-simulated-owners [metric=metric-start-where-owner-is@tier-4]
  - **Sentence:** Tier 4 of Application effort on 30 simulated intent owners.

**Parameters:** starting_point (where the owner enters: whole life, new intention, or project under way; whole life by default)

**Inputs:**
- owner
- current_focus (what they want now or the area of their life they want to improve)

**Outputs:** intent (the intent the owner enters at, placed underneath the intention it serves)

**Application question:** What do you want now?

**Problem ids:**
- [prob-structure-reinvented](../../SPECS.md#prob-structure-reinvented) (Missing root structure)
- [prob-no-order-to-follow](../the_steps/SPECS.md#prob-no-order-to-follow) (No order to follow)

**Ideal ids:**
- [ideal-adoptable-structure](../../SPECS.md#ideal-adoptable-structure) (Rooted intention)

**Metric ids:**
- [metric-start-where-owner-is](#metric-for-start-where-the-owner-is)

**Implementations:**
- [quest-esoi-integration](#start-where-owner-isquest-esoi-integration) (Quest ESOI Integration)

**Authoritative metric id:** [metric-start-where-owner-is](#metric-for-start-where-the-owner-is)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### start-where-owner-is:quest-esoi-integration

<!-- esoi-base: name=f2421023 description=c7a79295 advantages=65e9e59e disadvantages=cd04cad6 solution_id=0070cbff -->

**Name:** Quest ESOI Integration

**Description:** Quest, a product that applies ESOI, is where the owner enters. Life Design comes first, where the owner's top intentions are specified once. Quest creation then starts each new intention underneath the top intention it serves, so the intention has its place before any work begins. Both are interfaces of Quest over the framework's solutions, so each improves as the solutions beneath it improve.

**Advantages:** Because the top intentions are specified once, no later intention restates them, and every new intention inherits the purpose of the one above it. Because each intention starts underneath the intention it serves, work that begins small is already connected to what the owner wants most.

**Disadvantages:** It is a specification only: no measurement of the time and attention an owner spends before an intention has its place has been run for it. An owner who has not yet specified any top intention must start with Life Design, which asks more than a single new intention needs.

**Solution id:** [start-where-owner-is](#start-where-owner-is) (Start where the owner is)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids, Baseline.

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
