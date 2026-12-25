# Stop using ESOI

You can leave at any time, and your code goes on working. The functions you marked `@implementation` are ordinary functions. What needs the package is a call of an `@solution`, because it looks up which implementation is selected.

1. **Choose for the last time.** Every solution with several implementations needs one selected: `esoi select --promote`, or `esoi override ID --implementation NAME --why "..." --apply`.
2. **Write the choices as plain code**: `esoi select --standalone plain.py`. The file is a small stand-in for `@solution` and `@implementation` that knows your choices, and it doesn't need the package.
3. **Import from that file instead of from `esoi`**: replace `from esoi import` with `from plain import` where your code declares solutions, and take out any `Assembler` or `entry` line in `__init__.py`. The rest of your code stays as it is.
4. **Run your tests**, then delete `esoi/`, `evaluation/components/`, `.esoi_cache/` and `esoi.toml`, and uninstall the package.

Your cases are plain JSON and your specifications plain CSV, so keep them if they are useful without the tools.

## Shipping a build without the `esoi/` folder

You don't have to leave for that. `esoi select --snapshot FILE.json` writes the choices to one file that goes with your package; see [Pin selections for production](pin-selections-for-production.md).

## When it was never code

Stop writing. Nothing depends on the files, and what you learned is in them.
