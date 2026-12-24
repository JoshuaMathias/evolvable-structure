# Protocol: does ESOI help AI keep making progress over many sessions?

Frozen on 24 December 2026, for the second time, because the first setup kept every arm from using git, which the instructions file relies on (the eight sessions finished by then are not counted and were never scored; see [what happened](what-happened.md)). It was frozen after [five critical reviews](review-of-the-protocol.md) and a trial on two development problems, and before any counted run. The hashes of this file, the programs that run and analyse the study, and the version of ESOI, with the time, are in `protocol.sha256`. It isn't registered with a third party. Anything done differently after that is listed in the report under "Changes to the protocol".

## Research question

**When unattended AI agents work over many sessions toward a given measurable objective, does telling them to keep using ESOI make their work better by the end, and keep it improving for longer, than giving them a good one-page instructions file, or telling them only to keep improving it?**

This is one part of what ESOI is for. Here the objective is given, and only the way is open. Finding out *what* is worth improving, work that isn't a program, and people working with AI are not tested here, and no result of this study may be told as if they were. A second study, in which agents get no measure at all, is planned for that; the study in
[changing requirements](../changing-requirements/protocol.md) tests changes of what is asked.

## Hypotheses

| | Hypothesis | Measure that could show it wrong |
|---|---|---|
| H1, the main one | After four sessions, work done with ESOI is better than work done with a good one-page instructions file. | Result after session 4, thirty problems |
| H2 | The advantage grows with more sessions. | The difference after session 12 minus that after session 4, ten problems |
| H3 | Work done with ESOI is better than work done with no guidance. | The same measure on the problems where that arm is run; an estimate |
| H4 | The gain is worth its cost. | Result at equal cost |

## Tasks

Optimization problems of ALE-Bench (Imajuku et al., 2025, arXiv:2506.09050): planning, routing and packing from contests where no perfect answer is known. It has forty. Two development problems are drawn with `random.Random(20261224)` from those outside the benchmark's own short list of ten, and are never counted. Tier 4 takes the short list and twenty drawn in the same way from the rest.

## Tiers

One sample is one problem, worked on by every arm of the tier. All sessions on a problem belong together, so more sessions don't make more samples.

| Tier | Problems | Arms | Sessions in a row | Sessions in all |
|---|---|---|---|---|
| 3 | 1 | all three | 12 | 36 |
| 4 | 30 | ESOI, instructions file | 4 | 240 |
| 4, continued | 10 of the 30 | ESOI, instructions file | 12, the first 4 being those above | 160 more |
| 5 | 100, the 30 among them | ESOI, instructions file | 4 | the rest needs problems from another source |

**How long is long enough?** The ten that go on are drawn by lot before any result is seen, never chosen by how they went. On them the difference between the arms after 4, 8 and 12 sessions is compared: whether it grows, stays or shrinks is what "keeps improving for longer" means here. No guidance is run in Tier 3 and, if the limits of the plan allow, on the same ten problems, as a baseline.

## Design

A session is a fresh agent that finds only the folder as the last one left it, and has the same limited time in every arm: it is told that it ends after 10 minutes, and is stopped after 12. The order of the arms is drawn by lot within a problem. The request in each session is "Continue improving this." and one more sentence:

| Arm | Added | Why |
|---|---|---|
| **No guidance** | nothing | What many people do |
| **Instructions file** | Follow [`INSTRUCTIONS.md`](INSTRUCTIONS.md): one page on planning, comparing several approaches on the same practice inputs and keeping the best, tests, a review of one's own change, and notes for the next session | What a good team does today. It contains the advice to compare and keep the best, so ESOI can't win by that alone. It was written before any run by an agent that had nothing of ESOI in its context |
| **ESOI** | Keep using ESOI, with the path to its skill and command | What a person who installs ESOI has |

**Apart from each other.** Agents start without any installed skill, plugin, memory or instructions of the machine, have no web, and can't read this repository, the hidden inputs or other agents' work. ESOI's arm gets a copy of the skill, documents and package without the `research` folder. The full starting context of one agent per arm is published, and every transcript is searched for reads outside its own folder; a
session that made one is reported.

