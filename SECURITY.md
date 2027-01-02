# Security

To report a vulnerability, use GitHub's private vulnerability reporting on this repository (Security tab, "Report a
vulnerability"). If that is not available, open an issue without details, and a private channel will be arranged.

## Projects you don't trust

Some commands import a project's own code, as `pytest` does. That code then runs as you: it can read your files, use your network and
see your environment variables, keys included. In a project you don't trust, use only these two, which run none of its code:

- `esoi check --no-code` runs the rules that only read files, and names each part it left out.
- `esoi hygiene` reads files and git history as text.

What the other commands run:

| Command | Project code it runs |
|---|---|
| `esoi compare` | the files of the functions you name, what they import and what the project sets up; with `--keep`, also what `esoi run` runs |
| `esoi run`, also `run --stale --plan` | the component's `score.py`, its implementations, what they import and what the project sets up |
| `esoi labels` | the component's `score.py`, which gives its cases |
| `esoi attest` | a `case_sources.py` in an evaluation component, or its `score.py` where that reads the cases itself (`load_cases`), to see which cases a result was recorded on |
| `esoi readmes` | a `case_sources.py` in an evaluation component, or its `score.py` where that reads the cases itself (`load_cases`), to see which results still count |
| `esoi lock` (also `--status` and `--diff`), `requirements`, `install`, `follow` and `consumer check` | the package itself, or the package you name; `lock` also a `case_sources.py`, or its `score.py` where that reads the cases itself (`load_cases`) |
| `esoi next`, after a run failed | the other implementations of that solution, to see which could take over |
| `esoi run-flow`, also a dry run and `--diagram` | the intent's `flow.py`; with `--apply`, the solutions it calls |
| `esoi remote`, also `status` | the adapter that `[remote]` in `esoi.toml` names |
| `esoi check`, `rules`, `next`, `select`, `leaderboard`, `cascade`, `stale`, `spec`, `specs`, `consider`, `override`, `override-finding`, `tracker` | what the project sets up, without asking you: `plugins`, `selection` and the `[tier_one]` `verifier` in `esoi.toml`, and a `case_sources.py` in an evaluation component, or its `score.py` where that reads the cases itself (`load_cases`) |
| `esoi check` and `next`, when `esoi.toml` enables rule S37 | the package, every solution's example and the README's example |

The last row runs in a child process that blocks Python's network connections and other programs, and gets no environment variable that looks like
a credential (by a name such as `API_KEY`, `TOKEN`, `SECRET` or `PASSWORD`, or an address with a password in it). Everything else
gets your whole environment. Neither is a sandbox: that code can still read your files. For that, use a container or another account.

Two more things to know about a folder from someone else. Run the installed `esoi` command, not `python -m esoi` from inside the folder:
if it has a Python package named `esoi`, Python runs that one. And if the folder came with its own `.git` (an archive, not a `git clone`), git itself can
start programs that its settings name; `--no-code` turns off the file system monitor and hooks, not every such setting.

## What leaves your computer

What you paste to an AI goes to the company that runs it; what mustn't leave you, do on paper. `esoi` sends nothing by default, only in these ways:

| What you use | What is sent, and where |
|---|---|
| `esoi sheet-sync` | the rows of the tracker tabs (your specifications), to the Google Sheet you name, with your credentials; `pull` and `check` only read it |
| `esoi run --record`, when `[sheets.after_run]` names the component and the sheet id and credentials are set | the rows of that component's results table, to that Google Sheet |
| `esoi remote push` and `sync` | the specifications of one intent, to wherever the adapter in `[remote]` sends them; the adapter is the project's code and may send more |
| `ESOI_ASK_MODEL` | the prompt of a flow's model step and its data, to the function you name. With `esoi.ask_model_claude:ask`, up to 60,000 characters of the data go to the `claude` command, and so to its provider |
| `ESOI_CLASSIFIER` | the person's words, with the id, name and purpose of each candidate, to the function you name (`esoi.ask_model_claude:classify` uses the `claude` command) |
| `ESOI_JUDGE`, `ESOI_FINDER`, `ESOI_INTERACTION_STORE` | what the person is known to know and the topic; the words of a search; a person's open acts and answers: each to the function you name |
| `ESOI_MODEL_COMMAND` | the prompts of the arms that judge by model (assumptions, options and the like), to the command you name |
| `esoi run` of an implementation that calls a model or a service | what that implementation sends: usually the cases and its prompt |
| `esoi install --yes` | package names and versions, to the package index pip uses; it also runs the install scripts the package declares |
| `esoi requirements --coherence --online` | the same names and versions, to that index, installing nothing |
| `esoi requirements --check --probe` | a plain GET request to each address the implementations declare |
| `esoi docs wiki --push URL` | the pages generated from `docs/`, to the wiki repository you name |

With `ESOI_OFFLINE=1` set, `esoi run` refuses connections from Python code to anything but your own computer, unless the implementation is declared
to call a model.

## Who wrote what

ESOI does not verify names. The name given with `--by`, `--agreed-by`, `--author` or `--person` is whatever was typed, and whether an AI or a person ran a command is read from
environment variables that anyone can set or unset. An owner's decision, a dissent, an override or a `[human]` mark therefore shows what was claimed, not who did it, and a CSV file can be edited without any
command. Git is the audit trail. Where it matters who decided, protect the branch, require a review by the owners (for example with a `CODEOWNERS` file) and sign commits.

## Secrets in the repository

Keep credential files out of the repository. `esoi hygiene` looks for secrets and private data of known shapes, and `--history` looks in everything
ever committed; `esoi hygiene --shapes` lists the shapes. A clean scan is no proof: it doesn't see a secret of another shape, or in a file it
names as not scanned. Before you publish, also run a scanner such as [gitleaks](https://github.com/gitleaks/gitleaks).
A secret that was ever pushed has to be replaced. [Take out what somebody said](docs/how-to/stop-using-esoi.md#take-out-what-somebody-said) says where a person's words are kept.
