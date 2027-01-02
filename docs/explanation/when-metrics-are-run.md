# When metrics are run

A Metric is what gets run. A set of cases, a scorer and a harness are only how a particular metric is implemented. Running
a metric costs time and sometimes money, and a result is only worth deciding from while it is current. So *when* each metric
is run is a design question with the same shape as any other: it is a solution, with a problem, ideals, alternative
implementations and a metric of its own. This page writes it that way, using the specifications described in
[intent-types.md](intent-types.md); the questions each specification must answer are in [the templates](../reference/templates/), in the
author's words, and are not repeated here. A fill-in version for your own repository is
[metric-run-policy.md](../reference/templates/metric-run-policy.md).

## The problems

- **Results are stale when a decision is made.** The code or the cases changed after the number was recorded, or the number
  was recorded on code nobody can reproduce, and the choice rests on it anyway.
- **Paid runs happen without a decision behind them.** A full run of a model-calling metric is started out of habit, and the
  money is gone before anyone asked whether the answer was needed.
- **Runs are so heavy that nobody runs them.** A metric that takes an hour or a thousand calls is skipped, and then nothing
  is measured.
- **The world moves under a good result.** A model version or a price changes, and an old number quietly stops describing
  what ships.

## The ideals

- **A decision is always backed by a current result.** Anyone about to choose between alternatives can see when each was
  measured, on which commit and on which cases, and whether that still holds.
- **Spend is proportionate to the decision.** Cheap questions are asked often and expensive ones only when something depends
  on the answer.
- **Spend is approved before it happens.** The person who bears the cost knows the estimate and has said yes.

## The solution

A written policy per repository (the template is [metric-run-policy.md](../reference/templates/metric-run-policy.md)) that names, for
every Metric it governs, when it is run, in what stages, with what limit, who approves, and when its result stops counting.
The practice that has worked is below; each repository records its own version.

### Run a metric when what it teaches is worth what it costs

Metrics are not run for their own sake. A run is worth making when what it will teach (whether a change helped, which
alternative is better, whether a decision still stands) is worth the time and money it takes; the metric's cascading
conditionals are where that is written down. Code can change many times a day when an AI is working, and a metric re-run after
every change measures an implementation that is about to change again. So the default is to improve first and measure when a
choice turns on the number, and a changed file only informs: it says which recorded results no longer describe the code, it
does not order a run.

A metric whose implementations call no paid service and touch no live system is cheap, so while you work run the part that
covers what you changed, not everything, and run the rest when you are about to rely on the result. No commit hook and no step of
continuous integration runs metrics: a hook or a pipeline would turn every commit into a measurement nobody asked for. Continuous
integration runs the tests, the structure check and the hygiene scan.

An offline arm that counts the calls of a deterministic stand-in for a model declares itself (`SIMULATED = True`) so that it is
run with the offline arms. Its cost is then known to be zero; a missing price alone never makes an arm free, and never makes it
paid.

**Offline means no model.** The harness refuses to start a model command (`claude`, `codex`, `gemini`) in a run of an arm that is not
declared live (`PAID = True`, a `paid_arms` entry, or a run given `--max-calls`): the attempt raises an error in the case, is counted in
the row's details beside the metered calls, and `ESOI_OFFLINE=1` is set for a provider that wants to refuse by itself. A provider
that falls back to a binary found on the machine cannot make an offline run spend money.

**Offline means no network either, when you say so.** With `ESOI_OFFLINE=1` already set, `esoi run <component> --impl X` (and
`esoi run --stale`) first reads the arm's declared requirements, as `esoi.runtime.assemble_by_name.entry` does. An arm that declares `network(...)` is
pending: the run prints `pending-network`, starts nothing, builds no provider, records no row and exits 0 (it informs, it does not
fail). For an arm that declares nothing, the harness's guard also refuses outbound connections for the length of the run:
`socket.socket.connect`, `connect_ex` and `socket.create_connection` raise an error for any address that is not loopback or a
unix socket, so `urllib`, `requests`, `httpx` and `asyncio` clients cannot reach out while a service on `127.0.0.1` still answers.
Each refusal is counted in the row's details beside the refused model commands. A client written in C that opens its own sockets
is not seen, and an arm that must reach the network should declare `network(...)` so the run is pending instead of failing case by case.

