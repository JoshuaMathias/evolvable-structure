# Records of structure_budget

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../RECORDS.md#structure)

## Problems

### prob-structure-costs-more-than-it-returns

<!-- esoi-base: name=0a3c0fc0 description=491ca6b1 who_has_it=3d631347 significance=56a153ba impediment=5e1fec0a workarounds=e13dcbf5 solution_ids=4df95d9c ideal_ids=7c87f20e parent_problem_ids=1749fd6d -->

**Name**: Structure costs more than it returns

**Description**: Every rule, record and check adds work to each change, and past a point contributors spend more time satisfying the structure than improving the code.

**Who has it**: Contributors making small changes, and Joshua weighing the structure's value.

**Significance**: Overbuilt structure gets bypassed, faked or abandoned, which loses its benefits entirely.

**Impediment**: The value of structure shows up later and spread out, while its cost is felt now on each change.

**Workarounds**: Lightweight conventions, opt-in tooling, waivers.

**Solution ids**:
- [structure-budget](#structure-budget) (Structure Budget)

**Ideal ids**:
- [ideal-proportionate-structure](#ideal-proportionate-structure) (Proportionate structure)

**Parent problem ids**:
- [prob-others-cannot-adopt](../../understanding/the_standard/RECORDS.md#prob-others-cannot-adopt) (Others cannot adopt)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-rules-unjustified

<!-- esoi-base: name=bda3263b description=d80c424f who_has_it=48526a17 significance=0428ee1b impediment=f2f12544 workarounds=e9c39d6f solution_ids=4df95d9c ideal_ids=34264c19 parent_problem_ids=887459ad -->

**Name**: Rules unjustified

**Description**: A rule is kept in code with no record of the mistake that justified it or of what it has caught since, so whether it still earns its place, or why its limit has its value, cannot be told without asking its author.

**Who has it**: Maintainers deciding whether to keep, change or drop a rule.

**Significance**: Rules multiply and each adds work to every change; a rule that has stopped catching mistakes is only cost, and one with an unexplained limit gets waived or copied.

**Impediment**: A rule is a function whose reason lives in its author's head, the ids carry no meaning, and what a rule catches is not logged.

**Workarounds**: Comments in the rule code; the generated list of rules; review.

**Solution ids**:
- [structure-budget](#structure-budget) (Structure Budget)

**Ideal ids**:
- [ideal-rules-earn-their-place](#ideal-rules-earn-their-place) (Rules earn their place)

**Parent problem ids**:
- [prob-structure-costs-more-than-it-returns](#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-proportionate-structure

<!-- esoi-base: name=da048c5d principle=399aa46d state_description=e18589ae hints_of_measurement=695bf549 problem_ids=887459ad solution_ids=4df95d9c parent_ideal_ids=82e33341 -->

**Name**: Proportionate structure

**Principle**: The structure costs less than it returns, and a small change carries a small cost.

**State description**: Contributors find the structure helps them, small fixes stay small, and parts of the structure that stop paying are removed.

**Hints of measurement**: The effort and time the structure adds to a change stays small next to what it catches.

**Problem ids**:
- [prob-structure-costs-more-than-it-returns](#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)

**Solution ids**:
- [structure-budget](#structure-budget) (Structure Budget)

**Parent ideal ids**:
- [ideal-adoptable-structure](../../understanding/the_standard/RECORDS.md#ideal-adoptable-structure) (Adoptable structure)

### ideal-rules-earn-their-place

<!-- esoi-base: name=73888a98 principle=237af3af state_description=76695d8a hints_of_measurement=8898cf2e problem_ids=e224bda9 solution_ids=4df95d9c parent_ideal_ids=7c87f20e -->

**Name**: Rules earn their place

**Principle**: Every rule can say which mistake it prevents, and is removed when it stops catching any.

**State description**: Asking why a rule exists, or why its limit has its value, is answered from a record, and a rule that has caught nothing for a long time is listed for removal.

**Hints of measurement**: The share of rules with a recorded reason, and the share that caught something in the period.

**Problem ids**:
- [prob-rules-unjustified](#prob-rules-unjustified) (Rules unjustified)

**Solution ids**:
- [structure-budget](#structure-budget) (Structure Budget)

**Parent ideal ids**:
- [ideal-proportionate-structure](#ideal-proportionate-structure) (Proportionate structure)

## Solutions

### structure-budget

<!-- esoi-base: name=f9762d60 description=5e788653 purpose=5390670d approach=20b41980 out_of_scope=767a64e6 measures_of_success=faeb910a milestones=8e46a3fb knowledge=c86270ed parameters=bd3ce633 inputs=b875305f outputs=788412ee effects=9f295f1d usage_notes=335c5862 problem_ids=2846c229 ideal_ids=1c76de9e metric_ids=2714b0ba interface_name=9fcbbb79 implementations=3af3e5bd selected=7d26866f delegates_to=a5ee610b change_driver=f0371d4d -->

> Chosen now: [Written weighing rule](#structure-budgetwritten-weighing-rule) (it is the one selected).

**Name**: Structure Budget

**Description**: Keeps the structure from turning into overhead: a rule, record or sub-intent is admitted only with what it prevents, and what stops paying is pruned, by weighing what the structure costs each change against what it catches.

**Purpose**: Keep the structure's own cost in view: admit a rule, record or sub-intent only with what it prevents, and prune what stops paying.

**Approach**: Admit a rule only with the mistake it prevents and evidence that it still catches something; weigh the effort the structure adds to each change against the real mistakes it catches, and remove what catches nothing.

**Out of scope**: Removing what still catches real mistakes; running the rules.

**Measures of success**: Small changes stay small and every rule has caught something real. Standing conditions: The effort the structure adds to a change is known; each rule has the mistake that justifies it; rules, records and checks that catch nothing are removed.

**Milestones**: 1. Structure cost against catches: the time the check adds and the real violations it caught, recorded over a month.

**Knowledge**:
- Principle 12 (minimalism) and the skill's difficulties. *(best guess; the solution's knowledge field of structure-budget, migrated 2026-11-08)* <!-- k-structure-budget-1 -->
- developer-experience research. *(best guess; the solution's knowledge field of structure-budget, migrated 2026-11-08)* <!-- k-structure-budget-2 -->
- the repository's numbered rules. *(best guess; the solution's knowledge field of structure-budget, migrated 2026-11-08)* <!-- k-structure-budget-3 -->

**Parameters**: None yet.

**Inputs**: The check's history, time per check, files touched per change.

**Outputs**: A periodic report of cost against catches.

**Effects**: Proposes removals.

**Usage notes**: Not built yet beyond the written weighing rule and the ratchet that shows how waivers, enabled rules and floors moved since a base commit.

**Problem ids**:
- [prob-structure-costs-more-than-it-returns](#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)
- [prob-rules-unjustified](#prob-rules-unjustified) (Rules unjustified)

**Ideal ids**:
- [ideal-proportionate-structure](#ideal-proportionate-structure) (Proportionate structure)
- [ideal-rules-earn-their-place](#ideal-rules-earn-their-place) (Rules earn their place)

**Metric ids**:
- [metric-structure-cost-against-catches](#metric-structure-cost-against-catches) (Structure cost against catches)

**Interface name**: StructureBudgeting

**Implementations**:
- [written-weighing-rule](#structure-budgetwritten-weighing-rule) (Written weighing rule)
- [measured-cost-and-catches](#structure-budgetmeasured-cost-and-catches) (Measured cost and catches)

**Selected**: [written-weighing-rule](#structure-budgetwritten-weighing-rule) (Written weighing rule)

**Delegates to**:
- [structure-check](../structure_check/RECORDS.md#structure-check) (Structure Check)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### structure-budget:written-weighing-rule

<!-- esoi-base: solution_id=4df95d9c name=ee2a5862 description=fb7d00b9 advantages=6f546cfc disadvantages=13c0c9b6 artifacts=c694819d uses_solution_ids=a5ee610b -->

**Solution id**: [structure-budget](#structure-budget) (Structure Budget)

**Name**: Written weighing rule

**Description**: Before adding a sub-intent, rule or record, weigh its build and upkeep cost against what comparing alternatives and defining it clearly would gain, counted to the next highest priority milestone (docs/explanation/when-to-create-a-sub-intent.md), and weigh it again at each milestone.

**Advantages**: Costs nothing to adopt, works without code, and applies to any project. Selected because: it is the only arm built; weighing measured cost against catches needs a log of what each rule catches.

**Disadvantages**: Depends on people applying it; nothing measures the structure's cost automatically.

**Artifacts**:
- [implementations/python/esoi/structure/structure_budget/interface.py::WrittenWeighingRule](interface.py)

**Uses solution ids**:
- [structure-check](../structure_check/RECORDS.md#structure-check) (Structure Check)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### structure-budget:measured-cost-and-catches

<!-- esoi-base: solution_id=4df95d9c name=3d0c5984 description=012c715f advantages=765ea384 disadvantages=1db366f6 -->

**Solution id**: [structure-budget](#structure-budget) (Structure Budget)

**Name**: Measured cost and catches

**Description**: A tool records the time the check adds and which rules, records and checks caught a real violation, and proposes removing those that catch nothing over a period.

**Advantages**: Makes the cost visible and pruning evidence-based.

**Disadvantages**: Needs tooling and a history of catches; not every project merits it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-structure-cost-against-catches

<!-- esoi-base: name=9dbd4ee4 purpose=fc186eab record=6c719ea5 solution_ids=4df95d9c parent_metric_ids=6954269e -->

**Name**: Structure cost against catches

**Purpose**: Time and files the structure adds per change, against real violations it caught. No run measures it yet; the written weighing rule is applied by people.

**Record**: The time and files the structure adds per change, against the real violations it caught, noted per period.

**Solution ids**:
- [structure-budget](#structure-budget) (Structure Budget)

**Parent metric ids**:
- [metric-violation-detection](../structure_check/RECORDS.md#metric-violation-detection) (Violation detection)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals, Command, Run policy ids.
