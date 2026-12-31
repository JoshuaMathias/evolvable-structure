# Cases for theory and strategy

130 cases for [the solutions of theory-guided strategy](README.md) and the two measures it uses. Each has an input and the answer expected.

| Type | What the reader decides | Cases |
|---|---|---|
| KIND | Which kind of explanation a question asks for | 28 |
| SORT | Whether a sentence is a law, a value, a command or an observation | 18 |
| RANK | Which of two theories explains the cases better | 28 |
| FIT | Which law a strategy serves least, and which parts no law explains | 28 |
| LADDER | The right law or solution one level down, or that the person can simply do it | 28 |

`H-01` to `H-30` are the hard ones, where a sensible first answer is often wrong. An AI wrote all of them without knowing how they would be answered. To use them, give a reader the
specifications and the cases without `expected` and `reason`, and compare the answers.

**Results, 2026-12-30.** A reader with the specifications gave the expected answer on all 130. Without them, a reader did on all of the 30 easier cases it was given and on 28 of the 30 hard ones.
So these cases show that the specifications are read as meant, and hardly that a reader needs them. What they do change is the numbers: on 22 hard cases two readers with the scoring
rules gave the same scores, and two without them differed by 0.08 on average in scientific utility. All readers were AI models of one family, so agreement among people is still untested.
One expected answer (`H-14`) was changed after a rule was added that tells harmful parts from unexplained ones.
