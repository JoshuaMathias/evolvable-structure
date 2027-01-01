# `esoi attest`: what a person knows and a program can't

For a project that keeps its ways with `esoi`. A plan without code needs only [paper, an AI and an alarm](../how-to/apply-by-hand.md).

Two uses: [noting how one try went](#noting-a-result-by-hand), and [saying that a result still holds](#a-result-that-still-holds-after-a-change-to-the-arm) after a change to code.

## Noting a result by hand

```
esoi attest <solution> <alternative> --result 8/10 --reason "sunny day, two regulars were away"
```

| Option | Meaning |
|---|---|
| `--result` | how it went: `pass`, `fail` or `in-between`, a share (`0.8`, `80%`, `8/10`), or the number the metric counts (`45`, `€5200`; not `1.200`) |
| `--reason` | what happened, in a few words; shown beside the result |
| `--crossed "one patient fell"` | the way caused something that must not happen: it is stopped until somebody decides, whatever the number |
| `--happened "a patient fell, on another ward"` | something happened meanwhile, and you don't say that the way caused it: shown beside the result, nothing is stopped |
| `--nothing-crossed` | nothing happened that must not (`--crossed "no"` is refused) |
| `--instead` | replaces the way's last note, or that of `--on` |
| `--each-separate` | `26/30` are thirty separate answers, such as votes; without it, `26/30` is one try |
| `--where "northern territory"` | the condition it was tried under, such as a place or a week. Results under one name are taken as alike, so name what makes them alike: `"60 m from the door, no helpers"`, and not `"long"` |
| `--only-there` | with `--crossed` and `--where`: the way is ruled out at that place, and not everywhere |
| `--lower-is-better`, `--higher-is-better` | which way is better; said once is enough for the metric |
| `--metric ID` | which of the solution's metrics it is a result of (default: the deciding one) |
| `--agreed-by "NAME, NAME"` | the other owners who agree that a line somebody else raised was not crossed |
| `--on YYYY-MM-DD`, `--by NAME` | the day (default today), and who says so (`--author` is the same) |

`esoi attest <solution> --undo` takes back the last note of a solution, and brings back what it replaced. Your own note only: somebody else's is taken back by that person (`--by NAME`), or by all the owners together (`--by NAME --agreed-by "THE OTHERS"`), and then the solution keeps who took back what. A note that was already committed stays in git, and `esoi check` names
every hand-noted line that was changed or removed since the last commit.

After each note it asks whether anything happened that must not. When the total changes (12/16, then 12/12) it asks whether anyone left.

Each note is one line of the results log and keeps the result as you wrote it and the metric's words of that day.

**Which way is better** is never read from the metric's words. Say it with the metric (`esoi new metric <solution> --lower-is-better --apply`) or with the first result, which asks for it. Only `pass` and `fail`, and a floor, say it themselves.
A number is written without its unit; `3200 euros` is kept as words, and what to type is said. Beside a named metric a bare `0`, `0.1` or `1` is that number, and not a share, a failure or a success, unless its other results are shares. A percentage above 100 is refused.

**Whether the way caused it is for a person to say.** Use `--happened` when you don't know. To correct a crossing, repeat the note with the
same alternative, result, day and words, and `--happened` in place of `--crossed`. Only whoever raised it can do that with `--by NAME`, or all the owners together
(`--by NAME --agreed-by "NAME, NAME"`). The page then shows who had said it was crossed and who took that back, and both notes stay in the log.

**Whether another way would have prevented the harm is not known.** The output says so before you choose the other way. With `--where` it also
asks whether the way is ruled out only there (`--only-there`) or everywhere, which holds until you say.

**Where a note is kept.** Notes are plain text in the results log and pages, and git keeps
them once committed: [take them out](../how-to/stop-using-esoi.md#take-out-what-somebody-said).

**One kind of result for each metric.** A share and a plain number can't be averaged, so the second kind is kept as words, with the command that replaces the first (`--instead`). Shares
noted with and without `--each-separate` aren't averaged either.

**When the metric's words, its formula, the solution's purpose or the intent's vision change**, older results are set aside, also when the metric or its formula is written for the first time after them. They are shown as from before, and are not averaged with new ones, until you confirm them
with `esoi attest <solution> <alternative> --reason "why they still count"`. A crossed line still counts.

## When the results choose, and when a person does

Results noted by hand never select anything by themselves, however clear they are, also with `--apply` or `promotion=automatic`: a gap may
come from when each way was used (on harder days, in a better district), and not from the way itself. `esoi select --promote <solution>` shows each
alternative with its results and reasons, says for each metric how sure it is, and prints the command by which a named person decides:
`esoi override <solution> --implementation NAME --why TEXT --by NAME --apply`. It writes `proposed: NAME` only when all of this holds. Otherwise it proposes nothing,
and says what each alternative showed, also which has no result:

- Four things are known that only people can know. Where one isn't, `esoi next` and the output ask, and no chance figure is given before:
  whether what must not happen did (with each result, or once for all of a way's results so far); whether notes that read the same were separate events; whether the ways
  were tried under the same conditions, unless each result says where (`--where`); and how many cases each result holds, where one is out of three times as many as another.
- It isn't done only one time. Then the output shows each answer beside the sign you wrote, says which way it points to, and leaves the choice to you.
- Chance alone would give such a gap less than 5 times in 100. With too few results, or only one alternative tried, it says so.
- The alternative crossed no line, not even at one place, and there is another left to compare it with. One that crossed a line is named first.
- Its average isn't below zero where more is better. When every way loses, the output says that first.
- It is known which way is better.
- The alternatives were tried under the same conditions. Where they share only some, only those are compared.
- It passes each gate of the metric's stages (`gate=all-pass`, `min-pass-rate`, `limit`).

A stage that asks for a person (`by=human`) and a person's override that holds are named beside the proposal.

**At several places**, the output first says who leads at each place, and which places go the other way than the whole. A place can keep its own way: give
it a solution of its own.

**When people want different things**, give each want a metric (`esoi specs add <intent> metric "Evenings Ben played" --solution <solution>
--apply`) and a floor (`esoi specs set <metric> cascading_conditionals "by-hand [min-pass-rate=0.6]"`). Only an alternative that passes
every floor can be proposed, and it says so when none does. A floor is a share that must go well. For a
plain number set a limit in its own unit instead: `by-hand [limit=3]` is the most an average may be where lower is better, and the least where higher is. `by-hand [limit=3 each]` holds for every
single reading too, so that one bad unit is not hidden by the average.

**A floor passed on few cases is not shown safe yet.** Beside it stands how high the true share that goes wrong could still be: after 3 good cases of 3, as high as 63%. That is
the exact binomial bound at 95%, if each case counts on its own. Between the ways each note is one try, unless it was noted with `--each-separate`; the output says so.

**An override holds.** What a person chose with `esoi override <solution> --implementation NAME --why TEXT --apply` stays until a person
lifts it with `esoi override <solution> --lift --why TEXT --apply`. Later results, by hand or by a program, only propose a switch and show
the recorded reason. An AI agent that runs the command has to name the person who decided (`--by NAME`).

**Who may choose.** Where the intent names owners, `--by` is one of them, or someone who covers for an owner and was allowed to choose
(`esoi away OWNER --intent ID --until DATE --stand-in NAME --why TEXT --may-choose`). Who chose, when and why is kept in `selected_by` and shown beside the chosen way
on the generated page, and who covers for an owner, and until when, beside the owner.

**When two owners choose differently**, the last one doesn't win. The way in use stays, the other choice is recorded beside it, and `esoi next` and the page say who chose what and why. They
have to agree: `esoi override <solution> --implementation NAME --why TEXT --by NAME --agreed-by OTHER --apply`. If they can't, an owner of the intent above decides with `--by`. `--lift` asks for the same agreement.

**Without code, two ways can be in use**: give `--implementation` twice. **A running program keeps what it loaded**: restart it after `esoi override` or `esoi select --promote`.

**A harm from the way in use comes first.** When a line was crossed by the way that is selected, `esoi check` and `esoi next` begin with it until a
person answers: with `esoi override` to another way, or to the same one with the reason why it may go on. If nobody was harmed, the way can also be added again without what crossed the line. The choice then says that it was made knowing of it.

ESOI doesn't check whether a note is true.

## A result that still holds after a change to the arm

A result goes stale when the arm's **own code** changes ([when a result is stale](../how-to/choose-when-a-result-is-stale.md)). Some
changes cannot move the number: a rename, a comment, a refactor that keeps behaviour. A person says so with an attestation, and the
result counts as current for that range of commits.

```
esoi attest <component> <impl> --reason "renamed two locals; behaviour unchanged" [--through SHA] [--author "Name <mail>"]
```

### What it records

One row of `attestations.csv`, beside the results log (`<evaluation>/attestations.csv`; commit it with the change it covers):

| Column | Meaning |
|---|---|
| `date`, `author` | when, and who (default `git config user.name` and `user.email`) |
| `component`, `impl` | the arm |
| `from_sha`, `through_sha` | the commit range: from the commit the result was recorded at (or where the arm's previous attestation ended) through `--through` (default `HEAD`) |
| `reason` | required text |
| `files` | the own-code files that changed in the range |
| `code_fingerprint` | the fingerprint of the code at `through_sha`, which decides where git doesn't have that commit |

### What counts as current, and when it stops

The row is judged against `through_sha` instead of the commit it was recorded at, so the changes inside the range no longer make it
stale. Any later change to the arm's own code (a later commit, or an uncommitted edit) makes it stale again; attest again, which
chains from where the last one ended, or re-run the arm. `esoi leaderboard` shows `= <impl>: current by attestation (<reason>)`.

### What it refuses

| Refused | Why |
|---|---|
| no `--reason`, or an empty one | an attestation without a reason says nothing |
| no whole-run result for the arm | nothing to attest |
| the result was recorded on uncommitted code, or with no commit | there is no commit range |
| nothing in the arm's own code changed | the result is already current |
| the arm's own code changed outside the range (an uncommitted edit, or a commit after `--through`) | the attestation would hide a change nobody looked at: commit it and attest through it, or re-run |

Only a person can know a change kept the measurement, so the command never guesses: it checks the range and records the claim.

### Staleness informs

Stale or attested, a row only informs. It does not fail `esoi check` and is not a to do there (one information line counts the stale rows), does not start a re-run (`esoi run --stale` re-runs only what is
worth running and says why), and `esoi leaderboard` ranks every row it holds. The one place a stale row is set aside is promotion
(`esoi select --promote` counts only current results, so a verdict never rests on a result of other code); an attestation, like a
re-run, is how an arm whose code changed counts again.
