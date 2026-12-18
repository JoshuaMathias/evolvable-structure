# Scope the role of a solution

A solution is a **role**: what a part of the system is responsible for, what it hands to others, and what it is explicitly not
responsible for. Defining solutions is specialization of responsibility. When roles are not scoped, the hierarchy fills with
overlapping parts (an "Acting" that holds file edits and coding agents; a "Hands" that only re-justifies tool calling a sibling already
covers). This page is the checklist.

## The fields that carry the role

| Field | Says | Notes |
|---|---|---|
| `purpose` | what the solution is responsible for, which also sets its scope relative to the other solutions of its intent | one sentence, a verb, who it serves |
| `approach` | how it does that, true of every implementation | |
| `out_of_scope` | what it is explicitly **not** responsible for | the exclusions that are not obvious; the template says not to name other solutions here |
| implementations' `uses_solution_ids` | what it uses | a solution's dependencies are those of its implementations, so no separate column records them |

## Scope a role, in order

1. **Say the role in a sentence** (`purpose`) and what it excludes (`out_of_scope`).
2. **Compare with each sibling.** Do the two purposes overlap? If so, merge them or split the job so each owns one role. Ask of each
   solution: is it justified only by a capability a sibling or the world already provides? Then it is not a solution.
3. **Read the implementation list.** A solution holds alternatives that do the SAME job at the same level of specificity
   ([why](../explanation/a-solution-holds-alternatives-of-one-job.md)). Arms with different purposes mean the solution is mis-defined:
   split by purpose.

## What esoi checks

- **S49** a review prompt for a solution with three or more implementations whose descriptions share little: read the list for one
  purpose and one specificity. It is advisory, in `esoi check --findings`, never a failure, and a prompt, not a verdict: alternatives
  that look different may still do one job. Waive as the solution id.

The word-overlap test is a heuristic. It finds candidates to read, not roles that are wrong.
