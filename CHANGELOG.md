# Changelog

What a project built on ESOI notices, and what it has to do. One entry says one change in at most 700 characters; the reasons are in the commits and in `docs/`.

## Unreleased

- **`esoi init` starts a project with only what is needed**, for software or not: `esoi.toml` and the folder `esoi/`, with no example. If you relied on the example it wrote before, use `esoi init --example`. `--package NAME` by itself now writes only that name into `esoi.toml`; with `--example` it names the package of the example, as before. `--no-example` is still accepted and is the same as the default. A second `esoi init` in a project says so and changes nothing (`--force` as before). Files that were in the folder are kept, the pages in `esoi/` too.
- Where a package declares solutions and `esoi.toml` doesn't name it, `esoi next`, `esoi check` and `esoi specs sync` say which lines to add.
- **What `esoi` prints is written for the person who reads it**: every line starts with a capital or with a command to copy, counts read right ("2 files", never "file(s)"), and an error no longer starts with "esoi:". A mistyped command gets the closest one instead of the list of all of them, and `esoi leaderboard` says so when there is nothing to rank. The rule is a standard of this repository, [terminal-output](esoi/standards/terminal-output.md), and a test holds the whole package to it. Exit codes, `--json`, and which stream a line goes to are the same. **A script that looks for the old text needs a change**, for example:

  | Before | Now |
  |---|---|
  | `esoi: no specification 'x'`, and every other error that began with `esoi: ` or `esoi COMMAND: ` | `No specification 'x'` |
  | `wrote FILE`, `would write FILE`, `moved`, `recorded`, `retired`, `rolled back` | `Wrote FILE`, `Would write FILE`, `Moved`, `Recorded`, `Retired`, `Rolled back` |
  | `note: `, `info: `, `advice: `, `to do: `, `dry run` | `Note: `, `Info: `, `Advice: `, `To do: `, `Dry run` |
  | `3 problem(s)`, `1 finding(s)`, `2 case(s)` | `3 problems`, `1 finding`, `2 cases` |
  | `esoi docs ok`, `esoi diagram ok`, `esoi readmes ok`, `esoi skill ok`, `esoi template ok`, `esoi specs pages ok` | `Docs: ok`, `Diagrams: ok`, `READMEs: ok`, `Skill: ok`, `Template: ok`, `Specification pages: ok` |
  | `template field(s) not filled`, `missing template column(s)` (rules S26 and S28) | `template fields not filled`, `missing template column` or `columns` |
  | `reused 3 case(s) already run`, `replayed 2 model call(s)` in the details of a recorded result | `reused 3 cases already run`, `replayed 2 model calls`; rows written before are still read |
- **At a terminal, every screen has one look**: a head with the project or intent and the step you are at, questions, options and results told apart by weight, colour and a sign, and commands on a line of their own that is never broken, so they can be copied. It uses the 16 colours of your terminal and at most 100 columns, and falls back to simple signs where the terminal has no others. A pipe, an AI agent, `NO_COLOR` and `TERM=dumb` get the words as before. In the JSON of a screen, the first option of a comparison has `"mark": "Suggested"`.
- **`esoi next` takes your answer where it asks**, when a person runs it at a terminal: type the answer, it is saved, and the next question follows, until there is something to do. An empty line, Ctrl-C and Ctrl-D stop. `esoi next --once` prints one question with its command, as before. An AI agent, a pipe and every other flag get what they got before. `esoi answer` shows a person what is understood and what is open and points to `esoi next`; the form for the answers is for an AI agent and `--json`.

- **The documents are held to the program by tests** (`test_documents.py`): every command, option, code example, name, file, section, Python version and study result in a page. What was wrong is corrected. Nothing to do.
- **Where ESOI stops** (danger, health, consent, private names, whether the aim is good, hope) is said on every page where people begin.
- **What is shown so far** lists all four finished studies in one table; none shows an advantage.
- The releases up to 0.20.0 moved to [CHANGELOG-0.1-to-0.20.md](CHANGELOG-0.1-to-0.20.md). If a tool of yours reads `CHANGELOG.md` for them, read that file too.

## 0.21.0 (2026-12-25)

Template version 17. To take it up: `esoi fields migrate --apply`, `esoi version --record`, `esoi check --write-docs`. The first adds two optional columns to your `applied_solutions.csv` files. Until the version is recorded, `esoi check` names it (S34), and everything runs as before.

