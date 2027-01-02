# Run the check in continuous integration (an example)

Use this if you want your own repository's tests, structure check and hygiene scan to run on a hosting service's pull requests and pushes.
It is an example to copy, not something every project needs: ESOI runs the same commands by hand (`esoi check`, `esoi hygiene`), and this
repository runs them in a workflow only when a version is tagged, before it is published, so editing a README starts no process.

## The example (GitHub Actions)

Save it as `.github/workflows/check.yml` in your repository and change the install line to match where your package lives.

```yaml
name: check

on:
  pull_request:
  push:
    branches: [main]

jobs:
  offline-metrics:
    # No metric runs here: a metric runs on a decision (esoi/metric-run-policy.md), and a stale result only informs.
    # This job runs the tests, the structure check (a structure problem fails it) and the hygiene scan; arms that call a model run only on a decision.
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python: ["3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python }}
      - run: pip install -e "implementations/python[dev]"
      - run: python -m pytest implementations/python/tests
      # A structure problem fails the job; advisory findings are printed and exit 0.
      - run: esoi check
      - run: esoi hygiene
      # What is not written yet warns, and never fails. Stale results are listed.
      - if: github.ref == 'refs/heads/main'
        run: esoi check --strict || echo "::warning::esoi check --strict found something wrong or not written yet, see the log above"
```

## While you develop: only what the change can reach

**Starting all tests runs the ones that matter.** In a project with an `esoi.toml` and ESOI installed, `pytest` chooses for whoever starts all tests, a person or an AI, once all of them would take longer than ten minutes:

```toml
[tests]
seconds = 600       # of tests, added up; several processes finish sooner
# choose = false    # always run all of them
```

- **What it runs:** what failed the last time and the tests in changed files (a spread of them when they alone would take over half of the time), then the tests that were seen to run the code that changed since the last release, then a spread over everything else. It says in one line what it left out.
- **What always runs as asked:** a test, file, `-k` or `-m` that you name, a run that measures coverage, and everything with `pytest --all-tests`.
- **How it knows:** it notes what each test runs during the runs that happen anyway, in `.esoi_cache/`, so it never needs one full run. It takes Python 3.12 or later; before that all tests run. A runner that starts without `.esoi_cache/` knows nothing yet, and gets the changed tests and an even spread.
- **What gets through:** of 60 faults planted in ESOI's own code, the 611 tests seen by then found 33. The choice found 32 of those in 16% of their time; tests picked at random found 21. It can't see what a test starts as another program, or code that only runs on import.

Without it, or for one file, ask for the tests that a change can reach:

```bash
esoi check                                              # remembers what it worked out about every file that did not change
esoi affects --tests | xargs -r python -m pytest -q     # the tests your uncommitted changes can reach
esoi affects --tests --since origin/main | xargs -r python -m pytest -q    # the same for a whole branch
```

- `esoi check` always looks for every finding: it prints what is wrong, counts the advice, and lists all of it with `--findings`. It keeps what a file says under the file's content, and it runs an example of a solution again only when the change can reach it: a function
  the example ran, a file it read, a module it can import, the specifications, the configuration or the installed packages. `esoi check --full` works everything out again, and a
  runner that starts without `.esoi_cache/` does so by itself. Knowing what an example ran takes Python 3.12 or later; before that every example runs after each change.
- `esoi affects --tests` prints the test files that import a changed file, directly or not, that name a solution whose implementation rests on it, or that name a changed document or table. It runs nothing and reads only what the
  files say, so a path put together from parts, or a module loaded by a name that is worked out, escapes it. That is why it isn't the only thing to run before a release.
- With nothing to run, `xargs -r` starts nothing; `pytest $(esoi affects --tests)` would run everything then.

## What it does

- It runs your tests, then `esoi check` (a structure problem fails the job; advisory findings are printed and exit 0), then `esoi hygiene`.
- It runs no metric. A metric runs on a decision ([when metrics are run](../explanation/when-metrics-are-run.md)), and a stale result only informs.
- A nightly job that measures what you use again and stops when a gate case fails: `esoi run --stale --all && esoi leaderboard --strict`. What each command's exit code means is in [Exit codes](../reference/exit-codes.md).
- `fetch-depth: 0` gives `esoi hygiene --history` the full history it needs. Without it, a recorded result whose commit is missing can only be compared by the fingerprint it stores; an older result
  without one is reported as not comparable, and `esoi leaderboard --strict` fails on it.
- `esoi leaderboard --strict` also shows when the selected implementation scores lower than before on the same cases, and fails when chance doesn't explain the drop (a two-sided exact test, 5%). For a metric that gives the same number
  every time, add `--no-drop`: then any drop fails, until it is made good or somebody decides to stay with it (`esoi override`). `esoi run --stale --all` by itself also fails on a drop that chance doesn't explain, and names a smaller one. A metric that a model judges moves by itself, so leave `--no-drop` out there.