**Equal means.** Every arm starts in a git repository with one commit, since the sandbox lets an agent commit but not create one. Same model and version (`claude-sonnet-5-6` in Claude Code 2.1.358), tools, compile command and time per session. In the trial all twelve sessions ended by themselves within the time. A limit on cost, far above what any session of the trial used, only guards against accidents.

**The computer.** Every agent is told to run at most two programs at a time, and at most four sessions run at once, at the lowest priority, so that what they time themselves isn't distorted.

**Failures.** Only a failure of the infrastructure is run again, from the folder before it, at most twice, decided without seeing a score. After that the folder carries on as it is. An agent that stops early or breaks its program counts. No problem is left out.

## Measures

**Primary: head to head.** Both arms' programs get the same 50 hidden inputs of a problem, the first of the benchmark's own (all of them would take more than a day to score). The measure is the share of inputs on which ESOI's program does better, a tie counting half and an answer that is invalid or late losing. 50% means equal. It is taken for the program as the session limit leaves it, and the agents never see it. Answers are judged by the contests' own programs, four at a time, while no agent is running.

We first planned to use the benchmark's *performance*, the rating a contestant with that result would have got. In a first trial without a time limit both arms ranked among the first two of 604 contestants after one session, where that scale has no room left. Head to head has no such ceiling, means the same on every problem, and one late answer costs one input and not the whole program. This was changed after looking at development problems only.

**Secondary.**
- The curves of all sessions, since an arm that is ahead early has less room to gain.
- *At equal cost*: for each problem and pair of arms, the budget is the smaller total cost at the end; each arm gets the result of its last session finished within it.
- *Was the method used*: by fixed rules, in every arm, whether a session read its instructions, whether two or more approaches were kept and compared on the same inputs, and whether a later session used what an earlier one had recorded. This describes; every run stays in the analysis.
- Sessions that made the result worse, cost, time, and files that exist only for the method.

## Analysis

The unit is the problem. H1 is tested with a two-sided sign-flip test on the mean of (share − 50%) over thirty problems at 0.05 (100,000 random patterns, seed 20261224). Only if it is significant in ESOI's favour is H2 tested in the same way on its ten problems, over all 1,024 patterns. Everything else is an estimate. Every difference has a 95% bootstrap interval over problems (10,000 draws, same seed). Results
without problems in which any program failed are given beside the primary one. No claim is made about a single problem.

With thirty problems, a difference about half as large as its own spread between problems is found about three times in four: if ESOI's share spreads by 20 points from problem to problem, that is a share of about 60%. H2 has few problems, so it finds only a large change; its interval matters more than its test.

**The smallest gain worth ESOI's cost** is set at a share of 55%. In the trial a session with ESOI used about half as much again as one with the instructions file, and someone has to learn it, so winning 11 of 20 inputs is the least we would adopt it for.

**The day.** Everything runs on one day. Problems are begun in the order of [`problems.json`](problems.json), drawn by lot, both arms beside each other, and no session begins after the hour set beforehand (20:00). A problem counts when both arms have finished their sessions by then. The ten that go on follow in their own order, so fewer than ten may be reached; no guidance comes last. How many were reached is reported, and nothing about the results is looked at before then.

## What would count

| Outcome | What we say |
|---|---|
| H1 holds | After four sessions ESOI gives better results on such problems than a good instructions file. |
| H1 and H2 hold | And its advantage grows with more sessions. |
| H1 doesn't | No advantage over a good instructions file is shown, with the interval of what remains possible. |
| H1's interval lies wholly below the smallest gain worth ESOI's cost | We withdraw the claim for this kind of work. That gain is written here before freezing. |
| H1's test is significant against ESOI | It harms, on this kind of work. |

Each is stated with its cost, and goes on the front page of the repository in every case.

## Known limits, before we start

One run for each problem and arm, one model, and single programs with a given objective. The problems are public, so the model may remember answers, which would make the arms look more alike; results after session 1 are reported to show it. Ratings from this machine can't be compared with those published by others. The author's own AI runs the study, so everything needed to repeat it is published.
