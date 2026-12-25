# Set the interpretive framework once

Why: judgements should follow one stated philosophy, so a change to one assumption in one place changes every judgement after it, and no specification cites an assumption by hand. The framework is a philosophy plus assumptions in four kinds (ontological, epistemological, axiological, methodological), each assumption with an id, its text, its kind and its source. ESOI's default is the author's, kept as data in `esoi/standards/interpret_philosophy/author_framework.json`, with what each kind asks and how a judgement follows from it.

In plain words, the author's framework brings these views into judgements, and other people hold others:

- **What there is**: everything is structure that is more or less stable, and attention strengthens what it is given to.
- **What counts as knowing**: looking from many different sides, and taking what you don't know as seriously as what you do, leads to understanding. The view of the one whose intent it is counts, beside reasons and evidence.
- **What is good**: the farthest future one can reasonably plan for comes first. What each person contributes should benefit all, and people contribute best as who they are.
- **How to decide**: by explicit structure. Numbers can stand for any decision, best as the likelihood that the ideal is reached compared with other options.

The framework a call carries is the first of these that exists:

1. **The layer the caller passes** (a person's): `esoi.run(target, input, framework=layer)`, or `with call_context.using_framework(layer):` around several calls.
2. **The project's own assumptions**: `esoi.toml` names a file in a `[philosophy]` table.
3. **The author's framework.**

Steps:

1. **Write a layer** (JSON or TOML) with only the assumptions the person or project holds. Each states a kind and its text; an id is made when it is left out:
   ```
   {"holder": "Pat", "assumptions": [{"kind": "epistemological", "text": "Evidence counts more than perspective."}]}
   ```
2. **Name it** in `esoi.toml` for a project (a caller passes its own layer instead and the project's is not used):
   ```
   [philosophy]
   assumptions = "philosophy.json"
   ```
3. **Merging** is done by Interpret philosophy. The author's assumption stays wherever the layer states nothing for it, even when every kind has an answer, and is replaced only where a layer assumption contradicts it. `claude-sonnet-5-5` decides contradictions (the merge is kept, and everything after it depends on it), through `ESOI_MODEL_COMMAND` (a command that reads a prompt on standard input and prints a reply; on a Claude Code subscription: `claude -p --model {model} --no-session-persistence --tools "" --disable-slash-commands --setting-sources ""`) and `ESOI_MODEL` (the model of ordinary judgements, default `claude-haiku-5-5`). With no layer no model is called.
4. **Read it where you judge**: `call_context.framework()` returns the framework of the call. A judge asks Apply philosophy, `esoi.run("apply-philosophy", {"decision": "...", "solution": "..."})`, which returns a `judgement` and the `assumptions_applied`. Weighing's `framework-judged` arm and the tier 1 and specification-writing briefs read it this way.
5. **Change an assumption** and the framework's fingerprint changes. Reuse unchanged outputs keeps each judgement under the fingerprint, so the judgements that depended on it are recomputed on their next call and the rest are returned unchanged from `.esoi_cache/outputs.json`.
