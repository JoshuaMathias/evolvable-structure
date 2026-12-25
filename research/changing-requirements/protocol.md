# Protocol: does ESOI help an AI keep software working while its requirements change?

Written on 24 December 2026, before any run of the main study. **This plan is a draft and isn't frozen yet**: before the first run that counts, its hash and the time are written to a file `protocol.sha256` beside it. It isn't registered with a third party. Anything done differently later is listed in the report under "Changes to the protocol".

## Question

When an AI coding agent builds a program and must then extend its own work as the requirements change, does applying ESOI make more of the program work than (a) no guidance and (b) a prompt that asks for clean code?

## Why this question

ESOI's central promise is that parts can change without effort or risk for what depends on them. SlopCodeBench (Orlanski et al., 2026, arXiv:2603.24755) reports that agents extending their own code pass few checkpoints completely, that their code decays, and that asking for quality improves the first version and doesn't slow the decay. Its authors
name structural discipline across checkpoints as untested. That is what ESOI claims to give.

## Design

Every problem is done by every arm, so arms are compared within problems.

| Arm | What the agent is given | Why |
|---|---|---|
| **No guidance** | The benchmark's `just-solve` prompt | The usual way |
| **Clean-code prompt** | The benchmark's `anti_slop` prompt | The strongest simple alternative its authors tried, and an active control: extra instructions of another kind |
| **ESOI** | The `just-solve` prompt, the ESOI skill and documents to read, and the `esoi` package | What a person who installs ESOI has |

Each checkpoint is done by a fresh agent, which sees the folder as it was left and the new specification. It never sees the tests, and isn't told that other arms exist. The model, the tools and the harness (sub-agents of Claude Code) are the same for all arms.

## Material

Problems, specifications and hidden tests are those of SlopCodeBench (`scb-problems` at commit `9cd9ca3`, runner at `de70a47`), unchanged. They aren't copied here, as its authors ask that they stay out of training data.

- **Eligible**: problems whose reference solution passes at least 95% of the tests of every checkpoint on the machine used. Tests that the reference solution fails there are left out for every arm.
- **Development**: two eligible problems, drawn first. ESOI's guidance may be changed after looking at them. They are never counted.
- **Main**: twelve others, four for each difficulty the benchmark gives (easy, medium, hard), drawn with Python's `random.Random(20261224)` from the sorted names. When a difficulty has fewer than four, the rest come from medium. ESOI is frozen before they start.

## Measures

**Primary.** For each problem and arm, the share of hidden tests passed, averaged over the checkpoints after the first. Tests of earlier checkpoints are asked again at every later one, so what a change breaks counts.

**Secondary**, all from the benchmark's own evaluator:

1. Checkpoints at which every test passes (*strict*).
2. The share of tests of earlier features that still pass (*regression*).
3. Erosion (the share of complexity mass in functions with cyclomatic complexity above 10) and verbosity (flagged and cloned lines over all lines), at the end and as change from the first checkpoint.
4. Tokens used by the agents.

A checkpoint whose program can't be run counts as no test passed. An agent that ends without an answer because of the infrastructure is started again once from the same state; after that what is there is scored.

## Analysis

- Two primary comparisons: ESOI against no guidance, and ESOI against the clean-code prompt. The unit is the problem (n = 12).
- Two-sided sign-flip permutation test on the paired differences, all 4,096 sign patterns, with Holm's correction for the two comparisons, at 0.05.
- The mean difference with a 95% bootstrap interval over problems (10,000 draws, seed 20261224).
- Secondary measures get the same estimates and intervals and are called exploratory, with no claim of significance.
- With twelve problems, a difference between arms that varies by 10 points from problem to problem can be found with 80% power when it is about 10 points or more, after the correction. Smaller effects would be missed, and a result that isn't significant is no evidence of equality.

## What would count

- **ESOI helps**: both corrected tests are below 0.05 in its favour.
- **ESOI helps against no guidance only**: that one is. Then a simple prompt may do as well, and we say so.
- **Not shown**: neither is. The interval says how large an effect remains possible.
- **ESOI harms**: a corrected test is below 0.05 against it.

The result goes on the front page of the repository in every one of these cases.

## Known limits, before we start

One run for each problem and arm. One model family. Programs written from nothing in Python by an agent alone, over 3 to 8 checkpoints, and not large systems changed by many people over years. The author's own AI runs the study, so everything needed to repeat it is given.
