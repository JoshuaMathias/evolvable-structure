# Stop using ESOI

You can leave at any time, and your code goes on working. The functions you marked `@implementation` are ordinary functions. What needs the package is a call of an `@solution`, because it looks up which implementation is selected.

1. **Choose for the last time.** Every solution with several implementations needs one selected: `esoi select --promote`, or `esoi override ID --implementation NAME --why "..." --apply`.
2. **Write the choices as plain code**: `esoi select --standalone plain.py`. The file holds one ordinary function for each solution, which calls the selected implementation.
3. **Import from that file** where you called the solutions, and take out the `@solution` and `@implementation` lines, their import, and any `Assembler` or `entry` line in `__init__.py`.
4. **Run your tests**, then delete `esoi/`, `evaluation/components/`, `.esoi_cache/` and `esoi.toml`, and uninstall the package.

Your cases are plain JSON and your specifications plain CSV, so keep them if they are useful without the tools.

## Shipping a build without the `esoi/` folder

You don't have to leave for that. `esoi select --snapshot FILE.json` writes the choices to one file that goes with your package; see [Pin selections for production](pin-selections-for-production.md).

## When it was never code

Stop writing. Nothing depends on the files, and what you learned is in them.
