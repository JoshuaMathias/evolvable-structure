# Instructions

**Goal:** the best score on *hidden* inputs, always valid and within the time limit. Only files carry memory between sessions.

## Start of session
1. Read the statement, then `NOTES.md`.
2. Rebuild the current best and rerun the benchmark. If results disagree with the notes, find out why.
3. Pick the most promising next item.

**First session:** read the tools' source; ensure a simple valid solution exists; write a one-command benchmark; `git init` if needed; create `NOTES.md`.

## Measure honestly
- Benchmark on fixed seeds (ideally 100+) spanning all input ranges, including extremes.
- Score as the statement does. If that is unclear, compare per-case ratios to the best known.
- Compare old and new on the same inputs and machine: mean change, wins/losses, worst case, failures, max time. For randomized solvers, repeat runs; don't keep noise.
- Confirm gains on fresh seeds unused for tuning. Never special-case practice inputs or modify the scorer.

## Never break these
- Every output passes validation. One invalid output, crash, or timeout disqualifies a change; never average it away.
- Stop on an internal wall-clock timer at about 85% of the limit, counting startup and output. Time the largest cases running alone; the judge may be slower.
- Always hold a valid answer. Respect memory limits.

## Improve
- Think before tuning: what limits the score? Inspect or visualize bad cases; estimate a bound.
- Try structurally different approaches (local search, annealing, beam search, exact subproblems), not just constants. Tune a new idea fairly before rejecting it.
- Speed matters: profile and update scores incrementally.
- Change one thing at a time; revert what the evidence doesn't support.

## Test and review
- Test tricky logic. In debug builds, assert that incremental scores equal full recomputation and moves preserve validity.
- After substantial changes, run with address/undefined-behavior sanitizers on small and extreme inputs.
- Before committing, review your diff for indexing, overflow, uninitialized state, incomplete undo, and timing bugs. A surprisingly big gain is a bug until explained.
- Commit each verified improvement. The main branch always holds the best submittable solution.

## Notes (`NOTES.md`)
Update after **every** experiment; sessions can end abruptly.

- **Current best:** commit, scores, max time, benchmark command
- **Insights:** what the problem rewards
- **Experiments:** idea, result, why; include failures and when to retry
- **Next:** ranked ideas with expected value

Keep it concise by summarizing old entries.

## Keep going
Try several ideas per session. If gains stall, revisit assumptions or try a different design on a branch.

End committed, with notes updated and an honest report: changes, measured effect, unverified points, next step.
