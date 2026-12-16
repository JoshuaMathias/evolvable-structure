# Breadth of cases, depth through the hierarchy

Progress toward an intent comes fastest, and at the lowest cost, from two moves kept in balance:

- **Breadth: coverage of diverse representative cases.** Each case set covers the kinds of input its scope really receives, and each
  case is marked with what should have happened and, when it fails, the part that failed. It shows where the failures are and how many
  of each, and it catches a gain in one place that costs another.
- **Depth: separate solutions, each improved in its niche.** A group of failures whose definition of best differs from its siblings'
  is the job of its own solution (principle 2), with its own metric, its own cases and its own competing implementations. Inside that
  niche, work goes deep: the cheapest arm that wins there, measured on cases that are cheap to run again.

## A useful paradox

The two are not separate sets, and not separate kinds of solution.

- **Every level of the solution hierarchy seeks breadth within its own scope.** The top solution's cases are diverse and
  representative of everything the intent receives. A child's cases are diverse and representative of everything the child receives.
- **Depth comes from the hierarchy itself.** Each step down narrows the scope. Breadth within a narrower scope is depth from the view
  of the level above.

So no solution has to choose between breadth and depth. Each one covers its own scope broadly, and the hierarchy turns that into
depth. ESOI already holds both: tier 4 asks for diverse representative cases at every solution, and principle 2 gives each use case
with a different definition of best its own solution. This page says how they work together.

## Why the balance is fast and cheap

- **Breadth points effort at the largest failing part,** not at the most visible one. Tuning a part that causes a fifth of the
  failures can at best fix a fifth.
- **Depth lets a niche use what suits it.** A lookup, an arm that learns from labelled cases, or a small model can win in one niche,
  where a single general arm tuned for everything moves within run-to-run noise.
- **A narrower scope has fewer cases, so iterations are many.** Each one costs a fraction of a run at the level above.
- **The level above keeps depth honest.** A child at its target while its parent's number stays flat means the child was not where
  the failures were, or its cases do not represent its scope.

## The loop, at any level

1. **Cover the scope from real use.** Make the cases diverse and representative of everything this solution receives, and mark each
   with its expected outcome and its failing part. Before reading small differences, know two limits: how often independent markers
   agree (the label ceiling), and how far results move between identical runs (noise).
2. **Rank the failing parts by share,** and take the largest.
3. **Find the child that owns it.**
   - If a child solution owns that part, its cases are where the work goes ([extend before adding a
     solution](extend-before-adding-a-solution.md)).
   - If none does, and the part passes the three-part test there, create the child.
   - Either way, the child's own cases must cover its whole scope, not only the failures that led here.
4. **Go deep in the child by repeating this loop there.**
   - Learn from the labelled cases before rewording prompts.
   - Let competing arms run on the child's metric, with the free stage first ([the first stage needs no model](first-stage-needs-no-model.md)).
5. **Measure the level above again.** A gain counts when it is larger than the noise, and a gain in a child that loses its parent's
   breadth is not a gain.
6. **Run independent children in parallel,** each on its own cases and all measured by the same parent.

## Signs the balance is off

| Sign | What it means | Move |
|---|---|---|
| Rounds of change on one general arm move the number within noise | Breadth without depth | Split the largest failing part into its own child solution with competing arms |
| A child reaches its target and its parent's number does not move | Depth without breadth | Check that the child's cases come from real use and that the part was a large share |
| A level's cases cover only the part that is easy to score | Coverage is not representative | Add cases for every failing part the level's outcome names, the whole result rather than one step |
| A child's cases and its parent's disagree on the same input | The child's definition of best has drifted | Reconcile the child's metric with the parent's ideals |

## Where each part lives

- **A level's cases** are a case source of that solution's metric: its tier 4 stage, and its final stage once it is real use.
- **A niche** is a child solution, a sub-intent's solution, with its own metric, arms and milestones.
- **A child's arm is held to its parent** through `requires=<parent component>@<key>` on the child's stage, so a child's switch needs the parent's whole result run with that arm. Use `peer` to hold a child arm to its parent (`requires=<parent component>@<key>:peer`), so a child is never blocked for a target no arm has reached yet, only for doing measurably worse for the whole.
- **The milestones order the work.** A parent's milestone names its broad number, and a child's names the number for its own scope.

See [a solution holds alternatives of one job](a-solution-holds-alternatives-of-one-job.md), [a cascade runs one
criterion](a-cascade-runs-one-criterion.md), [intents and sub-intents](intents-and-sub-intents.md) and [the order of
building](the-order-of-building.md).