**A cassette run can be a free stage.** With `--cassette DIR --cassette-only` the harness answers every wrapped model call from a
file of earlier responses and errors on a call it does not hold, so the run cannot spend anything. A change to scoring or parsing of
a paid arm is therefore checked first against the recorded responses (a free stage), and the paid stage runs only when that passes.
A cassette hit in an offline run is allowed (no process starts); a miss there is refused. How:
[Iterate on an LLM arm without repeating model calls](../how-to/iterate-on-an-llm-arm-without-repeating-model-calls.md).

The contract for a provider of models, in any package: **`ESOI_OFFLINE=1` in the environment means no model process may start.** A
provider that launches a model program (a command-line client, a local server, a subprocess of any kind) checks the variable before it
launches and refuses with an error that says so; it neither falls back to another binary nor reads a missing variable as permission to
go on. ESOI sets it for the length of an offline harness run (restoring the earlier value afterwards) and for the whole of
`esoi.runtime.assemble_by_name.entry`'s offline check, which also blocks sockets and every child program that is not local. The variable is a second guard
beside the harness's own refusal: the first stops the common launch paths, the second lets a provider stop itself.

### Results are recorded on committed code

A recorded result carries the commit it was run on and a hash of the case files. Record a result you will decide from on
committed code, so that the number can be reproduced by anyone. A result recorded on uncommitted code is shown but not trusted.
Whether to re-record after a change depends on the change: see [When a result is stale](#staleness-and-expiration).

### Live, paid arms run only when a decision depends on them

Run a metric that spends money, or touches a live service, when a choice turns on it: a new alternative to try, a selection to
change, or a suspected regression. Do not run it because it is Tuesday. Work up in stages:

1. **Estimate the cost first**, from the number of calls and the price per call, and write it down.
2. **Stage the sample:** a handful of cases (3), then a larger spread (10), then more (30), moving on only when the last stage
   passed. If 3 don't pass, 30 won't: solve what the 3 showed and take 3 again. Choose the cases as a small stratified sample, so every kind of case is represented, rather than the first few
   in the file. The same sample every time, so a smaller run is a prefix of a larger one.
3. **Set a call budget** (`--max-calls`): the run stops before it makes more calls. ESOI counts the calls of an implementation that uses the meter it is handed (`build(meter)`). A plain function counts nothing, so each time it is used counts as one call: one that calls a model three times for an answer needs a third of the budget you have in mind.
4. **Run the full set** only if a decision still depends on it after the staged runs.

### Do not run what cannot inform a decision

Two cases are known in advance to teach nothing, so the tools refuse them (`esoi.optimization.when_metrics_are_run.run_guards`), with the remedy in the same line.

- **A perfect arm already caps it.** If another arm of the same solution passed every case on the same cases and the same
  sample, and the result is current, an arm that may spend money cannot score higher on accuracy. A metric that is pass or fail
  only (ties broken by cost) refuses it unless its recorded cost per case is known and lower. A metric that weighs cost and
  time (`[balance.<component>]`) refuses it only when its recorded cost and seconds per case are both known and neither is lower,
  because a cheaper or faster arm can still win the balanced score; an unknown cost or time is never read as a loss. An arm that
  cannot spend money is never refused, since running it is free. `esoi run --stale` skips such an arm and says so (an arm named
  with `--include` is a person's decision and runs). `--force "GUARD: answer"` runs it anyway.
- **The result is already public.** A number that an independent source published for the same candidate on the same benchmark
  need not be measured again to be known. A component declares its public benchmark, and when the project's evidence has an
  independent row for the arm on it, the run is refused and the public value is printed. A run is worth its cost only where
  something differs from what is known: the implementation or method, or the metric. So the run states what differs
  (`--differs "harness: ..."`, or `prompt`, `settings`, `corpus`, `metric`), or `--force "GUARD: answer"`.

Every override is recorded in the row's `details`, so a later reader sees why a run that looked redundant was made.

### Iterate on the failing cases before the whole set

The skill says: "All runs are recorded and saved even if stopped midrun. When building or improving an implementation, improvements
are made immediately after a single failure case without needing to run the rest of the metric. The failing case or cases are rerun
by themselves and a run on all cases is not done until the failing cases are solved." One plan carries it out
(`esoi.optimization.when_metrics_are_run.tier_plan`), read from the recorded results of each case, and the plain command
(`esoi run COMPONENT --impl NAME`, with no other flag) follows it. It takes the first tier with something left to do, runs one case at a time, says why
each case is next, and stops at the first failure so that it is fixed. The same command again takes that case first.

| Order | Cases | Settled when |
|---|---|---|
| 1. Never passed | failed every time so far, the latest failure first | it passes, and is then unsteady |
| 2. Unsteady | has failed and has passed, those that failed last first | it has passed twice since it last failed |
| 3. Not run yet | no recorded result, in the order of the set | it passes once |
| 4. Passed once, on an earlier version | the code it measures has changed since, those that ever failed first | it passes a second time, and is then not run again for later versions |

- **One pass each passes the tier, and two where a case had failed.** This is the default for every tier, the hundred cases of tier 5 included.
  The goal is to get each case to green efficiently: a second pass is worth its cost where a failure gives a reason to doubt, and running every
  case two or three times seldom is. A metric that needs more says so.
- **What a new version keeps.** Every result stays in the case's history, so a change never sends the work back to the start. After a
  substantial change the cases that passed only once are run once more, last, when nothing is failing. A case that has passed twice since it
  last failed is not paid for again for later versions: a recorded result keeps its pass, says how many it kept, and passes its tier by them. It doesn't say which way is better: a pass that
  is kept is never tried again and a failure is, so the kept ones only ever help. To compare, run it whole with `--fresh`. A way that costs nothing to run is always run whole for a recorded result. When a change bears on such a case, name it (`--only A,B`).
  Another implementation has a history of its own. A version counts as changed only
  when code the implementation measures changed, by the staleness rule below, so an unrelated commit rechecks nothing. An implementation that
  drives code in another repository names it (`[harness.also_runs]` in `esoi.toml`: `"component/implementation" = ["../app/src"]`), or a change there is not seen.
  What in that code is no code is named beside it (`":(exclude,glob)**/*.md"`), so that an edited page neither rechecks a case nor holds up a run.
  A case whose own wording changed starts a new history; the other cases of its file keep theirs.
- **Uncommitted code** has no name a later run could recognise. Its results guide the order, but where a run may spend money the last recheck
  waits for the commit.
- **A recorded result counts the first answer of each case** on this version, passed or failed. Trying a failure again shows progress and never
  changes the number, or a way that varies would look better than it is. So `--record` runs only the cases without an answer, such as those an
  interrupted run left open, and says when nothing is new. An error counts as no answer unless a recorded run ended with it, since it may be an outage;
  so a way that sometimes fails with an error can be tried again there.
- **Named cases** (`--only A,B`) are run as asked, once each, in the same order, stopping at a failure. A pattern (`--only 'CHAT-*'`)
  names a set and is worked like a tier; a stage can name its cases the same way (`sample=only:CHAT-*`). `--failed` runs the cases that failed last.
  A failure that waits for someone's decision is left out by naming the others.

### When to run every case past its failures

A survey shows all the kinds of failure at once. It costs a run of the set, and most of what it finds is out of date after the first fix,
so it is rare. It pays when nothing known is waiting to be fixed, enough cases pass that the rest is about the cases and not about something
broken everywhere, and the answer changes what is done next:

- choosing between designs, where which kinds of failure remain decides the design and not only the next fix;
- fixing is slow or costly per round (a rebuild, a retraining, a person's review), so causes that cases share are worth finding together;
- giving two implementations comparable numbers, or a before and after for a decision someone is about to make.

It does not pay at the beginning, when the first failure usually shows a cause many cases share, nor while known failures wait, nor to see
how much a number moves by chance: the second pass above answers that for the cases where it matters.

`--keep-going "reason"` runs it. Where a run may spend money the reason is required and kept with the run, and the run is refused while a case is
unsolved or fewer than three pass (half the set, when it is smaller than six); `--force "GUARD: answer"` overrides that. A recorded run that may spend stops at
its first failure too, unless a reason is given or the metric itself asks for every case (`stop=never`, or the final tier). A run that cannot spend
is not held to this: a free whole run costs only its time, so a baseline that fails by design is recorded as before.

A comparison between implementations rests on numbers obtained the same way for each. A tier worked to the end was improved on its own
cases, so its number says that the tier is passed, not how the implementation does on cases it has not seen; held-out cases and later tiers say that.

A later stage takes over the first answers an earlier stage got on the same version (the run says so, and `details` records how
many). `--fresh --record` makes another independent run of every case, and says first what that is likely to cost; where it may spend it needs `--force "GUARD: answer"`.

Improving comes before measuring, both for agility and to avoid the waste of reruns: improvements that are known and not blocked are
finished before a metric is run.

A metric that is expensive, or on a large set of cases rather than a representative sample, normally carries other conditions
that say when it is worth running, such as a weekly release frequency or a person's approval. A stage's `when=` holds that
condition in words (`when=once a week, on the release day` or `when=Joshua approved the spend`); a program reports it and never
evaluates it, so a person or an AI judges it. When approval is required is itself something to improve through the specifications:
record what the approver learned and let the condition get narrower.

`esoi check` prints a note (never an error) for a metric whose cascade departs from the skill's expected order (an idea stage first,
then a free stage, a real single case, growing sets): a first stage that
may call a model, a later model-calling stage covering fewer cases than the one before (a free full-set stage followed by a single real case is as expected: cases only need to grow among stages of the same cost kind), or a last stage narrower than an earlier model-calling stage. See
[The first stage needs no model](first-stage-needs-no-model.md).

### Someone approves spend

A paid run is approved by the person or role that bears its cost, before it starts, against the estimate. A run that stays
inside an already-approved budget (the staged sample on a development system, say) may be pre-approved in the policy. Write
down who, so nobody has to guess.

### Staleness and expiration

A recorded result is **stale** when it no longer describes what it measured:

- it has no commit, or was recorded on uncommitted code;
- the case files are not the ones it was run on (their hash differs);
- code the arm measures changed since the commit it was recorded on;
- the model, the price or the service behind it changed.

The first three can be checked by a tool and should be. The last needs a person or a scheduled run.

**What an arm measures is a choice between alternatives, measured like any other.** The staleness rule is the solution
`know-what-a-result-measures`, with three arms scored by `esoi run staleness_precision` over a fixture of commits: any file of
the repository's code paths or the evaluation folder (`repo_wide`, the baseline: safe, and every commit makes every component's
rows stale), the files the ownership map gives the arm's solution and implementation (`component_paths`), and the files the arm's
own code: its implementation module and the helper code it imports that belongs to no implementation and that no other
implementation imports, found by reading the source without running it (`import_closure`). A rule must never keep a row whose measured
code changed (a false-fresh is a hard fail that disqualifies the arm); among the rest, the one that calls a result stale for
nothing least often is selected. The measurement selected `import_closure`, and disqualified `component_paths`, because a shared
utility the arm imports may be owned by another component, which the ownership map does not say. Every arm falls back, per
component, to a safer rule: a non-Python arm or a computed import falls back to `component_paths` plus the files the scan did find, and a component with no
ownership entry keeps `repo_wide`. A file in the code paths that no component owns counts for
every arm under `repo_wide` and `component_paths`, and for no arm under `import_closure` unless the arm imports it (it is nobody's own code). [Choose when a result is stale](../how-to/choose-when-a-result-is-stale.md) says how to set the rule and read why a row
is stale.

**A result goes stale only when the arm's own code changes.** A change to only the docstrings or comments of a Python file is not one. Not a test file or shared test fixture (`tests/`, `test_*.py`,
`conftest.py`, `evaluation/components/test_components.py`), not the scorer, its datasets or anything else in the evaluation folder
that is not the arm's file, not the names a package's `__init__` only hands on (what the arm itself uses of it, a function or a value defined there, does count), and not code that belongs to any other implementation (another arm of the
component, or another solution's implementation), even when the arm imports it, and not a helper two or more arms import (code
shared with other implementations is nobody's own code; only a helper exclusive to the arm counts). The same holds for a file that is not
Python: one that belongs to a component serving other solutions too (a selection table every arm reads) stales nobody. A dependency on another solution's code is
answered by that solution's own recorded selection, never by staling this result. `repo_wide` and `component_paths` stay as the
safer, coarser rules.

**A changed scorer is a question of comparing, not of staleness.** Running an implementation again can cost much, and its answers didn't change. So the scorer makes nothing stale, but results of two scorers are never
compared, and kept answers are scored again without running anything ([how](../how-to/choose-when-a-result-is-stale.md#when-the-scorer-changed)).

**What can't be compared is not unchanged.** Where git doesn't know a result's commit and the result stores no fingerprint of its code, every command says so and treats it like a stale one.

**A stale row is information, not an order to re-run.** `esoi run --stale` reports each stale row with the changed file and the
component that owns it, and re-runs what is worth running: whatever is free and over in seconds (a minute in all), a selected arm that was never measured, a selected arm whose
metric (or the project) declares an expiration that has passed, a selected arm a pending decision or release depends on
(`--for-decision`), or an arm a person names (`--include`). The rest is listed as not re-run, with the time and money it would take.
`--all` re-runs every stale arm. `esoi check` counts a stale row as a to do only where the situation makes it matter (its metric's
expiration has passed, or `esoi check --for-decision` says a decision or release depends on the results); every other stale row is one
information line with a count, outside the to-do count, and none fails the check or blocks a commit.

**Expiration is a separate thing.** A result that is still current can be asked for again after a time: a metric's optional
`expiration` field (`never`, a number of days, or a sentence that you judge yourself), a project default in `[expiration]`, or a stage's `max-age-days`, the most
specific winning. Expiration is never unless a metric or the project declares one. See
[Choosing by metric](choosing-by-metric.md#expiration), which also says why expiring costly stages is not recommended for
high-stakes production systems.

### Re-measure when the world moves

Models and prices change under results that were once true. Re-measure on a schedule that matches how fast they move, and
immediately when a change is announced. A re-measurement is a decision-triggered run: the question is "is the selected
alternative still the best one?"

### Offline cases are a proxy, not the whole measure

Cheap offline cases make frequent measurement possible, but what matters is the problem solved in the real system, in the
wild: a test of the real thing outranks a unit test, and an outcome measure outranks task completion. So a solution whose
intent is about live behaviour keeps a measure of the real outcome as its authoritative metric where one is practical. The
policy decides how often that live measure is run and what it may spend, not whether it counts.

## The alternatives

The same question has several answers, and a repository can keep two alive to compare them.

| Alternative | Runs the metric | Good when | Costs |
|---|---|---|---|
| On every change | whenever what a metric measures changes (by hand, never from a commit hook or a CI step) | the metric is offline, fast and what changed is what it measures | runs that teach nothing when the code is about to change again |
| On a schedule | at a fixed interval | the world moves on its own clock (models, prices) | runs that change nothing |
| On a decision | when a choice depends on the result | the metric is paid or slow | a decision made late if nobody asks |
| On drift | when a signal says something moved | a cheap probe can detect the change | a probe to build and maintain |

A typical policy combines them: offline metrics when what they measure changed and a decision may depend on them, paid metrics on a decision, and a scheduled re-measurement of
the selected alternatives.

## Stages are one number, not several criteria

The stages of a cascade are the same single number (a balanced score across accuracy, cost, time and size, weights fixed before any
alternative is scored) estimated at rising cost and fidelity. Kinds of cases are case sources mixed in proportion to real inputs, not
stages with their own pass tests, and a "must not regress" guard from one stage to the next is a second criterion in disguise. See
[a cascade runs one criterion](a-cascade-runs-one-criterion.md); rules S41 to S44 advise where a repository departs from it.

## The metric of the policy

How would you know the policy works? Three records of it are worth keeping: the share of decisions that were backed by a
current result, the spend per decision, and the number of stale results found late (at a release, say, rather than at the
change). The first two are counted by hand or from the results log; the third is what a strict check reports.

## Tools

The Python implementation reports a stale result and the file behind it (`esoi check` as one information line with a count, each row listed by `esoi check --findings` or `--strict`, `esoi run --stale --plan`,
`esoi stale --explain <component>`), re-runs and re-records what is worth running (`esoi run --stale`), runs a staged sample with a budget (`esoi run <component> --impl <name> --sample 3 --max-calls N`), and
records the time the check itself takes. See [apply-with-tools.md](../how-to/apply-with-tools.md).

## Forcing a run past a guard

Each guard that `--force` passes is a solution with its own application question, and the refusal asks it. Answer with `--force "GUARD: your answer"`, once for each guard; a bare reason is refused. The answer is recorded with the result. When answering shows there is something else to do, do that instead. The guards are `skip-a-tier`, `run-past-the-ceiling`, `run-despite-a-public-result`, `run-past-unsolved-failures` and `repeat-settled-cases`.
