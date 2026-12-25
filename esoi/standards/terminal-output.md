# Text in the terminal

**Read when:** Writing or changing anything a command prints for a person: a result, an error, a note, a question or a `--help` text.

**Problem it prevents:** Output that reads like a log for the program's author, so a person cannot see what happened or what to do next.

**Tags:** terminal-output, public-text, low-quality-code
**Paths:** implementations/python/**/*.py
**Rule:** Start every line with a capital letter or with a command that can be copied; say the result first, then what to do next, in plain words.
**Check:** regex:\b(print|say|SystemExit|failure)\(\(?f?["'](esoi: |(?!usage:|esoi |git |pip )[a-z]+ [a-z]) => A printed line starts in lower case or with "esoi:". Start it with a capital, and give an error to `failure` (esoi/terminal_text.py).

- **Counts read right.** "1 file", "2 files", never "file(s)": `amount(n, "file")` in `esoi/terminal_text.py` writes them.
- **A command stands on its own line, indented,** with nothing after it, so it can be copied.
- **What belongs together stands together,** with an empty line between groups.
- **No internal name where a plain word exists.** Name a rule, a field or a class only when the reader has to type it.
- **An error says what is wrong and what to do about it,** goes to stderr, and does not start with "Error:" or the name of the program.
- **What the person has to read or do is the most visible, never dim.** Dim is only for what can be skipped: a field name, a note at the end, the step they are at.
- **A builder names what a piece is; the look comes from one place.** Give a `Piece` its kind (`question`, `answer`, `command`, `note`, ...) and `esoi/structure/library_adoption/screen.py` decides how it looks at a terminal. No other file writes a colour or a sign, and a sign never stands without words.
- **Text for programs stays as it is:** `--json`, CSV, ids, paths, code and the `usage:` line of argparse.

Colours, signs and rules are for a person at a terminal. A pipe, a file, an AI agent, `NO_COLOR` and `TERM=dumb` get the same words without them.

`tests/test_screen.py` holds the looks to this. `tests/test_terminal_output.py` reads the text of every print in the package, and what the common commands print in a new project.