- **What belongs to one use of a solution is a field of that use**, no longer of the solution. The template names these fields beneath the solution's connection to the intent it is applied to: the applied solution's Reason, Operator and Implementation, and its Application with Answer, Arguments, Certainty and Reason. All are optional, and all are columns of `applied_solutions.csv`. The columns that were there keep their names: `application_answer`, `certainty`, `operator`, `implementation_id`, and `parameters` for the Arguments. See [the row](docs/how-to/apply-a-solution-to-an-intent.md#the-row).
- **Two reasons can be kept where a solution is applied**: `reason`, why this solution was chosen for the intent instead of other solutions, and `answer_reason`, why the answer is this one instead of others. The first is filled when something is chosen: why it comes first, what it was chosen instead of, and what would have made the strongest others come first, or the person's own words, marked as theirs (`esoi answer --choose 1 --because "WHY"`). The second is filled when their words give it; it isn't shown by itself, and informs whoever drafts later answers.
- **Anything beneath a link under "Connects to" is read as a field of that link**, by its place. The words "edge field" may be there and aren't needed, and a line without a question groups the lines beneath it.
- **What to do is chosen before it is applied.** Several things somebody could do are options now: they are gathered, compared and shown, the best few first with the reason and what would make each other one come first, and the owner chooses by number or in their own words. Only then is anything asked, and only about what was chosen. One option, or a plain "I will", costs no extra turn. What wasn't chosen is kept (`esoi answer --options`). See [the seven steps](docs/explanation/how-a-solution-is-applied-from-start-to-finish.md#from-what-somebody-says-to-somebody-doing-it).
- **Looking back asks two things**: did it work, and was it the right choice? `esoi answer --wrong WHY` brings the other options back, `--reached` says that what was chosen is done, and `--again` chooses anew. A way that was tried is set aside only with what was tried, over which range, and what would make it worth another try; that is written to its Disadvantages, and what speaks for a way to its Advantages.
- **Nothing settled is asked again.** The options, the comparison and the choice are kept for all owners with what they rest on, and `esoi next` goes to the first step that is missing or no longer holds, saying why. A line that wasn't chosen is marked in `applied_solutions.csv` (`state`: `option`). A new option voids no choice: it is compared, and shown only when it comes first. Neither does another wording: the owner is asked once whether the choice is still right, and it goes on until they say no.
- **Each step has an operator**, the one of the solution that carries it out. The intent's owner chooses and confirms (`approach-choice` and `apply-solution` name them now), and can hand a step to somebody else or to an automation.
- **A project that reads the fields of items** has to do this: in `field` (and `also_fills`, `reason_field`, and the `fills` of a form) of `esoi next --json`, `esoi answer --json` and `esoi apply --json`, these values changed. `part` is as before.

  | `type` and `field` before | Now | `id` before | Now |
  |---|---|---|---|
  | `Solution`, `Application Answer` | `Application`, `Answer` | The solution's | The use's `applied_id` |
  | `Solution`, `Parameters` | `Application`, `Arguments` | The solution's | The use's `applied_id` |
  | `Solution`, `Certainty` | `Application`, `Certainty` | The solution's | The use's `applied_id` |
  | `Solution`, `Operator`, where the use names its own or is asked for one | `Applied solution`, `Operator` | The solution's | The use's `applied_id` |

  `Solution`, `Parameters` is left only where a solution's own parameters are described, and `Solution`, `Operator` where the solution's own holds. The solution of a use is in its item `Applies`. New are `Applied solution`, `Reason` and `Application`, `Reason`. The keys of what you send (`values`, `operator`, `certainty`) and the keys `row` and `parameters` of the data are as before. In `esoi_template.csv` the rows `solution,application_answer` and `solution,certainty` are now rows of `application`, and there are rows of `applied_solution`, all in the group `edge`.
- **A project built on ESOI** has to do this: `esoi next --json` can return four new acts, `gather-options`, `compare-options`, `choose-option` and `apply-option`, each answered with `esoi answer`. A choice can come with `reason`, a line of what to do with `reason` and `answer_reason` (only where their words give one), and any act can have `still_right`: the question about a changed wording, which is part of `question` already. Every act of this flow has `step`. When it is somebody else's or an automation's, `question` is empty: show it, and don't ask it; `keep-applied` does so too for a `--person` who isn't an owner. An intent whose lines were written before goes on as it was. A program that only sends `keep: all` still gets what it got, since a yes to everything chooses everything, but options that a reply doesn't name are no longer shown again under "Also waiting" or asked about once more.
- **`esoi check` finishes sooner after a change, and finds the same.** What a file says is worked out once for each content and kept in `.esoi_cache/`, the comparison of a recorded result's
  commit with the code is kept too, and the example of a solution runs again only when the change can reach it (Python 3.12 or later). Failing examples run again until they failed the same way
  twice. `esoi check --full` works everything out again.
- **`esoi affects --tests` prints the test files your changes can reach**, for `esoi affects --tests | xargs -r python -m pytest`. The whole suite stays for before a push. See
  [While you develop](docs/how-to/run-the-check-in-ci.md#while-you-develop-only-what-the-change-can-reach).
- `esoi answer --may-decide`: a caller with its own access rule states that this person may keep and cut though another is named as owner, which says whose perspective the intent is. Keep and cut still need their words; off by default.
- `esoi answer` takes a new wording of a way to do a line, or of how to tell that it works, by the number shown with it (it was refused as something the line has not got).
- `esoi answer` keeps or cuts only with the person's words in `said`, `--by person`, or a person typing at a terminal (a program with no AI agent's variable set was taken for the person). Each question or line of an intent has an act id of its own, and an answered or replaced one is no longer listed by `esoi pending`.
- `esoi answer --json` gives `how` (the instructions the plain screen prints), so a program that has a model read the words has both them and the form.

## 0.20.0 and earlier

In [CHANGELOG-0.1-to-0.20.md](CHANGELOG-0.1-to-0.20.md), as they were described then.
