# Exit codes

What a script or a nightly job learns from an `esoi` command without reading what it prints. The words and the code always say the same.

| Code | Means | What a job does |
|---|---|---|
| 0 | Done, and nothing is wrong. Also when there was nothing to do, or a command only shows what stands | Goes on |
| 1 | Looked, and something is wrong or has to change | Stops, and shows the output to a person |
| 2 | Could not begin: a word, a file or a setting is missing or wrong. Nothing was measured, checked or changed | Stops, and somebody corrects the command or the setup |

`esoi COMMAND --help` says what a command takes, and `esoi --help --all` lists every command; both end with 0, inside a project or not.

An error in the program itself also ends with 1. Commands without a line below follow the table above. A lead that isn't enough to expect the same on other cases is told and is never a reason for 1. Nor is a lead that somebody
answered with `esoi override SOLUTION --implementation THE_ONE_IN_USE --why "WHY" --by NAME --apply`: `check`, `leaderboard --strict`, `cascade --strict` and `select --promote` then say who decided and why, and
end with 1 again once the results are others than those it was decided on. A failed gate case or a result below the stage's minimum is 1 whatever was decided.

| Command | 1 when |
|---|---|
| `esoi run COMPONENT --impl NAME` | a [gate case](../../implementations/python/docs/evaluation-components.md) failed, or every case raised an error. Other failed cases are a result: 0 |
| `esoi run --stale`, also with `--all` | a result could not be measured again, for example because its file of examples is gone, or an implementation that is in use fails a gate case in the result it has now, whether it was run again or not. Also when one in use was measured again and dropped by more than chance. With `--plan` nothing runs, so 0 |
| `esoi compare` | never: it says which is ahead, whichever that is. 2 when a file, a column or a function is not there, when a function raises an error at every example, or when two are the same function |
| `esoi leaderboard` | never: it shows what stands |
| `esoi leaderboard --strict` | another implementation is to replace the one in use, by a lead that is sure or that the metric's stage asks for; the one in use failed a gate case or is below its stage's `min-pass-rate`; the comparison rests on a result of older code; or the one in use dropped by more than chance |
| `esoi leaderboard --no-drop` | the same, and on any drop, for as long as it is not made good and nobody decided to stay with it |
| `esoi cascade --strict` | another implementation is to replace the one in use, by such a lead, or the one in use failed a gate case or is below its stage's minimum. Without `--strict`: never |
| `esoi select --promote` | a sure change was not made: it waits for a person, the code can't be called, or the results don't count yet. Also when the one in use may not be used and no other may take its place. 0 once it is switched, or when there is nothing to switch |
| `esoi select --promote --dry-run` | there is a sure change to make, or the one in use may not be used |
| `esoi run-flow INTENT --apply` | a step failed or was refused, for example a paid one without `--paid-ok`. 0 when the flow is done, waits for a person or reached a limit you set. 2 for an answer that is not one of the choices |
| `esoi check` | a rule finds a problem. What is not written yet, and advice, is 0; so is a better way whose results don't count until the code is committed. With `--strict`, also what is not written yet |
| `--check` of `esoi readmes`, `esoi specs pages`, `esoi diagram`, and `esoi tracker check`, `esoi template check` | a generated page is out of date |
| `esoi hygiene` | it found something that must not be published |

`esoi lock --status` has [codes of its own](lock.md), 3 and 4.

## A nightly job

```bash
esoi run --stale --all && esoi leaderboard --strict
```

The first measures again what is no longer current, and fails when what you use breaks a case that must pass. The second fails when something else is to be used instead.
