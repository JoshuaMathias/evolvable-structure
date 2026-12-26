# When AI agents keep improving a program, does ESOI help?

ESOI is a method, with a command, by Joshua Mathias. It has people and AI write down what a piece of work is for, what has to be solved, and which way of solving it is best, so that later work can build on it. We expected AI agents to make better progress with it.

**They didn't. For work like this we take the claim back**, for ESOI as it was on the morning of 24 December 2026. On thirty programming contest problems, one side of AI agents was told to keep using ESOI and the other to follow a good one-page instructions file. Then both programs got the same 50 fresh test cases for each problem. On average **ESOI's program was better on 38 of 100**. It came out ahead on 13 problems and behind on 17. The agents mostly read ESOI and hardly applied it, so this tests handing it to an agent, not carrying it out.

![Each problem's share of test cases won by ESOI, and the mean](problems.svg)

| What decides | As planned | With a timing fault corrected afterwards |
|---|---|---|
| Share of test cases on which ESOI's program did better (a tie counts half) | **38%** | 39% |
| Interval (95%, bootstrap over problems) | 28% to 49% | 28% to 51% |
| Sign-flip test: how often a gap this large would turn up if the sides were equal | 5 in 100 (p = 0.046) | 8 in 100 (p = 0.084) |
| Smallest share worth ESOI's cost, set beforehand | 55% | 55% |

- **Is it worth its cost? No.** The whole interval lies below 55%, in both columns. By our rule the claim is withdrawn.
- **Does it do harm? Unsettled.** By the test as planned it does: our rule for p below 0.05 reads "it harms, on this kind of work". Then we found a [fault in the timing](#a-fault-in-the-timing), which had hit ESOI's side more. Corrected, the test no longer says so. That correction was made after the result was known and helps the side of the author, so the planned column stands first.

The plan was [frozen before the first counted session](protocol.md), for the second time: a first start had handicapped the other side and was thrown away unscored. [What went differently](what-happened.md) is told, and the numbers are in [results.json](results.json).

## What was compared

ALE-Bench holds contest problems for which nobody knows the perfect answer, such as planning the routes of a delivery service or packing boxes. The program that finds the better plan wins. Each side began with an empty program. A fresh agent (Claude Sonnet 5.6) worked on it for ten minutes, and the next one found only the folder the last had left, four in a row. Both sides got the same description of the task, then "Continue improving this" and one sentence that differed:

- **ESOI:** keep using ESOI, with the place of its skill, documents and command.
- **Instructions file:** follow [this page](INSTRUCTIONS.md) on planning, comparing approaches, testing and leaving notes. It was written by an agent that knew nothing of ESOI, but it was written for this kind of contest. ESOI is general and its skill is about fifteen times as long. So this compares what one would really hand to an agent, and not one idea with another.

## Was ESOI really used?

**Mostly it was read, and not applied.** Of 120 sessions with ESOI:

| | |
|---|---|
| Folders, of 30, in which anybody wrote a solution in ESOI's form | 2 |
| Solutions for which a way was selected | 1 |
| Sessions that opened `SKILL.md` | 120 |
| Sessions that used the `esoi` command for anything but its help text | 7, on two problems |
| Sessions that only printed its help | 45 |
| Sessions that opened the index leading to its further guidance | 1 |

`SKILL.md` is too long to be shown in one piece. So this study tests what ESOI does *when it is handed to an agent as it was*. It says little about what its ideas would do if they were carried out. That is no excuse for the result: whoever installs it gets what was tested.

## What decided the problems

*Explored after the result was known, by one AI reader from the programs, notes and logs, so these are leads.* It read ten problems that ESOI nearly always lost and six it nearly always won.

| | Found in |
|---|---|
| The first design decided it, for better or worse | 9 of 16 |
| A useful direction was dropped after a weak test | 4 of ESOI's 10 losses, and at least once on the other side |
| The other side's program worked faster, and so looked at more candidate answers in its time | 4 of ESOI's 10 losses |

An example of the second: a note said that more tuning was "unlikely to pay" after trying values up to 1.0. The other side's best values were 1.8 and 7.

The time spent on the method doesn't explain it. ESOI's sessions tested as many versions of the program (3.9 against 3.6 in a session). We looked at eight counts over the thirty problems, such as calls, time, tests, versions, practice inputs, and time spent on notes and on the method. None went along with who won (rank correlations between -0.14 and 0.08). The instructions file does say things that ESOI doesn't, such as "Speed matters" and "Tune a new idea fairly before rejecting it". Whether those sentences made the difference is not known.

With one run for each side and problem, part of the wide spread, from 0% to 100%, is the luck of the first idea.

## The other questions

![ESOI's share after each session](sessions.svg)

| Share of test cases won by ESOI (95% interval) | As planned | Corrected |
|---|---|---|
| After session 1 | 32% (22 to 43) | 33% (22 to 44) |
| After session 2 | 33% (23 to 44) | 34% (23 to 45) |
| After session 3 | 37% (27 to 48) | 38% (27 to 49) |
| After session 4, which decides | 38% (28 to 49) | 39% (28 to 51) |
| **At equal cost** (H4) | **31%** (21 to 41) | **32%** (22 to 43) |
| Without problems in which a program failed | 30% (18 to 42), 17 problems | 38% (27 to 50), 29 problems |

- **ESOI was behind from the first session on**, and the gap got a little smaller. With four sessions we can't say whether it would close. Most of the distance was there after the first session, before there was anything to build on.
- **ESOI cost more.** Four sessions cost $1.25 a problem at list price, against $1.04 (20% more; a little less than that, because four sessions of the other side that were cut off have no cost on record). When each side may spend only what the cheaper one did, ESOI does worse still.
- **Time** was about the same: 7.6 minutes a session with ESOI, 8.2 without.
- **Sessions that made the program worse** (corrected): 21 of 90 with ESOI, 15 of 90 without. Both sides improved a lot: the last program beat the first of the same side on 79% and 80% of the test cases.
- The last row of the planned column leaves out 13 problems only because of the fault in the timing, so it says little.

**What was left in the folders** (explored, [planned after the freeze](structure-over-sessions.md)). In a typical folder both sides left about the same amount of text beside the program (medians 52 and 57 passages). Of what stood there after the first session, 80% was still there unchanged at the end with ESOI and 64% without it. Later sessions opened nearly all of it on both sides. More of it stayed, and the programs weren't better for it.

## A fault in the timing

macOS holds up a program the first time it is started after being built, in four programs we tried by 0.24 to 0.27 seconds. We scored four inputs at once, so the first four of every program were hit. A program that uses nearly all of its time was then counted as late on just those (on one problem three of them). This happened to 13 of ESOI's thirty programs and 2 of the other side's. ESOI's programs used more of the time they had. (The instructions file tells agents to stop at 85% of it. A judge with slow starts would have punished ESOI's programs too, so the caution was good advice.)

[The correction](first_launch.py) starts every program once without counting it and then scores the same four inputs again, for every program of both sides, late or not. Everything else stays as it was. Two simpler repairs give the same: replacing only the late answers (39%, p = 0.087), and leaving the first four inputs out for everybody (39%, p = 0.092). The correction was run twice, since the first run kept a wrong count of failures beside right scores. Both runs give 39% (p = 0.084).

## Other faults

- **A leak on one problem.** All sessions shared one folder for temporary files. On ahc027 ESOI's second session took a file there to be its own. It was the other side's program, and ESOI's side went on from it. The plan had promised that this couldn't happen. ESOI won that problem (75%). Without it the result is 37% (26 to 48, p = 0.032) as planned and 38% (27 to 50, p = 0.060) corrected; leaving it out was not planned. No other pair shares a program. But many sessions used the same names for temporary files, so some may have disturbed each other's tests. We can't rule that out.
- **Trial problems.** The hints were there: on two practice problems ESOI ended with 57% and 36%, although the other side couldn't use git then. We took that for noise and ran the full study instead of practising more first.
- **Not done:** the longer runs up to twelve sessions, and agents with no guidance at all. So we can't say whether the difference grows (H2), nor whether ESOI is better than nothing (H3).

## Changes to the plan

| Planned | What was done |
|---|---|
| Ten problems go on to twelve sessions (H2) | Not done, for lack of time |
| Agents without guidance (H3) | Not done, for lack of time. The program that runs the sessions had been changed for them after the freeze |
| Whether approaches were compared and earlier notes used, by fixed rules in every session | Only by counts and by reading sixteen problems, after the result was known |
| Agents can't read each other's work | Broken on one problem, see above |
| Scoring | Corrected afterwards for the timing fault; both are given |

## What this can't say

- One model, one run for each side and problem, single programs with a given measure. Choosing *what* is worth doing, work with people, and work that isn't a program are not tested here.
- The problems are public, so the model may remember answers. That would make the sides look more alike.
- The author's own AI ran the study and wrote this report.
- ESOI has changed since. Version 0.20.0, released the same evening, has not been tested.

## What follows

Most of ESOI's further guidance was never opened. Whether that caused the result is unknown. What the agents seemed to lack is being written down as one page, and tried on ten problems that are not among these thirty. If it does better there, it needs a new study.

**Until then nothing here favours ESOI over a page like the one we used, for a program with a clear measure.** Whether that page is better than no guidance wasn't tested either.

## Do it again

The programs, transcripts and folders of the 240 sessions aren't in this repository, because they are large. With ALE-Bench unpacked and its tools built:

1. `python run_arms.py RUN PROBLEMS ESOI MODEL COST_LIMIT UNTIL WORKERS problems.json` runs the sessions. They use a plan for Claude Code, and refuse to run with an API key.
2. `python analyse.py score RUN PROBLEMS`, then `python analyse.py result RUN` gives the planned column.
3. `python first_launch.py RUN PROBLEMS` writes `scored-again`. The same `analyse.py result` on a folder in which that one stands as `scored` gives the corrected column.
4. `python chart.py RESULT.json FOLDER` draws both pictures. They show the planned column.

## Reviews of this report

Two AI reviewers read a draft before it was finished. A statistician asked for a major revision: the planned result first, the results the plan had promised, the cost, a table of changes to the plan, and the correction of three counts. An engineer and a reader who doesn't program asked what ESOI is, what was claimed, and for advice that goes no further than the evidence. All of it was taken up. Nobody outside has reviewed it.
