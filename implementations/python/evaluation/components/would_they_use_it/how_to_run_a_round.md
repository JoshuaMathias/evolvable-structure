# How to run a round

People of very different kinds each try ESOI for a real task of their own. **The number that decides is the share with whom it doesn't fail.** Of everything they notice the owner asks: *had I thought of this, would I have changed it?*

## The rule

ESOI fails with a person when, doing their task the ordinary way, they **met** at least one flaw that **clearly** justifies "careless or AI slop", "novice" or "I can't rely on this".

- Two judges who don't know the project weigh each finding. The stricter one stands.
- A third judge has the log and says whether it was met. Unclear counts as met. What was found by trying to break it doesn't fail it.
- It is excused when a supported setting, option, page or extension point takes care of it for that person's case, and was tried. A false statement, or a wrong result the person has no sign of, is never excused.
- When the people with the hidden faults miss most of them, the round is void.

| Gate | People | It must not fail with | A miss goes back to |
|---|---|---|---|
| Tier 3, first | 3 | 3 | 3 new people |
| Tier 3, second | 10 | 8 | 10 new people |
| Tier 4 | 30 | 24 | 10 new people |
| Tier 5 | 100, the thirty among them with new tasks | 90, and its first thirty bring fewer new findings a person than Tier 4's thirty | 10 new people |

The gates come in this order. Rounds are never added together, and every one is kept and told, also a miss.

## A round

Everything private or raw stays in a folder outside the repository, here `ROUND`. Commands run from this folder.

1. **See what is next**, and mend first. Everything to change from the last round is fixed, and somebody who didn't fix it checks it. Write how into `recheck` of the finding in `rounds/N.json`: `test: tests/test_x.py::test_y`, or `read: who looked and what they saw`. `esoi run would_they_use_it --impl esoi_as_published --only "K-*" --force "to see what is open"` lists what is open and runs the tests named (Tier 2).

   ```bash
   python rounds.py next
   ```

2. **Draw the people.** Two more, uncounted, get the hidden faults.

   ```bash
   python rounds.py draw --seed 20270101 > ROUND/drawn.json
   ```

3. **Write each person's task before anyone starts**, and don't change it afterwards: `ROUND/mine/ID/` holds what they bring, and `ROUND/tasks.md` who they are, why they are there, what they know and how much time they have. The task is theirs and says nothing about what ESOI can do.
4. **Hide about five faults** of the kinds that matter: a wrong number, a false sentence, something lost without a word, a dead link. `ROUND/faults.json` is a list of `{"file": ..., "old": ..., "new": ...}`. Never put it in the repository.
5. **Make the folders** from the last commit: a copy without history for each, with ESOI installed.

   ```bash
   python rounds.py setup ROUND/found --people ROUND/drawn.json --mine ROUND/mine --faults ROUND/faults.json
   ```

6. **Ask them**, each apart from the others: their part of `tasks.md`, their folder and [the reviewer's page](how_to_review.md), and no word of this page or of what others said. Keep each report in `ROUND/reviews/` and each log in `ROUND/logs/`. When the setup breaks something, tell all of them the same neutral sentence, and note it.
7. **Judge.** Copy the counted reports to `ROUND/blind/`, with PROJECT for the name and `tool` for the command. Two judges who don't know of each other get [the page on weight](how_to_judge_the_weight.md). A third gets the reports, the logs and [the page on what was met](how_to_judge_what_was_met.md).
8. **Count the hidden faults** the uncounted people met.
9. **Keep it.** `ROUND/round.json` has the fields of [round 1](rounds/1.json) up to `people`, and of each finding only `id` and `found`, a few words without private names. Add `"same_as": "ID"` when somebody found the same before. The verdicts come from the judges.

   ```bash
   python rounds.py keep ROUND/round.json --weights ROUND/weight-1.json ROUND/weight-2.json --met ROUND/met.json
   python rounds.py show
   ```

10. **Record it** after committing: `esoi run would_they_use_it --impl esoi_as_published --only "R3-*" --record` (`R10-*`, `R30-*`, `R100-*`, and `N-1` for the comparison with Tier 4). It refuses while an earlier tier hasn't passed, Tier 1 (the owner's rating of the idea) included; `--force "why"` records it anyway, with the reason.

## What follows

- **A miss:** fix everything to change, have it checked, then ask new people with new tasks. Never without a fix. Earlier people may confirm that their flaw is gone; that isn't counted.
- **After a miss at the first gate**, people who don't count come before the next round, one at a time and judged by the same rule, on every route (the pages, the program for code). They are newly invented, so that the hundred aren't used up. A flaw that clearly counts is mended and sets that route back to zero. After three in a row without one on each, draw; from then on nothing changes until the round is over.
- **Nobody of the first three, or two misses in a row at one gate:** stop, and look at the metric and the design. `rounds.py next` says so, and the next round says under `looked` what was decided.
- **After a hundred:** real people.

## The second number

Whether they would use it is asked only after the report is in, with [the page on rating](how_to_rate.md), and kept by `keep_reviews.py`. It decides nothing.

## Limits

The people and the judges have so far been AI, so they share blind spots. What earlier people found and `perspectives.csv` are left out of the copies, so a reviewer can't read them there.
