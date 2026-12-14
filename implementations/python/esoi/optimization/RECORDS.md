# Records of optimization

**ESOI library's optimization tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### optimization

<!-- esoi-base: name=eaac6d8c vision_statement=d9b97a65 implements=2d995142 opportunities=c9498ea8 description=33365f2d advantages=a40f638c disadvantages=031f552b artifacts=fd257160 solution_coherence=07572b0f -->

**Name**: ESOI library's optimization tools

**Vision statement**: Solution implementations continuously improve through a pragmatic balance of measurement and efficient iteration.

**Implements**: [esoi-optimization](../RECORDS.md#esoi-optimization) (Pragmatic optimization)

**Opportunities**: An evidence engine for any project's evaluations: public evidence before paying, selection per circumstance, replayed model calls, ranking by probability. This creative space goes beyond picking one arm in one repository.

**Description**: An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked.

**Advantages**: The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit. The automation tools and associated documentation make it efficient for AI to continuously iterate on a human intent, while ensuring ESOI is appropriately applied. The automated display of ESOI specifications and tracking of human corrections facilitates human intervention.

**Disadvantages**: It pursues whatever the metric says, so a metric that misrepresents the owner is optimized just as faithfully. Its automation reaches only what a program can run; elsewhere a person applies the documentation by hand. A project must adopt the library's conventions and record layout before it benefits.

**Artifacts**:
- [implementations/python/esoi/optimization/flow.py::OptimizationFlow](flow.py) | the entry that calls each tool in turn
- [implementations/python/esoi/optimization/](.) | the tools themselves, one folder per solution
- $ esoi run | measures one implementation on a solution's cases
- $ esoi leaderboard | ranks the implementations of each solution
- $ esoi cascade | shows a metric's tiers and what to run next
- $ esoi select | shows or switches the implementation in use
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied

**Solution coherence**: Optimization is how a project comes to run its best implementation on evidence. The Measurement Harness runs each implementation through the shipped code on its solution's cases and records every result with its commit, cases and cost, and it shows through Discriminating Cases that those cases can fail a naive implementation. The Measurement Harness leaves the decision to run to When Metrics Are Run, which says whether a run is worth what it costs. When Metrics Are Run relies on the answer of Know What a Result Measures to tell whether the code a result measured has changed, and it consults Grade Public Evidence before paying to measure what others already have. Grade Public Evidence reads the standings of the Implementation Leaderboard to weigh what others measured. The Measurement Harness hands its rows to the Implementation Leaderboard, which turns them into an honest verdict, calling a winner only beyond the noise. Promote the Winner switches a selection when the Implementation Leaderboard shows a clear winner among the rows the Measurement Harness recorded, or proposes the switch when a person must approve it. Keep a Metric Record reads the relevant metric before and after each piece of work and keeps both readings, so progress is judged from a ledger rather than a closing message.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### prob-measurements-untrusted

<!-- esoi-base: name=316b52a6 description=a20608f0 who_has_it=1833f62f significance=46037d26 impediment=50e17314 workarounds=262416d2 solution_ids=c107081b ideal_ids=d27fc6ad parent_problem_ids=aae851f8 -->

**Name**: Measurements untrusted

**Description**: A number recorded on uncommitted code, on a different case set, typed by hand, or copied into prose that goes stale looks like evidence but cannot be reproduced. Two numbers from different conditions get compared as if they were alike.

**Who has it**: Anyone deciding from a result: reviewers, Joshua, the selection itself.

**Significance**: A wrong number leads to the wrong default, and once people notice untrustworthy numbers they stop reading metrics and go back to reading code.

**Impediment**: Provenance needs discipline every single time, several agents edit the same working copy at once, and noise makes small differences look real.

**Workarounds**: Experiment trackers (MLflow, Weights and Biases), CI artifacts, lab notebooks, statistical significance tests.

**Solution ids**:
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [discriminating-cases](measurement_harness/discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating Cases)
- [structure-check](../structure/structure_check/RECORDS.md#structure-check) (Structure Check)
- [keep-metric-record](keep_metric_record/RECORDS.md#keep-metric-record) (Keep a Metric Record)
- [public-evidence](when_metrics_are_run/public_evidence/RECORDS.md#public-evidence) (Grade Public Evidence)
- [esoi-optimization](../RECORDS.md#esoi-optimization) (Pragmatic optimization)

**Ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)

**Parent problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-simulated-arm-false-loss

<!-- esoi-base: name=997b88fc description=8e850390 who_has_it=33e1ca79 significance=28c4941b impediment=979888fd workarounds=7bb93419 solution_ids=a247d845 ideal_ids=f7567552 parent_problem_ids=97efeebd -->

**Name**: Simulated arm shows a false loss

**Description**: An arm that meters a deterministic stand-in for a model counts the calls a real model would make at no cost. It is recorded with an unknown model and cost, so the harness skips it as paid and the ranking rates a free rival cheaper than a cost that is merely unknown, reporting a loss that is not real.

**Who has it**: Maintainers of a project whose evaluations run offline stand-ins beside paid model arms.

**Significance**: A false loss sends a person to fix a selection that is right, and a skipped arm leaves its result stale.

**Impediment**: A missing price looks the same for a free stand-in and for a paid model whose price was not entered, so being free cannot be inferred from the cost alone; the arm has to declare itself.

**Workarounds**: Listing the arm as paid in configuration, or recording a zero cost by hand.

**Solution ids**:
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Ideal ids**:
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Measurements untrusted)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-one-run-decides-a-ranking

<!-- esoi-base: name=14140afa description=f54321c5 who_has_it=95600cda significance=99ba6cac impediment=0ad9a0b5 workarounds=6d44a631 solution_ids=6a86dd61 ideal_ids=bb0687e8 parent_problem_ids=97efeebd -->

**Name**: One run decides a ranking

**Description**: An arm that is run again and again has several results on the same cases and the same code, and the ranking reads only the newest, so a lucky or unlucky last run decides which arm leads and a record of the repeats changes nothing.

**Who has it**: Anyone whose selection rests on repeated runs of the arms: the check, the promotion and the cascade.

**Significance**: A model-calling arm passes a different number of cases on each run, so the newest run alone picks the leader by noise, and a consumer's own metric that pools its repeats then disagrees with the library's check.

**Impediment**: Only runs of the same code on the same cases are repeats, so the pool has to leave out a run of other code and a run on uncommitted code, and one pooled result must still compare with an arm run once.

**Workarounds**: A waiver on each disagreement naming the pending decision; a consumer's own pooling that the library's check does not see.

**Solution ids**:
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Measurements untrusted)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-any-lead-replaces-the-selected-arm

<!-- esoi-base: name=b69a8d28 description=4996c841 who_has_it=ae210d3f significance=b20d986b impediment=d866531c workarounds=73653564 solution_ids=6a86dd61 ideal_ids=bb0687e8 parent_problem_ids=97efeebd -->

**Name**: Any lead replaces the selected arm

**Description**: The cascade ranks arms by the pooled score alone, so an arm one case ahead of the selected one replaces it even when that lead is within noise and the selected arm is cheaper, and a metric cannot say what lead is enough, for the whole metric or for a part of its cases.

**Who has it**: Anyone whose metric separates arms that are close on accuracy but differ in cost or time: the check, the promotion and a consumer's own selection rule.

**Significance**: Switching on noise flips the selection back and forth between runs and pays more for no shown gain, while a consumer that writes its own rule for significance and cost tie-breaks then disagrees with the library's check and needs a waiver.

**Impediment**: A lead has to be judged on the pooled counts of repeated runs, per part of the cases when one part matters most, and the arms it does not separate need a rule of their own (cheaper per case, else the selected arm stays), all in the cascade grammar the records already use.

**Workarounds**: A waiver on each disagreement naming the pending decision; a consumer's own stage rule that the library's check does not see; the switching policy in the configuration (one alpha for a whole solution; not per stage or part).

**Solution ids**:
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Measurements untrusted)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-metric-measures-a-stand-in

<!-- esoi-base: name=4bc5ce1f description=0f8a3ce5 who_has_it=b914153d significance=cd0e1f71 impediment=e6877d69 workarounds=52dcf1f1 solution_ids=05f1eae6 ideal_ids=f7567552 parent_problem_ids=aae851f8 -->

**Name**: Metric measures a stand-in

**Description**: A metric scores a scripted judge, a mocked model or a canned answer instead of the real thing, so its number measures the plumbing around the thing and not the thing. A scripted judge that passes everything scores perfectly, and a decision built on the number has no evidence about the real thing behind it.

**Who has it**: Anyone choosing between alternatives by a metric, and the people who review the metric instead of the implementations.

**Significance**: Review by metric only works if the metric is real; a stand-in number looks like evidence and sends a person to adopt, or keep, the wrong implementation.

**Impediment**: A stand-in is the easy way to make a model-backed metric cheap, fast and repeatable, and a scripted run does test something real (the plumbing), so the number looks respectable.

**Workarounds**: Declaring the arm SIMULATED so the harness does not rank it as paid; unit tests of the plumbing. Neither stops a stand-in from being a solution's only metric.

**Solution ids**:
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [structure-check](../structure/structure_check/RECORDS.md#structure-check) (Structure Check)

**Ideal ids**:
- [ideal-faithful-measurement](#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)

**Parent problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-best-available-implementation

<!-- esoi-base: name=4be344b0 principle=c2c979ce state_description=75afde8d hints_of_measurement=2f794523 problem_ids=b2c434e3 solution_ids=5406cb5c parent_ideal_ids=161e6357 -->

**Name**: Best available implementation

**Principle**: A solution is served by the best implementation anyone can offer for its job, not by the one that was built first or is most familiar.

**State description**: The implementations selected for solutions always reflect the best alternative available across all known resources and methods.

**Hints of measurement**: Each selected implementation is the leader of its solution's leaderboard, the alternatives on that board include the ones outside evidence points to (public results graded before any paid run), and a better alternative that appears is measured and promoted rather than left unread.

**Problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-winner-not-adopted](promote_the_winner/RECORDS.md#prob-winner-not-adopted) (Winner not adopted)

**Solution ids**:
- [esoi-optimization](../RECORDS.md#esoi-optimization) (Pragmatic optimization)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [promote-the-winner](promote_the_winner/RECORDS.md#promote-the-winner) (Promote the Winner)
- [implementation-selection](../runtime/implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)

**Parent ideal ids**:
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Metric-chosen defaults)

### ideal-metric-chosen-defaults

<!-- esoi-base: name=4554c16e principle=543a7fa9 state_description=41fd8c67 hints_of_measurement=049f9392 problem_ids=fe211049 solution_ids=5406cb5c parent_ideal_ids=a7913531 -->

**Name**: Metric-chosen defaults

**Principle**: The implementation that runs is the one the solution's authoritative metric ranks best.

**State description**: When an alternative measures better it becomes the default without debate; when results tie, the record says so and why the default was kept.

**Hints of measurement**: Every selected implementation is the measured winner or a declared tie.

**Problem ids**:
- [prob-best-alternative-unknown](../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-winner-not-adopted](promote_the_winner/RECORDS.md#prob-winner-not-adopted) (Winner not adopted)
- [prob-selection-default-kept-twice](../runtime/implementation_selection/RECORDS.md#prob-selection-default-kept-twice) (Selection default kept twice)

**Solution ids**:
- [esoi-optimization](../RECORDS.md#esoi-optimization) (Pragmatic optimization)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [promote-the-winner](promote_the_winner/RECORDS.md#promote-the-winner) (Promote the Winner)
- [implementation-selection](../runtime/implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)

**Parent ideal ids**:
- [ideal-review-by-metric](../RECORDS.md#ideal-review-by-metric) (Optimized human value)

### ideal-trustworthy-evidence

<!-- esoi-base: name=b60bfbae principle=3a3a362e state_description=c7b87ef9 hints_of_measurement=e3395bbf problem_ids=33177c7d solution_ids=a4d7a605 parent_ideal_ids=161e6357 -->

**Name**: Trustworthy evidence

**Principle**: Every number can be reproduced from the code and the cases that produced it, and only like is compared with like.

**State description**: Seeing a result, you know exactly what code and cases produced it and can rerun it; numbers live in one place and are never retyped.

**Hints of measurement**: Every result carries its commit and case hash on clean code, and no number appears outside the results.

**Problem ids**:
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Measurements untrusted)
- [prob-one-run-decides-a-ranking](#prob-one-run-decides-a-ranking) (One run decides a ranking)
- [prob-simulated-arm-false-loss](#prob-simulated-arm-false-loss) (Simulated arm shows a false loss)
- [prob-metric-measures-a-stand-in](#prob-metric-measures-a-stand-in) (Metric measures a stand-in)
- [prob-any-lead-replaces-the-selected-arm](#prob-any-lead-replaces-the-selected-arm) (Any lead replaces the selected arm)

**Solution ids**:
- [esoi-optimization](../RECORDS.md#esoi-optimization) (Pragmatic optimization)
- [keep-metric-record](keep_metric_record/RECORDS.md#keep-metric-record) (Keep a Metric Record)
- [leaderboard](leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [structure-check](../structure/structure_check/RECORDS.md#structure-check) (Structure Check)
- [public-evidence](when_metrics_are_run/public_evidence/RECORDS.md#public-evidence) (Grade Public Evidence)

**Parent ideal ids**:
- [ideal-metric-chosen-defaults](#ideal-metric-chosen-defaults) (Metric-chosen defaults)

### ideal-faithful-measurement

<!-- esoi-base: name=30baa0d1 principle=05ef544d state_description=e22b067d hints_of_measurement=e2077dd1 problem_ids=cf415b61 solution_ids=f801c930 parent_ideal_ids=bb0687e8 -->

**Name**: Faithful measurement

**Principle**: What is measured is what ships.

**State description**: Every evaluation drives the live code path, so a better score means better behaviour for users.

**Hints of measurement**: Every measured implementation calls shipped code, and every case set can tell a broken implementation from a sound one.

**Problem ids**:
- [prob-evaluation-detached-from-shipped-code](measurement_harness/RECORDS.md#prob-evaluation-detached-from-shipped-code) (Evaluation detached from shipped code)
- [prob-measurements-untrusted](#prob-measurements-untrusted) (Measurements untrusted)
- [prob-simulated-arm-false-loss](#prob-simulated-arm-false-loss) (Simulated arm shows a false loss)
- [prob-metric-measures-a-stand-in](#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Solution ids**:
- [keep-metric-record](keep_metric_record/RECORDS.md#keep-metric-record) (Keep a Metric Record)
- [measurement-harness](measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [discriminating-cases](measurement_harness/discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating Cases)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](#ideal-trustworthy-evidence) (Trustworthy evidence)
